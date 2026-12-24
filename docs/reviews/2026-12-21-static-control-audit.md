# PraxisMesh static architecture and control audit

| Document control | Value |
| --- | --- |
| Identifier | RM08-STATIC-2026-12-21 (author-level checkpoint) |
| Date | 2026-12-21 |
| Reviewed Git revision | `9cb8de5ecadd5c84cf4bd94d304837f4f663960d` |
| Scope | Whole-tree documentation and control-traceability checks |
| Status | Author-level static verification performed; gaps retained; independent acceptance pending |

## Executive disposition

The owner approved continuation and requested all feasible checks. All 17 shared control families now have narrower implementation designs. The initial decomposition contains 74 subcontrols in addition to the 17 parent bundles. These are design intents, not deployed controls or executed verification tests.

The checked Git tree contained 94 files, including 89 Markdown documents, two SVGs, LICENSE, NOTICE and .gitignore. All 94 files were retrieved and subjected to relevant static checks. There is no application code or GitHub Actions workflow in this snapshot. The branch response reported main as unprotected; a fresh ruleset API request was rejected by the connector, so current ruleset state was not independently re-established. BL-009 remains a product launch and protected-release acceptance dependency, not a block on authorized architecture documentation.

## Executed checks

| Check | Observed result | Disposition |
| --- | --- | --- |
| Framework detail rows and unique verification IDs | PCI 280; SOC 2 61; ISO 123; 464 total; no duplicate or identifier mismatch | Pass — structural |
| Framework index-to-detail sets | 250 PCI, 61 SOC 2 and 93 ISO; 404 checked; no missing or mismatched detail sets | Pass — structural |
| Parent references | 1,509 links; all resolve to 17 defined bundles | Pass — structural |
| Shared control IDs and verification IDs | 91 of each (17 parents, 74 subcontrols); unique and one-to-one | Pass — structural |
| Initial narrower crosswalk | 388 unique links; every subcontrol has an initial link; all linked requirements exist and have compatible parent | Pass — structural |
| Per-requirement narrower coverage | 258 of 464 have at least one link; 206 have none | Open — incomplete coverage |
| Per-parent narrower coverage | 341 of 1,509 requirement/family pairs have at least one linked subcontrol; 1,168 remain | Open — incomplete coverage |
| Architecture requirements | 28 unique IDs | Pass — inventory |
| Findings and package assignments | 140 unique findings; 140 unique package assignments; no missing or duplicate assignment | Pass — inventory |
| Risk records and primary package assignments | 18 unique risks; 18 unique assignments; no omissions or unexpected IDs | Pass — inventory |
| Active findings | RM-08 19 and RM-02 12, all present | Pass — retention |
| Rules and topology verification IDs | 16 rules and 12 topology intents; unique | Pass — inventory |
| Blocker register | Nine unique blockers, all retained | Pass — retention |
| Roadmap completion gates | Nine phases; 14 gates each; 126 total; none marked accepted | Pass — retention |
| Relative file targets | 972 Markdown/HTML relative target occurrences across 89 Markdown files; all target paths exist in tree | Pass — static path check |
| Internal heading fragments | 592 occurrences, 49 distinct target/fragment pairs; all resolve using GitHub-style heading normalization | Pass — static heading check, not rendered verification |
| Markdown structure | No detected table-width mismatch or unclosed fenced code blocks in 89 files | Pass — limited parser |
| Sensitive-data pattern screen | No matches in 94 file bodies for the limited credential, private-key, internal-brand and private-link patterns | Pass — basic screen only |
| License and attribution | LICENSE contains Apache 2.0 identification; NOTICE and README retain GGCLTMGT attribution; no header byline reintroduced | Pass — presence and attribution check, not full license audit |
| Logo assets | Both SVGs have opening/closing root tags; no detected scripts, event-handler attributes or external href/src | Pass — limited static screen, not XML/rendering certification |
| Hosted repository protection | Branch response reports main unprotected; current ruleset query unavailable | Open — BL-009 |
| CI and executable software | No application code or workflow in snapshot | Not run — no applicable executable target |

The initial check rejected a proposed PCI 1.2.2 link to PM-C04 because the existing parent assignment did not support it. Corrected the candidate link to PCI 1.2.8 before publication, and revalidated the complete crosswalk. Two audit-parser artifacts were also resolved: an auxiliary PCI source-review table was initially counted as 11 extra index rows, and a first finding-ID pattern omitted the LIC namespace. The corrected audit excludes the source-review table and includes every finding namespace. These are corrections to the checking method, not unresolved repository defects.

### Method and limits

Retrieved file bodies at the immutable commit, enumerated the recursive Git tree, and checked unique identifiers, corresponding control/test IDs, matching parent sets and assignment populations. Crosswalk pairs were parsed only from narrower-control crosswalk rows. Relative Markdown and HTML link targets were normalized against the Git tree; heading fragment targets were checked against normalized headings outside fenced blocks, including duplicate-heading suffix handling. Table column counts were compared with their separators, ignoring escaped pipes. Pattern screening is intentionally narrow; it is not a qualified DLP/secret scanner, history audit or independent security review. External URL reachability, all normative source locators and publisher-copy identity were not reverified in this pass. Prior source-review statements are historical and remain provisional where not reproducibly confirmed. The full normative source review, actual scope, SoA, named control owners, precise acceptance criteria, license compatibility of future dependencies, rendered Mermaid/site/PDF accessibility, runtime/negative/security tests and independent acceptance remain pending.

## Coverage gaps by family

Each parent-to-requirement pair must receive one or more genuinely relevant narrower control links or a documented, reviewed reason that an additional decomposition is needed. The counts below are a structural planning measure only, not a compliance score. Do not add generic links simply to improve the count.

| Family | Parent links | Pairs with a narrower link | Remaining pairs | Existing narrower links |
| --- | ---: | ---: | ---: | ---: |
| PM-C01 | 109 | 23 | 86 | 23 |
| PM-C02 | 117 | 25 | 92 | 27 |
| PM-C03 | 92 | 21 | 71 | 24 |
| PM-C04 | 87 | 16 | 71 | 18 |
| PM-C05 | 154 | 32 | 122 | 36 |
| PM-C06 | 113 | 17 | 96 | 21 |
| PM-C07 | 109 | 24 | 85 | 26 |
| PM-C08 | 66 | 19 | 47 | 22 |
| PM-C09 | 76 | 16 | 60 | 19 |
| PM-C10 | 168 | 22 | 146 | 28 |
| PM-C11 | 79 | 17 | 62 | 17 |
| PM-C12 | 116 | 20 | 96 | 21 |
| PM-C13 | 45 | 15 | 30 | 18 |
| PM-C14 | 56 | 19 | 37 | 20 |
| PM-C15 | 57 | 21 | 36 | 28 |
| PM-C16 | 51 | 21 | 30 | 22 |
| PM-C17 | 14 | 13 | 1 | 18 |
| Total | 1509 | 341 | 1168 | 388 |

The 206 completely unlinked framework rows are the first priority; then address remaining parent-family gaps, beginning with the affected basic-package audit, identity, execution, data and release controls. For each candidate link review the actual requirement design, parent responsibility, source condition and test assertion. If no narrower design fits, create an independently testable subcontrol with a stable ID; never invent applicability or approval. This worklist is generated from the reviewed immutable checkpoint. A subsequent change requires regeneration rather than silently deleting entries.

### Explicit unlinked framework rows

**PCI (167):** 1-1-1, 1-1-2, 1-2-2, 1-2-4, 1-2-6, 1-2-7, 1-3-3, 1-4-1, 1-4-3, 1-4-4, 1-4-5, 1-5-1, 2-1-1, 2-1-2, 2-2-3, 2-2-5, 2-2-6, 2-3-1, 2-3-2, 3-1-1, 3-1-2, 3-3-1-1, 3-3-1-2, 3-3-1-3, 3-3-2, 3-3-3, 3-4-2, 3-5-1-1, 3-5-1-2, 3-5-1-3, 3-6-1-1, 3-6-1-3, 3-6-1-4, 3-7-2, 3-7-6, 3-7-7, 3-7-9, 4-1-1, 4-1-2, 4-2-1-2, 5-1-1, 5-1-2, 5-2-2, 5-2-3, 5-2-3-1, 5-3-2, 5-3-2-1, 5-3-3, 5-3-4, 6-1-1, 6-1-2, 6-2-1, 6-2-2, 6-4-1, 6-4-2, 6-4-3, 6-5-6, 7-1-1, 7-1-2, 7-2-5-1, 7-2-6, 7-3-3, 8-1-1, 8-1-2, 8-2-2, 8-2-3, 8-2-7, 8-2-8, 8-3-3, 8-3-4, 8-3-6, 8-3-7, 8-3-8, 8-3-9, 8-3-10, 8-3-10-1, 8-3-11, 9-1-1, 9-1-2, 9-2-1-1, 9-2-2, 9-2-3, 9-2-4, 9-3-1, 9-3-1-1, 9-3-2, 9-3-3, 9-3-4, 9-4-1-1, 9-4-1-2, 9-4-2, 9-4-4, 9-4-5, 9-4-5-1, 9-5-1, 9-5-1-1, 9-5-1-2, 9-5-1-2-1, 9-5-1-3, 10-1-1, 10-1-2, 10-2-1-1, 10-2-1-2, 10-2-1-3, 10-2-1-4, 10-2-1-5, 10-2-1-6, 10-2-1-7, 10-6-1, 10-6-2, 10-6-3, 10-7-1, 10-7-3, 11-1-1, 11-1-2, 11-2-1, 11-2-2, 11-5-1, 11-5-1-1, 11-6-1, 12-1-1, 12-1-2, 12-1-3, 12-1-4, 12-2-1, 12-3-2, 12-3-3, 12-3-4, 12-4-1, 12-4-2, 12-4-2-1, 12-5-3, 12-6-3-1, 12-6-3-2, 12-7-1, 12-9-1, 12-9-2, 12-10-3, 12-10-4-1, 12-10-7, A1-1-4, A1-2-1, A1-2-2, A1-2-3, A2-1-1, A2-1-2, A2-1-3, A3-1-1, A3-1-2, A3-1-3, A3-1-4, A3-2-1, A3-2-2, A3-2-2-1, A3-2-3, A3-2-4, A3-2-5, A3-2-5-1, A3-2-5-2, A3-2-6, A3-2-6-1, A3-3-1, A3-3-1-1, A3-3-2, A3-3-3, A3-4-1, A3-5-1.

