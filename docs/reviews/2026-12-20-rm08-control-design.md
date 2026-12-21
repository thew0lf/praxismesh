# RM-08 — Unified Compliance Control Design

| Field | Value |
| --- | --- |
| Review ID | PM-REV-018 |
| Date | 2026-12-20 |
| Baseline | `dd07e906b7ae732aa2bfa8482293f5e9aa7a425e` |
| Reviewer | AI-assisted documentation author; not independent |
| Status | Initial control implementation design recorded; authoritative mapping, scope, owners, independent verification outstanding |

## Executed treatment

Created [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md), including 17 project control bundles and 17 stable verification intents, project/provider responsibilities, scope profiles, proposed internal cadences, acceptance outcomes and evidence lifecycle. All 19 RM-08 findings and SR-13 now trace to specific initial designs. The PCI SSC, AICPA and ISO public source pages were checked; direct PCI standard PDF retrieval failed, AICPA full text requires account access, and full licensed ISO text is not available. No individual normative row was verified. Prior provisional matrix IDs and control mappings remain subject to authoritative reconciliation; do not treat counts as completeness. No tests executed, named roles accepted, or controls independently verified.

| Finding | Initial control designs | Remaining disposition |
| --- | --- | --- |
| PA-12 | PM-C01-01, PM-C02-01, PM-C06-01, PM-C10-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| PCI-01 | PM-C01-01, PM-C03-01, PM-C06-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| PCI-07 | PM-C01-01, PM-C02-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| PCI-08 | PM-C10-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| PCI-10 | PM-C14-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| PCI-11 | PM-C01-01, PM-C02-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| SOC-01 | PM-C01-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| SOC-02 | PM-C01-01, PM-C02-01, PM-C10-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| SOC-03 | PM-C10-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| SOC-06 | PM-C02-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| SOC-10 | PM-C01-01, PM-C02-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| ISO-01 | PM-C01-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| ISO-02 | PM-C01-01, PM-C02-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| ISO-03 | PM-C01-01, PM-C02-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| ISO-06 | PM-C01-01, PM-C02-01, PM-C10-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| ISO-07 | PM-C14-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| ISO-08 | PM-C02-01, PM-C10-01, PM-C11-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| ISO-09 | PM-C06-01, PM-C10-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| ISO-10 | PM-C02-01, PM-C12-01 | Open — treatment/verification; resolve authoritative mapping, scope and test evidence as applicable |
| SR-13 | PM-C10-01, PM-V10-01 | Open; verify audit integrity, access and expected-event completeness |

## Source acquisition follow-up

2026-12-20: the publisher's direct PDF endpoint still failed, but a [397-page copy of PCI SSC v4.0.1, June 2024](https://www.middlebury.edu/sites/default/files/2025-01/PCI-DSS-v4_0_1.pdf) hosted by Middlebury College was retrieved and its cover checked. Begin individual reconciliation from this copy, with publisher edition cross-check; no requirement mapping is yet complete. SOC 2 and ISO sources remain outstanding. See [PM-46](../REMEDIATION_BLOCKERS.md).

## Requirement 1 reconciliation follow-up

Reviewed the 19 Requirement 1 IDs against the PCI SSC source copy (printed pages 40–60), recorded individual project designs, separate baseline and formal applicability, proposed roles and verification intents in [PM-40](../PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-1-source-reconciliation). No tests run; scope and independent review remain pending. The AICPA 2022 red-lined TSC is readable; the clean official download requires free-account access. Continue PCI Requirement 2 and remaining source work under PM-46.

## Requirement 2 reconciliation follow-up

Reviewed the 11 Requirement 2 IDs against the source copy, printed pages 62–73. [PM-40](../PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-2-source-reconciliation) now records the proposed project-specific hardening and verification designs, including protected co-location and PM-47 scanner coverage. Cumulative 30 IDs source reviewed; independent review, actual scope and test execution pending. Resume at Requirement 3.

## Requirements 3–4 reconciliation follow-up

Reviewed 29 Requirement 3 and 6 Requirement 4 IDs against the PCI SSC copy and source excerpts (printed pages 75–109 and 111–118); representative pages 75 and 112 visually checked. PM-40 records separate applicability and baseline relevance, control mappings, proposed roles and stable verification intents. Cumulative 65 source-reviewed IDs. Payment processing/storage remains excluded from the basic scope; no formal exemption approved. Full source conditions/testing-procedure reconciliation, actual owners, deployment evidence and independent acceptance remain pending. Resume at Requirement 5.

