# PCI DSS Architecture and Control Alignment

| Document control | Value |
| --- | --- |
| Identifier | PM-24 |
| Revision | 0.7 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Owner-approved architectural design; scoped applicability, individual control planning and independent verification pending |

## Purpose and scope

Design for applicable PCI DSS v4.0.1 requirements across Solo, Team and Enterprise and local or cloud deployment. PraxisMesh is an engineering platform, not a payment processor. Systems and service providers that can affect the security of a cardholder data environment (CDE) may be in scope even without storing, processing or transmitting payment account data. Assess actual connectivity, privileges, dependencies, people and processes.

## Engagement boundaries

| Profile | Design approach |
| --- | --- |
| General engineering | Synthetic payment fixtures, real account-data exclusion; assess actual connectivity. |
| PCI-related development | Identify repositories, build systems, credentials and release processes that can affect the CDE. Separate production and non-production. |
| CDE-connected engineering | Explicit engagement approval, isolated runner, scoped identities, applicable MFA, protected changes and auditable actions. |
| Direct payment-data processing | Outside intended platform function; requires separately approved scope and architecture. |

Do not intentionally ingest real payment account data, including cardholder data (CHD) and sensitive authentication data (SAD), into ordinary engineering prompts, knowledge, repositories, messages, logs, embeddings, test fixtures or artifacts. Primary account numbers (PANs) are cardholder data. SAD generally must not be retained after authorization even if encrypted; limited issuer-related exceptions are outside this design. If accidental exposure is detected, block further propagation, restrict access, record redacted evidence and follow incident/disposal procedures. Use synthetic fixtures, not real card data. Do not assume masking or tokenization establishes out-of-scope status.

## Scoped engineering and model access

Assess indirect influence through source control, CI/CD, cloud IAM, secrets, shared identity, backups, security services and artifact repositories. Use scoped runners, approved connections, least privilege, attributable identities, action-bound approvals and separation of production changes. Verify segmentation before relying on it to reduce scope.

Default to approved local or isolated processing for PCI-scoped engineering. External model or integration access requires engagement-specific authorization, permitted non-account-data context, documented processing terms and applicable provider responsibilities. Unknown policy or terms fail closed. General provider approval alone does not authorize PCI-scoped use.

Maintain third-party service provider inventory, service scope, documented responsibilities and relevant compliance evidence. Provider attestations do not automatically cover the customer's environment.

## Requirement-family crosswalk

| PCI DSS family | Design focus | Representative evidence |
| --- | --- | --- |
| 1 — Network security | Isolate CDE-connected engineering paths; restrict network and egress access. | Network diagrams, rule review, segmentation tests |
| 2 — Secure configuration | Harden services, runners and images; control default credentials. | Baselines, drift checks, exception evidence |
| 3 — Stored account data | Exclude actual account data from ordinary engineering workflows; contain accidental exposure. | Synthetic detection tests, inventory, disposal evidence |
| 4 — Data in transit | Strong cryptography as applicable; approved destinations and model routes. | Transport configuration and denied-transfer tests |
| 5 — Malicious software | Applicable malware protection and detection, assessed by system type. | Risk assessment, configuration and response records |
| 6 — Secure systems and software | Secure SDLC, repository DLP, protected CI/CD, vulnerability remediation, production separation and applicable public web controls. | PR review, scan results, approvals, patch and release evidence |
| 7 — Business-need access | Scoped grants, least privilege and access reviews. | Role matrix, grants and denied-access tests |
| 8 — Identification and authentication | Unique human identities, applicable MFA and governed service credentials. | Authentication, revocation and rotation tests |
| 9 — Physical access | Assign physical access, media and disposal responsibilities. | Operator or scoped provider evidence |
| 10 — Logging and monitoring | Protected attributable logs, applicable review, time synchronization and retention. | Audit completeness, integrity and review records |
| 11 — Security testing | Applicable scans, penetration and segmentation testing, change detection and retests. | Qualified testing and remediation evidence |
| 12 — Security program and third parties | Scope inventory, risk, training, incident response and provider responsibilities. | Policies, scope confirmation, agreements and evidence |