**SOC (10):** CC1-1, CC2-2, CC5-1, CC5-2, CC5-3, P3-2, P4-1, P6-2, P6-7, P7-1.

**ISO (29):** 4-1, 4-4, 6-1-1, 6-3, 7-5-1, 7-5-2, 8-1, 8-2, 8-3, 10-1, A-5-1, A-5-4, A-5-6, A-5-7, A-5-8, A-5-10, A-5-24, A-6-1, A-6-2, A-6-4, A-6-6, A-7-3, A-7-4, A-7-6, A-8-1, A-8-4, A-8-21, A-8-30, A-8-33.

### Missing parent-to-subcontrol worklist

Within each family, the framework label plus the listed suffix identifies the existing verification ID (for example PCI 6-3-3 means PM-VPCI-6-3-3). No new framework IDs are implied.

#### PM-C01 — 86 remaining

**PCI (49):** 1-1-1, 1-1-2, 1-2-3, 1-2-4, 2-1-1, 2-1-2, 3-1-1, 3-1-2, 3-3-3, 3-6-1-1, 3-7-8, 4-1-1, 4-1-2, 5-1-1, 5-1-2, 5-2-1, 6-1-1, 6-1-2, 6-2-1, 6-5-2, 7-1-1, 7-1-2, 8-1-1, 8-1-2, 9-1-1, 9-1-2, 9-5-1, 10-1-1, 10-1-2, 11-1-1, 11-1-2, 12-1-1, 12-1-2, 12-1-3, 12-1-4, 12-2-1, 12-4-1, 12-4-2, 12-4-2-1, 12-5-3, 12-9-1, 12-9-2, A3-1-1, A3-1-2, A3-1-3, A3-2-1, A3-2-2, A3-2-3, A3-3-3.

**SOC (11):** CC1-1, CC1-4, CC2-2, CC2-3, CC5-1, CC5-3, CC8-1, CC9-2, PI1-1, P1-1, P8-1.

**ISO (26):** 4-1, 4-4, 6-1-1, 6-2, 6-3, 7-1, 7-4, 7-5-1, 7-5-2, 10-1, A-5-1, A-5-3, A-5-4, A-5-5, A-5-8, A-5-10, A-5-20, A-5-24, A-5-36, A-5-37, A-6-2, A-6-4, A-6-6, A-8-25, A-8-27, A-8-32.

#### PM-C02 — 92 remaining

**PCI (43):** 3-7-9, 5-2-3, 5-2-3-1, 5-3-2-1, 5-4-1, 6-2-2, 6-3-1, 6-3-3, 7-2-5-1, 8-3-8, 8-3-10, 8-6-3, 9-1-2, 9-4-1-2, 9-5-1-2-1, 9-5-1-3, 10-4-2, 11-3-1-1, 11-3-2, 11-4-1, 11-4-7, 12-1-1, 12-1-2, 12-1-3, 12-1-4, 12-3-2, 12-3-3, 12-3-4, 12-4-1, 12-4-2, 12-4-2-1, 12-6-3-1, 12-6-3-2, 12-7-1, 12-9-1, 12-9-2, A2-1-1, A2-1-2, A3-1-1, A3-1-2, A3-1-4, A3-2-3, A3-3-2.

**SOC (12):** CC1-1, CC1-5, CC2-3, CC3-1, CC5-1, CC6-4, CC9-1, A1-2, P3-1, P6-1, P6-4, P6-5.

**ISO (37):** 4-1, 4-2, 4-4, 5-1, 5-2, 6-1-1, 6-2, 6-3, 7-1, 7-4, 8-1, 8-2, 8-3, 9-2-2, 9-3-1, 9-3-2, 9-3-3, 10-2, A-5-1, A-5-4, A-5-5, A-5-6, A-5-7, A-5-8, A-5-31, A-5-32, A-6-1, A-6-2, A-6-4, A-6-6, A-7-5, A-7-11, A-8-21, A-8-25, A-8-26, A-8-27, A-8-30.

#### PM-C03 — 71 remaining

**PCI (52):** 1-1-1, 1-1-2, 1-2-1, 1-2-2, 1-2-6, 1-2-7, 1-3-3, 1-4-1, 1-4-3, 1-4-4, 1-4-5, 1-5-1, 2-2-3, 2-2-4, 3-4-2, 4-2-1, 4-2-1-2, 5-3-3, 6-2-4, 6-4-2, 6-5-3, 6-5-5, 7-2-1, 7-2-5, 7-3-1, 7-3-3, 8-2-3, 8-4-1, 8-4-2, 8-4-3, 9-2-1, 9-2-2, 9-2-3, 10-3-2, 10-3-3, 10-6-2, 10-7-2, 11-2-1, 11-4-1, 11-4-2, 11-4-3, 11-5-1, 11-5-1-1, 12-5-1, 12-5-2-1, 12-5-3, A1-1-4, A1-2-1, A3-2-1, A3-2-2, A3-2-4, A3-2-6.

**SOC (5):** CC1-3, CC3-2, CC5-2, CC6-1, CC9-2.

**ISO (14):** 4-3, 6-1-2, A-5-14, A-5-15, A-5-23, A-5-29, A-6-7, A-7-1, A-7-12, A-8-12, A-8-14, A-8-21, A-8-26, A-8-31.

#### PM-C04 — 71 remaining

**PCI (50):** 1-2-5, 1-2-7, 1-5-1, 2-1-1, 2-1-2, 2-2-3, 2-2-5, 2-2-6, 2-3-1, 3-6-1-1, 3-6-1-4, 4-2-1-1, 5-2-1, 5-2-3, 5-3-1, 5-3-3, 6-3-1, 6-3-3, 6-4-2, 6-4-3, 6-5-6, 7-3-1, 9-2-2, 9-2-3, 9-4-5, 9-4-5-1, 9-5-1, 9-5-1-1, 9-5-1-2, 10-2-1, 10-2-1-6, 10-2-1-7, 10-3-4, 10-6-1, 10-6-2, 10-7-2, 11-2-1, 11-2-2, 11-3-1, 12-2-1, 12-5-2, 12-5-2-1, 12-5-3, A1-1-3, A2-1-1, A3-2-1, A3-2-2-1, A3-2-5, A3-3-1, A3-3-2.

**SOC (7):** CC3-2, CC3-4, CC5-2, CC6-1, A1-1, PI1-1, C1-1.

**ISO (14):** 4-3, 8-2, A-5-11, A-7-1, A-7-3, A-7-8, A-7-12, A-7-13, A-7-14, A-8-1, A-8-7, A-8-8, A-8-17, A-8-20.

#### PM-C05 — 122 remaining

**PCI (73):** 2-2-2, 2-2-6, 2-2-7, 2-3-2, 3-4-1, 3-4-2, 3-5-1-3, 3-6-1, 3-6-1-2, 3-6-1-3, 3-7-2, 3-7-6, 3-7-7, 3-7-8, 5-3-5, 6-1-2, 6-2-3-1, 6-2-4, 6-5-1, 6-5-3, 6-5-6, 7-1-1, 7-1-2, 7-2-5-1, 7-2-6, 7-3-3, 8-1-1, 8-1-2, 8-2-2, 8-2-3, 8-2-7, 8-2-8, 8-3-2, 8-3-3, 8-3-4, 8-3-6, 8-3-7, 8-3-8, 8-3-9, 8-3-10, 8-3-10-1, 8-3-11, 8-6-2, 8-6-3, 9-2-4, 9-3-1, 9-3-1-1, 9-3-2, 9-3-3, 9-4-4, 10-2-1-1, 10-2-1-2, 10-2-1-3, 10-2-1-4, 10-2-1-5, 10-2-2, 10-3-1, 10-3-2, 10-6-3, 10-7-2, 11-3-1-2, 12-2-1, 12-6-1, 12-6-2, 12-6-3, 12-6-3-1, 12-6-3-2, A1-1-1, A1-1-2, A1-1-3, A1-2-1, A3-1-3, A3-4-1.

**SOC (18):** CC1-3, CC2-2, CC3-3, CC5-1, CC5-2, CC6-4, CC6-6, CC6-7, CC6-8, CC7-4, PI1-2, PI1-4, C1-1, P2-1, P3-2, P4-1, P5-1, P6-1.

**ISO (31):** 5-3, 7-5-3, A-5-2, A-5-10, A-5-14, A-5-17, A-5-26, A-5-29, A-5-34, A-6-1, A-6-2, A-6-4, A-6-7, A-7-2, A-7-6, A-7-7, A-7-9, A-8-1, A-8-4, A-8-12, A-8-15, A-8-18, A-8-20, A-8-22, A-8-23, A-8-24, A-8-26, A-8-27, A-8-31, A-8-33, A-8-34.

#### PM-C06 — 96 remaining

