# SPDX-License-Identifier: Apache-2.0
"""Synthetic Python packages, projects and review records for the supply chain tests.

The wheels are built at run time. The stand-in for Trivy reads the metadata of installed
packages and writes a document in the form of Trivy. It shows how this repository handles
such a document. It does not show what the real Trivy finds; that needs its own test.
"""

import hashlib
import shutil
import subprocess
import sys
import zipfile
from dataclasses import dataclass
from pathlib import Path

from support import DELIVERY, ROOT, TemporaryDirectoryTest

DIGEST = "sha256:" + "0" * 64
VERIFIED = {"licence_status": "verified", "reviewer": "Synthetic Reviewer"}

# It stops if it gets settings that the caller did not mean to pass on.
STAND_IN = """#!PYTHON
import json, os, sys
from importlib import metadata
from pathlib import Path

if sys.argv[1:] == ["--version"]:
    print("Version: 1.2.3")
    sys.exit()
settings = {name for name in os.environ if name.startswith("TRIVY_")}
if settings != {"TRIVY_DISABLE_TELEMETRY", "TRIVY_SKIP_VERSION_CHECK"} or os.listdir():
    sys.exit("unexpected settings")
*options, report, target = sys.argv[1:]
if options != ["rootfs", "--format", "spdx-json", "--output"]:
    sys.exit("unexpected options")

sys.path.insert(0, "DELIVERY")
from package_lock import declared_licence

packages = [
    {"SPDXID": "SPDXRef-Filesystem-1", "name": target, "primaryPackagePurpose": "SOURCE"}
]
folders = sorted({str(path.parent) for path in Path(target).rglob("*.dist-info")})
for number, distribution in enumerate(metadata.distributions(path=folders), 1):
    name, version = (distribution.metadata.get(field) for field in ("Name", "Version"))
    url = f"pkg:pypi/{name.lower()}" + (f"@{version}" if version else "")
    package = {
        "SPDXID": f"SPDXRef-Package-{number}",
        "name": name,
        "licenseDeclared": declared_licence(distribution) or "NOASSERTION",
        "primaryPackagePurpose": "LIBRARY",
        "externalRefs": [{"referenceType": "purl", "referenceLocator": url}],
    }
    packages.append(package | ({"versionInfo": version} if version else {}))
document = {"creationInfo": {"creators": ["Tool: stand-in"]}, "packages": packages}
Path(report).write_text(json.dumps(document), encoding="utf-8")
"""


