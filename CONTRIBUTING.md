# Contributing

Apache-2.0. Trunk-based development, short-lived branches, reviewed PRs, Conventional Commits, DCO sign-off, SemVer. Major proposals require RFC/ADR. Include automated tests, docs, licensing and security evidence. See [Testing](docs/TESTING.md) and [Assurance](docs/ASSURANCE.md). No private client data, secrets or unlicensed material.

All contributions must satisfy [secure CI/CD and repository data loss prevention](docs/SECURE_CICD.md), including local scanning, outgoing-history checks and protected branch review. Use synthetic test data and never commit credentials or restricted content.

Run `bash tools/check` before proposing a change; it runs every automated check and test and needs Python 3.12, uv, Node, Git, Gitleaks and ShellCheck. See [delivery tools](tools/delivery/README.md) for secret scanning and for adding a dependency. Every new file needs an `SPDX-License-Identifier` line; an image, a font or copied code needs a [record of its origin](tools/delivery/README.md#licence-and-origin-of-files).

The product code is in `src/praxismesh`. Each package may import only what [`tools/import-contracts.toml`](tools/import-contracts.toml) lists for it. If your change needs another import, add it there and in `tests/unit/test_import_contracts.py`, and give the reason in the pull request. To check only this, run `python3 tools/check_import_contracts.py`.

## Local commit and push hooks

Run `bash tools/delivery/bootstrap.sh` once in each clone and linked worktree. It installs the pinned scanner and enables two hooks: one scans staged files before a commit, the other scans every outgoing commit and tag before a push. They are early feedback and can be skipped, so they do not replace the [checks on a pull request](tools/delivery/README.md#ci-checks). See [local hooks](tools/delivery/README.md#local-hooks) for what they cover and what to do when one stops you. Before the first installation on a platform, a named person must [review the scanner record](tools/delivery/README.md#install-the-pinned-scanner); the bootstrap does not check this.

## Engineering standards

Review the [software engineering standards](docs/SOFTWARE_ENGINEERING.md) alongside the approved architecture, testing and license requirements. The software engineering direction is approved; topology and implementation require qualification and independent verification.