**PCI (46):** 1-2-4, 1-4-4, 1-4-5, 3-1-1, 3-1-2, 3-3-1-1, 3-3-1-2, 3-3-1-3, 3-3-2, 3-3-3, 3-4-2, 3-5-1, 3-5-1-1, 3-5-1-2, 4-1-1, 4-2-1, 6-4-3, 6-5-5, 6-5-6, 7-2-1, 7-2-6, 9-4-1, 9-4-2, 9-4-3, 9-4-5, 9-4-6, 10-2-1-1, 10-3-1, 10-5-1, 12-5-1, 12-5-2, 12-5-2-1, 12-5-3, 12-8-1, 12-8-2, 12-8-3, 12-8-4, 12-8-5, A1-1-2, A1-2-2, A3-2-1, A3-2-5, A3-2-5-1, A3-2-5-2, A3-2-6, A3-2-6-1.

**SOC (22):** CC2-1, CC2-3, CC3-2, CC6-1, CC6-5, CC7-3, CC9-2, PI1-2, PI1-4, PI1-5, P1-1, P2-1, P3-2, P4-1, P5-1, P5-2, P6-1, P6-2, P6-3, P6-4, P6-7, P7-1.

**ISO (28):** 4-3, 6-1-2, 7-5-3, A-5-9, A-5-10, A-5-11, A-5-14, A-5-19, A-5-20, A-5-23, A-5-28, A-5-32, A-5-33, A-5-34, A-6-5, A-6-6, A-7-6, A-7-7, A-7-10, A-7-14, A-8-3, A-8-4, A-8-15, A-8-24, A-8-26, A-8-30, A-8-31, A-8-33.

#### PM-C07 — 85 remaining

**PCI (61):** 1-2-6, 1-3-2, 2-2-2, 2-2-5, 2-3-1, 2-3-2, 3-1-1, 3-1-2, 3-3-2, 3-3-3, 3-5-1-1, 3-5-1-2, 3-5-1-3, 3-6-1-1, 3-6-1-3, 3-6-1-4, 3-7-2, 3-7-6, 3-7-7, 3-7-9, 4-1-1, 4-1-2, 4-2-1-2, 4-2-2, 5-4-1, 6-2-4, 6-4-3, 6-5-3, 7-2-5, 8-2-3, 8-2-5, 8-3-1, 8-3-5, 8-3-6, 8-3-7, 8-3-11, 8-4-1, 8-4-2, 8-4-3, 8-5-1, 9-4-1, 9-4-1-1, 9-4-3, 9-4-7, 10-2-1-5, 10-3-2, 10-3-3, 10-5-1, 11-3-1-2, 12-3-1, 12-3-2, 12-3-3, 12-3-4, 12-8-1, 12-8-2, 12-8-3, 12-8-4, 12-8-5, A2-1-1, A2-1-2, A2-1-3.

**SOC (9):** CC5-2, CC6-5, CC6-6, CC9-2, PI1-5, P4-2, P4-3, P6-1, P6-4.

**ISO (15):** A-5-19, A-5-23, A-5-28, A-5-33, A-6-5, A-6-7, A-7-9, A-7-10, A-7-14, A-8-1, A-8-5, A-8-10, A-8-12, A-8-21, A-8-33.

#### PM-C08 — 47 remaining

**PCI (32):** 1-5-1, 2-2-1, 2-2-6, 5-1-1, 5-1-2, 5-2-2, 5-2-3, 5-2-3-1, 5-3-2, 5-3-2-1, 5-3-3, 5-3-4, 6-2-3, 6-2-4, 6-4-1, 6-4-2, 10-4-1, 10-6-1, 10-7-2, 11-4-4, 11-5-1, 11-5-1-1, 11-6-1, 12-3-2, 12-3-3, 12-3-4, A1-2-3, A2-1-1, A2-1-2, A3-3-1, A3-3-2, A3-5-1.

**SOC (5):** CC3-2, CC4-1, CC5-2, CC6-6, CC7-2.

**ISO (10):** A-5-6, A-5-7, A-5-21, A-7-13, A-8-1, A-8-16, A-8-19, A-8-23, A-8-25, A-8-28.

#### PM-C09 — 60 remaining

**PCI (29):** 1-2-2, 1-2-8, 2-2-1, 3-7-7, 6-1-1, 6-1-2, 6-2-1, 6-2-2, 6-2-3-1, 6-3-3, 6-4-1, 6-4-3, 6-5-4, 6-5-6, 7-1-1, 8-6-2, 10-2-1-7, 10-7-2, 11-3-1-3, 11-3-2-1, 11-4-1, 11-4-2, 11-4-3, 11-5-2, 11-6-1, A2-1-2, A3-2-2, A3-2-2-1, A3-3-1.

**SOC (9):** CC3-3, CC3-4, CC5-1, CC5-2, CC5-3, CC7-1, PI1-1, PI1-2, PI1-3.

**ISO (22):** 4-4, 6-3, 7-5-2, 7-5-3, 8-1, 8-3, 10-1, A-5-3, A-5-8, A-5-27, A-5-37, A-8-4, A-8-7, A-8-8, A-8-9, A-8-18, A-8-19, A-8-26, A-8-27, A-8-28, A-8-29, A-8-30.

#### PM-C10 — 146 remaining

**PCI (84):** 1-2-7, 1-4-5, 3-2-1, 3-4-1, 3-7-4, 4-2-1-1, 5-3-1, 5-3-2, 5-3-2-1, 5-3-4, 5-3-5, 6-2-3-1, 6-3-1, 6-4-2, 6-5-1, 6-5-2, 6-5-4, 7-1-2, 7-2-2, 7-2-3, 7-2-4, 7-2-5-1, 7-2-6, 8-1-2, 8-2-1, 8-2-2, 8-2-4, 8-2-6, 8-2-7, 8-3-3, 8-3-4, 8-3-9, 8-3-10-1, 8-5-1, 8-6-1, 9-2-1-1, 9-3-1-1, 9-3-4, 9-4-3, 9-4-4, 9-4-5-1, 9-5-1-2-1, 10-1-1, 10-1-2, 10-2-1-1, 10-2-1-2, 10-2-1-3, 10-2-1-4, 10-2-1-5, 10-2-1-6, 10-2-1-7, 10-4-2-1, 10-6-1, 10-6-2, 10-6-3, 10-7-1, 10-7-2, 10-7-3, 11-5-1, 11-5-1-1, 11-5-2, 11-6-1, 12-4-1, 12-4-2, 12-4-2-1, 12-10-1, 12-10-2, 12-10-3, 12-10-4, 12-10-4-1, 12-10-5, 12-10-6, 12-10-7, A1-1-1, A1-2-1, A1-2-2, A1-2-3, A3-2-6, A3-2-6-1, A3-3-1, A3-3-1-1, A3-3-3, A3-4-1, A3-5-1.

**SOC (26):** CC1-5, CC2-2, CC3-3, CC4-2, CC5-3, CC6-2, CC6-3, CC6-6, CC6-7, CC6-8, CC7-3, CC7-4, CC8-1, A1-1, A1-2, PI1-3, PI1-4, PI1-5, P5-1, P5-2, P6-2, P6-3, P6-5, P6-6, P6-7, P8-1.

**ISO (36):** 4-4, 5-3, 6-2, 7-4, 7-5-1, 7-5-2, 8-1, 8-3, 9-2-2, 9-3-1, 9-3-2, 9-3-3, 10-2, A-5-4, A-5-7, A-5-13, A-5-16, A-5-18, A-5-22, A-5-24, A-5-25, A-5-26, A-5-36, A-5-37, A-6-8, A-7-2, A-7-4, A-8-2, A-8-4, A-8-5, A-8-6, A-8-9, A-8-18, A-8-20, A-8-32, A-8-34.

#### PM-C11 — 62 remaining

**PCI (30):** 6-2-1, 6-2-3, 6-2-4, 6-4-1, 6-4-3, 6-5-1, 6-5-2, 11-1-1, 11-1-2, 11-2-1, 11-2-2, 11-3-1, 11-3-1-1, 11-3-1-2, 11-3-1-3, 11-3-2, 11-3-2-1, 11-4-5, 11-4-6, 11-4-7, 11-6-1, A1-1-4, A2-1-3, A3-1-2, A3-1-3, A3-2-2-1, A3-2-4, A3-2-5, A3-2-5-1, A3-3-3.

**SOC (10):** CC1-4, CC5-1, CC5-3, CC7-1, CC7-5, CC8-1, A1-3, PI1-4, P7-1, P8-1.

**ISO (22):** 4-4, 5-1, 6-1-1, 6-1-3, 7-2, 8-1, 8-3, 9-1, 9-3-2, 10-1, A-5-3, A-5-8, A-5-18, A-5-27, A-5-30, A-8-2, A-8-8, A-8-25, A-8-28, A-8-30, A-8-32, A-8-33.

#### PM-C12 — 96 remaining

**PCI (68):** 2-3-2, 3-2-1, 3-3-1, 3-3-1-1, 3-3-1-2, 3-3-1-3, 3-3-2, 3-7-5, 5-1-1, 5-2-2, 5-3-5, 5-4-1, 6-3-1, 6-3-3, 6-4-2, 6-5-5, 7-2-4, 7-2-5-1, 8-2-2, 8-2-5, 8-2-7, 8-3-3, 8-3-4, 8-3-8, 8-3-9, 8-3-10-1, 8-5-1, 8-6-1, 8-6-3, 9-4-6, 9-4-7, 9-5-1, 9-5-1-2, 9-5-1-3, 10-1-1, 10-1-2, 10-2-1-4, 10-2-1-6, 10-3-4, 10-4-1, 10-4-1-1, 10-4-2-1, 10-4-3, 10-6-3, 10-7-1, 10-7-3, 11-2-1, 11-4-4, 11-5-1, 11-5-1-1, 11-5-2, 11-6-1, 12-6-1, 12-6-2, 12-6-3, 12-6-3-1, 12-6-3-2, 12-10-3, 12-10-4-1, 12-10-7, A1-2-2, A1-2-3, A3-2-5-2, A3-2-6, A3-2-6-1, A3-3-1, A3-3-1-1, A3-5-1.

