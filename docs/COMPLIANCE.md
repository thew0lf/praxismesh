# Compliance by Design

| Document control | Value |
| --- | --- |
| Identifier | PM-11 |
| Revision | 0.16 |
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

## Security and compliance standards by default

Regardless of whether an individual engineer, small business or enterprise is formally subject to PCI DSS, SOC 2 or ISO/IEC 27001, PraxisMesh shall adopt relevant controls from these frameworks as mandatory baseline engineering and operational standards. Given the increasing sophistication of AI-assisted cyberattacks, security, privacy, resilience, accountability and secure development are foundational requirements rather than optional considerations. Absence of a formal compliance obligation shall not justify weakening these controls or engineering standards. Assess every framework requirement for formal applicability and separately for relevance to the security baseline. Document the rationale, risk and verification for each determination. Apply controls proportionately to risk and operating scope; use simpler equivalent implementations and reuse existing evidence, not weaker safeguards. Formal certification, attestation and assessments remain dependent on organizational scope and applicable obligations. Do not claim compliance from control adoption alone.

For each requirement, record formal applicability separately from engineering-baseline relevance. A requirement not formally applicable can still yield a mandatory control. Exclusions must be justified by actual scope, relevance and risk, not organization size or absence of certification.

## Mandatory delivery baseline

Scope reduction applies to optional product features, not applicable security or compliance requirements. Determine applicability and map requirements to controls, owners and tests before affected implementation. Implement, verify and collect evidence for applicable controls as each capability is delivered; unresolved blocking gaps prevent release acceptance. A required control may be satisfied through a verified existing tool or documented operating procedure rather than custom software. A control is not inapplicable merely because the package is small. Record justified scope exclusions separately from deferred optional tooling. Formal examinations or certifications have their own scope, prerequisites and timing.

Apply this policy to PCI DSS, SOC 2, ISO/IEC 27001, privacy and security across all operating modes. Maintain one shared control/evidence model with framework-specific mappings and applicability decisions. Phase 6 consolidates validation and assessment readiness; it is not the first implementation phase for security or compliance controls.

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

## Shared responsibility and project scope

PraxisMesh shall manage, secure, monitor and verify its own components, project-specific resources, data, engineering workflows and integration boundaries. Leverage existing enterprise services wherever appropriate without duplicating their capabilities or assuming responsibility for their broader administration, availability or compliance. Assess external dependencies for their impact on PraxisMesh security, reliability, privacy and applicable control requirements. Document shared responsibilities, integration configuration, evidence and dependency failure handling. This boundary applies to all operating modes and reviews; it does not waive project-side controls or obligations.

Map each required control to the responsible project operator, maintainer or external service provider. Obtain appropriate dependency assurance and verify project configuration and complementary controls. Do not infer compliance from an external provider's attestation or accept a required control without adequate evidence.

## Mandatory implementation planning

Use [PM-39](CONTROL_REGISTER.md) and the [PCI DSS](PCI_DSS_IMPLEMENTATION_MATRIX.md), [SOC 2](SOC2_IMPLEMENTATION_MATRIX.md) and [ISO 27001/SoA](ISO27001_IMPLEMENTATION_MATRIX.md) matrices. Complete authoritative requirement reconciliation, scope-specific applicability, control design, proposed implementation, accountable owner, verification and evidence plan before affected ADR approval. Technology evaluation must demonstrate control suitability; finalize the implementation plan after ADR selection. Phase 6 validates accumulated evidence, not initial mapping.

## Project control designs

[PM-45](CONTROL_IMPLEMENTATION_DESIGN.md) defines the first implementation control bundles and verification intents, responsibility profiles, protected evidence record and source-access requirements. All 17 families are relevant project safeguards; individual requirement decisions remain pending. Existing external services may satisfy controls only with verified project-side configuration and appropriate evidence.

## Evidence contract

Record framework/version, control ID, applicability rationale, owner, implementation reference, evidence URI/hash, date, status, exception and remediation. OPA/Conftest and security scanners supplement rather than replace organizational evidence. A detailed crosswalk and independent assessment remain pending.

## PCI DSS alignment

[PM-24](PCI_DSS.md) and [PM-REV-005](reviews/2026-12-20-pci-dss.md) define the owner-approved PCI DSS v4.0.1 architectural scope policy and twelve-family control mapping. Actual deployment applicability and control effectiveness remain unverified. Apply the approved [secure CI/CD architecture](SECURE_CICD.md). Requirement-level applicability and evidence are deployment-specific.

## SOC 2 readiness

[PM-28](SOC2.md) and [PM-REV-007](reviews/2026-12-20-soc2.md) record the owner-approved design for mapping AICPA criteria families to existing controls and shared evidence requirements; criterion-level validation remains pending. Implement all applicable controls for the basic package and actual service commitments from the outset. Reuse existing evidence sources rather than building a separate general-purpose GRC platform. Required evidence, monitoring, remediation and audit access cannot be deferred.

## ISO/IEC 27001 readiness

[PM-29](ISO27001.md) and [PM-REV-008](reviews/2026-12-20-iso27001.md) establish ISMS clause and Annex A group coverage, with individual control assessment and a Statement of Applicability required before affected implementation. Implement all necessary controls and collect evidence continuously. Reuse common evidence and document operator responsibilities.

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
| 0.9 | 2026-12-20 | Clarified early control mapping, continuous evidence and release gates for all frameworks |
| 0.10 | 2026-12-20 | Linked ISO ISMS and SoA readiness design |
| 0.11 | 2026-12-20 | Established unified control register and framework matrices before ADR approval |
| 0.12 | 2026-12-20 | Adopted relevant framework controls as binding engineering baseline |
| 0.13 | 2026-12-20 | Recorded PCI design approval |
| 0.14 | 2026-12-20 | Recorded SOC 2 architectural approval |
| 0.15 | 2026-12-20 | Clarified project and external provider responsibilities |
| 0.16 | 2026-12-20 | Linked concrete control designs and evidence lifecycle |
