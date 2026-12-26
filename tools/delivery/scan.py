#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Scan commits, a directory or standard input for secrets and sensitive files.

Exit codes: 0 nothing found, 1 findings, 2 the scan could not be completed.
The JSON report names rules and locations only; it never holds a matched value.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RULES = ROOT / "config" / "scanner" / "base.toml"
LOCK = ROOT / "tools" / "delivery" / "tools.lock"
TOOLS = ROOT / ".tools"
PACKAGES = ROOT / ".venv"  # uv installs the locked packages here
PINNED_SCANNER = TOOLS / "bin" / "gitleaks"
ALLOWLIST = ".gitleaksignore"

GITLEAKS_FOUND = 3  # distinct from 1, which Gitleaks also uses for its own errors

# Gitleaks drops every finding on a line with this comment, so the comment itself
# is reported. It is joined here to keep this file and its bytecode free of it.
INLINE_ALLOW = ":".join(("gitleaks", "allow"))
INLINE_ALLOW_RULE = "praxis-inline-allow"

REDACTED_NAME = "(file name redacted)"

# Gitleaks skips a file that looks binary. Empty lines in front move every file
# signature it knows; the one furthest in, for ISO images, is at byte 32769.
TEXT_PREFIX = b"\n" * 33_000

# Merges are compared with their first parent and renames are shown as new files;
# by default Git shows no content for either, which would hide a secret.
LOG_OPTIONS = (
    "--diff-merges=first-parent",
    "--no-renames",
    "--no-ext-diff",
    "--no-textconv",
)

# These override the settings of the scanned repository.
GIT_SETTINGS = (
    ("log.showRoot", "true"),
    ("log.showSignature", "false"),
    ("color.ui", "false"),
    ("color.diff", "false"),
    ("diff.noprefix", "false"),
    ("diff.mnemonicPrefix", "false"),
    ("diff.srcPrefix", "a/"),
    ("diff.dstPrefix", "b/"),
    ("diff.submodule", "short"),
)


class ScanError(Exception):
    """The scan could not be completed."""


@dataclass(frozen=True)
class PathRule:
    rule_id: str
    pattern: re.Pattern[str]
    allowed: tuple[re.Pattern[str], ...]

    def matches(self, path: str) -> bool:
        return bool(self.pattern.search(path)) and not any(
            allowed.search(path) for allowed in self.allowed
        )


@dataclass(frozen=True)
class Finding:
    rule: str
    file: str
    line: int
    commit: str
    fingerprint: str


@dataclass(frozen=True)
class CommitScan:
    commits: int
    commits_with_files: int  # as counted by Gitleaks
    findings: list[Finding]


def escape_name(name: str) -> str:
    """Return a file name as printable ASCII that fits in one line and one table cell."""
    return ascii(name)[1:-1].replace("`", r"\x60").replace("|", r"\x7c")


def make_finding(rule: str, file: str, line: int, commit: str = "") -> Finding:
    # The form that Gitleaks uses, except that an unusual file name is escaped.
    location = f"{escape_name(file)}:{rule}:{line}"
    return Finding(rule, file, line, commit, f"{commit}:{location}" if commit else location)


def load_path_rules() -> list[PathRule]:
    try:
        return [
            PathRule(
                rule["id"],
                re.compile(rule["path"]),
                tuple(re.compile(p) for p in rule.get("allowlist", {}).get("paths", [])),
            )
            for rule in tomllib.loads(RULES.read_text(encoding="utf-8"))["rules"]
            if "path" in rule and "regex" not in rule
        ]
    except (ValueError, KeyError, TypeError, AttributeError, re.error) as error:
        raise ScanError(f"invalid rule file {RULES}: {error!r}") from error


def load_allowlist(source: Path) -> set[str]:
    path = source / ALLOWLIST
    if not path.exists():
        return set()
    lines = (line.strip() for line in path.read_text(encoding="utf-8").splitlines())
    return {line for line in lines if line and not line.startswith("#")}