**SOC (13):** CC1-1, CC1-5, CC2-2, CC4-1, CC4-2, CC5-3, CC6-8, CC9-1, C1-2, P4-3, P6-3, P6-5, P8-1.

**ISO (15):** 7-3, 9-2-2, 9-3-2, 9-3-3, 10-1, A-5-22, A-5-24, A-5-29, A-5-36, A-5-37, A-6-3, A-8-7, A-8-15, A-8-16, A-8-34.

#### PM-C13 — 30 remaining

**PCI (15):** 3-2-1, 3-5-1-2, 3-7-5, 6-5-1, 9-4-1-1, 9-4-1-2, 10-7-3, 12-10-2, 12-10-3, 12-10-4, 12-10-4-1, 12-10-5, 12-10-6, 12-10-7, A3-3-1-1.

**SOC (4):** CC1-4, CC5-2, CC7-4, P4-2.

**ISO (11):** 4-1, 7-5-3, A-5-23, A-5-24, A-5-26, A-5-33, A-7-5, A-7-8, A-7-11, A-7-13, A-8-21.

#### PM-C14 — 37 remaining

**PCI (29):** 1-3-3, 1-5-1, 2-3-1, 2-3-2, 4-2-1-2, 9-1-1, 9-1-2, 9-2-1-1, 9-2-2, 9-2-3, 9-2-4, 9-3-1, 9-3-1-1, 9-3-2, 9-3-3, 9-3-4, 9-4-1-1, 9-4-1-2, 9-4-2, 9-4-4, 9-4-5, 9-4-5-1, 9-4-7, 9-5-1, 9-5-1-1, 9-5-1-2, 9-5-1-2-1, 9-5-1-3, 10-7-2.

**SOC (2):** A1-2, C1-2.

**ISO (6):** A-5-11, A-5-15, A-7-3, A-7-4, A-7-6, A-8-1.

#### PM-C15 — 36 remaining

**PCI (12):** 6-2-1, 7-2-1, 7-2-3, 7-3-2, 7-3-3, 8-2-4, 8-2-8, 8-6-1, 10-2-1-2, 10-4-1-1, 10-4-3, A1-1-2.

**SOC (13):** CC1-3, CC2-1, CC3-2, CC3-3, CC3-4, CC5-2, CC6-1, CC6-3, CC7-2, P3-1, P4-1, P5-2, P7-1.

**ISO (11):** 6-1-2, 8-2, A-5-7, A-5-9, A-5-10, A-5-13, A-5-34, A-6-3, A-8-3, A-8-11, A-8-16.

#### PM-C16 — 30 remaining

**PCI (6):** 5-4-1, 9-2-1-1, 9-3-4, 9-4-4, 11-4-7, 12-7-1.

**SOC (10):** CC2-3, CC3-2, CC7-3, CC7-4, P3-2, P4-1, P4-2, P6-2, P6-7, P7-1.

**ISO (14):** 6-1-2, 7-4, A-5-5, A-5-12, A-5-20, A-5-31, A-6-1, A-6-2, A-6-4, A-6-6, A-7-4, A-8-11, A-8-12, A-8-33.

#### PM-C17 — 1 remaining

**PCI (0):** None.

**SOC (0):** None.

**ISO (1):** 5-1.

## Next actions and unresolved gates

Continue RM-08 with the explicit worklist, source/condition checks and scope-specific evidence mapping; reconcile critical obligations before affected ADR approval. Do not repeat approvals for routine corrective work. Advance bounded RM-02 and RUL-01 preparation where it does not depend on those decisions. Use qualified existing tools before selecting mandatory infrastructure. Keep all 19 RM-08 findings, 12 RM-02 findings and nine blockers open. No operational test, source access, paid resource, final technology decision, certification or independent acceptance is asserted.

Related: [shared control designs](../CONTROL_IMPLEMENTATION_DESIGN.md), [remediation plan](../REMEDIATION_PLAN.md), [blockers](../REMEDIATION_BLOCKERS.md), [roadmap](../../ROADMAP.md).

## Follow-up at ead9a0d

2026-12-21 follow-up: reviewed draft requirement assertions against existing narrower controls for all previously unlinked SOC 2 and ISO rows and seven PCI audit-event rows. Added 87 targeted links. Revalidated all 475 unique links against the 464 existing verification rows and their parent families. Coverage: 304/464 rows, 423/1509 parent pairs; 160 rows and 1086 parent pairs remain. These are draft semantic mappings and structural checks, not source or runtime verification. Historical source inspection statements have not been independently reproduced; treat them as provisional, including national adoption references. International ISO/IEC remains the baseline. No new source access, independent acceptance or runtime tests claimed.

Current entirely unlinked IDs: PM-VPCI-1-1-1, PM-VPCI-1-1-2, PM-VPCI-1-2-2, PM-VPCI-1-2-4, PM-VPCI-1-2-6, PM-VPCI-1-2-7, PM-VPCI-1-3-3, PM-VPCI-1-4-1, PM-VPCI-1-4-3, PM-VPCI-1-4-4, PM-VPCI-1-4-5, PM-VPCI-1-5-1, PM-VPCI-2-1-1, PM-VPCI-2-1-2, PM-VPCI-2-2-3, PM-VPCI-2-2-5, PM-VPCI-2-2-6, PM-VPCI-2-3-1, PM-VPCI-2-3-2, PM-VPCI-3-1-1, PM-VPCI-3-1-2, PM-VPCI-3-3-1-1, PM-VPCI-3-3-1-2, PM-VPCI-3-3-1-3, PM-VPCI-3-3-2, PM-VPCI-3-3-3, PM-VPCI-3-4-2, PM-VPCI-3-5-1-1, PM-VPCI-3-5-1-2, PM-VPCI-3-5-1-3, PM-VPCI-3-6-1-1, PM-VPCI-3-6-1-3, PM-VPCI-3-6-1-4, PM-VPCI-3-7-2, PM-VPCI-3-7-6, PM-VPCI-3-7-7, PM-VPCI-3-7-9, PM-VPCI-4-1-1, PM-VPCI-4-1-2, PM-VPCI-4-2-1-2, PM-VPCI-5-1-1, PM-VPCI-5-1-2, PM-VPCI-5-2-2, PM-VPCI-5-2-3, PM-VPCI-5-2-3-1, PM-VPCI-5-3-2, PM-VPCI-5-3-2-1, PM-VPCI-5-3-3, PM-VPCI-5-3-4, PM-VPCI-6-1-1, PM-VPCI-6-1-2, PM-VPCI-6-2-1, PM-VPCI-6-2-2, PM-VPCI-6-4-1, PM-VPCI-6-4-2, PM-VPCI-6-4-3, PM-VPCI-6-5-6, PM-VPCI-7-1-1, PM-VPCI-7-1-2, PM-VPCI-7-2-5-1, PM-VPCI-7-2-6, PM-VPCI-7-3-3, PM-VPCI-8-1-1, PM-VPCI-8-1-2, PM-VPCI-8-2-2, PM-VPCI-8-2-3, PM-VPCI-8-2-7, PM-VPCI-8-2-8, PM-VPCI-8-3-3, PM-VPCI-8-3-4, PM-VPCI-8-3-6, PM-VPCI-8-3-7, PM-VPCI-8-3-8, PM-VPCI-8-3-9, PM-VPCI-8-3-10, PM-VPCI-8-3-10-1, PM-VPCI-8-3-11, PM-VPCI-9-1-1, PM-VPCI-9-1-2, PM-VPCI-9-2-1-1, PM-VPCI-9-2-2, PM-VPCI-9-2-3, PM-VPCI-9-2-4, PM-VPCI-9-3-1, PM-VPCI-9-3-1-1, PM-VPCI-9-3-2, PM-VPCI-9-3-3, PM-VPCI-9-3-4, PM-VPCI-9-4-1-1, PM-VPCI-9-4-1-2, PM-VPCI-9-4-2, PM-VPCI-9-4-4, PM-VPCI-9-4-5, PM-VPCI-9-4-5-1, PM-VPCI-9-5-1, PM-VPCI-9-5-1-1, PM-VPCI-9-5-1-2, PM-VPCI-9-5-1-2-1, PM-VPCI-9-5-1-3, PM-VPCI-10-1-1, PM-VPCI-10-1-2, PM-VPCI-10-6-1, PM-VPCI-10-6-2, PM-VPCI-10-6-3, PM-VPCI-10-7-1, PM-VPCI-10-7-3, PM-VPCI-11-1-1, PM-VPCI-11-1-2, PM-VPCI-11-2-1, PM-VPCI-11-2-2, PM-VPCI-11-5-1, PM-VPCI-11-5-1-1, PM-VPCI-11-6-1, PM-VPCI-12-1-1, PM-VPCI-12-1-2, PM-VPCI-12-1-3, PM-VPCI-12-1-4, PM-VPCI-12-2-1, PM-VPCI-12-3-2, PM-VPCI-12-3-3, PM-VPCI-12-3-4, PM-VPCI-12-4-1, PM-VPCI-12-4-2, PM-VPCI-12-4-2-1, PM-VPCI-12-5-3, PM-VPCI-12-6-3-1, PM-VPCI-12-6-3-2, PM-VPCI-12-7-1, PM-VPCI-12-9-1, PM-VPCI-12-9-2, PM-VPCI-12-10-3, PM-VPCI-12-10-4-1, PM-VPCI-12-10-7, PM-VPCI-A1-1-4, PM-VPCI-A1-2-1, PM-VPCI-A1-2-2, PM-VPCI-A1-2-3, PM-VPCI-A2-1-1, PM-VPCI-A2-1-2, PM-VPCI-A2-1-3, PM-VPCI-A3-1-1, PM-VPCI-A3-1-2, PM-VPCI-A3-1-3, PM-VPCI-A3-1-4, PM-VPCI-A3-2-1, PM-VPCI-A3-2-2, PM-VPCI-A3-2-2-1, PM-VPCI-A3-2-3, PM-VPCI-A3-2-4, PM-VPCI-A3-2-5, PM-VPCI-A3-2-5-1, PM-VPCI-A3-2-5-2, PM-VPCI-A3-2-6, PM-VPCI-A3-2-6-1, PM-VPCI-A3-3-1, PM-VPCI-A3-3-1-1, PM-VPCI-A3-3-2, PM-VPCI-A3-3-3, PM-VPCI-A3-4-1, PM-VPCI-A3-5-1. The preceding worklist is historical; current pair-level gaps must be computed against PM-45's revised crosswalk.