### Requirement 5 follow-up

Reviewed 13 IDs in the college-hosted PCI SSC copy (printed pages 119–133; representative pages 121, 122, 128 and 132 visually checked). PM-40 records project-specific controls, proposed roles, source page references, conditional baseline applicability and 13 verification intents. Cumulative 78 IDs. Structural checks confirmed unique IDs and matching test IDs; no operational tests executed. Full source, formal scope, owners and independent acceptance remain pending. Resume at Requirement 6.

### Requirement 6 follow-up

Reviewed 19 source IDs (18 current and superseded 6.4.1) against printed pages 135–160; representative pages 137, 141, 146, 150, 152–154 visualized. PM-40 records project-specific mappings, proposed roles and unique verification intents. Cumulative 97 IDs including the historical row. No technical tests executed; source completeness, scope, ownership and independent review pending. Resume Requirement 7.

### Requirement 7 follow-up

Reviewed 12 Requirement 7 source IDs against printed pages 162–173; representative pages 162, 167, 168, 170 and 171 visually checked. PM-40 records scoped authorization, human and workload review cadences, proposed roles and unique verification intents. Cumulative 109 IDs including historical 6.4.1. No runtime verification or independent acceptance; actual applicability and named owners remain open. Resume Requirement 8.

## Blocking dependencies

Obtain authorized source texts (PCI v4.0.1 incl. appendices, AICPA TSC and description criteria, ISO/IEC 27001:2022+Amd1 and licensed control guidance). Reconcile every exact ID and condition, refine control decomposition, record separate formal applicability and baseline relevance, scope and owner; complete tests and evidence planning before affected ADR acceptance. Actual supplier assurance and runtime evidence require selected deployments. Do not declare RM-08 resolved or approve affected ADRs yet. Keep RM-08 active and exhaust feasible reconciliation before switching packages. No new dependencies, paid services or formal attestation approved.

[Remediation plan](../REMEDIATION_PLAN.md) · [Findings](../FINDINGS_REGISTER.md) · [Shared controls](../CONTROL_REGISTER.md).

### Requirement 8 follow-up

Reconciled 29 IDs in the PCI SSC copy (printed pages 176–209; selected excerpts and visual checks at 190, 200 and 206). PM-40 records project-specific identity lifecycle, credential handling, MFA, workload accounts, proposed roles and test intents. 138 cumulative IDs, including historical 6.4.1 and 8.3.10. Structural verification only; no runtime tests, formal applicability decisions, named owners or independent acceptance. Resume Requirement 9.

### Requirement 9 follow-up

Reconciled 27 provisional IDs against selected PCI SSC copy excerpts (printed pages 211–235; visual checks at 214, 221 and 230). PM-40 records physical access, visitor, custody, disposal, backup and conditional payment-terminal controls, proposed roles and verification intents. 165 cumulative IDs including two historical rows. Formal applicability, named ownership, full procedure reconciliation, observed controls and independent acceptance remain pending. Resume Requirement 10.

### Requirement 10 follow-up

Reconciled 27 IDs using selected PCI SSC copy excerpts (printed pages 237–258; visual checks at 237, 247 and 257). PM-40 records audit-source coverage, event attribution, integrity, review cadence, scoped retention, clock synchronization and critical-control failure response. 192 cumulative IDs including historical 6.4.1, 8.3.10 and 10.7.1. Formal applicability, named ownership, full procedure reconciliation, actual control tests and independent acceptance remain pending. Resume Requirement 11.

### Requirement 11 follow-up

Added 21 draft mappings against the existing index and selected PCI SSC source excerpts (printed pages 261–289; visual checks at 267, 281 and 287). PM-40 separates authenticated internal scanning, ASV evidence, change-triggered scans, independent testing, network/file integrity monitoring and conditional browser-side payment-page monitoring. 213 cumulative IDs including three historical rows. Full page-by-page reconciliation, formal applicability, named owners, executed tests and independent acceptance remain pending. Resume Requirement 12.

### Requirement 12 follow-up

Added 37 draft mappings against the existing index and selected PCI SSC source excerpts (printed pages 292–333; visual checks at 296, 299 and 306). PM-40 records governance, risk-derived cadence, cryptographic and technology lifecycle, provider responsibilities, security awareness and incident response. 250 cumulative main-requirement IDs including three historical rows. Section-level source locators are provisional; full source, formal applicability, named owners, executed tests and independent acceptance remain pending. Resume Appendix A.

### Appendix A1/A2 follow-up

