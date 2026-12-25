# SPDX-License-Identifier: Apache-2.0
"""Tests for build task D03: local commit and push hooks.

Git runs the real hooks in a scratch repository with a local bare remote.
"""

import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import unittest
from pathlib import Path

from fixtures.secrets import synthetic
from support import ROOT, RepositoryTest, write_changed_scanner

sys.path.insert(0, str(ROOT / "tools" / "delivery"))
import scan  # noqa: E402

VERSION = "1.2.3"
NO_OBJECT = "0" * 40
NOT_COMPLETED = "the scan could not be completed"
CHECKOUT = (".githooks", "config", "tools")


def report_version(version: str) -> str:
    return f'if args == ["version"]: sys.exit(print("{version}"))'


class HookTest(RepositoryTest):
    def setUp(self) -> None:
        super().setUp()
        self.start_repository()
        self.remote = self.tmp / "remote.git"
        self.git("init", "--quiet", "--bare", str(self.remote))
        self.git("remote", "add", "origin", str(self.remote))
        for name in CHECKOUT:
            shutil.copytree(ROOT / name, self.source / name)
        for hook in (self.source / ".githooks").iterdir():
            hook.chmod(0o644)  # the hooks must run whatever mode a checkout gives them
        self.scanner = self.source / ".tools" / "bin" / "gitleaks"
        self.lock = self.source / "tools" / "delivery" / "tools.lock"
        self.launchers = self.source / ".git" / "praxis-hooks"
        self.write_lock()
        result = self.bootstrap()
        self.assertEqual(result.returncode, 0, result.stderr)

    def write_lock(self) -> None:
        """Lock a scanner that reports the locked version and otherwise is the real one."""
        program = self.tmp / "package" / "gitleaks"
        write_changed_scanner(program, report_version(VERSION))
        archive = self.tmp / "gitleaks.tar.gz"
        with tarfile.open(archive, "w:gz") as tar:
            tar.add(program, "gitleaks")
        entry = {
            "name": "gitleaks",
            "version": VERSION,
            "platform": f"{platform.system().lower()}-{platform.machine()}",
            "url": archive.as_uri(),
            "sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
            "member": "gitleaks",
            "version_args": ["version"],
        }
        lines = [f"{field} = {json.dumps(value)}" for field, value in entry.items()]
        self.lock.write_text("\n".join(["[[tool]]", *lines, ""]), encoding="utf-8")

    def bootstrap(
        self, *args: str, top: Path | None = None, **variables: str
    ) -> subprocess.CompletedProcess[str]:
        script = (top or self.source) / "tools" / "delivery" / "bootstrap.sh"
        return subprocess.run(
            ["bash", str(script), *args], cwd=self.tmp, capture_output=True, text=True,
            env=scan.child_environment() | variables,
        )  # fmt: skip

    def run_hook(self, *args: str, stdin: str = "") -> subprocess.CompletedProcess[str]:
        """Run a hook without Git, for input that Git itself does not produce."""
        script = self.source / "tools" / "delivery" / "hooks.py"
        return subprocess.run(
            [sys.executable, str(script), *args], cwd=self.source, input=stdin,
            env=scan.child_environment(), capture_output=True, text=True,
        )  # fmt: skip

    def hooks_path(self) -> str:
        return self.git("config", "--default", "", "--get", "core.hooksPath")

    def stage(self, name: str, content: str = "") -> None:
        self.write(name, content)
        self.git("add", "--force", "--", name)

    def try_commit(self, *args: str) -> subprocess.CompletedProcess[str]:
        return self.try_git("commit", "--quiet", "--message", "synthetic change", *args)

    def commit_unchecked(self, name: str, content: str) -> str:
        """Commit a file without the pre-commit hook and return the commit."""
        self.stage(name, content)
        self.git("commit", "--quiet", "--no-verify", "--message", f"change {name}")
        return self.git("rev-parse", "HEAD")

    def commit_checkout(self) -> None:
        """Commit the hooks and scripts, so that every new worktree has them."""
        self.git("add", "--force", "--", *CHECKOUT)
        self.git("commit", "--quiet", "--no-verify", "--message", "add tools")

    def commit_secret_and_remove_it(self) -> str:
        """Return the commit with the secret; the commit after it is clean."""
        commit = self.commit_unchecked("notes.txt", f"value = {synthetic.credential()}\n")
        self.commit_unchecked("notes.txt", "clean\n")
        return commit

    def remote_refs(self) -> dict[str, str]:
        output = self.git(
            "-C", str(self.remote), "for-each-ref", "--format=%(refname) %(objectname)"
        )
        return dict(line.split(" ") for line in output.splitlines())

    def assert_done(self, result: subprocess.CompletedProcess[str]) -> None:
        self.assertEqual(result.returncode, 0, result.stderr)

    def assert_commit_stopped(
        self, result: subprocess.CompletedProcess[str], reason: str
    ) -> None:
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("commit stopped", result.stderr)
        self.assertIn(reason, result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def assert_push_stopped(self, reason: str, *args: str) -> None:
        """Push, and check that the hook stops it and the remote does not change."""
        before = self.remote_refs()
        result = self.try_git("push", "--quiet", *args)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("push stopped", result.stderr)
        self.assertIn(reason, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(self.remote_refs(), before)

    # Bootstrap

    def test_D03_P1_bootstrap_installs_the_scanner_and_enables_the_hooks(self) -> None:
        self.assertEqual(self.hooks_path(), str(self.launchers))
        self.assertTrue(self.scanner.exists())
        for name in ("pre-commit", "pre-push"):
            self.assertTrue(os.access(self.launchers / name, os.X_OK), name)
        self.assertEqual(len(list(self.launchers.iterdir())), 2)

    def test_D03_P1_bootstrap_can_run_again_and_changes_no_tracked_file(self) -> None:
        self.commit_checkout()
        self.assert_done(self.bootstrap())
        self.assertEqual(self.git("status", "--porcelain", "--untracked-files=no"), "")
        self.assertEqual(self.hooks_path(), str(self.launchers))

    def test_D03_N5_failed_installation_does_not_enable_the_hooks(self) -> None:
        self.git("config", "--unset", "core.hooksPath")
        lock = self.lock.read_text(encoding="utf-8")
        self.lock.write_text(re.sub('sha256 = ".*"', 'sha256 = ""', lock), encoding="utf-8")
        result = self.bootstrap()
        self.assertEqual(result.returncode, 1)
        self.assertIn("no SHA-256 is recorded", result.stderr)
        # The scanner from the first run is still there, so only the attempt has failed.
        self.assertTrue(self.scanner.exists())
        self.assertIn(
            "core.hooksPath was not changed, because the scanner installation failed",
            result.stderr,
        )
        self.assertEqual(self.hooks_path(), "")

    def test_D03_N5_enabling_without_the_locked_scanner_is_refused(self) -> None:
        self.git("config", "--unset", "core.hooksPath")
        self.scanner.unlink()
        result = self.run_hook("enable")
        self.assertEqual(result.returncode, 2)
        self.assertIn("core.hooksPath was not changed: scanner not found", result.stderr)
        self.assertEqual(self.hooks_path(), "")

    def test_D03_N5_bootstrap_does_not_replace_another_hook_directory(self) -> None:
        self.git("config", "core.hooksPath", "other")
        result = self.bootstrap()
        self.assertEqual(result.returncode, 2)
        self.assertIn("already set to 'other'", result.stderr)
        self.assertEqual(self.hooks_path(), "other")

    def test_D03_N5_bootstrap_does_not_override_a_global_or_system_setting(self) -> None:
        self.git("config", "--unset", "core.hooksPath")
        settings = self.tmp / "gitconfig"
        settings.write_text("[core]\n\thooksPath = /company/hooks\n", encoding="utf-8")
        for variables in (
            {"GIT_CONFIG_GLOBAL": str(settings)},
            {"GIT_CONFIG_SYSTEM": str(settings), "GIT_CONFIG_NOSYSTEM": "0"},
        ):
            with self.subTest(min(variables)):
                result = self.bootstrap(**variables)
                self.assertEqual(result.returncode, 2)
                self.assertIn("already set to '/company/hooks'", result.stderr)
                self.assertEqual(self.hooks_path(), "")  # reads the local setting only

    def test_D03_N5_bootstrap_does_not_change_a_surrounding_repository(self) -> None:
        self.git("config", "--unset", "core.hooksPath")
        nested = self.source / "nested"
        for name in CHECKOUT:
            shutil.copytree(self.source / name, nested / name)
        result = self.bootstrap(top=nested)
        self.assertEqual(result.returncode, 2)
        self.assertIn("is not the top directory of a Git repository", result.stderr)
        self.assertEqual(self.hooks_path(), "")

    def test_D03_N5_unexpected_arguments_are_refused(self) -> None:
        result = self.bootstrap("--unknown")
        self.assertEqual(result.returncode, 2)
        self.assertIn("usage: ", result.stderr)
        for args in ((), ("pre-push", "origin"), ("unknown",)):
            with self.subTest(args):
                result = self.run_hook(*args)
                self.assertEqual(result.returncode, 2)
                self.assertIn("usage: ", result.stderr)

    # Clean changes

    def test_D03_P1_clean_commit_and_push_succeed(self) -> None:
        self.stage("notes.txt", "clean\n")
        self.assert_done(self.try_commit())
        result = self.try_git("push", "origin", "main")
        self.assert_done(result)
        self.assertIn("scanning 2 commits", result.stderr)
        self.assertEqual(self.remote_refs(), {"refs/heads/main": self.git("rev-parse", "HEAD")})

        self.stage("notes.txt", "clean again\n")
        self.assert_done(self.try_commit())
        result = self.try_git("push", "origin", "main")
        self.assert_done(result)
        self.assertIn("scanning 1 commits", result.stderr)
        self.assertEqual(self.remote_refs(), {"refs/heads/main": self.git("rev-parse", "HEAD")})

    def test_D03_P1_new_branch_sends_only_commits_the_remote_does_not_have(self) -> None:
        self.commit_secret_and_remove_it()
        self.git("push", "--quiet", "--no-verify", "origin", "main")
        self.git("checkout", "--quiet", "-b", "topic")
        self.stage("topic.txt", "clean\n")
        self.assert_done(self.try_commit())
        result = self.try_git("push", "origin", "topic")
        self.assert_done(result)
        self.assertIn("scanning 1 commits", result.stderr)
        self.assertIn("refs/heads/topic", self.remote_refs())

    def test_D03_P1_tags_and_commits_without_files_can_be_pushed(self) -> None:
        self.assert_done(self.try_git("push", "origin", "main"))
        self.assert_done(self.try_commit("--allow-empty"))
        self.assert_done(self.try_git("push", "origin", "main"))
        self.git("tag", "light")
        self.git("tag", "--annotate", "--message", "release", "annotated")
        self.assert_done(self.try_git("push", "origin", "light", "annotated"))
        self.assertEqual(len(self.remote_refs()), 3)

    def test_D03_P1_deleting_a_remote_ref_needs_no_scan(self) -> None:
        self.assert_done(self.try_git("push", "origin", "main", "main:topic"))
        self.scanner.unlink()
        self.assert_done(self.try_git("push", "origin", "--delete", "topic"))
        self.assertEqual(list(self.remote_refs()), ["refs/heads/main"])

    def test_D03_P1_only_staged_content_is_scanned(self) -> None:
        self.stage("notes.txt", "clean\n")
        self.write("notes.txt", f"value = {synthetic.credential()}\n")
        self.assert_done(self.try_commit())

    def test_D03_P1_removing_a_sensitive_file_is_allowed(self) -> None:
        self.commit_unchecked(".env", "")
        self.git("rm", "--quiet", ".env")
        self.assert_done(self.try_commit())

    def test_D03_P1_submodule_can_be_committed(self) -> None:
        self.git("update-index", "--add", "--cacheinfo", f"160000,{'1' * 40},module")
        self.assert_done(self.try_commit())

    def test_D03_P1_hooks_work_in_a_linked_worktree(self) -> None:
        linked = self.tmp / "linked"
        self.git("worktree", "add", "--quiet", "-b", "linked", str(linked))
        for name in (*CHECKOUT, ".tools"):
            shutil.copytree(self.source / name, linked / name)
        self.source = linked
        self.stage("notes.txt", "clean\n")
        self.assert_done(self.try_commit())
        self.stage("notes.txt", f"value = {synthetic.credential()}\n")
        self.assert_commit_stopped(self.try_commit(), "  notes.txt:")

    def test_D03_P1_allowlisted_finding_does_not_stop_a_commit_or_push(self) -> None:
        self.stage("notes.txt", f"value = {synthetic.credential()}\n")
        fingerprints = ""
        for args in (("commit", "--message", "fixture"), ("push", "origin", "main")):
            with self.subTest(args[0]):
                result = self.try_git(*args)
                self.assertNotEqual(result.returncode, 0)
                found = re.findall(r"^  (\S+)$", result.stderr, re.MULTILINE)
                self.assertTrue(found, result.stderr)
                fingerprints += "\n".join(found) + "\n"
                self.write(".gitleaksignore", fingerprints)
                self.assert_done(self.try_git(*args))

    # Commits that must be stopped

    def test_D03_N1_staged_secret_stops_the_commit(self) -> None:
        head = self.git("rev-parse", "HEAD")
        value = synthetic.credential()
        self.stage("notes.txt", f"value = {value}\n")
        self.write("notes.txt", "clean\n")  # only the staged version has the secret
        result = self.try_commit()
        self.assert_commit_stopped(result, "  notes.txt:")
        # A plain assertNotIn would print the value on failure.
        self.assertFalse(value in result.stdout + result.stderr, "a value was not redacted")
        self.assertEqual(self.git("rev-parse", "HEAD"), head)

    def test_D03_N1_secret_committed_without_git_add_is_found(self) -> None:
        self.commit_unchecked("notes.txt", "clean\n")
        self.write("notes.txt", f"value = {synthetic.credential()}\n")
        for args in (("--all",), ("--", "notes.txt")):
            with self.subTest(args[0]):
                self.assert_commit_stopped(self.try_commit(*args), "  notes.txt:")

    def test_D03_N1_secret_in_the_first_commit_is_found(self) -> None:
        self.git("checkout", "--quiet", "--orphan", "first")
        self.stage("notes.txt", f"value = {synthetic.credential()}\n")
        self.assert_commit_stopped(self.try_commit(), "  notes.txt:")

    def test_D03_N1_secret_in_the_target_of_a_symbolic_link_is_found(self) -> None:
        (self.source / "link").symlink_to(synthetic.credential())
        self.git("add", "link")
        self.assert_commit_stopped(self.try_commit(), "  link:")

    def test_D03_N1_inline_allow_comment_stops_the_commit(self) -> None:
        self.stage("notes.txt", f"value = {synthetic.credential()} # {scan.INLINE_ALLOW}\n")
        self.assert_commit_stopped(self.try_commit(), scan.INLINE_ALLOW_RULE)

    def test_D03_N1_secret_in_a_file_name_is_redacted(self) -> None:
        value = synthetic.credential()
        self.stage(f"{value}/.env")
        result = self.try_commit()
        self.assert_commit_stopped(result, "(file name redacted)")
        self.assertFalse(value in result.stdout + result.stderr, "a value was not redacted")

    def test_D03_N1_repository_selected_by_git_dir_is_not_mistaken(self) -> None:
        other = self.tmp / "other"
        self.git("clone", "--quiet", str(self.source), str(other))
        self.git("-C", str(other), "config", "core.hooksPath", str(self.launchers))
        self.write("notes.txt", f"value = {synthetic.credential()}\n")
        select = ("--git-dir", str(other / ".git"), "--work-tree", ".")
        self.git(*select, "add", "notes.txt")
        result = self.try_git(*select, "commit", "--message", "synthetic change")
        self.assert_commit_stopped(result, "selects another repository")

    def test_D03_N6_state_file_stops_the_commit(self) -> None:
        for name in ("terraform.tfstate", "infra/terraform.tfstate.backup"):
            with self.subTest(name):
                self.stage(name)  # empty: only the path can give it away
                self.assert_commit_stopped(
                    self.try_commit(), f"  {name}:praxis-terraform-state:0"
                )
                self.git("rm", "--quiet", "--cached", name)
        self.stage("infra/tfstate.md", "clean\n")
        self.assert_done(self.try_commit())

    def test_D03_N5_new_worktree_without_a_scanner_stops_the_commit(self) -> None:
        self.commit_checkout()
        linked = self.tmp / "linked"
        self.git("worktree", "add", "--quiet", "-b", "linked", str(linked))
        self.source = linked
        self.stage("notes.txt", "clean\n")
        self.assert_commit_stopped(self.try_commit(), "scanner not found")
        self.assert_push_stopped("scanner not found", "origin", "linked")

    def test_D03_N5_branch_without_the_hooks_stops_the_commit_and_the_push(self) -> None:
        linked = self.tmp / "linked"
        self.git("worktree", "add", "--quiet", "-b", "linked", str(linked))
        self.source = linked
        self.stage("notes.txt", "clean\n")
        result = self.try_commit()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("pre-commit stopped: there is no .githooks/pre-commit", result.stderr)
        result = self.try_git("push", "origin", "linked")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("pre-push stopped: there is no .githooks/pre-push", result.stderr)
        self.assertEqual(self.remote_refs(), {})

    # Pushes that must be stopped

    def test_D03_N2_secret_kept_by_an_amended_commit_stops_the_push(self) -> None:
        self.commit_unchecked("notes.txt", f"value = {synthetic.credential()}\n")
        self.stage("other.txt", "clean\n")
        self.assert_done(self.try_commit("--amend"))  # documented limit of pre-commit
        commit = self.git("rev-parse", "HEAD")
        self.assert_push_stopped(f"  {commit}:notes.txt:", "origin", "main")

    def test_D03_N2_secret_in_an_intermediate_commit_stops_the_push(self) -> None:
        self.assert_done(self.try_git("push", "origin", "main", "main:topic"))
        commit = self.commit_secret_and_remove_it()
        self.assert_push_stopped(f"  {commit}:notes.txt:", "origin", "main")
        with self.subTest("together with a deletion"):
            self.assert_push_stopped(f"  {commit}:notes.txt:", "origin", ":topic", "main")
        with self.subTest("together with a clean ref"):
            self.git("branch", "clean", "main~2")
            self.assert_push_stopped(f"  {commit}:notes.txt:", "origin", "clean", "main")

    def test_D03_N2_remote_value_that_was_never_fetched_is_no_gap(self) -> None:
        self.assert_done(self.try_git("push", "origin", "main"))
        other = self.tmp / "other"
        self.git("clone", "--quiet", "--branch", "main", str(self.remote), str(other))
        self.git("-C", str(other), "commit", "--quiet", "--allow-empty", "--message", "other")
        self.git("-C", str(other), "push", "--quiet", "origin", "main")
        commit = self.commit_secret_and_remove_it()
        self.assert_push_stopped(f"  {commit}:notes.txt:", "--force", "origin", "main")

    def test_D03_N2_shallow_clone_stops_the_push(self) -> None:
        self.commit_unchecked("notes.txt", "clean\n")
        shallow = self.tmp / "shallow"
        self.git("clone", "--quiet", "--depth=1", self.source.as_uri(), str(shallow))
        for name in (*CHECKOUT, ".tools"):
            shutil.copytree(self.source / name, shallow / name)
        self.source = shallow
        self.git("config", "core.hooksPath", str(self.launchers))
        self.assert_push_stopped("shallow clone", str(self.remote), "main")

    def test_D03_N3_new_branch_with_an_older_secret_commit_is_stopped(self) -> None:
        self.assert_done(self.try_git("push", "origin", "main"))
        commit = self.commit_secret_and_remove_it()
        self.git("checkout", "--quiet", "-b", "topic")
        self.stage("topic.txt", "clean\n")
        self.assert_done(self.try_commit())
        self.assert_push_stopped(f"  {commit}:notes.txt:", "origin", "topic")

    def test_D03_N3_commit_sent_to_an_earlier_address_is_scanned_again(self) -> None:
        commit = self.commit_secret_and_remove_it()
        self.git("push", "--quiet", "--no-verify", "origin", "main")
        self.remote = self.tmp / "public.git"
        self.git("init", "--quiet", "--bare", str(self.remote))
        self.git("remote", "set-url", "origin", str(self.remote))
        self.assert_push_stopped(f"  {commit}:notes.txt:", "origin", "main")

    def test_D03_N3_source_given_as_an_expression_with_spaces_is_scanned(self) -> None:
        commit = self.commit_secret_and_remove_it()
        source = "HEAD^{/change notes}:refs/heads/topic"
        self.assert_push_stopped(f"  {commit}:notes.txt:", "origin", source)

    def test_D03_N3_unreadable_remote_is_an_error_and_not_repeated(self) -> None:
        value = synthetic.credential()
        head = self.git("rev-parse", "HEAD")
        result = self.run_hook(
            "pre-push", "origin", str(self.tmp / value),
            stdin=f"refs/heads/main {head} refs/heads/main {NO_OBJECT}\n",
        )  # fmt: skip
        self.assertEqual(result.returncode, 2)
        self.assertIn(f"{NOT_COMPLETED}: the refs of the remote", result.stderr)
        self.assertFalse(value in result.stdout + result.stderr, "the address was repeated")

    def test_D03_N3_unexpected_input_is_an_error(self) -> None:
        head = self.git("rev-parse", "HEAD")
        for line in (
            "refs/heads/main",
            f"refs/heads/main HEAD refs/heads/main {head}",
            f"refs/heads/main {head} refs/heads/main main",
        ):
            with self.subTest(line):
                result = self.run_hook("pre-push", "origin", str(self.remote), stdin=f"{line}\n")
                self.assertEqual(result.returncode, 2)
                self.assertIn("unexpected form", result.stderr)

    def test_D03_N4_tag_on_a_commit_with_a_secret_is_stopped(self) -> None:
        self.assert_done(self.try_git("push", "origin", "main"))
        self.git("checkout", "--quiet", "--detach")
        commit = self.commit_unchecked("notes.txt", f"value = {synthetic.credential()}\n")
        self.git("tag", "light")
        self.git("tag", "--annotate", "--message", "release", "annotated")
        self.git("checkout", "--quiet", "main")
        for tag in ("light", "annotated"):
            with self.subTest(tag):
                self.assert_push_stopped(f"  {commit}:notes.txt:", "origin", tag)

    def test_D03_N4_secret_in_the_message_of_a_new_tag_is_stopped(self) -> None:
        # The remote already has the commit, so no commit is sent.
        self.assert_done(self.try_git("push", "origin", "main"))
        value = synthetic.credential()
        self.git("tag", "--annotate", "--message", value, "inner")
        inner = self.git("rev-parse", "refs/tags/inner")
        self.git("tag", "--annotate", "--message", "release", "outer", "inner")
        for tag in ("inner", "outer"):
            with self.subTest(tag):
                self.assert_push_stopped(f"  {inner}:(tag message):", "origin", tag)

    def test_D03_N4_tag_that_is_not_a_commit_is_an_error(self) -> None:
        self.git("tag", "blob", "HEAD:README.md")
        self.assert_push_stopped(
            "'refs/tags/blob' would not point to a commit", "origin", "blob"
        )

    # Scanner

    def test_D03_N5_unusable_scanner_stops_the_commit_and_the_push(self) -> None:
        self.stage("notes.txt", "clean\n")
        cases = {
            "scanner not found": None,
            f"is not version {VERSION}": report_version("0.0.0"),
            "gitleaks exited with 1": (
                f'{report_version(VERSION)}\nif args[0] == "detect": sys.exit(1)'
            ),
        }
        for reason, change in cases.items():
            with self.subTest(reason):
                # A Gitleaks on PATH, which these tests use, must not be a substitute.
                self.scanner.unlink(missing_ok=True)
                if change:
                    write_changed_scanner(self.scanner, change)
                result = self.try_commit()
                self.assert_commit_stopped(result, NOT_COMPLETED)
                self.assertIn(reason, result.stderr)
                self.assert_push_stopped(reason, "origin", "main")


if __name__ == "__main__":
    unittest.main()