def is_allowlisted(finding: Finding, allowlist: set[str]) -> bool:
    # An inline allow comment cannot be allowlisted, because nobody can see what it hides.
    return finding.rule != INLINE_ALLOW_RULE and finding.fingerprint in allowlist


def child_environment() -> dict[str, str]:
    """Return an environment in which only this script decides how Git behaves."""
    environment = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    environment |= {
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_COUNT": str(len(GIT_SETTINGS)),
        "GIT_LITERAL_PATHSPECS": "1",
        "GIT_NO_REPLACE_OBJECTS": "1",
        "GIT_TERMINAL_PROMPT": "0",
    }
    for index, (key, value) in enumerate(GIT_SETTINGS):
        environment[f"GIT_CONFIG_KEY_{index}"] = key
        environment[f"GIT_CONFIG_VALUE_{index}"] = value
    return environment


def git(source: Path, *args: str, stdin: str = "", **variables: str) -> str:
    """Run Git in source, with these environment variables added, and return its output."""
    result = subprocess.run(
        ["git", "-C", str(source), *args], input=os.fsencode(stdin), capture_output=True,
        env=child_environment() | variables,
    )  # fmt: skip
    if result.returncode != 0:
        raise ScanError(f"git {args[0]} failed: {os.fsdecode(result.stderr).strip()}")
    return os.fsdecode(result.stdout)


def find_scanner(requested: Path | None) -> Path:
    if requested is None and PINNED_SCANNER.exists():
        requested = PINNED_SCANNER
    # An absolute path is never looked up on PATH.
    name = "gitleaks" if requested is None else str(requested.absolute())
    scanner = shutil.which(name)
    if scanner is None:
        raise ScanError(f"scanner not found: {name}; run tools/delivery/install-tools.sh")
    return Path(scanner).resolve()


def locked_version() -> str:
    try:
        tools = tomllib.loads(LOCK.read_text(encoding="utf-8"))["tool"]
        versions = {tool["version"] for tool in tools if tool["name"] == "gitleaks"}
    except (ValueError, KeyError, TypeError) as error:
        raise ScanError(f"invalid lock file {LOCK}: {error!r}") from error
    if len(versions) != 1:
        raise ScanError(f"{LOCK} must name one gitleaks version")
    return versions.pop()


def scanner_version(scanner: Path) -> str:
    result = subprocess.run([scanner, "version"], capture_output=True, text=True, timeout=30)
    version = result.stdout.strip()
    if result.returncode != 0 or not version:
        raise ScanError(f"{scanner} does not report its version")
    return version


def is_pinned(scanner: Path) -> bool:
    """Tell whether this is the installed scanner in the version that is locked now."""
    return scanner == PINNED_SCANNER.resolve() and scanner_version(scanner) == locked_version()


def report_scanner(scanner: Path) -> None:
    if is_pinned(scanner):
        print(f"scanner: {scanner} (pinned)", file=sys.stderr)
    else:
        print(
            f"WARNING: scanner {scanner} is not the pinned one; "
            "this result is not qualified evidence",
            file=sys.stderr,
        )


