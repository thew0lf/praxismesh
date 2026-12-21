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

## Cross-framework consolidation — author-level structural review

Reviewed GitHub checkpoint `e49a52a254d1dfc6f35b4077d5a1a799d4dc0807` on 2026-12-20. The following is an actual structural check of the repository, not an examination or a claim of normative accuracy.

| Inventory | Index rows checked | Detailed design rows | Unique verification IDs | Detailed control links |
| --- | ---: | ---: | ---: | ---: |
| PCI DSS | 250 | 280 | 280 | 810 |
| SOC 2 | 61 | 61 | 61 | 259 |
| ISO/IEC 27001 | 93 | 123 | 123 | 440 |
| Total | 404 | 464 | 464 | 1509 |

PCI includes 30 Appendix A rows beyond its main index and three historical main IDs. ISO includes 30 leaf clauses beyond its 93 Annex A index rows. The inventory counts are provisional, not counts of verified applicable obligations. All 404 index rows have matching detailed family sets; all 464 detailed identifiers match their verification identifiers. All 1509 detailed references resolve to the 17 defined control bundles. No duplicate verification ID within any framework, missing indexed detail, index/detail family mismatch or undefined detailed control reference was detected. The 10 PM-48 verification intents are additional and are not part of the 464. No tests executed.

### Shared implementation and evidence crosswalk

Counts below are distinct requirement-to-family links; a requirement may refer to several families. Package IDs retain the primary ownership of the shared designs. Reuse control implementations and evidence where scope, revision, assertion, time window and actual coverage match; do not mark all linked requirements passed from one generic test.

| Shared design | Primary package | PCI | SOC 2 | ISO | Evidence bundle | Minimum specific evidence |
| --- | --- | ---: | ---: | ---: | --- | --- |
| PM-C01-01 | RM-08 | 52 | 16 | 41 | Scope, obligation and authority records | Versioned scope and commitments, responsibility matrix, management decisions and applicable-requirement determinations |
| PM-C02-01 | RM-08 | 53 | 17 | 47 | Risk and supplier qualification | Asset-linked risk assessment, supplier evidence, training eligibility and approved treatment decisions |
| PM-C03-01 | RM-04 | 64 | 8 | 20 | Network and runner isolation | Effective boundary configuration plus allowed/denied connectivity and sandbox results |
| PM-C04-01 | RM-07 | 60 | 10 | 17 | Inventory, configuration and drift | Component/version inventory, desired/actual state, drift remediation and reproducible build configuration |
| PM-C05-01 | RM-03 | 92 | 22 | 40 | Identity and effective grants | Actual role/grant population, authentication, revocation and separation-of-duties tests |
| PM-C06-01 | RM-06 | 51 | 28 | 34 | Data lifecycle | Classification, scoped ingest/retrieval/export, deletion, holds and restoration reconciliation |
| PM-C07-01 | RM-04 | 75 | 14 | 20 | Cryptography and credentials | Qualified channel, key lifecycle, rotation and invalid-certificate/credential denial |
| PM-C08-01 | RM-09 | 46 | 7 | 13 | Threat exposure and remediation | Scanner coverage and freshness, advisory, applicable deadline, remediation and retest |
| PM-C09-01 | RM-07 | 36 | 12 | 28 | Secure change and delivery | Source revision, authorization, test and scanner evidence, artifact identity, license and promotion record |
| PM-C10-01 | RM-08 | 95 | 30 | 43 | Audit integrity and completeness | Expected event population, attributable event stream, integrity checks, gaps, retention and access |
| PM-C11-01 | RM-11 | 35 | 14 | 30 | Independent verification | Authorized scope, test plan, test execution and results, reviewer qualification, corrections and retest |
| PM-C12-01 | RM-09 | 74 | 19 | 23 | Incident and failure handling | Detection, containment, evidence custody, notification assessment, recovery and corrective action |
| PM-C13-01 | RM-09 | 18 | 10 | 17 | Recovery and continuity | Backup manifest, independent copy, measured isolated restore, deletion/revocation reconciliation |
| PM-C14-01 | RM-08 | 33 | 4 | 19 | People, device and facility safeguards | Role eligibility, scoped asset custody, provider responsibility and authorized disposition |
| PM-C15-01 | RM-05 | 18 | 21 | 18 | Processing and protected actions | Typed input, state transitions, rule decision, action-bound approval, external effect and reconciliation |
| PM-C16-01 | RM-06 | 7 | 23 | 21 | Privacy and disclosure | Processing purpose, lawful scope, applicable rights, transfer decisions and disposition |
| PM-C17-01 | RM-02 | 1 | 4 | 9 | Capacity and workload admission | Quota and budget decisions, workload benchmark, overload and measured resource constraints |
| Total links | | 810 | 259 | 440 | | |

