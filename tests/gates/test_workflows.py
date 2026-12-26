# SPDX-License-Identifier: Apache-2.0
"""Tests for build task D04: CI workflows and workflow policy.

The jobs are read from the real workflow files. Their scripts run in a local clone,
one after the other, as a hosted runner does.
"""

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from fixtures.secrets import synthetic
from support import (
    DELIVERY,
    ROOT,
    RepositoryTest,
    TemporaryDirectoryTest,
    lock_local_scanner,
)

sys.path.insert(0, str(DELIVERY))
import check_workflows  # noqa: E402
import scan  # noqa: E402

WORKFLOWS = ROOT / ".github" / "workflows"
FIXTURES = Path(__file__).with_name("workflows")
INSTALL = "Install the pinned scanner"

ALLOWED = {"allowed.yml", "allowed-without-pull-request.yml"}
STEP = "jobs.check.steps[1]"
REJECTED = {
    "tag-pinned-action.yml": f"{STEP}: 'example/action@v1' is not an action pinned to",
    "missing-permissions.yml": "permissions: missing at the top level",
    "write-permission.yml": "jobs.check.permissions: write permission in a workflow",
    "pull-request-target.yml": "on: pull_request_target gives untrusted changes access",
    "workflow-run.yml": "on: workflow_run gives untrusted changes access",
    "self-hosted-runner.yml": "jobs.check: runs-on must name a hosted runner",
    "secret-in-pull-request-job.yml": "env.VALUE: a secret or the token in a workflow",
    "event-text-in-run.yml": f"{STEP}: an expression inside a script",
}

COMMIT = "0123456789abcdef0123456789abcdef01234567"
# Each test case changes one line of this workflow, which has no problem.
WORKFLOW = f"""\
name: Example
on:
  pull_request:
permissions:
  contents: read
jobs:
  check:
    runs-on: ubuntu-24.04
    steps:
      - uses: example/action@{COMMIT}
        with:
          text: example
      - env:
          VALUE: example
        run: echo "$VALUE"
"""


def load(name: str) -> dict[str, object]:
    return check_workflows.Parser((WORKFLOWS / name).read_text(encoding="utf-8")).document()


def evaluate(text: str, context: dict[str, str]) -> str:
    """Evaluate the one form of expression that the workflows use: ${{ a || b }}."""
    expression = re.fullmatch(r"\$\{\{ ([\w.]+(?: \|\| [\w.]+)*) \}\}", text)
    if expression is None:
        raise ValueError(f"unexpected expression: {text}")
    values = (context.get(name, "") for name in expression[1].split(" || "))
    return next(filter(None, values), "")


class JobTest(RepositoryTest):
    CHECKOUT: tuple[str, ...] = (".github", "config", "docs", "tools")

    def setUp(self) -> None:
        super().setUp()
        self.start_repository()
        for name in self.CHECKOUT:
            shutil.copytree(
                ROOT / name, self.source / name, ignore=shutil.ignore_patterns("__pycache__")
            )
        self.lock = self.source / "tools" / "delivery" / "tools.lock"
        lock_local_scanner(self.tmp, self.lock, "1.2.3")
        self.base = self.commit("add the checks")

    def run_job(
        self, file: str, job: str, commit: str, event: dict[str, str], without: str = ""
    ) -> tuple[int, str]:
        """Run the steps of a job until one fails; return its exit code and the whole log."""
        workspace = Path(tempfile.mkdtemp(dir=self.tmp))
        self.runner_temp = Path(tempfile.mkdtemp(dir=self.tmp))
        self.summary = self.runner_temp / "summary.md"
        environment = scan.child_environment() | {
            "GITHUB_REPOSITORY": self.source.name,
            "GITHUB_SERVER_URL": self.tmp.as_uri(),
            "GITHUB_SHA": commit,
            "GITHUB_STEP_SUMMARY": str(self.summary),
            "RUNNER_TEMP": str(self.runner_temp),
        }
        log = ""
        for step in load(file)["jobs"][job]["steps"]:
            if step["name"] == without:
                continue
            variables = {
                name: evaluate(text, {"github.sha": commit} | event)
                for name, text in step.get("env", {}).items()
            }
            result = subprocess.run(
                ["bash", "-e", "-c", step["run"]], cwd=workspace, env=environment | variables,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
            )  # fmt: skip
            log += result.stdout
            if result.returncode != 0:
                return result.returncode, log
        return 0, log

    def start_topic(self) -> None:
        self.git("checkout", "--quiet", "-B", "topic", self.base)

    def run_pull_request(self, job: str, without: str = "") -> tuple[int, str]:
        """Run a CI job for a pull request from the topic branch to main."""
        head = self.git("rev-parse", "topic")
        event = {
            "github.event.pull_request.base.sha": self.git("rev-parse", "main"),
            "github.event.pull_request.head.sha": head,
        }
        self.git("checkout", "--quiet", "--detach", "main")
        self.git("merge", "--quiet", "--no-ff", "--message", "merge", "topic")
        merge = self.git("rev-parse", "HEAD")
        self.git("update-ref", "refs/pull/1/merge", merge)
        return self.run_job("ci.yml", job, merge, event, without)

    def commit_secret_and_remove_it(self, value: str) -> str:
        """Return the commit with the secret; the commit after it is clean."""
        self.write("notes.txt", f"value = {value}\n")
        commit = self.commit("add notes")
        self.write("notes.txt", "clean\n")
        self.commit("clean up")
        return commit

    def assert_redacted(self, value: str, *texts: str) -> None:
        for text in texts:
            # A plain assertNotIn would print the value on failure.
            self.assertFalse(value in text, "a value was not redacted")