def run_gitleaks(scanner: Path, source: Path, *mode: str) -> tuple[list[Finding], str]:
    """Return the findings and the log of Gitleaks.

    It runs inside source, so that reported paths are relative to it.
    """
    with tempfile.TemporaryDirectory(prefix="praxis-scan-") as temporary:
        report = Path(temporary) / "report.json"
        command = [
            str(scanner), "detect", "--source", ".", "--config", str(RULES),
            "--redact", "--no-banner", "--exit-code", str(GITLEAKS_FOUND),
            "--report-format", "json", "--report-path", str(report), *mode,
        ]  # fmt: skip
        result = subprocess.run(
            command, cwd=source, capture_output=True, stdin=subprocess.DEVNULL,
            env=child_environment(),
        )  # fmt: skip
        if result.returncode not in (0, GITLEAKS_FOUND) or not report.exists():
            details = os.fsdecode(result.stderr).strip()
            raise ScanError(f"gitleaks exited with {result.returncode}: {details}")
        entries = json.loads(report.read_text(encoding="utf-8")) or []
    if bool(entries) != (result.returncode == GITLEAKS_FOUND):
        raise ScanError("gitleaks exit code and report disagree")
    # scan_paths is the only authority for path-only rules; it also covers empty files.
    path_rule_ids = {rule.rule_id for rule in load_path_rules()}
    try:
        findings = [
            make_finding(e["RuleID"], e["File"], e["StartLine"], e["Commit"])
            for e in entries
            if e["RuleID"] not in path_rule_ids
        ]
    except (KeyError, TypeError) as error:
        raise ScanError(f"unexpected gitleaks report: {error!r}") from error
    return findings, os.fsdecode(result.stderr)


def scan_contents(scanner: Path, contents: Iterable[tuple[str, bytes]]) -> list[Finding]:
    """Scan named contents as text, whatever file type they look like."""
    findings = []
    marker = INLINE_ALLOW.encode()
    with tempfile.TemporaryDirectory(prefix="praxis-content-") as temporary:
        # A subdirectory, so that Gitleaks does not load an allowlist from the contents.
        tree = Path(temporary) / "tree"
        tree.mkdir()
        for name, content in contents:
            if marker in content:
                line = content[: content.index(marker)].count(b"\n") + 1
                findings.append(make_finding(INLINE_ALLOW_RULE, name, line))
            copy = tree / name
            copy.parent.mkdir(parents=True, exist_ok=True)
            copy.write_bytes(TEXT_PREFIX + content)
        matches, _ = run_gitleaks(scanner, Path(temporary), "--no-git")
        for found in matches:
            name = found.file.removeprefix("tree/")
            # A rule that also matches the empty lines in front starts before line 1.
            line = max(1, found.line - len(TEXT_PREFIX))
            findings.append(make_finding(found.rule, name, line))
    return findings


def redact_names(scanner: Path, findings: list[Finding]) -> list[Finding]:
    """Replace every file name that itself holds a secret, so that it can be reported."""
    names = sorted({finding.file for finding in findings})
    contents = (
        (str(index), os.fsencode(f"{name}\n{escape_name(name)}\n"))
        for index, name in enumerate(names)
    )
    unsafe = {names[int(found.file)] for found in scan_contents(scanner, contents)}
    return [
        make_finding(finding.rule, REDACTED_NAME, finding.line, finding.commit)
        if finding.file in unsafe
        else finding
        for finding in findings
    ]


def scan_paths(rules: list[PathRule], paths: Iterable[tuple[str, str]]) -> list[Finding]:
    return [
        make_finding(rule.rule_id, path, 0, commit)
        for commit, path in paths
        for rule in rules
        if rule.matches(path)
    ]


def check_complete(source: Path) -> None:
    if git(source, "rev-parse", "--is-shallow-repository").strip() != "false":
        raise ScanError("the repository is a shallow clone; fetch the full history first")


def resolve_revisions(source: Path, text: str) -> list[str]:
    """Turn a revision or range into commit IDs, so that every step scans the same commits."""
    if text.startswith("-"):
        raise ScanError(f"not a revision range: {text}")
    check_complete(source)
    revisions = []
    for name in git(source, "rev-parse", "--revs-only", text, "--").split():
        excluded = "^" if name.startswith("^") else ""
        commit = git(source, "rev-parse", "--verify", f"{name.removeprefix('^')}^{{commit}}")
        revisions.append(excluded + commit.strip())
    if not revisions:
        raise ScanError(f"not a revision range: {text}")
    return revisions