## Initial row coverage complete — d599243 follow-up

2026-12-21 follow-up: assigned initial narrower-control links for all 160 previously unlinked PCI draft rows based on their existing design assertions. Added 161 links. All 464 framework rows now have at least one narrower-control link; 636 unique links cover 584/1509 parent-family pairs, leaving 925 parent pairs without narrower coverage. Historical and conditional PCI rows retain their original disposition; a crosswalk link neither activates a historical requirement nor authorizes an excluded feature. All link identifiers and parent compatibility were revalidated. This is an initial draft crosswalk, not a complete semantic or normative validation, implemented control, or executed test. Remaining pairs require actual design review and source/scope reconciliation; do not mechanically generate links simply to eliminate gaps.

| Family | Existing parent pairs | Initially linked | Remaining |
| --- | ---: | ---: | ---: |
| PM-C01 | 109 | 75 | 34 |
| PM-C02 | 117 | 50 | 67 |
| PM-C03 | 92 | 37 | 55 |
| PM-C04 | 87 | 35 | 52 |
| PM-C05 | 154 | 57 | 97 |
| PM-C06 | 113 | 33 | 80 |
| PM-C07 | 109 | 37 | 72 |
| PM-C08 | 66 | 27 | 39 |
| PM-C09 | 76 | 27 | 49 |
| PM-C10 | 168 | 43 | 125 |
| PM-C11 | 79 | 24 | 55 |
| PM-C12 | 116 | 30 | 86 |
| PM-C13 | 45 | 18 | 27 |
| PM-C14 | 56 | 25 | 31 |
| PM-C15 | 57 | 24 | 33 |
| PM-C16 | 51 | 29 | 22 |
| PM-C17 | 14 | 13 | 1 |
| Total | 1509 | 584 | 925 |

The earlier unlinked-row worklists are historical. No entirely unlinked row remains. This batch did not re-run the complete whole-tree static audit or reproduce earlier source checks. The next pass should review individual assertion and test fit for the uncovered pairs.

## Audit-family reconciliation follow-up

2026-12-21: reconciled all 125 remaining audit-family parent pairs against existing draft requirement assertions. Added PM-C10-08 for procedure/accountability evidence governance where existing event-specific controls were insufficient. All 168 PM-C10 pairs now have initial narrower coverage; 75 subcontrols, 761 links, 709/1509 covered parent pairs; 800 remain. This is a draft design reconciliation and structural validation, not full normative review, actual applicability or executed controls.

## Reusable crosswalk check

Added [tools/check-control-crosswalk.mjs](../../tools/check-control-crosswalk.mjs) as a dependency-free Node.js documentation checker (not an application dependency). Run from a checkout using `node tools/check-control-crosswalk.mjs`; optional `--require-complete` exits nonzero while pair-level gaps remain. The exact audit function was executed on pinned a3ef560b02204bb7763248072776c322cbc42051 inputs in the available JavaScript environment. Results: 464 framework rows, 17 parents, 75 subcontrols, 761 unique links, 709 parent pairs linked, 800 still open; zero structural errors. Five deliberate fixture mutations detected: duplicate framework row, invalid crosswalk, duplicate link, missing blocker, and index mismatch. The Node CLI wrapper itself was not executed. The checker does not validate semantics, normative source text, runtime controls, sensitive data across the repository, or independent acceptance. Inventory counts are explicit checkpoint expectations and must be reviewed if a legitimate source inventory changes.

## Identity family reconciliation follow-up

2026-12-22, proposed and unreviewed, baseline `8b78e88`: all 97 uncovered PM-C05 pairs were dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#identity-family-semantic-reconciliation). 46 pairs linked to existing PM-C05 subcontrols, 14 to new PM-C05-07 to PM-C05-09, and 37 left unresolved with reasons. Rerun structural results: zero errors; 78 subcontrols, 822 unique links, 769/1509 parent pairs linked, 740 open. PM-C05 now has 117 of 154 parent pairs linked; 37 remain. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Network and execution boundary family reconciliation follow-up

2026-12-22, proposed and unreviewed, baseline `80f211b`: all 55 uncovered PM-C03 pairs were dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#network-and-execution-boundary-family-semantic-reconciliation). 12 pairs linked to existing PM-C03 subcontrols, 8 to new PM-C03-06 and PM-C03-07, and 35 left unresolved with reasons. Rerun structural results: zero errors; 80 subcontrols, 842 unique links, 789/1509 parent pairs linked, 720 open. PM-C03 now has 57 of 92 parent pairs linked; 35 remain. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Governed workflow family reconciliation follow-up

2026-12-22, proposed and unreviewed, baseline `25d6959`: all 33 uncovered PM-C15 pairs were dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#governed-workflow-family-semantic-reconciliation). 8 pairs linked to existing PM-C15 subcontrols, 6 to new PM-C15-07 and PM-C15-08, and 19 left unresolved with reasons. Rerun structural results: zero errors; 82 subcontrols, 858 unique links, 803/1509 parent pairs linked, 706 open. PM-C15 now has 38 of 57 parent pairs linked; 19 remain. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Data protection and lifecycle family reconciliation follow-up

2026-12-22, proposed and unreviewed, baseline `9063950`: all 80 uncovered PM-C06 pairs were dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#data-protection-and-lifecycle-family-semantic-reconciliation). 16 pairs linked to existing PM-C06 subcontrols, 13 to new PM-C06-06 to PM-C06-08, and 51 left unresolved with reasons. Rerun structural results: zero errors; 85 subcontrols, 893 unique links, 832/1509 parent pairs linked, 677 open. PM-C06 now has 62 of 113 parent pairs linked; 51 remain. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Software change and release family reconciliation follow-up

2026-12-22, proposed and unreviewed, baseline `01e591d`: all 49 uncovered PM-C09 pairs were dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#software-change-and-release-family-semantic-reconciliation). 10 pairs linked to existing PM-C09 subcontrols, 14 to new PM-C09-06 and PM-C09-07, and 25 left unresolved with reasons. Rerun structural results: zero errors; 87 subcontrols, 918 unique links, 856/1509 parent pairs linked, 653 open. PM-C09 now has 51 of 76 parent pairs linked; 25 remain. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Risk, supplier and competence family reconciliation follow-up

2026-12-22, proposed and unreviewed, baseline `d5de608`: all 67 uncovered PM-C02 pairs were dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#risk-supplier-and-competence-family-semantic-reconciliation). 6 pairs linked to existing PM-C02 subcontrols, 4 to new PM-C02-07, and 57 left unresolved with reasons. Rerun structural results: zero errors; 88 subcontrols, 929 unique links, 866/1509 parent pairs linked, 643 open. PM-C02 now has 60 of 117 parent pairs linked; 57 remain. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Assurance and testing family reconciliation follow-up

2026-12-22, proposed and unreviewed, baseline `f5b3e19`: all 55 uncovered PM-C11 pairs were dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#assurance-and-testing-family-semantic-reconciliation). 18 pairs linked to existing PM-C11 subcontrols, 10 to new PM-C11-06, and 27 left unresolved with reasons. Rerun structural results: zero errors; 89 subcontrols, 961 unique links, 894/1509 parent pairs linked, 615 open. PM-C11 now has 52 of 79 parent pairs linked; 27 remain. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Privacy and personal data family reconciliation follow-up

2026-12-22, proposed and unreviewed, baseline `bebe13f`: all 22 uncovered PM-C16 pairs were dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#privacy-and-personal-data-family-semantic-reconciliation). 4 pairs linked to existing PM-C16 subcontrols, 3 to new PM-C16-06, and 15 left unresolved with reasons. Rerun structural results: zero errors; 90 subcontrols, 968 unique links, 901/1509 parent pairs linked, 608 open. PM-C16 now has 36 of 51 parent pairs linked; 15 remain. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Scope, governance and accountability family reconciliation follow-up

2026-12-22, proposed and unreviewed, baseline `7913308`: all 34 uncovered PM-C01 pairs were dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#scope-governance-and-accountability-family-semantic-reconciliation). 7 pairs linked to existing PM-C01 subcontrols, 4 to new PM-C01-07, and 23 left unresolved with reasons. Rerun structural results: zero errors; 91 subcontrols, 979 unique links, 912/1509 parent pairs linked, 597 open. PM-C01 now has 86 of 109 parent pairs linked; 23 remain. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Backup and recovery family reconciliation follow-up

2026-12-22, proposed and unreviewed, baseline `ec85b77`: all 27 uncovered PM-C13 pairs were dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#backup-and-recovery-family-semantic-reconciliation). 8 pairs linked to existing PM-C13 subcontrols, 5 to new PM-C13-06, and 14 left unresolved with reasons. Rerun structural results: zero errors; 92 subcontrols, 993 unique links, 925/1509 parent pairs linked, 584 open. PM-C13 now has 31 of 45 parent pairs linked; 14 remain. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Physical, device and media family reconciliation follow-up