class PullRequestTest(JobTest):
    def test_D04_P1_documentation_pull_request_passes_its_jobs(self) -> None:
        # test_supply_chain_job.py covers the job supply-chain.
        self.start_topic()
        self.write("docs/NOTE.md", "# Note\n")
        self.commit("add a note")
        for job in ("secrets", "workflow-policy", "docs"):
            with self.subTest(job):
                code, log = self.run_pull_request(job)
                self.assertEqual(code, 0, log)

    def test_D04_P1_only_the_commits_of_the_pull_request_are_scanned(self) -> None:
        self.start_topic()
        self.write("docs/NOTE.md", "# Note\n")
        self.commit("add a note")
        self.git("checkout", "--quiet", "main")
        self.commit_secret_and_remove_it(synthetic.credential())
        code, log = self.run_pull_request("secrets")
        self.assertEqual(code, 0, log)
        self.assertIn("scanning 1 commits", log)

    def test_D04_P1_push_to_main_is_scanned_from_the_previous_head(self) -> None:
        self.write("docs/NOTE.md", "# Note\n")
        clean = self.commit("add a note")
        event = {"github.event.before": self.base}
        code, log = self.run_job("ci.yml", "secrets", clean, event)
        self.assertEqual(code, 0, log)
        self.assertIn("scanning 1 commits", log)

        added = self.commit_secret_and_remove_it(synthetic.credential())
        head = self.git("rev-parse", "HEAD")
        code, log = self.run_job("ci.yml", "secrets", head, event)
        self.assertEqual(code, 1, log)
        self.assertIn(added, log)

    def test_D04_N1_secret_removed_by_a_later_commit_fails_and_is_redacted(self) -> None:
        self.start_topic()
        value = synthetic.credential()
        added = self.commit_secret_and_remove_it(value)
        code, log = self.run_pull_request("secrets")
        report = (self.runner_temp / "secrets.json").read_text(encoding="utf-8")
        self.assert_redacted(value, log, report)
        self.assertEqual(code, 1, log)
        self.assertIn(f"'notes.txt' line 1 {added}", log)
        self.assertEqual(
            {(finding["file"], finding["commit"]) for finding in json.loads(report)},
            {("notes.txt", added)},
        )

    def test_D04_N3_failed_scanner_download_fails_the_job(self) -> None:
        lock = self.lock.read_text(encoding="utf-8")
        missing = (self.tmp / "missing.tar.gz").as_uri()
        cases = {
            "download failed": ("url = .*", f'url = "{missing}"'),
            "checksum mismatch": ("sha256 = .*", f'sha256 = "{"0" * 64}"'),
            "no SHA-256 is recorded": ("sha256 = .*", 'sha256 = ""'),
        }
        for reason, (pattern, replacement) in cases.items():
            with self.subTest(reason):
                self.start_topic()
                self.lock.write_text(re.sub(pattern, replacement, lock), encoding="utf-8")
                self.commit("change the lock")
                code, log = self.run_pull_request("secrets")
                self.assertNotEqual(code, 0)
                self.assertIn(reason, log)
                self.assertNotIn("scanning", log)

    def test_D04_N3_scanner_on_the_path_is_no_substitute(self) -> None:
        self.start_topic()
        self.write("docs/NOTE.md", "# Note\n")
        self.commit("add a note")
        code, log = self.run_pull_request("secrets", without=INSTALL)
        self.assertEqual(code, 2, log)
        self.assertIn("scanner not found", log)

    def test_D04_N3_unknown_range_fails_the_job(self) -> None:
        for reason, event in {
            "BASE": {},
            "scan failed": {"github.event.before": "0" * 40},
        }.items():
            with self.subTest(reason):
                code, log = self.run_job("ci.yml", "secrets", self.base, event)
                self.assertNotEqual(code, 0)
                self.assertIn(reason, log)
                self.assertNotIn("findings: 0", log)

    def test_D04_N2_changed_workflow_fails_the_policy_job(self) -> None:
        self.start_topic()
        shutil.copy(FIXTURES / "self-hosted-runner.yml", self.source / ".github" / "workflows")
        self.commit("add a workflow")
        code, log = self.run_pull_request("workflow-policy")
        self.assertEqual(code, 1, log)
        self.assertIn("runs-on must name a hosted runner", log)

    def test_D04_N4_crosswalk_error_fails_the_docs_job(self) -> None:
        path = self.source / "docs" / "REMEDIATION_BLOCKERS.md"
        content = path.read_text(encoding="utf-8")
        self.assertIn("\n| BL-009 |", content)
        self.start_topic()
        path.write_text(content.replace("\n| BL-009 |", "\n| BL-008 |"), encoding="utf-8")
        self.commit("duplicate a blocker")
        code, log = self.run_pull_request("docs")
        self.assertNotEqual(code, 0)
        self.assertIn("Duplicate blockers", log)

    def test_D04_N4_missing_document_fails_the_docs_job(self) -> None:
        self.start_topic()
        (self.source / "docs" / "RULES_ENGINE.md").unlink()
        self.commit("remove a document")
        code, log = self.run_pull_request("docs")
        self.assertNotEqual(code, 0)
        self.assertIn("RULES_ENGINE.md", log)