def commit_paths(
    source: Path, revisions: list[str], *options: str
) -> Iterator[tuple[str, str]]:
    """Yield (commit, path) for every file that a commit adds or changes."""
    output = git(
        source, "log", *LOG_OPTIONS, *options, "--name-only", "--diff-filter=d", "-z",
        "--format=tformat:commit:%H", *revisions, "--",
    )  # fmt: skip
    commit = ""
    for token in output.split("\0"):
        token = token.strip("\n")
        header = re.fullmatch(r"commit:([0-9a-f]{40,64})", token)
        if header:
            commit = header[1]
        elif token:
            yield commit, token


def scan_inline_allow(source: Path, revisions: list[str]) -> list[Finding]:
    """Report added lines that hold the comment with which Gitleaks drops findings."""
    findings = []
    for commit, path in commit_paths(source, revisions, "--text", f"-G{INLINE_ALLOW}"):
        patch = git(
            source, "show", *LOG_OPTIONS, "--text", "-U0", "--format=", commit, "--", path
        )
        if not patch:
            raise ScanError(f"cannot read a changed file in {commit}")
        if any(line.startswith("+") and INLINE_ALLOW in line for line in patch.split("\n")):
            findings.append(make_finding(INLINE_ALLOW_RULE, path, 0, commit))
    return findings


def commit_messages(source: Path, revisions: list[str]) -> dict[str, str]:
    output = git(source, "log", "-z", "--format=tformat:%H%n%B", *revisions, "--")
    entries = (entry.partition("\n") for entry in output.split("\0") if entry)
    return {commit: message for commit, _, message in entries}


def read_tags(source: Path, kind: str, name: str) -> tuple[dict[str, str], str]:
    """Follow annotated tags from an object of this kind.

    Return the content of each tag on the way and the name of the object at the end.
    """
    contents = {}
    while kind == "tag":  # a tag can point at another tag
        contents[name] = git(source, "cat-file", "tag", name)
        header = contents[name].partition("\n\n")[0].strip()
        fields = dict(line.split(" ", 1) for line in header.split("\n"))
        kind, name = fields["type"], fields["object"]
    return contents, name


def tag_messages(source: Path, commits: Iterable[str]) -> dict[str, str]:
    """Return the content of every annotated tag that points at one of the commits."""
    messages = {}
    refs = git(source, "for-each-ref", "--format=%(objecttype) %(objectname)", "refs/tags")
    for ref in refs.splitlines():
        contents, target = read_tags(source, *ref.split())
        if target in commits:
            messages |= contents
    return messages


def scan_messages(
    scanner: Path, commits: dict[str, str], tags: dict[str, str]
) -> list[Finding]:
    """Scan the messages of commits and the contents of tags, both by object name."""
    contents = ((name, os.fsencode(text)) for name, text in (commits | tags).items())
    return [
        make_finding(
            found.rule,
            "(tag message)" if found.file in tags else "(commit message)",
            found.line,
            found.file,
        )
        for found in scan_contents(scanner, contents)
    ]


def check_coverage(log: str, expected: int) -> None:
    """Compare the commit count of Gitleaks with the number it must have scanned."""
    counted = re.search(r"(\d+) commits scanned", log)
    if counted is None:
        raise ScanError("gitleaks did not report how many commits it scanned")
    if int(counted[1]) != expected:
        raise ScanError(f"gitleaks scanned {counted[1]} of {expected} commits that have files")


def scan_commits(
    scanner: Path, rules: list[PathRule], source: Path, revisions: list[str]
) -> CommitScan:
    """Scan the commits that git log selects with these revisions."""
    commits = commit_messages(source, revisions)
    print(f"scanning {len(commits)} commits", file=sys.stderr)
    paths = list(commit_paths(source, revisions))
    log_options = " ".join((*LOG_OPTIONS, "--text", *revisions, "--"))
    findings, log = run_gitleaks(scanner, source, f"--log-opts={log_options}")
    # Gitleaks does not count a commit that adds and changes no file.
    commits_with_files = len({commit for commit, _ in paths})
    check_coverage(log, commits_with_files)
    findings += scan_inline_allow(source, revisions)
    findings += scan_messages(scanner, commits, tag_messages(source, commits))
    findings += scan_paths(rules, paths)
    return CommitScan(len(commits), commits_with_files, findings)


