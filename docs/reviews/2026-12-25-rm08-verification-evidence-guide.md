# RM-08 structural verification evidence package

| Document control | Value |
| --- | --- |
| Identifier | PM-REV-019 |
| Revision | 0.2 |
| Date | 2026-12-25 |
| Owner | GGCLTMGT |
| Input commit | `38ee617014b361fc505fc4cae1be141801e32bca` |
| Evidence-publishing commit | `8b58aa47e04e9d52f0e1b60c3d12b998c60d42f7`, as verified in comment 8068411789 |
| Request | Comment 8044852443, third item; documentation task approved in comment 8067795290; follow-ups in comment 8068411789 |
| Status | Proposed and unreviewed. Author-prepared guide to measured structural evidence; independent execution and semantic review pending |

## Purpose and scope

This package pins the structural checker evidence for the RM-08 correction stack at the input commit so that a reviewer can repeat every check without relying on the execution-side reports. It covers the structural checker run, the strict-completeness run, the input file digests and five negative fixtures. It describes the input commit only. Edits made in the same change as this guide, including the PM-C17-04 link annotation recorded in PM-45 revision 0.52 and the new review documents, are not part of the measured input.

A structural pass is not semantic acceptance. Nothing in this package accepts a link, closes a finding or blocker, or claims compliance.

## Package contents

| File | Content | Origin |
| --- | --- | --- |
| `docs/reviews/2026-12-25-rm08-measured-evidence.md` | Input commit and tree, checker digest and last changing commit, runtime, measurement time, exit codes, output digest, counts, input document digests and negative fixture results | Measured at the input commit and published unchanged |
| `docs/reviews/2026-12-25-rm08-checker-output.json` | The full checker output, including all 500 parent-pair gaps | Measured at the input commit and published unchanged |
| This guide | Commands, expected results and limits | Author-prepared; not measured |

## Pinned values

All values are copied from the measured evidence file. None was recomputed for this guide.

| Item | Measured value |
| --- | --- |
| Input commit | `38ee617014b361fc505fc4cae1be141801e32bca` |
| Input tree | `f6e8dbc44eb7655250b820c6215cefdec557b7e4` |
| Checker | `tools/check-control-crosswalk.mjs`, SHA-256 `fbe5aa54c41d6b9dcc4e28d84c1d9939f2eaa31105552683137c32faf9fd0f72` |
| Checker last changed in | `8b78e88ba9ef05e992274c51d5cde4c41cbb2028` |
| Runtime | Node v24.24.0, Linux x86_64 |
| Measured at | 2026-12-25T13:44:44Z |
| Default run | Exit 0 |
| `--require-complete` run | Exit 1, expected while gaps remain |
| Checker output | SHA-256 `2decf753af4b125140b8cec6b501013cde4e7bcbdd6771ab64a508d5b4c03cb5` |
| Counts | `{"errors":0,"frameworkRows":464,"parents":17,"subcontrols":103,"links":1092,"mappedPairs":1009,"parentPairs":1509,"gaps":500,"unlinked":0}` |
| `docs/CONTROL_IMPLEMENTATION_DESIGN.md` | `f9cf6a3559343acfa05a248fecc7a61623aa3851d2de1856f88be1514faeba50` |
| `docs/PCI_DSS_IMPLEMENTATION_MATRIX.md` | `02cad3788353866945b2bd458d0fc5b5f17ddc2ceeeacc73622585e5cd7647f3` |
| `docs/SOC2_IMPLEMENTATION_MATRIX.md` | `6c61be1c131542c8a02a28beee02100a9d9bf16b777ad4c0ac0ecc7deb9caf80` |
| `docs/ISO27001_IMPLEMENTATION_MATRIX.md` | `61ac6caea78537020f6ce01c37369dcb6882ef7726c5146f1a1a3ba73d42ddf7` |

The full output also reports 280 PCI DSS, 61 SOC 2 and 123 ISO/IEC 27001 draft rows, 16 rule cases, 12 topology cases, 28 requirements and 9 blockers.

## Repeating the checks

Use a clone of the public repository. The commands assume a POSIX shell, Git, `sha256sum`, GNU `sed` and Node.js. With BSD `sed`, write `sed -i ''` instead of `sed -i`.