2026-12-23, proposed and unreviewed, baseline `5914743`: all 31 uncovered PM-C14 pairs were dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#physical-device-and-media-family-semantic-reconciliation). 8 pairs linked to existing PM-C14 subcontrols, 8 to new PM-C14-06 and PM-C14-07, and 15 left unresolved with reasons. Rerun structural results: zero errors; 94 subcontrols, 1010 unique links, 941/1509 parent pairs linked, 568 open. PM-C14 now has 41 of 56 parent pairs linked; 15 remain. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Configuration and component inventory family reconciliation follow-up

2026-12-23, proposed and unreviewed, baseline `2766c69`: all 52 uncovered PM-C04 pairs were dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#configuration-and-component-inventory-family-semantic-reconciliation). 7 pairs linked to existing PM-C04 subcontrols, 6 to new PM-C04-06, and 39 left unresolved with reasons. Rerun structural results: zero errors; 95 subcontrols, 1023 unique links, 954/1509 parent pairs linked, 555 open. PM-C04 now has 48 of 87 parent pairs linked; 39 remain. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Cryptography and key lifecycle family reconciliation follow-up

2026-12-23, proposed and unreviewed, baseline `a73fa77`: all 72 uncovered PM-C07 pairs were dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#cryptography-and-key-lifecycle-family-semantic-reconciliation). 3 pairs linked to existing PM-C07 subcontrols, 12 to new PM-C07-06 to PM-C07-08, and 57 left unresolved with reasons. Rerun structural results: zero errors; 98 subcontrols, 1040 unique links, 969/1509 parent pairs linked, 540 open. PM-C07 now has 52 of 109 parent pairs linked; 57 remain. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Threat exposure and malware family reconciliation follow-up

2026-12-23, proposed and unreviewed, baseline `fa673ed`: all 39 uncovered PM-C08 pairs were dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#threat-exposure-and-malware-family-semantic-reconciliation). 1 pair linked to existing PM-C08 subcontrols, 11 to new PM-C08-06 and PM-C08-07, and 27 left unresolved with reasons. Rerun structural results: zero errors; 100 subcontrols, 1053 unique links, 981/1509 parent pairs linked, 528 open. PM-C08 now has 39 of 66 parent pairs linked; 27 remain. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Incident detection and response family reconciliation follow-up

2026-12-23, proposed and unreviewed, baseline `72356f2`: all 86 uncovered PM-C12 pairs were dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#incident-detection-and-response-family-semantic-reconciliation). 14 pairs linked to existing PM-C12 subcontrols, 13 to new PM-C12-06 to PM-C12-08, and 59 left unresolved with reasons. Rerun structural results: zero errors; 103 subcontrols, 1081 unique links, 1008/1509 parent pairs linked, 501 open. PM-C12 now has 57 of 116 parent pairs linked; 59 remain. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Resource and capacity family reconciliation follow-up

2026-12-24, proposed and unreviewed, baseline `e46df79`: the single uncovered PM-C17 pair was dispositioned in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#resource-and-capacity-family-semantic-reconciliation). No pair was linked to an existing subcontrol and no new subcontrol was added. ISO 5.1 remains unresolved with a reason. Rerun structural results: zero errors; 103 subcontrols, 1081 unique links, 1008/1509 parent pairs linked, 501 open. PM-C17 still has 13 of 14 parent pairs linked; 1 remains. Earlier family counts in this record are historical. This is a draft semantic mapping, not normative, runtime or independent verification.

## Identity family correction follow-up

2026-12-24, proposed and unreviewed, baseline `41d5370`: recorded PM-C05 review corrections were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#identity-correction-pass). Five verification pass conditions (PM-V05-02, PM-V05-03, PM-V05-05, PM-V05-06 and PM-V05-07) gained negative cases so existing links fit the linked rows; PCI 6.2.3.1 is marked as a partial link; PCI 3.7.6 remains unresolved. No link was added or removed. Rerun structural results: zero errors; 103 subcontrols, 1081 unique links, 1008/1509 parent pairs linked, 501 open; 37 PM-C05 pairs remain. Earlier family counts in this record are historical. This is a draft semantic correction, not normative, runtime or independent verification.

## Network and execution boundary family correction follow-up

2026-12-24, proposed and unreviewed, baseline `f7aeb86`: recorded PM-C03 review corrections were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#network-and-execution-boundary-correction-pass). The PM-C03-07 contract and the PM-V03-07 pass condition gained stale detection content, unavailable or failed content update and covert outbound channel cases so the existing PCI 11.5.1 and 11.5.1.1 links fit those rows; PCI 6.2.4, 7.2.1, 7.3.3 and 10.6.2 remain unresolved for PM-C03. No link was added or removed. Rerun structural results: zero errors; 103 subcontrols, 1081 unique links, 1008/1509 parent pairs linked, 501 open; 35 PM-C03 pairs remain. Earlier family counts in this record are historical. This is a draft semantic correction, not normative, runtime or independent verification.

## Governed workflow family correction follow-up

2026-12-24, proposed and unreviewed, baseline `1aeb682`: the recorded PM-C15 review requests were reviewed in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#governed-workflow-correction-pass). Both requests naming PM-C15 were already satisfied by the first pass; no recorded comment asks for a change to a PM-C15 subcontrol, link, assertion or test. No link was added or removed and no pass condition changed. Rerun structural results: zero errors; 103 subcontrols, 1081 unique links, 1008/1509 parent pairs linked, 501 open; 19 PM-C15 pairs remain. Earlier family counts in this record are historical. This is a draft semantic review record, not normative, runtime or independent verification.

## Data protection family correction follow-up

2026-12-24, proposed and unreviewed, baseline `9c56ffc`: the recorded PM-C06 review requests were reviewed in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#data-protection-correction-pass). The pair reconciliation request was already satisfied by the first pass, and the retention and hold ownership boundary stated in the PM-C13 review already matches PM-C06-04 and PM-C13-06; no recorded comment asks for a change to a PM-C06 subcontrol, link, assertion or test. No link was added or removed and no pass condition changed. Rerun structural results: zero errors; 103 subcontrols, 1081 unique links, 1008/1509 parent pairs linked, 501 open; PM-C06 has 62 of 113 parent pairs linked and 51 remain. Earlier family counts in this record are historical. This is a draft semantic review record, not normative, runtime or independent verification.

## Software change and release family correction follow-up

2026-12-24, proposed and unreviewed, baseline `82d6537`: recorded PM-C09 review corrections were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#software-change-and-release-correction-pass). The PM-C09-02 contract and PM-V09-02 pass condition gained seeded-defect review effectiveness; the PM-C09-06 contract and PM-V09-06 pass condition gained unclassifiable change, safeguard loss, incomplete or stale scan result, configuration deviation and overdue patch cases. PCI 2.2.1, 6.3.3 and the earlier PCI 6.2.3 link are marked partial; PCI 11.4.2, 11.4.3 and SOC CC5.2 remain unresolved for PM-C09. No link was added or removed. Rerun structural results: zero errors; 103 subcontrols, 1081 unique links, 1008/1509 parent pairs linked, 501 open; PM-C09 has 51 of 76 parent pairs linked and 25 remain. Earlier family counts in this record are historical. This is a draft semantic review record, not normative, runtime or independent verification.

## Risk, supplier and competence family correction follow-up

2026-12-24, proposed and unreviewed, baseline `34e933b`: recorded PM-C02 review corrections were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#risk-supplier-and-competence-correction-pass). The PM-C02-07 contract and PM-V02-07 pass condition gained a negative case in which a prohibited protocol with an approved migration plan and an owner risk acceptance stays blocked; the PM-C02-05 contract and PM-V02-05 pass condition gained provider evidence that omits a relied-on location and an overdue required location review, neither of which supports reliance. No link was added or removed. Rerun structural results: zero errors; 103 subcontrols, 1081 unique links, 1008/1509 parent pairs linked, 501 open; PM-C02 has 60 of 117 parent pairs linked and 57 remain. Earlier family counts in this record are historical. This is a draft semantic correction, not normative, runtime or independent verification.

## Assurance and testing family correction follow-up

2026-12-24, proposed and unreviewed, baseline `ba58098`: recorded PM-C11 review corrections were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#assurance-and-testing-correction-pass). The PM-C11-03 contract and PM-V11-03 pass condition gained assignment-time rejection of a testing, triage or review assignment without recorded qualification or independence, and an independent check that PM-C09-02 seeded-defect review evidence is bound to the reviewed revision and a qualified reviewer. The PM-C11-05 contract and PM-V11-05 pass condition now keep recovery deficiency closure with PM-C13 and security finding closure with PM-C11-05. The PCI 11.1.2 link to PM-C11-03 is marked partial; PCI 6.2.3, SOC 2 CC7.5 and A1.3 stay unresolved for PM-C11; questionable PM-C11-01 parent references are tracked for explicit reconciliation and none was removed. No link was added or removed. Rerun structural results: zero errors; 103 subcontrols, 1081 unique links, 1008/1509 parent pairs linked, 501 open; PM-C11 has 52 of 79 parent pairs linked and 27 remain. Earlier family counts in this record are historical. This is a draft semantic correction, not normative, runtime or independent verification.

## Privacy and personal data family correction follow-up

2026-12-24, proposed and unreviewed, baseline `951588e`: recorded PM-C16 review corrections were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#privacy-and-personal-data-correction-pass). The PM-C16-06 contract and PM-V16-06 pass condition now reject a configured retention period longer than the recorded legal maximum. They also keep a record under a recorded legal hold until the hold is released, and escalate a hold that would exceed the legal maximum without choosing either automatically. The existing unauthorized-reader and unrelated-purpose cases are unchanged. SOC 2 CC7.4 and ISO A.8.33 stay unresolved for PM-C16. No link was added or removed. Rerun structural results: zero errors; 103 subcontrols, 1081 unique links, 1008/1509 parent pairs linked, 501 open; PM-C16 has 36 of 51 parent pairs linked and 15 remain. Earlier family counts in this record are historical. This is a draft semantic correction, not normative, runtime or independent verification.

