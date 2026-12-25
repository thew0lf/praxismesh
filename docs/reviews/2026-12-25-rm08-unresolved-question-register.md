# RM-08 consolidated unresolved-question register

| Document control | Value |
| --- | --- |
| Identifier | PM-REV-020 |
| Revision | 0.3 |
| Date | 2026-12-25 |
| Owner | GGCLTMGT |
| Baseline | `38ee617014b361fc505fc4cae1be141801e32bca` |
| Request | Comment 8044852443, second item, including the questions listed by coordination tasks `e8b7da82d5b3`, `1366c0e999dc` and `18d734f259fc`; documentation task approved in comment 8067795290 |
| Status | Proposed and unreviewed. Author-compiled register; no answer, acceptance or closure is made here |

## Purpose and scope

This register collects every question, decision request and needs-owner item raised in the execution-side reports on the RM-08 coordination issue, merges duplicates while keeping every source, and records whether a later owner or reviewer comment answers it. It does not answer any question, change any disposition or close any finding or blocker. All 19 RM-08 findings, BL-001 to BL-009, the 500 remaining parent-pair gaps, the `--require-complete` gate and every acceptance gate remain open.

## Method

- **Reports searched:** all 204 execution-side reports on the issue, comment ids 7961598855 to 8056853230. Every report was opened; none was sampled.
- **Reports with questions:** 148. The other 56 are structural check outputs, rejected or failed requests, status-only reports, or reports that only point to questions listed in another report.
- **Answers:** the 27 owner and reviewer comments, 7960758475 to 8067795290, were read to find answers. A question is marked answered only where a later comment answers it, and that comment is cited. A report that applies a change is not treated as an answer. Revision 0.2 also checked the two later comments, 8068053706 and 8068411789, for answers; only 8068411789 answers a row (RQ-X-11). Reports after 8056853230 were not searched again in revision 0.2, so questions they may raise are not yet in this register.
- **Merging:** a question asked again by a later report, or by several candidate runs, is one row listing every source. Repeated family questions on different requirement rows, such as each family's parent-reference question, stay separate rows.
- **Identifiers:** some early reports redacted four-part requirement identifiers. Where the row is evident from context it is named; otherwise the question is recorded without it.
- **Order:** cross-cutting questions first, then families in PM-45 order.

### Status values

| Status | Meaning |
| --- | --- |
| Open | No later comment answers the question |
| Partly answered | A later comment answers part of it; the remainder is stated and stays open |
| Answered | A later comment answers it; the comment is cited. Any follow-up question has its own row |
| Addressed, unconfirmed | A later correction pass changed the documents in response, but no comment confirms the result |
| Overtaken | Later events made the question moot, but no comment answers it; kept for history |
| Not carried forward | The question concerns a draft subcontrol from a candidate run that the integrated first pass did not adopt; no comment answers it. A reviewer may close it |

### Answerer values

Reviewer, owner, source access (authorized normative text or artifacts that the execution side does not hold) and test execution (running a planned verification case or check).

### Coordination report sets

Coordination reports often repeat the same question. To keep every source without repeating long lists, these sets are used in the source column. "Set D from X" means the members of set D from comment X onward.

| Set | Members, comment id (task id) |
| --- | --- |
| P | 7965785457 (3c2450035569), 7966411621 (7b4c600ed162), 7966536226 (4949e9599da5), 7966537112 (e738b19f9911), 7967651457 (915152d283b4), 7969428092 (992aaf534e8a), 7992814049 (ab12d4b8ef86), 7993627330 (ced0c1df4739), 7995492735 (515d732d0d35), 7997476165 (782d976852be) |
| D | 8033013194 (2f87f5c395a8), 8033123443 (2e49c97e0a6f), 8033202882 (dabcd80941b8), 8033283466 (1535d4b42116), 8033416919 (c7299d533e86), 8033522018 (50cf9e902d04), 8033652779 (f2bc1228b064), 8033731119 (9808d86f16f3), 8033840302 (e326460701a2), 8033978453 (43bf01cc9fff) |
| E | 8034141163 (80e53150f916), 8034333770 (e8b7da82d5b3), 8034520881 (1366c0e999dc), 8034708183 (76ad08da0d22), 8036926385 (18d734f259fc) |
| C4 | 8034333770 (e8b7da82d5b3), 8034360272 (45c2e8162a76), 8034520881 (1366c0e999dc), 8034548983 (e2a98978c353), 8034708183 (76ad08da0d22), 8035122656 (820107ff680b), 8036926385 (18d734f259fc), 8037237818 (ef19c15bbb12), 8037268058 (fb1fdec62063), 8037436046 (d3fb9c7fbc9e), 8037464293 (a86970358fa7), 8037549105 (ab1b13abedbe), 8037577694 (ac84e21f4700), 8037606066 (442261e4865d), 8037744192 (6608524ff87c), 8037772775 (9cc2c5e8ece1), 8038185265 (2da49cbf1876), 8039824174 (da6b703caab6) |
| L | 8043482012 (2505857ee74e), 8043556278 (e11e5ebafe9a), 8043580908 (8fd0c7d62756), 8043970818 (5ec40149d20f), 8044876859 (b7649e3232f3), 8044925117 (3ab6dfb003d0), 8045115955 (688ac7687086), 8045141617 (b46e0d6b14ba), 8045240705 (0c976d7782be), 8045265865 (70c55ec7c4b1), 8048994065 (ada7a47a788f), 8049062210 (fb42805c8058), 8049084867 (547e1598a9eb), 8049130419 (3ad2b0198ad9), 8049464672 (bcc57b313dcf), 8050785804 (0c3a6fb227ef), 8051636539 (aadaacd0768a), 8051835666 (c3be740c1290), 8056853230 (db05414576c2) |
| R | 8044876859 (b7649e3232f3), 8044925117 (3ab6dfb003d0), 8044995754 (10eb5c33824b), 8045020098 (90711f27387c), 8045115955 (688ac7687086), 8045141617 (b46e0d6b14ba), 8045240705 (0c976d7782be), 8045265865 (70c55ec7c4b1), 8045640806 (727ba8643e7e), 8047070071 (870b3e6bb98c), 8048994065 (ada7a47a788f), 8049062210 (fb42805c8058), 8049084867 (547e1598a9eb), 8049130419 (3ad2b0198ad9), 8049464672 (bcc57b313dcf), 8050785804 (0c3a6fb227ef), 8051636539 (aadaacd0768a), 8051835666 (c3be740c1290), 8056853230 (db05414576c2) |

