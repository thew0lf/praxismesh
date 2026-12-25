#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Scan what a commit or push would publish. Git runs this through .githooks.

Exit codes: 0 nothing found, 1 findings, 2 the scan could not be completed.
Git stops the commit or push on 1 and on 2.
"""

import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import scan

USAGE = "usage: hooks.py enable | pre-commit | pre-push <remote> <address>"
HOOK_NAMES = ("pre-commit", "pre-push")

# Git skips a hook that is missing or not executable and goes on. Git therefore runs
# launchers in its own directory, which no checkout, reset or stash can change.
LAUNCHERS = "praxis-hooks"
LAUNCHER = """#!/usr/bin/env bash
# Written by tools/delivery/bootstrap.sh. Runs the hook of the current worktree.
if [ ! -f .githooks/{name} ]; then
  echo "{name} stopped: there is no .githooks/{name} here, so nothing can be scanned" >&2
  exit 1
fi
exec bash .githooks/{name} "$@"
"""

SUBMODULE_MODE = "160000"
OBJECT_NAME = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}")


@dataclass(frozen=True)
class StagedFile:
    path: str
    mode: str
    blob: str


@dataclass(frozen=True)
class Update:
    """One ref that a push creates or changes."""

    ref: str
    new: str
    old: str  # only zeros if the ref does not exist on the remote


def locked_scanner() -> Path:
    """Return the installed scanner. Unlike scan.py, a hook accepts no other one."""
    scanner = scan.find_scanner(scan.PINNED_SCANNER)
    if not scan.is_pinned(scanner):
        raise scan.ScanError(
            f"{scanner} is not version {scan.locked_version()} from tools.lock; "
            "run: bash tools/delivery/bootstrap.sh"
        )
    return scanner


def find_repository() -> Path:
    """Return the top directory of the repository for which Git runs the hook."""
    here = Path.cwd()
    command = ["git", "rev-parse", "--absolute-git-dir"]
    # The scan ignores GIT_DIR, so it must not lead to another repository.
    wanted = subprocess.run(command, capture_output=True)
    if wanted.returncode != 0 or os.fsdecode(wanted.stdout) != scan.git(here, *command[1:]):
        raise scan.ScanError(
            "GIT_DIR or --git-dir selects another repository than the current directory"
        )
    return Path(scan.git(here, "rev-parse", "--show-toplevel").removesuffix("\n"))


def staged_files(source: Path) -> list[StagedFile]:
    """List the files that the commit adds or changes, compared with HEAD.

    HEAD is also the base when a commit is amended, because Git does not tell the hook.
    """
    # For "git commit -a" and "git commit <file>" this names a temporary index.
    index = os.environ.get("GIT_INDEX_FILE")
    variables = {"GIT_INDEX_FILE": os.path.abspath(index)} if index else {}
    output = scan.git(
        source, "diff", "--cached", "--raw", "--no-abbrev", "--no-renames",
        "--ignore-submodules=none", "--diff-filter=d", "-z", **variables,
    )  # fmt: skip
    # Each file is ":<old mode> <new mode> <old blob> <new blob> <status>" and its path.
    fields = output.split("\0")[:-1]
    files = []
    for header, path in zip(fields[::2], fields[1::2], strict=True):
        _, mode, _, blob, _ = header.split(" ")
        files.append(StagedFile(path, mode, blob))
    return files


def scan_staged(scanner: Path, source: Path) -> list[scan.Finding]:
    files = staged_files(source)
    contents = (
        (file.path, os.fsencode(scan.git(source, "cat-file", "blob", file.blob)))
        for file in files
        if file.mode != SUBMODULE_MODE  # its content is in another repository
    )
    return [
        *scan.scan_contents(scanner, contents),
        *scan.scan_paths(scan.load_path_rules(), (("", file.path) for file in files)),
    ]


def parse_updates(text: str) -> list[Update]:
    """Read the lines that Git gives to pre-push, without the refs that are deleted."""
    updates = []
    for line in filter(None, text.split("\n")):
        # The first field is what the user typed and can hold spaces.
        fields = line.rsplit(" ", 3)
        if len(fields) != 4 or not all(map(OBJECT_NAME.fullmatch, (fields[1], fields[3]))):
            raise scan.ScanError("the list of refs from git push has an unexpected form")
        _, new, ref, old = fields
        if new.strip("0"):
            updates.append(Update(ref, new, old))
    return updates


def find_commits(source: Path, names: list[str]) -> list[str | None]:
    """Return the commit behind each object, or None if it is not here or not a commit."""
    output = scan.git(
        source, "cat-file", "--batch-check=%(objecttype) %(objectname)",
        stdin="".join(f"{name}^{{commit}}\n" for name in names),
    )  # fmt: skip
    return [
        line.removeprefix("commit ") if line.startswith("commit ") else None
        for line in output.splitlines()
    ]


def list_remote(address: str) -> list[str]:
    """Ask the remote for the objects its refs point at.

    Remote-tracking refs are not used: they can be from an earlier address of the remote.
    """
    # This runs with the user's own settings, because it may need them to connect.
    result = subprocess.run(
        ["git", "ls-remote", "--", address], stdin=subprocess.DEVNULL, capture_output=True
    )
    names = [line.split("\t")[0] for line in os.fsdecode(result.stdout).splitlines()]
    if result.returncode != 0 or not all(map(OBJECT_NAME.fullmatch, names)):
        # The address and the message of Git are left out; they may hold a password.
        raise scan.ScanError("the refs of the remote cannot be listed with git ls-remote")
    return names


def outgoing_revisions(source: Path, updates: list[Update], address: str) -> list[str]:
    """Return revisions that select every commit the push sends."""
    new = find_commits(source, [update.new for update in updates])
    for update, commit in zip(updates, new, strict=True):
        if commit is None:
            raise scan.ScanError(
                f"{update.ref!a} would not point to a commit, so its content cannot be scanned"
            )
    old = find_commits(source, [update.old for update in updates])
    if None in old:  # a new ref, or a remote value that was never fetched
        old += find_commits(source, list_remote(address))
    return [*filter(None, new), *sorted({f"^{commit}" for commit in old if commit})]


def scan_outgoing(
    scanner: Path, source: Path, updates: list[Update], address: str
) -> list[scan.Finding]:
    scan.check_complete(source)
    revisions = outgoing_revisions(source, updates, address)
    findings = scan.scan_commits(scanner, scan.load_path_rules(), source, revisions).findings
    # A new tag can point at a commit that the remote already has.
    tags = {}
    for update in updates:
        kind = scan.git(source, "cat-file", "-t", update.new).strip()
        tags |= scan.read_tags(source, kind, update.new)[0]
    findings += scan.scan_messages(scanner, {}, tags)
    return list(dict.fromkeys(findings))


def run_hook(address: str | None) -> list[scan.Finding]:
    """Scan the push to this address, or the staged files if there is none."""
    source = find_repository()
    if address is None:
        scanner = locked_scanner()
        findings = scan_staged(scanner, source)
    else:
        updates = parse_updates(os.fsdecode(sys.stdin.buffer.read()))
        if not updates:  # nothing is sent
            return []
        scanner = locked_scanner()
        findings = scan_outgoing(scanner, source, updates, address)
    allowlist = scan.load_allowlist(source)
    findings = [finding for finding in findings if not scan.is_allowlisted(finding, allowlist)]
    return scan.redact_names(scanner, findings)


def current_hooks_path() -> str:
    """Return the value in effect, also from the user's global or system settings."""
    # Without GIT_DIR and the like, which could select another repository.
    environment = {
        name: value
        for name, value in os.environ.items()
        if not name.startswith("GIT_") or name.startswith("GIT_CONFIG_")
    }
    result = subprocess.run(
        ["git", "config", "--default", "", "--get", "core.hooksPath"],
        cwd=scan.ROOT, env=environment, capture_output=True,
    )  # fmt: skip
    if result.returncode != 0:
        raise scan.ScanError(f"it cannot be read: {os.fsdecode(result.stderr).strip()}")
    return os.fsdecode(result.stdout).removesuffix("\n")


