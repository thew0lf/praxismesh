# Compliance by Design

| Document control | Value |
| --- | --- |
| Identifier | PM-11 |
| Revision | 0.8 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Define control alignment and evidence requirements. This document is a design baseline, not an audit report, certification or assertion of compliance.

## Framework scope

| Framework | Intended treatment |
| --- | --- |
| PCI DSS | Assess applicability to payment account data and systems that can affect the cardholder data environment. Avoid storing cardholder data by default. |
| SOC 2 | Design for relevant Trust Services Criteria and Type II readiness; the attestation and period of operating effectiveness require independent examination. |
| ISO/IEC 27001 | Support information security management and risk-based controls; certification concerns the scoped information security management system (ISMS). |

All deployment modes and providers must support applicable controls. Cloud provider attestations do not establish customer workload compliance. Establish exact framework versions, scope, service eligibility, responsibility and applicability before formal assessment.

## Preliminary control themes

| Theme | Planned evidence |
| --- | --- |
| Access | MFA, scoped grants, access reviews, denied-access tests |
| Data protection | Classification, encryption, retention, key and transfer controls |
| Secure development | Reviews, automated tests, SBOM, signatures, remediation |
| Risk and incidents | Threat model, risk register, incident procedures and exercises |
| Availability | Monitoring, restore results, change control |
| Suppliers and models | Provider scope, allowlists, terms, decisions and approvals |
| Audit | Attributable records, integrity protections and retention |

## Evidence contract

Record framework/version, control ID, applicability rationale, owner, implementation reference, evidence URI/hash, date, status, exception and remediation. OPA/Conftest and security scanners supplement rather than replace organizational evidence. A detailed crosswalk and independent assessment remain pending.

## PCI DSS alignment

[PM-24](PCI_DSS.md) and [PM-REV-005](reviews/2026-12-20-pci-dss.md) define the proposed PCI DSS v4.0.1 scope and twelve-family control mapping. Apply the approved [secure CI/CD architecture](SECURE_CICD.md). Requirement-level applicability and evidence are deployment-specific.

## SOC 2 readiness

[PM-28](SOC2.md) and [PM-REV-007](reviews/2026-12-20-soc2.md) map current AICPA criteria families to existing controls and propose shared evidence requirements. Keep control implementation scoped to the basic package and actual service commitments; use existing evidence sources rather than building a separate GRC platform.

## Environment and branch governance

[PM-26](ENVIRONMENT_BRANCH_GOVERNANCE.md) requires configurable development and production-grade policies, permitted test data, environment isolation and protected release promotion. Apply across relevant PCI DSS, SOC 2 and ISO/IEC 27001 reviews; mandatory security requirements remain in force across all refs.

## Privacy and data protection

The [privacy architecture](PRIVACY_DATA_PROTECTION.md) and [privacy review](reviews/2026-12-20-privacy-data-protection.md) define approved privacy-by-default and data processing contracts. Applicable privacy law, roles, transfer safeguards and obligations are assessed for each deployment. Framework-specific control reviews remain separate.

## Security and compliance considerations

Apply data minimization to audit evidence. Restrict access, retention and external transfer. Do not describe alignment as compliance or certification.

## Acceptance criteria

- [ ] Publish verified framework-specific control crosswalks and scope decisions.
- [ ] Trace implemented controls to tests and operational evidence.
- [ ] Record gaps, exceptions and remediation owners.
- [ ] Obtain appropriate independent assessment before making formal compliance claims.

## Related documentation

- [Security](SECURITY_ARCHITECTURE.md)
- [Assurance](ASSURANCE.md)
- [Infrastructure](INFRASTRUCTURE.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
| 0.3 | 2026-12-20 | Linked privacy design and deployment-specific applicability requirements |
| 0.4 | 2026-12-20 | Recorded approved privacy architecture |
| 0.5 | 2026-12-20 | Linked PCI design and approved secure CI/CD controls |
| 0.6 | 2026-12-20 | Linked proposed environment and branch governance across frameworks |
| 0.7 | 2026-12-20 | Recorded approved environment and branch governance |
| 0.8 | 2026-12-20 | Linked SOC 2 readiness design and reusable evidence contract |