Control-family links are not a substitute for independently testable subcontrols. Before affected ADRs, select the applicable requirement-level verification intents, decompose each needed bundle into narrower controls with stable IDs, and bind each to the actual enforcement boundary, implementation, owner, risk, cadence and pass/fail criteria. In particular, C10 event completeness is the shared treatment for SR-13; separate expected event population, actual receipt, integrity verification, access, redaction, retention and recovery. Reconcile failed and denied actions; a successful API response is not proof that all events or external effects were recorded.

### Finding-specific open dispositions

All 19 RM-08 findings retain their original IDs, severity and open status. The current drafts establish treatment directions; the remaining evidence is mandatory for closure.

| Finding | Shared designs | Draft treatment available | Unresolved closure dependency |
| --- | --- | --- | --- |
| PA-12 | PM-C01-01, PM-C02-01, PM-C06-01, PM-C10-01, PM-C11-01 | Consolidated matrices, scope and evidence contracts | Complete normative, threat/risk and control decomposition review |
| PCI-01 | PM-C01-01, PM-C03-01, PM-C05-01, PM-C06-01 | CDE-influence scoping and explicit activation boundary | Actual customer/service scope and independently reviewed segmentation/influence assessment |
| PCI-07 | PM-C01-01, PM-C02-01, PM-C07-01 | Supplier and shared responsibility contracts | Actual supplier agreements, applicable PCI evidence and responsibility assignment |
| PCI-08 | PM-C10-01, PM-C11-01, PM-C12-01 | Audit event population and integrity design | Qualify complete event coverage, retention, review and tamper/gap detection |
| PCI-10 | PM-C02-01, PM-C14-01 | Project/device and hosting responsibility boundary | Actual locations, provider evidence, media and physical risk assessment |
| PCI-11 | PM-C01-01, PM-C02-01, PM-C10-01, PM-C11-01 | Scope and assessment lifecycle design | Current source reconciliation, actual assessment path, cadence and scope change evidence |
| SOC-01 | PM-C01-01, PM-C02-01, PM-C06-01 | System boundary and description template | Actual service commitments, components, subservice treatment and description criteria |
| SOC-02 | PM-C01-01, PM-C02-01, PM-C10-01 | Proposed owners, triggers and cadence model | Named owners, approved schedule and actual responsibility assignment |
| SOC-03 | PM-C10-01, PM-C11-01 | Shared evidence population and independent verification | Actual operating period, complete population, sampling and independent results |
| SOC-06 | PM-C01-01, PM-C02-01, PM-C13-01, PM-C16-01 | Supplier and dependency assessment | Actual agreements, complementary controls, provider evidence and continuity tests |
| SOC-10 | PM-C01-01, PM-C02-01, PM-C11-01 | Versioned framework and change register | Clean criteria and description source reconciliation; track 2027 exposure draft separately |
| ISO-01 | PM-C01-01, PM-C02-01, PM-C04-01, PM-C06-01 | ISMS scope design and climate relevance | Actual organizational boundary, interested parties, obligations and approved scope |
| ISO-02 | PM-C01-01, PM-C02-01, PM-C10-01 | Leadership and governance design | Accountable human appointments, resources, policy approval and management review |
| ISO-03 | PM-C01-01, PM-C02-01, PM-C11-01 | Draft SoA inventory and risk-linked record contract | Licensed source, risk treatment, necessary additional controls and approved SoA/residual risk |
| ISO-06 | PM-C01-01, PM-C05-01, PM-C10-01 | Control responsibility and scope contract | Named control owners and actual assigned authority |
| ISO-07 | PM-C02-01, PM-C05-01, PM-C14-01 | Proportionate people and physical design | Actual eligibility and asset/facility scope, provider evidence and lawful handling |
| ISO-08 | PM-C01-01, PM-C10-01, PM-C11-01 | Audit and management review intents | Qualified independent audit, management inputs/decisions and actual follow-up |
| ISO-09 | PM-C06-01, PM-C09-01, PM-C10-01, PM-C13-01 | Document, evidence and recovery lifecycle | Qualified integrity, retention, controlled access, disposition and recovery evidence |
| ISO-10 | PM-C01-01, PM-C10-01, PM-C11-01, PM-C12-01 | Corrective action and improvement design | Actual nonconformities, root causes, corrective results and independent retest |

