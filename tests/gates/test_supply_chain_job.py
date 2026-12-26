# SPDX-License-Identifier: Apache-2.0
"""Tests for build task D06: the CI job supply-chain.

The steps of the real job run in a local clone with the real uv, which installs synthetic
packages from local files. Trivy is the stand-in of packages.py.
"""

import os
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

import boolean
import license_expression
from packages import Wheel, review_record, write_stand_in, write_uv_project
from support import ROOT, lock_entry, write_lock
from test_workflows import JobTest

import source_files  # noqa: E402  support.py adds the directory of the delivery tools

FIXTURE = Wheel("fixture", "1.0", "MIT", needs="helper")
HELPER = Wheel("helper", "1.0", "MIT", direct=False)


class SupplyChainJobTest(JobTest):
    def setUp(self) -> None:
        super().setUp()
        # The installed library that the checks need, because the synthetic lock lacks it.
        libraries = {str(Path(m.__file__).parents[1]) for m in (boolean, license_expression)}
        variables = {
            "PYTHONPATH": os.pathsep.join(sorted(libraries)),
            "UV_CACHE_DIR": str(self.tmp / "uv-cache"),
            "UV_OFFLINE": "1",
            "UV_PYTHON": sys.executable,
            "UV_PYTHON_DOWNLOADS": "never",
        }
        patch = mock.patch.dict(os.environ, variables)
        patch.start()
        self.addCleanup(patch.stop)
        # The job must never install into the environment that runs this test.
        os.environ.pop("UV_PROJECT_ENVIRONMENT", None)

        programs = self.tmp / "programs"
        trivy = write_stand_in(programs / "trivy")
        uv = programs / "uv"
        uv.write_text(
            '#!/bin/sh\nif [ "$1" = --version ]; then echo "uv 1.2.3"; exit; fi\n'
            f"exec '{shutil.which('uv')}' \"$@\"\n",
            encoding="utf-8",
        )
        uv.chmod(0o755)
        self.entries = [lock_entry(path, "1.2.3", "--version") for path in (trivy, uv)]
        self.tools_lock = self.lock.with_name("supply-chain-tools.lock")
        write_lock(self.tools_lock, *self.entries)
        shutil.copytree(ROOT / "supply-chain", self.source / "supply-chain")
        self.reviews = (self.source / "supply-chain" / "reviews.yaml").read_text(encoding="utf-8")
        self.commit("add the supply chain rules")
        self.write_packages(FIXTURE, HELPER)
        self.base = self.commit("add the packages")

    def write_packages(self, *packages: Wheel) -> None:
        """Lock these packages, with a review record for fixture 1.0 under MIT."""
        write_uv_project(self.source, self.tmp / "wheels", list(packages))
        record = review_record("fixture", "MIT", use="runtime")
        self.write("supply-chain/reviews.yaml", self.reviews + record)

    def assert_job_fails(self, reason: str) -> str:
        self.commit("change")
        code, log = self.run_pull_request("supply-chain")
        self.assertNotEqual(code, 0, log)
        self.assertIn(reason, log)
        return log

    def test_D06_P1_documentation_pull_request_passes_the_job(self) -> None:
        self.start_topic()
        self.write("docs/NOTE.md", "# Note\n")
        self.write(".env.example", "# SPDX-License-Identifier: Apache-2.0\n")
        self.commit("add a note")
        code, log = self.run_pull_request("supply-chain")
        self.assertEqual(code, 0, log)
        self.assertIn("result: pass, packages: 2", log)
        self.assertIn("licence changes: 0, problems: 0", log)

    def test_D06_P1_first_change_with_packages_has_nothing_to_compare(self) -> None:
        self.git("rm", "--quiet", "uv.lock")
        self.base = self.commit("remove the lock")
        self.start_topic()
        self.write_packages(FIXTURE, HELPER)
        self.commit("add the lock")
        code, log = self.run_pull_request("supply-chain")
        self.assertEqual(code, 0, log)
        self.assertIn("nothing to compare", log)

    def test_D06_N1_new_package_under_gpl_fails_the_job(self) -> None:
        self.start_topic()
        self.write_packages(FIXTURE, Wheel("helper", "1.1", "GPL-3.0-only", direct=False))
        self.assert_job_fails("helper 1.1: licence 'GPL-3.0-only' is not allowed")

    def test_D06_N6_changed_licence_fails_the_job(self) -> None:
        self.start_topic()
        self.write_packages(FIXTURE, Wheel("helper", "1.1", "ISC", direct=False))
        log = self.assert_job_fails("helper 1.1: licence changed from 'MIT' to 'ISC'")
        self.assertIn("result: pass", log)  # ISC itself is allowed

    def test_D06_N8_altered_hash_makes_the_installation_fail(self) -> None:
        path = self.source / "uv.lock"
        lock = path.read_text(encoding="utf-8")
        self.start_topic()
        altered = re.sub("sha256:[0-9a-f]{64}", f"sha256:{'0' * 64}", lock, count=1)
        path.write_text(altered, encoding="utf-8")
        log = self.assert_job_fails("fixture")
        self.assertIn("hash mismatch", log.lower())
        self.assertNotIn("SBOM", log)

        # The same command passes with the hash as it was.
        project = self.tmp / "project"
        project.mkdir()
        shutil.copy(self.source / "pyproject.toml", project)
        for content, passes in ((lock, True), (altered, False)):
            (project / "uv.lock").write_text(content, encoding="utf-8")
            shutil.rmtree(project / ".venv", ignore_errors=True)
            shutil.rmtree(self.tmp / "uv-cache", ignore_errors=True)
            result = subprocess.run(
                ["uv", "sync", "--frozen"], cwd=project, capture_output=True, text=True
            )
            self.assertEqual(result.returncode == 0, passes, result.stderr)

    def test_D06_N10_unavailable_trivy_fails_the_job(self) -> None:
        trivy, uv = self.entries
        missing = (self.tmp / "missing.tar.gz").as_uri()
        for reason, entries in {
            "no SHA-256 is recorded": (re.sub("sha256 = .*", 'sha256 = ""', trivy), uv),
            "download failed": (re.sub("url = .*", f'url = "{missing}"', trivy), uv),
            "supply-chain-tools.lock has no entry for trivy": (uv,),
        }.items():
            with self.subTest(reason):
                self.start_topic()
                write_lock(self.tools_lock, *entries)
                log = self.assert_job_fails(reason)
                self.assertNotIn("result: pass", log)

    def test_D06_N11_copied_file_without_a_record_fails_the_job(self) -> None:
        self.start_topic()
        self.write("tools/copied.py", "# SPDX-License-Identifier: GPL-3.0-only\n")
        self.assert_job_fails("'tools/copied.py': a file under 'GPL-3.0-only' without")

    def test_D06_N12_new_image_without_a_record_fails_the_job(self) -> None:
        self.start_topic()
        self.write("docs/assets/new.svg", "<svg/>\n")
        self.assert_job_fails("'docs/assets/new.svg': an asset without")

    def test_D06_N12_committed_local_files_fail_the_job(self) -> None:
        names = [".venv/copied.py", ".tools/copied.py", "tools/__pycache__/copied.pyc"]
        for pattern in source_files.LOCAL_NAMES:
            name = pattern.replace("*", "x")
            names += [f"one/{name}", f"two/{name}/copied.py"]
        self.start_topic()
        for name in names:
            self.write(name, "text\n")
        log = self.assert_job_fails("not allowed in the repository")
        refused = log.partition("not allowed in the repository:\n")[2].split()
        self.assertEqual(sorted(refused), sorted(names))

    def test_D06_N12_symbolic_link_fails_the_job(self) -> None:
        for name, target in {"link.md": "README.md", "third_party": "docs"}.items():
            with self.subTest(name):
                self.start_topic()
                (self.source / name).symlink_to(target)
                log = self.assert_job_fails("not allowed in the repository")
                self.assertRegex(log, rf"(?m)^120000 .*\t{re.escape(name)}$")

    def test_D06_N12_submodule_fails_the_job(self) -> None:
        self.start_topic()
        entry = f"160000,{self.base},third_party/module"
        self.git("update-index", "--add", "--cacheinfo", entry)
        self.git("commit", "--quiet", "--message", "add a submodule")
        code, log = self.run_pull_request("supply-chain")
        self.assertNotEqual(code, 0, log)
        self.assertIn("not allowed in the repository", log)
        self.assertRegex(log, r"(?m)^160000 .*\tthird_party/module$")


if __name__ == "__main__":
    unittest.main()
