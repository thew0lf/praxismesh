# Secure CI/CD and Repository Data Loss Prevention

| Document control | Value |
| --- | --- |
| Identifier | PM-25 |
| Revision | 0.8 |
| Date | 2026-12-26 |
| Owner | GGCLTMGT |
| Status | Owner-approved design; implementation and independent verification pending |

## Purpose

Prevent unauthorized disclosure of secrets, personal information, client data, payment data and confidential intellectual property through source control, AI agents, builds and releases. Apply to every mode and repository, including PraxisMesh itself.

## Mandatory layered controls

| Boundary | Control |
| --- | --- |
| Workspace | Scoped access, synthetic fixtures, external secret references; no raw credentials in model context |
| Pre-commit | Scan staged content and classify sensitive paths and artifacts; local hooks provide early feedback |
| Pre-push | Scan complete outgoing commit ranges, including intermediate commits, new branches and tags |
| Managed agent | Independent publishing broker checks classification, destination, authorization and scanning results before any write, including API writes |
| Repository | Native push protection or equivalent server-side controls where supported; restrict bypasses, direct writes and exceptions |
| Pull request | Required independent review and security checks before protected branch updates |
| CI/CD | Repeat scans; isolate runners; scope credentials; protect workflow definitions and release artifacts |
| Continuous monitoring | Authorized history scanning, redacted alerts, triage and incident response |

Public publication requires explicit authorization. Secret scanning alone does not detect all confidential content. Inspect source, documents, attachments, binary metadata, generated code, screenshots, model transcripts, knowledge exports, production extracts, infrastructure configuration and Terraform state. Unknown classification must not authorize public disclosure. Where equivalent server-side protection is unavailable, require managed publication and document residual exposure from unmanaged writers.

## Tool selection and pipeline security

Evaluate Gitleaks, pre-commit hooks, GitHub native push protection, equivalent host controls and local DLP/custom policy scanners. Pin reviewed versions and verify licenses and detection limitations. Use independent policy enforcement, not AI judgment alone.

Use short-lived scoped workload identities (OIDC federation where supported), least-privilege workflow permissions, protected deployment environments, isolated runners, immutable action references and signed artifacts. Never expose secrets to untrusted fork/PR jobs, command lines, build layers, logs, caches or artifacts. Protect signing keys and pipeline definitions. Scan packaged artifacts and container layers. Redact security findings and restrict evidence access.

## Branch and environment governance

[PM-26](ENVIRONMENT_BRANCH_GOVERNANCE.md) requires configurable ref classifications, authorized test data, production-grade approval and release controls, and actual runtime separation. All branch classifications retain mandatory repository DLP and security controls.

## Delivery qualification

[PM-36](PLATFORM_ENGINEERING.md) proposes explicit bootstrap verification, protected CI workflows, supply-chain provenance and immutable promotion. Verify actual repository settings, checks and provider capabilities before enabling executable release workflows; no design approval establishes enforcement.

## Exposure response

Immediately revoke/rotate exposed credentials, contain disclosure, notify responsible parties and investigate history, mirrors, forks and artifacts. Coordinate authorized removal; history rewriting cannot guarantee removal from other copies. Record redacted evidence and add regression tests.

## Technology-aware scanner planning

[PM-47](TECHNOLOGY_AWARE_SECURITY.md) records SEC-001–SEC-018 and the proposed scanner matrix. Discover each project's actual components and artifacts; apply qualified relevant checks, preserve provenance and distinguish incomplete or unsupported coverage from passing results. Required failed or unavailable checks block the relevant protected gate. No AI override, no waiver of mandatory controls, no approval of candidate scanner versions or licenses by listing them.

## Proposed first-version design

2026-12-25: proposed [ADR 0018](adr/0018-secure-delivery-supply-chain.md) and design package [PM-REV-026](reviews/2026-12-25-rm07-design-package.md) apply these layers to the PraxisMesh repository and the product's publication check for the first version. Both are unreviewed and unapproved; no control above is configured or verified.

2026-12-26: the [local pre-commit and pre-push hooks](../tools/delivery/README.md#local-hooks) for this repository are built. They are not independently verified, and each contributor must enable them.

2026-12-26: the [CI checks](../tools/delivery/README.md#ci-checks) for pull requests, main and the weekly history scan are written. They have not run on the repository host, are not independently verified, and no repository rule requires them yet.

## Acceptance criteria

- [ ] Test staged and outgoing-history detection using synthetic secrets and sensitive data.
- [ ] Verify host-side controls, managed API publication, bypass restrictions and required checks.
- [ ] Verify unauthorized public disclosure is denied.
- [ ] Verify PR isolation, workload identity, artifact protection and log redaction.
- [ ] Exercise incident response, revocation and authorized exceptions.
- [ ] Independently review actual repository configuration and pipeline enforcement.

## References

- [GitHub push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)
- [Detection scope and limitations](https://docs.github.com/en/code-security/reference/secret-security/secret-scanning-scope)
- [Security architecture](SECURITY_ARCHITECTURE.md)
- [Privacy architecture](PRIVACY_DATA_PROTECTION.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Recorded owner-approved layered publication and CI/CD protection |
| 0.2 | 2026-12-20 | Linked proposed branch and environment governance |
| 0.3 | 2026-12-20 | Adopted approved environment and ref governance |
| 0.4 | 2026-12-20 | Linked proposed platform release qualification |
| 0.5 | 2026-12-20 | Linked technology-aware scanner requirements and fail-closed gates |
| 0.6 | 2026-12-25 | Linked proposed RM-07 ADR 0018 and design package; no requirement changed |
| 0.7 | 2026-12-26 | Linked the local hooks built in task D03; no requirement changed |
| 0.8 | 2026-12-26 | Linked the CI checks built in task D04; no requirement changed |
