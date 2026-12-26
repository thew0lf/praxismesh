#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""List the packages that this project uses, and check their licences and those of its files.

Exit codes: 0 pass, 1 problems, 2 the check could not be completed. The rules are in
supply-chain/policy.yaml, the decisions in reviews.yaml and exceptions.yaml next to it.
"""

import argparse
import json
import sys
from collections import defaultdict
from datetime import UTC, datetime
from pathlib import Path

from licence_policy import Component, Rules, check_components, load_rules
from package_lock import installed_components, load_lock
from sbom import UNRESOLVED, build_sbom, load_sbom, run_trivy
from scan import write_new_file
from source_files import check_files

ROOT = Path(__file__).resolve().parents[2]


def report_licences(components: list[Component], rules: Rules, as_json: bool) -> int:
    known = [component for component in components if component.version != UNRESOLVED]
    entries, problems = check_components(known, rules, datetime.now(UTC).date())
    if as_json:
        print(json.dumps(entries, indent=2))
    else:
        for entry in entries:
            print("{name} {version}: {use}, {licence!a}, {licence_status}".format(**entry))
    for problem in problems:
        print(problem, file=sys.stderr)
    unresolved = [component.name for component in components if component not in known]
    for name in unresolved:
        print(f"{name}: its version could not be resolved", file=sys.stderr)
    code = 2 if unresolved else 1 if problems else 0
    unverified = sum(entry["licence_status"] != "verified" for entry in entries)
    print(
        f"result: {('pass', 'fail', 'incomplete')[code]}, packages: {len(components)}, "
        f"licences to verify: {unverified}, problems: {len(problems)}",
        file=sys.stderr,
    )
    return code


def run_inventory(args: argparse.Namespace) -> int:
    lock = load_lock(args.project / "uv.lock")
    components = installed_components(lock, args.packages)
    return report_licences(components, load_rules(args.project), args.json)


def run_sbom(args: argparse.Namespace) -> int:
    args.out.unlink(missing_ok=True)  # never leave an older result behind
    document = build_sbom(
        load_lock(args.project / "uv.lock"), run_trivy(args.trivy, args.env)
    )
    write_new_file(args.out, json.dumps(document, indent=2) + "\n")
    print(f"packages: {len(document['packages']) - 1}, SBOM: {args.out}", file=sys.stderr)
    return 0


def run_licences(args: argparse.Namespace) -> int:
    return report_licences(load_sbom(args.sbom), load_rules(args.project), args.json)


def run_diff(args: argparse.Namespace) -> int:
    old, new = load_sbom(args.old), load_sbom(args.new)
    rules = load_rules(args.project)
    direct_before, direct_now = (
        {(c.ecosystem, c.name) for c in components if c.direct} for components in (old, new)
    )
    for _, name in sorted(direct_now - direct_before):
        print(f"new direct dependency: {name}")
    for _, name in sorted(direct_before - direct_now):
        print(f"removed direct dependency: {name}")

    licences_before = defaultdict(set)
    for component in old:
        licences_before[component.ecosystem, component.name].add(component.licence)
    changes = problems = 0
    for component in new:
        before = licences_before[component.ecosystem, component.name]
        if not before or component.licence in before:
            continue
        changes += 1
        names = " or ".join(repr(licence or "unknown") for licence in sorted(before))
        print(
            f"{component.name} {component.version}: licence changed "
            f"from {names} to {component.licence or 'unknown'!a}"
        )
        record = rules.find(component)
        if record is None or component.licence not in ("", record.licence):
            problems += 1
            print(
                f"{component.name} {component.version}: its review record does not name "
                "this version with the new licence",
                file=sys.stderr,
            )
    print(f"licence changes: {changes}, problems: {problems}", file=sys.stderr)
    return 1 if problems else 0


def run_files(args: argparse.Namespace) -> int:
    count, problems = check_files(args.project, load_rules(args.project))
    for problem in problems:
        print(problem, file=sys.stderr)
    print(f"files: {count}, problems: {len(problems)}", file=sys.stderr)
    return 1 if problems else 0


def parse_arguments() -> argparse.Namespace:
    project = argparse.ArgumentParser(add_help=False)
    project.add_argument(
        "--project", type=Path, default=ROOT, help="directory with uv.lock and supply-chain"
    )
    as_json = argparse.ArgumentParser(add_help=False)
    as_json.add_argument("--json", action="store_true", help="print all fields as JSON")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)

    command = commands.add_parser(
        "inventory", parents=[project, as_json], help="check the locked packages without Trivy"
    )
    command.add_argument(
        "--packages", type=Path,
        help="directory with the installed packages; default: those of the running Python",
    )  # fmt: skip
    command.set_defaults(run=run_inventory)

    command = commands.add_parser("sbom", parents=[project], help="write an SBOM with Trivy")
    command.add_argument("--env", type=Path, required=True, help="for example .venv")
    command.add_argument("--out", type=Path, required=True, help="SPDX JSON file to write")
    command.add_argument("--trivy", type=Path, help="Trivy program to use instead of the pinned")
    command.set_defaults(run=run_sbom)

    command = commands.add_parser(
        "licences", parents=[project, as_json], help="check the licences in an SBOM"
    )
    command.add_argument("sbom", type=Path)
    command.set_defaults(run=run_licences)

    command = commands.add_parser(
        "diff", parents=[project], help="check licence changes between two SBOMs"
    )
    command.add_argument("old", type=Path)
    command.add_argument("new", type=Path)
    command.set_defaults(run=run_diff)

    command = commands.add_parser(
        "files", parents=[project], help="check the licence and origin of every file"
    )
    command.set_defaults(run=run_files)
    return parser.parse_args()


def main() -> int:
    args = parse_arguments()
    try:
        return int(args.run(args))
    except Exception as error:  # an uncaught error would exit with 1, which means problems
        print(f"{args.command} failed: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
