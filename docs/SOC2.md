# SOC 2 Type II Readiness Architecture

| Document control | Value |
| --- | --- |
| Identifier | PM-28 |
| Revision | 0.5 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Owner-approved architectural design; scoped criterion mapping, implementation and independent verification pending |

## Scope and reference baseline

Use AICPA 2017 Trust Services Criteria (revised points of focus 2022) and 2018 Description Criteria (revised implementation guidance 2022). Security/common criteria form the baseline; availability, processing integrity, confidentiality and privacy depend on service commitments and examination scope. Type II examines design and operating effectiveness over a specified period through an independent licensed CPA. Do not equate product design or automated checks with attestation.

AICPA announced proposed 2027 criteria on 2026-10-28, including AI-focused guidance. Track the exposure draft separately; do not treat it as an adopted requirement. Reconfirm the effective criteria before an engagement.

Define the service organization, system boundary, commitments, data, people, procedures, infrastructure, software, subservice organizations and applicable complementary controls. Distinguish project maintainer responsibilities, self-hosted operator responsibilities and any future hosted service. A self-hosted software distribution is not automatically a service organization undergoing examination.

## Control-family alignment

| Criteria family | Focus | Design treatment | Representative evidence | Proposed owner role |
| --- | --- | --- | --- | --- |
| CC1 | Control environment | Accountability, documented roles, human decision authority and independent review | Charter, assigned responsibilities, training/acknowledgments, review records | Maintainer/operator |
| CC2 | Information and communication | Communicate approved requirements, changes, incidents and responsibilities | Versioned policy, change notices, incident records | Maintainer/operator |
| CC3 | Risk assessment | Threat model, risk register, AI and supplier risks, reassessment after change | Risk treatment records, decisions, periodic reviews | Security/operator |
| CC4 | Monitoring activities | Evaluate controls, investigate failures and track remediation | Control tests, monitoring results, exceptions and retests | Assurance/operator |
| CC5 | Control activities | Translate policies into enforceable scoped controls and procedures | Policy revisions, configuration tests, authorized exceptions | Engineering/operator |
| CC6 | Logical and physical access | Unique identities, scoped permissions, revocation, encryption, isolation and physical hosting responsibility | Access tests, access reviews, provider evidence, key lifecycle records | Platform/operator |
| CC7 | System operations | Threat detection, vulnerability handling, incidents, containment and recovery | Alerts, vulnerability records, incident exercise and recovery evidence | Security/operator |
| CC8 | Change management | Development/production separation, approved test data, protected refs, immutable artifacts, independent review | Commit, PR, test and scan records, approval, artifact digest and deployment record | Engineering/release |
| CC9 | Risk mitigation | Supplier and model-provider assessment, resilience and continuity | Provider inventory, responsibility matrix, restore tests and contingency plans | Operator/security |
| A1 | Availability | Defined recovery commitments, capacity monitoring and recovery testing | Health metrics, measured RPO/RTO, restore and incident records | Platform/operator |
| PI1 | Processing integrity | Authorized inputs, task state, validated outputs, side-effect reconciliation and approvals | Task IDs, validation results, operation reconciliation and decision records | Engineering/operator |
| C1 | Confidentiality | Classification, scoped processing, publication protection and authorized disposal | Negative access tests, transfer decisions, deletion evidence | Security/privacy |
| P1–P8 | Privacy | Notices, choice where applicable, collection/use, retention/disposal, access, disclosure, quality and monitoring | Processing inventory, approved purposes, rights requests, provider records and privacy reviews | Privacy/operator |

This is a family-level design crosswalk; map specific applicable criteria to control designs, owners and planned tests before affected implementation; verify operating controls and evidence before release and examination as applicable. No category is automatically satisfied by the existence of a design document.

## Common evidence contract

Reuse the existing PM-11 evidence contract, PM-15 assurance lifecycle, protected audit records and native CI/CD artifacts. Extend their schema only as necessary to identify control ID, applicable criteria, scope, policy revision, expected frequency or trigger, actual execution time, actor, result, source revision/artifact digest, evidence reference, reviewer, exception, remediation and disposition. Preserve evidence integrity, completeness, access restrictions and retention; do not put secrets, personal data or private client evidence into the public repository. Record failed executions and missing evidence rather than generating successful records retroactively.