Map each applicable subrequirement to the planned scoped environment, control owner and verification test before affected implementation; verify actual controls and evidence before release, and complete assessment disposition as applicable. The basic package cannot defer applicable PCI DSS requirements merely to shorten delivery. This family-level crosswalk is a starting point. Confirm scope at applicable intervals and significant changes. Apply the standard's required testing, logging, remediation and retention intervals rather than generic product defaults.

## Secure development and repository protection

Apply the owner-approved [secure CI/CD and repository DLP architecture](SECURE_CICD.md) to all PCI-related engineering and PraxisMesh itself. Protect pre-commit, pre-push, server-side repository controls, managed agent/API writes, CI identity and release integrity. Keep payment data and secrets out of source, logs and artifacts. Independently enforce review and approvals for protected changes.

## Development and production separation

The [branch and environment governance design](ENVIRONMENT_BRANCH_GOVERNANCE.md) requires configurable ref and runtime classifications, segregated credentials and approved test data, with protected production promotion. Map applicable PCI DSS v4.0.1 Requirements 6.5.1–6.5.6 to implementation evidence. In particular, 6.5.3–6.5.6 address separation, role accountability, live PAN restrictions and removal of test data/accounts from production components. Repository branch protection is not a substitute for actual environment separation.

## Mandatory engineering baseline

Apply relevant PCI DSS safeguards across Solo, Team and Enterprise even when formal assessment is not required. Assess formal applicability separately from relevance to the risk-based baseline in [PM-39](CONTROL_REGISTER.md). Neither small organization size nor absence of formal compliance obligations permits weakening relevant controls. Use proportionate implementation and shared evidence. Formal compliance claims require the applicable scoped assessment.

## Implementation planning

Use the [individual implementation matrix](PCI_DSS_IMPLEMENTATION_MATRIX.md) and [unified control register](CONTROL_REGISTER.md). Complete authoritative reconciliation, applicability, individual design, owner, test and evidence before affected ADR approval; verify actual implementation before closure. Initial rows are planning entries, not compliance evidence.

## Acceptance criteria

- [x] Owner approval of PCI architectural scope policy and control design (2026-12-20). Actual engagement scope remains to be determined.
- [ ] Determine actual CDE influence and applicable subrequirements.
- [ ] Verify payment-data exclusion, scoped access, segmentation and model routing.
- [ ] Verify repository DLP and protected release controls.
- [ ] Verify environment separation, approved test data, test-account exclusion and production-grade promotion policies.
- [ ] Establish provider responsibility matrix, evidence and operational testing.
- [ ] Obtain independent PCI DSS review and appropriate scoped assessment.

## References

- [PCI SSC standard and applicability](https://www.pcisecuritystandards.org/standards/PCI-DSS/)
- [PCI SSC document library](https://www.pcisecuritystandards.org/document_library/)
- [PCI SSC FAQ 1579 — service providers that can affect CDE security](https://www.pcisecuritystandards.org/faqs/1579/)
- [PCI SSC FAQ 1580 — service provider scope](https://www.pcisecuritystandards.org/faqs/1580/)
- [PCI SSC FAQ 1154 — sensitive authentication data](https://www.pcisecuritystandards.org/faqs/1154/)
- [PCI SSC FAQ 1317 — significant changes](https://www.pcisecuritystandards.org/faqs/1317/)

## Related documentation

- [Compliance](COMPLIANCE.md)
- [Security architecture](SECURITY_ARCHITECTURE.md)
- [Privacy architecture](PRIVACY_DATA_PROTECTION.md)
- [PCI DSS design review](reviews/2026-12-20-pci-dss.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial PCI scope and control-family design |
| 0.2 | 2026-12-20 | Added proposed configurable branch and environment safeguards |
| 0.3 | 2026-12-20 | Recorded approved environment governance; PCI-specific scope remains subject to confirmation |
| 0.4 | 2026-12-20 | Clarified requirement-level mapping and mandatory delivery controls |
| 0.5 | 2026-12-20 | Linked individual control planning and pre-ADR requirements |
| 0.6 | 2026-12-20 | Linked owner-approved baseline across operating modes |
| 0.7 | 2026-12-20 | Recorded owner approval of PCI architecture and mandatory risk-based baseline |
