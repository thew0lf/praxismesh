# Remediation Blocker Register

| Document control | Value |
| --- | --- |
| Identifier | PM-46 |
| Revision | 0.71 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Active |

## Rules

Keep the current package active until all feasible corrective work is performed and each remaining dependency has a specific resolution plan. An actual external dependency is not an approval to skip unfinished work. Never declare completion from an author's review. Revisit each record at its trigger and before its blocking gate. GGCLTMGT retains decision authority; proposed responsible roles below are not accepted named assignments. Record named assignments when confirmed. Continue independent, non-conflicting work only where it advances the current package or resolves a dependency; do not switch the primary remediation package while feasible current-package work remains. Do not purchase standards or represent unauthorised access as approved.

| Blocker | Package | Status and evidence | Proposed responsible role | Resolution / acceptance | Revisit trigger and blocking gate |
| --- | --- | --- | --- | --- | --- |
| BL-001 | RM-01 / TW-14 | Open: rendered Mermaid, light/dark and accessibility evidence absent | Documentation / assurance | Render diagrams and site with supported tooling, verify actual output and accessibility, record versions and results | Before final architecture acceptance; retest after relevant documentation changes |
| BL-002 | RM-01 / TW-01–14 | Open: no independent reviewer | Project owner / independent reviewer | Assign qualified reviewer distinct from author; record scope, evidence, corrections and explicit acceptance | Before final architecture acceptance |
| BL-003 | RM-01 / TW-14 | Open: planned PDF portfolio | Documentation / publication | Generate versioned documents, visually review every page, link artifacts to source revision | Phase 9 publication gate, earlier if needed for independent review |
| BL-004 | RM-08 / PCI source access | Access obstacle reduced: council's direct PDF endpoint fails, but [readable college-hosted PCI SSC v4.0.1 June 2024 copy](https://www.middlebury.edu/sites/default/files/2025-01/PCI-DSS-v4_0_1.pdf) has 397 pages, with cover and edition confirmed; Requirements 1–12 draft-mapped with selected source review and 250 IDs (including historical 6.4.1, 8.3.10 and 10.7.1) mapped in PM-40; not byte-compared with publisher copy | Security / assurance | Reconcile copy with publisher edition and official change notices; record requirement IDs, conditions, page references and verification procedures; independently check completeness | Now, RM-08 before affected ADR approval |
| BL-005 | RM-08 / SOC 2 source access | Partial access: official AICPA clean download requires free account; [78-page 2022 red-lined AICPA TSC](https://assets.ctfassets.net/rb9cdnjh59cm/2sK6Ih6dzy6t7aU6RQvoeD/d97a2a14609e74a1af1ce9ab0b142b69/92317096_trust_services_criteria_red-lined_version.pdf) readable; clean edition and description criteria still needed | Compliance / assurance | Locate authorized accessible copies; if access requires account, identify specific access requirement; reconcile all criteria, scope and evidence | Now, RM-08 before affected ADR approval |
| BL-006 | RM-08 / ISO source access | Open: ISO and IEC official edition pages confirmed; full normative text not reviewed | Compliance / assurance | Check authorized institutional access and licensed source options; request only necessary access from owner if unavoidable; reconcile clauses and Annex A/SoA | Now, RM-08 before affected ADR approval |
| BL-007 | RM-08 / named control ownership | Open: roles proposed, individuals unconfirmed | Project owner | Establish actual scope, named accountable owners, responsibility and independent reviewer assignments | RM-08, before affected ADR approval |
| BL-008 | RM-08 / individual mapping | In progress: 464 provisional designs, 17 parent bundles, 103 subcontrols and 1,092 valid narrower links; every row has at least one narrower link; 500 of 1,509 parent pairs remain unlinked (37 PM-C05, 35 PM-C03, 19 PM-C15, 51 PM-C06, 25 PM-C09, 57 PM-C02, 27 PM-C11, 15 PM-C16, 23 PM-C01, 14 PM-C13, 13 PM-C14, 40 PM-C04, 57 PM-C07, 27 PM-C08, 59 PM-C12 and 1 PM-C17 pairs unresolved with recorded reasons); links are draft and independently unreviewed; [exact worklist](reviews/2026-12-21-static-control-audit.md) | Compliance / engineering | Complete source and condition reconciliation, semantic subcontrol links, formal applicability and baseline relevance, risk, specific tests, cadence, actual evidence and independent review | Now, before affected ADR approval |
| BL-009 | RM-07 / product release readiness | Open: public repository main unprotected; no rulesets; required managed publication and independent checks not demonstrated | Release / security / project owner | Configure and qualify authorized publication path and host protection, scan outgoing changes independently, obtain required review; no bypass | Before product launch / protected release acceptance; architecture documentation and ongoing engineering work may proceed |

## Update history

2026-12-20: established individual blockers and gates. Researched alternative PCI source; no normative mapping claimed complete. RM-08 remains active.

2026-12-20 follow-up: PCI Requirement 1 mapped in PM-40; continue Requirements 2–12 and Appendix A. AICPA red-lined source acquired for research; clean text and description criteria still unresolved. No blocker closed.

2026-12-20 follow-up: Requirement 2 (11 IDs) source reviewed and mapped; cumulative 30 IDs, all verification intents unexecuted. Resume at Requirement 3. No blocker closed.

2026-12-20 follow-up: Requirements 3 and 4 mapped (29 and 6 IDs); cumulative 65. Source excerpts reviewed, representative pages visualized; full applicability/procedure reconciliation and independent review remain open. Resume at Requirement 5. No blocker closed.

2026-12-20 follow-up: Requirement 5 mapped (13 IDs); cumulative 78. Runtime malware protection and anti-phishing remain distinct from code scanning. Scope, source completeness, implementation and independent review remain open. Resume at Requirement 6. No blocker closed.

2026-12-20 follow-up: Requirement 6 mapped (19 source IDs including superseded 6.4.1); cumulative 97. Resume Requirement 7. Record BL-009 separately; no prior blocker closed.

2026-12-20 follow-up: Requirement 7 mapped (12 IDs); cumulative 109 including historical 6.4.1. BL-009 remains open; owner clarified that product launch controls do not block current architecture documentation. Resume Requirement 8. No blocker closed.

2026-12-20 follow-up: Owner directed continued GitHub publication and clarified that BL-009 is a product launch/release-readiness dependency, not a gate on current architecture documentation or work toward implementation. Preserve sensitive-data restrictions and existing architecture/technical acceptance gates. Required repository protections, independent publication verification and technical enforcement remain outstanding; no control is represented as implemented and no blocker is closed.

2026-12-20 follow-up: Requirement 8 reconciled (29 IDs; 138 cumulative including two historical IDs). Resume Requirement 9. BL-009 gates product launch/release readiness, not architecture documentation. No blocker closed.

2026-12-20 follow-up: Requirement 9 reconciled (27 IDs; 165 cumulative including two historical IDs). Resume Requirement 10. No blocker closed; BL-009 remains a launch-readiness dependency.

2026-12-20 follow-up: Requirement 10 reconciled (27 IDs; 192 cumulative including three historical IDs). Resume Requirement 11. All nine blockers retained; BL-009 remains a launch-readiness dependency.

2026-12-20 follow-up: Requirement 11 draft mapping added (21 IDs; 213 cumulative including three historical IDs). Selected source excerpts checked; full source and applicability reconciliation remain open. Resume Requirement 12. All nine blockers retained; BL-009 remains a launch-readiness dependency.

2026-12-20 follow-up: Requirement 12 draft mapping added (37 IDs; 250 cumulative including three historical IDs). Selected source excerpts checked; full reconciliation remains open. Resume Appendix A. All nine blockers retained; BL-009 remains a launch-readiness dependency.

2026-12-20 follow-up: A1/A2 mapped (10 additional IDs; 260 cumulative including three historical main IDs). A3 remains next. No blocker closed.

2026-12-20 follow-up: A3 mapped (20 additional IDs; 280 cumulative). Initial B–G disposition recorded. Complete PCI source/index and applicability reconciliation next. No blocker closed.

2026-12-20 follow-up: 250 main IDs exactly match a separate non-authoritative index; all 280 detailed IDs/test IDs and control references passed structural checks; seven selected designs refined. Publisher-copy identity, full per-row requirements, locators and procedure review, remaining appendix details, formal scope and owners remain open under BL-004/007/008. Proceed with feasible SOC 2 drafting while retaining PCI reconciliation as an explicit acceptance dependency. No blocker closed.

2026-12-20 follow-up: SOC 2 CC1–CC5 draft-mapped (17 of 61 provisional criteria). Red-lined AICPA source supports selected heading and guidance checks; clean edition, full point-of-focus assessment, Description Criteria, named roles, service commitments, engagement scope and independent acceptance remain outstanding. Continue CC6–CC9. PCI obligations remain open. No blocker closed.

2026-12-20 follow-up: SOC 2 CC6–CC9 adds 16 draft mappings (33 of 61 provisional criteria). Reviewed all 16 criterion statements and selected guidance in AICPA red-lined source; clean edition and full guidance applicability, Description Criteria, scope, ownership and independent acceptance remain open. Continue additional category criteria. PCI reconciliation obligations remain open. No blocker closed.

2026-12-20 follow-up: SOC 2 additional category draft mappings added (28; 61 cumulative). Clean source, complete source and guidance reconciliation, Description Criteria, category selection, actual scope and commitments, named owners and independent acceptance remain open. ISO/IEC 27001 draft mapping is next feasible work; do not close PCI or SOC 2 dependencies. No blocker closed.

2026-12-20 follow-up: ISO/IEC 27001 authorized BSI/SIST previews and ISO/IAF amendment guidance located; 30 ISMS leaf-clause designs drafted. Full licensed ISO text, clause-level detail including lettered requirements, Annex A control mapping and SoA rationale, actual scope and named owners remain outstanding. Continue Annex A organizational controls. All nine blockers remain open.

2026-12-20 follow-up: 37 ISO organizational control designs drafted (67 ISO total). Publicly indexed BIS adoption text and secondary control index located; PDF visual retrieval failed. Full licensed-source qualification, all requirements and ISO 27002 guidance review, actual scope, SoA risk rationale, named ownership and independent acceptance remain open. Resume A.6 and A.7. No blocker closed.

2026-12-20 follow-up: 22 ISO people and physical control designs drafted (89 ISO total). International edition listing and public reference index checked; full licensed normative text, ISO 27002 guidance, actual scope, SoA risk justification, named ownership and independent acceptance remain open. Resume A.8. No blocker closed.

2026-12-20 follow-up: 34 ISO A.8 drafts added; all 93 Annex A references and 30 leaf clauses now draft-mapped (123 ISO; 464 combined). Public index and official edition checked; full licensed text and relevant guidance remain outstanding. Formal scope, risk linkage, SoA rationale, named ownership, evidence and independent acceptance remain open. Next: consolidate RM-08 cross-framework checks and remaining dependencies. No blocker closed.

2026-12-20 follow-up: cross-framework structural review complete for this checkpoint; all 19 RM-08 findings remain open. PCI official standard and summary links inaccessible via research tool; AICPA clean TSC and Description Criteria require free account; ISO full licensed text/permission remains outstanding. See [reconciliation and resolution plan](reviews/2026-12-20-rm08-control-design.md#cross-framework-consolidation--author-level-structural-review). Next: available PCI source/condition checks. No blocker closed.

2026-12-20 follow-up: actual visual source checks on PCI printed pages 25–26, 152, 369–379 and official FAQ 1593/1597/1304 plus SAQ A and TRA guidance. PM-40 records bounded verified locators and design implications. Full individual source and procedure reconciliation and publisher-copy identity remain open. No blocker closed.

2026-12-20 follow-up: 11 selected high-impact PCI rows refined after visually examining 13 pages, documented in PM-40. Source edition identity and remaining per-row source/conditions/procedures, actual applicability and independent acceptance remain pending. No blocker closed.

2026-12-20 follow-up: directly rechecked AICPA clean TSC and Description Criteria publisher access pages; both require free account access. The actual PDFs were not retrieved. PM-41 adds nine original system-description work items and corrects TSC proposal announcement date to October 28, 2026, with Description Criteria proposal November 17, 2026. These proposals remain unadopted. All source, scope, ownership and acceptance dependencies remain open. No blocker closed.

2026-12-21: PCI college-hosted June 2024 PDF cover and printed pages 9–10 (zero-based 0,12,13) visually checked; publisher PDF inaccessible. AICPA clean criteria landing pages rechecked and free-account access confirmed; ISO official listing shows edition 3 and one amendment, with purchase option; full text not obtained. Prior historical source review assertions are not independently revalidated by this pass beyond these specific observations. PM-45 adds 20 draft subcontrols and 98 initial parent-compatible links. BL-004–008 remain open. Owner reviewed queue, no external access or final acceptance supplied. No blocker closed.

2026-12-21 follow-up: owner approved the detailed design direction and authorized continuing. 22 additional narrower control designs and 132 structurally checked links added in PM-45. No new normative source inspection, actual owner assignment, final scope decision or independent acceptance in this batch; BL-004–008 remain open. No blocker closed.

2026-12-21: all 17 families initially decomposed, with 74 proposed subcontrols and 388 initial checked links. Full requirement-level mapping, normative sources, actual scope, owners and independent acceptance remain open. No new source inspection or operational tests claimed; no blocker closed.

2026-12-21 static audit: structural checks passed; full mapping coverage remains incomplete as recorded under BL-008. BL-001 rendered/accessibility verification, BL-004–006 source access, BL-007 assignments, BL-002 independent review, and BL-009 launch protection remain open. The main branch is reported unprotected; current ruleset endpoint was not accessible in this check. No blocker closed.

2026-12-21 follow-up: reviewed draft requirement assertions against existing narrower controls for all previously unlinked SOC 2 and ISO rows and seven PCI audit-event rows. Added 87 targeted links. Revalidated all 475 unique links against the 464 existing verification rows and their parent families. Coverage: 304/464 rows, 423/1509 parent pairs; 160 rows and 1086 parent pairs remain. These are draft semantic mappings and structural checks, not source or runtime verification. Historical source inspection statements have not been independently reproduced; treat them as provisional, including national adoption references. International ISO/IEC remains the baseline. No new source access, independent acceptance or runtime tests claimed. All nine blockers remain open.

2026-12-21 follow-up: assigned initial narrower-control links for all 160 previously unlinked PCI draft rows based on their existing design assertions. Added 161 links. All 464 framework rows now have at least one narrower-control link; 636 unique links cover 584/1509 parent-family pairs, leaving 925 parent pairs without narrower coverage. Historical and conditional PCI rows retain their original disposition; a crosswalk link neither activates a historical requirement nor authorizes an excluded feature. All link identifiers and parent compatibility were revalidated. This is an initial draft crosswalk, not a complete semantic or normative validation, implemented control, or executed test. Remaining pairs require actual design review and source/scope reconciliation; do not mechanically generate links simply to eliminate gaps. All nine blockers remain open.

2026-12-22, proposed and unreviewed: PM-C05 identity pair reconciliation added 61 links and three subcontrols (PM-C05-07 to PM-C05-09); 37 PM-C05 pairs remain unresolved with reasons. BL-008 counts updated from structural validation with zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-22, proposed and unreviewed: PM-C03 network and execution boundary pair reconciliation added 20 links and two subcontrols (PM-C03-06 and PM-C03-07); 35 PM-C03 pairs remain unresolved with reasons. BL-008 counts updated from structural validation with zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-22, proposed and unreviewed: PM-C15 governed workflow pair reconciliation added 16 links and two subcontrols (PM-C15-07 and PM-C15-08); 19 PM-C15 pairs remain unresolved with reasons. BL-008 counts updated from structural validation with zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-22, proposed and unreviewed: PM-C06 data protection and lifecycle pair reconciliation added 35 links and three subcontrols (PM-C06-06 to PM-C06-08); 51 PM-C06 pairs remain unresolved with reasons. BL-008 counts updated from structural validation with zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-22, proposed and unreviewed: PM-C09 software change and release pair reconciliation added 25 links and two subcontrols (PM-C09-06 and PM-C09-07); 25 PM-C09 pairs remain unresolved with reasons. BL-008 counts updated from structural validation with zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-22, proposed and unreviewed: PM-C02 risk, supplier and competence pair reconciliation added 11 links and one subcontrol (PM-C02-07); 57 PM-C02 pairs remain unresolved with reasons. BL-008 counts updated from structural validation with zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-22, proposed and unreviewed: PM-C11 assurance and testing pair reconciliation added 32 links and one subcontrol (PM-C11-06); 27 PM-C11 pairs remain unresolved with reasons. BL-008 counts updated from structural validation with zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-22, proposed and unreviewed: PM-C16 privacy and personal data pair reconciliation added 7 links and one subcontrol (PM-C16-06); 15 PM-C16 pairs remain unresolved with reasons. BL-008 counts updated from structural validation with zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-22, proposed and unreviewed: PM-C01 scope, governance and accountability pair reconciliation added 11 links and one subcontrol (PM-C01-07); 23 PM-C01 pairs remain unresolved with reasons. BL-008 counts updated from structural validation with zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-22, proposed and unreviewed: PM-C13 backup and recovery pair reconciliation added 14 links and one subcontrol (PM-C13-06); 14 PM-C13 pairs remain unresolved with reasons. BL-008 counts updated from structural validation with zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-23, proposed and unreviewed: PM-C14 physical, device and media pair reconciliation added 17 links and two subcontrols (PM-C14-06 and PM-C14-07); 15 PM-C14 pairs remain unresolved with reasons. BL-008 counts updated from structural validation with zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-23, proposed and unreviewed: PM-C04 configuration and component inventory pair reconciliation added 13 links and one subcontrol (PM-C04-06); 39 PM-C04 pairs remain unresolved with reasons. BL-008 counts updated from structural validation with zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-23, proposed and unreviewed: PM-C07 cryptography and key lifecycle pair reconciliation added 17 links and three subcontrols (PM-C07-06 to PM-C07-08); 57 PM-C07 pairs remain unresolved with reasons. BL-008 counts updated from structural validation with zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-23, proposed and unreviewed: PM-C08 threat exposure and malware pair reconciliation added 13 links and two subcontrols (PM-C08-06 and PM-C08-07); 27 PM-C08 pairs remain unresolved with reasons. BL-008 counts updated from structural validation with zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-23, proposed and unreviewed: PM-C12 incident detection and response pair reconciliation added 28 links and three subcontrols (PM-C12-06 to PM-C12-08); 59 PM-C12 pairs remain unresolved with reasons. BL-008 counts updated from structural validation with zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C17 resource and capacity pair reconciliation added no links and no subcontrols. The single PM-C17 pair (ISO 5.1) remains unresolved with a reason. Structural validation reports zero errors and unchanged BL-008 counts. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C05 review corrections tightened five identity verification pass conditions, marked PCI 6.2.3.1 as a partial link and kept PCI 3.7.6 unresolved. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts, with 37 PM-C05 pairs still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C03 review corrections tightened the PM-C03-07 contract and PM-V03-07 with detection content currency and covert outbound channel cases, and confirmed PCI 6.2.4, 7.2.1, 7.3.3 and 10.6.2 remain unresolved for PM-C03. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts, with 35 PM-C03 pairs still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C15 correction pass found both recorded requests already satisfied by the first pass and no requested change to a PM-C15 subcontrol, link, assertion or test. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts, with 19 PM-C15 pairs still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C06 correction pass found both recorded requests already satisfied (pair reconciliation by the first pass; retention and hold ownership by PM-C06-04 and PM-C13-06) and no requested change to a PM-C06 subcontrol, link, assertion or test. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts, with 51 PM-C06 pairs still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C09 review corrections tightened the PM-C09-02 and PM-C09-06 contracts and the PM-V09-02 and PM-V09-06 pass conditions, marked PCI 2.2.1, 6.3.3 and the earlier PCI 6.2.3 link as partial, and confirmed PCI 11.4.2, 11.4.3 and SOC CC5.2 remain unresolved for PM-C09. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts, with 25 PM-C09 pairs still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C02 review corrections tightened the PM-C02-05 and PM-C02-07 contracts and the PM-V02-05 and PM-V02-07 pass conditions with provider evidence scoped to each relied-on location, overdue location review and a prohibited protocol that a migration plan or risk acceptance cannot keep in use. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts, with 57 PM-C02 pairs still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C11 review corrections tightened the PM-C11-03 and PM-C11-05 contracts and the PM-V11-03 and PM-V11-05 pass conditions with assignment-time qualification and independence rejection, an independent check of seeded-defect review evidence and separate closure of recovery deficiencies and security findings. The PCI 11.1.2 link to PM-C11-03 is marked partial, and questionable PM-C11-01 parent references are tracked for explicit reconciliation, not removed. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts, with 27 PM-C11 pairs still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C16 review corrections tightened the PM-C16-06 contract and the PM-V16-06 pass condition with rejection of retention longer than the recorded legal maximum and hold-aware disposal, and confirmed SOC 2 CC7.4 and ISO A.8.33 remain unresolved for PM-C16. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts, with 15 PM-C16 pairs still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C01 review corrections tightened the PM-C01-07 contract and the PM-V01-07 pass condition with an explicit disposition for every context item and a recorded justification with alternative evaluation for any objective that cannot practicably be measured. The ISO A.5.36 link to PM-C01-06 is marked partial, limited to corrective closure, and periodic adherence sampling is kept as an explicit gap outside the remaining-pair count. ISO A.8.27 stays unresolved for PM-C01. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts, with 23 PM-C01 pairs still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C13 review corrections tightened the PM-C13-06 contract and the PM-V13-06 pass condition with decrypt-only key retirement that cannot encrypt a new backup copy, destruction released only after disposition of the last dependent copy, and explicit failure domain independence including identity and key dependencies, where a missing independent copy is an open recovery deficiency. PM-V13-02 gained a PM-C07-04 integration fixture, and PM-C13-05 now closes a recovery deficiency only after a passing restore retest. The SOC 2 CC7.4 and ISO A.5.23 links are marked partial, with their uncovered elements recorded outside the remaining-pair count; PCI 3.5.1.2 and 6.5.1 stay unresolved for PM-C13. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts, with 14 PM-C13 pairs still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C14 review corrections tightened the PM-C14-02, PM-C14-06 and PM-C14-07 contracts and the PM-V14-02, PM-V14-06 and PM-V14-07 pass conditions with provider evidence current under PM-C02-05 for each relied-on location, missing escort, departure before credential expiry, actual entry denial after termination, overdue access review, a recorded absence of a project-controlled area treated as scope evidence only, rejection of exceptions that would override a mandatory prohibition, exception scope and compensating measure checks, and session end on stale posture or exception expiry. The PCI 9.4.4 and ISO A.5.11 links are marked partial, with their uncovered elements recorded outside the remaining-pair count; PCI 9.4.5 and 9.4.5.1 stay unresolved for PM-C14. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts, with 15 PM-C14 pairs still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C04 review corrections tightened the PM-C04-02 and PM-C04-06 contracts and the PM-V04-02 and PM-V04-06 pass conditions. PM-C04-06 now reconciles against independent discovery, so that a safeguard's own enrollment list cannot vouch for its coverage. It also fails closed on missing or stale enrollment evidence, flags a registered asset absent from the scan population and rejects an exception against a mandatory safeguard. PM-C04-02 now records exact artifact coordinates and unresolved versions for PM-C08-06 matching and flags an unchanged installed version after a recorded remediation. The PCI 6.3.1 and 6.3.3 and ISO A.8.8 links to PM-C04-02 are marked partial, with their uncovered elements recorded outside the remaining-pair count. The requested comparison with the prior candidate result needs the owner to supply that result, and first-pass PM-C04 links remain provisional. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts, with 39 PM-C04 pairs still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open. Superseded 2026-12-24, appended without changing the entry above: comment 8043371022 supplied the candidate references, and the [PM-C04 candidate comparison](CONTROL_IMPLEMENTATION_DESIGN.md#configuration-and-component-inventory-candidate-comparison) completed the comparison, so no owner action remains for it. An [artifact provenance gap](CONTROL_IMPLEMENTATION_DESIGN.md#configuration-and-component-inventory-second-correction-pass) remains open: the candidates exist only as unreviewed issue comments, not pinned repository artifacts.

2026-12-24, proposed and unreviewed: PM-C07 review corrections tightened the PM-C07-06, PM-C07-07 and PM-C07-08 contracts and the PM-V07-06, PM-V07-07 and PM-V07-08 pass conditions with shared PM-48 exception semantics, mandatory or exception-eligible classification, established connection termination, certificate and trust material metadata, discovery coverage reconciled against an independent population, PM-C13-06 dependency release integration, enumeration of every recoverable key copy, completed provider deletion and qualified erasure methods. The PCI 3.6.1.4 and ISO A.8.33 dispositions are marked partial, with their uncovered elements recorded outside the remaining-pair count, and the PCI 9.4.7, SOC 2 CC6.5 and ISO A.7.14 links are conditional on a qualified erasure method. First-pass PM-C07 links remain provisional. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts, with 57 PM-C07 pairs still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C08 review corrections tightened the PM-C08-04, PM-C08-06 and PM-C08-07 contracts and the PM-V08-04, PM-V08-06 and PM-V08-07 pass conditions with release-based patch deadlines that are never reset, unavailable or stale advisory source, unsupported ecosystem and incomplete scan results that fail closed at PM-C09-06, and observed malware protection state measured against the independent PM-C04-06 population, including altered protection and missing telemetry. Partial PM-C08-06 links were added to PCI 6.3.1 and ISO A.8.8 at review request; both pairs were already covered, so the BL-008 narrower link count rises from 1,081 to 1,083 while the parent pair counts are unchanged. PCI A1.2.3 is marked partial, with its uncovered elements recorded outside the remaining-pair count. First-pass PM-C08 links remain provisional. No link removed; structural validation reports zero errors, with 27 PM-C08 pairs still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C12 review corrections tightened the PM-C12-06, PM-C12-07 and PM-C12-08 contracts and the PM-V12-06, PM-V12-07 and PM-V12-08 pass conditions with an authenticated private tenant reporting channel and cross-tenant denial, routing of privacy complaints, conduct concerns and vulnerability reports to their owning families with incident escalation when warranted, prohibited-data discovery, unknown source, verified cleanup, obligation-specific residual backup disposition and blocked reexposure, and a 12-month review and exercise baseline with role coverage and revision acknowledgment evidence. Eight partial links were added at review request, all on already covered pairs, so the BL-008 narrower link count rises from 1,083 to 1,091 while the parent pair counts are unchanged. PCI 3.2.1, 3.3.1 and 6.5.5 and the PM-C12-03 link to SOC 2 CC7.4 are marked partial, with their uncovered elements recorded outside the remaining-pair count. First-pass PM-C12 links remain provisional. No link removed; structural validation reports zero errors, with 59 PM-C12 pairs still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C17 review corrections tightened the PM-C17-04 contract and the PM-V17-04 pass condition so a capacity threshold breach produces only a proposed resource change, supplied as a management review input, and a paid or distributed scale-out before an explicit owner decision is denied; PM-C17-04 now supplies technical capacity evidence only. The PM-C01-05 contract and the PM-V01-05 pass condition were tightened so a management review cannot be completed without that capacity input and a recorded resource decision. The PM-C17-04 links to ISO 6.2, 7.1 and 9.1 are marked partial, with their uncovered elements recorded outside the remaining-pair count. ISO 5.1 stays unresolved for PM-C17 and its parent reference is unchanged, pending source reconciliation under BL-006. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts, with 1 PM-C17 pair still unresolved. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C14 follow-up review corrections tightened the PM-C14-04 contract and the PM-V14-04 pass condition with a media inventory entry per media item, omission detection that blocks transfer or reuse, and dated verification at the approved interval and after material change, with escalation of an overdue verification and corrective records. PM-C14-04 links were added to PCI 9.4.5, as partial and limited to media items, and to PCI 9.4.5.1. The PM-C04-04 link to PCI 9.4.5.1 was removed, because configuration drift is not media inventory evidence, and the PM-C04-02 link to PCI 9.4.5 is recorded as partial. BL-008 counts change accordingly: 1,092 narrower links, 1,009 of 1,509 parent pairs linked and 500 unresolved, with 13 PM-C14 pairs and 40 PM-C04 pairs unresolved. The PM-C04 rise follows from removing a link with no fitting assertion and is not a regression in design. Structural validation reports zero errors. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: the first-pass PM-C04 dispositions were compared pair by pair with the two earlier candidate reviews, which completes the comparison previously recorded as needing the owner. Of 52 pairs, 20 agree and 32 differ. The PCI 2.1.1 and ISO A.7.13 links are marked partial, disputed first-pass links stay provisional, and seven pairs that both candidates linked stay unresolved because no PM-C04 test exercises them. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts: 1,092 narrower links, 1,009 of 1,509 parent pairs linked and 500 unresolved, 40 of them PM-C04. Candidate agreement is not independent verification. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C14 second follow-up review corrections marked the PCI 9.4.5.1 link to PM-C14-04 provisional. It is not relied on until the row wording and the 12-month interval are qualified against an authoritative source under BL-004 and the PM-V14-04 omission and overdue verification fixtures are executed and independently reviewed. The PM-C14-04 contract records the 12-month interval as a draft reading, and the PM-C14 crosswalk link rows annotate partial and provisional links. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts: 1,092 narrower links, 1,009 of 1,509 parent pairs linked and 500 unresolved, 13 of them PM-C14. A provisional or partial link stays counted as linked; its open elements are recorded in PM-45. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C04 second review corrections from comment 8044852443 appended a supersession note to each historical record that says the owner must supply the PM-C04 candidate reference, including the PM-C04 correction entry above, without changing the earlier text. The note points to the candidate comparison and records the remaining artifact provenance gap: the candidates exist only as unreviewed issue comments made at an earlier baseline, with no pinned repository copy or digest. The PM-C04 crosswalk link rows now annotate partial and provisional links. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts: 1,092 narrower links, 1,009 of 1,509 parent pairs linked and 500 unresolved, 40 of them PM-C04. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-24, proposed and unreviewed: PM-C12 second review corrections from comment 8044852443 annotated the PM-C12-03 links to PCI 12.10.7 and A3.2.5.2 as (partial, access restriction only) in the link row, with scope rows that exclude discovery, removal, notification, recovery and prevention. The PM-C12 link rows now annotate every link that a disposition records as partial. The open 24-hour response coverage, alert routing deadline, notification and recovery, and prohibited-data prevention gaps are retained. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts: 1,092 narrower links, 1,009 of 1,509 parent pairs linked and 500 unresolved, 59 of them PM-C12. A partial link stays counted as linked; its open elements are recorded in PM-45. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-25, proposed and unreviewed: PM-C12 third review corrections from comment 8048958359 added data access restriction to the PM-C12-03 contract and a planned, unexecuted negative fixture to PM-V12-03: during a restricted data exposure case, access to affected originals and derived copies by an unassigned operator, a user of an unrelated tenant or a responder whose assignment has been revoked is denied and logged, assigned responders keep access and case evidence stays isolated. The PM-C12-03 links to PCI 12.10.7 and A3.2.5.2 stay partial, access restriction only. No link added or removed; structural validation reports zero errors and unchanged BL-008 counts: 1,092 narrower links, 1,009 of 1,509 parent pairs linked and 500 unresolved, 59 of them PM-C12. No source access, applicability decision or independent acceptance. All nine blockers remain open.

2026-12-25, proposed and unreviewed: the RM-07 design package ([ADR 0018](adr/0018-secure-delivery-supply-chain.md), [PM-REV-026](reviews/2026-12-25-rm07-design-package.md)) proposes the BL-009 treatment: repository bootstrap safeguards D01 to D05, including the main branch and release tag rules, push protection, CI settings and a settings check, with owner decision OD-11 open. Nothing has been configured or tested. BL-009 stays open until the D05 evidence is independently reviewed and remains a gate for product launch and protected release acceptance, not for documentation work. No row changed; all nine blockers remain open.

## Related documentation

[Remediation plan](REMEDIATION_PLAN.md), [Remediation process](REMEDIATION_PROCESS.md), [RM-08 evidence](reviews/2026-12-20-rm08-control-design.md), [RM-01 evidence](reviews/2026-12-20-rm01-documentation-remediation.md).

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Created active blocker register and revisit gates |
| 0.2 | 2026-12-20 | Recorded first PCI reconciliation batch and alternate AICPA source |
| 0.3 | 2026-12-20 | Recorded PCI Requirement 2 reconciliation progress |
| 0.4 | 2026-12-20 | Recorded Requirements 3–4 progress and remaining gates |
| 0.5 | 2026-12-20 | Recorded Requirement 5 reconciliation progress |
| 0.6 | 2026-12-20 | Recorded Requirement 6 progress and publication bootstrap blocker |
| 0.7 | 2026-12-20 | Recorded Requirement 7 progress; retained nine blocker IDs |
| 0.8 | 2026-12-20 | Recorded Requirement 8 progress and retained launch-readiness blocker |
| 0.9 | 2026-12-20 | Recorded Requirement 9 progress; retained all blockers |
| 0.10 | 2026-12-20 | Recorded Requirement 10 progress; retained all blockers |
| 0.11 | 2026-12-20 | Recorded Requirement 11 progress; retained all blockers |
| 0.12 | 2026-12-20 | Recorded Requirement 12 progress; retained all blockers |
| 0.13 | 2026-12-20 | Recorded Appendix A1/A2 mapping progress |
| 0.14 | 2026-12-20 | Recorded A3 mapping progress and remaining source reconciliation |
| 0.15 | 2026-12-20 | Recorded PCI structural reconciliation and retained all normative/ownership dependencies |
| 0.16 | 2026-12-20 | Recorded first SOC 2 criterion mapping batch; retained BL-005/007/008 |
| 0.17 | 2026-12-20 | Recorded SOC 2 common criterion drafting progress |
| 0.18 | 2026-12-20 | Recorded SOC 2 additional category mapping progress; retained all blockers |
| 0.19 | 2026-12-20 | Recorded ISO ISMS draft mapping and authorized preview access |
| 0.20 | 2026-12-20 | Recorded Annex A organizational mapping and source-access limitation |
| 0.21 | 2026-12-20 | Recorded ISO people and physical mapping progress |
| 0.22 | 2026-12-20 | Recorded technological mapping progress; retained all nine blockers |
| 0.23 | 2026-12-20 | Reconciled blocker status with all draft inventories and rechecked publisher access |
| 0.24 | 2026-12-20 | Recorded bounded PCI source validation and timing/exception contract |
| 0.25 | 2026-12-20 | Recorded high-impact source and evidence review |
| 0.26 | 2026-12-20 | Rechecked SOC 2 source acquisition requirements and recorded description preparation |
| 0.27 | 2026-12-21 | Recorded observed source access and narrower control designs |
| 0.28 | 2026-12-21 | Recorded continued decomposition and retained source and acceptance dependencies |
| 0.29 | 2026-12-21 | Recorded full initial family decomposition, not compliance acceptance |
| 0.30 | 2026-12-21 | Recorded exact remaining coverage gaps and static audit limitations |
| 0.31 | 2026-12-21 | Updated narrower mapping progress; retained acceptance dependencies |
| 0.32 | 2026-12-21 | Updated initial mapping coverage and remaining dependencies |
| 0.33 | 2026-12-22 | Updated BL-008 counts after proposed identity pair reconciliation |
| 0.34 | 2026-12-22 | Updated BL-008 counts after proposed network and execution boundary pair reconciliation |
| 0.35 | 2026-12-22 | Updated BL-008 counts after proposed governed workflow pair reconciliation |
| 0.36 | 2026-12-22 | Updated BL-008 counts after proposed data protection and lifecycle pair reconciliation |
| 0.37 | 2026-12-22 | Updated BL-008 counts after proposed software change and release pair reconciliation |
| 0.38 | 2026-12-22 | Updated BL-008 counts after proposed risk, supplier and competence pair reconciliation |
| 0.39 | 2026-12-22 | Updated BL-008 counts after proposed assurance and testing pair reconciliation |
| 0.40 | 2026-12-22 | Updated BL-008 counts after proposed privacy and personal data pair reconciliation |
| 0.41 | 2026-12-22 | Updated BL-008 counts after proposed scope, governance and accountability pair reconciliation |
| 0.42 | 2026-12-22 | Updated BL-008 counts after proposed backup and recovery pair reconciliation |
| 0.43 | 2026-12-23 | Updated BL-008 counts after proposed physical, device and media pair reconciliation |
| 0.44 | 2026-12-23 | Updated BL-008 counts after proposed configuration and component inventory pair reconciliation |
| 0.45 | 2026-12-23 | Updated BL-008 counts after proposed cryptography and key lifecycle pair reconciliation |
| 0.46 | 2026-12-23 | Updated BL-008 counts after proposed threat exposure and malware pair reconciliation |
| 0.47 | 2026-12-23 | Updated BL-008 counts after proposed incident detection and response pair reconciliation |
| 0.48 | 2026-12-24 | Recorded the unresolved PM-C17 pair in BL-008 after proposed resource and capacity pair reconciliation |
| 0.49 | 2026-12-24 | Recorded proposed PM-C05 review corrections; BL-008 counts unchanged |
| 0.50 | 2026-12-24 | Recorded proposed PM-C03 review corrections; BL-008 counts unchanged |
| 0.51 | 2026-12-24 | Recorded proposed PM-C15 correction pass with no change required; BL-008 counts unchanged |
| 0.52 | 2026-12-24 | Recorded proposed PM-C06 correction pass with no change required; BL-008 counts unchanged |
| 0.53 | 2026-12-24 | Recorded proposed PM-C09 review corrections; BL-008 counts unchanged |
| 0.54 | 2026-12-24 | Recorded proposed PM-C02 review corrections; BL-008 counts unchanged |
| 0.55 | 2026-12-24 | Recorded proposed PM-C11 review corrections; BL-008 counts unchanged |
| 0.56 | 2026-12-24 | Recorded proposed PM-C16 review corrections; BL-008 counts unchanged |
| 0.57 | 2026-12-24 | Recorded proposed PM-C01 review corrections; BL-008 counts unchanged |
| 0.58 | 2026-12-24 | Recorded proposed PM-C13 review corrections; BL-008 counts unchanged |
| 0.59 | 2026-12-24 | Recorded proposed PM-C14 review corrections; BL-008 counts unchanged |
| 0.60 | 2026-12-24 | Recorded proposed PM-C04 review corrections; BL-008 counts unchanged |
| 0.61 | 2026-12-24 | Recorded proposed PM-C07 review corrections; BL-008 counts unchanged |
| 0.62 | 2026-12-24 | Recorded proposed PM-C08 review corrections; BL-008 narrower link count updated to 1,083, parent pair counts unchanged |
| 0.63 | 2026-12-24 | Recorded proposed PM-C12 review corrections; BL-008 narrower link count updated to 1,091, parent pair counts unchanged |
| 0.64 | 2026-12-24 | Recorded proposed PM-C17 review corrections; BL-008 counts unchanged |
| 0.65 | 2026-12-24 | Recorded proposed PM-C14 follow-up review corrections; BL-008 counts updated to 1,092 narrower links and 500 unresolved parent pairs |
| 0.66 | 2026-12-24 | Recorded proposed PM-C04 candidate comparison; BL-008 counts unchanged |
| 0.67 | 2026-12-24 | Recorded proposed PM-C14 second follow-up review corrections; BL-008 counts unchanged |
| 0.68 | 2026-12-24 | Recorded proposed PM-C04 second review corrections and candidate reference supersession; BL-008 counts unchanged |
| 0.69 | 2026-12-24 | Recorded proposed PM-C12 second review corrections; BL-008 counts unchanged |
| 0.70 | 2026-12-25 | Recorded proposed PM-C12 third review corrections; BL-008 counts unchanged |
| 0.71 | 2026-12-25 | Recorded the proposed RM-07 treatment for BL-009; blocker unchanged and open |
