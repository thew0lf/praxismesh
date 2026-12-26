# SPDX-License-Identifier: Apache-2.0
"""Tests for build task B01: dependency inventory and licence check.

Each test writes a lock file, review records and the metadata of installed packages.
"""

import json
import os
import subprocess
import unittest
from unittest import mock

from packages import DIGEST, ProjectTest


class InventoryTest(ProjectTest):
    def run_inventory(self, *args: str) -> subprocess.CompletedProcess[str]:
        return self.run_command("inventory", "--packages", str(self.site), *args)

    def check(self, *expected: str) -> None:
        """Write the project, compare all problems, and start again with an empty project."""
        self.write_project()
        result = self.run_inventory()
        *problems, summary = result.stderr.splitlines()
        self.assertEqual(len(problems), len(expected), result.stderr)
        for problem, text in zip(problems, expected, strict=True):
            self.assertIn(text, problem)
        self.assertEqual(result.returncode, 1 if expected else 0)
        self.assertIn(f"problems: {len(expected)}", summary)
        self.clear()

    def assert_incomplete(self, reason: str) -> None:
        result = self.run_inventory()
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("inventory failed: ", result.stderr)
        self.assertIn(reason, result.stderr)
        self.assertEqual(result.stdout, "")

    def test_B01_N3_disallowed_licence_fails(self) -> None:
        for use in ("runtime", "development"):
            for licence in ("GPL-3.0-only", "AGPL-3.0-only", "MPL-2.0", "BUSL-1.1"):
                with self.subTest(use=use, licence=licence):
                    self.add("fixture", f"License-Expression: {licence}", use=use, direct=True)
                    self.check(
                        "fixture 1.0: a direct dependency without a review record",
                        f"fixture 1.0: licence '{licence}' is not allowed",
                    )

    def test_B01_N3_disallowed_licence_of_a_transitive_package_fails(self) -> None:
        self.add("parent", "License-Expression: MIT", needs="child", direct=True)
        self.review("parent", "MIT")
        self.add("child", "License-Expression: GPL-3.0-only")
        self.check("child 1.0: licence 'GPL-3.0-only' is not allowed")

    def test_B01_N3_expression_passes_only_if_every_licence_is_allowed(self) -> None:
        for licence in (
            "MIT AND GPL-3.0-only",
            "MIT AND (ISC AND MPL-2.0)",
            "Apache-2.0 WITH LLVM-exception",
            "MIT ISC",
            "MIT AND",
            "AND",
        ):
            with self.subTest(licence):
                self.add("fixture", f"License-Expression: {licence}")
                self.check("is not allowed for this use")
        for licence in ("Apache-2.0 AND BSD-2-Clause", "(MIT AND BSD-3-Clause) AND ISC"):
            with self.subTest(licence):
                self.add("fixture", f"License-Expression: {licence}")
                self.check()

    def test_B01_N3_licence_that_is_not_clear_fails(self) -> None:
        classifier = "Classifier: License :: OSI Approved :: "
        for metadata in (
            (),
            ("License: UNKNOWN",),
            ("License: BSD",),
            ("License: see the file",),
            (f"{classifier}BSD License",),
            (f"{classifier}Apache Software License",),
            (f"{classifier}MIT License", f"{classifier}GNU General Public License (GPL)"),
            ("Classifier: License :: Other/Proprietary License",),
            ("Classifier: Topic :: MIT License",),
        ):
            with self.subTest(metadata):
                self.add("fixture", *metadata)
                self.check("is not allowed for this use")

    def test_B01_N3_licence_in_older_metadata_is_read(self) -> None:
        classifier = "Classifier: License :: OSI Approved :: "
        cases: tuple[tuple[str, tuple[str, ...]], ...] = (
            ("MIT", ("License: MIT",)),
            ("MIT", ("License: MIT", "Classifier: License :: OSI Approved")),
            ("MIT", ("License: The full text", f"{classifier}MIT License")),
            ("MIT", ("License: UNKNOWN", f"{classifier}MIT License")),
            ("ISC", (f"{classifier}ISC License (ISCL)", "Classifier: Topic :: Software")),
            ("BSD-2-Clause", ("License: BSD 2-Clause License",)),
            ("BSD-3-Clause", ("License: BSD 3-Clause License",)),
            ("BSD-3-Clause", ("License: BSD-3-Clause", f"{classifier}BSD License")),
            ("Apache-2.0", ("License: Apache License 2.0",)),
            ("Apache-2.0", ("License: Apache License, Version 2.0",)),
            ("Apache-2.0", ("License: Apache-2.0", f"{classifier}Apache Software License")),
            ("MPL-2.0", (f"{classifier}Mozilla Public License 2.0 (MPL 2.0)",)),
            ("GPL-3.0-only", ("License: MIT", "License-Expression: GPL-3.0-only")),
        )
        for licence, metadata in cases:
            with self.subTest(metadata):
                self.add("fixture", *metadata)
                self.review("unrelated", "MIT")
                self.write_project()
                [entry] = json.loads(self.run_inventory("--json").stdout)
                self.assertEqual(entry["licence"], licence)
                self.clear()

    def test_B01_N3_contradictory_licences_fail(self) -> None:
        classifier = "Classifier: License :: OSI Approved :: "
        for metadata in (
            ("License: MIT", f"{classifier}GNU General Public License (GPL)"),
            ("License: MIT", f"{classifier}BSD License"),
            ("License: MIT License", "Classifier: License :: Other/Proprietary License"),
            ("License: BSD", f"{classifier}MIT License"),
        ):
            with self.subTest(metadata):
                self.add("fixture", *metadata)
                self.check("licence 'unknown' is not allowed for this use")

    def test_B01_N3_unclear_word_does_not_contradict_the_record(self) -> None:
        for word, licence in (
            ("UNKNOWN", "MIT"), ("BSD", "BSD-3-Clause"), ("Apache", "Apache-2.0"),
        ):  # fmt: skip
            with self.subTest(word):
                self.add("fixture", f"License: {word}")
                self.review("fixture", licence)
                self.check()

    def test_B01_N3_record_replaces_a_missing_licence_only_if_it_is_verified(self) -> None:
        verified = {"licence_status": "verified", "reviewer": "Synthetic Reviewer"}
        no_person = ("declares no clear licence, and no person has verified 'MIT'",)
        no_record = (
            "a direct dependency without a review record for this version",
            "licence 'unknown' is not allowed for this use",
        )
        unverified: dict[str, tuple[dict[str, str], tuple[str, ...]]] = {
            "not verified": ({"licence_status": "to verify"}, no_person),
            "no reviewer": ({"reviewer": "null"}, no_person),
            "other version": ({"version": '"0.9"'}, no_record),
            "no version": ({"version": '""'}, no_record),
        }
        uses = {
            "runtime": {"use": "runtime"},
            "development": {"distribution": "bundled"},
        }
        for use, fields in uses.items():
            for metadata in ((), ("License: see the file",)):
                with self.subTest(use=use, metadata=metadata):
                    self.add("fixture", *metadata, use=use, direct=True)
                    self.review("fixture", "MIT", **verified | fields)
                    self.check()
            for name, (changes, expected) in unverified.items():
                with self.subTest(use=use, case=name):
                    self.add("fixture", use=use, direct=True)
                    self.review("fixture", "MIT", **verified | fields | changes)
                    self.check(*expected)

    def test_B01_N3_only_named_licences_may_wait_for_their_review(self) -> None:
        for licence in ("unknown", "BUSL-1.1", "AGPL-3.0-only", "Proprietary"):
            for metadata in ((), (f"License: {licence}",)):
                with self.subTest(licence=licence, metadata=metadata):
                    self.add("fixture", *metadata, direct=True)
                    self.review("fixture", licence)
                    self.check(f"licence '{licence}' is not allowed for this use")

    def test_B01_N3_only_a_recorded_development_tool_may_wait_for_its_review(self) -> None:
        for licence in ("MPL-2.0", "PSF-2.0"):
            with self.subTest(licence):
                self.add("fixture", f"License-Expression: {licence}")
                self.review("fixture", licence)
                self.check()

        metadata = "License-Expression: MPL-2.0"
        refused = "licence 'MPL-2.0' is not allowed for this use"
        cases: dict[str, tuple[str, dict[str, str]]] = {
            "runtime package": ("runtime", {}),
            "runtime package and record": ("runtime", {"use": "runtime"}),
            "record for another use": ("development", {"use": "runtime"}),
            "given to others": ("development", {"distribution": "bundled"}),
            "other ecosystem": ("development", {"ecosystem": "ubuntu"}),
        }
        for name, (use, changes) in cases.items():
            with self.subTest(name):
                self.add("fixture", metadata, use=use, direct=use == "runtime")
                self.review("fixture", "MPL-2.0", **changes)
                self.check(refused)

        self.add("parent", "License-Expression: MIT", use="runtime", direct=True, needs="fixture")
        self.review("parent", "MIT", use="runtime")
        self.add("fixture", metadata)
        self.review("fixture", "MPL-2.0")
        self.check(refused)

    def test_B01_N3_licence_that_differs_from_the_record_fails(self) -> None:
        self.add("fixture", "License-Expression: ISC")
        self.review("fixture", "MIT")
        self.check("declares the licence 'ISC', but its record says 'MIT'")
        self.add("fixture")
        self.review("fixture", "MIT")
        self.check()

    def test_B01_N3_direct_dependency_without_a_record_fails(self) -> None:
        for use in ("runtime", "development"):
            with self.subTest(use):
                self.add("fixture", "License-Expression: MIT", use=use, direct=True)
                self.check("a direct dependency without a review record")

    def test_B01_N3_missing_digest_fails(self) -> None:
        wheel = f'{{ url = "x", hash = "{DIGEST}" }}'
        for name, files in {
            "no files": "",
            "no digest": 'wheels = [{ url = "x" }]',
            "one of two": f'wheels = [{wheel}, {{ url = "y" }}]',
            "source without digest": f'wheels = [{wheel}]\nsdist = {{ url = "x" }}',
            "other algorithm": f'wheels = [{{ url = "x", hash = "md5:{"0" * 32}" }}]',
            "too long": f'wheels = [{{ url = "x", hash = "{DIGEST}0" }}]',
        }.items():
            with self.subTest(name):
                self.add("fixture", "License-Expression: MIT", files=files)
                self.check("a file without a SHA-256 digest")

    def test_B01_P1_inventory_shows_each_field(self) -> None:
        self.add("tool-a", "License-Expression: MIT", direct=True, needs="helper")
        self.add("helper", "License-Expression: ISC")
        self.add("library", "License-Expression: Apache-2.0", use="runtime", direct=True)
        reviewer = "Synthetic Reviewer"
        self.review(
            "Tool.A", "MIT", version='"1.0"', licence_status="verified", reviewer=reviewer
        )
        self.review(
            "helper", "ISC", version='"0.9"', licence_status="verified", reviewer=reviewer
        )
        self.review("library", "Apache-2.0", version='"1.0"', use="runtime", reviewer=reviewer)
        self.write_project()
        result = self.run_inventory("--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("packages: 3, licences to verify: 2, problems: 0", result.stderr)
        common = {"ecosystem": "pypi", "version": "1.0", "digests": [DIGEST]}
        self.assertEqual(
            json.loads(result.stdout),
            [
                common | {"name": "tool-a", "use": "development", "direct": True,
                          "licence": "MIT", "licence_status": "verified"},
                common | {"name": "helper", "use": "development", "direct": False,
                          "licence": "ISC", "licence_status": "to verify"},
                common | {"name": "library", "use": "runtime", "direct": True,
                          "licence": "Apache-2.0", "licence_status": "to verify"},
            ],
        )  # fmt: skip
        self.assertIn(
            "helper 1.0: development, 'ISC', to verify\n", self.run_inventory().stdout
        )

    def test_B01_N3_licence_without_a_named_reviewer_is_not_verified(self) -> None:
        cases: dict[str, tuple[dict[str, str], str]] = {
            "missing": ({}, "to verify"),
            "no value": ({"reviewer": ""}, "to verify"),
            "empty": ({"reviewer": '""'}, "to verify"),
            "space": ({"reviewer": '" "'}, "to verify"),
            "null": ({"reviewer": "null"}, "to verify"),
            "Null": ({"reviewer": "Null"}, "to verify"),
            "tilde": ({"reviewer": "~"}, "to verify"),
            "list": ({"reviewer": "[a, b]"}, "to verify"),
            "named": ({"reviewer": "Synthetic Reviewer"}, "verified"),
        }
        for name, (reviewer, status) in cases.items():
            with self.subTest(name):
                self.add("fixture", "License-Expression: MIT")
                self.review(
                    "fixture", "MIT", version='"1.0"', licence_status="verified", **reviewer
                )
                self.write_project()
                [entry] = json.loads(self.run_inventory("--json").stdout)
                self.assertEqual(entry["licence_status"], status)
                self.clear()

    def test_B01_N3_environment_that_differs_from_the_lock_is_an_error(self) -> None:
        self.review("unrelated", "MIT")
        self.add("fixture", "License-Expression: MIT", installed="1.1")
        self.write_project()
        self.assert_incomplete("not installed in the locked version: fixture 1.0")
        self.site = self.tmp / "missing"
        self.assert_incomplete("not installed in the locked version: fixture 1.0")

    def test_B01_N3_the_version_that_python_imports_must_be_the_locked_one(self) -> None:
        self.add("fixture", "License-Expression: MIT")
        self.write_project()
        locked, self.site = self.site, self.tmp / "other"
        self.site.mkdir()
        self.install("fixture", "Version: 1.1", "License-Expression: MIT")
        inherited = [path for path in [os.environ.get("PYTHONPATH")] if path]
        for first, second, code in ((locked, self.site, 0), (self.site, locked, 2)):
            path = os.pathsep.join([str(first), str(second), *inherited])
            with self.subTest(first=first.name), mock.patch.dict(os.environ, PYTHONPATH=path):
                result = self.run_command("inventory")
                self.assertEqual(result.returncode, code, result.stderr)
        self.assertIn("not installed in the locked version: fixture 1.0", result.stderr)

    def test_B01_N3_files_that_cannot_be_read_are_an_error(self) -> None:
        self.add("fixture", "License-Expression: MIT")
        self.review("fixture", "MIT")
        self.write_project()
        lock, reviews = (
            (self.tmp / name).read_text(encoding="utf-8")
            for name in ("uv.lock", "supply-chain/reviews.yaml")
        )
        for reason, content in {
            "uv.lock has unexpected content": "version = 1\n",
            "uv.lock has unexpected content: ": lock.replace('virtual = "."', 'virtual = "x"'),
            "name and version must be text": lock.replace('version = "1.0"', "version = 1"),
            "TOMLDecodeError": "[[package]\n",
            "missing is needed but not locked": lock.replace(
                "dependencies = []", 'dependencies = [{ name = "missing" }]'
            ),
            "a package is listed twice": lock + self.locked[0],
        }.items():
            with self.subTest(reason):
                self.write_files(content, reviews)
                self.assert_incomplete(reason)
        for reason, content in {
            "expected a list of reviews": "other: x\n",
            "record 1 has no fields": "reviews:\n  - x\n",
            "record 1: missing or empty: use": reviews.replace("    use: development\n", ""),
            "record 1: missing or empty: version": reviews.replace('    version: "1.0"\n', ""),
            "missing or empty: licence": reviews.replace("licence: MIT", "licence: null"),
            "missing or empty: licence\n": reviews.replace("licence: MIT", 'licence: ""'),
            "missing or empty: ecosystem": reviews.replace("ecosystem: pypi", "ecosystem:"),
            "missing or empty: integration": reviews.replace("integration: imported", "x: y"),
            "use 'other' is not one": reviews.replace("use: development", "use: other"),
            "distribution 'other' is not": reviews.replace("not_distributed", "other"),
            "integration 'other' is not": reviews.replace("imported", "other"),
            "two records for fixture": reviews + reviews.removeprefix("reviews:\n"),
            "reviews.yaml: line 2": reviews.replace("- name: fixture", "- name: &x fixture"),
        }.items():
            with self.subTest(reason):
                self.write_files(lock, content)
                self.assert_incomplete(reason)
        (self.tmp / "uv.lock").unlink()
        self.assert_incomplete("No such file")


if __name__ == "__main__":
    unittest.main()