## Cross-cutting questions

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-X-01 | Authorize a narrow correction task path for targeted corrections, and let the structural check run against a named stack head | Set P; 8001411849 (ebd754df8956); 8032458026 (8bbfb89e453e); 8032540468 (01043d27a7c4); 8032594957 (6cb9f6ce604d) | RM-08 correction sequence | Owner | Answered: 8032829247 approved the correction task kind and confirmed the structural check accepts a ref |
| RQ-X-02 | Authorize a read-only path to produce the consolidated question register and a pinned verification evidence package | Set R | Comment 8044852443; RM-08 findings; BL-001 to BL-009 | Owner | Answered: 8067795290 gave standing approval; 8048958359 and 8051606791 had recorded it as still an owner decision |
| RQ-X-03 | Answer the earlier-pass questions listed by coordination tasks `e8b7da82d5b3`, `1366c0e999dc` and `18d734f259fc` | 8037436046 (d3fb9c7fbc9e); 8037577694 (ac84e21f4700); 8037744192 (6608524ff87c); 8043482012 (2505857ee74e); 8043556278 (e11e5ebafe9a); 8043580908 (8fd0c7d62756); 8043970818 (5ec40149d20f); 8044876859 (b7649e3232f3) | All families | Reviewer | Open as a whole: 8044852443 asked for this register; each question has its own row. See the trace section |
| RQ-X-04 | Enable main branch protection, a separate scoped execution identity without administrative or bypass rights, and draft pull requests from review branches | 7963346686 (c83b2a42d8b7); 7963471116 (53c13f4e64cd); 7963504591 (f99eb55eedba); 7963698892 (841363359f07); 7963826254 (a66cce14d9d9); set P; 8033978453 (43bf01cc9fff); set L | BL-009; secure CI/CD publication controls | Owner | Partly answered: owner decision 7963120792 approved protection and draft pull requests; 7963818400 directs tracking it as one dependency, not a stop condition. Implementation and verification remain open under BL-009 |
| RQ-X-05 | Fix execution-side process defects through the authorized maintenance path: duplicate scheduling, stale completion handling, report truncation and environment name resolution | Set P; 7992814049 (ab12d4b8ef86) | Process reliability; no control | Owner | Partly answered: 7963683557, 7966377223 and 7966407130 direct fixes through the maintenance path; 8032829247 reports some fixes. 7993584556 states one successful run is not durable recovery qualification |
| RQ-X-06 | Choose one canonical proposal per family where repeated candidate runs disagree, including the C03 integration base and the C09 base for C02 | 7963698892 (841363359f07); 7963826254 (a66cce14d9d9); 7963858416 (75d6db7e3a67); 7964054614 (f27742c3ffff); 7964087265 (ae803783575d); 7964120385 (3a827dcee8c0); 7964287725 (e2b54ca08647); 7964321339 (0b985dde4161); 7964321814 (174139112bc5); 7964448410 (c23b87755edd); 7964611988 (643b07831db5) | C03, C12, C07, C04, C08, C01, C14, C13, C09, C02 | Reviewer | Answered: 7963818400 selected `25d6959` for C03; 7965745015 kept the existing C02 stack and set the policy of agreed links as candidates, disagreements unresolved and no reruns; 7967592204 selected the C16 base |
| RQ-X-07 | Verify candidate agreement for C04, C07, C08 and C12 under the disagreement policy, comparing dispositions with the earlier read-only runs | 7995492735 (515d732d0d35); 7997476165 (782d976852be); 8001411849 (ebd754df8956); 8032458026 (8bbfb89e453e); 8034494386 (abf50bcfad1c) Q4 | First-pass C04, C07, C08 and C12 links | Reviewer | Partly answered: 8043371022 supplied the C04 candidates and requested the comparison; 7995458715, 7997410961 and 8001359853 keep disputed links provisional. No comment requests or supplies a C07, C08 or C12 comparison; their candidate reports are 7963472012, 7963632719, 7963730525, 7963956672, 7964054023, 7963471615, 7963599632 and 7963665080 |
| RQ-X-08 | Close the PM-C04 candidate artifact provenance gap by pinning the candidate text with a digest, or by independent confirmation against the published comments | 8045091972 (ade66121d076) Q3 | PM-C04 candidate comparison; comments 7963956121 and 7964053517 | Reviewer | Open. The evidence package PM-REV-019 does not pin the candidate text |
| RQ-X-09 | Perform the independent semantic review of the correction stack, including the 32 PM-C04 candidate differences checked only at author level, and the independent test execution | 8045091972 (ade66121d076) Q4; 8043482012 (2505857ee74e); 8044876859 (b7649e3232f3); later coordination reports in set L | All 17 families; RM-08 findings | Reviewer, test execution | Open: 8044852443, 8048958359 and 8051606791 each state this remains outstanding |
| RQ-X-10 | Review each new stack head against the C17 family base | 8034708183 (76ad08da0d22); 8036926385 (18d734f259fc); 8037744192 (6608524ff87c); 8037772775 (9cc2c5e8ece1); 8043482012 (2505857ee74e); 8043556278 (e11e5ebafe9a); 8043580908 (8fd0c7d62756); 8043970818 (5ec40149d20f); 8045240705 (0c976d7782be); 8045265865 (70c55ec7c4b1); 8049062210 (fb42805c8058); 8049084867 (547e1598a9eb) | Correction stack | Reviewer | Answered at design level only: 8044852443 (`a3e0a0d`), 8048958359 (`3fe07b7`) and 8051606791 (`38ee617`). Semantic review and execution remain under RQ-X-09 |
| RQ-X-11 | Fix one annotation convention for partial and provisional links in link rows: per-row provisional marks, scope phrases inside the row, annotation inside the earlier shared crosswalk, and application to every family | 8032987070 (cb95484c8b01) Q5; 8044972655 (431d4a78a485) Q1; 8045091972 (ade66121d076) Q1, Q2; 8045216255 (4dfb10242329) Q1, Q2, Q5 | PM-45 crosswalk rows, all families | Reviewer | Answered: 8044852443 required canonical annotation for its PM-C14, PM-C12, PM-C17 and PM-C04 dispositions, and 8048958359 verified the PM-C12-03 and PM-C14-04 row forms at design level. 8068411789 sets the rule for the rest: use the partial annotation convention for already established partial dispositions when their family or package is reviewed; defer unreviewed classifications, including provisional marks; no blanket annotation pass and no reopening of finished RM-08 families. Applying it to each family waits for that family's review |
| RQ-X-12 | Should partial and provisional links count as mapped pairs, should a strict count exclude them, and should a recorded historical or not-applicable disposition be accepted instead of a gap or a forced link | 7961908160 (2a48a2cc40ae) Q1; 7964054023 (4c64982f58c7) Q1; 8044972655 (431d4a78a485) Q2; 8044995754 (10eb5c33824b) | Structural checker counting; PCI 6.4.1, 11.6.1, 12.3.2, A2.1.1, A2.1.2, 9.4.5.1 | Owner, reviewer | Open. A checker change is outside documentation scope |
| RQ-X-13 | Reconcile row wording, conditions, retention periods and cadences against authoritative PCI DSS, AICPA and ISO/IEC text before any disposition is relied on | 7961811298 (de3f181d0f65) Q6; 7963536152 (9e3c71965f5f) Q7; 7961842953 (fdefa299baee) Q6; 7961908671 (4390bde009a1) Q7; 7963472012 (a74932e96904) Q1; 7963599632 (a4c2bd71d280) Q8; 7963665080 (f1a403054ea7) Q5; 7963730525 (601f3b8d1691) Q6; 7963792889 (e1ee3c9196f3) Q6; 7963825796 (3fc4093c9219) Q9; 7963956121 (06da9f57beb2) Q4; 7964053517 (34716478e746) Q7; 7963956672 (3c96d9fa97f1) Q7; 7964152938 (232a4257be0c) Q5; 7964221213 (22504b84737d) Q7; 7964153463 (8d9630bf0c3b) Q6; 7964186565 (68c1cc51580d) Q7; 7964221846 (810ddb3d2f17) Q7; 7964287258 (df32e96972e4) Q7; 7964254695 (a0e8e77599e8) Q4; 7964286855 (d2f4db4ac02f) Q2 | BL-004 to BL-006 | Source access | Open |
| RQ-X-14 | Confirm that links to conditional rows (service provider, designated entity, multi-tenant, point of interaction, wireless, public web, legacy) activate no requirement, and decide applicability, including what the local development profile can meet by an absence record or provider assurance | 7961811298 (de3f181d0f65) Q6; 7963730177 (5ba12200a1df) Q4; 7961908160 (2a48a2cc40ae) Q7; 7961908671 (4390bde009a1) Q2; 7963472012 (a74932e96904) Q2; 7963632719 (c5d945debcd9) Q5; 7963730525 (601f3b8d1691) Q5; 7963471615 (9662f8b9f12a) Q7; 7963665080 (f1a403054ea7) Q4; 7963792889 (e1ee3c9196f3) Q3; 7963825796 (3fc4093c9219) Q8; 7963956121 (06da9f57beb2) Q4; 7964053517 (34716478e746) Q7; 7963956672 (3c96d9fa97f1) Q6; 7964054023 (4c64982f58c7) Q7; 7964221846 (810ddb3d2f17) Q2; 7964153463 (8d9630bf0c3b) Q2; 7964286855 (d2f4db4ac02f) Q8; 7964221213 (22504b84737d) Q6; 7964287258 (df32e96972e4) Q4 | BL-007, BL-008 | Owner | Open |
| RQ-X-15 | Confirm branch ancestry and that each result changed only the expected documentation files where the execution side could not read Git | 7964087836 (cb80d8d0f8a7); 7964448410 (c23b87755edd); 7964611988 (643b07831db5); 7966537547 (f1326232bd93); 7969519956 (966059842eaa); 8032540468 (01043d27a7c4); 8032594957 (6cb9f6ce604d); 8034520881 (1366c0e999dc) | Branch integrity | Reviewer | Answered: 7965745015, 7966377223, 7967592204, 7969375926 and 7971090767 verified ancestry and files through C13; 8037185203 verified the C12 and C17 parents; 8044852443 verified the correction stack, including C07, from the C17 base |
| RQ-X-16 | Read on the branch the rows that coordination reports received cut off (C14 rows 9 and 10, C04 rows after 7, C07 rows 12 to 18, C08 from the PCI A1.2.3 row, C12 handoff rows, C17 after PM-V17-04, later C12-03 rows and the C04 supersession note) | 8034360272 (45c2e8162a76); set E; 8034548983 (e2a98978c353); 8037436046 (d3fb9c7fbc9e); 8037577694 (ac84e21f4700); 8045115955 (688ac7687086); 8045240705 (0c976d7782be); 8045265865 (70c55ec7c4b1) | PCI A1.2.3, 9.4.5, 9.4.5.1, 12.10.7, A3.2.5.2 | Reviewer | Partly answered: 8048958359 verified the PM-C12-03 rows and the C04 supersession note. The full reports are now in the issue history; no comment confirms the other rows |
| RQ-X-17 | Confirm that PM-C05 remarks inside the C14, C04 and C07 reviews belong to those families' corrections, and whether that line holds given the C02 pass applied a request from the C14 review | Set D except 8033202882 | PM-C05 interfaces; PM-C02-05 | Reviewer | Open |
| RQ-X-18 | Confirm whether any correction was aimed at C05, C03, C15 or C06 | 8032881915 (13b9b579cd53) | C05, C03, C15, C06 | Reviewer | Answered by the record: comments 7960758475, 7961222607 and 7963818400 contain C05 and C03 requests, and 7963818400 sets the C15 base |
| RQ-X-19 | Check that BL-008 and continuity counts match actual checker output; earlier BL-008 text cited stale counts | 7963471116 (53c13f4e64cd); 7963698892 (841363359f07); 7964186565 (68c1cc51580d) Q6 | BL-008 | Reviewer | Partly answered: 7963818400 requires counts derived from actual checker output, and 7971090767 found plan, continuity and blocker counts consistent at the C13 checkpoint. No later comment rechecks BL-008. An author check at `6932f3d` found its totals and per-family counts equal to the checker output |
| RQ-X-20 | Reject the queued C17 task if C12 should be reviewed before C17 is stacked on it | 8032458026 (8bbfb89e453e) | Correction order | Reviewer | Overtaken: C17 ran; 8037185203 reviewed both |

## Identity (PM-C05)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C05-01 | Review where the first pass differs from the draft candidates: custodian row to PM-C05-06, PCI 6.5.3 and 6.5.6 to PM-C05-09, PCI 3.7.6 unresolved; later, confirm PCI 3.6.1.3 on PM-C05-06, no duplicate 6.5.3 or 6.5.6 placement and the partial PCI 6.2.3.1 link | 7961942667 (c9aa016f6c01) Q1; 7963346686 (c83b2a42d8b7); 7963471116 (53c13f4e64cd); 7963504591 (f99eb55eedba); 7963698892 (841363359f07); 8032987070 (cb95484c8b01) Q3; set D; set E | PCI 3.6.1.3, 3.7.6, 6.2.3.1, 6.5.3, 6.5.6 | Reviewer | Partly answered: 7963818400 keeps PCI 3.7.6 unresolved until a dual-control assertion and fixture exist. The other placements are not confirmed |
| RQ-C05-02 | Does PM-C05-06 cover physical credentials, with an extended test, or should the PCI 9.3 links be revisited | 7961942667 (c9aa016f6c01) Q2 | SOC 2 CC6.4; ISO A.7.2; PCI 9.3 | Reviewer | Open |
| RQ-C05-03 | Is placing the screening decision in PM-C02-06 and grant enforcement in PM-C05-08 acceptable, or a duplicate | 7961942667 (c9aa016f6c01) Q3 | PM-C05-08, PM-C02-06 | Reviewer | Open |
| RQ-C05-04 | Should training or acknowledgement become a grant condition, moving PCI 12.6.3 to PM-C05-08 | 7961942667 (c9aa016f6c01) Q4 | PCI 12.6 | Reviewer, owner | Open |
| RQ-C05-05 | Close broad rows by aggregate reasoning across subcontrols, or by a parent change | 7961942667 (c9aa016f6c01) Q5 | SOC 2 CC5.2; ISO A.8.15, A.8.26 | Reviewer | Open |
| RQ-C05-06 | Second opinion on borderline links | 7961942667 (c9aa016f6c01) Q6 | PCI 10.2.2; SOC 2 CC6.8, PI1.4; ISO 7.5.3, A.8.34 | Reviewer | Open |
| RQ-C05-07 | Add a stored-verifier fixture to PM-V05-04, or handle verifier storage in the C07 correction | 8032987070 (cb95484c8b01) Q1 | PCI 8.3.2, 8.3.7 | Reviewer | Partly answered: 7997410961 keeps verifier storage with PM-C05; fixture placement undecided |
| RQ-C05-08 | Should session revocation on stale posture be tested in PM-V05-04 or PM-V05-06, or stay in the PM-C14-07 test | 8032987070 (cb95484c8b01) Q2 | PM-C14-07; PM-V05-04, PM-V05-06 | Reviewer | Partly answered: 7993584556 keeps PM-C14-07 as posture owner using PM-C05 session enforcement interfaces; whether PM-V05 gains a fixture is undecided |
| RQ-C05-09 | Is a rotation held open until confirmed enough for a conditional PCI 2.3.2 link to PM-C05-06, or should it revert to unresolved | 8032987070 (cb95484c8b01) Q4 | PCI 2.3.2 | Reviewer | Open |

