# Contributing

Apache-2.0. Trunk-based development, short-lived branches, reviewed PRs, Conventional Commits, DCO sign-off, SemVer. Major proposals require RFC/ADR. Include automated tests, docs, licensing and security evidence. See [Testing](docs/TESTING.md) and [Assurance](docs/ASSURANCE.md). No private client data, secrets or unlicensed material.

All contributions must satisfy [secure CI/CD and repository data loss prevention](docs/SECURE_CICD.md), including local scanning, outgoing-history checks and protected branch review. Use synthetic test data and never commit credentials or restricted content.

Run `bash tools/check` before proposing a change; it runs every automated check and test and needs Python 3.12, Node, Git, Gitleaks and ShellCheck. See [delivery tools](tools/delivery/README.md) for secret scanning.

Review the [software engineering standards](docs/SOFTWARE_ENGINEERING.md) alongside the approved architecture, testing and license requirements. The software engineering direction is approved; topology and implementation require qualification and independent verification.
