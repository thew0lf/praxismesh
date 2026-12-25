# SPDX-License-Identifier: Apache-2.0
"""Tests for build task D02: baseline scan of a complete repository history."""

import hashlib
import io
import re
import subprocess
import sys
import tomllib
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock

from fixtures.secrets import synthetic
from support import DELIVERY, ROOT, RepositoryTest, failing_writes, write_changed_scanner

sys.path.insert(0, str(DELIVERY))
import history_scan  # noqa: E402
import scan  # noqa: E402

IDENTIFIER = "PM-REV-999"
WITH_FILES = "Of these, with files, as counted by Gitleaks"
NOT_PINNED = "No; this result is not qualified evidence"


class HistoryScanTest(RepositoryTest):
    def setUp(self) -> None:
        super().setUp()
        self.record = self.tmp / "record.md"

    def scan_history(
        self, address: str = "", scanner: Path | None = None
    ) -> subprocess.CompletedProcess[str]:
        command = [
            sys.executable, str(DELIVERY / "history_scan.py"), address or self.source.as_uri(),
            "--record", str(self.record), "--identifier", IDENTIFIER,
        ]  # fmt: skip
        if scanner:
            command += ["--scanner", str(scanner)]
        return subprocess.run(command, capture_output=True, text=True)

    def main(self) -> tuple[int, str]:
        """Run the command in this process, so that a test can replace parts of it."""
        arguments = [
            "history_scan.py", self.source.as_uri(),
            "--record", str(self.record), "--identifier", IDENTIFIER,
        ]  # fmt: skip
        with (
            mock.patch.object(sys, "argv", arguments),
            redirect_stderr(io.StringIO()) as errors,
        ):
            return history_scan.main(), errors.getvalue()

    def assert_no_record(
        self, result: subprocess.CompletedProcess[str], reason: str
    ) -> None:
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn(reason, result.stderr)
        self.assertFalse(self.record.exists())

    def rows(self) -> list[list[str]]:
        """Return the cells of every table row in the record."""
        lines = self.record.read_text(encoding="utf-8").splitlines()
        return [line.strip("| ").split(" | ") for line in lines if line.startswith("|")]

    def values(self) -> dict[str, str]:
        return {row[0]: row[1] for row in self.rows() if len(row) == 2}

    def finding_rows(self) -> list[list[str]]:
        return [row for row in self.rows() if re.fullmatch(r"[0-9a-f]{40}", row[0])]

    def commit_beside_main(self, name: str, content: str) -> str:
        """Commit one file on a detached head that starts at main."""
        self.git("checkout", "--quiet", "--detach", "main")
        self.write(name, content)
        return self.commit(f"add {name}")

    def test_D02_P1_every_commit_reachable_from_any_ref_is_scanned(self) -> None:
        self.start_repository()
        self.write("main.txt", "main\n")
        head = self.commit("second on main")
        self.commit_beside_main("branch.txt", "branch\n")
        self.git("branch", "side")
        self.commit_beside_main("tag.txt", "tag\n")
        self.git("tag", "--annotate", "--message", "release", "v1")
        self.git("tag", "same-commit")
        self.commit_beside_main("pull.txt", "pull request\n")
        self.git("update-ref", "refs/pull/1/head", "HEAD")
        self.git("checkout", "--quiet", "main")

        result = self.scan_history()
        self.assertEqual(result.returncode, 0, result.stderr)
        values = self.values()
        self.assertEqual(values["Commits reachable from all refs"], "5")
        self.assertEqual(values["Commits scanned"], "5")
        self.assertEqual(values[WITH_FILES], "5")
        self.assertEqual(values["Refs"], "5")
        self.assertEqual(values["Head commit"], head)
        self.assertEqual(self.finding_rows(), [])

    def test_D02_P1_commits_that_gitleaks_does_not_count_are_allowed(self) -> None:
        self.start_repository()
        self.git("commit", "--quiet", "--allow-empty", "--message", "no change")
        self.write("empty.txt")
        self.commit("empty file")
        (self.source / "empty.txt").chmod(0o755)
        self.commit("mode only")
        (self.source / "data.bin").write_bytes(b"\0\1\2\n")
        self.commit("binary file")
        (self.source / "README.md").unlink()
        self.commit("deletion only")
        result = self.scan_history()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.values()["Commits scanned"], "6")
        self.assertEqual(self.values()[WITH_FILES], "4")

    def test_D02_P1_commits_missed_by_gitleaks_are_an_error(self) -> None:
        self.start_repository()
        self.write("main.txt", "main\n")
        self.commit("second")
        cases = {
            "gitleaks scanned 1 of 2 commits": (
                'args = [re.sub("(--log-opts=).*", r"\\1--max-count=1", a) for a in args]'
            ),
            "gitleaks did not report how many commits": (
                "os.dup2(os.open(os.devnull, os.O_WRONLY), 2)"
            ),
        }
        scanner = self.tmp / "gitleaks"
        for reason, change in cases.items():
            with self.subTest(reason):
                write_changed_scanner(scanner, change)
                self.assert_no_record(self.scan_history(scanner=scanner), reason)

    def test_D02_P1_a_commit_missed_by_the_message_scan_is_an_error(self) -> None:
        self.start_repository()
        self.write("main.txt", "main\n")
        self.commit("second")
        real = scan.commit_messages

        def drop_one(source: Path, revisions: list[str]) -> dict[str, str]:
            return dict(list(real(source, revisions).items())[1:])

        with mock.patch.object(scan, "commit_messages", drop_one):
            code, errors = self.main()
        self.assertEqual(code, 2)
        self.assertIn("scanned 1 of 2 reachable commits", errors)
        self.assertFalse(self.record.exists())

    def test_D02_P1_detached_head_without_a_ref_is_scanned(self) -> None:
        self.start_repository()
        head = self.commit_beside_main("notes.txt", f"value = {synthetic.credential()}\n")
        result = self.scan_history()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(self.values()["Commits scanned"], "2")
        self.assertEqual(self.values()["Head commit"], head)
        self.assertEqual({row[0] for row in self.finding_rows()}, {head})

    def test_D02_P1_missing_default_branch_does_not_stop_the_scan(self) -> None:
        self.start_repository()
        self.git("symbolic-ref", "HEAD", "refs/heads/missing")
        result = self.scan_history()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.values()["Commits scanned"], "1")
        self.assertIn("default branch does not exist", self.values()["Head commit"])

    def test_D02_P1_ref_that_is_not_a_commit_is_named(self) -> None:
        self.start_repository()
        for name, target in (("tree-tag", "HEAD^{tree}"), ("blob-tag", "HEAD:README.md")):
            with self.subTest(name):
                self.git("tag", name, target)
                reason = f"'refs/tags/{name}' does not point to a commit"
                self.assert_no_record(self.scan_history(), reason)
                self.git("tag", "--delete", name)

    def test_D02_P1_record_names_the_scanner_and_rules(self) -> None:
        self.start_repository()
        scanner = self.tmp / "gitleaks"
        write_changed_scanner(
            scanner, 'if args == ["version"]: sys.exit(print("1.2.3-synthetic"))'
        )
        result = self.scan_history(scanner=scanner)
        self.assertEqual(result.returncode, 0, result.stderr)
        rules = ROOT / "config" / "scanner" / "base.toml"
        values = self.values()
        self.assertEqual(values["Identifier"], IDENTIFIER)
        self.assertEqual(values["Gitleaks version"], "`1.2.3-synthetic`")
        self.assertEqual(
            values["Gitleaks SHA-256"], hashlib.sha256(scanner.read_bytes()).hexdigest()
        )
        self.assertEqual(
            values["Rule file SHA-256"], hashlib.sha256(rules.read_bytes()).hexdigest()
        )
        self.assertEqual(values["Pinned scanner"], NOT_PINNED)

    def test_D02_P1_only_the_locked_version_at_the_pinned_path_is_pinned(self) -> None:
        self.start_repository()
        lock = tomllib.loads((DELIVERY / "tools.lock").read_text(encoding="utf-8"))
        locked = next(tool["version"] for tool in lock["tool"] if tool["name"] == "gitleaks")
        pinned = self.tmp / "installed" / "gitleaks"
        for version, expected in ((locked, "Yes"), ("0.0.0", NOT_PINNED)):
            with self.subTest(version):
                write_changed_scanner(
                    pinned, f'if args == ["version"]: sys.exit(print("{version}"))'
                )
                with mock.patch.object(scan, "PINNED_SCANNER", pinned):
                    code, errors = self.main()
                self.assertEqual(code, 0, errors)
                self.assertEqual(self.values()["Pinned scanner"], expected)
                self.record.unlink()

    def test_D02_P1_record_follows_the_documentation_standard(self) -> None:
        self.start_repository()
        self.assertEqual(self.scan_history().returncode, 0)
        self.assertEqual(self.values()["Revision"], "0.1")
        self.assertIn(["0.1", self.values()["Date"], "Generated scan result"], self.rows())
        record = self.record.read_text(encoding="utf-8")
        for heading in ("Purpose and scope", "Related documentation", "Revision history"):
            self.assertIn(f"\n## {heading}\n", record)
        links = re.findall(r"\]\(([^)#]+)", record)
        self.assertEqual(len(links), 3)
        for link in links:
            self.assertTrue((ROOT / "docs" / "reviews" / link).exists(), link)

    def test_D02_P1_incomplete_scan_writes_no_record(self) -> None:
        self.start_repository()
        self.write("main.txt", "main\n")
        self.commit("second")
        shallow = self.tmp / "shallow"
        self.git("clone", "--quiet", "--depth=1", self.source.as_uri(), str(shallow))
        empty = self.tmp / "empty"
        self.git("init", "--quiet", str(empty))
        cases = {
            "shallow clone": shallow.as_uri(),
            "the repository has no commits": empty.as_uri(),
            "git clone failed": (self.tmp / "missing").as_uri(),
        }
        for reason, address in cases.items():
            with self.subTest(reason):
                self.assert_no_record(self.scan_history(address), reason)

    def test_D02_P1_failed_write_leaves_no_record(self) -> None:
        self.start_repository()
        with failing_writes():
            code, errors = self.main()
        self.assertEqual(code, 2)
        self.assertIn("no record written: synthetic write error", errors)
        self.assertFalse(self.record.exists())
        self.assertEqual(self.main()[0], 0)

    def test_D02_P1_existing_record_is_not_overwritten(self) -> None:
        self.start_repository()
        self.record.write_text("reviewed dispositions\n", encoding="utf-8")
        result = self.scan_history()
        self.assertEqual(result.returncode, 2)
        self.assertIn("already exists", result.stderr)
        self.assertEqual(self.record.read_text(encoding="utf-8"), "reviewed dispositions\n")

    def test_D02_N1_secrets_on_a_side_branch_and_behind_a_tag_are_found(self) -> None:
        self.start_repository()
        content = f"value = {synthetic.credential()}\n"
        on_branch = self.commit_beside_main("branch.txt", content)
        self.write("branch.txt", "clean\n")
        self.commit("remove")
        self.git("branch", "side")
        behind_tag = self.commit_beside_main("tag.txt", content)
        self.write("tag.txt", "clean\n")
        self.commit("remove")
        self.git("tag", "old")
        self.git("checkout", "--quiet", "main")

        result = self.scan_history()
        self.assertEqual(result.returncode, 1, result.stderr)
        found = {(row[0], row[1]) for row in self.finding_rows()}
        self.assertEqual(found, {(on_branch, "`branch.txt`"), (behind_tag, "`tag.txt`")})
        self.assertEqual({row[4] for row in self.finding_rows()}, {"To triage"})

    def test_D02_N1_only_an_allowlisted_finding_needs_no_triage(self) -> None:
        self.start_repository()
        self.write("one/.env")
        self.write("two/.env")
        commit = self.commit("add")
        fingerprints = {
            f"{commit}:{folder}/.env:praxis-environment-file:0" for folder in ("one", "two")
        }
        with mock.patch.object(scan, "load_allowlist", return_value={min(fingerprints)}):
            self.assertEqual(self.main()[0], 1)
        self.assertEqual(
            {row[1]: row[4] for row in self.finding_rows()},
            {"`one/.env`": "False positive, allowlisted", "`two/.env`": "To triage"},
        )
        self.record.unlink()
        with mock.patch.object(scan, "load_allowlist", return_value=fingerprints):
            self.assertEqual(self.main()[0], 0)

    def test_D02_N1_fingerprint_built_from_the_record_allowlists_an_unusual_name(self) -> None:
        self.start_repository()
        self.write("caf\u00e9 \\ | b`\n/.env")
        self.commit("add")
        self.assertEqual(self.main()[0], 1)
        [[commit, file, line, rule, _]] = self.finding_rows()
        self.assertEqual(file, r"`caf\xe9 \\ \x7c b\x60\n/.env`")
        fingerprint = f"{commit}:{file.strip('`')}:{rule}:{line}"
        (self.tmp / ".gitleaksignore").write_text(
            f"# synthetic\n{fingerprint}\n", encoding="utf-8"
        )
        self.record.unlink()
        with mock.patch.object(scan, "ROOT", self.tmp):
            self.assertEqual(self.main()[0], 0)

    def test_D02_N2_record_and_output_contain_no_secret(self) -> None:
        self.start_repository()
        values = [synthetic.credential(), synthetic.credential(), synthetic.canary()]
        self.write("notes.txt", f"value = {values[0]}\nnote = {values[2]}\n")
        self.commit(f"message with {values[1]}")
        self.git("tag", "--annotate", "--message", values[0], "release")
        result = self.scan_history()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(
            {row[1] for row in self.finding_rows()},
            {"`notes.txt`", "`(commit message)`", "`(tag message)`"},
        )
        self.assert_no_value(values, result, self.record.read_text(encoding="utf-8"))

    def test_D02_N2_secret_in_a_file_name_is_redacted(self) -> None:
        self.start_repository()
        value = synthetic.credential()
        self.write(f"{value}/.env")
        self.write("app/.env")
        commit = self.commit("add")
        result = self.scan_history()
        self.assertEqual(result.returncode, 1, result.stderr)
        rule = "praxis-environment-file"
        self.assertCountEqual(
            self.finding_rows(),
            [
                [commit, "`(file name redacted)`", "0", rule, "To triage"],
                [commit, "`app/.env`", "0", rule, "To triage"],
            ],
        )
        self.assert_no_value([value], result, self.record.read_text(encoding="utf-8"))

    def test_D02_N2_record_that_still_holds_a_secret_is_not_written(self) -> None:
        value = synthetic.credential()
        self.source = self.tmp / value
        self.source.mkdir()
        self.start_repository()
        result = self.scan_history()
        self.assert_no_record(result, "the record itself would hold a finding (line ")
        self.assert_no_value([value], result)

    def test_D02_N2_address_with_a_password_is_refused_and_not_repeated(self) -> None:
        value = synthetic.credential()
        for address in (
            f"https://user:{value}@example.invalid/repository.git",
            f"https://example.invalid/repository.git?token={value}",
        ):
            with self.subTest(address.replace(value, "VALUE")):
                result = self.scan_history(address)
                self.assert_no_record(result, "no user name, password or query")
                self.assert_no_value([value], result)

    def assert_no_value(
        self, values: list[str], result: subprocess.CompletedProcess[str], record: str = ""
    ) -> None:
        output = result.stdout + result.stderr + record
        for value in values:
            # A plain assertNotIn would print the value on failure.
            self.assertFalse(value in output, "a value was not redacted")


if __name__ == "__main__":
    unittest.main()