## Network and execution boundary (PM-C03)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C03-01 | About 20 unresolved rows with no network rationale: record a parent-attribution review rather than force a subcontrol | 7961811298 (de3f181d0f65) Q1 | PCI 6.2.4, 6.5.5, 7.2.1, 7.3.3, 8.2.3, 10.3, A1.2.1, 2.2.4; SOC 2 CC1.3, CC3.2, CC9.2; ISO 6.1.2, A.8.26 | Reviewer, owner | Partly answered: 7966377223 directs tracking for explicit reconciliation, not deletion; no decision on the rows |
| RQ-C03-02 | For six-monthly and quarterly cadence rows, add conditional periodic triggers to PM-C03-02 and PM-C03-05, or give the cadence to a PM-C01 scope subcontrol | 7961811298 (de3f181d0f65) Q2 | PCI 12.5.2.1, A3.2.1 | Reviewer | Open |
| RQ-C03-03 | Avoid duplicating controls with draft PM-C03-10 to PM-C03-12 by comparing with the C08, C10, C12 and C05 reviews | 7961811298 (de3f181d0f65) Q3 | Draft PM-C03-10 to PM-C03-12 | Reviewer | Not carried forward |
| RQ-C03-04 | Does linking PCI 10.6.2 time sources to PM-C03-03 as an egress allowlist fit, and do the PCI 10.6.2 and ISO A.7.12 rationales cite an open question that does not exist | 7961811298 (de3f181d0f65) Q4; 7963536152 (9e3c71965f5f) Q2; 7963600061 (bd173c9320ed) Q2; 7963730177 (5ba12200a1df) Q2; 8033095564 (cbd261e87b62) Q4 | PCI 10.6.2; ISO 4.3, A.5.15, A.7.12, A.8.12; PCI 2.2.4 | Reviewer | Partly answered: 7963818400 rejects linking time-source settings without a matching assertion, and 7995458715 keeps time with PM-C10-07. The two pointers to a missing open question name their register rows since PM-45 revision 0.53, unconfirmed; the other link questions stay open |
| RQ-C03-05 | Is network or physical device admission a missing PM-C03 subcontrol, or only PM-C14 | 7961811298 (de3f181d0f65) Q5; 7963536152 (9e3c71965f5f) Q5; 7963600061 (bd173c9320ed) Q3; 7963730177 (5ba12200a1df) Q3 | ISO A.7.12; PCI 9.2.3, 1.5.1 | Reviewer | Partly answered: 7993584556 gives the admission posture decision to PM-C14-07 with a PM-C03 network enforcement interface. The PM-C03 ISO A.7.12 pair stays unresolved |
| RQ-C03-06 | Merge PM-C03-06 and PM-C03-07, separate PM-C03-06 from PM-C05-07 approver accountability, and decide whether PM-C03-07 duplicates PM-C10-06 and PM-C12-02 | 7963536152 (9e3c71965f5f) Q1; 7963600061 (bd173c9320ed) Q5; 7963730177 (5ba12200a1df) Q1 | PM-C03-06, PM-C03-07, PM-C05-07; PCI 1.1.1, 1.1.2, 11.5.1 | Reviewer | Partly answered: 7963818400 selected the base containing the current PM-C03-06 and PM-C03-07 and found its contract stronger; no merge or duplication ruling |
| RQ-C03-07 | Are partial PM-C03-04 links for PCI 7.2.1, 6.2.4 and SOC 2 CC6.1 acceptable, or should the rows stay unresolved | 7963536152 (9e3c71965f5f) Q3 | PCI 7.2.1, 6.2.4; SOC 2 CC6.1 | Reviewer | Partly answered: 7963818400 rejects linking role matrices and application defect classes without matching assertions; the rows stay unresolved in the selected base |
| RQ-C03-08 | Put fail-closed behavior on policy outage in PM-V03-03, and fix the boundary between network policy outage and authorization policy outage | 7963536152 (9e3c71965f5f) Q4; 7963600061 (bd173c9320ed) Q6; 7963730177 (5ba12200a1df) Q3 | PCI 7.3.3 | Reviewer | Partly answered: 7963818400 rejects linking authorization outage without an assertion; the owning test is undecided |
| RQ-C03-09 | Confirm penetration testing belongs to PM-C11, not PM-C03-05, and that the PCI 11.4.1 versus 11.4.2 and 11.4.3 asymmetry is acceptable | 7963536152 (9e3c71965f5f) Q6; 7963600061 (bd173c9320ed) Q4 | PCI 11.4.1 to 11.4.3 | Reviewer | Open |
| RQ-C03-10 | Is the PM-C03-03 route-bypass test specific enough, or is a dedicated route that skips authentication needed; name any other PM-C03 links to tighten or remove | 7963600061 (bd173c9320ed) Q1; 8033095564 (cbd261e87b62) Q5 | PCI 8.4.1, 8.4.2, 7.3.1 | Reviewer | Open |
| RQ-C03-11 | Record possible future gaps: edge device admission, periodic boundary review cadence and network supplier qualification | 7963730177 (5ba12200a1df) Q3 | ISO A.7.12, A.8.21 | Reviewer | Open |
| RQ-C03-12 | Should the PM-C03-07 content currency limit come from PCI 11.5.1 text or owner policy, and should stale content fail closed rather than alert | 8033095564 (cbd261e87b62) Q1 | PCI 11.5.1; PM-C03-07 | Reviewer, source access | Open |
| RQ-C03-13 | Do the beaconing and encoded DNS benign examples fit the PCI 11.5.1.1 verification | 8033095564 (cbd261e87b62) Q2 | PCI 11.5.1.1; PM-V03-07 | Reviewer | Open |
| RQ-C03-14 | Should the C08 correction close C08 open question 4 against the tightened PM-V03-07 | 8033095564 (cbd261e87b62) Q3 | PCI 11.5.1, 11.5.1.1 | Reviewer | Answered: 8001359853 gives intrusion detection content currency and covert channel detection to PM-C03-07 |
| RQ-C03-15 | Review the tightened PM-C03-07 wording on content currency, fail-closed behavior and covert channels | Set D from 8033123443; set E | PM-C03-07, PM-V03-07 | Reviewer | Open |

## Governed workflow (PM-C15)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C15-01 | Should agent delegation bounds extend the PM-C05-03 test, is PM-C15-07 a separate signal source or part of PM-C10-06, and is a separate agent-signal contract justified | 7961842953 (fdefa299baee) Q1, Q2; 7963825371 (0e6c5f7bdfa4) Q3 | PM-C15-07, PM-C05-03, PM-C10-06, PM-C12-02 | Reviewer | Open |
| RQ-C15-02 | Re-examine the PM-C15 parent, with history, on rows without a workflow assertion | 7961842953 (fdefa299baee) Q3 | PCI 8.6.1, 10.4.3; ISO A.6.3 | Reviewer, source access | Partly answered: 7966377223 directs tracking for explicit reconciliation; no decision |
| RQ-C15-03 | Extend PM-V15-03 and PM-V06-02 for masked model inputs and enrichment field allowlists rather than add subcontrols | 7961842953 (fdefa299baee) Q4 | ISO A.8.11; SOC 2 P3.1 | Reviewer | Open |
| RQ-C15-04 | Do the partial-fit links overstate coverage | 7961842953 (fdefa299baee) Q5; 7963825371 (0e6c5f7bdfa4) Q4 | SOC 2 P5.2, CC1.3, CC6.1; PCI 6.2.1, 7.2.3, 8.2.4; ISO A.5.34 | Reviewer | Open |
| RQ-C15-05 | Should PM-C15-03 have its own fail-closed test for authorization policy outage, does model qualification denial count as a change gate needing risk assessment, and do PCI 7.3.3 and SOC 2 CC3.4 stay unresolved for PM-C15 | 7963825371 (0e6c5f7bdfa4) Q1, Q2; 8033176253 (dd2d0b9106c0) Q3 | PCI 7.3.3; SOC 2 CC3.4; ISO 8.2 | Reviewer | Open |
| RQ-C15-06 | Confirm PM-C05-03 and PM-C03-04 fully test tenant binding for agent retrieval and tools | 7963825371 (0e6c5f7bdfa4) Q5 | PCI A1.1.2; ISO A.8.3 | Reviewer | Open |
| RQ-C15-07 | Provide an item-by-item review of the PM-C15 and PM-C06 first passes, or confirm none is intended | 8033176253 (dd2d0b9106c0) Q1; 8033256680 (7f0bd8c51abd) Q1; set D from 8033202882; 8034141163 (80e53150f916); 8034333770 (e8b7da82d5b3); 8034520881 (1366c0e999dc) | PM-C15, PM-C06 | Reviewer | Open |
| RQ-C15-08 | Should PM-V15-07 compare expected signal sources against an independent inventory such as the PM-C04-06 or PM-C10 population | 8033176253 (dd2d0b9106c0) Q2; set D from 8033202882; set E | PM-V15-07 | Reviewer | Open |

## Data protection and lifecycle (PM-C06)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C06-01 | Keep or correct, with history, PM-C06-01 parent links on rows with no data protection assertion | 7961908671 (4390bde009a1) Q1 | PCI 6.4.3, 7.2.1, 12.5.3; SOC 2 CC2.3, P1.1, P6.2; ISO A.8.24, A.8.26 | Reviewer, source access | Partly answered: 7966377223 directs tracking for explicit reconciliation; no decision |
| RQ-C06-02 | Media rows overlap PM-C14-04: add a PM-C06 subcontrol or leave them open by design, and is hard copy in scope for the local profile | 7961908671 (4390bde009a1) Q2 | PCI 9.4.1, 9.4.3, 9.4.6; ISO A.7.7 | Reviewer, owner | Open |
| RQ-C06-03 | Is PM-C06 limited to data classes exposed to suppliers, or is a supplier data exposure subcontrol needed | 7961908671 (4390bde009a1) Q3 | PCI 12.8.2 to 12.8.5; SOC 2 CC9.2, P6.4; ISO A.5.19, A.5.20 | Reviewer | Open |
| RQ-C06-04 | Does classification as a risk input justify a PM-C06 subcontrol, or does PM-C02-02 cover it | 7961908671 (4390bde009a1) Q4 | SOC 2 CC3.2; ISO 6.1.2 | Reviewer | Open |
| RQ-C06-05 | Extend PM-C06-04 to return of client information and provider exit disposal | 7961908671 (4390bde009a1) Q5 | ISO A.5.11, A.5.23 | Reviewer, owner | Partly answered: 7993584556 keeps the ISO A.5.11 information return gap explicit and 7971090767 keeps ISO A.5.23 partial until a provider-independent restore fixture exists; ownership of information return is undecided |
| RQ-C06-06 | Make dataset and knowledge rights an explicit PM-C06-02 intake condition with a test beyond code licences | 7961908671 (4390bde009a1) Q6 | ISO A.5.32 | Reviewer | Open |
| RQ-C06-07 | Independently confirm links that cover only one element of a row's test | 7961908671 (4390bde009a1) Q8; 7964087836 (cb80d8d0f8a7) Q2 | PCI 1.4.4, 3.5.1, 10.3.1, 12.5.2; SOC 2 PI1.2, CC6.1; ISO 7.5.3, A.5.33, A.6.6, A.8.4, A.8.15 | Reviewer | Open |
| RQ-C06-08 | Is PM-C06-07 scanning of backups and Git history right-sized for the basic package, or should it be narrowed or deferred | 7964087836 (cb80d8d0f8a7) Q1 | PM-C06-07; delivery scope | Reviewer, owner | Open |
| RQ-C06-09 | First-pass questions: is route reconciliation for PCI 4.1.1 in PM-C06-06 scope, should classification feed SOC 2 CC7.3 triage, and should a PM-C06 assertion keep production data out of non-production stores | 7964087836 (cb80d8d0f8a7) Q3 to Q5; 8033256680 (7f0bd8c51abd) Q2; set D from 8033283466; set E | PCI 4.1.1; SOC 2 CC7.3; ISO A.8.31 | Reviewer | Open |
| RQ-C06-10 | Confirm that labelling mixed existing and new links as New subcontrol matches earlier counting | 7964087836 (cb80d8d0f8a7) Q6 | PM-45 counting convention | Reviewer | Open |
| RQ-C06-11 | The PM-C12 SOC 2 P4.3 rationale names PM-C06-08 for deletion instead of PM-C06-04; fix it in the C12 correction | 8033256680 (7f0bd8c51abd) Q3; 8033283466 (1535d4b42116) | SOC 2 P4.3; PM-C06-04, PM-C06-08 | Reviewer | Addressed, unconfirmed: the rationale names PM-C06-04 since PM-45 revision 0.53 |