class WeeklyTest(JobTest):
    CHECKOUT = (".github", "config", "tools")

    def test_D04_P1_weekly_scan_of_a_clean_history_passes(self) -> None:
        code, log = self.run_job("weekly.yml", "history", self.base, {})
        self.assertEqual(code, 0, log)
        self.assertIn("| Commits scanned | 2 |", self.summary.read_text(encoding="utf-8"))

    def test_D04_N1_weekly_scan_finds_a_secret_on_another_branch(self) -> None:
        self.start_topic()
        value = synthetic.credential()
        added = self.commit_secret_and_remove_it(value)
        code, log = self.run_job("weekly.yml", "history", self.base, {})
        summary = self.summary.read_text(encoding="utf-8")
        self.assert_redacted(value, log, summary)
        self.assertEqual(code, 1, log)
        self.assertIn(f"| {added} | `notes.txt` | 1 |", summary)

    def test_D04_N3_weekly_scan_that_cannot_run_fails(self) -> None:
        code, log = self.run_job("weekly.yml", "history", self.base, {}, without=INSTALL)
        self.assertEqual(code, 2, log)
        self.assertIn("scanner not found", log)
        self.assertFalse(self.summary.exists())


class WorkflowFilesTest(unittest.TestCase):
    def test_D04_P1_ci_runs_every_job_for_every_pull_request_and_for_main(self) -> None:
        workflow = load("ci.yml")
        self.assertEqual(
            workflow["on"], {"pull_request": None, "push": {"branches": ["main"]}}
        )
        self.assertEqual(
            set(workflow["jobs"]), {"secrets", "workflow-policy", "docs", "supply-chain"}
        )

    def test_D04_P1_weekly_runs_on_a_schedule(self) -> None:
        self.assertEqual(load("weekly.yml")["on"]["schedule"], [{"cron": "23 4 * * 1"}])

    def test_D04_P1_all_workflows_only_read_the_content(self) -> None:
        for path in WORKFLOWS.iterdir():
            with self.subTest(path.name):
                workflow = load(path.name)
                self.assertEqual(workflow["permissions"], {"contents": "read"})
                for job in workflow["jobs"].values():
                    self.assertNotIn("permissions", job)

    def test_D04_P1_update_requests_cover_actions_only(self) -> None:
        text = (ROOT / ".github" / "dependabot.yml").read_text(encoding="utf-8")
        updates = check_workflows.Parser(text).document()["updates"]
        self.assertEqual([entry["package-ecosystem"] for entry in updates], ["github-actions"])