## Scope, governance and accountability family correction follow-up

2026-12-24, proposed and unreviewed, baseline `6c9a513`: recorded PM-C01 review corrections were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#scope-governance-and-accountability-correction-pass). The PM-C01-07 contract and PM-V01-07 pass condition now flag a context item without an explicit recorded disposition and accept a no-action disposition with rationale. They also flag an objective with neither a measure nor a recorded non-measurability justification and alternative evaluation, and accept the justified alternative. The ISO A.5.36 link to PM-C01-06 is marked partial and limited to corrective closure; periodic adherence sampling remains an explicit gap that the remaining-pair count does not show. ISO A.8.27 stays unresolved for PM-C01. No link was added or removed. Rerun structural results: zero errors; 103 subcontrols, 1081 unique links, 1008/1509 parent pairs linked, 501 open; PM-C01 has 86 of 109 parent pairs linked and 23 remain. Earlier family counts in this record are historical. This is a draft semantic correction, not normative, runtime or independent verification.

## Backup and recovery family correction follow-up

2026-12-24, proposed and unreviewed, baseline `d8d12ba`: recorded PM-C13 review corrections were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#backup-and-recovery-correction-pass). The PM-C13-06 contract and PM-V13-06 pass condition gained a refused new backup copy under a retired decrypt-only key version, continued destruction denial when only some dependent copies have a recorded disposition, release of the dependency block after the last dependent copy disposition, and a copy set whose only off-domain copy shares identity or key dependencies with the primary state; a copy set without an independent copy stays an open recovery deficiency. PM-V13-02 gained a PM-C07-04 integration fixture for copied-backup unreadability, and PM-V13-05 keeps a recovery deficiency with only a passing security retest open. The SOC 2 CC7.4 and ISO A.5.23 links are marked partial; their uncovered elements are not shown in the remaining-pair count. PCI 3.5.1.2 and 6.5.1 stay unresolved for PM-C13. No link was added or removed. Rerun structural results: zero errors; 103 subcontrols, 1081 unique links, 1008/1509 parent pairs linked, 501 open; PM-C13 has 31 of 45 parent pairs linked and 14 remain. Earlier family counts in this record are historical. This is a draft semantic correction, not normative, runtime or independent verification.

## Physical, device and media family correction follow-up

2026-12-24, proposed and unreviewed, baseline `62eb1e0`: recorded PM-C14 review corrections were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#physical-device-and-media-correction-pass). The PM-C14-07 contract and PM-V14-07 pass condition now name PM-C14-07 as the admission posture decision owner with its baseline, session, network, malware and encryption interfaces, and gained a prohibited exception rejected despite approval, an absent compensating measure, use outside the recorded exception scope, a stale posture under a valid exception and an exception expiring mid-session. The PM-C14-06 contract and PM-V14-06 pass condition gained a missing required escort, departure before credential expiry, actual entry denial of a terminated holder's credential and an overdue access review; a profile without a project-controlled area is reported as not exercised, neither a pass nor an applicability decision. The PM-C14-02 contract and PM-V14-02 pass condition gained expired, location-omitting and overdue-review provider evidence consumed from PM-C02-05. The PCI 9.4.4 and ISO A.5.11 links are marked partial; their uncovered elements are not shown in the remaining-pair count. PCI 9.4.5 and 9.4.5.1 stay unresolved for PM-C14, and no matrix parent reference changed. No link was added or removed. Rerun structural results: zero errors; 103 subcontrols, 1081 unique links, 1008/1509 parent pairs linked, 501 open; PM-C14 has 41 of 56 parent pairs linked and 15 remain. Earlier family counts in this record are historical. This is a draft semantic correction, not normative, runtime or independent verification.

## Configuration and component inventory family correction follow-up

2026-12-24, proposed and unreviewed, baseline `47f22e4`: recorded PM-C04 review corrections were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#configuration-and-component-inventory-correction-pass). The PM-C04-06 contract and PM-V04-06 pass condition gained independent discovery and rejection of a safeguard's own enrollment list as its reference population. They also gained a component observed only by independent discovery, missing and stale enrollment records that report every expected component as not covered, a registered asset absent from the scan population and an approved exception against a mandatory safeguard that is rejected. The contract now states PM-C04-06 as the population comparison owner only, without duplicating PM-C14-07 admission decisions. The PM-C04-02 contract and PM-V04-02 pass condition gained exact artifact coordinates for PM-C08-06 matching, distinct same-name components, an unresolved version passed on as unknown and an unchanged installed version after a recorded remediation. The PCI 6.3.1 and 6.3.3 and ISO A.8.8 links to PM-C04-02 are marked partial; their uncovered elements are not shown in the remaining-pair count. PCI 2.2.3 and 10.6.2 and ISO A.7.14 and A.8.17 stay unresolved for PM-C04, and no matrix parent reference changed. The requested comparison with the prior candidate result was not possible because that result was unavailable. No link was added or removed. Rerun structural results: zero errors; 103 subcontrols, 1081 unique links, 1008/1509 parent pairs linked, 501 open; PM-C04 has 48 of 87 parent pairs linked and 39 remain. Earlier family counts in this record are historical. This is a draft semantic correction, not normative, runtime or independent verification. Superseded 2026-12-24, appended without changing the entry above: comment 8043371022 supplied the candidate references, and the [candidate comparison](#configuration-and-component-inventory-family-candidate-comparison) completed the comparison. The [artifact provenance gap](../CONTROL_IMPLEMENTATION_DESIGN.md#configuration-and-component-inventory-second-correction-pass) remains open.

## Cryptography and key lifecycle family correction follow-up

2026-12-24, proposed and unreviewed, baseline `1d1f9a1`: recorded PM-C07 review corrections were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#cryptography-and-key-lifecycle-correction-pass). The PM-C07-06 contract and PM-V07-06 pass condition now evaluate exceptions with the shared PM-48 exception semantics, classify each prohibited item as a mandatory prohibition or exception-eligible with an unclassified item treated as mandatory, and terminate established connections at exception expiry or loss of compensating protection. The PM-C07-07 contract and PM-V07-07 pass condition gained certificate and trust material metadata, discovery coverage reconciled against an independent population, and a reconciliation with an unknown in-scope location that is not reported complete. The PM-C07-08 contract and PM-V07-08 pass condition gained PM-C13-06 restore and dependency release integration, denial of a new backup copy under a retired key, enumeration of every recoverable key copy including wrapped and exported copies, provider deletion completion and rejection of an erasure claim for an unqualified media type or provider method. The PCI 3.6.1.4 and ISO A.8.33 dispositions are marked partial; their uncovered elements are not shown in the remaining-pair count. The PCI 9.4.7, SOC 2 CC6.5 and ISO A.7.14 links are conditional on a qualified cryptographic erasure method. PCI 2.2.2, 6.2.4, 8.3.7 and 10.2.1.5, SOC 2 P4.3 and ISO A.8.10 stay unresolved for PM-C07, and no matrix parent reference changed. First-pass PM-C07 links remain provisional because candidate agreement was not independently verified. No link was added or removed. Rerun structural results: zero errors; 103 subcontrols, 1081 unique links, 1008/1509 parent pairs linked, 501 open; PM-C07 has 52 of 109 parent pairs linked and 57 remain. Earlier family counts in this record are historical. This is a draft semantic correction, not normative, runtime or independent verification.

## Threat exposure and malware family correction follow-up

2026-12-24, proposed and unreviewed, baseline `e24fe0f`: recorded PM-C08 review corrections were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#threat-exposure-and-malware-correction-pass). The PM-C08-06 contract and PM-V08-06 pass condition keep scanner qualification and exact advisory matching, consume the PM-C04-02 artifact coordinates and unresolved versions, and gained an unavailable advisory source, an advisory source older than its currency limit, an unsupported ecosystem and an interrupted scan, each reported as not passed and keeping PM-C09-06 promotion blocked. The PM-C08-04 contract and PM-V08-04 pass condition gained release-based deadlines for applicable critical and high patches running from the upstream release time, no reset by reclassification, rescanning or recreation, a missing release time flagged for review and installation counted only on the observed fixed version. The PM-C08-07 contract and PM-V08-07 pass condition now report observed state only against the independently reconciled PM-C04-06 population and gained never-reporting and stopped telemetry, an unapproved exclusion, a removed scan mode and an undetected harmless test file under a healthy self-report. Partial PM-C08-06 links were added to PCI 6.3.1 and ISO A.8.8; both pairs were already covered. PCI A1.2.3 is marked partial; its uncovered elements are not shown in the remaining-pair count. SOC 2 CC4.1 and CC7.2, ISO A.8.16 and PCI 11.5.1 and 11.5.1.1 stay unresolved for PM-C08, and no matrix parent reference changed. First-pass PM-C08 links remain provisional because candidate agreement was not independently verified. No link was removed. Rerun structural results: zero errors; 103 subcontrols, 1083 unique links, 1008/1509 parent pairs linked, 501 open; PM-C08 has 39 of 66 parent pairs linked and 27 remain. Earlier family counts and link totals in this record are historical. This is a draft semantic correction, not normative, runtime or independent verification.

## Incident detection and response family correction follow-up

