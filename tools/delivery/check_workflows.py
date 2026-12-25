#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Check every CI workflow in a directory against the workflow policy.

Exit codes: 0 every workflow follows the policy, 1 problems, 2 the check could not
be completed. Python has no YAML reader, so this script reads the small part of YAML
that the workflows need. It refuses everything else, and every workflow setting that
the policy does not cover, instead of guessing what they mean.
"""

import argparse
import re
import sys
from collections.abc import Iterator
from pathlib import Path
from typing import TypeAlias

Value: TypeAlias = "None | str | list[Value] | dict[str, Value]"

WORKFLOW_KEYS = {"name", "on", "permissions", "jobs"}
JOB_KEYS = {"runs-on", "timeout-minutes", "permissions", "steps"}
STEP_KEYS = {"name", "uses", "with", "run", "env"}

HOSTED_RUNNERS = ("ubuntu-24.04",)
FORBIDDEN_TRIGGERS = ("pull_request_target", "workflow_run")

# An account, a repository and folders in it. A path such as ./action@<commit> is local.
PINNED_ACTION = re.compile(
    r"[A-Za-z0-9][A-Za-z0-9-]*(/(?!\.{1,2}[/@])[\w.-]+)+@[0-9a-f]{40}", re.ASCII
)
# In an expression, the secrets context, or the github context in any form that can give
# the workflow token: everything except github.<name> with another name than token.
# A job of that name, as in needs.secrets, is no context.
SECRET = re.compile(
    r"\$\{\{.*(?<![\w.-])"
    r"(secrets(?![\w-])|github(?![\w-])(?!\s*\.\s*(?!token(?![\w-]))[a-z_]))",
    re.IGNORECASE | re.DOTALL,
)

COMMENT = r"(?: +#.*)?"
ITEM = r"[A-Za-z0-9][\w./-]*"
ENTRY = re.compile(r"([A-Za-z_][A-Za-z0-9_-]*):(?: +(.*))?")
SINGLE_QUOTED = re.compile(r"'((?:[^']|'')*)'" + COMMENT)
DOUBLE_QUOTED = re.compile(r'"([^"\\]*)"' + COMMENT)
LIST = re.compile(rf"\[ *({ITEM}(?: *, *{ITEM})*) *\]{COMMENT}")
EMPTY_MAPPING = re.compile(r"\{\}" + COMMENT)
NOT_PLAIN = tuple("-?:,[]{}#&*!|>'\"%@` ")  # a plain value cannot start with these


class WorkflowError(Exception):
    """The workflow cannot be read or has a form that the policy does not cover."""


class Parser:
    """Read block mappings and lists, one-line values and literal blocks."""

    def __init__(self, text: str) -> None:
        self.lines = text.split("\n")
        self.index = 0

    def refuse(self, reason: str) -> WorkflowError:
        return WorkflowError(f"line {self.index + 1}: {reason}")

    def document(self) -> dict[str, Value]:
        for self.index, line in enumerate(self.lines):
            if not line.isprintable():
                raise self.refuse("tab, carriage return or other control character")
        self.index = 0
        if self.peek()[0] != 0:
            raise self.refuse("a workflow must start with a key in the first column")
        return self.mapping(0)

    def peek(self) -> tuple[int, str]:
        """Go to the next line with content; return its indentation and text."""
        while self.index < len(self.lines):
            line = self.lines[self.index].rstrip(" ")
            text = line.lstrip(" ")
            if text and not text.startswith("#"):
                return len(line) - len(text), text
            self.index += 1
        return -1, ""

    def mapping(self, indent: int) -> dict[str, Value]:
        result: dict[str, Value] = {}
        while True:
            current, text = self.peek()
            if current < indent:
                return result
            entry = ENTRY.fullmatch(text)
            if current > indent or entry is None:
                raise self.refuse("expected 'key: value' at the indentation of the lines above")
            key = entry[1]
            if key in result:
                raise self.refuse(f"{key} is given twice")
            result[key] = self.value(indent, entry[2] or "")

    def sequence(self, indent: int) -> list[Value]:
        result: list[Value] = []
        while True:
            current, text = self.peek()
            if current < indent:
                return result
            if current > indent or not text.startswith("- "):
                raise self.refuse("expected '- value' at the indentation of the lines above")
            item = text[2:]
            if ENTRY.fullmatch(item):
                # The keys of this item are aligned with the first one, after the dash.
                self.lines[self.index] = " " * (indent + 2) + item
                result.append(self.mapping(indent + 2))
            else:
                result.append(self.inline(item))
                self.index += 1

    def value(self, indent: int, text: str) -> Value:
        """Read what follows a key: the rest of its line or the lines below it."""
        if text == "|":
            self.index += 1
            return self.literal(indent)
        if text and not text.startswith("#"):
            result = self.inline(text)
            self.index += 1
            return result
        self.index += 1
        nested, first = self.peek()
        if nested <= indent:
            return None
        return self.sequence(nested) if first.startswith("- ") else self.mapping(nested)

    def literal(self, indent: int) -> str:
        block = None
        result = []
        while self.index < len(self.lines):
            line = self.lines[self.index]
            text = line.lstrip(" ")
            if text:
                current = len(line) - len(text)
                if current <= indent:
                    break
                if block is None:
                    block = current
                if current < block:
                    raise self.refuse("this line is indented less than the block it is in")
            result.append(line[block:])
            self.index += 1
        return "\n".join(result)

    def inline(self, text: str) -> Value:
        if match := SINGLE_QUOTED.fullmatch(text):
            return match[1].replace("''", "'")
        if match := DOUBLE_QUOTED.fullmatch(text):
            return match[1]
        if match := LIST.fullmatch(text):
            return [*re.split(" *, *", match[1])]
        if EMPTY_MAPPING.fullmatch(text):
            return {}
        plain = re.split(" +#", text, maxsplit=1)[0]
        if plain.startswith(NOT_PLAIN) or ": " in plain or plain.endswith(":"):
            raise self.refuse("this form of YAML is not supported; use a quoted value or a block")
        return plain


def read_mapping(value: Value, place: str, supported: set[str]) -> dict[str, Value]:
    if not isinstance(value, dict) or not value:
        raise WorkflowError(f"{place}: expected keys with values")
    if unknown := value.keys() - supported:
        names = ", ".join(sorted(unknown))
        raise WorkflowError(f"{place}: not covered by the workflow policy: {names}")
    return value


def read_triggers(value: Value) -> dict[str, Value]:
    """Return each trigger with its options; the names can also be given as text or a list."""
    if isinstance(value, dict) and value:
        return value
    names = value if isinstance(value, list) else [value]
    triggers: dict[str, Value] = {name: None for name in names if isinstance(name, str)}
    if len(triggers) != len(names):
        raise WorkflowError("on: expected the names of different triggers")
    return triggers


def find_texts(value: Value, place: str) -> Iterator[tuple[str, str]]:
    """Yield every text inside a value, with the keys that lead to it."""
    if isinstance(value, str):
        yield place, value
    elif isinstance(value, list):
        for number, item in enumerate(value, 1):
            yield from find_texts(item, f"{place}[{number}]")
    elif isinstance(value, dict):
        for key, item in value.items():
            yield from find_texts(item, f"{place}.{key}")


def check_permissions(value: Value, place: str, pull_request: bool) -> Iterator[str]:
    if isinstance(value, dict):
        levels = list(value.values())
    else:
        levels = ["read" if value == "read-all" else "write" if value == "write-all" else None]
    if not all(level in ("read", "write", "none") for level in levels):
        raise WorkflowError(f"{place}: each permission must be read, write or none")
    if pull_request and "write" in levels:
        yield f"{place}: write permission in a workflow that pull requests trigger"


def check_step(value: Value, place: str) -> Iterator[str]:
    step = read_mapping(value, place, STEP_KEYS)
    if ("run" in step) == ("uses" in step):
        raise WorkflowError(f"{place}: a step needs either run or uses")
    if "run" in step and not isinstance(step["run"], str):
        raise WorkflowError(f"{place}: run must be a text")
    action = step.get("uses")
    if "uses" in step and not (isinstance(action, str) and PINNED_ACTION.fullmatch(action)):
        yield f"{place}: {action!a} is not an action pinned to a 40-character commit"
    for name, text in find_texts(step, "step"):
        # The input named script is code too, for example in actions/github-script.
        if name.casefold() in ("step.run", "step.with.script") and "${{" in text:
            yield f"{place}: an expression inside a script; pass the value through env instead"


def check_job(value: Value, place: str, pull_request: bool) -> Iterator[str]:
    job = read_mapping(value, place, JOB_KEYS)
    if job.get("runs-on") not in HOSTED_RUNNERS:
        yield f"{place}: runs-on must name a hosted runner: {', '.join(HOSTED_RUNNERS)}"
    if "permissions" in job:
        yield from check_permissions(job["permissions"], f"{place}.permissions", pull_request)
    steps = job.get("steps")
    if not isinstance(steps, list):
        raise WorkflowError(f"{place}: expected a list of steps")
    for number, step in enumerate(steps, 1):
        yield from check_step(step, f"{place}.steps[{number}]")


def check_workflow(workflow: dict[str, Value]) -> Iterator[str]:
    read_mapping(workflow, "workflow", WORKFLOW_KEYS)
    pull_request = False
    for name, options in read_triggers(workflow.get("on")).items():
        event = name.casefold()
        if event in FORBIDDEN_TRIGGERS:
            yield f"on: {name} gives untrusted changes access to secrets"
        if event.startswith("pull_request"):
            pull_request = True
            if options is not None:
                yield f"on: {name} must have no filter, so that no pull request is left out"
    if "permissions" in workflow:
        yield from check_permissions(workflow["permissions"], "permissions", pull_request)
    else:
        yield "permissions: missing at the top level"
    if pull_request:
        for place, text in find_texts(workflow, "workflow"):
            if SECRET.search(text):
                yield f"{place}: a secret or the token in a workflow that pull requests trigger"
    jobs = workflow.get("jobs")
    if not isinstance(jobs, dict) or not jobs:
        raise WorkflowError("jobs: expected at least one job")
    for name, job in jobs.items():
        yield from check_job(job, f"jobs.{name}", pull_request)


def check_text(text: str) -> list[str]:
    """Return the problems of one workflow; one that cannot be read has a problem too."""
    problems = []
    try:
        for problem in check_workflow(Parser(text).document()):
            problems.append(problem)
    except WorkflowError as error:
        problems.append(str(error))
    return problems


def check_file(path: Path) -> list[str]:
    if path.is_symlink() or not path.is_file() or path.suffix not in (".yml", ".yaml"):
        return ["only regular .yml and .yaml files belong in this directory"]
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return ["the file is not UTF-8 text"]
    return check_text(text)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("directory", type=Path, help="for example .github/workflows")
    directory = parser.parse_args().directory
    try:
        paths = sorted(directory.iterdir())
        if not paths:
            raise WorkflowError(f"{directory} holds no workflow")
        problems = [(path.name, problem) for path in paths for problem in check_file(path)]
    except Exception as error:  # an uncaught error would exit with 1, which means problems
        print(f"workflow check failed: {error}", file=sys.stderr)
        return 2
    for name, problem in problems:
        print(f"{name!a}: {problem}", file=sys.stderr)
    print(f"workflows: {len(paths)}, problems: {len(problems)}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