## Software change and release (PM-C09)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C09-01 | Is the PM-C09-01 parent correct on unresolved rows that point outside PM-C09 | 7961908160 (2a48a2cc40ae) Q2 | PCI 6.2.2, 7.1.1, 10.2.1.7, 11.4.1; SOC 2 PI1.2, PI1.3; ISO 10.1, A.8.18, A.8.27 | Reviewer | Partly answered: 7966377223 directs tracking for explicit reconciliation; no decision |
| RQ-C09-02 | Add a missing management approval case to PM-V09-02 | 7961908160 (2a48a2cc40ae) Q3 | PCI 6.2.3.1 | Reviewer | Open |
| RQ-C09-03 | Is linking only the configuration revision part of PCI 3.7.7 enough, or should key substitution stay with PM-C07 | 7961908160 (2a48a2cc40ae) Q4 | PCI 3.7.7; PM-C07-05 | Reviewer | Open |
| RQ-C09-04 | Should PM-C09 publish a signed per-release baseline manifest for file integrity monitoring | 7961908160 (2a48a2cc40ae) Q5 | PCI 11.5.2 | Reviewer | Open |
| RQ-C09-05 | Confirm or merge the splits: PM-C09-06 versus PM-C11-02, PM-C09-07 versus PM-C08-05, PM-C10-06, PM-C10-08 and PM-C05-07, one gate for ten rows, and significant change classification in PM-C09 or PM-C02-02 | 7961908160 (2a48a2cc40ae) Q6; 7964415783 (0428c7df5e02) Q1, Q6; 7964448016 (73452b5e31bd) Q2 | PM-C09-06, PM-C09-07; PCI 10.7.2, A3.3.1 | Reviewer | Open |
| RQ-C09-06 | Add a wrong-environment promotion case to PM-V09-04 so PCI 6.5.4 can link to PM-C09-04 | 7964415783 (0428c7df5e02) Q2; 7964448016 (73452b5e31bd) Q4 | PCI 6.5.4 | Reviewer | Open |
| RQ-C09-07 | Is the ISO A.8.26 link to PM-C09-02 enough, given three earlier families left it unresolved | 7964415783 (0428c7df5e02) Q3 | ISO A.8.26 | Reviewer | Open |
| RQ-C09-08 | Do PCI 11.4.2, 11.4.3 and SOC 2 CC5.2 stay unresolved, and are partial PM-C09-06 links to PCI 2.2.1 and 6.3.3 enough or should they be removed | 7964415783 (0428c7df5e02) Q4; 7964611988 (643b07831db5); 8033389978 (271066916231) Q1; set D from 8033416919; set E | PCI 2.2.1, 6.3.3, 11.4.2, 11.4.3; SOC 2 CC5.2 | Reviewer | Partly answered: 7965745015 keeps the disputed pairs unresolved unless the exact assertion and test support a link. Whether the partial links are enough is not answered |
| RQ-C09-09 | Are the partial links carried by PM-C09-02 acceptable, including the review and test gate part of ISO A.8.28 | 7964415783 (0428c7df5e02) Q5; 7964448016 (73452b5e31bd) Q3 | ISO A.8.28, 7.5.2, A.5.27; PCI 1.2.8 | Reviewer | Open |
| RQ-C09-10 | Reconcile PCI 6.4.1, unresolved here as historical but linked by PM-C11-04 | 7964448016 (73452b5e31bd) Q5 | PCI 6.4.1 | Reviewer | Open |
| RQ-C09-11 | Compare the unknown change and safeguard loss cases, written from the review description, with the alternate proposal, and confirm the wording matches intent | 8033389978 (271066916231) Q2; set D from 8033416919; set E | PM-C09-06 | Reviewer, source access | Open |
| RQ-C09-12 | Does treating incomplete coverage, unsupported ecosystem or stale advisory as not passed match TAS-01 and TAS-03 | 8033389978 (271066916231) Q3; set D from 8033416919; set E | PM-C09-06; TAS-01, TAS-03 | Reviewer | Answered: 8001359853 and 8037185203 confirm fail-closed handling consistent with TAS-01 and TAS-03 |
| RQ-C09-13 | Should a safeguard reduction under a mandatory prohibition be denied outright rather than approvable under PM-C09-02 | 8033389978 (271066916231) Q4 | PM-C09-02, PM-C02-07 | Reviewer | Open |
| RQ-C09-14 | Is the correction pass text the right place to record the partial pre-RM-08 PM-C09-02 link to PCI 6.2.3 | 8033389978 (271066916231) Q5 | PCI 6.2.3 | Reviewer | Open |

## Risk, supplier and competence (PM-C02)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C02-01 | About 35 policy, leadership and accountability rows carry PM-C02 only through the broad PM-C02-01 bundle: correct the parent references with history, or keep them as gaps (open question 3) | 7963825796 (3fc4093c9219) Q1; 7964611618 (4988bc5cda1d) Q3; 8033495812 (be913506e3ec) Q4 | PM-C02-01; PCI 12.1, 12.4, A3; ISO clauses 4 to 10 | Reviewer, owner | Partly answered: 7966377223 directs tracking for explicit reconciliation, not deletion; no decision |
| RQ-C02-02 | Extend PM-V02-06 to screening, or revise the PM-C02-06 and PM-C05-08 references, before linking PCI 12.7.1 (open question 1) | 7964611618 (4988bc5cda1d) Q1; 8033495812 (be913506e3ec) Q4 | PCI 12.7.1; ISO A.6.1 | Reviewer | Open |
| RQ-C02-03 | Confirm linking SOC 2 CC6.4 to provider responsibility allocation while ISO A.7.5 and A.7.11 stay unresolved as site risk, and whether PM-V02-05 location coverage settles it (open question 2) | 7964611618 (4988bc5cda1d) Q2; 8033495812 (be913506e3ec) Q3 | SOC 2 CC6.4; ISO A.7.5, A.7.11 | Reviewer | Open |
| RQ-C02-04 | Does PM-C02-07 overlap PM-C07-05 and PM-C04-02 enough to merge | 7964611618 (4988bc5cda1d) Q4 | PM-C02-07 | Reviewer | Open |
| RQ-C02-05 | Is ranking input alone enough to link PCI 6.3.3 to PM-C02-07 | 7963825796 (3fc4093c9219) Q2 | PCI 6.3.3 | Reviewer | Open |
| RQ-C02-06 | Generalize the PM-V02-04 fixture to approved scanning vendor status before linking PCI 11.3.2 | 7963825796 (3fc4093c9219) Q3 | PCI 11.3.2 | Reviewer | Open |
| RQ-C02-07 | Does PM-C02-02 evidence satisfy the risk part of management review inputs, or is an input completeness test needed | 7963825796 (3fc4093c9219) Q4 | ISO 9.3.2 | Reviewer | Open |
| RQ-C02-08 | Add a subcontrol linking design threat scenarios to the risk register, or would it duplicate existing designs | 7963825796 (3fc4093c9219) Q5 | ISO A.8.25 to A.8.27 | Reviewer | Open |
| RQ-C02-09 | Split SOC 2 CC1.1 between acknowledgement and concern handling, and place draft PM-C02-08 and PM-C02-09 | 7963825796 (3fc4093c9219) Q6, Q7 | SOC 2 CC1.1; draft PM-C02-08, PM-C02-09 | Reviewer | Not carried forward |
| RQ-C02-10 | Should a transition period count only when the obligation defines it, through PM-48, or should all plan-based continuation be refused | 8033495812 (be913506e3ec) Q1 | PM-C02-07; PM-48 | Reviewer | Open |
| RQ-C02-11 | Mark the PCI 9.4.1.2 link to PM-C02-05 partial | 8033495812 (be913506e3ec) Q2 | PCI 9.4.1.2 | Reviewer | Open |
| RQ-C02-12 | Add the missing PM-C09 worklist entry to PM-45 retroactively | 8033495812 (be913506e3ec) Q5 | PM-45 worklist | Reviewer | Addressed, unconfirmed: a PM-C09 worklist entry is present at the baseline |

## Assurance and testing (PM-C11)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C11-01 | Confirm the PM-C11-06 boundary against PM-C02-03, PM-C09-06, PM-C10-06, PM-C03-05 and PM-C08-05 (open question 1) | 7965942879 (986e6d8802e4) Q1 | PM-C11-06 | Reviewer | Partly answered: 7966377223 retains the PM-C11-06 negative cases; no boundary ruling |
| RQ-C11-02 | Extend PM-V11-03 to assignment-time qualification before relying on PCI 11.1.2 (open question 2) | 7965942879 (986e6d8802e4) Q2 | PCI 11.1.2; PM-V11-03 | Reviewer | Answered: 7966377223 |
| RQ-C11-03 | Is the partial PCI 11.1.2 link enough, or should it be removed until role understanding is tested | 8033626213 (1f7c7852c624) Q1 | PCI 11.1.2 | Reviewer | Open |
| RQ-C11-04 | Which family owns seeded defect detection in manual review (open question 3) | 7965942879 (986e6d8802e4) Q3 | PCI 6.2.3; PM-C09-02 | Reviewer | Answered: 7966377223 places it in PM-C09-02 with PM-C11 checking evidence |
| RQ-C11-05 | Does the new PM-C11-03 evidence check justify a partial PCI 6.2.3 link, or should it stay unresolved | 8033626213 (1f7c7852c624) Q2 | PCI 6.2.3 | Reviewer | Open |
| RQ-C11-06 | Keep recovery retest with PM-C13 and limit generic retest links to security finding closure (open question 4) | 7965942879 (986e6d8802e4) Q4 | PM-C11-05; SOC 2 CC7.1, A1.3; ISO A.5.27, A.8.8 | Reviewer | Answered: 7966377223 |
| RQ-C11-07 | For each of the 17 tracked PM-C11-01 parent pairs, correct with history or keep as a gap; recovery rows need an assurance decision (open question 5) | 7965942879 (986e6d8802e4) Q5; 8033626213 (1f7c7852c624) Q3; set D from 8033652779; set E; 7963792889 (e1ee3c9196f3) Q2 | PM-C11-01; SOC 2 CC7.5, A1.3; ISO A.5.30, 4.4, 5.1; PCI 11.1.1, 11.2.2, A2.1.3 | Reviewer | Partly answered: 7966377223 directs tracking for explicit reconciliation; no decision |
| RQ-C11-08 | Are separate PM-C11 controls for scan conduct and management review inputs justified | 7963792889 (e1ee3c9196f3) Q1 | Draft PM-C11-07, PM-C11-08 | Reviewer | Not carried forward |
| RQ-C11-09 | Should independent verification of entitlement and elevation reviews be a PM-C11 test | 7963792889 (e1ee3c9196f3) Q4 | ISO A.5.18, A.8.2 | Reviewer | Open |
| RQ-C11-10 | Confirm moderate fits | 7963792889 (e1ee3c9196f3) Q5 | ISO 8.1, 9.3.2 | Reviewer | Open |
| RQ-C11-11 | Should the C13 correction add a matching negative case to PM-V13-05 | 8033626213 (1f7c7852c624) Q4 | PM-V13-05 | Reviewer | Addressed, unconfirmed: added by the C13 correction pass |
| RQ-C11-12 | Name the escalation route for rejected assignments, such as PM-C01-04, or keep generic wording | 8033626213 (1f7c7852c624) Q5 | PM-V11-03 | Reviewer | Open |

