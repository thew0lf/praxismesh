# SPDX-License-Identifier: Apache-2.0
"""Tests for build task B01: the locked dependencies of this repository.

These tests need the installed packages from uv.lock.
"""

import json
import re
import subprocess
import sys
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUPPLY_CHAIN = ROOT / "tools" / "delivery" / "supply_chain.py"


class LockedDependenciesTest(unittest.TestCase):
    def setUp(self) -> None:
        result = subprocess.run(
            [sys.executable, str(SUPPLY_CHAIN), "inventory", "--json"],
            capture_output=True, text=True,
        )  # fmt: skip
        self.assertEqual(result.returncode, 0, result.stderr)
        self.entries = json.loads(result.stdout)

    def test_B01_P1_inventory_lists_every_locked_package_with_its_licence(self) -> None:
        lock = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
        locked = {
            (package["name"], package["version"])
            for package in lock["package"]
            if package["name"] != "praxismesh"
        }
        self.assertEqual({(entry["name"], entry["version"]) for entry in self.entries}, locked)
        for entry in self.entries:
            with self.subTest(entry["name"]):
                self.assertTrue(entry["digests"])
                for digest in entry["digests"]:
                    self.assertRegex(digest, r"\Asha256:[0-9a-f]{64}\Z")
                self.assertTrue(entry["licence"])
                self.assertIn(entry["licence_status"], ("verified", "to verify"))

    def test_B01_P1_lock_holds_exactly_the_declared_dependencies(self) -> None:
        # uv sync --frozen does not notice a dependency that is missing in the lock.
        project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        groups = project["dependency-groups"].values()
        declared = [*project["project"]["dependencies"], *(name for g in groups for name in g)]
        names = {re.split(r"[^A-Za-z0-9._-]", requirement)[0] for requirement in declared}
        self.assertEqual({entry["name"] for entry in self.entries if entry["direct"]}, names)


if __name__ == "__main__":
    unittest.main()