### 1. Pin the input

```sh
git checkout --detach 38ee617014b361fc505fc4cae1be141801e32bca
git rev-parse HEAD 'HEAD^{tree}'
git log -1 --format=%H -- tools/check-control-crosswalk.mjs
git status --porcelain
```

Expected: the input commit, then tree `f6e8dbc44eb7655250b820c6215cefdec557b7e4`, then `8b78e88ba9ef05e992274c51d5cde4c41cbb2028`, and no output from `git status --porcelain`. A modified or untracked file under `docs/` or `tools/` invalidates the run.

### 2. Verify the file digests

```sh
sha256sum tools/check-control-crosswalk.mjs \
  docs/CONTROL_IMPLEMENTATION_DESIGN.md \
  docs/PCI_DSS_IMPLEMENTATION_MATRIX.md \
  docs/SOC2_IMPLEMENTATION_MATRIX.md \
  docs/ISO27001_IMPLEMENTATION_MATRIX.md
node --version
```

Expected: the five digests in the pinned values table. Record the Node version; the measured run used v24.24.0.

### 3. Run the checker

```sh
out=$(mktemp)
node tools/check-control-crosswalk.mjs > "$out"; echo "exit $?"
sha256sum "$out"
node -e 'const r=JSON.parse(require("fs").readFileSync(process.argv[1],"utf8"));console.log(JSON.stringify({errors:r.errors.length,frameworkRows:r.frameworkRows,parents:r.parents,subcontrols:r.subcontrols,links:r.links,mappedPairs:r.mappedPairs,parentPairs:r.parentPairs,gaps:r.gaps,unlinked:r.unlinked.length}))' "$out"
node tools/check-control-crosswalk.mjs --require-complete > /dev/null; echo "exit $?"
```

Expected: `exit 0`; output digest `2decf753af4b125140b8cec6b501013cde4e7bcbdd6771ab64a508d5b4c03cb5`; the counts line in the pinned values table; then `exit 1` for the strict run.

If the digest differs, compare the content with the published output. The detached input checkout does not contain the published file, because the file was added by the later evidence-publishing commit. Read it from that commit with `git show`, without switching or modifying the measured checkout:

```sh
pub=$(mktemp)
git show 8b58aa47e04e9d52f0e1b60c3d12b998c60d42f7:docs/reviews/2026-12-25-rm08-checker-output.json > "$pub"; echo "exit $?"
sha256sum "$pub"
diff "$out" "$pub"; echo "exit $?"
git status --porcelain
```

The clone must contain the evidence-publishing commit. Expected: `exit 0` from `git show`; a published file digest equal to the measured output digest, because the file was published unchanged (this guide did not measure the published copy); and no output from `git status --porcelain`, which shows the measured checkout was not changed. A difference only in a trailing line ending is a capture difference; any other difference is a failed reproduction. The published measured evidence file, `docs/reviews/2026-12-25-rm08-measured-evidence.md`, can be read from the same commit in the same way.

### 4. Repeat the negative fixtures

Each fixture uses a fresh copy of `docs` and `tools`, applies one change and runs the copied checker. Every fixture must exit 1 with at least one error.

```sh
fixture() { d=$(mktemp -d); cp -R docs tools "$d"/; printf '%s\n' "$d"; }
report() { node "$1/tools/check-control-crosswalk.mjs" > "$1/out.json"; echo "exit $?"; node -e 'const r=JSON.parse(require("fs").readFileSync(process.argv[1],"utf8"));console.log(r.errors.length, r.errors[0])' "$1/out.json"; }

# NF-1: duplicate one PCI DSS matrix row
d=$(fixture); sed -i '/PM-VPCI-1-2-1:/p' "$d/docs/PCI_DSS_IMPLEMENTATION_MATRIX.md"; report "$d"

# NF-2: delete one SOC 2 matrix row; set ROW to the chosen row's verification identifier
ROW=PM-VSOC-CC1-1
d=$(fixture); sed -i "/$ROW:/d" "$d/docs/SOC2_IMPLEMENTATION_MATRIX.md"; report "$d"

# NF-3: point ISO/IEC 27001 row 4.1 at a verification identifier that does not match it
d=$(fixture); sed -i 's/PM-VISO-4-1:/PM-VISO-99-99:/' "$d/docs/ISO27001_IMPLEMENTATION_MATRIX.md"; report "$d"

# NF-4: rename one linked verification identifier in the PM-C04-04 crosswalk row
d=$(fixture); sed -i 's/^| PM-C04-04 | PM-VPCI-1-2-1,/| PM-C04-04 | PM-VPCI-99-9-9,/' "$d/docs/CONTROL_IMPLEMENTATION_DESIGN.md"; report "$d"

# NF-5: delete the definition row of subcontrol PM-C05-02
d=$(fixture); sed -i '/^| PM-C05-02 — /d' "$d/docs/CONTROL_IMPLEMENTATION_DESIGN.md"; report "$d"
```