## Privacy and personal data (PM-C16)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C16-01 | Extend PM-V16-05 to a notification-duty decision before linking SOC 2 CC7.4, or keep notification with PM-C12-04 (open question 1) | 7966536660 (974f8a922c6e) Q1; 7966537547 (f1326232bd93) Q4 | SOC 2 CC7.4 | Reviewer | Answered: 7967592204 keeps CC7.4 unresolved until a notification-duty assertion exists |
| RQ-C16-02 | Extend PM-V16-02 to obligation traceability and exceptional real test data before linking ISO A.5.31 and A.8.33 (open question 2) | 7966536660 (974f8a922c6e) Q2; 8033704112 (4060f8b231bd) Q3 | ISO A.5.31, A.8.33 | Reviewer | Partly answered: 7967592204 keeps A.8.33 unresolved; A.5.31 is open |
| RQ-C16-03 | Who owns a re-identification risk test for masked or pseudonymized outputs, PM-C06-03 or PM-C16 (open question 3) | 7966536660 (974f8a922c6e) Q3; 8033704112 (4060f8b231bd) Q3 | ISO A.8.11 | Reviewer | Open |
| RQ-C16-04 | Confirm the PM-C16-06 boundary against PM-C14-02, PM-C10-05 and PM-C06-04, whether the security minimum versus legal limit rule should be a PM-48 rule, and whether offsite media with personal data needs a PM-C16-03 transfer assessment (open question 4) | 7966536660 (974f8a922c6e) Q4; 7966537547 (f1326232bd93) Q1; 8033704112 (4060f8b231bd) Q3 | PM-C16-06; PCI 9.4.4 | Reviewer | Open |
| RQ-C16-05 | Are PM-C16-01 parent references on rows without a privacy element erroneous (open question 5) | 7966536660 (974f8a922c6e) Q5; 7966537547 (f1326232bd93) Q5; 7964286855 (d2f4db4ac02f) Q1; 8033704112 (4060f8b231bd) Q3 | PCI 5.4.1, 9.4.4, 11.4.7; SOC 2 CC3.2; ISO 6.1.2, 7.4, A.6.2, A.6.4 | Reviewer, owner | Partly answered: 7966377223 directs tracking for explicit reconciliation; no decision |
| RQ-C16-06 | Does the PCI 5.4.1 limit on inspecting private inboxes need its own assertion and fixture | 7966537547 (f1326232bd93) Q2 | PCI 5.4.1 | Reviewer | Partly answered: 8001359853 directs preservation of the anti-phishing privacy boundary; no assertion decision |
| RQ-C16-07 | Should privacy impact assessment be a PM-C16 subcontrol or a dimension of PM-C02-02 risk criteria | 7966537547 (f1326232bd93) Q3; 7964286855 (d2f4db4ac02f) Q3 | SOC 2 CC3.2; ISO 6.1.2 | Reviewer | Open |
| RQ-C16-08 | Compare the legal maximum and hold cases with alternate `816d2a8`, decide configuration time or disposal time, and confirm ancestry from `7913308` | 8033704112 (4060f8b231bd) Q1; set D from 8033731119; set E | PM-C16-06, PM-V16-06 | Reviewer, source access | Open |
| RQ-C16-09 | Is escalation of a hold that would exceed the legal maximum the intended no automatic retention choice | 8033704112 (4060f8b231bd) Q2 | PM-C16-06 | Reviewer | Open |
| RQ-C16-10 | Candidate questions: partial PM-C16-05 link to SOC 2 CC2.3 or a privacy notice subcontrol, a provider without processor terms case before linking ISO A.5.20, and personal data label mapping in PM-C16-02 | 7964286855 (d2f4db4ac02f) Q4 to Q6 | SOC 2 CC2.3; ISO A.5.20, A.5.12 | Reviewer, owner | Open |
| RQ-C16-11 | Do draft PM-C16-09 and PM-C16-10 duplicate PM-C06-03 and PM-C06-04 | 7964286855 (d2f4db4ac02f) Q7 | Draft PM-C16-09, PM-C16-10 | Reviewer | Not carried forward |

## Scope, governance and accountability (PM-C01)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C01-01 | Extend PM-V01-04 to role acknowledgement, or rely on PM-C05-08, before linking PCI 3.7.8 (open question 1); a candidate also proposed duty acknowledgement under PM-C05-02 | 7967776711 (bb6a14069c48) Q1; 8033813565 (33d50904c65a) Q5; 7964186565 (68c1cc51580d) Q2 | PCI 12.1.3, 3.7.8 | Reviewer | Open |
| RQ-C01-02 | Should a PM-C01 or PM-C15 assertion own ADR and threat model inspection (open question 2) | 7967776711 (bb6a14069c48) Q2; 8033813565 (33d50904c65a) Q5 | ISO A.8.27 | Reviewer | Partly answered: 7969375926 keeps A.8.27 unresolved until an assertion and fixture exist; no owning family named |
| RQ-C01-03 | Does manager adherence sampling need its own fixture for the ISO A.5.36 link (open question 3) | 7967776711 (bb6a14069c48) Q3 | ISO A.5.36; PM-C01-06 | Reviewer | Answered: 7969375926 limits the link to corrective closure with sampling as an explicit gap |
| RQ-C01-04 | Is the partial ISO A.5.36 link right or should it be removed, should sampling get its own assertion, is the independent reviewer stricter than the source, and is partial or unresolved right for ISO A.5.36 | 8033813565 (33d50904c65a) Q1, Q2; 7964153463 (8d9630bf0c3b) Q5; set D from 8033840302; set E | ISO A.5.36 | Reviewer | Open |
| RQ-C01-05 | Confirm the PM-C01-07 boundary against PM-C01-05, PM-C02-02, PM-C10-06 and PM-C17-04, add ISO 7.4, add a resource gap case to PM-V01-05 and widen PM-C01-05 to operating procedures (open question 4) | 7967776711 (bb6a14069c48) Q4; 8033813565 (33d50904c65a) Q5; 7964153463 (8d9630bf0c3b) Q3 | PM-C01-07; ISO 7.4, 7.1, A.5.37 | Reviewer | Partly answered: 8037185203 and 8044852443 settle the PM-C17-04 capacity input to PM-C01-05; ISO 7.4 and the procedures question are open |
| RQ-C01-06 | Are PM-C01-01 parent references on rows without a scope or governance element erroneous (open question 5) | 7967776711 (bb6a14069c48) Q5; 8033813565 (33d50904c65a) Q5; 7964153463 (8d9630bf0c3b) Q1; 7964186565 (68c1cc51580d) Q4 | PM-C01-01; PCI 3.6.1.1, 5.2.1, A3.1.2; SOC 2 PI1.1, P1.1, P8.1, CC1.4; ISO A.5.20, A.6.6, A.8.25, A.8.27, A.8.32, 7.4, A.5.37 | Reviewer, owner | Partly answered: 7966377223 directs tracking for explicit reconciliation; no decision |
| RQ-C01-07 | Is owner approval of an alternative evaluation enough, or must it also be a PM-C01-05 review input | 8033813565 (33d50904c65a) Q4 | PM-C01-07, PM-C01-05 | Reviewer | Open |
| RQ-C01-08 | Confirm the stale PM-C12 ISO A.5.36 rationale is fixed in the C12 correction | 8033813565 (33d50904c65a) Q3 | ISO A.5.36 | Reviewer | Addressed, unconfirmed: reconciled by the first PM-C12 correction pass |
| RQ-C01-09 | Does the PCI 12.2.1 matrix row lack a column so that it escapes the structural check | 7964153463 (8d9630bf0c3b) Q4 | PCI 12.2.1 | Reviewer | Open: an author check at `6932f3d` found the same six columns as the neighboring rows, so there is nothing to fix; a reviewer may close it |
| RQ-C01-10 | Candidate questions: separate PM-C01-07 from PM-C04-02, a per-change impact decision apart from PM-C09-02, and partial fits | 7964186565 (68c1cc51580d) Q1, Q3, Q5 | PCI 3.6.1.1, 5.2.1, 12.2.1; ISO 6.1.1, 7.1; draft PM-C01-09 | Reviewer | Not carried forward |

## Backup and recovery (PM-C13)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C13-01 | Confirm the PM-C13-06 boundary and whether backup copy expiry belongs in PM-C13 or PM-C06 (open question 1) | 7969519956 (966059842eaa) Q1 | PM-C13-06 | Reviewer | Answered: 7971090767 |
| RQ-C13-02 | Does ISO A.5.23 portability need a provider-independent restore fixture (open question 2) | 7969519956 (966059842eaa) Q2; 7964287258 (df32e96972e4) Q5 | ISO A.5.23 | Reviewer | Answered: 7971090767 keeps it partial until such a fixture exists |
| RQ-C13-03 | Should the provider-independent restore fixture go in PM-V13-03 or PM-C02-04, and is partial right for ISO A.5.23 | 8033951964 (c17990c11213) Q3; 8033978453 (43bf01cc9fff); set E | ISO A.5.23 | Reviewer | Open |
| RQ-C13-04 | May the recovery portion of SOC 2 CC7.4 be relied on separately (open question 3), and is the resulting partial link agreed | 7969519956 (966059842eaa) Q3; set E | SOC 2 CC7.4 | Reviewer | Partly answered: 7971090767 keeps notification and response unresolved; no comment confirms the partial link |
| RQ-C13-05 | Should PM-V13-02 test copied backup unreadability, and does failed-change recovery belong in PM-C13 (open question 4) | 7969519956 (966059842eaa) Q4 | PCI 3.5.1.2, 6.5.1 | Reviewer | Answered: 7971090767 |
| RQ-C13-06 | Keep PCI 3.5.1.2 unresolved for PM-C13 now that the integration fixture exists, or add a partial interface link | 8033951964 (c17990c11213) Q1 | PCI 3.5.1.2 | Reviewer | Open |
| RQ-C13-07 | Are PM-C13-01 parent references on rows without a recovery element erroneous (open question 5) | 7969519956 (966059842eaa) Q5; 8033951964 (c17990c11213) Q5; 7964221846 (810ddb3d2f17) Q1; 7964287258 (df32e96972e4) Q1 | PM-C13-01; PCI 12.10.2 to 12.10.7, 6.5.1; SOC 2 CC1.4; ISO 7.5.3, A.5.24, A.7.8, A.7.13 | Reviewer, owner | Partly answered: 7971090767 directs preserving reconciliation history; no decision |
| RQ-C13-08 | Should a missing independent copy have no risk acceptance route, or may the owner revise the recovery objective by a recorded decision | 8033951964 (c17990c11213) Q2 | PM-C13-06 | Reviewer, owner | Partly answered: 7971090767 states flagging alone is not sufficient; the objective revision route is undecided |
| RQ-C13-09 | Confirm recovery deficiency closure belongs in PM-C13-05, not PM-C13-03 | 8033951964 (c17990c11213) Q4 | PM-C13-05 | Reviewer | Open |
| RQ-C13-10 | Is it right for the C07 pass to align PM-C07-08 with PM-C13-06 and have PM-V07-08 supply the destruction reference | 8033951964 (c17990c11213) Q6 | PM-C07-08, PM-C13-06 | Reviewer | Answered: 7997410961 requires PM-C07-08 integration with PM-C13 restore and dependency release |
| RQ-C13-11 | Add a case where unrestored monitoring blocks reopening before accepting the links | 7964221846 (810ddb3d2f17) Q3; 7964287258 (df32e96972e4) Q6 | PCI 10.7.3, A3.3.1.1; SOC 2 CC7.4 | Reviewer | Open |
| RQ-C13-12 | Should the PCI 12.10.2 plan exercise include restore, and should PM-V13-05 trace deviations into procedure revisions | 7964221846 (810ddb3d2f17) Q5 | PCI 12.10.2, 12.10.6 | Reviewer | Open |
| RQ-C13-13 | Candidate questions on draft PM-C13-07 to PM-C13-09 and shared assertions | 7964221846 (810ddb3d2f17) Q4, Q6; 7964287258 (df32e96972e4) Q2, Q3 | Draft PM-C13-07 to PM-C13-09; PCI 3.7.5 | Reviewer | Not carried forward |

