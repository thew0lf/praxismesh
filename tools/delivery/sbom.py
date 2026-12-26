# SPDX-License-Identifier: Apache-2.0
"""Build the software bill of materials (SBOM) of an environment, and read it again.

Trivy lists the installed packages and their licences. uv.lock adds the digests and tells
which package needs which. The result is an SPDX 2.3 document in JSON.
"""

import json
import os
import re
import subprocess
import sys
import tempfile
import uuid
from collections import defaultdict
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, NamedTuple

import install_tools
from licence_policy import DIGEST, Component, SupplyChainError, canonical, normalize
from package_lock import Lock, reachable

TOOLS_LOCK = Path(__file__).with_name("supply-chain-tools.lock")
TRIVY = install_tools.DEFAULT_DEST / "trivy"

PROJECT_ID = "SPDXRef-Project"
UNRESOLVED = "unresolved"
NO_LICENCE = ("", "NOASSERTION", "NONE")
PACKAGE_URL = re.compile(r"pkg:([a-z][a-z0-9.+-]*)/.+")

# What Trivy lists besides packages: the scanned directory and groups of packages.
CONTAINERS = ("SOURCE", "APPLICATION")


class Scanned(NamedTuple):
    ecosystem: str
    name: str
    version: str
    url: str
    licence: str


def check_pinned_trivy() -> None:
    tools = {tool.name: tool for tool in install_tools.load_lock(TOOLS_LOCK)}
    if "trivy" not in tools:
        raise SupplyChainError(f"{TOOLS_LOCK.name} has no entry for trivy")
    if not TRIVY.is_file():
        raise SupplyChainError(
            "trivy is not installed; run bash tools/delivery/install-tools.sh "
            f"--lock tools/delivery/{TOOLS_LOCK.name}"
        )
    install_tools.check_version(tools["trivy"], TRIVY)


def run_trivy(program: Path | None, environment: Path) -> dict[str, Any]:
    """Return the SPDX document that Trivy writes for a directory with packages."""
    if not environment.is_dir():
        raise SupplyChainError(f"not a directory: {environment}")
    if program is None:
        check_pinned_trivy()
        program = TRIVY
    else:
        print(
            f"WARNING: {program} is not the pinned Trivy; this result is not qualified evidence",
            file=sys.stderr,
        )
    # Only this script decides what Trivy does: no inherited settings, and an empty working
    # directory, where it finds no trivy.yaml and no .trivyignore.
    variables = {name: text for name, text in os.environ.items() if not name.startswith("TRIVY_")}
    variables |= {"TRIVY_DISABLE_TELEMETRY": "true", "TRIVY_SKIP_VERSION_CHECK": "true"}
    with tempfile.TemporaryDirectory(prefix="praxis-sbom-") as empty:
        report = Path(empty) / "report.json"
        result = subprocess.run(
            [
                program.absolute(), "rootfs", "--format", "spdx-json",
                "--output", report, environment.resolve(),
            ],
            cwd=empty, env=variables, capture_output=True, text=True, errors="replace",
            timeout=600,
        )  # fmt: skip
        if result.returncode != 0 or not report.is_file():
            raise SupplyChainError(
                f"trivy exited with {result.returncode}: {result.stderr.strip()}"
            )
        document = json.loads(report.read_text(encoding="utf-8"))
    if not isinstance(document, dict):
        raise SupplyChainError("trivy wrote no SPDX document")
    return document


def read_packages(document: dict[str, Any]) -> list[Scanned]:
    """Return every package in a document of Trivy once, in a fixed order."""
    found = set()
    try:
        for entry in document["packages"]:
            name = entry["name"]
            urls = [
                reference["referenceLocator"]
                for reference in entry.get("externalRefs", [])
                if reference["referenceType"] == "purl"
            ]
            if not urls and entry.get("primaryPackagePurpose") in CONTAINERS:
                continue
            match = PACKAGE_URL.fullmatch(urls[0]) if len(urls) == 1 else None
            if match is None:
                raise ValueError(f"{name!a} has no single package URL")
            package = Scanned(
                ecosystem=match[1],
                name=canonical(name) if match[1] == "pypi" else name,
                version=entry.get("versionInfo") or UNRESOLVED,
                url=urls[0],
                licence=entry.get("licenseDeclared") or "NOASSERTION",
            )
            if not all(isinstance(text, str) for text in package):
                raise TypeError(f"{name!a} has a value that is not a text")
            found.add(package)
    except (AttributeError, KeyError, TypeError, ValueError) as error:
        raise SupplyChainError(f"unexpected trivy document: {error!r}") from None
    return sorted(found)


