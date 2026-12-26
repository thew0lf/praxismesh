# SPDX-License-Identifier: Apache-2.0
"""Tests for build task D01: pinned delivery tools and shared scanner rules."""

import hashlib
import http.client
import io
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import tomllib
import unittest
from pathlib import Path
from unittest import mock

from fixtures.secrets import synthetic
from support import (
    DELIVERY,
    ROOT,
    RepositoryTest,
    TemporaryDirectoryTest,
    failing_writes,
    write_changed_scanner,
)

INSTALLER = DELIVERY / "install-tools.sh"
SCANNER = DELIVERY / "scan.py"
LOCK = DELIVERY / "tools.lock"
RULES = ROOT / "config" / "scanner" / "base.toml"

sys.path.insert(0, str(DELIVERY))
import install_tools  # noqa: E402
import scan  # noqa: E402
from check_workflows import Parser  # noqa: E402

# A scanner that finds nothing: it writes an empty report to the requested path.
STUB_SCANNER = """#!/bin/sh
if [ "$1" = version ]; then echo "VERSION"; exit; fi
while [ "$1" != --report-path ]; do shift; done
echo '[]' > "$2"
"""


class InstallToolsTest(TemporaryDirectoryTest):
    def setUp(self) -> None:
        super().setUp()
        self.dest = self.tmp / "installed" / "bin"

    def lock_entry(self, name: str, **changes: object) -> str:
        """Build an archive with a small program and return its lock entry."""
        program = b"#!/bin/sh\necho 1.2.3\n"
        archive = self.tmp / f"{name}.tar.gz"
        with tarfile.open(archive, "w:gz") as tar:
            member = tarfile.TarInfo(name)
            member.size = len(program)
            tar.addfile(member, io.BytesIO(program))
        entry = {
            "name": name,
            "version": "1.2.3",
            "platform": f"{platform.system().lower()}-{platform.machine()}",
            "url": archive.as_uri(),
            "sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
            "member": name,
            "version_args": ["version"],
        } | changes
        lines = [f"{field} = {json.dumps(value)}" for field, value in entry.items()]
        return "\n".join(["[[tool]]", *lines, ""])

    def write_lock(self, *entries: str) -> Path:
        lock = self.tmp / "tools.lock"
        lock.write_text("\n".join(entries), encoding="utf-8")
        return lock

    def install(self, *entries: str) -> subprocess.CompletedProcess[str]:
        return self.run_installer("--lock", str(self.write_lock(*entries)))

    def run_installer(self, *args: str) -> subprocess.CompletedProcess[str]:
        command = ["bash", str(INSTALLER), "--dest", str(self.dest), *args]
        return subprocess.run(command, capture_output=True, text=True)

    def assert_nothing_installed(
        self, result: subprocess.CompletedProcess[str], reason: str
    ) -> None:
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(reason, result.stderr)
        self.assertFalse(self.dest.exists())

    def test_D01_P1_tools_install_and_report_locked_versions(self) -> None:
        result = self.install(self.lock_entry("alpha"), self.lock_entry("beta"))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual({"alpha", "beta"}, {path.name for path in self.dest.iterdir()})
        for name in ("alpha", "beta"):
            self.assertIn(f"installed {name} 1.2.3", result.stdout)
            version = subprocess.run([self.dest / name], capture_output=True, text=True)
            self.assertEqual(version.stdout.strip(), "1.2.3")

    @unittest.skipUnless(
        os.environ.get("PRAXIS_NETWORK_TESTS") == "1",
        "needs network access to install the real tools; set PRAXIS_NETWORK_TESTS=1",
    )
    def test_D01_P1_real_tools_install_from_the_repository_lock(self) -> None:
        result = self.run_installer()
        self.assertEqual(result.returncode, 0, result.stderr)
        for tool in tomllib.loads(LOCK.read_text(encoding="utf-8"))["tool"]:
            self.assertIn(f"installed {tool['name']} {tool['version']}", result.stdout)

    def test_D01_P1_review_records_match_the_lock(self) -> None:
        text = (ROOT / "supply-chain" / "reviews.yaml").read_text(encoding="utf-8")
        fields = ("name", "platform", "version", "sha256", "source")
        records = [
            tuple(record[field] for field in fields)
            for record in Parser(text).document()["reviews"]
            if record["use"] == "tool"
        ]
        entries = [
            (tool["name"], tool["platform"], tool["version"], tool["sha256"], tool["url"])
            for lock in (LOCK, DELIVERY / "supply-chain-tools.lock")
            for tool in tomllib.loads(lock.read_text(encoding="utf-8"))["tool"]
        ]
        self.assertEqual(sorted(records), sorted(entries))

    def test_D01_P1_repository_lock_is_complete_for_each_supported_machine(self) -> None:
        versions = set()
        for machine, archive in (("x86_64", "x64"), ("aarch64", "arm64")):
            with (
                self.subTest(machine),
                mock.patch("platform.system", return_value="Linux"),
                mock.patch("platform.machine", return_value=machine),
            ):
                [tool] = install_tools.load_lock(LOCK)  # refuses an entry without a checksum
                self.assertEqual(tool.name, "gitleaks")
                self.assertTrue(tool.url.endswith(f"_{tool.version}_linux_{archive}.tar.gz"))
                versions.add(tool.version)
        self.assertEqual(len(versions), 1)

    def test_D01_P1_entry_for_this_machine_is_installed(self) -> None:
        # The other entry has the wrong checksum, so using it would fail.
        other = self.lock_entry("alpha", platform="other-machine", sha256="0" * 64)
        own = self.lock_entry("alpha")  # built last, because both use the same archive
        for name, entries in {"last": (other, own), "first": (own, other)}.items():
            with self.subTest(name):
                result = self.install(*entries)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.count("installed alpha 1.2.3"), 1)

    def test_D01_N1_two_entries_for_one_machine_install_nothing(self) -> None:
        result = self.install(self.lock_entry("alpha"), self.lock_entry("alpha"))
        self.assert_nothing_installed(result, "alpha: more than one entry for")

    def test_D01_N1_missing_checksum_for_another_machine_installs_nothing(self) -> None:
        other = self.lock_entry("alpha", platform="other-machine", sha256="")
        result = self.install(self.lock_entry("alpha"), other)
        self.assert_nothing_installed(result, "alpha: no SHA-256 is recorded")

    def test_D01_N1_altered_checksum_installs_nothing(self) -> None:
        altered = self.lock_entry("beta", sha256="0" * 64)
        result = self.install(self.lock_entry("alpha"), altered)
        self.assert_nothing_installed(result, "beta: checksum mismatch")

    def test_D01_N1_missing_checksum_installs_nothing(self) -> None:
        unrecorded = self.lock_entry("beta", sha256="")
        result = self.install(self.lock_entry("alpha"), unrecorded)
        self.assert_nothing_installed(result, "beta: no SHA-256 is recorded")

    def test_D06_N10_tool_without_a_recorded_release_installs_nothing(self) -> None:
        for reason, changes in {
            "beta: no SHA-256 is recorded": {"version": "", "url": "", "sha256": ""},
            "beta: no version is recorded": {"version": ""},
            "beta: the address must start with": {"url": ""},
        }.items():
            with self.subTest(reason):
                result = self.install(
                    self.lock_entry("alpha"), self.lock_entry("beta", **changes)
                )
                self.assert_nothing_installed(result, reason)

    def test_D01_N1_missing_platform_entry_installs_nothing(self) -> None:
        other = self.lock_entry("beta", platform="other-machine")
        result = self.install(self.lock_entry("alpha"), other)
        self.assert_nothing_installed(result, "no entry for")

    def test_D01_N1_unexpected_version_installs_nothing(self) -> None:
        other = self.lock_entry("beta", version="1.2.4")
        result = self.install(self.lock_entry("alpha"), other)
        self.assert_nothing_installed(result, "beta: the program does not report version")

    def test_D01_N1_target_that_cannot_be_replaced_leaves_the_others_unchanged(self) -> None:
        (self.dest / "beta").mkdir(parents=True)
        (self.dest / "alpha").write_text("previous", encoding="utf-8")
        result = self.install(self.lock_entry("alpha"), self.lock_entry("beta"))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("nothing was installed", result.stderr)
        self.assertNotIn("installed", result.stdout)
        self.assertEqual((self.dest / "alpha").read_text(encoding="utf-8"), "previous")

    def test_D01_N1_failure_during_replacement_restores_the_previous_state(self) -> None:
        tools = install_tools.load_lock(
            self.write_lock(self.lock_entry("alpha"), self.lock_entry("beta"))
        )
        replace = os.replace

        def fail_for_beta(source: Path, target: Path) -> None:
            if target.name == "beta":
                raise OSError("synthetic failure")
            replace(source, target)

        with mock.patch("os.replace", fail_for_beta):
            with self.subTest("new directory"):
                with self.assertRaisesRegex(OSError, "synthetic failure"):
                    install_tools.install(tools, self.dest)
                self.assertFalse(self.dest.exists())
            with self.subTest("existing program"):
                self.dest.mkdir(parents=True)
                (self.dest / "alpha").write_text("previous", encoding="utf-8")
                with self.assertRaisesRegex(OSError, "synthetic failure"):
                    install_tools.install(tools, self.dest)
                self.assertEqual([path.name for path in self.dest.iterdir()], ["alpha"])
                self.assertEqual((self.dest / "alpha").read_text(encoding="utf-8"), "previous")

    def test_D01_N1_malformed_lock_installs_nothing(self) -> None:
        cases = {
            "each tool must be a [[tool]] table": '[tool]\nname = "alpha"\n',
            "version_args has the wrong type": self.lock_entry("alpha", version_args=[1]),
            "missing or unknown lock fields": '[[tool]]\nname = "alpha"\n',
        }
        for reason, content in cases.items():
            with self.subTest(reason):
                result = self.install(content)
                self.assert_nothing_installed(result, reason)
                self.assertNotIn("Traceback", result.stderr)

    def test_D01_N1_truncated_download_installs_nothing(self) -> None:
        tools = install_tools.load_lock(self.write_lock(self.lock_entry("alpha")))
        response = mock.MagicMock()
        response.__enter__.return_value.read.side_effect = http.client.IncompleteRead(b"part")
        with mock.patch("urllib.request.urlopen", return_value=response):
            with self.assertRaisesRegex(install_tools.InstallError, "alpha: download failed"):
                install_tools.install(tools, self.dest)
        self.assertFalse(self.dest.exists())