## Physical, device and media (PM-C14)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C14-01 | Does endpoint admission posture belong in PM-C14-07, and what are its boundaries (open question 1); check the posture, exception and fixture results | 7992963173 (ce0eb933d053) Q1; 8034141163 (80e53150f916) | PM-C14-07 | Reviewer | Answered: 7993584556 |
| RQ-C14-02 | Is a recorded absence of a facility plus provider evidence acceptable reliance (open question 2), and should conditional facility designs be created before scope settles | 7992963173 (ce0eb933d053) Q2; 7964152938 (232a4257be0c) Q3 | PCI 9.3.1 to 9.3.4; ISO A.5.15; BL-007, BL-008 | Reviewer, owner | Partly answered: 7993584556 treats absence as scope evidence only; actual scope stays under BL-007 and BL-008 |
| RQ-C14-03 | Where do media inventory omission and dated reconciliation fixtures belong, and should the PM-C04 links to PCI 9.4.5 and 9.4.5.1 be narrowed or removed | 7992963173 (ce0eb933d053) Q3; 8034113488 (aedacaad4873) Q1; 8034169607 (c139c652c273); 8034305143 (3b5d95410422) Q2; 8034360272 (45c2e8162a76); set E; 8037715370 (e5e395c5aa9d) Q1, Q2; 8037744192 (6608524ff87c); 8043482012 (2505857ee74e); 8043556278 (e11e5ebafe9a); 8043580908 (8fd0c7d62756); 8043970818 (5ec40149d20f) | PCI 9.4.5, 9.4.5.1; PM-V14-04; PM-C04-02, PM-C04-04 | Reviewer | Answered: 8037185203 places them in PM-V14-04; 8044852443 justifies the PM-C04-04 removal, keeps 9.4.5 partial and 9.4.5.1 provisional |
| RQ-C14-04 | Add a recipient and media item bound authorization fixture to PM-V14-04, and is partial right for PCI 9.4.4 | 8034113488 (aedacaad4873) Q2; 8034169607 (c139c652c273); set E; 8037715370 (e5e395c5aa9d) Q4; 7964152938 (232a4257be0c) Q4 | PCI 9.4.4, 9.4.1.1 | Reviewer | Partly answered: 7993584556 keeps PCI 9.4.4 partial or unresolved until recipient-bound authorization is tested; the fixture is undecided |
| RQ-C14-05 | Must provider evidence be current under PM-C02-05, including location review (open question 4), and does consuming that result settle it | 7992963173 (ce0eb933d053) Q4; 8034113488 (aedacaad4873) Q4; 7964221213 (22504b84737d) Q3 | PCI 9.4.1.2; SOC 2 A1.2 | Reviewer | Answered: 7993584556 |
| RQ-C14-06 | Are PM-C14-01 parent references on wireless, procedure and safeguard health rows erroneous, and does ISO A.5.11 information return need an assertion (open question 5) | 7992963173 (ce0eb933d053) Q5; 8034113488 (aedacaad4873) Q3; 8037715370 (e5e395c5aa9d) Q4; 8044972655 (431d4a78a485) Q4; 7964152938 (232a4257be0c) Q1; 7964221213 (22504b84737d) Q1 | PM-C14-01; PCI 1.3.3, 2.3.1, 2.3.2, 4.2.1.2, 9.1.1, 10.7.2; ISO A.5.11 | Reviewer, owner | Partly answered: 7993584556 preserves the history, including PCI 2.3.2, and the A.5.11 gap; no decision |
| RQ-C14-07 | PCI 9.4.5 keeps an unresolved PM-C06 pair: add a device inventory omission fixture to PM-V14-03, or keep the current split | 8037715370 (e5e395c5aa9d) Q3 | PCI 9.4.5; PM-V14-03 | Reviewer | Open |
| RQ-C14-08 | Should further PM-C14 corrections go to this register rather than another family pass | 8044972655 (431d4a78a485) Q3 | PM-C14 | Reviewer | Answered: 8044852443 asks for no repeated family passes; 8048958359 and 8051606791 say do not reopen completed passes |
| RQ-C14-09 | Keep point of interaction rows unresolved until an authorized scope change, or give them an absence assertion under PM-C01-03 | 7964152938 (232a4257be0c) Q2; 7964221213 (22504b84737d) Q2; 7963599632 (a4c2bd71d280) Q3 | PCI 9.5.1 | Owner, reviewer | Open |
| RQ-C14-10 | Does PM-C14-04 need explicit provider disposal evidence | 7964152938 (232a4257be0c) Q6 | SOC 2 C1.2 | Reviewer | Open |
| RQ-C14-11 | Should PM-V14-03 cover return at departure as well as loss | 7964221213 (22504b84737d) Q4 | ISO A.5.11; SOC 2 CC6.4 | Reviewer | Partly answered: 7993584556 keeps the information return gap explicit; device return at departure undecided |
| RQ-C14-12 | Do draft PM-C14-08 and the candidate PM-C14-07 duplicate other controls | 7964221213 (22504b84737d) Q5 | Draft PM-C14-08; PM-C14-07 | Reviewer | Not carried forward |

## Configuration and component inventory (PM-C04)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C04-01 | Confirm the PM-C04-06 boundary and whether one shared population reconciliation should own coverage (open question 1) | 7993785843 (805f3478d0f0) Q1; 7963956121 (06da9f57beb2) Q6 | PM-C04-06 | Reviewer | Answered: 7995458715 |
| RQ-C04-02 | Is PM-V04-02 version resolution enough, where does advisory matching belong, and should the PM-C04-02 links to PCI 6.3.1, 6.3.3 and ISO A.8.8 be partial or unresolved (open question 2) | 7993785843 (805f3478d0f0) Q2; 8034305143 (3b5d95410422) Q3; 8034333770 (e8b7da82d5b3); 8034360272 (45c2e8162a76); 8034520881 (1366c0e999dc); 8034708183 (76ad08da0d22); 8036926385 (18d734f259fc) | PCI 6.3.1, 6.3.3; ISO A.8.8 | Reviewer | Partly answered: 7995458715 then 8001359853 place exact matching in PM-V08-06 with partial matching links and require PM-C08-04 deadline evidence for 6.3.3. No comment rules on the PM-C04-02 partial status |
| RQ-C04-03 | Add a time-source drift fixture to PM-V04-04 or leave time with PM-C10-07 (open question 3) | 7993785843 (805f3478d0f0) Q3 | PCI 10.6.2; ISO A.8.17 | Reviewer | Answered: 7995458715 |
| RQ-C04-04 | Add trust co-location and retirement fixtures, or are PM-C03-04 and PM-C14-04 sole owners (open question 4) | 7993785843 (805f3478d0f0) Q4 | PCI 2.2.3; ISO A.7.14 | Reviewer | Answered: 7995458715 |
| RQ-C04-05 | Are the PM-C04-01 parent references without a configuration element erroneous, and should PCI 2.1.2 be added (open question 5) | 7993785843 (805f3478d0f0) Q5; 8034305143 (3b5d95410422) Q4; 8043531227 (7a48c77685ed) Q4; 8045091972 (ade66121d076) Q5; 7963956121 (06da9f57beb2) Q2; 7964053517 (34716478e746) Q1 | PM-C04-01; SOC 2 CC3.4, A1.1, PI1.1, C1.1; ISO 8.2, A.7.1, A.7.3, A.7.8, A.7.12 to A.7.14; PCI 9.2.2, 9.2.3, 10.3.4, 12.5.3, 2.1.2 | Reviewer, owner | Partly answered: 7995458715 preserves the references until explicit reconciliation; no decision |
| RQ-C04-06 | Supply the reference to the prior PM-C04 candidate result, or recover it or record an evidence gap | 8034305143 (3b5d95410422) Q1; set C4 | First-pass PM-C04 links | Owner | Answered: 8037185203 classes it as a missing reference to recover or record; 8043371022 supplied the candidates. The provenance remainder is RQ-X-08 |
| RQ-C04-07 | Should any of the seven pairs that both candidates linked to PM-C04-02 gain a PM-V04-02 fixture before a partial link, including certificate and wireless cases | 8043531227 (7a48c77685ed) Q1; 8045091972 (ade66121d076) Q5; 7963956121 (06da9f57beb2) Q1; 7964053517 (34716478e746) Q4 | PCI 4.2.1.1, 11.2.1, 12.5.2, 12.5.2.1, A3.2.1; SOC 2 CC3.2; ISO 4.3 | Reviewer | Partly answered: 8044852443 keeps the seven pairs unresolved and states candidate agreement is not evidence; the fixture question is open |
| RQ-C04-08 | For PCI 5.3.1, add a disabled update setting fixture to PM-V04-04, or keep PM-C08-03 as sole owner | 8043531227 (7a48c77685ed) Q2; 8045091972 (ade66121d076) Q5 | PCI 5.3.1 | Reviewer | Open |
| RQ-C04-09 | For ISO A.7.13, add a post-maintenance fixture to PM-V04-04, or remove the partial link | 8043531227 (7a48c77685ed) Q3; 8045091972 (ade66121d076) Q5 | ISO A.7.13 | Reviewer | Partly answered: 8044852443 retains the two partial dispositions; the fixture question is open |
| RQ-C04-10 | Confirm that declining the candidates' draft subcontrols is right under ADR 0010, and the candidate questions on those drafts | 8043531227 (7a48c77685ed) Q5; 8045091972 (ade66121d076) Q5; 7963956121 (06da9f57beb2) Q3, Q5; 7964053517 (34716478e746) Q2, Q3, Q5, Q6 | ADR 0010; PCI 1.2.5, 1.2.7, 2.2.3, 5.3.3, 10.6.2, 10.7.2, A3.3.1; SOC 2 CC3.4; ISO 8.2, A.7.13, A.8.17 | Reviewer, owner | Partly answered: 8044852443 accepts the dispositions at design level and rejects manufactured links; no explicit ruling on each draft |
| RQ-C04-11 | Check the PM-C04 correction result: PCI 6.3.3 partial for installed version only, and the PM-C04-06 population check | 8034333770 (e8b7da82d5b3) | PCI 6.3.3; PM-C04-06, PM-V04-06 | Reviewer | Open |
| RQ-C04-12 | Should the C08 correction confirm that PM-V08-06 consumes the PM-V04-02 coordinates and that PM-C08-07 reports against the PM-C04-06 population | 8034305143 (3b5d95410422) Q5 | PM-V08-06, PM-C08-07 | Reviewer | Answered: 8001359853 requires reporting against the independent population |