| Fixture | Measured exit | Measured errors | Measured first error | Reproduction note |
| --- | ---: | ---: | --- | --- |
| NF-1 | 1 | 1 | Duplicate framework row PM-VPCI-1-2-1 | The command duplicates the only line that defines PM-VPCI-1-2-1 |
| NF-2 | 1 | 4 | SOC2_IMPLEMENTATION_MATRIX expected 61 draft rows, got 60 | The evidence does not name the deleted row. The checker reports the row count, the index mismatch and the inventory count, plus one error for each crosswalk link to the deleted row, so the total depends on the row chosen. The first error and exit code must match |
| NF-3 | 1 | 4 | Requirement/verification identifier mismatch: 4.1 PM-VISO-99-99 | The command changes the one line that defines PM-VISO-4-1 |
| NF-4 | 1 | 1 | Missing or incompatible framework parent PM-C04-04 PM-VPCI-99-9-9 | The evidence does not name the renamed identifier. The command renames PM-VPCI-1-2-1, which PM-C03-02 also links, so the row keeps a narrower link and one error is expected; a different choice can add an unlinked-row error |
| NF-5 | 1 | 14 | Unknown subcontrol PM-C05-02 | The command deletes the only definition line of PM-C05-02 |

The fixture commands in this guide are author-written reconstructions from the measured changes and first errors. They were not executed for this guide. A reviewer should record the observed exit, error count and first error for each fixture next to the measured values.

NF-2 and NF-4 in particular are reconstructed fixtures, not the exact measured mutations: the measured evidence does not name the deleted SOC 2 row or the renamed identifier, so a reproduction can match the measured exit and first error without repeating the measured edit. This limitation stays until an independent run records the exact edits.

### 5. Record exact edits and all checker inputs

For future independent verification, record the exact edit and the digest of every checker input for each fixture, run in the fixture directory before calling `report`. The checker reads its own file and eight documents, listed in the checker source.

```sh
inputs() { (cd "$1" && sha256sum tools/check-control-crosswalk.mjs \
  docs/PCI_DSS_IMPLEMENTATION_MATRIX.md docs/SOC2_IMPLEMENTATION_MATRIX.md \
  docs/ISO27001_IMPLEMENTATION_MATRIX.md docs/CONTROL_IMPLEMENTATION_DESIGN.md \
  docs/RULES_ENGINE.md docs/PLATFORM_ENGINEERING.md docs/TRACEABILITY.md \
  docs/REMEDIATION_BLOCKERS.md); }
edit() { diff -r docs "$1/docs" > "$1/edit.diff"; cat "$1/edit.diff"; sha256sum "$1/edit.diff"; }

# example for one fixture: create, change, record, then run
d=$(fixture); sed -i '/PM-VPCI-1-2-1:/p' "$d/docs/PCI_DSS_IMPLEMENTATION_MATRIX.md"; edit "$d"; inputs "$d"; report "$d"
```

Run `inputs .` once on the unmodified checkout as well. No measured values exist for the edit files or for the four documents that the measured evidence does not pin, so these steps have no expected digests; the reviewer records the observed values. Expected: each `edit.diff` shows exactly the one intended change and each fixture changes the digest of exactly one input document. These commands were not executed for this guide.

## What the evidence does not prove

