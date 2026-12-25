# Delivery tools

Scripts that check changes before they are published ([ADR 0018](../../docs/adr/0018-secure-delivery-supply-chain.md)). They need Python 3.11 or later, Git 2.32 or later and no Python packages.

## Run all checks

```bash
bash tools/check
```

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

- The Gitleaks default rules ignore the content of some paths, such as `vendor`, images and PDF files; path rules still apply there.
- Compressed or encoded content, such as an archive, is not unpacked.
- `range` does not see the message of a new tag on a commit outside the range.
- `dir` leaves out `.git` and the `.tools` directory of this repository.

## Scan the complete history of a repository

```bash
python3 tools/delivery/history_scan.py https://<host>/<owner>/<repository>.git \
  --record docs/reviews/<date>-history-scan.md --identifier PM-REV-<next free number>
```

This makes a fresh mirror clone in a temporary directory, scans every commit reachable from any branch, tag or other ref, and writes a Markdown record: scanner version and digest, rule digest, number of commits, findings and dispositions. It needs network access for a remote address. Install the pinned scanner first; otherwise the record says that it is not qualified evidence.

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

The default directory is `.tools/bin`. `scan.py` uses the scanner there when it exists, otherwise the `gitleaks` on `PATH`; `--scanner FILE` selects another one. A wrong or missing checksum, a missing entry for this machine or an unexpected version stops the installation before anything is installed. If a program cannot be replaced, the previous ones are restored.

**Before the first installation:** the SHA-256 of the Gitleaks release is not recorded yet, so the installer refuses to run. To record it:

1. Download the archive named in `tools.lock` and the checksum file published with the same release.
2. Run `sha256sum` on the archive and compare the result with the published value.
3. Write the value in `tools.lock` and in `supply-chain/reviews.yaml`, and check the licence file in the archive.
4. Run `PRAXIS_NETWORK_TESTS=1 bash tools/check`, which then also installs the real tools into a temporary directory.