def write_launcher(path: Path) -> None:
    """Replace the launcher in one step, so that Git never finds an incomplete one."""
    new = path.with_suffix(".new")
    new.write_text(LAUNCHER.format(name=path.name), encoding="utf-8")
    new.chmod(0o755)
    new.replace(path)


def enable() -> None:
    """Make Git use the hooks in this clone and all its worktrees."""
    locked_scanner()
    top = scan.git(scan.ROOT, "rev-parse", "--show-toplevel").removesuffix("\n")
    if Path(top) != scan.ROOT:
        raise scan.ScanError(f"{scan.ROOT} is not the top directory of a Git repository")
    git_directory = scan.git(
        scan.ROOT, "rev-parse", "--path-format=absolute", "--git-common-dir"
    ).removesuffix("\n")
    launchers = Path(git_directory) / LAUNCHERS
    current = current_hooks_path()
    if current not in ("", str(launchers)):
        raise scan.ScanError(f"it is already set to {current!a}; unset it first")
    launchers.mkdir(exist_ok=True)
    for name in HOOK_NAMES:
        write_launcher(launchers / name)
    scan.git(scan.ROOT, "config", "--local", "core.hooksPath", str(launchers))


def main() -> int:
    match sys.argv[1:]:
        case ["enable"]:
            try:
                enable()
            except Exception as error:
                print(f"core.hooksPath was not changed: {error}", file=sys.stderr)
                return 2
            print("Git now runs the hooks in .githooks")
            return 0
        case ["pre-commit"]:
            action, address = "commit", None
        case ["pre-push", _, address]:
            action = "push"
        case _:
            print(USAGE, file=sys.stderr)
            return 2
    try:
        findings = run_hook(address)
    except Exception as error:  # an uncaught error would exit with 1, which means findings
        print(f"{action} stopped, the scan could not be completed: {error}", file=sys.stderr)
        return 2
    if not findings:
        return 0
    print(f"{action} stopped, findings: {len(findings)}", file=sys.stderr)
    for finding in findings:
        print(f"  {finding.fingerprint}", file=sys.stderr)
    print('What to do: tools/delivery/README.md, "Local hooks"', file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
