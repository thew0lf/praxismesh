# SPDX-License-Identifier: Apache-2.0
"""Install the pinned delivery tools. Any problem stops before anything is installed."""

import argparse
import hashlib
import http.client
import io
import os
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import tomllib
import urllib.request
import zlib
from dataclasses import dataclass, fields
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_LOCK = Path(__file__).with_name("tools.lock")
DEFAULT_DEST = ROOT / ".tools" / "bin"


class InstallError(Exception):
    """The tools cannot be installed as locked."""


@dataclass(frozen=True)
class Tool:
    name: str
    version: str
    platform: str
    url: str
    sha256: str
    member: str
    version_args: list[str]


def current_platform() -> str:
    return f"{platform.system().lower()}-{platform.machine()}"


def parse_tool(entry: dict[str, object]) -> Tool:
    label = entry.get("name", "unnamed tool")
    expected = {field.name for field in fields(Tool)}
    if entry.keys() != expected:
        wrong = ", ".join(sorted(entry.keys() ^ expected))
        raise InstallError(f"{label}: missing or unknown lock fields: {wrong}")
    for field, value in entry.items():
        if field == "version_args":
            valid = isinstance(value, list) and all(isinstance(item, str) for item in value)
        else:
            valid = isinstance(value, str)
        if not valid:
            raise InstallError(f"{label}: {field} has the wrong type")
    tool = Tool(**entry)  # type: ignore[arg-type]
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", tool.name):
        raise InstallError(f"{label}: invalid tool name")
    if not tool.sha256:
        raise InstallError(f"{label}: no SHA-256 is recorded; see tools/delivery/README.md")
    if not tool.version:  # every program output would match an empty version
        raise InstallError(f"{label}: no version is recorded; see tools/delivery/README.md")
    # file: serves an offline mirror; the checksum decides what is accepted either way.
    if not tool.url.startswith(("https://", "file://")):
        raise InstallError(f"{label}: the address must start with https:// or file://")
    if not re.fullmatch(r"[0-9a-f]{64}", tool.sha256):
        raise InstallError(f"{label}: sha256 must be 64 lowercase hexadecimal digits")
    return tool


def load_lock(path: Path) -> list[Tool]:
    """Return one entry per tool for this machine; every listed tool must have one."""
    entries = tomllib.loads(path.read_text(encoding="utf-8")).get("tool", [])
    if not isinstance(entries, list) or not all(isinstance(entry, dict) for entry in entries):
        raise InstallError(f"{path}: each tool must be a [[tool]] table")
    tools = [parse_tool(entry) for entry in entries]
    if not tools:
        raise InstallError(f"{path}: no tools are listed")
    selected = {}
    for tool in tools:
        if tool.platform == current_platform():
            if tool.name in selected:
                raise InstallError(f"{tool.name}: more than one entry for {tool.platform}")
            selected[tool.name] = tool
    missing = {tool.name for tool in tools} - selected.keys()
    if missing:
        names = ", ".join(sorted(missing))
        raise InstallError(f"no entry for {current_platform()}: {names}")
    return list(selected.values())


def fetch(tool: Tool) -> bytes:
    """Download the archive, check it and return the program inside."""
    try:
        with urllib.request.urlopen(tool.url, timeout=60) as response:
            archive = response.read()
    except (OSError, http.client.HTTPException) as error:
        raise InstallError(f"{tool.name}: download failed: {error!r}") from error
    actual = hashlib.sha256(archive).hexdigest()
    if actual != tool.sha256:
        raise InstallError(
            f"{tool.name}: checksum mismatch: locked {tool.sha256}, downloaded {actual}"
        )
    try:
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            program = tar.extractfile(tool.member)
            if program is None:
                raise InstallError(f"{tool.name}: {tool.member} is not a file in the archive")
            return program.read()
    except KeyError as error:
        raise InstallError(f"{tool.name}: the archive has no file {tool.member}") from error
    except (tarfile.TarError, EOFError, zlib.error) as error:
        raise InstallError(f"{tool.name}: the archive cannot be read: {error}") from error


def check_version(tool: Tool, program: Path) -> None:
    result = subprocess.run(
        [program, *tool.version_args], capture_output=True, text=True, timeout=30
    )
    if result.returncode != 0 or tool.version not in result.stdout.split():
        raise InstallError(f"{tool.name}: the program does not report version {tool.version}")


def replace_programs(names: list[str], new: Path, old: Path, dest: Path) -> None:
    """Move every program from new to dest, or leave dest as it was."""
    for name in names:
        if os.path.lexists(dest / name):  # copying fails here if the target is a directory
            shutil.copy2(dest / name, old / name, follow_symlinks=False)
    created = not dest.exists()
    dest.mkdir(exist_ok=True)
    replaced = []
    try:
        for name in names:
            os.replace(new / name, dest / name)
            replaced.append(name)
    except BaseException:
        for name in replaced:
            if os.path.lexists(old / name):
                os.replace(old / name, dest / name)
            else:
                (dest / name).unlink()
        if created:
            dest.rmdir()
        raise


def install(tools: list[Tool], dest: Path) -> None:
    programs = {tool.name: fetch(tool) for tool in tools}
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent, prefix=".install-") as staging:
        new, old = Path(staging) / "new", Path(staging) / "old"
        new.mkdir()
        old.mkdir()
        for tool in tools:
            staged = new / tool.name
            staged.write_bytes(programs[tool.name])
            staged.chmod(0o755)
            check_version(tool, staged)
        replace_programs([tool.name for tool in tools], new, old, dest)
    for tool in tools:
        print(f"installed {tool.name} {tool.version} in {dest}")


def main() -> int:
    parser = argparse.ArgumentParser(prog="install-tools.sh", description=__doc__)
    parser.add_argument("--dest", type=Path, default=DEFAULT_DEST, help="target directory")
    parser.add_argument("--lock", type=Path, default=DEFAULT_LOCK, help="lock file to use")
    args = parser.parse_args()
    try:
        install(load_lock(args.lock), args.dest.resolve())
    except (InstallError, OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"nothing was installed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