def build_sbom(lock: Lock, scan: dict[str, Any]) -> dict[str, Any]:
    packages = read_packages(scan)
    scanned = {(p.name, p.version) for p in packages if p.ecosystem == "pypi"}
    if missing := [" ".join(key) for key in lock.digests if key not in scanned]:
        raise SupplyChainError(
            f"trivy did not find in the locked version: {', '.join(missing)}; "
            "run uv sync --frozen"
        )
    for key, digests in lock.digests.items():
        if not digests or not all(map(DIGEST.fullmatch, digests)):
            raise SupplyChainError(f"{' '.join(key)}: a file without a SHA-256 digest in uv.lock")

    identifiers = defaultdict(list, {lock.project: [PROJECT_ID]})
    entries: list[dict[str, Any]] = [
        {
            "SPDXID": PROJECT_ID,
            "name": lock.project[0],
            "versionInfo": lock.project[1],
            "downloadLocation": "NOASSERTION",
            "filesAnalyzed": False,
            "primaryPackagePurpose": "APPLICATION",
        }
    ]
    for number, package in enumerate(packages, 1):
        key = (package.name, package.version)
        digests = lock.digests.get(key, []) if package.ecosystem == "pypi" else []
        entry = {
            "SPDXID": f"SPDXRef-Package-{number}",
            "name": package.name,
            "versionInfo": package.version,
            "downloadLocation": "NOASSERTION",
            "filesAnalyzed": False,
            "licenseDeclared": package.licence,
            "primaryPackagePurpose": "LIBRARY",
            # Every file that the lock accepts for this version, for any platform.
            "checksums": [
                {"algorithm": "SHA256", "checksumValue": digest.removeprefix("sha256:")}
                for digest in digests
            ],
            "externalRefs": [
                {
                    "referenceCategory": "PACKAGE-MANAGER",
                    "referenceType": "purl",
                    "referenceLocator": package.url,
                }
            ],
        }
        entries.append(entry)
        if package.ecosystem == "pypi":
            identifiers[key].append(entry["SPDXID"])

    def relate(source: str, kind: str, target: str) -> dict[str, str]:
        return {"spdxElementId": source, "relationshipType": kind, "relatedSpdxElement": target}

    relationships = [relate("SPDXRef-DOCUMENT", "DESCRIBES", PROJECT_ID)]
    relationships += [
        relate(source, "DEPENDS_ON", target)
        for key, needs in sorted(lock.needs.items())
        for source in identifiers[key]
        for need in sorted(needs)
        for target in identifiers[need]
    ]
    relationships += [
        relate(source, "DEV_DEPENDENCY_OF", PROJECT_ID)
        for key in sorted(lock.development)
        for source in identifiers[key]
    ]
    creators = scan.get("creationInfo", {}).get("creators", [])
    return {
        "spdxVersion": "SPDX-2.3",
        "dataLicense": "CC0-1.0",
        "SPDXID": "SPDXRef-DOCUMENT",
        "name": lock.project[0],
        "documentNamespace": f"https://spdx.org/spdxdocs/{lock.project[0]}-{uuid.uuid4()}",
        "creationInfo": {
            "created": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "creators": ["Tool: supply_chain.py", *creators],
        },
        "packages": entries,
        # The texts of licences that have no SPDX identifier.
        "hasExtractedLicensingInfos": scan.get("hasExtractedLicensingInfos", []),
        "relationships": relationships,
    }


def load_sbom(path: Path) -> list[Component]:
    """Return the components of a document that build_sbom wrote."""
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
        needs = defaultdict(set)
        development = set()
        for relation in document["relationships"]:
            source, target = relation["spdxElementId"], relation["relatedSpdxElement"]
            if relation["relationshipType"] == "DEPENDS_ON":
                needs[source].add(target)
            elif relation["relationshipType"] == "DEV_DEPENDENCY_OF" and target == PROJECT_ID:
                development.add(source)
        entries = {entry["SPDXID"]: entry for entry in document["packages"]}
        if entries.pop(PROJECT_ID, None) is None or not entries:
            raise ValueError("it names no project or no package")
        runtime = reachable(needs, PROJECT_ID)
        direct = needs[PROJECT_ID] | development
        components = []
        for identifier, entry in entries.items():
            [reference] = entry["externalRefs"]
            ecosystem = PACKAGE_URL.fullmatch(reference["referenceLocator"])[1]  # type: ignore[index]
            licence = entry["licenseDeclared"]
            name, version = entry["name"], entry["versionInfo"]
            if not all(isinstance(text, str) and text for text in (name, version, licence)):
                raise TypeError("name, version and licence must be text")
            if licence in NO_LICENCE or re.fullmatch(r"LicenseRef-\S+", licence):
                licence = ""
            components.append(
                Component(
                    ecosystem=ecosystem,
                    name=name,
                    version=version,
                    digests=[
                        f"{checksum['algorithm'].lower()}:{checksum['checksumValue']}"
                        for checksum in entry["checksums"]
                    ],
                    use="runtime" if identifier in runtime else "development",
                    direct=identifier in direct,
                    licence=normalize(licence),
                )
            )
        return components
    except (AttributeError, KeyError, TypeError, ValueError) as error:
        raise SupplyChainError(f"{path} is not an SBOM of this script: {error!r}") from None