Examined ten source IDs and conditions from printed pages 335–345; visual checks at 336 and 344. Drafted tenant/provider boundary, isolated data and resources, independent separation testing, scoped audit/incident support and conditional legacy terminal protocols. 250 main IDs plus 10 appendix IDs (260 total). A3 individual mapping next. No formal scope approval, named owners, executed tests or independent acceptance.

### Appendix A3 follow-up

Added 20 draft mappings using PCI SSC copy excerpts, printed pages 346–368, with visual checks at 348 and 364. Recorded designation condition and initial B–G disposition. 250 main IDs plus 30 Appendix A IDs (280 total, including three historical main rows). Full PCI identifier, condition, procedure and scope reconciliation is next; no assessment or independent acceptance claimed.

### PCI identifier consistency and selected source follow-up

Verified 250 main IDs match a separate non-authoritative machine-readable index, 280 distinct detailed IDs match their verification IDs, and all detailed control references resolve to PM-45. Revisited selected original-source provisions and corrected seven designs; printed page and PDF index distinction confirmed on A3.2.6. No authoritative completeness or independent acceptance claim. Full source/condition/procedure and applicability work remains tracked. SOC 2 criterion drafting is the next feasible mapping task.

### SOC 2 CC1–CC5 follow-up

Drafted 17 common criterion-specific controls, proposed responsibilities, cadences and planned tests from the AICPA 2017 TSC with revised 2022 points of focus, red-lined reference, printed pages 15–34. No actual examination scope or named owner asserted. Clean edition, full guidance relevance, Description Criteria, service commitments, subservice treatment and independent acceptance remain open. Resume CC6–CC9. Preserve all PCI reconciliation obligations.

### SOC 2 CC6–CC9 follow-up

Added 16 project-specific draft controls, proposed accountable roles, cadences and verification intents against AICPA red-lined reference pages 35–50; inspected criterion statements and representative screenshots at printed pages 35 and 46. All 33 common criterion designs now drafted (of 61 provisional criteria). Remaining category criteria, clean source, full guidance relevance, system description, actual commitments, formal scope and independent acceptance remain open. No operational testing claimed.

### SOC 2 additional category follow-up

Added 28 draft criteria designs, proposed responsibilities, cadences and verification intents across availability, processing integrity, confidentiality and privacy. Selected AICPA red-lined source excerpts at printed pages 51–69 and visual checks at 58 and 66 support the design; full clean-edition source/index and guidance reconciliation remains open. All 61 provisional criterion IDs are mapped. No engagement category selection, actual commitments, operational testing or independent acceptance claimed. Next feasible task: ISO/IEC 27001 draft mapping.

### ISO/IEC 27001 ISMS clause follow-up

Drafted 30 leaf-clause design and verification intents across clauses 4–10. Checked authorized BSI/SIST previews, including SIST printed page 5 and ISO/IAF amendment guidance; full licensed text for clauses 7–10 and complete lettered requirement reconciliation remain outstanding. Annex A organizational controls next. No formal scope, risk acceptance, audit, implementation evidence or certification asserted. All PCI and SOC 2 dependencies remain tracked.

### ISO Annex A organizational control follow-up

Drafted 37 A.5 designs, proposed roles, cadences and verification intents (67 cumulative ISO designs). Publicly indexed BIS adoption extracted text and Citation ISO index corroborate the control inventory. PDF page-image retrieval failed; full licensed-source and relevant ISO 27002 guidance qualification, formal SoA risk rationale, actual scope and implementation state, named ownership and independent acceptance remain pending. A.6/A.7 next. No finding closed.

### ISO Annex A people and physical control follow-up

Drafted 22 A.6/A.7 designs, responsibilities, cadences and verification intents (89 ISO total). Checked international ISO edition listing and public 93-control index; no full licensed text or audit evidence claimed. Proportionate local and hosted responsibilities, personnel privacy and rules-engine integration recorded. No new HR/facility software or country-specific standards authorized. A.8 next; full normative, scope, SoA and acceptance dependencies remain open.

### ISO Annex A technological control follow-up

Drafted 34 A.8 designs, responsibilities, cadences and verification intents (123 ISO total, 464 combined). Cross-checked all 34 IDs/topics against Citation ISO public index and official international edition listing. No licensed-text verification or operational test asserted. Shared rules engine, deterministic scanner and secure communications integrated in relevant designs. Formal risk linkage, SoA, scope, evidence and independent acceptance remain open. Next: RM-08 cross-framework consolidation and remaining feasible reconciliation. No finding closed.