class ScanTest(RepositoryTest):
    def setUp(self) -> None:
        super().setUp()
        self.report = self.tmp / "report.json"

    def scan(
        self, *args: str, stdin: str = "", script: Path = SCANNER, cwd: Path = ROOT,
        variables: dict[str, str] | None = None,
    ) -> subprocess.CompletedProcess[str]:  # fmt: skip
        return subprocess.run(
            [sys.executable, str(script), *args, "--report", str(self.report)],
            input=stdin, capture_output=True, text=True, cwd=cwd,
            env=os.environ | (variables or {}),
        )  # fmt: skip

    def scan_range(self, revisions: str, **variables: str) -> subprocess.CompletedProcess[str]:
        return self.scan(
            "range", revisions, "--source", str(self.source), variables=variables
        )

    def write_stub(self, path: Path, version: str = "0.0.0") -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(STUB_SCANNER.replace("VERSION", version), encoding="utf-8")
        path.chmod(0o755)

    def copy_checkout(self) -> Path:
        """Copy the scan script, rules and lock to another root and return the script."""
        checkout = self.tmp / "checkout"
        for original in (SCANNER, RULES, LOCK):
            copy = checkout / original.relative_to(ROOT)
            copy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(original, copy)
        return checkout / SCANNER.relative_to(ROOT)

    def findings(self, result: subprocess.CompletedProcess[str]) -> list[dict[str, object]]:
        """Return the reported findings, after checking that the scan completed."""
        self.assertIn(result.returncode, (0, 1), result.stderr)
        findings = json.loads(self.report.read_text(encoding="utf-8"))
        self.assertEqual(result.returncode, 1 if findings else 0)
        return findings

    def files(self, result: subprocess.CompletedProcess[str]) -> set[object]:
        return {finding["file"] for finding in self.findings(result)}

    def test_D01_N2_clean_content_has_no_findings(self) -> None:
        self.start_repository()
        self.assertEqual(self.findings(self.scan_range("HEAD")), [])
        self.assertEqual(self.findings(self.scan("dir", str(self.source))), [])
        self.assertEqual(self.findings(self.scan("stdin", stdin="synthetic\n")), [])

    def test_D01_N2_credential_is_found_in_directory_and_stdin(self) -> None:
        content = f"value = {synthetic.credential()}\n"
        self.write("notes.txt", content)
        self.assertEqual(self.files(self.scan("dir", str(self.source))), {"notes.txt"})
        self.assertTrue(self.findings(self.scan("stdin", stdin=content)))

    def test_D01_N2_credential_in_the_target_of_a_directory_link_is_found(self) -> None:
        value = synthetic.credential()
        (self.source / value).mkdir()
        (self.source / "linked").symlink_to(value)
        self.assertEqual(self.files(self.scan("dir", str(self.source))), {"linked"})

    def test_D01_N2_credential_is_found_anywhere_in_long_stdin(self) -> None:
        # Offsets around 10,000 bytes, the block size Gitleaks uses for a pipe.
        for offset in (9_980, 10_000, 65_520):
            with self.subTest(offset=offset):
                content = "x" * (offset - 1) + "\n" + synthetic.credential() + "\n"
                self.assertTrue(self.findings(self.scan("stdin", stdin=content)))

    def test_D01_N2_credential_removed_by_a_later_commit_is_found(self) -> None:
        base = self.start_repository()
        self.write("notes.txt", f"value = {synthetic.credential()}\n")
        added = self.commit("add")
        self.write("notes.txt", "clean\n")
        self.commit("remove")
        findings = self.findings(self.scan_range(f"{base}..HEAD"))
        self.assertEqual({finding["commit"] for finding in findings}, {added})

    def test_D01_N2_credential_added_by_a_merge_commit_is_found(self) -> None:
        self.start_repository()
        self.git("checkout", "--quiet", "-b", "side")
        self.write("side.txt", "side\n")
        self.commit("side")
        self.git("checkout", "--quiet", "main")
        self.write("main.txt", "main\n")
        self.commit("main")
        self.git("merge", "--quiet", "--no-commit", "--no-ff", "side")
        self.write("notes.txt", f"value = {synthetic.credential()}\n")
        self.commit("merge")
        self.assertEqual(self.files(self.scan_range("HEAD")), {"notes.txt"})

    def test_D01_N2_credential_hidden_by_git_attributes_is_found(self) -> None:
        self.start_repository()
        self.write(".gitattributes", "*.txt -diff\n")
        self.write("notes.txt", f"value = {synthetic.credential()}\n")
        self.commit("add")
        self.assertEqual(self.files(self.scan_range("HEAD")), {"notes.txt"})

    def test_D01_N2_credential_with_an_inline_allow_comment_is_not_clean(self) -> None:
        base = self.start_repository()
        content = f"first\nvalue = {synthetic.credential()} # {scan.INLINE_ALLOW}\n"
        self.write("notes.txt", content)
        self.commit("add")
        self.write("notes.txt", "clean\n")
        self.commit("remove")
        rule = scan.INLINE_ALLOW_RULE
        findings = self.findings(self.scan_range(f"{base}..HEAD"))
        self.assertIn((rule, "notes.txt"), [(f["rule"], f["file"]) for f in findings])

        self.write("notes.txt", content)
        for args in (("dir", str(self.source)), ("stdin",)):
            with self.subTest(args[0]):
                findings = self.findings(self.scan(*args, stdin=content))
                self.assertIn((rule, 2), [(f["rule"], f["line"]) for f in findings])

    def test_D01_N2_credential_in_a_commit_message_is_found(self) -> None:
        base = self.start_repository()
        self.write("notes.txt", "clean\n")
        commit = self.commit(f"add {synthetic.credential()}")
        findings = self.findings(self.scan_range(f"{base}..HEAD"))
        self.assertEqual(
            {(f["file"], f["commit"]) for f in findings}, {("(commit message)", commit)}
        )

    def test_D01_N2_credential_in_an_annotated_tag_message_is_found(self) -> None:
        self.start_repository()
        self.git("tag", "--annotate", "--message", synthetic.credential(), "release")
        tag = self.git("rev-parse", "refs/tags/release")
        findings = self.findings(self.scan_range("HEAD"))
        self.assertEqual({(f["file"], f["commit"]) for f in findings}, {("(tag message)", tag)})

    def test_D01_N2_content_that_looks_binary_is_scanned(self) -> None:
        content = f"%PDF-1.7\nvalue = {synthetic.credential()}\n"
        self.write("notes.txt", content)
        for args in (("dir", str(self.source)), ("stdin",)):
            with self.subTest(args[0]):
                findings = self.findings(self.scan(*args, stdin=content))
                self.assertEqual({finding["line"] for finding in findings}, {2})

    def test_D01_N2_repository_settings_cannot_hide_the_first_commit(self) -> None:
        self.git("init", "--quiet", "--initial-branch=main")
        self.git("config", "log.showRoot", "false")
        self.write("notes.txt", f"value = {synthetic.credential()}\n")
        self.write(".env")
        self.commit("start")
        self.assertEqual(self.files(self.scan_range("HEAD")), {"notes.txt", ".env"})

    def test_D01_N2_replaced_commit_is_scanned_as_it_was(self) -> None:
        base = self.start_repository()
        self.write("notes.txt", f"value = {synthetic.credential()}\n")
        added = self.commit("add")
        self.git("replace", added, base)
        self.assertEqual(self.files(self.scan_range("HEAD")), {"notes.txt"})

    def test_D01_N2_inherited_git_variables_do_not_select_the_repository(self) -> None:
        self.start_repository()
        other = self.tmp / "other"
        self.git("clone", "--quiet", str(self.source), str(other))
        self.write("notes.txt", f"value = {synthetic.credential()}\n")
        self.commit("add")
        result = self.scan_range("HEAD", GIT_DIR=str(other / ".git"))
        self.assertEqual(self.files(result), {"notes.txt"})

    def test_D01_N2_revision_text_always_names_the_same_commits(self) -> None:
        self.start_repository()
        self.write("main", "a file named like the branch\n")
        self.write("notes.txt", f"value = {synthetic.credential()}\n")
        self.commit("second commit")
        for revision in (":/second commit", "main"):
            with self.subTest(revision):
                result = self.scan("range", revision, cwd=self.source)
                self.assertEqual(self.files(result), {"notes.txt"})

    def test_D01_N2_shallow_clone_is_an_error(self) -> None:
        self.start_repository()
        self.git("branch", "base")
        self.write("notes.txt", f"value = {synthetic.credential()}\n")
        self.commit("add")
        self.write("notes.txt", "clean\n")
        self.commit("remove")
        clone = str(self.tmp / "clone")
        self.git("init", "--quiet", "--bare", clone)
        self.git(
            "-C", clone, "fetch", "--quiet", "--depth=1", self.source.as_uri(),
            "base:refs/heads/base", "main:refs/heads/end",
        )  # fmt: skip
        result = self.scan("range", "base..end", "--source", clone)
        self.assertEqual(result.returncode, 2)
        self.assertIn("shallow clone; fetch the full history", result.stderr)

    def test_D01_N2_selected_scanner_is_used_and_reported_as_not_pinned(self) -> None:
        self.write_stub(self.tmp / "gitleaks")
        result = self.scan(
            "stdin", "--scanner", "./gitleaks", stdin=synthetic.credential(), cwd=self.tmp
        )
        self.assertEqual(self.findings(result), [])  # the stub finds nothing
        self.assertIn(f"WARNING: scanner {self.tmp / 'gitleaks'} is not the pinned", result.stderr)

    def test_D01_N2_installed_scanner_is_reported_as_pinned(self) -> None:
        script = self.copy_checkout()
        pinned = self.tmp / "checkout" / ".tools" / "bin" / "gitleaks"
        tools = tomllib.loads(LOCK.read_text(encoding="utf-8"))["tool"]
        self.write_stub(pinned, next(t["version"] for t in tools if t["name"] == "gitleaks"))
        result = self.scan("stdin", script=script)
        self.assertEqual(self.findings(result), [])
        self.assertIn(f"scanner: {pinned} (pinned)", result.stderr)
        self.assertNotIn("WARNING", result.stderr)

    def test_D01_N2_installed_scanner_in_another_version_is_not_pinned(self) -> None:
        script = self.copy_checkout()
        installed = self.tmp / "checkout" / ".tools" / "bin" / "gitleaks"
        self.write_stub(installed, "0.0.0")
        result = self.scan("stdin", script=script)
        self.assertEqual(self.findings(result), [])
        self.assertIn(f"WARNING: scanner {installed} is not the pinned", result.stderr)

    def test_D01_N2_range_with_commits_missed_by_gitleaks_is_an_error(self) -> None:
        self.start_repository()
        self.write("notes.txt", "clean\n")
        self.commit("second")
        scanner = self.tmp / "gitleaks"
        write_changed_scanner(
            scanner, 'args = [re.sub("(--log-opts=).*", r"\\1--max-count=1", a) for a in args]'
        )
        result = self.scan(
            "range", "HEAD", "--source", str(self.source), "--scanner", str(scanner)
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("gitleaks scanned 1 of 2 commits", result.stderr)
        self.assertFalse(self.report.exists())

    def test_D01_N2_failed_write_leaves_no_report(self) -> None:
        arguments = ["scan.py", "dir", str(self.source), "--report", str(self.report)]
        with mock.patch.object(sys, "argv", arguments), failing_writes():
            self.assertEqual(scan.main(), 2)
        self.assertFalse(self.report.exists())

    def test_D01_N2_malformed_rule_file_is_an_error(self) -> None:
        script = self.copy_checkout()
        stub = self.tmp / "gitleaks"
        self.write_stub(stub)
        rules = self.tmp / "checkout" / RULES.relative_to(ROOT)
        for name, content in {
            "invalid pattern": "[[rules]]\nid = 'broken'\npath = '('\n",
            "missing id": "[[rules]]\npath = 'x'\n",
            "no rules": "title = 'empty'\n",
        }.items():
            with self.subTest(name):
                rules.write_text(content, encoding="utf-8")
                result = self.scan("stdin", "--scanner", str(stub), script=script)
                self.assertEqual(result.returncode, 2)
                self.assertIn("scan failed: invalid rule file", result.stderr)

    def test_D01_N2_incomplete_scan_is_an_error_not_a_pass(self) -> None:
        self.start_repository()
        self.report.write_text("[]\n", encoding="utf-8")
        cases = {
            "unknown revision": ("range", "missing..HEAD", "--source", str(self.source)),
            "missing directory": ("dir", str(self.tmp / "missing")),
            "missing scanner": ("stdin", "--scanner", str(self.tmp / "missing")),
        }
        for name, args in cases.items():
            with self.subTest(name):
                result = self.scan(*args)
                self.assertEqual(result.returncode, 2)
                self.assertIn("scan failed", result.stderr)
                self.assertFalse(self.report.exists())

    def test_D01_N3_sensitive_files_are_found_by_path(self) -> None:
        self.start_repository()
        for path in synthetic.SENSITIVE_PATHS + synthetic.ORDINARY_PATHS:
            self.write(path)  # empty: only the path can give them away
        self.commit("add")
        expected = set(synthetic.SENSITIVE_PATHS)
        self.assertEqual(self.files(self.scan("dir", str(self.source))), expected)
        self.assertEqual(self.files(self.scan_range("HEAD")), expected)

    def test_D01_N3_only_the_installed_files_of_this_repository_are_left_out(self) -> None:
        script = self.copy_checkout()
        checkout = self.tmp / "checkout"
        for name in (".tools", ".venv", "other/.tools", "other/.venv"):
            (checkout / name).mkdir(parents=True)
            (checkout / name / ".env").touch()
        self.write_stub(self.tmp / "gitleaks")  # only the path can give the files away
        result = self.scan(
            "dir", str(checkout), "--scanner", str(self.tmp / "gitleaks"), script=script
        )
        self.assertEqual(self.files(result), {"other/.tools/.env", "other/.venv/.env"})

    def test_D01_N3_renaming_a_file_to_a_sensitive_path_is_found(self) -> None:
        base = self.start_repository()
        self.git("mv", "README.md", ".env")
        self.commit("rename")
        self.assertEqual(self.files(self.scan_range(f"{base}..HEAD")), {".env"})

    def test_D01_N4_allowlist_covers_one_finding_file_and_commit(self) -> None:
        self.start_repository()
        content = f"value = {synthetic.credential()}\n"
        self.write("fixtures/sample.txt", content)
        self.write("fixtures/.env")
        self.commit("add fixtures")
        findings = self.findings(self.scan_range("HEAD"))
        self.assertEqual(
            {finding["file"] for finding in findings},
            {"fixtures/sample.txt", "fixtures/.env"},
        )
        fingerprints = "\n".join(finding["fingerprint"] for finding in findings)
        self.write(".gitleaksignore", f"# synthetic fixtures\n{fingerprints}\n")
        self.assertEqual(self.findings(self.scan_range("HEAD")), [])

        self.write("other/sample.txt", content)
        self.write("other/.env")
        self.git("add", "--force", "other")
        self.git("commit", "--quiet", "--message", "same content at another path")
        self.assertEqual(
            self.files(self.scan_range("HEAD")), {"other/sample.txt", "other/.env"}
        )

    def test_D01_N4_allowlist_covers_one_finding_in_a_directory(self) -> None:
        content = f"value = {synthetic.credential()}\n"
        self.write("sample.txt", content)
        findings = self.findings(self.scan("dir", str(self.source)))
        fingerprints = "\n".join(str(finding["fingerprint"]) for finding in findings)
        self.write(".gitleaksignore", f"{fingerprints}\n")
        self.assertEqual(self.findings(self.scan("dir", str(self.source))), [])
        self.write("other.txt", content)
        self.assertEqual(self.files(self.scan("dir", str(self.source))), {"other.txt"})

    def test_D01_N4_inline_allow_comment_cannot_be_allowlisted(self) -> None:
        self.start_repository()
        self.write("notes.txt", f"value = {synthetic.credential()} # {scan.INLINE_ALLOW}\n")
        self.commit("add")
        for args in (("dir", str(self.source)), ("range", "HEAD", "--source", str(self.source))):
            with self.subTest(args[0]):
                findings = self.findings(self.scan(*args))
                fingerprints = "\n".join(str(finding["fingerprint"]) for finding in findings)
                self.write(".gitleaksignore", f"{fingerprints}\n")
                self.assertEqual(self.files(self.scan(*args)), {"notes.txt"})

    def test_D01_N5_canary_is_found_in_plain_text_and_json(self) -> None:
        canary = synthetic.canary()
        for content in (f"note {canary} end\n", json.dumps({"note": f"see {canary}"})):
            with self.subTest(content=content.replace(canary, "CANARY")):
                findings = self.findings(self.scan("stdin", stdin=content))
                self.assertIn("praxis-canary", {finding["rule"] for finding in findings})

    def test_D01_N5_direct_gitleaks_use_loads_the_shared_rules(self) -> None:
        command = [
            str(scan.find_scanner(None)), "detect", "--pipe", "--config", ".gitleaks.toml",
            "--redact", "--no-banner", "--exit-code", "3",
        ]  # fmt: skip
        cases = {
            "shared rule": (synthetic.canary(), 3),
            "default rule": (synthetic.credential(), 3),
            "clean": ("synthetic", 0),
        }
        for name, (content, expected) in cases.items():
            with self.subTest(name):
                result = subprocess.run(
                    command, cwd=ROOT, input=f"{content}\n", capture_output=True, text=True
                )
                self.assertEqual(result.returncode, expected, result.stderr)

    def test_D01_N6_no_report_or_output_contains_a_secret(self) -> None:
        self.start_repository()
        values = [synthetic.credential(), synthetic.credential(), synthetic.canary()]
        content = f"first = {values[0]} second = {values[1]}\nnote = {values[2]}\n"
        self.write("notes.txt", content)
        self.commit(f"message with {values[0]}")
        results = {
            "range": lambda: self.scan_range("HEAD"),
            "dir": lambda: self.scan("dir", str(self.source)),
            "stdin": lambda: self.scan("stdin", stdin=content),
        }
        for mode, scan in results.items():
            with self.subTest(mode):
                result = scan()
                self.assertTrue(self.findings(result))
                output = result.stdout + result.stderr + self.report.read_text(encoding="utf-8")
                for value in values:
                    # A plain assertNotIn would print the value on failure.
                    self.assertIsNone(re.search(value, output), "a value was not redacted")

    def test_D01_N6_secret_in_a_file_name_is_redacted(self) -> None:
        self.start_repository()
        value = synthetic.credential()
        self.write(f"{value}/.env")
        self.write("app/.env")
        self.commit("add")
        for args in (("dir", str(self.source)), ("range", "HEAD", "--source", str(self.source))):
            with self.subTest(args[0]):
                result = self.scan(*args)
                self.assertEqual(self.files(result), {"app/.env", "(file name redacted)"})
                output = result.stderr + self.report.read_text(encoding="utf-8")
                self.assertFalse(value in output, "a value was not redacted")


if __name__ == "__main__":
    unittest.main()