def directory_files(source: Path) -> list[str]:
    """List all files, except Git's own data and what this repository installs in itself.

    A symbolic link to a directory counts as a file, because it is not followed.
    """

    def stop(error: OSError) -> None:
        raise error

    names = []
    for folder, directories, files in os.walk(source, onerror=stop):
        directories[:] = [
            d for d in directories if d != ".git" and Path(folder, d) not in (TOOLS, PACKAGES)
        ]
        links = [d for d in directories if Path(folder, d).is_symlink()]
        names += [Path(folder, name).relative_to(source).as_posix() for name in files + links]
    return names


def read_file(path: Path) -> bytes:
    if path.is_symlink():
        return os.fsencode(os.readlink(path))
    return path.read_bytes() if path.is_file() else b""  # a pipe or socket has no content


def scan_directory(scanner: Path, rules: list[PathRule], source: Path) -> list[Finding]:
    if not source.is_dir():
        raise ScanError(f"not a directory: {source}")
    names = directory_files(source)
    return [
        *scan_contents(scanner, ((name, read_file(source / name)) for name in names)),
        *scan_paths(rules, (("", name) for name in names)),
    ]


def parse_arguments() -> argparse.Namespace:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--report", type=Path, required=True, help="JSON report to write")
    common.add_argument("--scanner", type=Path, help="Gitleaks program to use")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    modes = parser.add_subparsers(dest="mode", required=True)
    commits = modes.add_parser("range", parents=[common], help="scan every commit in a range")
    commits.add_argument("revisions", help="for example main..HEAD")
    commits.add_argument("--source", type=Path, default=Path("."), help="Git repository")
    directory = modes.add_parser("dir", parents=[common], help="scan the files in a directory")
    directory.add_argument("source", type=Path)
    modes.add_parser("stdin", parents=[common], help="scan standard input")
    return parser.parse_args()


def write_new_file(path: Path, text: str) -> None:
    """Write a file that must not exist yet, and leave nothing behind on failure."""
    file = path.open("x", encoding="utf-8")
    try:
        with file as output:
            output.write(text)
    except BaseException:
        path.unlink()
        raise


def run(args: argparse.Namespace) -> list[Finding]:
    args.report.unlink(missing_ok=True)  # never leave an older result behind
    scanner = find_scanner(args.scanner)
    report_scanner(scanner)
    rules = load_path_rules()
    allowlist: set[str] = set()
    if args.mode == "stdin":
        findings = scan_contents(scanner, [("stdin", sys.stdin.buffer.read())])
    else:
        source = args.source.resolve()
        if args.mode == "range":
            revisions = resolve_revisions(source, args.revisions)
            findings = scan_commits(scanner, rules, source, revisions).findings
        else:
            findings = scan_directory(scanner, rules, source)
        allowlist = load_allowlist(source)
    findings = [finding for finding in findings if not is_allowlisted(finding, allowlist)]
    findings = redact_names(scanner, findings)
    report = json.dumps([vars(finding) for finding in findings], indent=2)
    write_new_file(args.report, report + "\n")
    return findings


def main() -> int:
    args = parse_arguments()
    try:
        findings = run(args)
    except Exception as error:  # an uncaught error would exit with 1, which means findings
        print(f"scan failed: {error}", file=sys.stderr)
        return 2
    for finding in findings:
        # !a escapes control characters in names that come from the scanned content.
        print(
            f"{finding.rule}: {finding.file!a} line {finding.line} {finding.commit}".rstrip(),
            file=sys.stderr,
        )
    print(f"findings: {len(findings)}", file=sys.stderr)
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
