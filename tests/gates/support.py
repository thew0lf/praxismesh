# SPDX-License-Identifier: Apache-2.0
"""Base classes for gate tests that need a temporary directory or Git repository."""

import hashlib
import json
import platform
import subprocess
import sys
import tarfile
import tempfile
import unittest
from contextlib import AbstractContextManager
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
DELIVERY = ROOT / "tools" / "delivery"

sys.path.insert(0, str(DELIVERY))
import scan  # noqa: E402

# Runs the real Gitleaks after one change to the arguments or the output.
CHANGED_SCANNER = """#!{python}
import os, re, sys
args = sys.argv[1:]
{change}
os.execv({scanner!r}, [{scanner!r}, *args])
"""


def write_changed_scanner(path: Path, change: str) -> None:
    script = CHANGED_SCANNER.format(
        python=sys.executable, change=change, scanner=str(scan.find_scanner(None))
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(script, encoding="utf-8")
    path.chmod(0o755)


def report_version(version: str) -> str:
    return f'if args == ["version"]: sys.exit(print("{version}"))'


def lock_entry(program: Path, version: str, *version_args: str) -> str:
    """Pack a program for the installer and return its entry in a lock file."""
    archive = program.with_name(f"{program.name}.tar.gz")
    with tarfile.open(archive, "w:gz") as tar:
        tar.add(program, program.name)
    entry = {
        "name": program.name,
        "version": version,
        "platform": f"{platform.system().lower()}-{platform.machine()}",
        "url": archive.as_uri(),
        "sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
        "member": program.name,
        "version_args": version_args,
    }
    lines = [f"{field} = {json.dumps(value)}" for field, value in entry.items()]
    return "\n".join(["[[tool]]", *lines, ""])


def write_lock(lock: Path, *entries: str) -> None:
    header = "# SPDX-License-Identifier: Apache-2.0"
    lock.write_text("\n".join([header, *entries]), encoding="utf-8")


def lock_local_scanner(directory: Path, lock: Path, version: str) -> None:
    """Lock a scanner that reports this version and otherwise is the real one."""
    program = directory / "package" / "gitleaks"
    write_changed_scanner(program, report_version(version))
    write_lock(lock, lock_entry(program, version, "version"))


def failing_writes() -> AbstractContextManager[object]:
    """Let every new file be created, but fail when it is filled, like a full disk."""
    real_open = Path.open

    def open_file(path: Path, mode: str = "r", *args: object, **kwargs: object) -> object:
        file = real_open(path, mode, *args, **kwargs)
        if mode != "x":
            return file
        file.close()
        full = mock.MagicMock()
        full.__enter__.return_value.write.side_effect = OSError("synthetic write error")
        return full

    return mock.patch.object(Path, "open", open_file)


class TemporaryDirectoryTest(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.tmp = Path(temporary.name).resolve()


class RepositoryTest(TemporaryDirectoryTest):
    def setUp(self) -> None:
        super().setUp()
        self.source = self.tmp / "source"
        self.source.mkdir()

    def write(self, name: str, content: str = "") -> None:
        path = self.source / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def try_git(self, *args: str) -> subprocess.CompletedProcess[str]:
        identity = ("-c", "user.name=Synthetic", "-c", "user.email=synthetic@example.invalid")
        return subprocess.run(
            ["git", *identity, *args], cwd=self.source, env=scan.child_environment(),
            capture_output=True, text=True,
        )  # fmt: skip

    def git(self, *args: str) -> str:
        result = self.try_git(*args)
        result.check_returncode()
        return result.stdout.strip()

    def start_repository(self) -> str:
        self.git("init", "--quiet", "--initial-branch=main")
        self.write("README.md", "synthetic\n")
        return self.commit("start")

    def commit(self, message: str) -> str:
        self.git("add", "--all", "--force")
        self.git("commit", "--quiet", "--message", message)
        return self.git("rev-parse", "HEAD")
