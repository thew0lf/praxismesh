# SPDX-License-Identifier: Apache-2.0
"""Check that every file in the repository has a known origin and licence."""

import re
from fnmatch import fnmatchcase
from pathlib import Path, PurePosixPath

from licence_policy import (
    Record,
    Rules,
    SupplyChainError,
    is_accepted,
    normalize,
    required_licences,
)
from scan import directory_files

PROJECT_LICENCE = "Apache-2.0"

# Only comment signs may stand in front, so that a text in a program does not count.
IDENTIFIER = re.compile(
    r"^[ \t]*(?:#+|//+|/?\*+!?|--|<!--|;+|%+)?[ \t]*"
    r"SPDX-License-Identifier:[ \t]*(.*?)[ \t]*(?:\*/|-->)?[ \t\r]*$",
    re.MULTILINE | re.IGNORECASE,
)
HEADER_LINES = 10

# Local files that .gitignore keeps out of the repository. The CI job supply-chain refuses a
# change that has one of them. Keep this list, .gitignore and the job the same.
LOCAL_NAMES = (
    ".coverage", ".coverage.*", ".env", ".env.*", ".mypy_cache", ".ruff_cache", ".terraform",
    "node_modules", "*.key", "*.pem", "*.tfstate", "*.tfstate.*",
)  # fmt: skip
SHARED_NAME = ".env.example"  # belongs in the repository, although a pattern above fits

# Documents, and formats that cannot hold a comment or that a tool writes.
NO_HEADER_SUFFIXES = {".md", ".json"}
NO_HEADER_NAMES = {"LICENSE", "NOTICE", "uv.lock"}

ASSET_SUFFIXES = {
    # images and icons
    ".avif", ".bmp", ".gif", ".icns", ".ico", ".jpeg", ".jpg", ".png", ".svg", ".tif", ".tiff",
    ".webp",
    # fonts
    ".eot", ".otf", ".ttc", ".ttf", ".woff", ".woff2",
    # stylesheets
    ".css", ".less", ".sass", ".scss",
    # script bundles
    ".map", ".wasm",
    # documents and media
    ".mp3", ".mp4", ".ogg", ".pdf", ".wav", ".webm",
}  # fmt: skip
BUNDLE_ENDINGS = (".min.js", ".min.mjs", ".bundle.js", ".bundle.mjs")

# Manifests and lock files of a package ecosystem other than Python.
OTHER_ECOSYSTEMS = {
    "package.json", "package-lock.json", "npm-shrinkwrap.json", "yarn.lock", "pnpm-lock.yaml",
    "pnpm-workspace.yaml", "bun.lock", "bun.lockb", "deno.json", "deno.jsonc", "deno.lock",
    "bower.json", "cargo.toml", "cargo.lock", "go.mod", "go.sum", "gemfile", "gemfile.lock",
    "composer.json", "composer.lock", "pom.xml", "build.gradle", "build.gradle.kts",
    "packages.config", "packages.lock.json",
}  # fmt: skip


def is_local(path: PurePosixPath) -> bool:
    """Tell whether a file belongs to this working copy only."""
    if path.as_posix() == ".git":  # a linked worktree has a file of this name
        return True
    if path.suffix == ".pyc" and path.parent.name == "__pycache__":
        return True
    names = [name for name in path.parts if name != SHARED_NAME]
    return any(fnmatchcase(name, pattern) for name in names for pattern in LOCAL_NAMES)


def read_text(content: bytes) -> str | None:
    """Return the content of a text file, or None for a binary file."""
    try:
        text = content.decode()
    except UnicodeDecodeError:
        return None
    return None if "\0" in text else text


def needs_record(name: str, text: str | None, foreign: set[str]) -> str:
    """Tell why the origin of a file must be recorded, or return nothing."""
    path = PurePosixPath(name.casefold())
    if "third_party" in path.parts[:-1]:
        return "a third-party file"
    if path.suffix in ASSET_SUFFIXES or path.name.endswith(BUNDLE_ENDINGS):
        return "an asset"
    if text is None:
        return "a binary file"
    if foreign:
        return f"a file under {', '.join(sorted(foreign))!a}"
    return ""


def check_record(record: Record, found: set[str], rules: Rules) -> list[str]:
    """Check the licence in the record of a file, and compare it with those in the file.

    The record may add licences with AND. It must not offer an alternative that the file
    does not offer.
    """
    problems = []
    accepted = rules.policy.allowed
    if record.verified:
        accepted |= rules.policy.reciprocal
    if not is_accepted(record.licence, accepted, record.licence_choice):
        problems.append(f"the licence {record.licence!a} in its record is not allowed")
    recorded = required_licences(record.licence)
    if missing := sorted(text for text in found if not required_licences(text) <= recorded):
        problems.append(
            f"names the licence {', '.join(missing)!a}, but its record says {record.licence!a}"
        )
    return problems


def check_content(name: str, content: bytes, rules: Rules) -> list[str]:
    text = read_text(content)
    found = {normalize(licence) for licence in IDENTIFIER.findall(text or "")}
    if record := rules.files.get(name):
        return check_record(record, found, rules)
    if reason := needs_record(name, text, found - {PROJECT_LICENCE}):
        return [f"{reason} without an asset or copied_source record in reviews.yaml"]
    path = PurePosixPath(name)
    if path.suffix in NO_HEADER_SUFFIXES or path.name in NO_HEADER_NAMES:
        return []
    lines = (text or "").split("\n")
    if text and not IDENTIFIER.search("\n".join(lines[:HEADER_LINES])):
        return [f"no SPDX-License-Identifier in the first {HEADER_LINES} lines"]
    return []


def check_files(project: Path, rules: Rules) -> tuple[int, list[str]]:
    """Return the number of files checked, and all problems."""
    names = []
    problems = []
    for name in sorted(directory_files(project.resolve())):
        path = PurePosixPath(name)
        if is_local(path):
            continue
        names.append(name)
        file = project / name
        if file.is_symlink() or not file.is_file():
            found = ["only regular files can be checked"]
        elif path.name.casefold() in OTHER_ECOSYSTEMS and not rules.policy.ui_gate_open:
            found = ["a second package ecosystem is refused while the UI gate is closed"]
        else:
            found = check_content(name, file.read_bytes(), rules)
        problems += [f"{name!a}: {problem}" for problem in found]
    if not names:
        raise SupplyChainError(f"{project} holds no file")
    problems += [
        f"{name!a}: has a record in reviews.yaml but does not exist"
        for name in sorted(rules.files.keys() - set(names))
    ]
    return len(names), problems
