#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Check the source of the product against the import contracts.

Exit codes: 0 every module keeps its contract, 1 problems, 2 the check could not be
completed. The script reads the source and does not run it, so it cannot follow a name
that is built at run time. It refuses the usual ways to import such a name instead.
"""

import argparse
import ast
import sys
import tomllib
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from importlib.machinery import all_suffixes
from importlib.util import decode_source
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = "praxismesh"
COMPILED = tuple(suffix for suffix in all_suffixes() if suffix != ".py")

# Standard library modules that a pure package may import.
PURE_LIBRARY = {
    "__future__", "abc", "collections", "contextlib", "copy", "dataclasses", "datetime",
    "decimal", "enum", "functools", "hashlib", "itertools", "json", "math", "operator",
    "re", "string", "textwrap", "time", "types", "typing",
}  # fmt: skip
INPUT_OUTPUT = {"breakpoint", "input", "open", "print"}
TERMINAL_OUTPUT = {
    "breakpoint", "faulthandler", "getpass", "input", "logging", "os.write", "os.writev",
    "pprint.PrettyPrinter", "pprint.pp", "pprint.pprint", "print",
    "sys.__stderr__", "sys.__stdout__", "sys.stderr", "sys.stdout",
    "traceback.print_exc", "traceback.print_exception", "traceback.print_last",
    "traceback.print_list", "traceback.print_stack", "traceback.print_tb", "warnings",
}  # fmt: skip
# These write to the terminal if they open file descriptor 1 or 2.
OPEN_FILE = {"io.FileIO", "io.open", "open", "os.fdopen"}
RUN_TIME_IMPORTS = {
    "__builtins__", "__import__", "eval", "exec", "importlib.__import__",
    "importlib.import_module", "importlib.machinery", "importlib.util", "pkgutil",
    "runpy", "sys.modules",
}  # fmt: skip


class ContractError(Exception):
    """The contracts or the source cannot be read."""


@dataclass(frozen=True)
class Contract:
    imports: list[str]
    libraries: list[str] = field(default_factory=list)
    pure: bool = False
    output_module: str = ""


def is_text_list(value: object) -> bool:
    return isinstance(value, list) and all(isinstance(item, str) for item in value)


def load_contracts(path: Path) -> dict[str, Contract]:
    contracts = {}
    for name, table in tomllib.loads(path.read_text(encoding="utf-8")).items():
        if not isinstance(table, dict):
            raise ContractError(f"{path.name}: {name} must be a table")
        try:
            contract = Contract(**table)
        except TypeError as error:  # an unknown or missing key
            raise ContractError(f"{path.name}: [{name}]: {error}") from None
        if not (
            is_text_list(contract.imports)
            and is_text_list(contract.libraries)
            and isinstance(contract.pure, bool)
            and isinstance(contract.output_module, str)
        ):
            raise ContractError(f"{path.name}: [{name}]: a value has the wrong type")
        contracts[name] = contract
    return contracts


def name_parts(node: ast.expr) -> list[str]:
    """Return the parts of a name such as a.b.c, or nothing for any other expression."""
    attributes = []
    while isinstance(node, ast.Attribute):
        attributes.append(node.attr)
        node = node.value
    return [node.id, *reversed(attributes)] if isinstance(node, ast.Name) else []


def is_terminal(node: ast.expr) -> bool:
    """Tell whether this is the number of standard output or standard error."""
    return isinstance(node, ast.Constant) and node.value in (1, 2)


class Names(ast.NodeVisitor):
    """Collect every imported name and every name that the code reads."""

    def __init__(self, package: str) -> None:
        self.package = package  # the package that relative imports start from
        self.aliases: dict[str, str] = {}
        self.imports: list[tuple[int, str]] = []
        self.uses: list[tuple[int, list[str]]] = []
        self.terminal_calls: list[tuple[int, list[str]]] = []  # calls such as open(1)

    def visit_Import(self, node: ast.Import) -> None:
        for alias in node.names:
            self.imports.append((node.lineno, alias.name))
            first = alias.name.partition(".")[0]
            self.aliases[alias.asname or first] = alias.name if alias.asname else first

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        parts = [node.module] if node.module else []
        if node.level:
            parents = self.package.split(".")
            parts = parents[: max(0, len(parents) - node.level + 1)] + parts
        for alias in node.names:
            name = ".".join([*parts, alias.name])
            self.imports.append((node.lineno, name))
            self.aliases[alias.asname or alias.name] = name

    def visit_Name(self, node: ast.Name) -> None:
        self.uses.append((node.lineno, [node.id]))

    def visit_Attribute(self, node: ast.Attribute) -> None:
        """Read a.b.c as one name."""
        if parts := name_parts(node):
            self.uses.append((node.lineno, parts))
        else:
            self.generic_visit(node)

    def visit_Call(self, node: ast.Call) -> None:
        files = node.args[:1] + [k.value for k in node.keywords if k.arg in ("fd", "file")]
        if any(map(is_terminal, files)) and (parts := name_parts(node.func)):
            self.terminal_calls.append((node.lineno, parts))
        self.generic_visit(node)

    def full_names(self, names: list[tuple[int, list[str]]]) -> Iterator[tuple[int, str]]:
        """Yield each of these names as the full name it was imported from."""
        for line, (first, *rest) in names:
            yield line, ".".join([self.aliases.get(first, first), *rest])


def covers(names: Iterable[str], name: str) -> bool:
    """Tell whether the name is one of these names or is inside one of them."""
    return any(name == other or name.startswith(f"{other}.") for other in names)


class ModuleCheck:
    def __init__(self, module: str, contract: Contract) -> None:
        self.unit, inside = [*module.split("."), "", ""][1:3]
        self.contract = contract
        self.is_port = inside == "port"
        self.writes_output = not contract.output_module or inside == contract.output_module

    def check_dependency(self, name: str) -> str | None:
        """Check a name inside the product."""
        allowed = [f"{PACKAGE}.{other}" for other in (self.unit, *self.contract.imports)]
        if not covers(allowed, name):
            return f"may not depend on {name}"
        if self.is_port and name.split(".")[2:3] != ["port"]:
            return f"a port may depend only on ports, not on {name}"
        return None

    def check_import(self, name: str) -> str | None:
        top = name.partition(".")[0]
        if name.endswith(".*"):
            return f"must name what it imports instead of {name}"
        if top == PACKAGE:
            return self.check_dependency(name)
        if top not in sys.stdlib_module_names:
            if top not in self.contract.libraries:
                return f"may not import the library {name}"
        elif self.contract.pure and top not in PURE_LIBRARY:
            return f"may not import {name}, because this package does no input or output"
        return None

    def check_name(self, name: str) -> str | None:
        name = name.removeprefix("builtins.")
        if covers(RUN_TIME_IMPORTS, name):
            return f"may not use {name}, because it can hide an import"
        if self.contract.pure and covers(INPUT_OUTPUT, name):
            return f"may not use {name}, because this package does no input or output"
        if not self.writes_output and covers(TERMINAL_OUTPUT, name):
            return f"may not use {name}; only {self.contract.output_module} writes output"
        return None

    def check_terminal_call(self, name: str) -> str | None:
        """Check a function that is called with file descriptor 1 or 2."""
        name = name.removeprefix("builtins.")
        if not self.writes_output and name in OPEN_FILE:
            return (
                f"may not use {name} on the terminal; "
                f"only {self.contract.output_module} writes output"
            )
        return None


def check_module(module: str, package: str, tree: ast.AST, contract: Contract) -> list[str]:
    """Return the problems of one module, each with its line."""
    names = Names(package)
    names.visit(tree)
    check = ModuleCheck(module, contract)
    problems = set()
    for line, name in names.imports:
        problems.add((line, check.check_import(name)))
        problems.add((line, check.check_name(name)))
    for line, name in names.full_names(names.uses):
        problems.add((line, check.check_name(name)))
        if name.startswith(f"{PACKAGE}."):
            problems.add((line, check.check_dependency(name)))
    for line, name in names.full_names(names.terminal_calls):
        problems.add((line, check.check_terminal_call(name)))
    found = sorted((line, problem) for line, problem in problems if problem is not None)
    return [f"{line}: {problem}" for line, problem in found]


def check_source(source: Path, contracts: dict[str, Contract]) -> tuple[int, list[str]]:
    """Return the number of modules and all problems of the package in this directory."""
    modules = 0
    problems = []
    units = set()
    for path in sorted(source.rglob("*")):
        relative = path.relative_to(source)
        place = ascii(str(relative))
        if path.is_symlink():
            problems.append(f"{place}: a symbolic link cannot be checked")
        elif path.is_dir() or (path.parent.name == "__pycache__" and path.suffix == ".pyc"):
            continue
        elif path.name.endswith(COMPILED):
            problems.append(f"{place}: a compiled module cannot be checked")
        elif path.suffix == ".py":
            modules += 1
            parts = [PACKAGE, *relative.with_suffix("").parts]
            package = ".".join(parts[:-1])
            module = package if parts[-1] == "__init__" else ".".join(parts)
            unit = module.split(".")[1] if "." in module else ""
            units.add(unit)
            # The top module praxismesh itself has no contract and may import no package.
            contract = contracts.get(unit) if unit else Contract(imports=[])
            if contract is None:
                problems.append(f"{place}: {unit} has no import contract")
                continue
            try:
                # ast.parse accepts bytes, but then misses a wrong encoding inside a comment.
                tree = ast.parse(decode_source(path.read_bytes()), filename=str(relative))
            except (SyntaxError, ValueError) as error:
                raise ContractError(f"{place}: {error}") from None
            found = check_module(module, package, tree, contract)
            problems += [f"{place}:{problem}" for problem in found]
    if modules == 0:
        raise ContractError(f"{source} holds no Python module")
    missing = sorted(contracts.keys() - units)
    problems += [f"{name}: has an import contract but no module" for name in missing]
    return modules, problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--source", type=Path, default=ROOT / "src" / PACKAGE, help="directory of the package"
    )
    parser.add_argument(
        "--contracts", type=Path, default=ROOT / "tools" / "import-contracts.toml"
    )
    args = parser.parse_args()
    try:
        modules, problems = check_source(args.source, load_contracts(args.contracts))
    except Exception as error:  # an uncaught error would exit with 1, which means problems
        print(f"import check failed: {error}", file=sys.stderr)
        return 2
    for problem in problems:
        print(problem, file=sys.stderr)
    print(f"modules: {modules}, problems: {len(problems)}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
