# SPDX-License-Identifier: Apache-2.0
"""Tests for build task B01: package skeleton and import contracts.

Each test changes a copy of the real package and checks it with the real contracts.
"""

import ast
import importlib
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKER = ROOT / "tools" / "check_import_contracts.py"
CONTRACTS = ROOT / "tools" / "import-contracts.toml"
SOURCE = ROOT / "src" / "praxismesh"

sys.path.insert(0, str(ROOT / "tools"))
import check_import_contracts  # noqa: E402

# The packages and dependencies of PM-REV-021, PM-REV-023 and PM-REV-025. A build task
# that needs another dependency changes this table and the contracts together.
PLANNED: dict[str, set[str]] = {
    "agent": {"audit.port", "authz.port", "gateway.port", "runner.port", "tools.port"},
    "api": {"knowledge", "tasks"},
    "artifacts": set(),
    "audit": set(),
    "broker": set(),
    "cli": {"knowledge", "tasks"},
    "config": set(),
    "datapolicy": set(),
    "doctor": set(),
    "export": set(),
    "gateway": set(),
    "intake": set(),
    "jobs": set(),
    "knowledge": set(),
    "lineage": set(),
    "mcp_bridge": {"knowledge", "tasks"},
    "retention": set(),
    "runner": set(),
    "signals": set(),
    "state": set(),
    "tasks": {"audit.port", "broker.port", "gateway.port", "jobs.port", "runner.port"},
    "tools": set(),
}


