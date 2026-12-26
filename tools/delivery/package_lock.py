# SPDX-License-Identifier: Apache-2.0
"""Read uv.lock and the metadata of installed Python packages."""

import re
import tomllib
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from importlib import metadata
from pathlib import Path
from typing import Any

from licence_policy import Component, SupplyChainError, canonical, normalize

Key = tuple[str, str]  # name and version

# Names in older package metadata and the SPDX identifiers that each of them can mean.
LICENCE_NAMES = {
    "Apache": {"Apache-1.1", "Apache-2.0"},
    "Apache License 2.0": {"Apache-2.0"},
    "Apache License, Version 2.0": {"Apache-2.0"},
    "Apache Software License": {"Apache-1.1", "Apache-2.0"},
    "BSD": {"BSD-2-Clause", "BSD-3-Clause"},
    "BSD 2-Clause License": {"BSD-2-Clause"},
    "BSD 3-Clause License": {"BSD-3-Clause"},
    "BSD License": {"BSD-2-Clause", "BSD-3-Clause"},
    "ISC License (ISCL)": {"ISC"},
    "MIT License": {"MIT"},
    "Mozilla Public License 2.0 (MPL 2.0)": {"MPL-2.0"},
}


@dataclass(frozen=True)
class Lock:
    project: Key
    digests: dict[Key, list[str]]  # of every package except the project
    needs: dict[Key, set[Key]]  # of every package and the project, with all extras
    development: set[Key]  # what the development groups of the project name


def reachable[T](needs: Mapping[T, set[T]], start: T) -> set[T]:
    """Return start and everything that it needs, directly or not."""
    found: set[T] = set()
    pending = {start}
    while pending:
        item = pending.pop()
        found.add(item)
        pending |= needs.get(item, set()) - found
    return found


def load_lock(path: Path) -> Lock:
    try:
        packages = tomllib.loads(path.read_text(encoding="utf-8"))["package"]
        [project] = [package for package in packages if "." in package["source"].values()]
        keys = [(package["name"], package["version"]) for package in packages]
        if not all(isinstance(part, str) for key in keys for part in key):
            raise TypeError("name and version must be text")
        if len(set(keys)) != len(keys):
            raise ValueError("a package is listed twice")

        def resolve(groups: Iterable[list[dict[str, Any]]]) -> set[Key]:
            """Find the packages; the lock names a version only if there are several."""
            found: set[Key] = set()
            for dependency in (item for group in groups for item in group):
                name, version = dependency["name"], dependency.get("version")
                matches = {key for key in keys if key[0] == name and version in (None, key[1])}
                if not matches:
                    raise ValueError(f"{name} is needed but not locked")
                found |= matches
            return found

        needs = {}
        digests = {}
        for key, package in zip(keys, packages, strict=True):
            # All extras count, so a package is never taken for a development tool by mistake.
            extras = package.get("optional-dependencies", {}).values()
            needs[key] = resolve([package.get("dependencies", []), *extras])
            if package is not project:
                files = [*package.get("wheels", []), *filter(None, [package.get("sdist")])]
                digests[key] = [str(file.get("hash", "")) for file in files]
        return Lock(
            (project["name"], project["version"]),
            digests,
            needs,
            resolve(project.get("dev-dependencies", {}).values()),
        )
    except (AttributeError, KeyError, TypeError, ValueError) as error:
        raise SupplyChainError(f"{path.name} has unexpected content: {error!r}") from None


def declared_licence(distribution: metadata.Distribution) -> str:
    """Return the licence that the package declares, or nothing if that is not clear.

    Without an SPDX expression, the License field and all classifiers must agree on one.
    """
    fields = distribution.metadata
    if expression := fields.get("License-Expression"):
        return str(expression)
    statements = []
    text = str(fields.get("License", ""))
    if text in LICENCE_NAMES:
        statements.append(LICENCE_NAMES[text])
    elif re.fullmatch(r"[A-Za-z0-9.+-]+", text) and text.casefold() != "unknown":
        statements.append({text})
    prefix = "License :: "
    for classifier in fields.get_all("Classifier") or []:
        name = classifier.removeprefix(prefix).removeprefix("OSI Approved :: ")
        # "License :: OSI Approved" alone names no licence.
        if classifier.startswith(prefix) and name != "OSI Approved":
            statements.append(LICENCE_NAMES.get(name, set()))
    licences = set.intersection(*statements) if statements else set()
    return licences.pop() if len(licences) == 1 else ""


def installed_components(lock: Lock, directory: Path | None) -> list[Component]:
    """Return every locked package with the licence that its installed metadata declares."""
    path = {} if directory is None else {"path": [str(directory)]}
    installed: dict[str, metadata.Distribution] = {}
    for distribution in metadata.distributions(**path):
        if name := distribution.metadata.get("Name"):
            # The first one is the one that Python imports.
            installed.setdefault(canonical(name), distribution)
    found = {(name, distribution.version) for name, distribution in installed.items()}
    if missing := [" ".join(key) for key in lock.digests if key not in found]:
        raise SupplyChainError(
            f"not installed in the locked version: {', '.join(missing)}; run uv sync --frozen"
        )
    runtime = reachable(lock.needs, lock.project)
    direct = lock.needs[lock.project] | lock.development
    return [
        Component(
            ecosystem="pypi",
            name=key[0],
            version=key[1],
            digests=digests,
            use="runtime" if key in runtime else "development",
            direct=key in direct,
            licence=normalize(declared_licence(installed[key[0]])),
        )
        for key, digests in lock.digests.items()
    ]
