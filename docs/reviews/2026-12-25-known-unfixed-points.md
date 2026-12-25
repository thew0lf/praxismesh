# Known unfixed points in finished work

| Document control | Value |
| --- | --- |
| Identifier | PM-REV-032 |
| Revision | 0.1 |
| Date | 2026-12-25 |
| Owner | GGCLTMGT |
| Baseline | `6932f3d5ba0675005cde80e60139c4d84b4bde37` |
| Request | Comment 8077230620: list any known unfixed finding in finished work once, and fix all of them in one pass |
| Status | Proposed and unreviewed. Author-compiled list and author-level fixes; no acceptance or closure |

## Purpose and scope

This record lists, once, the points in the finished RM-08 passes, the design packages and the baseline pages they affect that the execution side knows are wrong or incomplete. It states which were fixed in this pass and why the others were not. The rule it follows is in [PM-35](../REMEDIATION_PROCESS.md#review-and-fix-rule).

A point is listed when a document contradicts itself, contradicts a later recorded correction, or carries a limit that an earlier record already admits. The list was compiled from the owner and reviewer comments, the [unresolved-question register](2026-12-25-rm08-unresolved-question-register.md) (PM-REV-020), the questions in the later package reports and a search for the same problem in related documents. It is not a new review of any family or package, so it does not show that no other defect exists.

The 140 numbered findings, including all 19 RM-08 findings, and BL-001 to BL-009 have their own registers. They stay open and are not repeated here.

## Fixed in this pass

| ID | Point | Source | Fix | Where |
| --- | --- | --- | --- | --- |
| KP-01 | The PM-C12 rationale for SOC 2 P4.3 named PM-C06-08 as the deletion control, although that contract leaves deletion with PM-C06-04 | RQ-C06-11 | Names PM-C06-04 and PM-C06-05 | [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#known-unfixed-points-correction) |
| KP-02 | Six rationales gave PM-C17-04 objectives, resource allocation, performance measures or continuity duties, although it supplies technical capacity evidence only since the correction for comment 8037185203. RQ-C17-05 covered PM-C02 and PM-C11; the same problem was found in PM-C12 | RQ-C17-05 | Each names the control that owns the duty and limits PM-C17-04 | PM-45, PM-C02, PM-C11 and PM-C12 pair dispositions |
| KP-03 | The PM-C17-04 link row showed SOC 2 CC3.1 and CC9.1 as full links under the same limit | RQ-C17-06 | Both marked partial, technical capacity only, with a scope row for each | PM-45 link row and correction section |
| KP-04 | Eleven rationales in five sections said "see open question" where the section has no such list, and one PM-C02 rationale cited an open question on PM-C09-02 with no location | RQ-C03-04 for two rows; the rest found by search | Each names its register row | PM-45, PM-C05, PM-C03, PM-C15, PM-C06, PM-C09 and PM-C02 pair dispositions |
| KP-05 | Seven baseline pages name candidates that the proposed decisions leave out of the first version, with no pointer to those decisions | Question 4 of report 8069337064 for PM-04; the rest found by search | A pointer marked proposed and unreviewed; the existing text is unchanged | PM-04, PM-05, PM-07, PM-08, PM-10, PM-14 and PM-17 |

No link, identifier, contract, pass condition or pair disposition changed. KP-03 is an author reading of the PM-C17-04 contract. Comment 8068411789 had deferred unreviewed classifications; the later comment 8077230620 governs here, and the reviewer may reverse the marking.

## Not fixed, with the reason

| ID | Point | Reason | What would resolve it |
| --- | --- | --- | --- |
| LP-01 | The PCI 6.3.3 matrix row says critical patches within one month; PM-C08-04 says critical or high (RQ-C08-06) | Outside source access: the published requirement text decides which is right (BL-004) | Authorized reading of PCI DSS 6.3.3 |
| LP-02 | Other row wording, conditions and intervals, and the questioned parent references, are not reconciled with the published standards (RQ-X-13 and the parent-reference rows of each family) | Outside source access (BL-004 to BL-006) | Authorized texts, then a recorded matrix change with history |
| LP-03 | ADR 0024 provider facts: PF-01, PF-05 and PF-08 to PF-11 are open, PF-07 is partly documented, and PF-03 and PF-04 have a qualification remainder | Outside source access, and a real account for the remainders. Bedrock is deferred and does not hold up other work | Dated provider documentation; authorized qualification later |
| LP-04 | NF-2 and NF-4 are reconstructed fixtures, and the exact edits and all nine checker input digests are not recorded (ER-02, ER-03) | Needs an independent run; these values must be measured, not written by the author | A run that follows step 5 of [PM-REV-019](2026-12-25-rm08-verification-evidence-guide.md) |
| LP-05 | The two PM-C04 candidate reviews are not pinned by a digest (RQ-X-08) | Needs a digest measured outside the document author | A measured digest of comments 7963956121 and 7964053517, or independent confirmation against them |
| LP-06 | The checker counts partial and provisional links as mapped (RQ-X-12) | Needs the owner: it changes a tool and what the reported count means | Owner decision on counting, then an authorized tool change |
| LP-07 | Every planned verification case is unexecuted | Needs a running product | Execution at the applicable gates |
| LP-08 | The PCI 12.2.1 matrix row lacks a column (RQ-C01-09) | Factually wrong at this baseline: the row has the same six columns as the rows before and after it | Nothing to fix; the reviewer may close the question |

## Not on this list

Register questions that ask the reviewer to choose between designs, such as adding a fixture, merging two controls or confirming a boundary, are decisions, not known errors. They stay in PM-REV-020. If the reviewer considers one of them a finding, naming its register ID and the expected result is enough for it to be fixed with the others.

PM-REV-020 covers reports up to comment 8056853230. The questions in the later design package reports are in those reports and belong to each package's single review.

## Verification

- The structural checker must report zero errors with unchanged counts: 103 subcontrols, 1092 links, 1009 of 1509 parent pairs and 500 gaps.
- The BL-008 totals and all sixteen per-family gap counts were compared with the full checker output for the baseline and match. This is an author check for RQ-X-19, not independent confirmation.
- No verification case was executed.

## Acceptance criteria

- [ ] The reviewer confirms KP-01 to KP-05, or states the expected result where one is wrong.
- [ ] The reviewer adds any other known unfixed point in finished work, in one comment.
- [ ] Each point LP-01 to LP-07 is resolved by the stated source, owner, measurement or execution, and LP-08 is closed or reopened by the reviewer.

## Related references

[Remediation process](../REMEDIATION_PROCESS.md), [remediation plan](../REMEDIATION_PLAN.md), [blocker register](../REMEDIATION_BLOCKERS.md), [findings register](../FINDINGS_REGISTER.md) and [session continuity](../SESSION_CONTINUITY.md).

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed list for comment 8077230620: five points fixed, eight not fixed with reasons |
