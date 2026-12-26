# SPDX-License-Identifier: Apache-2.0
"""Tests for build task D06: licence and origin of every file in the repository."""

import shutil
import subprocess
import sys
import unittest

from packages import VERIFIED, review_record
from support import DELIVERY, ROOT, RepositoryTest

import source_files  # noqa: E402  support.py adds the directory of the delivery tools

HEADER = "SPDX-License-Identifier:"
OWN = f"# {HEADER} Apache-2.0\n"


class SourceFilesTest(RepositoryTest):
    def setUp(self) -> None:
        super().setUp()
        self.rules = self.source / "supply-chain"
        shutil.copytree(ROOT / "supply-chain", self.rules)
        self.write_records()

    def write_records(self, *records: str) -> None:
        text = "".join(records) or review_record("unrelated", "MIT")
        (self.rules / "reviews.yaml").write_text(f"{OWN}reviews:\n{text}", encoding="utf-8")

    def file_record(self, path: str, licence: str, /, **changes: str) -> str:
        fields = {
            "path": path,
            "origin": "synthetic",
            "revision": "synthetic",
            "use": "copied_source",
            "distribution": "bundled",
        } | changes
        return review_record("file", licence, **fields)

    def run_files(self) -> subprocess.CompletedProcess[str]:
        command = [
            sys.executable, str(DELIVERY / "supply_chain.py"), "files",
            "--project", str(self.source),
        ]  # fmt: skip
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertNotIn("Traceback", result.stderr)
        return result

    def check(self, *expected: str) -> None:
        result = self.run_files()
        *problems, summary = result.stderr.splitlines()
        self.assertEqual(len(problems), len(expected), result.stderr)
        for problem, text in zip(problems, expected, strict=True):
            self.assertIn(text, problem)
        self.assertEqual(result.returncode, 1 if expected else 0)
        self.assertTrue(summary.endswith(f"problems: {len(expected)}"))

    def check_file(self, name: str, content: str | bytes, *expected: str) -> None:
        """Add one file, compare all problems, and remove the file again."""
        path = self.source / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode())
        with self.subTest(name=name, content=content):
            self.check(*expected)
        path.unlink()

    def test_D06_P1_every_file_of_the_repository_passes(self) -> None:
        command = [sys.executable, str(DELIVERY / "supply_chain.py"), "files"]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("problems: 0", result.stderr)

    def test_D06_N11_file_with_another_licence_needs_a_record(self) -> None:
        missing = "without an asset or copied_source record"
        for content in (
            f"# {HEADER} GPL-3.0-only\n",
            f"# {HEADER} MIT\n",
            f"# {HEADER} Apache-2.0 OR MIT\n",
            f"// {HEADER} MIT\n",
            f"/* {HEADER} MIT */\n",
            f"/*\n * {HEADER} MIT\n */\n",
            f"<!-- {HEADER} MIT -->\n",
            f"-- {HEADER} MIT\n",
            f"; {HEADER} MIT\n",
            f"# {HEADER.lower()} MIT\r\n",
            f"# {HEADER}\n",
            f"{OWN}{'x = 1' * 20}\n# {HEADER} MIT\n",
        ):
            self.check_file("copied.py", content, missing)
        self.check_file("docs/copied.md", f"{HEADER} MIT\n", missing)
        for content in (OWN, f"/* {HEADER} Apache-2.0 */\n", f'{OWN}x = "# {HEADER} MIT"\n'):
            self.check_file("own.py", content)

    def test_D06_N11_source_file_without_a_licence_line_fails(self) -> None:
        missing = "no SPDX-License-Identifier in the first 10 lines"
        for name in ("own.py", "own.txt", "Makefile", ".hidden", "x.js", "data.yaml", "x.LICENSE"):
            self.check_file(name, "text\n", missing)
        self.check_file("own.py", f'"""{HEADER} Apache-2.0"""\n', missing)
        self.check_file("own.py", "\n" * 9 + OWN)
        self.check_file("own.py", "\n" * 10 + OWN, missing)
        for name in ("own.md", "own.json", "LICENSE", "NOTICE", "uv.lock"):
            self.check_file(name, "text\n")
        self.check_file("empty.py", "")

    def test_D06_N11_record_must_name_an_allowed_licence_of_the_file(self) -> None:
        name = "copied.py"

        def check(found: str, recorded: str, *expected: str, **changes: str) -> None:
            self.write_records(self.file_record(name, recorded, **changes))
            self.check_file(name, f"# {HEADER} {found}\n", *expected)

        check("MIT", "MIT")
        check("MIT", "MIT AND ISC")
        check("ISC", "MIT", "names the licence 'ISC', but its record says 'MIT'")
        refused = "the licence 'GPL-3.0-only' in its record is not allowed"
        check("GPL-3.0-only", "GPL-3.0-only", refused)
        check("GPL-3.0-only", "GPL-3.0-only", **VERIFIED)
        check("BUSL-1.1", "BUSL-1.1", "'BUSL-1.1' in its record is not allowed", **VERIFIED)
        check("MIT OR MPL-2.0", "MIT OR MPL-2.0", "in its record is not allowed")
        check("MIT OR MPL-2.0", "MIT OR MPL-2.0", licence_choice="MIT")
        check("MIT OR MPL-2.0", "(MIT OR MPL-2.0) AND ISC", licence_choice="MIT")

    def test_D06_N11_record_must_not_offer_a_choice_that_the_file_does_not(self) -> None:
        name = "copied.py"
        recorded = "MIT OR GPL-3.0-only"
        for found in ("GPL-3.0-only", "MIT AND GPL-3.0-only", "MIT", "MIT OR ISC"):
            for changes in ({}, VERIFIED):
                self.write_records(
                    self.file_record(name, recorded, licence_choice="MIT", **changes)
                )
                self.check_file(
                    name, f"# {HEADER} {found}\n",
                    f"names the licence '{found}', but its record says '{recorded}'",
                )  # fmt: skip

    def test_D06_N11_record_must_name_the_project_licence_if_the_file_does(self) -> None:
        name = "copied.py"
        content = f"{OWN}# {HEADER} MIT\n"
        self.write_records(self.file_record(name, "MIT"))
        self.check_file(name, content, "names the licence 'Apache-2.0', but its record says")
        self.write_records(self.file_record(name, "MIT AND Apache-2.0"))
        self.check_file(name, content)

    def test_D06_N11_third_party_directory_always_needs_a_record(self) -> None:
        for name in ("third_party/x.py", "src/Third_Party/deep/x.md"):
            self.check_file(name, OWN, "a third-party file without an asset or copied_source")
        for name in ("third_party.py", "third_party_notes/x.py"):
            self.check_file(name, OWN)
        self.write_records(self.file_record("third_party/x.py", "MIT"))
        self.check_file("third_party/x.py", "no header\n")

    def test_D06_N11_record_that_is_incomplete_is_an_error(self) -> None:
        for field in ("path", "origin", "revision", "licence"):
            with self.subTest(field):
                self.write_records(self.file_record("x.py", "MIT", **{field: "null"}))
                result = self.run_files()
                self.assertEqual(result.returncode, 2)
                self.assertIn(f"missing or empty: {field}", result.stderr)
        self.write_records(*[self.file_record("x.py", "MIT")] * 2)
        result = self.run_files()
        self.assertEqual(result.returncode, 2)
        self.assertIn("two records for 'x.py'", result.stderr)

    def test_D06_N11_record_without_its_file_fails(self) -> None:
        self.write_records(self.file_record("gone.py", "MIT"))
        self.check("'gone.py': has a record in reviews.yaml but does not exist")

    def test_D06_N12_image_without_a_record_fails(self) -> None:
        name = "docs/assets/new.svg"
        self.check_file(name, "<svg/>\n", f"'{name}': an asset without an asset or copied_source")
        self.write_records(self.file_record(name, "MIT", use="asset"))
        self.check_file(name, "<svg/>\n")

    def test_D06_N12_every_kind_of_asset_needs_a_record(self) -> None:
        for suffix in (
            "avif", "bmp", "gif", "icns", "ico", "jpeg", "jpg", "png", "svg", "tif", "tiff",
            "webp", "eot", "otf", "ttc", "ttf", "woff", "woff2", "css", "less", "sass", "scss",
            "map", "wasm", "mp3", "mp4", "ogg", "pdf", "wav", "webm", "min.js", "min.mjs",
            "bundle.js", "bundle.mjs", "PNG",
        ):  # fmt: skip
            # The own licence line does not replace the record.
            self.check_file(f"x.{suffix}", OWN, "an asset without")
        for content in (b"\xff\xfe\0", b"text\0\n"):
            self.check_file("data.bin", content, "a binary file without")
            self.check_file("data.md", content, "a binary file without")
        for name in ("admin.js", "css.py", "png"):
            self.check_file(name, OWN)

    def test_D06_N12_second_package_ecosystem_is_refused_while_the_ui_gate_is_closed(
        self,
    ) -> None:
        names = (
            "package.json", "package-lock.json", "npm-shrinkwrap.json", "yarn.lock",
            "pnpm-lock.yaml", "pnpm-workspace.yaml", "bun.lock", "bun.lockb", "deno.json",
            "deno.jsonc", "deno.lock", "bower.json", "Cargo.toml", "Cargo.lock", "go.mod",
            "go.sum", "Gemfile", "Gemfile.lock", "composer.json", "composer.lock", "pom.xml",
            "build.gradle", "build.gradle.kts", "packages.config", "packages.lock.json",
            "ui/Package.JSON",
        )  # fmt: skip
        for name in names:
            self.check_file(name, OWN, "a second package ecosystem is refused")
        for name in ("my-package.json", "pyproject.toml", "uv.lock", "package.json.md"):
            self.check_file(name, OWN)
        policy = self.rules / "policy.yaml"
        text = policy.read_text(encoding="utf-8")
        policy.write_text(text.replace("ui_gate: closed", "ui_gate: open"), encoding="utf-8")
        self.check_file("package.json", OWN)

    def test_D06_N12_files_that_cannot_be_checked_fail(self) -> None:
        self.write("own.py", OWN)
        (self.source / "link.py").symlink_to("own.py")
        (self.source / "broken.png").symlink_to("missing")
        (self.source / "linked").symlink_to("supply-chain")
        self.write("module/.git", "gitdir: elsewhere\n")
        self.write("__pycache__/own.pyc", "\0")
        self.write("__pycache__/other.py", "text\n")
        self.write("other.pyc", "\0")
        self.write(".git", "gitdir: elsewhere\n")
        regular = "only regular files can be checked"
        self.check(
            "'__pycache__/other.py': no SPDX",
            f"'broken.png': {regular}",
            f"'link.py': {regular}",
            f"'linked': {regular}",
            "'module/.git': no SPDX",
            "'other.pyc': a binary file",
        )

    def test_D06_N11_local_files_are_left_out(self) -> None:
        # test_supply_chain_job.py shows that the job refuses them if they are committed.
        for pattern in source_files.LOCAL_NAMES:
            name = pattern.replace("*", "x")
            for path in (name, f"src/{name}", f"{name}/deep/package.json"):
                self.check_file(path, "text\n")
                shutil.rmtree(self.source / name, ignore_errors=True)
        for name in (".env.example", ".environment", "coverage", "key", "x.keys", "mypy_cache/x"):
            self.check_file(name, "text\n", "no SPDX-License-Identifier")

    def test_D06_N11_left_out_files_are_those_that_git_ignores(self) -> None:
        lines = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
        ignored = {line.rstrip("/") for line in lines if not line.startswith("#")}
        self.assertEqual(
            ignored,
            {*source_files.LOCAL_NAMES, f"!{source_files.SHARED_NAME}"}
            | {".tools", ".venv", "__pycache__"},
        )

    def test_D06_N12_check_that_cannot_be_completed_is_an_error(self) -> None:
        self.source = self.tmp / "missing"
        result = self.run_files()
        self.assertEqual(result.returncode, 2)
        self.assertIn("files failed: ", result.stderr)


if __name__ == "__main__":
    unittest.main()