### Applicability and evidence record qualification

Maintain a scope record keyed by organization, project, deployment profile and revision. Confirm service commitments, data classification, CDE influence, jurisdiction, controller/processor roles, supplier responsibilities and actual hosting. For each requirement or additional necessary control record source edition, exact locator, source review state, formal applicability and rationale, baseline relevance and risk link, designated accountable human, responsibility split, relevant controls and test criteria, cadence, implementation/ADR reference, evidence classification, evidence population and review state. Unknown is not non-applicable; do not infer an exemption from the deployment tier or lack of payment storage. Record historical requirements separately from current obligations. Keep all ISO Annex A inclusion/exclusion decisions and implementation status explicitly pending until authorized SoA risk assessment. For SOC 2 separate proposed engineering targets from actual service commitments and examination scope.

For each reusable evidence record include stable ID, source revision, deployment scope, actor/service identity, time range, actual event population or sample with selection rationale, requirement/test links, artifact digest and restricted location, result, limitations, reviewer and lifecycle. Use an explicit result vocabulary (not run, missing, fail, pass) separate from approval and assessment status. A test may support multiple mapped obligations only where their assertions, actual scope and period are established; otherwise create separate verification. No evidence material containing confidential data belongs in the public repository. Do not duplicate enterprise-wide GRC or facility management; use existing qualified services and project-side evidence.

PM-48 supplies versioned rule decisions, obligation resolution and explicit unknown/conflict states. Keep approval authority and enforcement at domain boundaries. Jurisdiction packs reuse these mappings; EU/France are candidates, Australia/China and others demand-driven. Do not extend this batch into national standards research.

### Rechecked source access and exact remaining work

