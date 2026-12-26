# RM-07 Design Package: Secure Delivery, Licensing and Supply-Chain Integrity

| Document control | Value |
| --- | --- |
| Identifier | PM-REV-026 |
| Revision | 0.7 |
| Updated | 2026-12-26 |
| Owner | GGCLTMGT |
| Status | Proposed; author-level; unreviewed; no acceptance, approval or test result claimed |
| Package | [RM-07](../REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| Decision | [ADR 0018](../adr/0018-secure-delivery-supply-chain.md) (Proposed) |
| Builds on | [PM-REV-021](2026-12-25-rm02-design-package.md) with [ADR 0012](../adr/0012-minimal-single-host-topology.md) (approved by the owner on 2026-12-25), [PM-REV-023](2026-12-25-rm04-design-package.md) with [ADR 0015](../adr/0015-governed-agent-execution-tool-model-access.md), [PM-REV-024](2026-12-25-rm05-design-package.md) with [ADR 0016](../adr/0016-task-state-approval-effect-reconciliation.md) and [PM-REV-025](2026-12-25-rm06-design-package.md) with [ADR 0017](../adr/0017-knowledge-integrity-data-lifecycle.md) (the last three proposed, unreviewed) |

## Purpose and scope

Give the owner what is needed to approve the RM-07 decision and give a developer what is needed to start building: the applicable controls, an ordered build plan and a disposition for each of the nineteen RM-07 findings and risk record SR-08. Scope has two parts. First, delivery of PraxisMesh itself: the public source repository, its checks, its dependencies and how the owner installs a version. Second, the product's own publication check before it writes to a Git target, which in the first version is the simulated local target only. It builds on [PM-25](../SECURE_CICD.md), [PM-26](../ENVIRONMENT_BRANCH_GOVERNANCE.md), [PM-33](../LICENSE_GOVERNANCE.md), [PM-36](../PLATFORM_ENGINEERING.md#infrastructure-and-release-integrity), [PM-47](../TECHNOLOGY_AWARE_SECURITY.md) and [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and does not restate them. Technology-specific scanning of the projects that PraxisMesh works on (PM-47 TAS-02) is not decided here.

## 1. Recommendation

Protect the repository before the first line of program code, using what the repository host and two established open-source scanners already provide. Gitleaks, with one shared rule file, scans staged changes, every outgoing commit including intermediate commits, branches and tags, every pull request range and, inside the product, every candidate before publication. The host's push protection is a second, server-side layer. Main changes only through pull requests whose required checks passed on the exact head revision; nobody can force-push or delete it; changes from the separate identity that automated contributors use need the owner's approval; release tags can be created only by the owner. Every pull request runs every check. From the first dependency, Trivy produces an SBOM of the locked environment and the runner image, a short policy check applies the PM-33 licence rules and the review records, and the vulnerability scan fails closed on stale data or uncovered component types. A version is ready when the owner signs a release tag after repeating the checks on their own host; the installer verifies that signature and records exactly what it installed, and `praxis doctor` detects drift. No CI server, licence platform, SBOM service, signing service or paid dependency. Reasons and the comparison are in ADR 0018.

## 2. Controls that apply to this decision

Only first-version needs are listed. "Portion" means the part of the PM-V case that the first version can exercise; the rest waits for the gate in the next table. All verification cases are planned and unexecuted. Framework links per subcontrol are in PM-45 and are not repeated.

### Applicable to the first version

| Subcontrol | Verification | What the first version must show | Build task | Qualifying package |
| --- | --- | --- | --- | --- |
| PM-C09-01 Secure SDLC and release governance (parent) | PM-V09-01 (repository and installation portion) | An intermediate secret commit, an unapproved licence, a missing required check and a fixture or test principal in the installed product are each denied | D03, D04, D05, D06, D11 | RM-07 |
| PM-C09-02 Secure change | PM-V09-02 (repository portion) | A pull request cannot merge with a failing or missing required check or after its head changed; a change from the automated contributor identity cannot merge without the owner's approval; that identity cannot approve its own change | D04, D05 | RM-07 (seeded-defect review RM-10 and RM-11) |
| PM-C09-03 Supply chain and licensing | PM-V09-03 | Disallowed, unknown or unreviewed reciprocal licences fail; a direct dependency without a review record fails; a licence change on upgrade and an expired exception fail; a package whose hash differs from the lockfile fails installation | D06, D09 | RM-07 |
| PM-C09-04 Publication and promotion | PM-V09-04 | A synthetic secret in an intermediate commit is rejected by the pre-push hook, the CI range scan and the product publication check; installing a revision other than the signed tag is refused | D03, D04, D10, D11 | RM-07 |
| PM-C09-05 Reproducible release and recovery | PM-V09-05 (release portion) | Installation from a signed tag on a clean machine reproduces the recorded digests; upgrade then rollback to the previous tag passes preflight; an interrupted installation leaves the previous version running | D11 | RM-07 / RM-09 |
| PM-C09-06 Change-triggered security verification gate | PM-V09-06 (first-version portion) | Every pull request runs the full required set; a missing, stale, incomplete or unsupported scan result blocks merge; a change that touches safeguard files is flagged and listed in the release record; disabling a check in a workflow still leaves it required by the host rules | D04, D05, D07, D12 | RM-07 |
| PM-C09-07 Secure development procedure and accountable roles | PM-V09-07 | Workflows and the release procedure are versioned together; a release tag from an identity other than the owner is refused by the host and at installation; the automated identity holds no approval or administration role | D05, D11 | RM-07 |
| PM-C04-02 Inventory | PM-V04-02 (software portion) | The SBOM and review records give ecosystem, name, resolved version and digest for every package, tool, base image and model; same-name packages with different versions stay distinct; an unresolved version is recorded as unresolved | D06, D09 | RM-07 |
| PM-C04-03 Hardening | PM-V04-03 (repository and CI portion) | Exported effective repository and CI settings match the versioned baseline; any deviation fails the settings check | D05 | RM-07 |
| PM-C04-05 Configuration provenance | PM-V04-05 (installation portion) | The install manifest binds tag, commit, signer, lockfile, wheel, runner image, model and configuration digests; a tampered file, manifest or wrong revision is detected or refused | D11 | RM-07 |
| PM-C08-02 Exposure coverage | PM-V08-02 (dependencies and runner image portion) | An unsupported manifest type in the repository and a stale or unavailable advisory database each yield not passed, never clean | D07, D09 | RM-07 / RM-09 |
| PM-C08-06 Vulnerability identification fidelity | PM-V08-06 (scanner qualification portion) | Seeded vulnerable fixtures (a direct and a transitive Python package, an image package) are found with exact coordinates; a seeded fixture that is not found fails qualification | D07, D09 | RM-07 / RM-09 |
| PM-C07-03 Secret reference and scoped issuance | PM-V07-03 (repository portion) | The repository history holds no credential; no workflow job triggered by a pull request references a secret | D02, D04 | RM-04 |
| PM-C10-05 Evidence access and lifecycle | PM-V10-05 (public log portion) | A synthetic secret found in CI appears only redacted in the public job log and report | D04 | RM-08 |
| PM-C05-05 Elevation and segregation of duties | PM-V05-05 (delivery portion) | The automated identity cannot approve, merge without approval, change rules or create release tags; the workflow token cannot approve pull requests | D05 | RM-03 / RM-07 |
| PM-C01-04 Accountable authority and delegation | PM-V01-04 (release portion) | Only the owner can mark a release; a tag signed by a key not in the reviewed allowed-signer file is refused at installation | D05, D11 | RM-08 |
| PM-C02-04 Supplier qualification and responsibility | PM-V02-04 (source host portion) | A responsibility record for the repository host and its hosted runners states what each receives (public source and check results only) and what stays with the project; a workflow that would send a secret or non-public data fails the workflow policy | D04, D05 | RM-08 |

Topology intent contributed to: PM-VTOP-02 (repeatable installation from pinned artifacts with exact licences, dependency tree and checksums), completed with RM-02 B02, through D06 and D11.

### Controls that wait, and their gate

Waiting never means waived; each blocks the named gate until verified.

| Control | Why it waits | Gate |
| --- | --- | --- |
| Signed or attested distributed packages and images, published SBOM, third-party notices bundle, per-component distribution review (PM-C09-03 distribution portion; LIC-02, LIC-09 and DO-04 distribution parts) | Nothing is given to others in the first version (OD-13 working assumption); the source repository is already public under Apache-2.0 with its NOTICE | First distributed package or image |
| Promotion of one artifact across environments; production-grade deployment authorization (PM-26); environment-bound identities (PM-C05-09) | One synthetic qualification environment only | Second environment or any hosting profile |
| PM-C04-01 protected infrastructure state; plan and apply approval; workload identity federation; chargeable-resource safeguards for the optional OCI profile | No infrastructure-as-code and no cloud account (OD-01); state and plan files are blocked from the repository now (D01) | Reference hosting gate (ADR 0013) |
| Real Git host publication: host adapter, repository-scoped short-lived credential, PM-C07-02 channel validation, PM-C03-06 and PM-C03-07 egress change and detection, push protection on the target, stronger approval confirmation (OD-08), pull request reconciliation (ADR 0016) | Simulated target only; `git_host` destinations refuse to load (D10) | Real publication gate |
| PM-C08-01 vulnerability management process, PM-C08-04 remediation deadlines, PM-C08-03 and PM-C08-07 malware protection, PM-C08-05 scan closure | RM-09 owns operations; the first version reports findings and blocks merge on the placeholder rule in D07 | RM-09 build tasks; before first protected release |
| PM-C09-02 seeded-defect review qualification; PM-C11-03 reviewer qualification | Needs the review process from RM-10 and RM-11 | RM-10 and RM-11 build tasks |
| Independent review of each release, including the owner's self-merged changes | No qualified independent reviewer assigned (BL-002, BL-007) | Before release acceptance |
| PM-C10-04 integrity anchors for release records and check evidence | Evidence design is RM-08 and RM-09 | Before protected publication |
| Requirement-level framework mapping of the delivery controls | Source and mapping work under BL-004 to BL-008 | Before affected ADR approval |

## 3. Build plan

Same repository layout and test conventions as PM-REV-021 section 3, plus `tools/delivery/` (delivery scripts using only the Python standard library until B01 exists), `supply-chain/` (policy, review records, exceptions), `config/scanner/`, `.githooks/` and `.github/`. Test IDs are `D<task>-P<n>` (positive) and `D<task>-N<n>` (negative). Gates are tested by running the real scripts and scanners against synthetic fixture repositories created in temporary directories; repository rule tests run against the real repository with synthetic content and are recorded with pull request and commit identifiers. D01 to D04 and D06 have been started; their state is under each task.

### Combined order with RM-02 to RM-06

**D01 → D02 → D03 → D04 → D05** → B01 + **D06 + D07 + D08** → B02 → B03 → I01 → I02 → I09 → I03 → B04 + I04 → I05 → W01 → W02 → K01 → B05 → W03 → I06 → B10 → K02 → B06 → B08 → **D09** → B07 → G01 → G02 → G03 → B09 → I07 → K03 → K05 → G04 → B11 → G05 → K06 → G06 → K09 → **D10** → W04 → W05 → W06 → K04 → B12 → I08 → G07 → W07 → G08 → B13 → I10 → K07 → K08 → K10 → I11 → I12 → **D11** → W08 → K11 → G09 → K12 → **D12** → B14 → I13 → G10 → W09 → K13 → **D13** → B15.

D01 to D05 are the "RM-07 repository bootstrap safeguards" that PM-REV-021 makes the pre-condition for all build tasks. D01 can start as written now; D05 needs OD-11 (and OD-12 for its approval rule). B01 merges in the same pull request as D06 to D08, so the first dependency never lands without its gates.

### Changes to earlier tasks

| Task | Change | Reason |
| --- | --- | --- |
| B01 | Depends on D01 to D05; merges together with D06 to D08; the dependency inventory is `supply-chain/reviews.yaml` plus the D06 SBOM; B01-N3 reuses D06-N1; add `license-expression`, ruff and mypy as development dependencies with licences marked to verify | Gates exist before code; one inventory |
| B02 | `deploy/install.sh` installs Gitleaks for product use from `tools/delivery/tools.lock` with checksum verification and installs from a signed tag (D11); `praxis doctor` checks the scanner digest and the install manifest | Product scanner provenance; installation provenance |
| B06 | The runner base image is referenced by digest only and scanned by D09 before first use | Image inventory and vulnerabilities |
| B08 | A catalogue entry loads only when a `model` review record matches the checkpoint digest (D09) | LIC-05 |
| B11 | `publish` calls D10 `check_publication`; B11-N5 unchanged | One outgoing check |
| B13 | Export manifest records the install manifest digest | Restore knows which version produced the export |
| B15 | Inventory section uses the D06 SBOM and review records | One inventory |
| G05 | The patch secret scan uses `config/scanner/base.toml` with the product extension and scans the candidate range through D10 | One rule base |
| W04 | `approval-subject.v1` gains `publication_check_digest` (added before W04 is built, so no schema version change) | Approval bound to the check result |
| W05 | `operation_dispatch` reruns `check_publication` and abandons the operation when the digest differs | Check repeated at dispatch |
| K02 | The scanner is Gitleaks from D01; `config/detectors.yaml` becomes the product extension of `config/scanner/base.toml` | One rule base; RM-06 assumption 2 |
| K10 | History scanning uses the Gitleaks Git mode verified in D01, or the `git log -p` fallback | RM-06 assumption 2 |

### D01 — Pinned delivery tools and shared scanner rules

- **Creates:** `tools/delivery/tools.lock`, `tools/delivery/install-tools.sh`, `config/scanner/base.toml`, `.gitleaks.toml`, `supply-chain/reviews.yaml` (first entries: the delivery tools), `tests/gates/fixtures/secrets/` (synthetic credentials and canaries only).
- **Interfaces:** `install-tools.sh [--dest DIR]` installs exactly the tools in `tools.lock` (name, version, platform, download address, SHA-256) and exits non-zero on a checksum mismatch or a missing entry, installing nothing. `base.toml`: default credential rules; a canary rule for the synthetic canary prefix; path-only rules for `*.tfstate`, `*.tfstate.backup`, `*.tfplan`, `.terraform/`, private key files, `*.p12`, `*.pfx`, `*.jks`, `*.kdbx`, `.env` and `.env.*` (except `.env.example`), credential exports. `.gitleaks.toml` extends it with an allowlist of synthetic fixtures by fingerprint (finding, file and commit). Every invocation uses redaction and a non-zero exit code on findings and writes a JSON report.
- **Depends on:** nothing.
- **Tests:** D01-P1 the tools install and report the locked versions. D01-N1 an altered checksum in the lock stops installation and nothing is installed. D01-N2 a synthetic credential outside the allowlist is found. D01-N3 an empty `terraform.tfstate`, a private key file and a `.env` file are each found by the path rules. D01-N4 an allowlisted fixture passes, and the same content at another path is found. D01-N5 a canary is found in plain text and inside a JSON string. D01-N6 no report contains a secret value. The exact commands for range, directory and standard input scanning are recorded; a missing mode is recorded with its fallback (ADR 0018).
- **Done when:** tests pass on the owner's Ubuntu host and in a clean container; each tool's version, checksum and licence (verified, or to verify with the reason) is in `reviews.yaml`.
- **As built (2026-12-25, unreviewed):** the fingerprint allowlist is the file `.gitleaksignore`, because Gitleaks does not read fingerprints from `.gitleaks.toml`. `tools/delivery/scan.py` runs every scan and applies the path-only rules itself, because Gitleaks skips empty and binary files. It also scans commit messages and the messages of annotated tags on commits in the range, reports the Gitleaks inline allow comment as a finding that cannot be allowlisted, refuses a shallow clone, and warns when the scanner is not the pinned one; such a result is not qualified evidence. For D03: the message of a new tag on a commit outside the scanned range is not covered. Commands, fallbacks and limits are in the [delivery tools page](../../tools/delivery/README.md). Synthetic credentials are generated at run time, not stored. 2026-12-26: the Gitleaks 8.16.0 checksums for x86_64 and 64-bit ARM and the licence file of the x86_64 archive are recorded as verified against the official release on 2026-12-25. That version is much older than the newest release on that date, 8.30.1; what to check before a change is in the [delivery tools page](../../tools/delivery/README.md#move-to-a-newer-gitleaks-version). Not done yet: first a review of the record for each platform by a named person, which is due before the first installation there and which the installer does not check, with the licence file in the ARM archive; then the installation from the real address and the runs on the owner's host and in a clean container.

### D02 — Baseline history scan of the existing repository

- **Creates:** a redacted record under `docs/reviews/` of the scan of the current public repository; no other repository change.
- **Interfaces:** scan of a fresh mirror clone covering all branches and tags. Each finding is triaged: a real credential triggers the PM-25 exposure response (revoke first; any history rewrite needs the owner's decision); a false positive is added to the allowlist by fingerprint with a reason, through a reviewed change.
- **Depends on:** D01.
- **Tests:** D02-P1 the number of commits scanned equals the number of commits reachable from all refs. D02-N1 in a scratch copy only, a synthetic secret seeded in an old commit on a side branch and behind a tag is found (proves all-ref coverage). D02-N2 the record contains no secret value.
- **Done when:** the record states tool version, rule digest, commit count, findings and dispositions, and every real finding has completed its revocation step.
- **As built (2026-12-25, unreviewed):** `tools/delivery/history_scan.py` makes the mirror clone, scans it with the D01 rules and writes the record. It compares the commit counts of Git and Gitleaks, redacts file names that hold a secret, and writes no record when the scan is incomplete. A ref that does not point to a commit stops the scan and is named. The command and the triage steps are in the [delivery tools page](../../tools/delivery/README.md#scan-the-complete-history-of-a-repository). Not done yet: the scan of the public repository, its record and the triage. They need network access and the pinned scanner, installed after its review (D01). No result for the public repository is claimed.

### D03 — Local commit and push hooks

- **Creates:** `.githooks/pre-commit`, `.githooks/pre-push`, `tools/delivery/bootstrap.sh`; a contributor section describing the hooks as early feedback.
- **Interfaces:** pre-commit scans staged content. Pre-push reads the pushed ref lines and scans every commit being sent: for an existing remote ref the range from the remote value; for a new branch or tag every commit not already on the remote; deletions are skipped. `bootstrap.sh` sets `core.hooksPath`, runs `install-tools.sh` and checks the scanner version against the lock. A missing or wrong-version scanner fails the hook with a clear message.
- **Depends on:** D01.
- **Tests:** D03-P1 a clean commit and push succeed. D03-N1 a staged synthetic secret blocks the commit. D03-N2 a secret added in one commit and removed in the next blocks the push (intermediate commit). D03-N3 a new branch containing an older secret commit not on the remote is blocked. D03-N4 a tag pointing at a commit with a secret is blocked. D03-N5 a missing scanner makes the hook fail, not pass. D03-N6 a state file blocks the commit.
- **Done when:** all tests pass in a scratch repository with a local bare remote.
- **As built (2026-12-26, unreviewed):** both hooks call `tools/delivery/hooks.py`, which reuses the D01 scan. They accept only the scanner in `.tools/bin` in the locked version. For a new ref, or a remote value that was never fetched, the push hook asks the remote for its refs instead of trusting remote-tracking refs, which can be from an earlier address. It also scans the content of each annotated tag that is sent, which closes the gap noted under D01. Git skips a hook that is missing or not executable, so `core.hooksPath` names launchers that the bootstrap writes in the `.git` directory. They run `.githooks` of the current worktree and stop if it is missing, so a checkout, a reset or a new worktree cannot switch the hooks off. `bootstrap.sh` sets `core.hooksPath` last, so a failed installation does not enable the hooks, and it does not replace another value from local, global or system settings. Limits are in the [delivery tools page](../../tools/delivery/README.md#local-hooks). Not done yet: a bootstrap in a real clone, which needs network access and the scanner review that is open under D01.

### D04 — CI workflow and workflow policy

- **Creates:** `.github/workflows/ci.yml`, `.github/workflows/weekly.yml`, `tools/delivery/check_workflows.py`, `.github/dependabot.yml` (action pins only), `tests/gates/workflows/` fixtures.
- **Interfaces:** triggers `pull_request` and `push` to main; top-level `permissions: contents: read`; checkout pinned by commit without persisted credentials; tools from `install-tools.sh`. Jobs: `secrets` (redacted scan of every commit from the merge base to the head; on push, from the previous to the new head), `workflow-policy`, `docs` (structural crosswalk checker; any error fails). `check_workflows.py <dir>` fails on: an action not pinned to a 40-character commit; missing top-level permissions; write permission in a workflow triggered by pull requests; `pull_request_target` or `workflow_run` triggers; self-hosted runners; any secret referenced in a pull request job; event text interpolated directly into a `run` script. Weekly: full-history scan and the D12 suite. No path filters.
- **Depends on:** D01, D03.
- **Tests:** D04-P1 a documentation pull request passes all three jobs. D04-N1 a pull request whose earlier commit adds and later commit removes a synthetic secret fails `secrets`, and the job log and report show only a redacted value (PM-V09-04, PM-V10-05). D04-N2 each fixture workflow (tag-pinned action, missing permissions, `pull_request_target`, self-hosted runner, secret in a pull request job, event text in `run`) fails `check_workflows.py`. D04-N3 a failed scanner download fails `secrets`; it is never skipped. D04-N4 a checker error fails `docs`.
- **Done when:** `ci.yml` passes on a documentation pull request, every negative fixture fails as listed, and the job names are recorded for D05.
- **As built (2026-12-26, unreviewed):** the required check names for D05 are `secrets`, `workflow-policy` and `docs`; D06 adds `supply-chain`. The jobs check out with plain Git instead of a pinned checkout action, because no action commit could be verified when this was written; the repository is public, so no credentials are used. `.github/dependabot.yml` therefore has nothing to update yet. `check_workflows.py` reads a small part of YAML itself, because Python has no YAML reader. It is stricter than planned: it refuses every expression in a script, every runner except `ubuntu-24.04`, filters on pull request triggers, and every setting it has no rule for, such as `if`, `continue-on-error`, containers and reusable workflows. A task that needs one of these adds it with a rule and tests. The weekly workflow holds the history scan only; D12 adds its suite, and the RM-11 tasks add the jobs that PM-REV-029 lists. The tests run the scripts of the real jobs in local clones. Limits are in the [delivery tools page](../../tools/delivery/README.md#ci-checks). Not done yet: a run on a real pull request on the repository host. It installs the scanner, so the review that is open under D01 comes first.

### D05 — Repository rules, host settings and responsibility record

- **Creates:** `.github/CODEOWNERS` (the owner's account for all paths), `tools/delivery/repo-settings.expected.json`, `tools/delivery/check_repo_settings.py`, a `service` record in `reviews.yaml` for the repository host and its hosted runners, and a redacted settings export under `docs/reviews/`.
- **Owner actions (OD-11, OD-12):** apply the rules and settings below once; create the automated contributor identity with write access and no administrator role.
- **Interfaces:** rule set `main-protection` on the default branch: pull request required, required checks `secrets`, `workflow-policy`, `docs` (later also `supply-chain`, `vulnerabilities`, `quality`, `tests`) on an up-to-date head, force-push and deletion blocked, no bypass. Rule set `main-review`: one approval, code owner review, stale approvals dismissed on push, approval of the latest push required; the repository administrator role may merge its own pull requests without approval, through pull requests only (exact behaviour to verify). Rule set `release-tags` on `refs/tags/v*`: creation restricted to the owner, update and deletion blocked. Secret scanning and push protection on. Workflow token read-only by default and unable to create or approve pull requests; only GitHub-owned actions and pinned actions allowed; workflows from first-time contributors need approval. Two-factor authentication on the owner's account confirmed by the owner. `check_repo_settings.py` reads the effective settings through the host API using the owner's existing authenticated command-line session (no token stored in the repository) and exits non-zero on any difference from the expected file.
- **Depends on:** D04; OD-11 and OD-12.
- **Tests:** D05-P1 a pull request with passing checks is merged by the owner. D05-N1 a direct push to main by the owner is refused. D05-N2 force-push and deletion of main are refused. D05-N3 a pull request with a failing required check cannot be merged by anyone, including the owner. D05-N4 a pull request from the automated identity with passing checks cannot be merged without the owner's approval; that identity can neither approve it nor merge it. D05-N5 a commit pushed after approval dismisses the approval. D05-N6 the automated identity cannot create, move or delete a `v*` tag, and the owner cannot move or delete an existing one. D05-N7 a push of the host's documented test token, if one exists, is refused by push protection (to verify; otherwise recorded as not run, never as passed). D05-N8 changing one setting away from the expected file makes `check_repo_settings.py` fail.
- **Done when:** the rules are active, the export and test results are recorded with identifiers, and the evidence is submitted for independent review. BL-009 stays open until that review.

### D06 — Inventory, SBOM and licence policy (merges with B01)

- **Creates:** `supply-chain/policy.yaml`, `supply-chain/exceptions.yaml`, `tools/delivery/supply_chain.py` (`sbom`, `licences`, `diff`, `files`), CI job `supply-chain`, `tests/gates/supply_chain/` (a local package index of synthetic packages with chosen licence metadata), a pull request template asking for the origin of any copied or generated third-party content.
- **Interfaces:** `sbom --env .venv --out sbom.spdx.json` runs Trivy over the installed environment and merges lockfile hashes into exact coordinates (ecosystem, name, version, digest, package URL; `unresolved` when a version cannot be resolved). `licences <sbom>` returns `pass`, `fail(reasons)` or `incomplete(reasons)`: unknown or missing licence fails; a denied category fails; a reciprocal licence passes only with a review record giving the integration (`imported`, `separate_program`, `network_service`) and distribution decision; an `OR` expression passes only when the chosen allowed alternative is recorded; every direct dependency needs a review record for its exact version; an exception must match component and version and be unexpired. `diff <old> <new>` lists licence changes, new and removed direct dependencies; a licence change fails until its record is updated. `files` checks that every source file carries an `SPDX-License-Identifier` line, and that any file with another identifier, anything under `third_party/` and every binary asset (including the existing images under `docs/assets/`) has a `copied_source` or `asset` record with origin, revision and licence.
- **Depends on:** D04, B01.
- **Tests:** D06-P1 B01's real lockfile passes, and the SBOM lists every direct and transitive package with version, digest and licence. D06-N1 a fixture under `GPL-3.0-only` fails. D06-N2 a fixture without licence metadata fails as unknown. D06-N3 an `LGPL-3.0-or-later` fixture fails without a review record and passes with one. D06-N4 `MIT AND GPL-3.0-only` fails; `MIT OR GPL-3.0-only` passes only with the recorded MIT choice. D06-N5 a direct dependency upgraded without updating its record fails. D06-N6 an upgrade whose licence changed fails (LIC-08). D06-N7 an expired exception fails. D06-N8 an altered lockfile hash makes `uv sync --frozen` fail. D06-N9 two fixtures with the same name and different versions stay two entries (PM-V04-02). D06-N10 Trivy unavailable fails the job. D06-N11 a source file with a different licence header and no record fails `files`. D06-N12 a new image under `docs/assets/` without a record fails `files`.
- **Done when:** all tests pass and `supply-chain` is added to the required checks through a reviewed settings change.
- **As built (2026-12-26, unreviewed):** `supply_chain.py` has the four commands and keeps `inventory` from B01, which applies the same rules without Trivy, so `tools/check` can run it. The rules are in `licence_policy.py`, `package_lock.py`, `sbom.py` and `source_files.py` next to it. The SBOM is a new SPDX document with the packages and licences that Trivy lists and the digests and dependency tree of `uv.lock`; it holds no local path. Decisions that the plan left open: a reciprocal licence needs a record that a named person verified, for the exact version and use; MPL-2.0 and PSF-2.0 may wait for that review in a development tool, as in B01; an `OR` needs a recorded choice even if every alternative is allowed; an expired exception fails even if nothing uses it. The PM-REV-030 rule on assets and other package ecosystems is in `files`, with the gate as `ui_gate` in `policy.yaml`. The records that PM-REV-029 asks for exist with use `test_tool`. The synthetic packages are built at run time by `tests/gates/packages.py` instead of being stored in `tests/gates/supply_chain/`. Trivy and uv for the CI job are in `supply-chain-tools.lock`, apart from `tools.lock`, so that the secret scan does not depend on them. Not done yet: no release of Trivy or uv is chosen, so the installer refuses them, the job `supply-chain` fails, and assumption 3 about Trivy is not verified; the tests use a stand-in for Trivy, and the one with the real Trivy is skipped. No licence is verified by a person, and the origin of the two logo files is to be confirmed. The job is not a required check yet (D05).

### D07 — Vulnerability scanning and coverage gate (merges with B01)

- **Creates:** `supply_chain.py vulns` and `coverage`, `supply-chain/coverage.yaml`, CI job `vulnerabilities`, seeded fixture projects in `tests/gates/vulns/` that are never installed into the product environment.
- **Interfaces:** `vulns <sbom>` reports advisory identifier, exact component coordinates, fixed version and severity, and the advisory database timestamp; a missing database or one older than 24 hours (placeholder until RM-09) gives `incomplete`. Placeholder rule until RM-09 sets deadlines: a high or critical finding with a fixed version available fails; other findings are recorded for RM-09. `coverage <repo>` gives `incomplete` when the repository contains a manifest or build type not listed as supported (first list: `pyproject.toml` with `uv.lock`, and the runner image definition; detected unsupported types include `package.json`, `go.mod`, `Cargo.toml`, `pom.xml`, `Gemfile`, `composer.json`, project files for .NET, other container definitions and `*.tf`).
- **Depends on:** D06.
- **Tests:** D07-P1 the clean lockfile passes and the database timestamp is recorded. D07-N1 the seeded vulnerable direct and transitive fixtures are found with exact coordinates; if an expected advisory is missing, qualification fails (PM-V08-06). D07-N2 a database older than the limit gives `incomplete` and fails the job (PM-V08-02). D07-N3 adding a `package.json` gives a coverage gap and fails the job. D07-N4 an unresolved version is reported as unknown, never as unaffected.
- **Done when:** all tests pass and `vulnerabilities` is required.

### D08 — Code quality and test gates (merges with B01)

- **Creates:** ruff (including its security rule set) and mypy configuration in `pyproject.toml`; CI jobs `quality` (lint, format check, type check of `src/`) and `tests` (unit tests; integration tests against a PostgreSQL service container pinned by digest; Podman tests where the hosted runner supports rootless Podman, to verify).
- **Interfaces:** test results are reported as passed, failed, skipped and not run; a skipped or not-run test that is marked required fails the job; tests that need a fresh virtual machine are reported as not run in CI and are run by D11 before a release; the K12 rule that lifecycle tests may not replace PostgreSQL, Git, the journal or the scanner with test doubles is applied to every test marked `integration`.
- **Depends on:** B01, D04.
- **Tests:** D08-P1 the B01 skeleton passes both jobs. D08-N1 a fixture using a shell with untrusted input, or a hard-coded password, fails the security lint. D08-N2 a type error fails `quality`. D08-N3 a failing unit test fails `tests`. D08-N4 a required integration test skipped because PostgreSQL is unavailable fails `tests`. D08-N5 the summary shows passed, failed, skipped and not-run counts separately.
- **Done when:** all tests pass and both jobs are required.

### D09 — Runner image and model checkpoint gate

- **Creates:** `supply_chain.py image <ref>`; review records for the runner base image and any model checkpoint used for wiring; model record check used by B08; CI builds the runner image definition (never pushed) and scans it.
- **Interfaces:** the base image is referenced by digest only; the image SBOM is merged into the inventory as `use: image`, `distribution: not_distributed`; package licences inside the image are listed in the base image's review record and become blocking at the distribution gate. Model record fields: checkpoint digest, base model, tokenizer, adapters, terms reference, permitted use, redistribution (`not_distributed`), reviewer. A catalogue entry without a matching record does not load.
- **Depends on:** B06, B08, D06, D07.
- **Tests:** D09-P1 the runner image passes and its SBOM lists the operating system packages. D09-N1 a base image referenced by tag fails. D09-N2 a seeded vulnerable package in a fixture image is found (PM-V08-06 image portion). D09-N3 a base image digest without a review record fails. D09-N4 a checkpoint digest without a model record prevents the inference service from starting (extends B08-N2). D09-N5 a model record whose terms do not permit the recorded use is refused.
- **Done when:** all tests pass; image and model records are in the inventory.

### D10 — Product publication policy

- **Creates:** `config/publication-policy.yaml`, `contracts/config/publication-policy.v1.json`, `src/praxismesh/broker/publication_policy.py`, a `praxis doctor` check on the policy file's ownership.
- **Interfaces:** `check_publication(candidate, destination_id) -> PublicationCheck(result, codes, scanned_commits, rule_digest, scanner_version, digest)`, result `allowed` or `denied`, codes `secret_in_range`, `sensitive_path`, `ref_unclassified`, `ref_protected`, `label_above_destination`, `unknown_destination`, `scanner_unavailable`, `range_unresolved`. Destination fields: `id`, `kind` (`simulated`; `git_host` refuses to load until the real publication gate), `visibility` (`private` or `public`), `max_classification`, `writable_refs` (default `praxis/*`), `protected_refs`; unknown keys are rejected. A public destination accepts only an explicit Public label. The scan covers every commit from the task's pinned base to the candidate.
- **Depends on:** B11, G05, G06, K01.
- **Tests:** D10-P1 a clean candidate to the simulated destination is allowed and its digest stored. D10-N1 a candidate range where one commit adds and a later commit removes a synthetic secret is denied `secret_in_range` (PM-V09-04). D10-N2 target refs `main`, `release/1` and any ref outside `writable_refs` are denied. D10-N3 a Confidential candidate to a destination limited to Internal is denied; a candidate with unknown label to a public destination is denied. D10-N4 a missing scanner or one with the wrong digest gives `scanner_unavailable` and denial. D10-N5 a `git_host` destination prevents loading. D10-N6 a candidate adding a state file or private key is denied. D10-N7 the policy file writable by `praxis` fails `praxis doctor`. D10-N8 with W05: a policy change after approval changes the digest and `operation_dispatch` sends nothing.
- **Done when:** all tests pass on real Git with the pinned scanner.

### D11 — Release check, signed tag and installation provenance

- **Creates:** `tools/delivery/release_check.py`, `deploy/allowed_signers`, `contracts/install/install-manifest.v1.json`, changes to `deploy/install.sh` and `praxis doctor`, a release and installation procedure page under `docs/` (identifier assigned when written), a release record template under `docs/reviews/`.
- **Interfaces:** `release_check.py <commit>` on the owner's host confirms the commit is on main and its required checks succeeded (read through the host API with the owner's session; unreadable means not passed), repeats the full-history secret scan, supply-chain, vulnerability, quality and test checks, runs the host tests on a fresh virtual machine, and writes a release record: commit, SBOM digest, inventory revision, check run identifiers, self-merged pull requests, safeguard changes, test summary. The owner then creates a signed annotated tag `vMAJOR.MINOR.PATCH` with their SSH signing key. `install.sh --ref <tag>` verifies the tag against `deploy/allowed_signers`, refuses lightweight or unsigned tags, a tree that differs from the tag and a dirty tree, runs `uv sync --frozen`, builds and installs the wheel (never an editable install, never tests), and writes a root-owned `install-manifest.v1`: tag, commit, signer key fingerprint, lockfile, wheel, runner image, model and configuration digests, tool versions, time. Previous manifests are kept. `praxis doctor` compares installed files (from the wheel's file record), image, model and configuration digests with the manifest. Rollback installs the previous tag and uses the ADR 0014 I09 recovery path.
- **Depends on:** B02, B13, I09, I12, D06, D08, D09.
- **Tests:** D11-P1 installation from a signed tag on a fresh virtual machine matches the manifest and `praxis doctor` passes. D11-N1 an unsigned annotated tag, a lightweight tag and a tag signed by a key not in the allowed-signer file are refused. D11-N2 a working tree modified after checkout is refused. D11-N3 an altered installed module fails `praxis doctor` (PM-V04-05). D11-N4 configuration changed outside `praxis config` is reported as drift. D11-N5 the installed product contains no tests, fixtures, canary allowlist or fixture principal (PM-V09-01 test-data portion). D11-N6 upgrade to a newer tag then rollback to the previous one passes preflight; an installation killed midway leaves the previous version running (PM-V09-05). D11-N7 `release_check.py` for a commit whose required check failed, or whose check status cannot be read, reports not passed. D11-N8 a change to `deploy/allowed_signers` is flagged as a safeguard change in the release record.
- **Done when:** all tests pass on two fresh virtual machines; a first release record is drafted. A drafted record is not a release acceptance.

### D12 — Gate self-test suite and scheduled rescan

- **Creates:** `tools/delivery/selftest.py`, the matrix in `tests/gates/`, its use in `weekly.yml` and in `release_check.py`.
- **Interfaces:** each gate is run exactly as in CI or installation against fixture repositories built in temporary directories; every negative fixture must give `fail` or `incomplete`; a gate that passes a negative fixture fails the suite; results are pass, fail or not run.
- **Depends on:** D03 to D11.
- **Tests:** the suite covers D03-N1 to N6, D04-N1 and N2, D06-N1 to N7 and N11, D07-N1 to N3, D09-N1 to N3, D10-N1 to N6, and D11-N1 and N2 in a container. D12-N1 a copy of the suite in which one gate script is replaced by a script that always succeeds fails (shows the suite exercises the real gates, not test doubles).
- **Done when:** the suite passes in CI and weekly, and one run on the owner's host is recorded.

### D13 — Delivery evidence record

- **Creates:** an evidence record under `docs/reviews/`: repository settings export and D05 results, D02 history scan record, tool lock and review records revision, SBOM digest and licence report, vulnerability report with database timestamp and coverage gaps, D12 results, an install manifest sample, the first release record, self-merged changes and the waiting controls with their gates.
- **Depends on:** D01 to D12, B14.
- **Done when:** submitted for independent review. Submission does not close any finding or BL-009.

## 4. Finding dispositions

Every finding and the risk record stay open. Register status is unchanged, including PCI-12 (Design approved — verification open) and LIC-01 (Design addressed — verification open).

| Finding | Design treatment | Evidence that would close it |
| --- | --- | --- |
| SE-05 supply-chain trust and secure release process | Layered secret scanning; tools, actions, packages, images and models pinned by checksum, commit or digest; licence and vulnerability gates; protected main; owner-only signed release tags; verified installation with drift detection | D01 to D11 results, D05 settings export, D12 suite; independent review |
| PCI-06 repository disclosure and release integrity | PM-25 layers: hooks, host push protection, redacted CI range scan, product publication check; release integrity through signed tag and install manifest | D03, D04-N1, D05-N7, D10-N1, D11 results |
| PCI-12 development and production-grade refs and environments | Ref classification: main development-grade and protected, `v*` tags release-grade, signed and owner-only; product writes only classified `praxis/*` refs, unknown refs denied; one synthetic environment; synthetic fixtures allowlisted by fingerprint; no fixtures or test principals installed; promotion across environments waits | D05-N6, D10-N2, D01-N4, D11-N5; PM-26 promotion tests at the second-environment gate |
| SOC-05 change and release control | Pull requests with required checks on the head revision, owner approval of agent changes, recorded self-merges, release record per version | D05 results, D11 release record; independent review |
| ISO-04 secure engineering | Secure delivery, repository access by separate identities, environment separation and approved test data mapped to PM-C09 subcontrols; framework mapping continues under BL-008 | D05, D08, D11-N5; BL-008 mapping |
| LIC-01 licence policy, asset obligations and enforcement | PM-33 policy as `policy.yaml`; review records for dependencies, tools, images, models, assets and copied source; enforced in CI | D06 results; first complete review record set |
| LIC-02 exact release and distribution inventory | SBOM with exact coordinates and review records with use, integration and distribution | D06-P1, D09-P1, D13; distribution portion at the OD-13 gate |
| LIC-03 reciprocal-licence integration boundaries | A reciprocal licence passes only with a recorded integration and distribution decision (for example Git as a separate program; any LGPL library if one is chosen) | D06-N3; review record per reciprocal component |
| LIC-04 mixed-licence edition boundaries | Review records name the exact edition and artifact source; upstream binaries used instead of wrappers with different terms; tests run against the reviewed artifacts | D01 records; D06; D12 runs against installed reviewed tools |
| LIC-05 model and runtime licence independence | Separate model records (checkpoint, base model, tokenizer, adapters, terms) independent of the inference runtime's record; loader refuses unrecorded checkpoints | D09-N4, D09-N5; RM-10 checkpoint review |
| LIC-06 automated licence enforcement | CI licence gate denying unknown, unapproved and unreviewed reciprocal terms, with exception expiry | D06 results, D12; notice validation at the distribution gate |
| LIC-07 copied source and bundled asset provenance | SPDX header check; records for copied source and binary assets; pull request template asks for the origin of copied or generated third-party content | D06-N11, D06-N12; records for existing `docs/assets/` files |
| LIC-08 licence changes and exception lifecycle | Licence diff on every lockfile change; exception expiry; next review date per record | D06-N5 to D06-N7 |
| LIC-09 integration and packaging obligations | Integration and distribution fields per component; nothing distributed in the first version; Gitleaks used by the product as a separate program | D06 records; distribution review at the OD-13 gate |
| SW-07 reproducible dependency and test gates | Lockfile with hashes and frozen installation; lint, security lint, type, test, secret, licence and SBOM gates in CI; real PostgreSQL in integration tests | D06-N8, D08 results, D11-P1 |
| DO-02 infrastructure state and identity protection | No infrastructure-as-code or state in the first version; state, plan and key files blocked in the repository and in product publication; no secrets in CI; least-privilege automated identity; state protection waits | D01-N3, D10-N6, D04-N2, D05-N4; PM-C04-01 at the reference hosting gate |
| DO-03 bootstrap and repository pipeline enforcement | D01 to D05 before any program code; host capabilities verified and gaps recorded | D05 export and tests, D04 results; BL-009 independent review |
| DO-04 build provenance and immutable promotion | Build and install from a signed tag; install manifest and drift check; untrusted pull requests on hosted runners without secrets; attestations and promotion wait | D11, D04-N2; attestation at the OD-13 gate; promotion at the second-environment gate |
| TA-03 release and supply-chain gate verification | Negative self-test suite that runs the real gates; repository rule tests on the real repository | D12 results, D05 results |
| SR-08 compromised dependencies, models, plugins, CI or images (risk record) | Pins, checksums and digests; review records; CI least privilege; no secrets in pull request jobs; vulnerability and coverage gates | D01, D04, D06, D07, D09, D12 |

## 5. Owner decisions

OD-11 (protect the main branch and release tags, including against the owner's own direct pushes), OD-12 (a separate identity for automated contributors) and OD-13 (whether the first version is given to anyone else as an installable package) are added to [PM-49](../OWNER_DECISIONS.md). OD-01 already keeps cloud hosting out, OD-06 other users out and OD-08 covers the approval method used for product publication.

## 6. Scope challenge

Not in the first version, and why: a separate CI server or a self-hosted runner (the existing host's hosted runners suffice, and a self-hosted runner would run public pull request code on the owner's machine); build provenance attestations, keyless signing, in-toto or a higher SLSA build level (nothing is distributed; a signed tag and install manifest cover the owner's installation); a container registry or artifact repository (nothing is published); Dependency-Track or another SBOM service, ScanCode Toolkit or OSS Review Toolkit (PM-33 forbids a new licensing platform; one Python ecosystem and one image are covered by Trivy plus a short policy check); TruffleHog or a commercial secret scanner (reciprocal or paid terms, and live credential verification needs network the product does not have); Semgrep or CodeQL for PraxisMesh's own code (licence and edition review, little gain for one language over ruff's security rules); Renovate and the pre-commit framework (host update requests and plain hooks suffice); the REUSE tool (the header check covers the first version); infrastructure-as-code tooling, state backends and cloud budget alerts (no cloud, OD-01); a signing service or hardware key (one owner, one SSH key; stronger key custody is RM-09). None of these removes a control: each control they would serve is either met by the simpler mechanism or listed in section 2 as waiting for the gate that introduces the need.

## 7. Assumptions

1. The source repository stays public on its current host and the owner holds its administrator role.
2. Rule sets with a pull-request-only bypass, push protection, secret scanning, hosted runners, update requests and advisory alerts are available for this public repository at no cost; to verify in D05. Missing capabilities follow the ADR 0018 fallback and are recorded against BL-009.
3. Gitleaks supports range, directory and standard input scanning, path-only rules and rule-file extension; Trivy reads the uv lockfile or installed environment with licences, writes SPDX JSON and reports its database time; to verify in D01, D06 and D07.
4. The owner has, or creates, an SSH key for signing, and Git on the verified Ubuntu release verifies SSH-signed tags against an allowed-signer file; to verify in D11.
5. Until OD-11 is answered: no program code is merged into main; documentation work continues. Until OD-12 is answered: the owner reads and merges every agent-written change, recorded as a procedural control the host does not enforce. Until OD-13 is answered: only the owner installs PraxisMesh, from the source.
6. Placeholders (24-hour advisory database age, blocking of high and critical findings with an available fix) are replaced by the RM-09 vulnerability policy.
7. ADR 0012 and ADR 0014 to ADR 0017 hold, including the simulated publication target, the approval channel and the label scheme.
8. Named control owners are still pending (BL-007); roles above are proposed.

## Related documentation

- [Remediation plan](../REMEDIATION_PLAN.md)
- [Findings register](../FINDINGS_REGISTER.md)
- [Security risk register](../SECURITY_RISK_REGISTER.md)
- [Blocker register](../REMEDIATION_BLOCKERS.md)
- [Session continuity](../SESSION_CONTINUITY.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-07 design package; author-level, unreviewed |
| 0.2 | 2026-12-25 | Recorded how D01 was built and what is outstanding, and the owner approval of ADR 0012 under Builds on; plan unchanged |
| 0.3 | 2026-12-25 | Recorded how D02 was built and that the scan of the public repository is outstanding; plan unchanged |
| 0.4 | 2026-12-26 | Recorded how D03 was built and what is outstanding; plan unchanged |
| 0.5 | 2026-12-26 | Recorded how D04 was built and what is outstanding; plan unchanged |
| 0.6 | 2026-12-26 | Recorded the verified Gitleaks checksums and licence under D01 and corrected what D02 to D04 wait for; plan unchanged |
| 0.7 | 2026-12-26 | Recorded how D06 was built and what is outstanding; plan unchanged |