## Cryptography and key lifecycle (PM-C07)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C07-01 | Confirm the PM-C07-06 boundary and whether time-limited exceptions should share one PM-48 rule (open question 1) | 7995723724 (e5c2ba7fb448) Q1 | PM-C07-06; PM-48 | Reviewer | Answered: 7997410961 |
| RQ-C07-02 | Confirm PM-C07-07 as sole cryptographic inventory owner and the discovery coverage needed (open question 2) | 7995723724 (e5c2ba7fb448) Q2 | PM-C07-07; PCI 3.6.1.4 | Reviewer | Answered: 7997410961 |
| RQ-C07-03 | Is cryptographic erasure acceptable by media and provider, and should per-scope keys be designed (open question 3) | 7995723724 (e5c2ba7fb448) Q3 | PCI 9.4.7; SOC 2 CC6.5, P4.3; ISO A.7.14, A.8.10 | Reviewer | Answered: 7997410961 keeps erasure conditional and adds no per-scope key design |
| RQ-C07-04 | Mark PCI 9.4.7, SOC 2 CC6.5 and ISO A.7.14 partial, or is conditional enough until a method is qualified | 8034494386 (abf50bcfad1c) Q1 | PCI 9.4.7; SOC 2 CC6.5; ISO A.7.14 | Reviewer | Open |
| RQ-C07-05 | Add fixtures for default credentials, verifier form, audit secret exclusion and code misuse, or are other families the owners (open question 4) | 7995723724 (e5c2ba7fb448) Q4 | PCI 2.2.2, 8.3.7, 10.2.1.5, 6.2.4 | Reviewer | Answered: 7997410961 |
| RQ-C07-06 | Where do key portability and revocation of provider-held keys at exit belong (open question 5) | 7995723724 (e5c2ba7fb448) Q5; 8034494386 (abf50bcfad1c) Q5 | ISO A.5.23 | Reviewer | Open |
| RQ-C07-07 | Are PM-C07-01 parent references on rows without a cryptographic element erroneous (open question 6) | 7995723724 (e5c2ba7fb448) Q6; 8034494386 (abf50bcfad1c) Q5; 7963472012 (a74932e96904) Q1; 7963632719 (c5d945debcd9) Q1; 7963730525 (601f3b8d1691) Q1 | PM-C07-01; PCI 1.3.2, 4.2.2, 5.4.1, 8.3.1, 8.3.5, 8.3.6, 8.4.1 to 8.4.3, 8.5.1, 10.3.3, 12.3.1, 12.3.2, 12.8.1 to 12.8.4; SOC 2 CC9.2, P6.1, P6.4; ISO A.5.19, A.8.12, A.8.21 | Reviewer, owner | Partly answered: 7966377223 directs tracking for explicit reconciliation; no decision |
| RQ-C07-08 | Is a contract reference to PM-48 exception rules enough, or should PM-V07-06 name PM-VRULE-15 | 8034494386 (abf50bcfad1c) Q2 | PM-V07-06; PM-VRULE-15 | Reviewer | Open |
| RQ-C07-09 | Should the recorded interval for ending connections after exception expiry have a maximum, and who sets it | 8034494386 (abf50bcfad1c) Q3 | PM-C07-06; PCI 1.2.6, 2.2.5 | Reviewer, owner | Open |
| RQ-C07-10 | Check the PM-C07 correction result for exceptions, inventory and key lifecycle | 8034520881 (1366c0e999dc) | PM-C07-06 to PM-C07-08; PCI 1.2.6, 2.2.5, 3.6.1.4, 9.4.7; SOC 2 CC6.5; ISO A.7.14 | Reviewer | Open |
| RQ-C07-11 | Candidate questions: a PM-C07 governance subcontrol, provider key custody, proportionality of seven new subcontrols, weaker fits, secondary PM-C07-04 links, forwarded log encryption and email sender authentication within the boundary, and changes to existing PM-C07-02, PM-C07-04 and PM-C07-05 | 7963472012 (a74932e96904) Q3 to Q6; 7963632719 (c5d945debcd9) Q2 to Q4, Q6, Q7; 7963730525 (601f3b8d1691) Q2 to Q4 | PCI 3.1.1, 3.1.2, 4.1.1, 4.1.2, 10.3.3, 5.4.1, 12.8; ISO A.5.19, A.5.23, A.6.7, A.7.9; draft PM-C07-09 to PM-C07-12 | Reviewer, owner, source access | Not carried forward |

## Threat exposure and malware (PM-C08)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C08-01 | Is PM-V08-06 the home for advisory matching and should PCI 6.3.1, 6.3.3 and ISO A.8.8 link PM-C08-06 (open question 1); are the two partial links what was meant | 7997680283 (2ebb676906b4) Q1; 8034681550 (19b4bcb3dfc3); 8034708183 (76ad08da0d22); 8036926385 (18d734f259fc) | PCI 6.3.1, 6.3.3; ISO A.8.8 | Reviewer | Answered: 8001359853; 8037185203 finds the two partial links appropriate in principle |
| RQ-C08-02 | Should PM-C08-07 support general monitoring rows (open question 2) | 7997680283 (2ebb676906b4) Q2 | SOC 2 CC4.1, CC7.2; ISO A.8.16 | Reviewer | Answered: 8001359853 |
| RQ-C08-03 | Does a private reporting channel need its own design, and which family owns it (open question 3) | 7997680283 (2ebb676906b4) Q3; 8034681550 (19b4bcb3dfc3) Q6 | PCI A1.2.3 | Reviewer | Answered: 8001359853 and 8037185203 give it to PM-C12 |
| RQ-C08-04 | Is PM-C03-07 enough for intrusion detection content currency and covert communication (open question 4) | 7997680283 (2ebb676906b4) Q4 | PCI 11.5.1, 11.5.1.1 | Reviewer | Answered: 8001359853 |
| RQ-C08-05 | Are PM-C08-01 parent references without a vulnerability or malware element erroneous (open question 5) | 7997680283 (2ebb676906b4) Q5; 8034681550 (19b4bcb3dfc3) Q5; 7963956672 (3c96d9fa97f1) Q1; 7964054023 (4c64982f58c7) Q2 | PM-C08-01; PCI 2.2.6, 6.2.3, 10.4.1, 10.6.1, 12.3.2, 12.3.3; SOC 2 CC6.6; ISO A.7.13, A.8.23 | Reviewer, owner | Partly answered: 8001359853 preserves parent-reference history; no decision |
| RQ-C08-06 | The review states a critical and high one-month limit but the PCI 6.3.3 matrix row says critical; correct the row after source reconciliation | 8034681550 (19b4bcb3dfc3) Q1 | PCI 6.3.3; BL-004 | Source access, reviewer | Open |
| RQ-C08-07 | Add a partial PM-C08-06 link to PCI 6.3.3 | 8034681550 (19b4bcb3dfc3) Q2 | PCI 6.3.3 | Reviewer | Open |
| RQ-C08-08 | Mark the existing PM-C08-02 and PM-C08-04 links to PCI 6.3.1 and ISO A.8.8 partial | 8034681550 (19b4bcb3dfc3) Q3 | PCI 6.3.1; ISO A.8.8 | Reviewer | Open |
| RQ-C08-09 | Is comparison with the PM-C04-03 approved configuration plus harmless test checks independent enough for altered protection | 8034681550 (19b4bcb3dfc3) Q4 | PM-C08-07, PM-V08-07 | Reviewer | Partly answered: 8001359853 requires testing against an independent population, not producer self-report; sufficiency of this method is undecided |
| RQ-C08-10 | Do the PM-C08-06 fail-closed cases, checked against repository TAS-01, TAS-03, SEC-009 and SEC-012 text, match the issue | 8034708183 (76ad08da0d22); 8036926385 (18d734f259fc) | PM-V08-06, PM-V09-06 | Reviewer | Answered: 8037185203 |
| RQ-C08-11 | Candidate questions: end-of-life reading of unsupported, tamper placement of PCI 5.3.5, mount-triggered and non-patch finding cases, PM-C08-07 versus PM-C09-03 ownership, a separate detection tool subcontrol and six new subcontrols | 7963956672 (3c96d9fa97f1) Q2 to Q5; 7964054023 (4c64982f58c7) Q3 to Q6, Q8 | PCI 12.3.4, 5.2.3, A3.3.1, 5.3.5, 5.3.3, 11.4.4; ISO A.5.21; draft PM-C08-08 to PM-C08-11 | Reviewer, owner | Not carried forward |