def write_stand_in(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    script = STAND_IN.replace("PYTHON", sys.executable, 1).replace("DELIVERY", str(DELIVERY))
    path.write_text(script, encoding="utf-8")
    path.chmod(0o755)
    return path


def review_record(name: str, licence: str, /, **changes: str) -> str:
    """Return a review record, as one item of the list in reviews.yaml.

    The changes can replace every field, also name and licence.
    """
    fields = {
        "name": name,
        "ecosystem": "pypi",
        "version": '"1.0"',
        "licence": licence,
        "licence_status": "to verify",
        "use": "development",
        "distribution": "not_distributed",
        "integration": "imported",
    } | changes
    return "  - " + "\n    ".join(f"{field}: {value}" for field, value in fields.items()) + "\n"


@dataclass(frozen=True)
class Wheel:
    name: str
    version: str
    licence: str
    direct: bool = True
    needs: str = ""

    def build(self, directory: Path) -> Path:
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / f"{self.name}-{self.version}-py3-none-any.whl"
        info = f"{self.name}-{self.version}.dist-info"
        files = {
            f"{self.name}.py": "",
            f"{info}/METADATA": (
                f"Metadata-Version: 2.4\nName: {self.name}\nVersion: {self.version}\n"
                f"License-Expression: {self.licence}\n"
            ),
            f"{info}/WHEEL": (
                "Wheel-Version: 1.0\nGenerator: synthetic\nRoot-Is-Purelib: true\n"
                "Tag: py3-none-any\n"
            ),
        }
        record = f"{info}/RECORD"
        files[record] = "".join(f"{name},,\n" for name in [*files, record])
        with zipfile.ZipFile(path, "w") as archive:
            for name, content in files.items():
                archive.writestr(name, content)
        return path


def write_uv_project(project: Path, wheels: Path, packages: list[Wheel]) -> None:
    """Write pyproject.toml and uv.lock so that uv can install the packages offline."""
    names = [package.name for package in packages if package.direct]
    (project / "pyproject.toml").write_text(
        "# SPDX-License-Identifier: Apache-2.0\n"
        '[project]\nname = "synthetic-project"\nversion = "0.0.0"\n'
        f'requires-python = ">=3.12"\ndependencies = {names}\n\n[tool.uv]\npackage = false\n',
        encoding="utf-8",
    )
    needed = ", ".join(f'{{ name = "{name}" }}' for name in names)
    lock = (
        'version = 1\nrevision = 3\nrequires-python = ">=3.12"\n\n'
        '[[package]]\nname = "synthetic-project"\nversion = "0.0.0"\n'
        f'source = {{ virtual = "." }}\ndependencies = [{needed}]\n\n'
        f"[package.metadata]\nrequires-dist = [{needed}]\n"
    )
    for package in packages:
        wheel = package.build(wheels)
        content = wheel.read_bytes()
        digest = hashlib.sha256(content).hexdigest()
        dependencies = (
            f'dependencies = [{{ name = "{package.needs}" }}]\n' if package.needs else ""
        )
        lock += (
            f'\n[[package]]\nname = "{package.name}"\nversion = "{package.version}"\n'
            'source = { registry = "https://example.invalid/simple" }\n'
            f"{dependencies}"
            f'wheels = [{{ url = "{wheel.as_uri()}", hash = "sha256:{digest}", '
            f"size = {len(content)} }}]\n"
        )
    (project / "uv.lock").write_text(lock, encoding="utf-8")


class ProjectTest(TemporaryDirectoryTest):
    """Write a lock file, review records and the metadata of installed packages."""

    def setUp(self) -> None:
        super().setUp()
        self.site = self.tmp / "site-packages"
        self.clear()

    def clear(self) -> None:
        shutil.rmtree(self.site, ignore_errors=True)
        self.site.mkdir()
        self.groups: dict[str, list[str]] = {"runtime": [], "development": []}
        self.locked: list[str] = []
        self.records: list[str] = []
        self.exceptions: list[str] = []

    def add(
        self, name: str, *metadata: str, use: str = "development", direct: bool = False,
        version: str = "1.0", installed: str | None = None, files: str | None = None,
        needs: str = "",
    ) -> None:  # fmt: skip
        """Lock a package and install its metadata."""
        if direct:
            self.groups[use].append(f'{{ name = "{name}", version = "{version}" }}')
        if files is None:
            files = f'wheels = [{{ url = "https://example.invalid/x.whl", hash = "{DIGEST}" }}]'
        dependencies = f'dependencies = [{{ name = "{needs}" }}]' if needs else ""
        self.locked.append(
            f'[[package]]\nname = "{name}"\nversion = "{version}"\n'
            'source = { registry = "https://example.invalid/simple" }\n'
            f"{dependencies}\n{files}\n"
        )
        self.install(name, f"Version: {installed or version}", *metadata)

    def install(self, name: str, *metadata: str) -> None:
        """Write the metadata of a package, without locking it."""
        number = len(list(self.site.iterdir()))
        directory = self.site / f"{name.replace('-', '_')}-{number}.dist-info"
        directory.mkdir()
        lines = ["Metadata-Version: 2.4", f"Name: {name}", *metadata, "", ""]
        (directory / "METADATA").write_text("\n".join(lines), encoding="utf-8")

    def review(self, name: str, licence: str, /, **changes: str) -> None:
        self.records.append(review_record(name, licence, **changes))

    def write_project(self) -> None:
        if not self.records:
            self.review("unrelated", "MIT")
        runtime, development = (", ".join(names) for names in self.groups.values())
        project = (
            'version = 1\n[[package]]\nname = "praxismesh"\nversion = "0.0.0"\n'
            f'source = {{ virtual = "." }}\ndependencies = [{runtime}]\n'
            f"[package.dev-dependencies]\ndev = [{development}]\n"
        )
        self.write_files("\n".join([project, *self.locked]), "reviews:\n" + "".join(self.records))

    def write_files(self, lock: str, reviews: str) -> None:
        (self.tmp / "uv.lock").write_text(lock, encoding="utf-8")
        directory = self.tmp / "supply-chain"
        directory.mkdir(exist_ok=True)
        shutil.copy(ROOT / "supply-chain" / "policy.yaml", directory)
        (directory / "reviews.yaml").write_text(reviews, encoding="utf-8")
        exceptions = "exceptions:\n" + "".join(self.exceptions)
        (directory / "exceptions.yaml").write_text(exceptions, encoding="utf-8")

    def run_command(self, command: str, *args: str) -> subprocess.CompletedProcess[str]:
        """Run supply_chain.py for the project of this test."""
        result = subprocess.run(
            [
                sys.executable, str(DELIVERY / "supply_chain.py"), command,
                "--project", str(self.tmp), *args,
            ],
            capture_output=True, text=True,
        )  # fmt: skip
        self.assertNotIn("Traceback", result.stderr)
        return result