class ImportContractTest(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.tmp = Path(temporary.name)
        self.source = self.tmp / "praxismesh"
        shutil.copytree(SOURCE, self.source, ignore=shutil.ignore_patterns("__pycache__"))

    def run_check(self, *args: str) -> subprocess.CompletedProcess[str]:
        result = subprocess.run(
            [sys.executable, str(CHECKER), "--source", str(self.source), *args],
            capture_output=True, text=True,
        )  # fmt: skip
        self.assertNotIn("Traceback", result.stderr)
        return result

    def problems(self, name: str, code: str) -> list[str]:
        """Add one module to the copy, check everything, and remove the module again."""
        path = self.source / name
        self.assertFalse(path.exists())
        path.write_text(code, encoding="utf-8")
        result = self.run_check()
        path.unlink()
        *problems, summary = result.stderr.splitlines()
        self.assertTrue(summary.endswith(f"problems: {len(problems)}"), result.stderr)
        self.assertEqual(result.returncode, 1 if problems else 0, result.stderr)
        return problems

    def assert_problem(self, name: str, code: str, expected: str) -> None:
        with self.subTest(name=name, code=code):
            problems = self.problems(name, code)
            self.assertEqual(len(problems), 1, problems)
            self.assertIn(f"'{name}':", problems[0])
            self.assertIn(expected, problems[0])

    def assert_allowed(self, name: str, code: str) -> None:
        with self.subTest(name=name, code=code):
            self.assertEqual(self.problems(name, code), [])

    def assert_incomplete(self, expected: str, *args: str) -> None:
        result = self.run_check(*args)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("import check failed: ", result.stderr)
        self.assertIn(expected, result.stderr)

    def write_contracts(self, text: str) -> str:
        path = self.tmp / "contracts.toml"
        path.write_text(text, encoding="utf-8")
        return str(path)

    def test_B01_P1_repository_keeps_the_contracts(self) -> None:
        result = subprocess.run([sys.executable, str(CHECKER)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        modules = len(list(SOURCE.rglob("*.py")))
        self.assertIn(f"modules: {modules}, problems: 0", result.stderr)

    def test_B01_P1_every_planned_package_exists_and_can_be_imported(self) -> None:
        packages = {path.parent.name for path in SOURCE.glob("*/__init__.py")}
        self.assertEqual(packages, PLANNED.keys())
        for name in PLANNED:
            with self.subTest(name):
                module = importlib.import_module(f"praxismesh.{name}")
                self.assertEqual(
                    Path(str(module.__file__)).resolve(), SOURCE / name / "__init__.py"
                )

    def test_B01_P1_contracts_are_those_of_the_plan(self) -> None:
        contracts = check_import_contracts.load_contracts(CONTRACTS)
        self.assertEqual(contracts.keys(), PLANNED.keys())
        for name, contract in contracts.items():
            with self.subTest(name):
                self.assertEqual(set(contract.imports), PLANNED[name])
                self.assertEqual(contract.libraries, ["psycopg"] if name == "state" else [])
                self.assertEqual(contract.pure, name in ("agent", "tools"))
                self.assertEqual(contract.output_module, "render" if name == "cli" else "")

    def test_B01_P1_only_planned_dependencies_are_allowed(self) -> None:
        contracts = check_import_contracts.load_contracts(CONTRACTS)
        for source, contract in contracts.items():
            for target in PLANNED:
                for name in (f"{target}.adapter", f"{target}.port", f"{target}_x"):
                    with self.subTest(source=source, imports=name):
                        problems = check_import_contracts.check_module(
                            f"praxismesh.{source}.module",
                            f"praxismesh.{source}",
                            ast.parse(f"import praxismesh.{name}"),
                            contract,
                        )
                        allowed = (
                            name in PLANNED[source]
                            or (source == target and name != f"{target}_x")
                            or (target in PLANNED[source] and name != f"{target}_x")
                        )
                        self.assertEqual(problems == [], allowed, problems)

    def test_B01_N1_database_driver_outside_state_fails(self) -> None:
        others = sorted(PLANNED.keys() - {"state"})
        for name in others:
            (self.source / name / "driver.py").write_text("import psycopg\n", encoding="utf-8")
        result = self.run_check()
        self.assertEqual(result.returncode, 1)
        for name in others:
            self.assertIn(
                f"'{name}/driver.py':1: may not import the library psycopg", result.stderr
            )
        self.assertIn(f"problems: {len(others)}\n", result.stderr)

    def test_B01_N1_every_form_of_the_driver_import_is_found(self) -> None:
        for code in (
            "from psycopg import sql",
            "import psycopg.rows as rows",
            "def connect():\n    import psycopg",
            "if TYPE_CHECKING:\n    from psycopg import Connection",
            "try:\n    import psycopg\nexcept ImportError:\n    pass",
        ):
            self.assert_problem("jobs/driver.py", code, "may not import the library psycopg")

    def test_B01_N1_state_may_import_only_the_named_driver(self) -> None:
        self.assert_allowed("state/driver.py", "import psycopg\nfrom psycopg import sql\n")
        for library in ("asyncpg", "psycopg2", "psycopg_pool"):
            self.assert_problem("state/driver.py", f"import {library}", library)

    def test_B01_N1_text_that_names_the_driver_is_allowed(self) -> None:
        self.assert_allowed("jobs/driver.py", '"""import psycopg"""\n# import psycopg\n')

    def test_B01_N1_import_by_name_is_refused(self) -> None:
        for code in (
            "import importlib\nimportlib.import_module('psycopg')",
            "import importlib as tool\ntool.import_module('psycopg')",
            "from importlib import import_module",
            "import importlib.util",
            "import importlib.machinery",
            "import importlib\nimportlib.__import__('psycopg')",
            "__import__('psycopg')",
            "__builtins__['__import__']('psycopg')",
            "import builtins\nbuiltins.__import__('psycopg')",
            "exec('import psycopg')",
            "eval('1')",
            "import runpy",
            "import pkgutil",
            "import sys\nsys.modules['psycopg']",
        ):
            self.assert_problem("jobs/driver.py", code, "because it can hide an import")
        self.assert_allowed("jobs/driver.py", "import re\nfrom importlib import metadata\n")

    def test_B01_N2_gateway_importing_runner_fails(self) -> None:
        for code in (
            "import praxismesh.runner",
            "import praxismesh.runner as other",
            "import praxismesh.runner.port",
            "from praxismesh import runner",
            "from praxismesh.runner import start",
            "from .. import runner",
            "from ..runner import port",
            "def start():\n    from praxismesh.runner.port import RunnerPort",
            "import praxismesh.gateway\npraxismesh.runner.start()",
        ):
            self.assert_problem(
                "gateway/module.py", code, "may not depend on praxismesh.runner"
            )

    def test_B01_N2_import_of_the_whole_product_fails(self) -> None:
        self.assert_problem(
            "gateway/module.py", "import praxismesh", "may not depend on praxismesh"
        )
        self.assert_problem(
            "gateway/module.py", "from praxismesh import *", "must name what it imports"
        )
        self.assert_problem("gateway/module.py", "from .port import *", "must name")

    def test_B01_N2_similar_names_inside_gateway_are_allowed(self) -> None:
        self.assert_allowed(
            "gateway/module.py",
            "import praxismesh.gateway.runner\nfrom . import runner\nfrom .runner import start\n",
        )

    def test_B01_N2_relative_imports_start_from_the_package_of_the_module(self) -> None:
        inner = self.source / "gateway" / "inner"
        inner.mkdir()
        self.assert_allowed("gateway/inner/__init__.py", "from .. import port\n")
        self.assert_allowed("gateway/inner/module.py", "from ..port import Port\n")
        self.assert_problem(
            "gateway/inner/__init__.py", "from ... import runner", "praxismesh.runner"
        )
        self.assert_problem(
            "gateway/inner/module.py", "from ...runner import x", "praxismesh.runner"
        )

    def test_B01_N2_top_module_may_import_no_package(self) -> None:
        top = self.source / "__init__.py"
        content = top.read_text(encoding="utf-8")
        for code in ("from . import state", "import praxismesh.state"):
            with self.subTest(code):
                top.write_text(f"{content}{code}\n", encoding="utf-8")
                result = self.run_check()
                self.assertEqual(result.returncode, 1)
                self.assertIn("may not depend on praxismesh.state", result.stderr)

    def test_B01_N2_no_package_may_import_the_interfaces(self) -> None:
        for name in PLANNED:
            for interface in ("api", "cli"):
                if name != interface:
                    code = f"from praxismesh.{interface} import main"
                    self.assert_problem(f"{name}/module.py", code, f"praxismesh.{interface}")

    def test_B01_N2_port_may_not_depend_on_its_adapter(self) -> None:
        expected = "a port may depend only on ports"
        self.assert_problem("runner/port.py", "from .podman import Podman", expected)
        self.assert_problem("runner/port.py", "from praxismesh.runner import podman", expected)
        self.assert_allowed("runner/podman.py", "from .port import RunnerPort\n")
        self.assert_allowed("tasks/port.py", "from praxismesh.jobs.port import JobPort\n")
        self.assert_problem("tasks/flow.py", "from praxismesh.jobs import queue", "jobs.queue")

    def test_B01_N2_pure_packages_do_no_input_or_output(self) -> None:
        for package in ("agent", "tools"):
            name = f"{package}/module.py"
            for code in (
                "import os",
                "import socket",
                "from pathlib import Path",
                "from urllib import request",
                "open('x')",
                "print('x')",
                "value = input",
                "breakpoint()",
            ):
                self.assert_problem(name, code, "because this package does no input or output")
            self.assert_allowed(
                name,
                "from __future__ import annotations\n"
                "import abc, collections, contextlib, copy, dataclasses, datetime, decimal\n"
                "import enum, functools, hashlib, itertools, json, math, operator, re, string\n"
                "import textwrap, time, types, typing\n",
            )
            self.assert_allowed(name, "import json\nfrom hashlib import sha256\njson.loads('1')\n")
            self.assert_allowed(name, "def run(port):\n    port.open()\n")
        self.assert_allowed("artifacts/module.py", "import os\nopen('x')\n")

    def test_B01_N2_only_the_render_module_of_the_cli_writes_output(self) -> None:
        for code in (
            "print('x')",
            "write = print",
            "input('x')",
            "from builtins import print as show",
            "import sys\nsys.stdout.write('x')",
            "import sys as system\nsystem.stderr.write('x')",
            "import sys\nsys.__stdout__.write('x')",
            "import sys\nsys.__stderr__.write('x')",
            "from sys import stdout",
            "import os\nos.write(1, b'x')",
            "import os\nos.writev(1, [b'x'])",
            "breakpoint()",
            "import faulthandler",
            "import getpass",
            "from getpass import getpass",
            "import logging",
            "from logging import warning",
            "import warnings",
            "from warnings import warn",
            "import pprint\npprint.pprint('x')",
            "import pprint\npprint.pp('x')",
            "import pprint\npprint.PrettyPrinter().pprint('x')",
            "import traceback\ntraceback.print_exc()",
            "import traceback\ntraceback.print_exception(error)",
            "import traceback\ntraceback.print_last()",
            "import traceback\ntraceback.print_list([])",
            "import traceback\ntraceback.print_stack()",
            "import traceback\ntraceback.print_tb(None)",
            "open(1, 'w').write('x')",
            "open(file=2, mode='w')",
            "import builtins\nbuiltins.open(2, 'w')",
            "import io\nio.open(1, 'w')",
            "import io\nio.FileIO(2, 'w')",
            "import os\nos.fdopen(fd=1, mode='w')",
            "from os import fdopen as show\nshow(2, 'w')",
        ):
            self.assert_problem("cli/module.py", code, "only render writes output")
        self.assert_allowed(
            "cli/render.py", "import sys\nsys.stdout.write('x')\nprint('x')\nopen(1, 'w')\n"
        )
        self.assert_allowed(
            "cli/module.py", "import sys\nsys.argv\nrender.print('x')\nrun(stdout=1)\nrun(1)\n"
        )
        self.assert_allowed(
            "cli/module.py",
            "import pprint, traceback\npprint.pformat('x')\ntraceback.format_exc()\n"
            "open('x')\nopen(3)\nopen('x', buffering=1)\n",
        )

    def test_B01_N2_module_without_a_contract_fails(self) -> None:
        self.assert_problem("extra.py", "", "extra has no import contract")
        (self.source / "other").mkdir()
        self.assert_problem("other/module.py", "", "other has no import contract")

    def test_B01_N2_contract_without_a_module_fails(self) -> None:
        shutil.rmtree(self.source / "signals")
        result = self.run_check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("signals: has an import contract but no module", result.stderr)

    def test_B01_N2_files_that_cannot_be_checked_fail(self) -> None:
        (self.source / "jobs" / "link.py").symlink_to(self.source / "__init__.py")
        (self.source / "jobs" / "linked").symlink_to(self.source / "state")
        for name in ("fast.so", "old.pyc"):
            (self.source / "jobs" / name).write_bytes(b"\0")
        cache = self.source / "jobs" / "__pycache__"
        cache.mkdir()
        (cache / "module.cpython-312.pyc").write_bytes(b"\0")
        (self.source / "jobs" / "schema.sql").write_text("import psycopg\n", encoding="utf-8")
        result = self.run_check()
        self.assertEqual(result.returncode, 1)
        for name in ("link.py", "linked"):
            self.assertIn(f"'jobs/{name}': a symbolic link cannot be checked", result.stderr)
        for name in ("fast.so", "old.pyc"):
            self.assertIn(f"'jobs/{name}': a compiled module cannot be checked", result.stderr)
        self.assertIn("problems: 4\n", result.stderr)

    def test_B01_N2_source_that_cannot_be_read_is_an_error(self) -> None:
        module = self.source / "jobs" / "module.py"
        for name, content in {
            "syntax error": b"import (\n",
            "null byte": b"x = 1\0\n",
            "wrong encoding": b"# \xff\n",
            "wrong encoding on a later line": b"x = 1\n\n\n# \xff\n",
            "unknown encoding": b"# coding: unknown\n",
        }.items():
            with self.subTest(name):
                module.write_bytes(content)
                self.assert_incomplete("'jobs/module.py': ")
        module.unlink()
        shutil.rmtree(self.source)
        self.assert_incomplete("holds no Python module")

    def test_B01_N2_source_with_a_declared_encoding_is_checked(self) -> None:
        module = self.source / "gateway" / "module.py"
        module.write_bytes(b"# coding: latin-1\n# \xff\nimport praxismesh.runner\n")
        result = self.run_check()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn(
            "'gateway/module.py':3: may not depend on praxismesh.runner", result.stderr
        )

    def test_B01_N2_contracts_that_cannot_be_read_are_an_error(self) -> None:
        for expected, text in {
            "unexpected keyword argument 'import'": "[jobs]\nimports = []\nimport = []\n",
            "missing 1 required positional argument": "[jobs]\npure = true\n",
            "jobs must be a table": "jobs = []\n",
            "Expected": "[jobs\n",
        }.items():
            with self.subTest(expected):
                self.assert_incomplete(expected, "--contracts", self.write_contracts(text))
        for line in (
            'imports = "state"',
            "imports = [1]",
            'imports = []\nlibraries = "psycopg"',
            'imports = []\npure = "true"',
            "imports = []\noutput_module = true",
        ):
            with self.subTest(line):
                path = self.write_contracts(f"[jobs]\n{line}\n")
                self.assert_incomplete("a value has the wrong type", "--contracts", path)
        self.assert_incomplete("No such file", "--contracts", str(self.tmp / "missing.toml"))


if __name__ == "__main__":
    unittest.main()