2026-12-24, proposed and unreviewed, baseline `398780c`: recorded PM-C12 review corrections were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#incident-detection-and-response-correction-pass). The PM-C12-06 contract and PM-V12-06 pass condition keep restricted intake, original receipt time and escalation, and gained an authenticated private tenant reporting channel, a tenant A report denied by content, reporter identity and existence to a tenant B user and an unauthorized responder, and routing of a privacy complaint to PM-C16-05 and a vulnerability report to PM-C08-06 without a duplicate case, with a linked triage record when active exploitation is indicated. The PM-C12-07 contract and PM-V12-07 pass condition gained a discovered prohibited-data marker with a sensitive authentication data assessment, a marker with no lineage that escalates and cannot close without an identified source or recorded investigation outcome, closure only after verified cleanup, a residual backup copy that blocks closure without an obligation-specific disposition, access isolation and restore prevention, and reingestion or restore after closure denied and reopening the case. The PM-C12-08 contract and PM-V12-08 pass condition gained a 12-month review and exercise baseline or stricter applicable interval, an uncovered role coverage window and a revision without approver, reason or trigger. Partial links were added from PM-C12-06 to PCI A1.2.3 and ISO A.6.8, from PM-C12-07 to PCI 12.10.7 and A3.2.5.2 and from PM-C12-08 to PCI 12.10.1, 12.10.2 and 12.10.6 and ISO A.5.24; all eight pairs were already covered. PCI 3.2.1, 3.3.1 and 6.5.5 and the PM-C12-03 link to SOC 2 CC7.4 are marked partial; their uncovered elements are not shown in the remaining-pair count. SOC 2 CC1.1 and ISO A.5.36 stay unresolved for PM-C12, and no matrix parent reference changed. First-pass PM-C12 links remain provisional because candidate agreement was not independently verified. No link was removed. Rerun structural results: zero errors; 103 subcontrols, 1091 unique links, 1008/1509 parent pairs linked, 501 open; PM-C12 has 57 of 116 parent pairs linked and 59 remain. Earlier family counts and link totals in this record are historical. This is a draft semantic correction, not normative, runtime or independent verification.

## Resource and capacity family correction follow-up

2026-12-24, proposed and unreviewed, baseline `5e8908b`: recorded PM-C17 review corrections were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#resource-and-capacity-correction-pass). The PM-C17-04 contract and PM-V17-04 pass condition gained a threshold breach with complete measurement data that produces only a proposed resource change, recorded as a PM-C01-05 review input, and a paid or distributed scale-out attempted before an explicit owner decision that is denied; the contract now limits PM-C17-04 to technical capacity evidence. The PM-C01-05 contract and PM-V01-05 pass condition gained a review packet without the PM-C17-04 capacity input that cannot be completed, a packet without a recorded resource decision that stays open, an acknowledgment-only decision that is rejected and a recorded deferral that passes. The PM-C17-04 links to ISO 6.2, 7.1 and 9.1 are marked partial; their uncovered elements are not shown in the remaining-pair count. ISO 5.1 stays unresolved for PM-C17, and no matrix parent reference changed. No link was added or removed. Rerun structural results: zero errors; 103 subcontrols, 1091 unique links, 1008/1509 parent pairs linked, 501 open; PM-C17 has 13 of 14 parent pairs linked and 1 remains. Earlier family counts and link totals in this record are historical. This is a draft semantic correction, not normative, runtime or independent verification.

## Physical, device and media family follow-up correction

2026-12-24, proposed and unreviewed, baseline `f7e216d`: PM-C14 review corrections recorded after the first PM-C14 correction pass were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#physical-device-and-media-follow-up-correction-pass). The PM-C14-04 contract and PM-V14-04 pass condition gained a media inventory entry per media item, with identity, classification, custodian, location and disposition state. They also gained a media item present in a custody or transfer record but absent from the inventory, flagged as an omission with its transfer denied, and an incomplete inventory entry that fails validation. Further cases are a verification older than its approved interval that is escalated and not reported complete, a material change with no later verification, and a discrepancy without investigation and corrective action that keeps the verification open. PM-C14-04 links were added to PCI 9.4.5, as partial and limited to media items, and to PCI 9.4.5.1. The PM-C04-04 link to PCI 9.4.5.1 was removed, because configuration drift is not media inventory evidence; that PM-C04 pair is now open. The PM-C04-02 link to PCI 9.4.5 is kept and recorded as partial, limited to component discrepancy. PCI 9.4.4 and ISO A.5.11 stay partial, and no matrix parent reference changed. Rerun structural results: zero errors; 103 subcontrols, 1092 unique links, 1009/1509 parent pairs linked, 500 open. PM-C14 has 43 of 56 parent pairs linked and 13 remain. PM-C04 has 47 of 87 linked and 40 remain. In the worklist above, PM-C14 PCI 9-4-5 and 9-4-5-1 are now linked and PM-C04 PCI 9-4-5-1 is open. Earlier family counts and link totals in this record are historical. This is a draft semantic correction, not normative, runtime or independent verification.

## Configuration and component inventory family candidate comparison

2026-12-24, proposed and unreviewed, baseline `efe86d0`: the first-pass PM-C04 dispositions were compared pair by pair with the two earlier candidate reviews, comments 7963956121 and 7964053517, in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#configuration-and-component-inventory-candidate-comparison). Of 52 pairs, 20 agree and 32 differ. The PCI 2.1.1 link to PM-C04-03 is marked partial, limited to actual application of the baseline, and the ISO A.7.13 link to PM-C04-04 is marked partial, limited to post-maintenance configuration verification; their uncovered elements are not shown in the remaining-pair count. Seven pairs that both candidates linked to PM-C04-02 stay open, because no PM-V04-02 fixture exercises them. No link was added or removed, and no matrix parent reference changed. Rerun structural results: zero errors; 103 subcontrols, 1092 unique links, 1009/1509 parent pairs linked, 500 open. PM-C04 has 47 of 87 parent pairs linked and 40 remain. Agreement between candidate runs is not independent verification. This is a draft semantic comparison, not normative, runtime or independent verification.

## Physical, device and media family second follow-up correction

2026-12-24, proposed and unreviewed, baseline `a3e0a0d`: PM-C14 review corrections recorded in comment 8044852443 were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#physical-device-and-media-second-follow-up-correction-pass). The PCI 9.4.5.1 link to PM-C14-04 is now Linked (provisional) pending authoritative source and interval qualification under BL-004 and executed omission and overdue fixtures. The PM-C14-04 contract records the 12-month interval as a draft reading. The PM-C14 reconciliation crosswalk link rows mark PCI 9.4.4, PCI 9.4.5 and ISO A.5.11 as (partial) and PCI 9.4.5.1 as (provisional). The structural checker extracts link identifiers only, so these annotations do not change structural counts. No link was added or removed, and no matrix parent reference changed. Rerun structural results: zero errors; 103 subcontrols, 1092 unique links, 1009/1509 parent pairs linked, 500 open, 13 of them PM-C14. This is a draft semantic correction, not normative, runtime or independent verification.

## Configuration and component inventory family second correction

2026-12-24, proposed and unreviewed, baseline `19fed62`: PM-C04 review corrections recorded in comment 8044852443 were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#configuration-and-component-inventory-second-correction-pass). Each historical record saying the owner must supply the PM-C04 candidate reference, including the PM-C04 correction follow-up above, now carries an appended supersession note pointing to the candidate comparison; the earlier text is kept. The remaining artifact provenance gap is recorded: the two candidate reviews exist only as unreviewed issue comments, with no pinned repository copy or digest. The PM-C04 reconciliation crosswalk link rows mark PCI 6.3.1, 6.3.3 and 2.1.1 and ISO A.8.8 and A.7.13 as (partial, provisional) and the other eight first-pass links as (provisional), and the earlier crosswalk marks the PM-C04-02 link to PCI 9.4.5 as (partial). The structural checker extracts link identifiers only, so these annotations do not change structural counts. No link was added or removed, and no matrix parent reference changed. Rerun structural results: zero errors; 103 subcontrols, 1092 unique links, 1009/1509 parent pairs linked, 500 open, 40 of them PM-C04. This is a draft semantic correction, not normative, runtime or independent verification.

## Incident detection and response family second correction

2026-12-24, proposed and unreviewed, baseline `c31ec39`: PM-C12 review corrections recorded in comment 8044852443 were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#incident-detection-and-response-second-correction-pass). The earlier crosswalk PM-C12-03 link row marks PCI 12.10.7 and A3.2.5.2 as (partial, access restriction only) and SOC 2 CC7.4 as (partial). The PM-C12 reconciliation crosswalk link rows mark PCI A1.2.3 and ISO A.6.8 for PM-C12-06, PCI 3.2.1, 3.3.1, 6.5.5, 12.10.7 and A3.2.5.2 for PM-C12-07, and PCI 12.10.1, 12.10.2 and 12.10.6 and ISO A.5.24 for PM-C12-08 as (partial), matching the pair dispositions and the correction pass scope table. Scope rows state that the PM-C12-03 links are not discovery, removal, notification, recovery or prevention evidence. The open 24-hour response coverage, alert routing deadline, notification and recovery, and prohibited-data prevention gaps are retained. The structural checker extracts link identifiers only, so these annotations do not change structural counts. No link was added or removed, and no matrix parent reference changed. Rerun structural results: zero errors; 103 subcontrols, 1092 unique links, 1009/1509 parent pairs linked, 500 open, 59 of them PM-C12. This is a draft semantic correction, not normative, runtime or independent verification.

## Incident detection and response family third correction

2026-12-25, proposed and unreviewed, baseline `3fe07b7`: PM-C12 review corrections recorded in comment 8048958359 were applied in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md#incident-detection-and-response-third-correction-pass). The PM-C12-03 contract now states data access restriction for affected originals and derived copies during a restricted case, and PM-V12-03 gains a planned negative fixture for unauthorized access by an unassigned operator, a user of an unrelated tenant or a responder whose assignment has been revoked, with assigned responder access and isolated case evidence. The fixture is not executed. No link was added, removed or reclassified, and no matrix parent reference changed; the PM-C12-03 links to PCI 12.10.7 and A3.2.5.2 stay partial, access restriction only. Rerun structural results: zero errors; 103 subcontrols, 1092 unique links, 1009/1509 parent pairs linked, 500 open, 59 of them PM-C12. This is a draft semantic correction, not normative, runtime or independent verification.
