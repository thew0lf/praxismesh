# Delivery tools

Scripts that check changes before they are published ([ADR 0018](../../docs/adr/0018-secure-delivery-supply-chain.md)). They need Python 3.12 or later and Git 2.32 or later. They need no Python packages, except [`supply_chain.py`](#list-the-dependencies-and-check-their-licences), which needs the packages in `uv.lock` to be installed.

## Run all checks

```bash
bash tools/check
```

This also checks the product code. It needs the packages in `uv.lock`: if `python3` does not have them, uv installs them in `.venv`, which needs network access the first time.

## List the dependencies and check their licences

```bash
uv run --frozen python3 tools/delivery/supply_chain.py inventory
```

This lists every package in `uv.lock`, direct or not, with version, use and licence. `--json` adds the SHA-256 digests. It needs no other tool, so `tools/check` runs it. CI checks the same rules on an SBOM (software bill of materials), which lists what Trivy finds in the installed environment:

```bash
python=.venv/bin/python3
$python tools/delivery/supply_chain.py sbom --env .venv --out sbom.spdx.json
$python tools/delivery/supply_chain.py licences sbom.spdx.json
$python tools/delivery/supply_chain.py diff old.spdx.json sbom.spdx.json
$python tools/delivery/supply_chain.py files
```

| Command | What it does |
| --- | --- |
| `sbom` | Writes an SPDX 2.3 document with name, version, digests, package URL and licence of every installed package, and which package needs which. The digests are all those that `uv.lock` accepts for the version. A version that Trivy cannot tell is written as `unresolved`. It stops if Trivy misses a locked package. `--trivy FILE` uses another program than the [pinned Trivy](#install-the-tools-of-the-supply-chain-job); the result is then not qualified evidence |
| `licences` | Checks every package in an SBOM against the rules below |
| `diff` | Lists new and removed direct dependencies and every changed licence. A changed licence fails until the record names the new version with the new licence |
| `files` | Checks the [licence and origin of every file](#licence-and-origin-of-files) |

For every command, exit code 0 means pass, 1 means problems and 2 means the check could not be completed, for example because a package is not installed in the locked version or its version is `unresolved`. Treat 2 as a failure.

A package fails if:

- a file in `uv.lock` has no SHA-256 digest
- it is installed but not in `uv.lock`; only `licences` reports this, because `inventory` starts from `uv.lock`
- it is a direct dependency without a record for its exact version in [`reviews.yaml`](../../supply-chain/reviews.yaml)
- its record names another licence than the package itself
- [`policy.yaml`](../../supply-chain/policy.yaml) does not accept its licence
- its metadata names no clear licence, for example because the `License` field and the classifiers contradict each other, and no verified record names one

The policy has three lists. A licence in none of them is denied.

| List | When a licence in it is accepted |
| --- | --- |
| `allowed` | Always |
| `reciprocal` | Only with a verified record for the exact version and the same use. The record holds the integration and distribution decision |
| `may_wait` | Without a finished review, only for a development tool that has a record for the exact version and is not given to others |

With `AND`, every licence must be accepted. With `OR`, the record must name the chosen alternative in `licence_choice`, and that alternative must be accepted.

The record of a development tool that is not given to others may also name the licence that the metadata leaves unclear. A tool that waits passes, but is listed as "to verify". A licence is listed as "verified" only if the record has `licence_status: verified`, the exact version and the name of the reviewer. The licence comes from the package metadata, which can be wrong, so the reviewer must read the licence file.

[`exceptions.yaml`](../../supply-chain/exceptions.yaml) holds exceptions that the owner approved, each for one version of one package with one licence. An exception replaces neither the record nor the digest. After its expiry date `inventory` and `licences` fail until it is renewed or removed.

To add or upgrade a package, change `pyproject.toml`, run `uv lock` and write its record with the locked version. A record of a Python package needs `name`, `ecosystem`, `version`, `licence`, `licence_status`, `use`, `distribution` and `integration`. The use is `runtime`, `development` or `test_tool`; a test tool counts as a development tool.

### Licence and origin of files

`files` reads every file in the working copy, except `.git` and the local files that [`.gitignore`](../../.gitignore) lists, such as `.tools`, `.venv`, caches and `.env`. A file fails if:

- it has no `SPDX-License-Identifier` line in its first ten lines; Markdown, JSON, `uv.lock`, `LICENSE`, `NOTICE` and empty files need none
- it needs a record and has none: a file with an identifier other than Apache-2.0, a file under `third_party/`, a binary file, or an asset such as an image, font, icon, stylesheet or script bundle
- the licence in its record is not accepted, or does not cover every licence that the file names; the record may add licences with `AND`, but it must write an `OR` exactly as the file does
- it is a manifest or lock file of another package ecosystem, such as `package.json`, while `ui_gate` in the policy is `closed`
- it is a symbolic link, to a file or to a directory

Such a record has the use `asset` or `copied_source` and needs `name`, `path`, `origin`, `revision`, `licence`, `licence_status`, `use` and `distribution`. A record whose file is gone fails too.

Limits:

- A record covers a path, not the content. If a recorded file is replaced, the check does not notice, so a reviewer must compare it with its record.
- Copied code without its own identifier looks like own code. The pull request template asks for its origin.
- `files` does not see local files that were committed anyway, or a submodule that is not checked out. The CI job refuses both. If you add a name to `.gitignore`, add it to `LOCAL_NAMES` in `source_files.py` and to that job too.

## Scan for secrets and sensitive files

```bash
python3 tools/delivery/scan.py range main..HEAD --report report.json
python3 tools/delivery/scan.py dir . --report report.json
some-command | python3 tools/delivery/scan.py stdin --report report.json
```

Exit code 0 means nothing was found, 1 means findings and 2 means the scan could not be completed. Treat 2 as a failure. The report lists rule, file, line, commit and fingerprint, never the matched value. A file name that itself holds a secret is shown as `(file name redacted)`.

Each run prints which scanner it uses. A scanner is pinned if it is in `.tools/bin` and reports the version in `tools.lock`. A result with the warning that the scanner is not the pinned one is not qualified evidence.

`range` scans the changes of every commit, the commit messages and the messages of annotated tags that point at a commit in the range. It refuses a shallow clone, because commits could be missing, and stops with exit code 2 if Gitleaks reports fewer or more commits than Git lists with added or changed files.

The rules are in [`config/scanner/base.toml`](../../config/scanner/base.toml). To allow a synthetic fixture, add its fingerprint from the report to `.gitleaksignore` in the scanned directory, through a reviewed change. A fingerprint from a range scan covers one rule, file, line and commit. In a fingerprint, unusual characters in a file name are escaped, for example `\xe9` for é and `\x7c` for a vertical bar. The allowlist file belongs to the scanned content, so do not rely on this script alone for content whose author is not trusted.

Gitleaks drops every finding on a line that has its inline allow comment. The script therefore reports the comment itself as `praxis-inline-allow`, and the allowlist does not apply to that rule.

Limits:

- The pinned Gitleaks is [much older than the newest release](#move-to-a-newer-gitleaks-version), so its default rules can miss newer credential formats.
- The Gitleaks default rules ignore the content of some paths, such as `vendor`, images and PDF files; path rules still apply there.
- Compressed or encoded content, such as an archive, is not unpacked.
- `range` does not see the message of a new tag on a commit outside the range. The `pre-push` hook does. The CI job `secrets` fetches no tags; the weekly scan covers them.
- `dir` leaves out every `.git`, and the `.tools` and `.venv` directories in the root of this repository, which hold installed programs and packages.

## Local hooks

```bash
bash tools/delivery/bootstrap.sh
```

Before the first run on a platform, the scanner needs a [review by a named person](#install-the-pinned-scanner), which the script does not check. The script installs the [pinned scanner](#install-the-pinned-scanner), writes two small launchers to `praxis-hooks` in the `.git` directory and sets `core.hooksPath` to that directory for this clone. The launchers run the hooks in `.githooks` of the current worktree, whatever their file mode. If any step fails, or if `core.hooksPath` already has another value in your local, global or system Git settings, that setting is not changed. Hooks in `.git/hooks` no longer run afterwards.

| Hook | What it scans |
| --- | --- |
| `pre-commit` | The complete staged content and the path of every file that is added or changed compared with the current `HEAD` |
| `pre-push` | Every commit that is sent, as in a `range` scan, and the content of each annotated tag that is sent. For a new branch or tag these are all commits that the remote does not have; the hook asks the remote with `git ls-remote`, which can need a second login. Deleting a remote branch or tag needs no scan |

A hook accepts only the scanner in `.tools/bin` in the version from `tools.lock`. It stops the commit or push if there is a finding, if the scanner is missing or has another version, or if the scan cannot be completed. Each finding is shown as its fingerprint, never with the matched value:

- **Real credential in a staged file:** remove it from the file and stage the file again.
- **Real credential in a commit:** a later commit that removes it is not enough. Rewrite the commits that were not pushed. If any of them has left your computer, follow the [exposure response](../../docs/SECURE_CICD.md#exposure-response).
- **Synthetic fixture:** generate the value at run time instead. If that is not possible, add the fingerprint to `.gitleaksignore`. The commit and the push need one line each, because only the second fingerprint names the commit.

The hooks are early feedback, not enforcement. They do not run with `--no-verify` or in a clone without the bootstrap. If you move the clone, Git no longer finds the launchers and skips them without a message: run `git config --unset core.hooksPath` and then the bootstrap again.

Each linked worktree uses its own `.githooks` and needs its own scanner. Until you run the bootstrap there, the hooks stop every commit and push. They also stop on a branch that has no `.githooks` directory.

`pre-commit` has these gaps, which `pre-push` covers:

- It does not see the commit message.
- Git does not run it for a merge without conflicts.
- With `git commit --amend` it does not scan again what the amended commit already contains, because it compares with the current `HEAD`.

## CI checks

[`ci.yml`](../../.github/workflows/ci.yml) runs four jobs for every pull request and every change of main:

| Job | What it checks |
| --- | --- |
| `secrets` | A redacted `range` scan of every commit of the pull request, or of every commit since the previous head of main |
| `workflow-policy` | The [workflow policy](#workflow-policy) |
| `docs` | The structure of the control crosswalk |
| `supply-chain` | No committed local files, symbolic links or submodules, the [licence and origin of every file](#licence-and-origin-of-files), the licences in the SBOM of the locked packages, and licence changes since the base of the pull request or the previous head of main |

`supply-chain` fails until the [releases of its tools](#install-the-tools-of-the-supply-chain-job) are recorded.

The jobs do not run the import contracts or any test yet; build task D08 adds them. Until then, run `bash tools/check`.

A finding, a failed scanner download or a scan that cannot be completed fails the job. That includes a change of main after a force-push, because the previous head is then missing.

[`weekly.yml`](../../.github/workflows/weekly.yml) makes the [complete history scan](#scan-the-complete-history-of-a-repository) every Monday, or when someone starts it, and shows the redacted record in the run summary. It has no memory of earlier triage: a finding that is not in the allowlist fails every run.

A pull request runs with its own version of the checks, rules and allowlist, so it can weaken them. A reviewer must look at every change in `.github`, `tools`, `config/scanner`, `supply-chain` and `.gitleaksignore`. A job blocks a merge only once the repository rules require it (build task D05).

### Workflow policy

```bash
python3 tools/delivery/check_workflows.py .github/workflows
```

Exit code 0 means every workflow follows the policy, 1 means problems and 2 means the check could not be completed. A workflow fails if it has:

- an action that is not pinned to a 40-character commit; local and container actions are refused too
- no `permissions` at the top level
- a write permission or a trigger filter, if pull requests trigger it
- a secret or the workflow token in an expression, if pull requests trigger it; of the `github` context, only the form `github.<name>` is accepted, and not `github.token`
- the trigger `pull_request_target` or `workflow_run`
- a runner other than `ubuntu-24.04`
- an expression (`${{ }}`) inside a `run` script or an action input named `script`; set a variable in `env` and use that in the script
- a setting that the policy does not cover, such as `if`, `continue-on-error`, `container` or a reusable workflow

The script reads only simple YAML: block mappings, indented lists, one-line values, `[a, b]` lists, `{}` and `|` blocks. It refuses anything else, such as anchors, `|-` or `>` blocks. To use another setting, add it to the script together with a rule and tests.

The check does not look inside a pinned action. An action can receive the read-only workflow token as the default of one of its inputs, so review its code before you pin it.

The workflows check out with plain Git, so they use no action at the moment. `dependabot.yml` proposes updates as soon as they do.

## Scan the complete history of a repository

```bash
python3 tools/delivery/history_scan.py https://<host>/<owner>/<repository>.git \
  --record docs/reviews/<date>-history-scan.md --identifier PM-REV-<next free number>
```

This makes a fresh mirror clone in a temporary directory, scans every commit reachable from any branch, tag or other ref, and writes a Markdown record: scanner version and digest, rule digest, number of commits, findings and dispositions. It needs network access for a remote address. [Install the pinned scanner](#install-the-pinned-scanner) first; otherwise the record says that it is not qualified evidence.

Exit code 0 means every finding is allowlisted, 1 means findings need triage and 2 means the scan could not be completed and no record was written. The scan is incomplete, for example, if the commit count of Git or Gitleaks does not match, or if a ref points to a tree or a single file instead of a commit. A record that would still contain a secret, such as one in the repository address, is not written, and an existing record is never overwritten.

For each finding marked "To triage", a person looks at the commit locally and decides:

- **Real credential:** revoke it first and follow the [exposure response](../../docs/SECURE_CICD.md#exposure-response). Then write the completed step, never the value, in the disposition column. Rewriting history needs the owner's decision.
- **False positive:** add the fingerprint `<commit>:<file>:<rule>:<line>` to `.gitleaksignore` in the root of this repository, with the reason in a comment line above it, through a reviewed change. Copy the four parts from the record exactly as shown, without the backticks around the file name. Then scan again into a new record.
- **`praxis-inline-allow`:** the allowlist does not apply. Remove the comment in a local copy of the file and scan that copy with `scan.py dir`. Handle anything it finds as above. Then write in the disposition column what the comment hides.
- **`(file name redacted)`:** use `git show --name-only <commit>` to see the name. If it is a false positive, write the reason in the disposition column; do not put the name in the allowlist.

The last two kinds and revoked credentials stay in history, so a new scan lists them as "To triage" again and exits with 1. The reviewed record holds their dispositions.

After changing a disposition by hand, raise the `Revision` and `Date` of the record and add a row to its revision history.

The limits listed above apply here too. Files stored outside Git, such as Git LFS objects, are not scanned.

## Gitleaks commands behind each mode

Each command also gets `--source . --config <base.toml> --redact --no-banner --exit-code 3 --report-format json --report-path <temporary file>`.

| Mode | Command | Gap and fallback |
| --- | --- | --- |
| Range | `gitleaks detect --log-opts="--diff-merges=first-parent --no-renames --no-ext-diff --no-textconv --text <commit IDs> --"` | The revision is resolved to commit IDs once; the complete history scan passes `--all` instead, because its private clone does not change. Gitleaks skips empty files, so `scan.py` lists changed paths with `git log --name-only` and applies the path rules itself. Messages are scanned with the directory command |
| Directory | `gitleaks detect --no-git` | Gitleaks skips empty files and files that look binary. `scan.py` applies the path rules to every file name and scans a private temporary copy in which empty lines precede each file, so that it is read as text; reported line numbers are those of the original |
| Standard input | `gitleaks detect --pipe` exists but reads in blocks and can miss a secret that crosses two of them | `scan.py` scans the input like a file in a directory and deletes the copy |

The `git log -p` fallback named in ADR 0018 is not needed.

## Install the pinned scanner

```bash
bash tools/delivery/install-tools.sh [--dest DIR]
```

The default directory is `.tools/bin`. `scan.py` uses the scanner there when it exists, otherwise the `gitleaks` on `PATH`; `--scanner FILE` selects another one. `tools.lock` has entries for Linux on x86_64 and on 64-bit ARM (`aarch64`), and the installer takes the one for this machine. A wrong or missing checksum, a missing entry for this machine or an unexpected version stops the installation before anything is installed. If a program cannot be replaced, the previous ones are restored.

**Before the first installation on a platform:** a named person must review the record for that platform in [`reviews.yaml`](../../supply-chain/reviews.yaml), including the licence file in its archive, and then set `licence_status` to `verified` and `reviewer` to their name. No one has done this yet for either platform. **The installer does not check it.** The same review is due before anything that runs the installer: the [bootstrap](#local-hooks), the network test below, and the CI job `secrets` and the weekly scan, which install on x86_64. Opening a pull request starts that CI job.

The checksums of both Gitleaks archives and the licence file in the x86_64 archive were compared with the official release on 2026-12-25. Still open, in this order:

1. The review by a named person. For the ARM archive, its licence file has not been compared yet either.
2. The installation from the real address, which has not been run. `PRAXIS_NETWORK_TESTS=1 bash tools/check` runs it into a temporary directory, for the platform of that machine only.

### Install the tools of the supply-chain job

```bash
bash tools/delivery/install-tools.sh --lock tools/delivery/supply-chain-tools.lock
```

This installs Trivy and uv in `.tools/bin`, for Linux on x86_64 only. **It refuses to run at the moment**, because no release has been chosen: `version`, `url` and `sha256` in [`supply-chain-tools.lock`](supply-chain-tools.lock) are empty. For each tool:

1. **Choose a release** that is neither a draft nor a prerelease, from the releases page of [Trivy](https://github.com/aquasecurity/trivy/releases) or [uv](https://github.com/astral-sh/uv/releases). Read the project's security advisories first, also for releases that were themselves tampered with.
2. **Take the archive** for Linux on x86_64 (Trivy: `Linux-64bit.tar.gz`; uv: `x86_64-unknown-linux-gnu.tar.gz`). Compare its SHA-256 with the checksum file of the same release. Check that the program has the path given as `member`.
3. **Read the licence file** in the archive or at the tag of the release.
4. **Fill in** the lock entry and its record in [`reviews.yaml`](../../supply-chain/reviews.yaml) together. A named person must review the record before the first installation; the installer does not check that.
5. **Run `bash tools/check`** after the installation and `uv sync --frozen`. One test is skipped until then: it compares what the real Trivy finds in `.venv` with `uv.lock`. If Trivy misses packages or licences, ADR 0018 names Syft and Grype as the replacement.

### Move to a newer Gitleaks version

The pinned version, 8.16.0, was published on 2023-02-26. The newest release on 2026-12-25 was 8.30.1. The default rules of the pinned version are as old as the release, so they can miss credential formats that are newer. Moving to another version is a separate reviewed change. Before it, check:

1. **Release:** it is neither a draft nor a prerelease. Read the release notes of every version in between.
2. **Archives:** download the archive for each platform and the checksum file of the same release, run `sha256sum` and compare. Check the name of the program in each archive.
3. **Licence:** read the licence file in each archive.
4. **Known vulnerabilities:** look for published advisories for the new version, and for the pinned one to see how urgent the change is.
5. **Commands:** `detect` with every option [listed above](#gitleaks-commands-behind-each-mode) still exists and means the same, and `gitleaks version` prints only the version.
6. **Output:** the exit codes, the report fields `RuleID`, `File`, `StartLine` and `Commit`, and the log text `<number> commits scanned` are unchanged. Commits without added or changed files are still not counted.
7. **Rules:** the new version reads `base.toml` and `.gitleaks.toml` with the same meaning, including `useDefault`, path-only rules and `[rules.allowlist]`. Look for changed default rules and for new paths, file types or sizes that it skips.
8. **Ways to hide a finding:** look for new ignore comments, ignore files, environment variables and configuration files. The inline allow comment and the fingerprints in `.gitleaksignore` still have the same form.
9. **Binary files:** the empty lines that `scan.py` puts in front of each file still make the new version read it as text.

Then change every entry in `tools.lock` and its record in `reviews.yaml` together, with an empty reviewer. After a named person has reviewed the new records, install the new version and run `PRAXIS_NETWORK_TESTS=1 bash tools/check`. The tests use the scanner in `.tools/bin`, so they cover much of points 5 to 9, but not new ways to skip or hide content. Finally, [scan the complete history](#scan-the-complete-history-of-a-repository) again and triage what the new rules find.
