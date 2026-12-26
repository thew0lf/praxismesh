# SPDX-License-Identifier: Apache-2.0
"""Tests for build task D06: SBOM, licence policy, exceptions and licence changes.

Except for one test that needs the real Trivy, a stand-in lists the packages (packages.py).
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
import unittest
from datetime import UTC, date, datetime, timedelta
from importlib import metadata
from pathlib import Path
from unittest import mock

from packages import DIGEST, VERIFIED, ProjectTest, write_stand_in
from support import DELIVERY, ROOT

import licence_policy  # noqa: E402  support.py adds the directory of the delivery tools

TRIVY = ROOT / ".tools" / "bin" / "trivy"
ENVIRONMENT = ROOT / ".venv"
TOOLS_LOCK = DELIVERY / "supply-chain-tools.lock"


def days_from_now(days: int) -> str:
    return (datetime.now(UTC).date() + timedelta(days=days)).isoformat()


class SbomTest(ProjectTest):
    def setUp(self) -> None:
        super().setUp()
        self.trivy = write_stand_in(self.tmp / "bin" / "trivy")
        self.out = self.tmp / "sbom.json"

    def build(self, out: Path | None = None) -> subprocess.CompletedProcess[str]:
        return self.run_command(
            "sbom", "--env", str(self.site), "--out", str(out or self.out),
            "--trivy", str(self.trivy),
        )  # fmt: skip

    def build_project(self, out: Path | None = None) -> None:
        self.write_project()
        result = self.build(out)
        self.assertEqual(result.returncode, 0, result.stderr)

    def check(self, *expected: str) -> None:
        """Build the SBOM, compare all licence problems, and start with an empty project."""
        self.build_project()
        result = self.run_command("licences", str(self.out))
        *problems, summary = result.stderr.splitlines()
        self.assertEqual(len(problems), len(expected), result.stderr)
        for problem, text in zip(problems, expected, strict=True):
            self.assertIn(text, problem)
        self.assertEqual(result.returncode, 1 if expected else 0)
        self.assertTrue(summary.startswith(f"result: {'fail' if expected else 'pass'}, "))
        self.clear()

    def packages(self) -> list[dict[str, object]]:
        """Return the packages in the SBOM, without the project."""
        document = json.loads(self.out.read_text(encoding="utf-8"))
        return [p for p in document["packages"] if p["SPDXID"] != "SPDXRef-Project"]

    def assert_failed(self, result: subprocess.CompletedProcess[str], reason: str) -> None:
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn(reason, result.stderr)


class InventoryTest(SbomTest):
    def compare_with_the_lock(self) -> None:
        """Compare the SBOM with the real uv.lock and check its licences."""
        lock = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
        locked = {
            (package["name"], package["version"]): {
                file["hash"] for file in [*package["wheels"], package["sdist"]]
            }
            for package in lock["package"]
            if package["name"] != "praxismesh"
        }
        found = {
            (package["name"], package["versionInfo"]): {
                f"sha256:{checksum['checksumValue']}" for checksum in package["checksums"]
            }
            for package in self.packages()
        }
        self.assertEqual(found, locked)

        command = [sys.executable, str(DELIVERY / "supply_chain.py"), "licences", "--json"]
        result = subprocess.run([*command, str(self.out)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("result: pass", result.stderr)
        entries = json.loads(result.stdout)
        self.assertEqual({(e["name"], e["version"]) for e in entries}, locked.keys())
        for entry in entries:
            self.assertTrue(entry["licence"], entry["name"])
        project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        self.assertEqual(
            {entry["name"] for entry in entries if entry["direct"]},
            set(project["dependency-groups"]["dev"]),
        )

    def test_D06_P1_real_lock_passes_and_the_sbom_lists_every_package(self) -> None:
        # The real metadata, but not other packages that this Python may have.
        lock = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
        for package in lock["package"]:
            if package["name"] != "praxismesh":
                text = metadata.distribution(package["name"]).read_text("METADATA")
                folder = self.site / f"{package['name']}.dist-info"
                folder.mkdir()
                (folder / "METADATA").write_text(str(text), encoding="utf-8")
        command = [
            sys.executable, str(DELIVERY / "supply_chain.py"), "sbom", "--env", str(self.site),
            "--out", str(self.out), "--trivy", str(self.trivy),
        ]  # fmt: skip
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("is not the pinned Trivy", result.stderr)
        self.compare_with_the_lock()

    @unittest.skipUnless(
        TRIVY.exists() and ENVIRONMENT.exists(),
        "needs the real Trivy in .tools/bin and the locked packages in .venv; the Trivy "
        "release is not recorded in supply-chain-tools.lock yet",
    )
    def test_D06_P1_real_trivy_lists_every_package_of_the_real_lock(self) -> None:
        command = [
            sys.executable, str(DELIVERY / "supply_chain.py"), "sbom",
            "--env", str(ENVIRONMENT), "--out", str(self.out),
        ]  # fmt: skip
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("WARNING", result.stderr)
        self.compare_with_the_lock()

    def test_D06_P1_sbom_holds_the_exact_coordinates_and_the_dependency_tree(self) -> None:
        self.add("tool", "License-Expression: MIT", direct=True, needs="helper")
        self.add("helper", "License-Expression: ISC")
        self.add("library", "License-Expression: Apache-2.0", use="runtime", direct=True)
        self.build_project()
        document = json.loads(self.out.read_text(encoding="utf-8"))
        self.assertEqual(document["spdxVersion"], "SPDX-2.3")
        self.assertIn("Tool: stand-in", document["creationInfo"]["creators"])
        self.assertNotIn(str(self.tmp), self.out.read_text(encoding="utf-8"))
        ids = {package["name"]: package["SPDXID"] for package in document["packages"]}
        self.assertEqual(len(set(ids.values())), 4)
        [tool] = [package for package in document["packages"] if package["name"] == "tool"]
        self.assertEqual(tool["versionInfo"], "1.0")
        self.assertEqual(tool["licenseDeclared"], "MIT")
        self.assertEqual(
            tool["checksums"],
            [{"algorithm": "SHA256", "checksumValue": DIGEST.removeprefix("sha256:")}],
        )
        self.assertEqual(tool["externalRefs"][0]["referenceLocator"], "pkg:pypi/tool@1.0")
        relations = {
            (r["spdxElementId"], r["relationshipType"], r["relatedSpdxElement"])
            for r in document["relationships"]
        }
        self.assertEqual(
            relations,
            {
                ("SPDXRef-DOCUMENT", "DESCRIBES", ids["praxismesh"]),
                (ids["praxismesh"], "DEPENDS_ON", ids["library"]),
                (ids["tool"], "DEPENDS_ON", ids["helper"]),
                (ids["tool"], "DEV_DEPENDENCY_OF", ids["praxismesh"]),
            },
        )
        entries = json.loads(self.run_command("licences", "--json", str(self.out)).stdout)
        self.assertEqual(
            {(entry["name"], entry["use"], entry["direct"]) for entry in entries},
            {
                ("tool", "development", True),
                ("helper", "development", False),
                ("library", "runtime", True),
            },
        )

    def test_D06_N8_file_without_a_digest_in_the_lock_stops_the_sbom(self) -> None:
        for name, files in {
            "no files": "",
            "one of two": f'wheels = [{{ hash = "{DIGEST}" }}, {{ url = "x" }}]',
            "other algorithm": f'wheels = [{{ hash = "md5:{"0" * 32}" }}]',
        }.items():
            with self.subTest(name):
                self.add("fixture", "License-Expression: MIT", files=files)
                self.write_project()
                self.assert_failed(self.build(), "a file without a SHA-256 digest")
                self.assertFalse(self.out.exists())
                self.clear()

    def test_D06_N9_two_versions_of_one_package_stay_two_entries(self) -> None:
        other = "sha256:" + "1" * 64
        self.add("fixture", "License-Expression: MIT", direct=True)
        self.add(
            "fixture", "License-Expression: GPL-3.0-only", version="2.0",
            files=f'wheels = [{{ hash = "{other}" }}]',
        )  # fmt: skip
        self.review("fixture", "MIT")
        self.build_project()
        self.assertEqual(
            [
                (p["name"], p["versionInfo"], p["licenseDeclared"], p["checksums"])
                for p in self.packages()
            ],
            [
                ("fixture", version, licence, [{"algorithm": "SHA256", "checksumValue": value}])
                for version, licence, value in (
                    ("1.0", "MIT", "0" * 64),
                    ("2.0", "GPL-3.0-only", "1" * 64),
                )
            ],
        )
        result = self.run_command("licences", str(self.out))
        self.assertIn("fixture 1.0: development, 'MIT'", result.stdout)
        self.assertIn("fixture 2.0: licence 'GPL-3.0-only' is not allowed", result.stderr)
        self.assertIn("packages: 2, licences to verify: 2, problems: 1", result.stderr)

    def test_D06_N9_unresolved_version_is_recorded_and_never_passes(self) -> None:
        self.add("fixture", "License-Expression: MIT")
        self.install("ghost", "License-Expression: MIT")
        self.build_project()
        versions = {package["name"]: package["versionInfo"] for package in self.packages()}
        self.assertEqual(versions, {"fixture": "1.0", "ghost": "unresolved"})
        result = self.run_command("licences", str(self.out))
        self.assert_failed(result, "ghost: its version could not be resolved")
        self.assertIn("result: incomplete", result.stderr)

    def test_D06_N9_installed_package_outside_the_lock_fails(self) -> None:
        self.add("fixture", "License-Expression: MIT")
        self.install("extra", "Version: 1.0", "License-Expression: MIT")
        self.check("extra 1.0: a file without a SHA-256 digest")

    def test_D06_N10_unavailable_trivy_is_an_error_and_leaves_no_older_result(self) -> None:
        self.add("fixture", "License-Expression: MIT")
        self.write_project()
        broken = {
            "No such file": None,
            "trivy exited with 3: synthetic": "echo synthetic >&2; exit 3",
            "trivy exited with 0": "exit 0",
            "Expecting value": 'echo text > "$5"',
            "wrote no SPDX document": 'echo [] > "$5"',
            "unexpected trivy document": 'echo {} > "$5"',
            "did not find in the locked version: fixture 1.0": 'echo \'{"packages": []}\' > "$5"',
        }
        for reason, script in broken.items():
            with self.subTest(reason):
                self.out.write_text("older result\n", encoding="utf-8")
                self.trivy.unlink(missing_ok=True)
                if script is not None:
                    self.trivy.write_text(f"#!/bin/sh\n{script}\n", encoding="utf-8")
                    self.trivy.chmod(0o755)
                self.assert_failed(self.build(), reason)
                self.assertFalse(self.out.exists())

    def test_D06_N10_only_the_installed_pinned_trivy_is_used_by_default(self) -> None:
        checkout = self.tmp / "checkout"
        shutil.copytree(
            DELIVERY, checkout / "tools" / "delivery",
            ignore=shutil.ignore_patterns("__pycache__", "*.lock"),
        )  # fmt: skip
        self.add("fixture", "License-Expression: MIT")
        self.write_project()
        lock = checkout / "tools" / "delivery" / TOOLS_LOCK.name
        installed = checkout / ".tools" / "bin" / "trivy"

        def build() -> subprocess.CompletedProcess[str]:
            command = [
                sys.executable, str(checkout / "tools" / "delivery" / "supply_chain.py"),
                "sbom", "--project", str(self.tmp), "--env", str(self.site),
                "--out", str(self.out),
            ]  # fmt: skip
            # The stand-in is on PATH too, where it must not be found.
            path = f"{self.trivy.parent}{os.pathsep}{os.environ['PATH']}"
            return subprocess.run(
                command, capture_output=True, text=True, env=os.environ | {"PATH": path}
            )

        def write_lock(name: str, version: str, digest: str = "0" * 64) -> None:
            text = TOOLS_LOCK.read_text(encoding="utf-8").partition("[[tool]]")[0]
            machine = f"{os.uname().sysname.lower()}-{os.uname().machine}"
            lock.write_text(
                f'{text}[[tool]]\nname = "{name}"\nversion = "{version}"\n'
                f'platform = "{machine}"\nurl = "https://example.invalid/x"\n'
                f'sha256 = "{digest}"\nmember = "x"\nversion_args = ["--version"]\n',
                encoding="utf-8",
            )

        write_lock("trivy", "1.2.3", digest="")
        self.assert_failed(build(), "trivy: no SHA-256 is recorded")
        write_lock("other", "1.2.3")
        self.assert_failed(build(), "has no entry for trivy")
        write_lock("trivy", "1.2.3")
        self.assert_failed(build(), "trivy is not installed; run")
        write_stand_in(installed)
        result = build()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("WARNING", result.stderr)
        write_lock("trivy", "1.2.4")
        self.assert_failed(build(), "does not report version 1.2.4")

    def test_D06_N10_inherited_trivy_settings_are_not_passed_on(self) -> None:
        # The stand-in stops if it gets them.
        self.add("fixture", "License-Expression: MIT")
        with mock.patch.dict(os.environ, {"TRIVY_SKIP_DIRS": "site-packages"}):
            self.build_project()

    def test_D06_N10_missing_library_is_an_error_and_not_a_problem(self) -> None:
        command = [sys.executable, "-S", str(DELIVERY / "supply_chain.py"), "files"]
        environment = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
        result = subprocess.run(command, capture_output=True, text=True, env=environment)
        self.assert_failed(result, "run uv sync --frozen")
        self.assertNotIn("Traceback", result.stderr)

    def test_D06_N10_repository_lock_names_a_whole_release_or_none(self) -> None:
        tools = tomllib.loads(TOOLS_LOCK.read_text(encoding="utf-8"))["tool"]
        self.assertEqual({tool["name"] for tool in tools}, {"trivy", "uv"})
        for tool in tools:
            with self.subTest(tool["name"]):
                known = {bool(tool[field]) for field in ("version", "url", "sha256")}
                self.assertEqual(len(known), 1, "fill in version, url and sha256 together")

    def test_D06_N10_trivy_document_that_could_be_misread_is_an_error(self) -> None:
        self.add("fixture", "License-Expression: MIT")
        self.write_project()
        package = {
            "name": "fixture",
            "versionInfo": "1.0",
            "externalRefs": [
                {"referenceType": "purl", "referenceLocator": "pkg:pypi/fixture@1.0"}
            ],
        }
        cases: dict[str, dict[str, object]] = {
            "library without a package URL": {"externalRefs": []},
            "two package URLs": {"externalRefs": package["externalRefs"] * 2},  # type: ignore[operator]
            "malformed package URL": {
                "externalRefs": [{"referenceType": "purl", "referenceLocator": "fixture"}]
            },
            "version is a number": {"versionInfo": 1},
        }
        for name, changes in {"valid": {}, **cases}.items():
            with self.subTest(name):
                content = json.dumps({"packages": [package | changes]})
                self.assertNotIn("'", content)
                self.trivy.write_text(
                    f"#!/bin/sh\nprintf '%s' '{content}' > \"$5\"\n", encoding="utf-8"
                )
                result = self.build()
                if name == "valid":
                    self.assertEqual(result.returncode, 0, result.stderr)
                else:
                    self.assert_failed(result, "unexpected trivy document")

    def test_D06_N10_file_that_is_not_an_sbom_is_an_error(self) -> None:
        self.add("fixture", "License-Expression: MIT")
        self.build_project()
        document = json.loads(self.out.read_text(encoding="utf-8"))
        project, package = document["packages"]
        for name, content in {
            "no JSON": "text",
            "no document": "[]",
            "no relationships": json.dumps(document | {"relationships": None}),
            "no project": json.dumps(document | {"packages": [package]}),
            "no package": json.dumps(document | {"packages": [project]}),
            "no version": json.dumps(
                document | {"packages": [project, package | {"versionInfo": ""}]}
            ),
        }.items():
            with self.subTest(name):
                self.out.write_text(content, encoding="utf-8")
                for args in (("licences",), ("diff", str(self.out))):
                    result = self.run_command(*args, str(self.out))
                    self.assert_failed(result, "is not an SBOM of this script")


class LicencePolicyTest(SbomTest):
    def test_D06_N1_gpl_package_fails(self) -> None:
        for use in ("runtime", "development"):
            with self.subTest(use):
                self.add("fixture", "License-Expression: GPL-3.0-only", use=use, direct=True)
                self.review("fixture", "GPL-3.0-only", use=use)
                self.check("fixture 1.0: licence 'GPL-3.0-only' is not allowed for this use")

    def test_D06_N1_denied_licence_fails_even_with_a_verified_record(self) -> None:
        for licence in ("BUSL-1.1", "SSPL-1.0", "Elastic-2.0", "Unlicense", "GPL-1.0-only"):
            with self.subTest(licence):
                self.add("fixture", f"License-Expression: {licence}")
                self.review("fixture", licence, **VERIFIED)
                self.check(f"licence '{licence}' is not allowed for this use")

    def test_D06_N1_policy_lists_are_those_of_the_licence_governance(self) -> None:
        policy = licence_policy.load_policy(ROOT / "supply-chain" / "policy.yaml")
        self.assertEqual(
            policy.allowed, {"Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "MIT"}
        )
        families = {
            "AGPL": ("3.0",), "GPL": ("2.0", "3.0"), "LGPL": ("2.1", "3.0"),
        }  # fmt: skip
        self.assertEqual(
            policy.reciprocal,
            {"MPL-2.0"}
            | {
                f"{family}-{version}-{form}"
                for family, versions in families.items()
                for version in versions
                for form in ("only", "or-later")
            },
        )
        self.assertEqual(policy.may_wait, {"MPL-2.0", "PSF-2.0"})
        self.assertFalse(policy.ui_gate_open)

    def test_D06_N1_policy_that_cannot_be_read_is_an_error(self) -> None:
        text = (ROOT / "supply-chain" / "policy.yaml").read_text(encoding="utf-8")
        path = self.tmp / "policy.yaml"
        for reason, (pattern, new) in {
            "must have exactly": ("ui_gate: closed", "other: closed"),
            "ui_gate must be open or closed": ("ui_gate: closed", "ui_gate: maybe"),
            "'Apache-2' is not an SPDX identifier": ("- Apache-2.0", "- Apache-2"),
            "'MIT OR GPL-3.0-only' is not": ("- MIT", "- MIT OR GPL-3.0-only"),
            "in another list too": ("- MIT", "- MPL-2.0"),
            "reciprocal must be a list": (r"reciprocal:\n(  - .*\n)+", "reciprocal: x\n"),
        }.items():
            with self.subTest(reason):
                content, count = re.subn(pattern, new, text, count=1)
                self.assertEqual(count, 1)
                path.write_text(content, encoding="utf-8")
                with self.assertRaisesRegex(licence_policy.SupplyChainError, re.escape(reason)):
                    licence_policy.load_policy(path)

    def test_D06_N2_package_without_licence_metadata_fails_as_unknown(self) -> None:
        self.add("fixture", use="runtime", direct=True)
        self.review("other", "MIT")
        self.check(
            "a direct dependency without a review record",
            "fixture 1.0: licence 'unknown' is not allowed for this use",
        )
        self.add("fixture")
        self.check("fixture 1.0: licence 'unknown' is not allowed for this use")

    def test_D06_N2_licence_text_without_an_identifier_counts_as_unknown(self) -> None:
        for declared in ("LicenseRef-0123abcd", "NONE", "NOASSERTION"):
            with self.subTest(declared):
                self.add("fixture", "License-Expression: MIT")
                self.build_project()
                text = self.out.read_text(encoding="utf-8")
                self.out.write_text(text.replace('"MIT"', f'"{declared}"'), encoding="utf-8")
                result = self.run_command("licences", str(self.out))
                self.assertEqual(result.returncode, 1)
                self.assertIn("licence 'unknown' is not allowed", result.stderr)
                self.clear()

    def test_D06_N3_reciprocal_licence_needs_a_verified_record(self) -> None:
        licence = "LGPL-3.0-or-later"
        refused = f"fixture 1.0: licence '{licence}' is not allowed for this use"
        self.add("fixture", f"License-Expression: {licence}", use="runtime")
        self.check(refused)
        for integration in ("imported", "separate_program", "network_service"):
            for distribution in ("not_distributed", "installed_separately", "bundled"):
                with self.subTest(integration=integration, distribution=distribution):
                    self.add("fixture", f"License-Expression: {licence}", use="runtime", direct=True)
                    self.review(
                        "fixture", licence, use="runtime", integration=integration,
                        distribution=distribution, **VERIFIED,
                    )  # fmt: skip
                    self.check()
        for name, changes in {
            "not verified": {"licence_status": "to verify"},
            "no reviewer": {"reviewer": "null"},
            "for another use": {"use": "development"},
        }.items():
            with self.subTest(name):
                self.add("fixture", f"License-Expression: {licence}", use="runtime", direct=True)
                self.review("fixture", licence, **{"use": "runtime"} | VERIFIED | changes)
                self.check(refused)

    def test_D06_N3_record_without_the_decision_is_an_error(self) -> None:
        self.add("fixture", "License-Expression: LGPL-3.0-or-later")
        for field in ("integration", "distribution"):
            with self.subTest(field):
                self.records.clear()
                self.review("fixture", "LGPL-3.0-or-later", **VERIFIED | {field: "null"})
                self.build_project()
                result = self.run_command("licences", str(self.out))
                self.assert_failed(result, f"missing or empty: {field}")

    def test_D06_N3_test_tool_counts_as_a_development_tool_only(self) -> None:
        self.add("fixture", "License-Expression: MPL-2.0", direct=True)
        self.review("fixture", "MPL-2.0", use="test_tool")
        self.check()
        self.add("fixture", "License-Expression: MPL-2.0", use="runtime", direct=True)
        self.review("fixture", "MPL-2.0", use="test_tool", **VERIFIED)
        self.check("licence 'MPL-2.0' is not allowed for this use")

    def test_D06_N4_and_needs_every_licence(self) -> None:
        for choice in ({}, {"licence_choice": "MIT"}):
            with self.subTest(choice):
                self.add("fixture", "License-Expression: MIT AND GPL-3.0-only")
                self.review("fixture", "MIT AND GPL-3.0-only", **choice)
                self.check("licence 'MIT AND GPL-3.0-only' is not allowed for this use")

    def test_D06_N4_or_passes_only_with_a_recorded_allowed_choice(self) -> None:
        cases: dict[str, dict[str, bool]] = {
            "MIT OR GPL-3.0-only": {"MIT": True, "GPL-3.0-only": False, "ISC": False, "": False},
            "MIT OR ISC": {"MIT": True, "ISC": True, "": False},
            "(MIT AND ISC) OR MPL-2.0": {"MIT AND ISC": True, "MIT": False},
            "(MIT AND GPL-3.0-only) OR MPL-2.0": {"MIT AND GPL-3.0-only": False},
            "ISC AND (MIT OR GPL-3.0-only)": {"MIT": True, "ISC": False},
        }
        for licence, choices in cases.items():
            for choice, passes in choices.items():
                with self.subTest(licence=licence, choice=choice):
                    self.add("fixture", f"License-Expression: {licence}", use="runtime")
                    recorded = {"licence_choice": choice} if choice else {}
                    self.review("fixture", licence, use="runtime", **recorded)
                    self.check(*[] if passes else ["is not allowed for this use"])
        self.add("fixture", "License-Expression: MIT OR GPL-3.0-only")
        self.check("without a recorded licence_choice")

    def test_D06_N5_upgrade_without_an_updated_record_fails(self) -> None:
        for version, expected in {
            "1.0": (),
            "1.1": ("fixture 1.1: a direct dependency without a review record",),
        }.items():
            for use in ("runtime", "development"):
                with self.subTest(version=version, use=use):
                    self.add(
                        "fixture", "License-Expression: MIT", version=version, use=use, direct=True
                    )
                    self.review("fixture", "MIT", use=use, **VERIFIED)
                    self.check(*expected)

    def except_package(self, **changes: str) -> None:
        fields = {
            "ecosystem": "pypi",
            "name": "fixture",
            "version": '"1.0"',
            "licence": "BUSL-1.1",
            "scope": "synthetic",
            "rationale": "synthetic",
            "obligations": "none",
            "approver": "Synthetic Owner",
            "expires": days_from_now(2),
        } | changes
        lines = [f"{name}: {value}" for name, value in fields.items() if value]
        self.exceptions.append("  - " + "\n    ".join(lines) + "\n")

    def add_restricted(self) -> None:
        self.add("fixture", "License-Expression: BUSL-1.1", use="runtime", direct=True)
        self.review("fixture", "BUSL-1.1", use="runtime")

    def test_D06_N7_exception_covers_one_component_version_and_licence(self) -> None:
        self.add_restricted()
        self.except_package()
        self.check()
        for field, value in {
            "ecosystem": "npm", "name": "other", "version": '"1.1"', "licence": "SSPL-1.0",
        }.items():  # fmt: skip
            with self.subTest(field):
                self.add_restricted()
                self.except_package(**{field: value})
                self.check("licence 'BUSL-1.1' is not allowed for this use")
        self.add("fixture")
        self.except_package(licence="unknown")
        self.check()

    def test_D06_N7_exception_replaces_no_record_and_no_digest(self) -> None:
        self.add("fixture", "License-Expression: BUSL-1.1", direct=True, files="")
        self.except_package()
        self.write_project()
        result = self.run_command("inventory", "--packages", str(self.site))
        self.assertEqual(result.returncode, 1)
        self.assertIn("a file without a SHA-256 digest", result.stderr)
        self.assertIn("a direct dependency without a review record", result.stderr)
        self.assertIn("problems: 2", result.stderr)

    def test_D06_N7_expired_exception_fails(self) -> None:
        expires = days_from_now(-2)
        self.add_restricted()
        self.except_package(expires=expires)
        self.check(
            f"fixture 1.0: its exception expired on {expires}",
            "licence 'BUSL-1.1' is not allowed for this use",
        )
        self.add("fixture", "License-Expression: MIT")
        self.except_package(name="unused", expires=expires)
        self.check("unused 1.0: its exception expired")

    def test_D06_N7_exception_is_valid_through_its_last_day(self) -> None:
        entry = licence_policy.LicenceException(
            "pypi", "x", "1.0", "MIT", "x", "x", "x", "x", expires="2027-01-31"
        )
        self.assertFalse(entry.expired(date(2027, 1, 31)))
        self.assertTrue(entry.expired(date(2027, 2, 1)))

    def test_D06_N7_incomplete_exception_is_an_error(self) -> None:
        self.add_restricted()
        self.build_project()
        fields = (
            "ecosystem", "name", "version", "licence", "scope", "rationale", "obligations",
            "approver", "expires",
        )  # fmt: skip
        cases = {f"missing or empty: {field}": {field: ""} for field in fields}
        cases["missing or empty: approver\n"] = {"approver": "null"}
        cases["expires must be a date"] = {"expires": "later"}
        cases["unknown: note"] = {"note": "x"}
        for reason, changes in cases.items():
            with self.subTest(reason):
                self.exceptions.clear()
                self.except_package(**changes)
                self.write_project()
                self.assert_failed(self.run_command("licences", str(self.out)), reason)
        path = self.tmp / "supply-chain" / "exceptions.yaml"
        for reason, text in {
            "must have exactly: exceptions": "exception:\n",
            "expected a list of exceptions": "exceptions: x\n",
        }.items():
            with self.subTest(reason):
                path.write_text(text, encoding="utf-8")
                self.assert_failed(self.run_command("licences", str(self.out)), reason)


class DiffTest(SbomTest):
    def compare(self, *records: tuple[str, str]) -> subprocess.CompletedProcess[str]:
        """Compare version 1.0 under MIT with 1.1 under ISC, given records of the package."""
        old = self.tmp / "old.json"
        self.add("fixture", "License-Expression: MIT")
        self.build_project(old)
        self.clear()
        self.add("fixture", "License-Expression: ISC", version="1.1")
        for version, licence in records:
            self.review("fixture", licence, version=f'"{version}"')
        self.build_project()
        result = self.run_command("diff", str(old), str(self.out))
        self.clear()
        return result

    def test_D06_N6_changed_licence_fails_until_its_record_is_updated(self) -> None:
        for name, records in {
            "no record": (),
            "record of the old version": (("1.0", "MIT"),),
            "new version with the old licence": (("1.1", "MIT"),),
            "old version with the new licence": (("1.0", "ISC"),),
        }.items():
            with self.subTest(name):
                result = self.compare(*records)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn(
                    "fixture 1.1: licence changed from 'MIT' to 'ISC'", result.stdout
                )
                self.assertIn("fixture 1.1: its review record does not name", result.stderr)
                self.assertIn("licence changes: 1, problems: 1", result.stderr)
        result = self.compare(("1.1", "ISC"))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("licence changed from 'MIT' to 'ISC'", result.stdout)
        self.assertIn("licence changes: 1, problems: 0", result.stderr)

    def test_D06_N6_licence_that_is_no_longer_declared_is_a_change(self) -> None:
        old = self.tmp / "old.json"
        self.add("fixture", "License-Expression: MIT")
        self.build_project(old)
        self.clear()
        self.add("fixture", version="1.1")
        self.build_project()
        result = self.run_command("diff", str(old), str(self.out))
        self.assertEqual(result.returncode, 1)
        self.assertIn("from 'MIT' to 'unknown'", result.stdout)

    def test_D06_N6_other_changes_are_listed_and_pass(self) -> None:
        old = self.tmp / "old.json"
        self.add("kept", "License-Expression: MIT", direct=True)
        self.add("removed", "License-Expression: MIT", direct=True)
        self.build_project(old)
        self.clear()
        self.add("kept", "License-Expression: MIT", version="1.1", direct=True)
        self.add("added", "License-Expression: ISC", use="runtime", direct=True, needs="deep")
        self.add("deep", "License-Expression: ISC")
        self.build_project()
        result = self.run_command("diff", str(old), str(self.out))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout,
            "new direct dependency: added\nremoved direct dependency: removed\n",
        )


if __name__ == "__main__":
    unittest.main()