- **No semantic acceptance.** The checker validates identifiers, counts, parent compatibility and that every framework row has at least one narrower link. It does not read rationales, partial, provisional or conditional annotations, pass conditions or pair dispositions. Zero structural errors does not show that any link, disposition or correction is right.
- **Partial links count as mapped.** The 1009 mapped pairs include partial and provisional links. Their uncovered elements are recorded in PM-45 dispositions and are not part of the 500-gap count.
- **No executed control tests.** Every PM-V verification case remains planned and unexecuted, including the planned PM-V12-03 negative fixture.
- **No independent execution.** The measured values were produced on the execution side, not by an independent reviewer. Independent execution of these commands remains outstanding.
- **Partial input pinning.** The checker also reads `docs/RULES_ENGINE.md`, `docs/PLATFORM_ENGINEERING.md`, `docs/TRACEABILITY.md` and `docs/REMEDIATION_BLOCKERS.md`. Their digests are not in the evidence; they are pinned only through the input tree.
- **Reconstructed NF-2 and NF-4.** The NF-2 and NF-4 commands are reconstructions, not the exact measured mutations, and the measured fixture runs did not record their exact edits or the digests of all checker inputs.
- **Limited fixtures.** Five fixtures show that five kinds of corruption are rejected. They do not show that the checker detects a link moved to another compatible row, a removed or changed annotation, a deleted disposition row, altered rationale text or any other change it does not inspect.
- **One runtime.** Only Node v24.24.0 on Linux x86_64 was measured.
- **Source, scope and ownership.** Nothing here reconciles requirements against authoritative text (BL-004 to BL-006), confirms applicability or scope (BL-007, BL-008), names owners or establishes reviewer independence.
- **PM-C04 artifact provenance.** The two PM-C04 candidate reviews, comments 7963956121 and 7964053517, are still unreviewed issue comments with no pinned repository copy, digest or retained check output. This package does not close that gap.
- **Later edits.** The evidence does not cover any commit after the input commit.

All 19 RM-08 findings, BL-001 to BL-009, the `--require-complete` gate and every acceptance gate remain open.

## Tracked evidence-review items

Comment 8068411789 recorded these as tracked evidence-review items, not grounds to interrupt the queued packages. They stay open until a reviewer records a disposition.

| ID | Item | Source | Treatment in this guide | Answer by | Status |
| --- | --- | --- | --- | --- | --- |
| ER-01 | The detached input checkout does not contain the published output file; retrieve it from the evidence-publishing commit for comparison without switching the measured checkout | Comment 8068411789 | Step 3 reads the file with `git show` from `8b58aa47e04e9d52f0e1b60c3d12b998c60d42f7` and checks that the measured checkout is unchanged | Reviewer | Addressed, unconfirmed; the added commands were not executed |
| ER-02 | NF-2 and NF-4 are reconstructed fixtures, not exact measured mutations; retain that limitation | Comment 8068411789 | Stated after the fixture table and in the limits | Reviewer | Open; the limitation stays |
| ER-03 | Capture the exact edits and all checker input digests in future independent verification | Comment 8068411789 | Step 5 gives recording commands for the edit and the nine checker inputs | Test execution | Open until an independent run records the values |

## Acceptance criteria

- [ ] An independent reviewer repeats steps 1 to 5 from the input commit and records observed results, runtime and any deviation.
- [ ] The reviewer confirms the published evidence and output files, read from the evidence-publishing commit, match the measured digests.
- [ ] The reviewer records the exact edit and the nine checker input digests for each fixture.
- [ ] The reviewer records the disposition of each limit above and of ER-01 to ER-03; none is closed by this guide.

## Related references

PM-45 control implementation design, PM-46 blocker register, PM-37 remediation plan, the session continuity record and the unresolved-question register PM-REV-020.

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed evidence package for comment 8044852443: measured evidence and full gap output published unchanged, with repeat commands, expected results and limits |
| 0.2 | 2026-12-25 | Proposed follow-ups from comment 8068411789: step 3 reads the published output from the evidence-publishing commit with `git show` without switching the measured checkout; NF-2 and NF-4 limitation stated explicitly; step 5 added to record exact edits and all nine checker input digests in future independent verification; tracked items ER-01 to ER-03. Measured values unchanged; the evidence still describes input commit `38ee617` only |