For a change, link source commit, protected ref, review, tests, scans, artifact identity, deployment target and approval as applicable. For an AI action, link scoped actor, model/policy decision, action intent, validation and human authorization without default raw prompt retention. Use existing issue trackers and CI/CD platforms for remediation and evidence sources.

## Basic package boundary

Implement applicable identity, isolation, model and data policy, repository DLP, secure development, risk treatment, minimal attributable audit, backup/restore and incident controls with the first usable package. Document named responsibilities and recurring operational procedures; collect actual evidence as controls run. Keep the basic package within PM-27. Reuse one evidence model for PCI DSS, SOC 2 and ISO/IEC 27001; no new standalone GRC engine, SIEM, audit portal, vendor management product or mandatory enterprise service. Later integrations may export evidence to existing audit tooling. Applicable organizational procedures and evidence collection begin with the relevant capability. Required monitoring, evidence access and remediation cannot be deferred. Formal CPA examination timing and the operating-effectiveness period depend on actual deployment and service commitments. Optional audit tooling may be deferred only when an adequate existing control and evidence path is available.

## Mandatory engineering baseline

Apply relevant SOC 2 safeguards across Solo, Team and Enterprise even when formal assessment is not required. Assess formal applicability separately from relevance to the risk-based baseline in [PM-39](CONTROL_REGISTER.md). Neither small organization size nor absence of formal compliance obligations permits weakening relevant controls. Use proportionate implementation and shared evidence. Formal compliance claims require the applicable scoped assessment.

## Implementation planning

Use the [individual implementation matrix](SOC2_IMPLEMENTATION_MATRIX.md) and [unified control register](CONTROL_REGISTER.md). Complete authoritative reconciliation, applicability, individual design, owner, test and evidence before affected ADR approval; verify actual implementation before closure. Initial rows are planning entries, not compliance evidence.

## Acceptance criteria

- [x] Owner approval of SOC 2 architectural direction and shared evidence approach (2026-12-20).

- [ ] Confirm applicable service/system boundaries and responsibility matrix.
- [ ] Approve the control register with named owners, frequency, evidence and exceptions.
- [ ] Demonstrate evidence collection for approved and denied actions, failed tests, change approval, data protection and recovery.
- [ ] Verify protected evidence, access review, supplier review and incident procedures.
- [ ] Map applicable individual criteria and description requirements to actual operating controls.
- [ ] Obtain independent review; arrange CPA examination only when applicable and appropriate.

## References

- [AICPA Trust Services Criteria (2017, revised points of focus 2022)](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022)
- [AICPA Description Criteria (2018, revised guidance 2022)](https://www.aicpa-cima.com/resources/download/get-description-criteria-for-your-organizations-soc-2-r-report)
- [AICPA October 28, 2026 proposed SOC 2 criteria update](https://www.aicpa-cima.com/news/article/aicpa-proposes-update-of-soc-2-r-trust-services-criteria-to-enhance-the-relevance-usability-and-value-of-cpas-reports)

## Related documentation

- [Compliance](COMPLIANCE.md)
- [Assurance](ASSURANCE.md)
- [Delivery scope](DELIVERY_SCOPE.md)
- [PCI DSS](PCI_DSS.md)
- [AI threat defense](AI_THREAT_DEFENSE.md)
- [Privacy](PRIVACY_DATA_PROTECTION.md)
- [Secure CI/CD](SECURE_CICD.md)
- [Environment governance](ENVIRONMENT_BRANCH_GOVERNANCE.md)
- [SOC 2 design review](reviews/2026-12-20-soc2.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial control-family crosswalk and reusable evidence design |
| 0.2 | 2026-12-20 | Distinguished mandatory controls and evidence from optional tooling and formal examination |
| 0.3 | 2026-12-20 | Linked individual control planning and pre-ADR requirements |
| 0.4 | 2026-12-20 | Linked owner-approved baseline across operating modes |
| 0.5 | 2026-12-20 | Recorded SOC 2 design approval; retained control and assessment obligations |
