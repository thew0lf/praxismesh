# SPDX-License-Identifier: Apache-2.0
"""Read the licence policy, review records and exceptions, and apply them (PM-33)."""

import re
import sys
from collections.abc import Mapping
from dataclasses import asdict, dataclass, fields
from datetime import date
from pathlib import Path
from typing import Any

from check_workflows import Parser, Value, WorkflowError

try:
    from license_expression import get_spdx_licensing
except ImportError as import_error:
    # An uncaught error would exit with 1, which means problems.
    print(f"check failed: {import_error}; run uv sync --frozen", file=sys.stderr)
    sys.exit(2)

SPDX = get_spdx_licensing()
DIGEST = re.compile(r"sha256:[0-9a-f]{64}")

DEPENDENCY_USES = {"runtime", "development", "test_tool"}
FILE_USES = {"asset", "copied_source"}
USES = DEPENDENCY_USES | FILE_USES | {"tool", "image", "model", "service"}
DISTRIBUTIONS = {"not_distributed", "installed_separately", "bundled"}
INTEGRATIONS = {"imported", "separate_program", "network_service"}

POLICY_KEYS = {"allowed", "reciprocal", "may_wait", "ui_gate"}


class SupplyChainError(Exception):
    """The check cannot be completed."""


def canonical(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def parse_licence(text: str) -> Any:
    """Return the parsed SPDX expression, or None if the text is not one."""
    try:
        return SPDX.parse(text, validate=True)
    except Exception:  # malformed text raises many types, and all of them mean the same
        return None


def normalize(text: str) -> str:
    """Write an SPDX expression in its standard form; leave any other text as it is."""
    expression = parse_licence(text)
    return text if expression is None else str(expression.render())


def required_licences(text: str) -> set[str]:
    """Return the parts that AND joins; an OR stays one part, with all its alternatives."""

    def parts(expression: Any) -> set[str]:
        if isinstance(expression, SPDX.AND):
            return set().union(*(parts(part) for part in expression.args))
        return {expression.render()}

    expression = parse_licence(text)
    return {text} if expression is None else parts(expression)


def is_accepted(text: str, accepted: frozenset[str], choice: str) -> bool:
    """Tell whether every licence is accepted, using the recorded choice for each OR."""

    def check(expression: Any) -> bool:
        if isinstance(expression, SPDX.OR):
            return any(part.render() == choice and check(part) for part in expression.args)
        if isinstance(expression, SPDX.AND):
            return all(check(part) for part in expression.args)
        return expression.render() in accepted

    expression = parse_licence(text)
    return expression is not None and check(expression)


@dataclass(frozen=True)
class Component:
    ecosystem: str
    name: str
    version: str
    digests: list[str]
    use: str  # runtime or development
    direct: bool
    licence: str  # as the package declares it; empty if that is not clear


@dataclass(frozen=True)
class Policy:
    allowed: frozenset[str]
    reciprocal: frozenset[str]
    may_wait: frozenset[str]
    ui_gate_open: bool


@dataclass(frozen=True)
class Record:
    name: str
    licence: str
    licence_status: str
    use: str
    distribution: str
    version: str = ""
    ecosystem: str = ""
    integration: str = ""
    reviewer: str = ""
    licence_choice: str = ""
    path: str = ""
    origin: str = ""
    revision: str = ""

    @property
    def verified(self) -> bool:
        """Tell whether a named person has verified the licence."""
        return self.licence_status == "verified" and bool(self.reviewer)


@dataclass(frozen=True)
class LicenceException:
    ecosystem: str
    name: str
    version: str
    licence: str
    scope: str
    rationale: str
    obligations: str
    approver: str
    expires: str

    def expired(self, today: date) -> bool:
        return date.fromisoformat(self.expires) < today

    def covers(self, component: Component, licence: str) -> bool:
        return (
            self.ecosystem == component.ecosystem
            and canonical(self.name) == canonical(component.name)
            and self.version == component.version
            and normalize(self.licence) == (licence or "unknown")
        )


@dataclass(frozen=True)
class Rules:
    policy: Policy
    dependencies: dict[tuple[str, str, str], Record]  # by ecosystem, name and version
    files: dict[str, Record]  # by path
    exceptions: list[LicenceException]

    def find(self, component: Component) -> Record | None:
        key = (component.ecosystem, canonical(component.name), component.version)
        return self.dependencies.get(key)


def read_document(path: Path) -> dict[str, Value]:
    try:
        return Parser(path.read_text(encoding="utf-8")).document()
    except WorkflowError as error:
        raise SupplyChainError(f"{path.name}: {error}") from None


def clean_texts(value: Value, place: str) -> dict[str, str]:
    """Return the fields that hold a text; the YAML words for nothing count as empty."""
    if not isinstance(value, dict):
        raise SupplyChainError(f"{place} has no fields")
    texts = {name: text.strip() for name, text in value.items() if isinstance(text, str)}
    return {n: "" if t.casefold() in ("null", "~") else t for n, t in texts.items()}


def require(texts: Mapping[str, str], names: set[str], place: str) -> None:
    if missing := sorted(name for name in names if not texts.get(name)):
        raise SupplyChainError(f"{place}: missing or empty: {', '.join(missing)}")


def load_policy(path: Path) -> Policy:
    document = read_document(path)
    if document.keys() != POLICY_KEYS:
        raise SupplyChainError(f"{path.name} must have exactly: {', '.join(sorted(POLICY_KEYS))}")
    lists: dict[str, frozenset[str]] = {}
    for key in ("allowed", "reciprocal", "may_wait"):
        names = document[key]
        if not isinstance(names, list):
            raise SupplyChainError(f"{path.name}: {key} must be a list")
        for name in names:
            # One identifier in its standard form, so that a spelling error is noticed.
            if (
                not isinstance(name, str)
                or parse_licence(name) is None
                or normalize(name) != name
                or " " in name
            ):
                raise SupplyChainError(f"{path.name}: {name!a} is not an SPDX identifier")
        lists[key] = frozenset(str(name) for name in names)
    if lists["allowed"] & (lists["reciprocal"] | lists["may_wait"]):
        raise SupplyChainError(f"{path.name}: an allowed licence is in another list too")
    if document["ui_gate"] not in ("open", "closed"):
        raise SupplyChainError(f"{path.name}: ui_gate must be open or closed")
    return Policy(**lists, ui_gate_open=document["ui_gate"] == "open")


def read_record(value: Value, place: str) -> Record:
    texts = clean_texts(value, place)
    known = {field.name for field in fields(Record)}
    record = Record(
        **{field.name: "" for field in fields(Record)}
        | {name: text for name, text in texts.items() if name in known}
    )
    needed = {"name", "licence", "licence_status", "use", "distribution"}
    if record.use in FILE_USES:
        needed |= {"path", "origin", "revision"}
    else:
        needed |= {"ecosystem", "integration"}
        if "version" not in texts:  # it may be empty until a version is chosen
            raise SupplyChainError(f"{place}: missing or empty: version")
    require(asdict(record), needed, place)
    for name, supported in (
        ("use", USES), ("distribution", DISTRIBUTIONS), ("integration", INTEGRATIONS),
    ):  # fmt: skip
        text = getattr(record, name)
        if text and text not in supported:
            raise SupplyChainError(f"{place}: {name} {text!a} is not one of the known values")
    return Record(
        **asdict(record)
        | {
            "licence": normalize(record.licence),
            "licence_choice": normalize(record.licence_choice),
        }
    )


def load_records(
    path: Path,
) -> tuple[dict[tuple[str, str, str], Record], dict[str, Record]]:
    values = read_document(path).get("reviews")
    if not isinstance(values, list):
        raise SupplyChainError(f"{path.name}: expected a list of reviews")
    dependencies: dict[tuple[str, str, str], Record] = {}
    files: dict[str, Record] = {}
    for number, value in enumerate(values, 1):
        record = read_record(value, f"{path.name}: record {number}")
        if record.use in FILE_USES:
            if record.path in files:
                raise SupplyChainError(f"{path.name}: two records for {record.path!a}")
            files[record.path] = record
        elif record.use in DEPENDENCY_USES:
            key = (record.ecosystem, canonical(record.name), record.version)
            if key in dependencies:
                raise SupplyChainError(
                    f"{path.name}: two records for {record.name} {record.version}".rstrip()
                )
            dependencies[key] = record
    return dependencies, files


def load_exceptions(path: Path) -> list[LicenceException]:
    document = read_document(path)
    if document.keys() != {"exceptions"}:
        raise SupplyChainError(f"{path.name} must have exactly: exceptions")
    values = document["exceptions"]
    if values is None:
        return []
    if not isinstance(values, list):
        raise SupplyChainError(f"{path.name}: expected a list of exceptions")
    known = {field.name for field in fields(LicenceException)}
    exceptions = []
    for number, value in enumerate(values, 1):
        place = f"{path.name}: exception {number}"
        texts = clean_texts(value, place)
        require(texts, known, place)
        if unknown := sorted(texts.keys() - known):
            raise SupplyChainError(f"{place}: unknown: {', '.join(unknown)}")
        try:
            date.fromisoformat(texts["expires"])
        except ValueError:
            raise SupplyChainError(f"{place}: expires must be a date like 2027-01-31") from None
        exceptions.append(LicenceException(**texts))
    return exceptions


def load_rules(project: Path) -> Rules:
    directory = project / "supply-chain"
    return Rules(
        load_policy(directory / "policy.yaml"),
        *load_records(directory / "reviews.yaml"),
        load_exceptions(directory / "exceptions.yaml"),
    )


def assess(component: Component, rules: Rules, today: date) -> tuple[str, str, list[str]]:
    """Return the licence, whether a person verified it, and the problems."""
    problems = []
    if not component.digests or not all(map(DIGEST.fullmatch, component.digests)):
        problems.append("a file without a SHA-256 digest in uv.lock")
    record = rules.find(component)
    if record is None and component.direct:
        problems.append("a direct dependency without a review record for this version")

    declared = component.licence
    recorded = record.licence if record else ""
    choice = record.licence_choice if record else ""
    if declared and recorded and declared != recorded:
        problems.append(f"declares the licence {declared!a}, but its record says {recorded!a}")
    licence = declared or recorded

    # A review counts only for the use that it was made for.
    same_use = record is not None and (
        record.use == component.use
        or (record.use == "test_tool" and component.use == "development")
    )
    decided = same_use and record is not None and record.verified
    # A recorded development tool that is not given to others may wait for its review.
    waits = (
        same_use
        and record is not None
        and component.use == "development"
        and record.distribution == "not_distributed"
    )
    accepted = rules.policy.allowed
    if decided:
        accepted |= rules.policy.reciprocal
    if waits:
        accepted |= rules.policy.may_wait

    if not any(e.covers(component, licence) and not e.expired(today) for e in rules.exceptions):
        if not is_accepted(licence, accepted, choice):
            hint = "" if choice or " OR " not in licence else " without a recorded licence_choice"
            problems.append(
                f"licence {licence or 'unknown'!a} is not allowed for this use{hint}"
            )
        elif not declared and not decided and not waits:
            problems.append(
                f"declares no clear licence, and no person has verified {recorded!a} "
                "for this version"
            )
    return licence, "verified" if decided and not problems else "to verify", problems


def check_components(
    components: list[Component], rules: Rules, today: date
) -> tuple[list[dict[str, Any]], list[str]]:
    """Return every component with its licence, and all problems."""
    entries = []
    problems = [
        f"{entry.name} {entry.version}: its exception expired on {entry.expires}"
        for entry in rules.exceptions
        if entry.expired(today)
    ]
    for component in components:
        licence, status, found = assess(component, rules, today)
        entries.append(asdict(component) | {"licence": licence, "licence_status": status})
        problems += [f"{component.name} {component.version}: {problem}" for problem in found]
    return entries, problems