- BL-004: the [PCI SSC library](https://www.pcisecuritystandards.org/document_library/) currently lists v4.0.1 and its summary of changes. Both official document links were attempted on 2026-12-20 and were inaccessible via the research tool. The existing college-hosted copy and secondary index remain research aids. Next feasible task: revisit available copy for individual clauses, exact conditions, procedures and appendices B–G; record source locators and observed evidence, and reconcile to official copies when accessible. Do not claim byte identity or treat historical rows as currently enforceable.
- BL-005: AICPA's [2017 TSC with revised 2022 points of focus](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022) and [2018 Description Criteria with revised 2022 implementation guidance](https://www.aicpa-cima.com/resources/download/get-description-criteria-for-your-organizations-soc-2-r-report) both explicitly require free-account access. Obtain authorized copies through the owner or qualified reviewer; use existing red-lined reference for permissible interim checks. AICPA's [November 2026 proposed 2027 revisions](https://www.aicpa-cima.com/news/article/aicpa-proposes-update-of-soc-2-r-trust-services-criteria-to-enhance-the-relevance-usability-and-value-of-cpas-reports) remain proposals; record as framework-change monitoring, not the adopted baseline.
- BL-006: the [ISO/IEC 27001:2022 official listing](https://www.iso.org/standard/27001), [Amendment 1:2024](https://www.iso.org/standard/88435.html) and [ISO/IEC 27002:2022 guidance](https://www.iso.org/standard/75652.html) were rechecked. Full authorized text and relevant guidance remain needed, including permission for any AI-assisted use; respect publisher access and licensing terms. No purchase or use of restricted normative material authorized. Use the international standard, not country-specific adoption as the authority.
- BL-007: obtain actual scope, accountable named owners and qualified independent reviewers from the project owner when needed. Do not invent a board, staff, assessor, client or provider commitments.
- BL-008: preserve all 464 draft rows and review exact conditions, applicability, clause detail, source locators, control decomposition, evidence criteria and test plans. Prior review notes record historical source-check assertions; this structural review did not revalidate their individual page images, quotations or locators. Treat them as provisional until checked and recorded with reproducible source evidence. No row gains verified status from the structural checks.

RM-08 remains primary while feasible source/control planning work is outstanding. Next execution point: perform the available PCI source/condition reconciliation with traceable evidence, then remaining permitted SOC 2/ISO reconciliation and dependency disposition. Continue non-conflicting preparation for RM-02 only within existing architecture gates. All nine blockers and 19 findings remain open; no source access, control implementation, test execution, independent acceptance or formal compliance claim is inferred.

### PCI source and timing follow-up

Actually retrieved the 397-page college-hosted PCI DSS v4.0.1 copy and visually examined printed pages 25–26, 152, 369–379 (zero-based PDF indices 28–29, 155, 372–382). Consulted official FAQ 1593 and 1597 and publisher guidance on TRA, log-review frequency and SAQ A. [PM-40](../PCI_DSS_IMPLEMENTATION_MATRIX.md#pci-timing-assessment-method-and-lifecycle-reconciliation) records bounded source review and original design consequences. [PM-48](../RULES_ENGINE.md#obligation-timing-evidence-and-exception-contract) adds six shared timing/exception verification intents. No full per-row, publisher-copy, scope or implementation verification claimed. All 19 findings and nine blockers remain open.

### High-impact PCI source review

Visually inspected thirteen pages of the college-hosted June 2024 edition: printed 148, 199–201, 247, 250, 266, 268–270, 305, 307 and 321. Refined eleven individual requirement designs with procedure references, narrower locators and specific evidence criteria. See [PM-40](../PCI_DSS_IMPLEMENTATION_MATRIX.md#high-impact-pci-source-review--evidence-and-scope). This is a bounded source review, not full normative or operational verification. All nine blockers and 19 RM-08 findings remain open.

### SOC 2 description preparation and source-access follow-up

Directly opened the AICPA public landing pages for the clean 2017 TSC (2022 revised points of focus) and 2018 Description Criteria (2022 revised guidance); both displayed free-account access. Did not download the underlying PDFs. Directly read the October 28 and November 17, 2026 publisher announcements for the proposed 2027 updates. PM-41 records the exact public links, corrected dates and nine original system-description work items, not a normative DC mapping. PM-48 records a preliminary rules-engine candidate comparison with original project test scenarios, not implementation or benchmark evidence. Owner review queue records material dependencies separately from routine authorized work. All existing findings and blockers remain open.

### 2026-12-21 — primary control decomposition

PM-45 rev 0.7 contains twenty proposed narrower controls and corresponding verification intents for PM-C01, PM-C02, PM-C10 and PM-C14. Checked all 98 initial crosswalk links against the existing 464 framework detail rows and their parent controls. No existing framework ID changed; no normative scope, executed test or independent acceptance claimed. Actual source observations: college-hosted PCI DSS v4.0.1 cover and printed pages 9–10 visually inspected; official PDF link inaccessible; both AICPA clean criteria landing pages show free-account access; ISO official edition page shows edition 3 and one amendment. The limited review does not reproduce prior individual-source checks. Scope and evidence completeness contracts refine SR-13. All 19 findings and nine blockers remain open.

### 2026-12-21 — continued control decomposition

Owner approved the detailed design direction and authorized continuing. PM-45 rev 0.8 adds 22 proposed narrower controls for PM-C03/05/07/15/17 and 132 checked parent-compatible links to existing framework verification rows. The 464 original framework IDs remain unchanged. No new normative source review, actual technology selection or executed controls claimed. All 19 RM-08 findings and nine blockers remain open; continue remaining eight control families.

### 2026-12-21 — complete initial shared-family decomposition

Owner approved continuation and requested checks. PM-45 rev 0.9 adds 32 proposed narrower designs for the eight remaining families, with 158 structurally validated links. Total 74 narrower controls across all 17 families and 388 representative links. All 464 original framework IDs retained. Source, scope, remaining per-row decomposition and independent review open. No operational tests executed. Static audit follows.