## Incident detection and response (PM-C12)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C12-01 | Confirm the PM-C12-06 boundary, shared intake for conduct concerns, and links to PCI A1.2.3 and ISO A.6.8 (open question 1) | 8001673505 (edee6fb21456) Q1 | PM-C12-06; SOC 2 CC1.1; PCI A1.2.3; ISO A.6.8 | Reviewer | Answered: 8037185203 |
| RQ-C12-02 | Should PCI 12.10.7 and A3.2.5.2 link PM-C12-07, with residual backups handled by PM-C06-04 and PM-C13-06 (open question 2); are the eight new partial links intended and should the PM-C12-03 links be access restriction only | 8001673505 (edee6fb21456) Q2; 8037436046 (d3fb9c7fbc9e); 8037464293 (a86970358fa7); 8037577694 (ac84e21f4700); 8037744192 (6608524ff87c); 8043482012 (2505857ee74e); 8043556278 (e11e5ebafe9a); 8043580908 (8fd0c7d62756); 8043970818 (5ec40149d20f) | PCI 12.10.7, A3.2.5.2, A1.2.3, 12.10.1, 12.10.2, 12.10.6; ISO A.6.8, A.5.24 | Reviewer | Answered: 8037185203; 8044852443 confirms the partial links and the access restriction only scope |
| RQ-C12-03 | Should PM-V12-03 gain a data access restriction fixture, or could the PM-C12-03 links be removed | 8045216255 (4dfb10242329) Q4 | PM-V12-03; PCI 12.10.7, A3.2.5.2 | Reviewer | Answered: 8048958359 requested the fixture; 8051606791 accepts it at design level, unexecuted |
| RQ-C12-04 | Should PCI 12.10.1, 12.10.2, 12.10.6 and ISO A.5.24 link PM-C12-08 (open question 3, first part) | 8001673505 (edee6fb21456) Q3; 7963599632 (a4c2bd71d280) Q5 | PCI 12.10.1, 12.10.2, 12.10.6; ISO A.5.24 | Reviewer | Answered: 8037185203 |
| RQ-C12-05 | Where is 24-hour response availability tested, and is the PM-C12-08 coverage window enough (open question 3, second part) | 8001673505 (edee6fb21456) Q3; 8037407821 (4440581f43ae) Q3; 8045216255 (4dfb10242329) Q6; 8049039272 (d401082d9c83) Q4 | PCI 12.10.3 | Reviewer, test execution | Open: 8044852443 asks that the gap be retained |
| RQ-C12-06 | Must a measured alert-to-triage deadline be added to PM-V12-02 before relying on the links (open question 4) | 8001673505 (edee6fb21456) Q4; 8037407821 (4440581f43ae) Q6; 8045216255 (4dfb10242329) Q6; 8049039272 (d401082d9c83) Q4 | PCI 6.4.2, A3.5.1 | Reviewer | Open: 8044852443 asks that the gap be retained |
| RQ-C12-07 | Are PM-C12-01 parent references erroneous, or do they imply an untested routing obligation (open question 5) | 8001673505 (edee6fb21456) Q5; 8037407821 (4440581f43ae) Q6; 8045216255 (4dfb10242329) Q6; 8049039272 (d401082d9c83) Q4; 7963471615 (9662f8b9f12a) Q1; 7963599632 (a4c2bd71d280) Q1; 7963665080 (f1a403054ea7) Q1 | PM-C12-01; PCI 7.2.4, 7.2.5.1, 8.2.2, 8.2.5, 8.2.7, 8.3.3, 8.3.4, 8.3.9, 8.3.10.1, 8.5.1, 9.4.6, 9.4.7, 10.2.1.4, 10.2.1.6, 10.3.4, 10.4.2.1, 10.6.3, 11.5.2, 12.6.1 to 12.6.3.2; SOC 2 C1.2, P4.3, CC1.5 | Reviewer, owner | Partly answered: 8037185203 preserves original parent history; no decision |
| RQ-C12-08 | Should SOC 2 CC7.4 also link PM-C12-04 and PM-C12-05, or stay partial until executed evidence exists | 8037407821 (4440581f43ae) Q1 | SOC 2 CC7.4 | Reviewer, test execution | Answered: 8037185203 keeps CC7.4 partial until notification decision, response and recovery evidence are linked |
| RQ-C12-09 | Narrow the first-pass PM-C12-02 links to PCI A1.2.3 and ISO A.6.8 to triage routing, and mark PM-C12-03 to PCI 12.10.1 partial | 8037407821 (4440581f43ae) Q2; 8045216255 (4dfb10242329) Q3 | PCI A1.2.3, 12.10.1; ISO A.6.8 | Reviewer | Open |
| RQ-C12-10 | Should PM-V12-06 add reporter acknowledgment | 8037407821 (4440581f43ae) Q4 | ISO A.6.8; PM-V12-06 | Reviewer | Open |
| RQ-C12-11 | Are the 12-month exercise baseline and an undetermined-source closure exit acceptable | 8037407821 (4440581f43ae) Q5 | PM-C12-07, PM-C12-08; PCI 12.10.2 | Reviewer | Open |
| RQ-C12-12 | Is keeping the first-pass label for the PM-C12-03 links as history, with their location noted, enough | 8045216255 (4dfb10242329) Q5 | PCI 12.10.7, A3.2.5.2 | Reviewer | Open |
| RQ-C12-13 | Should the PM-V12-03 fixture cover write and delete, does derived copies cover embeddings and model context, and does the fixture count toward the partial links alone or with the PM-C12-07 cases | 8049039272 (d401082d9c83) Q1 to Q3 | PM-V12-03, PM-C12-07, PM-C10-04; PCI 12.10.7, A3.2.5.2 | Reviewer, test execution | Partly answered: 8051606791 requests no further correction, keeps the links partial and provisional and the fixture unexecuted; the three detail questions are not ruled on |
| RQ-C12-14 | Review the PM-C12 and PM-C17 first passes so they can be corrected | 8034520881 (1366c0e999dc); 8034548983 (e2a98978c353); 8034708183 (76ad08da0d22); 8035122656 (820107ff680b); 8036926385 (18d734f259fc) | PM-C12, PM-C17 | Reviewer | Answered: 8037185203 |
| RQ-C12-15 | Candidate questions still relevant: break-glass access during incidents, triage of blocked prohibited data intake, whether control failure includes missed reviews and overdue patches, internal and crisis communication, incident trends to management review, second or qualified links, and the PM-C10-06 and PM-C12-02 split | 7963471615 (9662f8b9f12a) Q2 to Q6; 7963599632 (a4c2bd71d280) Q2, Q4, Q6, Q7; 7963665080 (f1a403054ea7) Q3 | PCI 8.2.2, 8.6.1, 3.3.1, 6.5.5, 10.4.2.1, 6.3.3, 10.4.3; SOC 2 CC2.2, CC9.1, CC4.2; ISO 9.3.2, 9.3.3 | Reviewer | Open |
| RQ-C12-16 | Widen the PM-C12-03 test to data quarantine instead of a new subcontrol | 7963665080 (f1a403054ea7) Q2 | PM-C12-03, PM-C12-06 | Reviewer | Overtaken: the PM-C12-03 contract and planned fixture now cover data access restriction under 8048958359 |

## Resource and capacity (PM-C17)

| ID | Question | Sources, comment (task) | Concerns | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| RQ-C17-01 | Is the PM-C17-01 parent reference on ISO 5.1 intended, and should ISO 5.1 be reconciled across all its parents (open question 1) | 8032513127 (fa095c6b7e7c) Q1; 8032540468 (01043d27a7c4); 8032594957 (6cb9f6ce604d); 7964254695 (a0e8e77599e8) Q1, Q3 | ISO 5.1; BL-006 | Reviewer, source access | Partly answered: 8037185203 and 8044852443 keep the reference and its history pending source reconciliation; the decision depends on BL-006 |
| RQ-C17-02 | Should the PM-C17-04 capacity decision become a PM-C01-05 management review input (open question 2) | 8032513127 (fa095c6b7e7c) Q2; 8032540468 (01043d27a7c4); 8032594957 (6cb9f6ce604d) | PM-C17-04, PM-C01-05 | Reviewer | Answered: 8037185203 |
| RQ-C17-03 | Confirm the PM-C17-04 links to ISO 6.2, 7.1 and 9.1 are limited to technical capacity (open question 3) | 8032513127 (fa095c6b7e7c) Q3; 8032540468 (01043d27a7c4); 8032594957 (6cb9f6ce604d); 7964254695 (a0e8e77599e8) Q2 | ISO 6.2, 7.1, 9.1 | Reviewer | Answered: 8037185203. The link row annotation follows 8044852443 |
| RQ-C17-04 | Accept the direct PM-C01-05 edit by the C17 pass, or move it to a PM-C01 follow-up | 8037548756 (7c3237b8ff5f) Q1; 8037577694 (ac84e21f4700); 8037744192 (6608524ff87c); 8043482012 (2505857ee74e); 8043556278 (e11e5ebafe9a); 8043580908 (8fd0c7d62756); 8043970818 (5ec40149d20f) | PM-C01-05, PM-V01-05 | Reviewer | Answered: 8044852443 |
| RQ-C17-05 | Narrow earlier PM-C02 and PM-C11 rationales that give PM-C17-04 broader duties than technical capacity | 8037548756 (7c3237b8ff5f) Q2 | ISO 6.2, 7.1, 9.1; SOC 2 CC3.1, CC9.1 | Reviewer | Addressed, unconfirmed: narrowed in PM-45 revision 0.53, with the same fix in PM-C12 |
| RQ-C17-06 | Mark the PM-C17-04 links to SOC 2 CC3.1 and CC9.1 partial | 8037548756 (7c3237b8ff5f) Q3 | SOC 2 CC3.1, CC9.1 | Reviewer | Addressed, unconfirmed: marked partial, technical capacity only, in PM-45 revision 0.53 |
| RQ-C17-07 | Confirm the intended ref: the pass ran on stack head `5e8908b`, not the first-pass branch | 8037548756 (7c3237b8ff5f) Q4 | PM-C17 | Reviewer | Overtaken: 8044852443 reviewed the stack built on that head |

## Trace of the three named coordination reports

| Report | Questions carried | Register rows |
| --- | --- | --- |
| 8034333770 (`e8b7da82d5b3`) | Media inventory placement, PCI 9.4.4 fixture, PM-C04 candidate reference, advisory matching, PM-C04 result check, earlier-pass questions for PM-C05, PM-C03, PM-C15, PM-C06, PM-C09, PM-C11, PM-C16, PM-C01 and PM-C13, item-by-item PM-C15 and PM-C06 review, cut-off rows | RQ-C14-03, RQ-C14-04, RQ-C04-06, RQ-C04-02, RQ-C04-11, RQ-C05-01, RQ-C03-15, RQ-C15-08, RQ-C06-09, RQ-C09-08, RQ-C09-11, RQ-C09-12, RQ-C11-07, RQ-C16-08, RQ-C01-04, RQ-C13-03, RQ-C13-04, RQ-C15-07, RQ-X-16 |
| 8034520881 (`1366c0e999dc`) | As above, plus PM-C04-02 partial or unresolved, PM-C07 result check, PM-C07 branch publication, PM-C12 and PM-C17 first-pass review | The rows above, plus RQ-C07-10, RQ-X-15, RQ-C12-14 |
| 8036926385 (`18d734f259fc`) | As for `e8b7da82d5b3`, plus the two partial PM-C08-06 links, the TAS check of PM-C08-06 negative cases, PM-C12 and PM-C17 first-pass review and the stack head review | The rows for `e8b7da82d5b3`, plus RQ-C08-01, RQ-C08-10, RQ-C12-14, RQ-X-10 |

## Totals

| Measure | Count |
| --- | ---: |
| Reports searched | 204 |
| Reports containing questions | 148 |
| Distinct questions (rows) | 204 |
| Open | 95 |
| Partly answered | 46 |
| Answered | 45 |
| Addressed, unconfirmed | 6 |
| Overtaken | 3 |
| Not carried forward | 9 |

By section: cross-cutting 20, PM-C05 9, PM-C03 15, PM-C15 8, PM-C06 11, PM-C09 14, PM-C02 12, PM-C11 12, PM-C16 11, PM-C01 10, PM-C13 13, PM-C14 12, PM-C04 12, PM-C07 11, PM-C08 11, PM-C12 16, PM-C17 7. The row count equalling the report count is a coincidence.

Answered rows are answered only by the cited comment. None of them closes a finding, blocker or gate.

## Acceptance criteria

- [ ] The reviewer confirms or corrects each row's status and answer citation.
- [ ] The owner and reviewer assign each open row to a decision, a correction, source access or test execution, or record why it stays open.
- [ ] Rows marked not carried forward or overtaken are closed or reopened by the reviewer, not by the author.

## Related references

PM-45 control implementation design, PM-46 blocker register, PM-37 remediation plan, the session continuity record, the findings register and the evidence package PM-REV-019.

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed register for comment 8044852443 from all 204 execution-side reports and 27 owner and reviewer comments |
| 0.2 | 2026-12-25 | RQ-X-11 changed from partly answered to answered, citing comment 8068411789; totals now 46 partly answered and 45 answered. Comments 8068053706 and 8068411789 checked for answers; reports after 8056853230 not searched again. No other row changed |
| 0.3 | 2026-12-25 | Fixes under comment 8077230620: RQ-C06-11, RQ-C17-05 and RQ-C17-06 changed from open to addressed, unconfirmed; notes added to RQ-C03-04, RQ-C01-09 and RQ-X-19 without a status change. Totals now 95 open and 6 addressed, unconfirmed. No question is marked answered by this revision, and later reports were not searched. The points are listed in PM-REV-032 |