class WorkflowPolicyTest(TemporaryDirectoryTest):
    def check(self, *args: str) -> subprocess.CompletedProcess[str]:
        command = [sys.executable, str(DELIVERY / "check_workflows.py"), *args]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertNotIn("Traceback", result.stderr)
        return result

    def assert_problem(self, old: str, new: str, *expected: str) -> None:
        """Change one part of the valid workflow and compare all problems."""
        self.assertEqual(WORKFLOW.count(old), 1, old)
        problems = check_workflows.check_text(WORKFLOW.replace(old, new))
        self.assertEqual(len(problems), len(expected), problems)
        for problem, text in zip(problems, expected, strict=True):
            self.assertIn(text, problem)

    def test_D04_P1_repository_workflows_follow_the_policy(self) -> None:
        result = self.check(str(WORKFLOWS))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("workflows: 2, problems: 0", result.stderr)

    def test_D04_P1_fixtures_close_to_a_rule_are_allowed(self) -> None:
        for name in ALLOWED:
            with self.subTest(name):
                problems = check_workflows.check_file(FIXTURES / name)
                self.assertEqual(problems, [])

    def test_D04_N2_each_fixture_fails_for_its_own_reason(self) -> None:
        names = {path.name for path in FIXTURES.iterdir()}
        self.assertEqual(names, ALLOWED | REJECTED.keys())
        for name, reason in REJECTED.items():
            with self.subTest(name):
                directory = self.tmp / name
                directory.mkdir()
                shutil.copy(FIXTURES / name, directory)
                result = self.check(str(directory))
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn(reason, result.stderr)
                self.assertIn("workflows: 1, problems: 1", result.stderr)

    def test_D04_N2_actions_need_a_full_commit(self) -> None:
        self.assert_problem("name: Example", "name: Other")
        for action in (
            "example/action",
            "example/action@main",
            f"example/action@{COMMIT[:39]}",
            f"example/action@{COMMIT}0",
            f"example/action@{COMMIT.upper()}",
            f"action@{COMMIT}",
            "./local/action",
            f"./local@{COMMIT}",
            f"./.github/actions/x@{COMMIT}",
            f"../x@{COMMIT}",
            f"example/.@{COMMIT}",
            f"example/..@{COMMIT}",
            f"example/./x@{COMMIT}",
            f"example/action/../x@{COMMIT}",
            f"example/action/@{COMMIT}",
            "docker://example/image:latest",
            f"docker://example/image@{COMMIT}",
        ):
            with self.subTest(action):
                self.assert_problem(f"example/action@{COMMIT}", action, "is not an action pinned")
        for action in ("my-account/.github", "example/action/.hidden/a.b_c", "example/..a"):
            with self.subTest(action):
                self.assert_problem("example/action@", f"{action}@")

    def test_D04_N2_every_trigger_form_is_checked(self) -> None:
        target = "on: pull_request_target gives"
        old = "on:\n  pull_request:\n"
        self.assert_problem(old, "on: pull_request_target\n", target)
        self.assert_problem(old, "on: [push, pull_request_target]\n", target)
        self.assert_problem(old, "on:\n  - push\n  - pull_request_target\n", target)
        self.assert_problem(old, "on:\n  Workflow_Run:\n", "on: Workflow_Run gives")
        self.assert_problem(old, "on:\n", "on: expected the names")
        self.assert_problem(old, "on: [push, push]\n", "on: expected the names")

    def test_D04_N2_pull_request_filter_is_refused(self) -> None:
        self.assert_problem(
            "  pull_request:\n", "  pull_request:\n    paths: [src]\n", "must have no filter"
        )

    def test_D04_N2_permissions_are_checked_in_every_form(self) -> None:
        old = "permissions:\n  contents: read\n"
        write = "permissions: write permission"
        invalid = "permissions: each permission must be"
        self.assert_problem(old, "permissions: read-all\n")
        self.assert_problem(old, "permissions: {}\n")
        self.assert_problem(old, "permissions: write-all\n", write)
        self.assert_problem(old, "permissions:\n  id-token: write\n", write)
        self.assert_problem(old, "permissions:\n", invalid)
        self.assert_problem(old, "permissions: all\n", invalid)
        self.assert_problem(old, "permissions:\n  contents: admin\n", invalid)

    def test_D04_N2_only_listed_runners_are_accepted(self) -> None:
        for runner in ("self-hosted", "ubuntu-latest", "${{ github.event.label.name }}"):
            with self.subTest(runner):
                self.assert_problem("ubuntu-24.04", runner, "must name a hosted runner")
        self.assert_problem(
            "runs-on: ubuntu-24.04", "runs-on:\n      group: own", "must name a hosted runner"
        )
        self.assert_problem("    runs-on: ubuntu-24.04\n", "", "must name a hosted runner")

    def test_D04_N2_every_form_of_a_secret_is_found(self) -> None:
        secret = "a secret or the token in a workflow"
        for expression in (
            "${{ github.token }}",
            "${{ GitHub . Token }}",
            "${{ github['token'] }}",
            "${{ GITHUB [ 'TOKEN' ] }}",
            "${{ github[format('{0}en', 'tok')] }}",
            "${{ github.* }}",
            "${{ toJSON(github) }}",
            "${{ github.sha || github.token }}",
            "${{ secrets.EXAMPLE }}",
            "${{SECRETS['EXAMPLE']}}",
            "${{ toJSON(secrets) }}",
            "${{ format('}}', secrets.EXAMPLE) }}",
        ):
            with self.subTest(expression):
                self.assert_problem("VALUE: example", f"VALUE: {expression}", secret)
                self.assert_problem("text: example", f"text: {expression}", secret)
        for text in (
            "secrets.EXAMPLE",
            "github.token",
            "${{ needs.secrets.result }}",
            "${{ needs.github.result }}",
            "${{ env.my-secrets }}",
            "${{ env.github-token }}",
            "${{ github.sha }}",
            "${{ github.event.pull_request.title }}",
            "${{ github.event.pull_request.base.sha || github.event.before }}",
            "${{ github.token_name }}",
        ):
            with self.subTest(text):
                self.assert_problem("VALUE: example", f"VALUE: {text}")

    def test_D04_N2_every_pull_request_event_counts(self) -> None:
        for event in ("pull_request_review", "pull_request_review_comment"):
            with self.subTest(event):
                text = WORKFLOW.replace("  pull_request:", f"  {event}:")
                text = text.replace("VALUE: example", "VALUE: ${{ secrets.EXAMPLE }}")
                [problem] = check_workflows.check_text(text)
                self.assertIn("a secret or the token in a workflow", problem)

    def test_D04_N2_expressions_in_scripts_are_refused(self) -> None:
        script = "an expression inside a script"
        self.assert_problem('echo "$VALUE"', "echo ${{ github.head_ref }}", script)
        self.assert_problem(
            'run: echo "$VALUE"', "run: |\n          echo ${{ env.VALUE }}", script
        )
        self.assert_problem("text: example", "Script: ${{ github.head_ref }}", script)
        self.assert_problem("text: example", "text: ${{ github.head_ref }}")

    def test_D04_N2_settings_outside_the_policy_are_refused(self) -> None:
        refused = "not covered by the workflow policy: "
        self.assert_problem("name: Example", "defaults: x", f"{refused}defaults")
        for key in ("if", "continue-on-error", "container", "services", "environment", "uses"):
            with self.subTest(job=key):
                self.assert_problem("    steps:", f"    {key}: x\n    steps:", f"{refused}{key}")
        for key in ("if", "continue-on-error", "shell"):
            with self.subTest(step=key):
                self.assert_problem(
                    "        run:", f"        {key}: x\n        run:", f"{refused}{key}"
                )

    def test_D04_N2_incomplete_workflows_are_refused(self) -> None:
        text = WORKFLOW
        cases = {
            "expected at least one job": text[: text.index("  check:")],
            "expected keys with values": text[: text.index("    runs-on")],
            "expected a list of steps": text[: text.index("      - uses")],
            "a step needs either run or uses": text.replace('        run: echo "$VALUE"\n', ""),
            "run must be a text": text.replace(' echo "$VALUE"', ""),
            "must start with a key": "# nothing\n",
        }
        for reason, content in cases.items():
            with self.subTest(reason):
                [problem] = check_workflows.check_text(content)
                self.assertIn(reason, problem)
        self.assert_problem(
            "        run:", "        uses: x\n        run:", "a step needs either run or uses"
        )

    def test_D04_N2_yaml_is_read_as_a_yaml_reader_does(self) -> None:
        text = (
            "# comment\n"
            "plain: a b#c # comment\n"
            "single: 'it''s # text: here' # comment\n"
            'double: "a: b" # comment\n'
            "list: [a, b-1]\n"
            "empty: {}\n"
            "nothing: # comment\n"
            "literal: |\n"
            "  # text\n"
            "\n"
            "    key: value\n"
            "# comment\n"
            "items:\n"
            "  - one: 1\n"
            "    two:\n"
            "      three: 3\n"
            "  - four\n"
        )
        self.assertEqual(
            check_workflows.Parser(text).document(),
            {
                "plain": "a b#c",
                "single": "it's # text: here",
                "double": "a: b",
                "list": ["a", "b-1"],
                "empty": {},
                "nothing": None,
                "literal": "# text\n\n  key: value",
                "items": [{"one": "1", "two": {"three": "3"}}, "four"],
            },
        )

    def test_D04_N2_yaml_that_could_be_misread_is_refused(self) -> None:
        for name, text in {
            "duplicate key": "a: 1\na: 2\n",
            "anchor": "a: &x 1\n",
            "alias": "a: *x\n",
            "merge key": "<<: 1\n",
            "tag": "a: !!str 1\n",
            "folded block": "a: >\n  b\n",
            "block without final line break": "a: |-\n  b\n",
            "block with all final line breaks": "a: |+\n  b\n",
            "block with given indentation": "a: |2\n  b\n",
            "flow mapping": "a: {b: 1}\n",
            "escape": 'a: "\\x73"\n',
            "value on two lines": "a: b\n  c\n",
            "quoted value on two lines": "a: 'b\n  c'\n",
            "quoted key": "'a': 1\n",
            "nested mapping in one line": "a: b: c\n",
            "second document": "a: 1\n---\nb: 2\n",
            "tab": "a:\tb\n",
            "carriage return": "a: 1\r\n",
            "Unicode line separator": "a: 1 #\u2028b: 2\n",
            "indented start": "  a: 1\n",
            "wrong indentation": "a:\n    b: 1\n  c: 2\n",
            "wrong indentation in a list": "a:\n  - b\n    - c\n",
            "wrong indentation in a block": "a: |\n    b\n  c\n",
            "list without indentation": "a:\n- b\n",
        }.items():
            with self.subTest(name), self.assertRaises(check_workflows.WorkflowError):
                check_workflows.Parser(text).document()

    def test_D04_N2_other_files_in_the_directory_are_reported(self) -> None:
        (self.tmp / "good.yml").write_text(WORKFLOW, encoding="utf-8")
        self.assertEqual(self.check(str(self.tmp)).returncode, 0)
        (self.tmp / "link.yml").symlink_to("good.yml")
        (self.tmp / "folder.yml").mkdir()
        (self.tmp / "-notes.txt").write_text("synthetic\n", encoding="utf-8")
        (self.tmp / "binary.yaml").write_bytes(b"\xff\xfe\0")
        result = self.check(str(self.tmp))
        self.assertEqual(result.returncode, 1)
        for name in ("link.yml", "folder.yml", "-notes.txt"):
            self.assertIn(f"'{name}': only regular .yml and .yaml files", result.stderr)
        self.assertIn("'binary.yaml': the file is not UTF-8 text", result.stderr)
        self.assertIn("workflows: 5, problems: 4", result.stderr)

    def test_D04_N2_check_that_cannot_be_completed_is_an_error(self) -> None:
        cases = {
            "holds no workflow": (str(self.tmp),),
            "No such file": (str(self.tmp / "missing"),),
            "usage: ": (),
        }
        for reason, args in cases.items():
            with self.subTest(reason):
                result = self.check(*args)
                self.assertEqual(result.returncode, 2)
                self.assertIn(reason, result.stderr)


if __name__ == "__main__":
    unittest.main()
