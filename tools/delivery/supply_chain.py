#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""List every locked Python package with its digests and licence, and check the licences.

Exit codes: 0 every licence is acceptable, 1 problems, 2 the inventory could not be
completed. Versions and digests come from uv.lock, licences from the metadata of the
installed packages, and decisions from supply-chain/reviews.yaml.
"""

import argparse
import json
import re
import sys
import tomllib
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import asdict, dataclass
from importlib import metadata
from pathlib import Path
from typing import Any

from check_workflows import Parser, WorkflowError

ROOT = Path(__file__).resolve().parents[2]
DIGEST = re.compile(r"sha256:[0-9a-f]{64}")
REVIEW_FIELDS = ("name", "version", "licence", "licence_status", "use", "distribution")

# The licences that PM-33 accepts without a separate compatibility review.
ALLOWED = {"Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "MIT"}

# The only other licences that a recorded development tool may have while the PM-33 review
# of its licence is open.
MAY_WAIT = {"MPL-2.0", "PSF-2.0"}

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


class InventoryError(Exception):
    """The inventory cannot be completed."""


@dataclass(frozen=True)
class Package:
    name: str
    version: str
    digests: list[str]
    use: str  # runtime or development
    direct: bool


def canonical(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def runtime_packages(packages: list[dict[str, Any]], project: str) -> set[str]:
    """Return every package that the project needs without its development groups."""
    needs = defaultdict(set)
    for package in packages:
        # All extras count, so a package is never taken for a development tool by mistake.
        for group in (
            package.get("dependencies", []),
            *package.get("optional-dependencies", {}).values(),
        ):
            needs[package["name"]] |= {dependency["name"] for dependency in group}
    found: set[str] = set()
    pending = {project}
    while pending:
        name = pending.pop()
        found.add(name)
        pending |= needs[name] - found
    return found


def load_lock(path: Path) -> list[Package]:
    """Return every package in uv.lock except the project itself."""
    try:
        packages = tomllib.loads(path.read_text(encoding="utf-8"))["package"]
        [project] = [package for package in packages if "." in package["source"].values()]
        runtime = runtime_packages(packages, project["name"])
        groups = [
            project.get("dependencies", []),
            *project.get("optional-dependencies", {}).values(),
            *project.get("dev-dependencies", {}).values(),
        ]
        direct = {dependency["name"] for group in groups for dependency in group}
        result = []
        for package in packages:
            if package is project:
                continue
            name, version = package["name"], package["version"]
            if not isinstance(name, str) or not isinstance(version, str):
                raise TypeError("name and version must be text")
            files = [*package.get("wheels", []), *filter(None, [package.get("sdist")])]
            digests = [str(file.get("hash", "")) for file in files]
            use = "runtime" if name in runtime else "development"
            result.append(Package(name, version, digests, use, name in direct))
        return result
    except (AttributeError, KeyError, TypeError, ValueError) as error:
        raise InventoryError(f"{path.name} has unexpected content: {error!r}") from None


def load_reviews(path: Path) -> dict[str, dict[str, str]]:
    """Return the review records of Python packages by package name."""
    try:
        records = Parser(path.read_text(encoding="utf-8")).document().get("reviews")
    except WorkflowError as error:
        raise InventoryError(f"{path.name}: {error}") from None
    if not isinstance(records, list):
        raise InventoryError(f"{path.name}: expected a list of reviews")
    reviews: dict[str, dict[str, str]] = {}
    for number, record in enumerate(records, 1):
        if not isinstance(record, dict):
            raise InventoryError(f"{path.name}: record {number} has no fields")
        fields = {name: record.get(name) for name in REVIEW_FIELDS}
        values = {name: value for name, value in fields.items() if isinstance(value, str)}
        if len(values) != len(fields) or values["licence"] in ("", "null"):
            raise InventoryError(
                f"{path.name}: record {number} needs a licence and a text in each of: "
                + ", ".join(REVIEW_FIELDS)
            )
        if record.get("ecosystem") == "pypi":
            name = canonical(values["name"])
            if name in reviews:
                raise InventoryError(f"{path.name}: two records for {name}")
            reviewer = record.get("reviewer")
            reviews[name] = values | {"reviewer": reviewer if isinstance(reviewer, str) else ""}
    return reviews


def installed_packages(directory: Path | None) -> dict[str, metadata.Distribution]:
    path = {} if directory is None else {"path": [str(directory)]}
    installed: dict[str, metadata.Distribution] = {}
    for distribution in metadata.distributions(**path):
        name = distribution.metadata.get("Name")
        if name:  # the first one is the one that Python imports
            installed.setdefault(canonical(name), distribution)
    return installed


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


def is_allowed(licence: str) -> bool:
    """Accept an expression only if every licence in it is allowed, also after OR."""
    identifiers = set(re.split(r"[\s()]+", licence)) - {"", "AND", "OR"}
    return bool(identifiers) and identifiers <= ALLOWED


def is_verified(record: Mapping[str, str], version: str) -> bool:
    """Tell whether a named person verified the licence of exactly this version."""
    return (
        record.get("licence_status") == "verified"
        and record["version"] == version
        and record["reviewer"].strip().casefold() not in ("", "null", "~")
    )


def assess(
    package: Package, declared: str, record: Mapping[str, str] | None
) -> tuple[str, str, list[str]]:
    """Return the licence, whether a person verified it, and the problems."""
    problems = []
    if not package.digests or not all(map(DIGEST.fullmatch, package.digests)):
        problems.append("a file without a SHA-256 digest in uv.lock")
    if record is None:
        if package.direct:
            problems.append("a direct dependency without a review record")
        record = {}
    recorded = record.get("licence", "")
    if declared and recorded and declared != recorded:
        problems.append(f"declares the licence {declared!a}, but its record says {recorded!a}")
    licence = declared or recorded
    verified = is_verified(record, package.version)
    # A recorded development tool that is not given to others may wait for its review.
    may_wait = (
        package.use == record.get("use") == "development"
        and record.get("distribution") == "not_distributed"
    )
    if not is_allowed(licence) and not (may_wait and licence in MAY_WAIT):
        problems.append(f"licence {licence or 'unknown'!a} is not allowed for this use")
    elif not declared and not verified and not may_wait:
        problems.append(
            f"declares no clear licence, and no person has verified {recorded!a} for this version"
        )
    status = "verified" if verified and not problems else "to verify"
    return licence, status, problems


def inventory(project: Path, directory: Path | None) -> tuple[list[dict[str, Any]], list[str]]:
    packages = load_lock(project / "uv.lock")
    reviews = load_reviews(project / "supply-chain" / "reviews.yaml")
    installed = installed_packages(directory)
    missing = [
        f"{package.name} {package.version}"
        for package in packages
        if package.name not in installed or installed[package.name].version != package.version
    ]
    if missing:
        raise InventoryError(
            f"not installed in the locked version: {', '.join(missing)}; run uv sync --frozen"
        )
    entries = []
    problems = []
    for package in packages:
        licence, status, found = assess(
            package, declared_licence(installed[package.name]), reviews.get(package.name)
        )
        entries.append(asdict(package) | {"licence": licence, "licence_status": status})
        problems += [f"{package.name} {package.version}: {problem}" for problem in found]
    return entries, problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    command = commands.add_parser("inventory", help="list and check every locked package")
    command.add_argument("--project", type=Path, default=ROOT, help="directory with uv.lock")
    command.add_argument(
        "--packages", type=Path,
        help="directory with the installed packages; default: those of the running Python",
    )  # fmt: skip
    command.add_argument("--json", action="store_true", help="print all fields as JSON")
    args = parser.parse_args()
    try:
        entries, problems = inventory(args.project, args.packages)
    except Exception as error:  # an uncaught error would exit with 1, which means problems
        print(f"inventory failed: {error}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(entries, indent=2))
    else:
        for entry in entries:
            print("{name} {version}: {use}, {licence!a}, {licence_status}".format(**entry))
    for problem in problems:
        print(problem, file=sys.stderr)
    unverified = sum(entry["licence_status"] != "verified" for entry in entries)
    print(
        f"packages: {len(entries)}, licences to verify: {unverified}, problems: {len(problems)}",
        file=sys.stderr,
    )
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
