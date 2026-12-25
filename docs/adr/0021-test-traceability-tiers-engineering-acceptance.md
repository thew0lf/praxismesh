# ADR 0021: Test traceability, test tiers and engineering acceptance for the first version

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0021 |
| Revision | 0.1 |
| Date | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; unreviewed; not approved |
| Package | [RM-11](../REMEDIATION_PLAN.md#rm-11--testing-maintenance-and-engineering-acceptance) |
| Design package | [PM-REV-029](../reviews/2026-12-25-rm11-design-package.md) (controls, build plan, finding dispositions) |
| Builds on | [ADR 0012](0012-minimal-single-host-topology.md) to [ADR 0020](0020-ai-qualification-independent-review.md) (all Proposed); [ADR 0008](0008-polyglot-verification.md) and [ADR 0010](0010-progressive-delivery.md) (approved direction); [PM-16](../TESTING.md), [PM-34](../SOFTWARE_ENGINEERING.md) and [PM-REV-015](../reviews/2026-12-20-testing-architecture.md) (owner-approved design) |

Status: Proposed

## Context and requirements

[PM-16](../TESTING.md) and the owner-approved [testing architecture review](../reviews/2026-12-20-testing-architecture.md) set the direction: native test frameworks, a small shared synthetic fixture corpus, stable test IDs linked to requirements and findings, deterministic pull request gates, real negative boundary tests, release qualification, regression reproductions, quarantine only with an owner and expiry, and independent acceptance. The earlier proposed decisions already fixed most of the machinery this record relies on and does not redesign:

- test ID convention `<task>-P<n>` / `<task>-N<n>` linked to PM-V verification IDs in every design package (PM-REV-021 to PM-REV-028);
- CI on the repository host's hosted runners with required checks on the exact head revision, no secrets in pull request jobs, protected main and owner-only signed release tags ([ADR 0018](0018-secure-delivery-supply-chain.md) D04, D05, D11);
- test result reporting as passed, failed, skipped and not run, a skipped required test failing the job, and lifecycle tests barred from replacing PostgreSQL, Git, the journal or the scanner with test doubles (ADR 0018 D08; [ADR 0017](0017-knowledge-integrity-data-lifecycle.md) K12; [ADR 0015](0015-governed-agent-execution-tool-model-access.md) G09);
- a gate self-test suite that runs the real gates against negative fixtures (ADR 0018 D12);
- a scripted model double in routine CI and opt-in live model runs on the owner's host (ADR 0015 G04, [ADR 0020](0020-ai-qualification-independent-review.md));
- configuration schema versions with `praxis config migrate` and contract snapshot tests ([ADR 0016](0016-task-state-approval-effect-reconciliation.md) W07); ordered checked migrations ([ADR 0014](0014-identity-scope-ownership-isolation.md) I09); upgrade with forward recovery and rollback ([ADR 0019](0019-operational-security-backup-recovery.md) O09, ADR 0018 D11).

What is still missing, and what this record decides: how test IDs, their PM-V links and their findings are held in a form a machine can check; which tests run where and when (test tiers); how a "fresh virtual machine", which every earlier package names, is actually produced; how test databases and fixtures are isolated and versioned; how flaky tests are handled without hiding a mandatory control; how a defect fix proves its regression test; what a pull request must record; which version combinations are supported and how compatibility is tested; how results are bound to a revision for release; and how a finding can be closed.

**Operating mode:** Solo, one owner, one Ubuntu host, synthetic data only ([PM-45 scope and activation contract](../CONTROL_IMPLEMENTATION_DESIGN.md#scope-and-activation-contract)); one public source repository; no qualified independent reviewer recorded ([BL-002](../REMEDIATION_BLOCKERS.md), [OD-18](../OWNER_DECISIONS.md)).

**Findings treated:** SW-09, SW-10, SW-11, TA-01, TA-06, TA-07, TA-08.

**Requirements this decision must meet:**

1. Every test has one stable ID, a tier and its PM-V and finding links; every planned test of a finished build task exists; every test that verifies a control portion is mandatory; the planned test lists in the design packages and the machine-readable plan agree (TA-01, PM-C11-02).
2. Fast deterministic checks on every pull request; real boundary, host and fresh-machine tests on the exact release revision, and on pull requests wherever the hosted runner can run them; live model runs only opt-in on the owner's host (TA-07, PM-16).
3. Fixtures are synthetic, versioned, owned and checked for secrets and personal data; test databases are isolated and start empty; no state leaks between tests or runs (TA-06, SW-09).
4. A mandatory test can never be quarantined, retried until green, skipped or replaced by a mock; quarantine of other tests needs an owner, a reason and an expiry (TA-07, PM-C11-04).
5. A defect fix carries a regression test that is shown to fail on the code before the fix and pass after it, or a recorded reason why that cannot be shown (SW-09, TA-08, PM-C11-05).
6. Every change records its linked task, requirement or finding, its tests, its security and licence impact and its documentation; large changes need a reason; no one approves their own protected action (SW-11).
7. Supported version combinations are written down, checked at installation and by `praxis doctor`, and upgrade from the previous release is tested with representative synthetic data; nothing outside the record is claimed (SW-10).
8. Results count only for the exact revision, environment and fixture set they ran on; pass, fail, skip, not run, quarantined and flaky stay distinct; a missing result is not a pass (PM-C11-04, PM-C09-06).
9. A finding can be closed only with linked passing evidence and a review record from someone other than the author, with recorded independence; author-level evidence is submitted and waits (TA-08, PM-C01-06, PM-C11-03).
10. No new service, test management platform, paid dependency or second CI system.

## Security, privacy, compliance and licensing impact

Applicable first-version subcontrols, their PM-V verification IDs and the controls that wait are listed in [PM-REV-029 section 2](../reviews/2026-12-25-rm11-design-package.md#2-controls-that-apply-to-this-decision). In summary this decision supplies the test-governance portions of PM-C11-01, PM-C11-02, PM-C11-03, PM-C11-04, PM-C11-05, PM-C09-01, PM-C09-02, PM-C09-05, PM-C09-06, PM-C09-07, PM-C04-02, PM-C04-05, PM-C10-05, PM-C01-06, PM-C05-05 and PM-C02-03. Independent review and its assignment-time qualification (PM-C11-03, PM-C01-06), independent adversarial, penetration and segmentation testing (PM-C11-01), the assessment calendar (PM-C11-06), integrity anchors for test evidence (PM-C10-04) and cross-repository contract tests wait for named gates. Framework links per subcontrol are in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and are not repeated. No PCI DSS, SOC 2 or ISO/IEC 27001 applicability or compliance is claimed.

**Trust boundaries this decision relies on or adds:**

| Boundary | Enforced by | What crosses it |
| --- | --- | --- |
| Pull request code to secrets and the owner's host | Hosted runners with no secrets and read-only token (D04); the host tier on the owner's computer runs only inside a throwaway virtual machine (T06) | Test results and job logs, redacted |
| Test harness to the product installation | The test database harness starts its own temporary PostgreSQL cluster in a temporary directory and refuses any other socket; virtual machines never use the owner's PraxisMesh accounts or data (T02, T06) | Nothing |
| Test fixtures to the repository | Fixture manifest with digests and synthetic labels; Gitleaks rules from D01 and the K02 detectors run over every fixture (T02) | Synthetic data and labelled canaries only |
| Test governance files to the automated contributor | Plan, quarantine, fixture manifest and supported combination files are code-owner paths needing the owner's approval (D05) | Proposed changes, merged only with owner approval |
| Pull request text to CI scripts | PR body read from the event file as data by a Python script; never interpolated into a shell command (D04 workflow policy, T04) | Parsed fields only |
| Author-level evidence to finding closure | Closure check requires an independent review record (T09) | Evidence submitted; closure only after review |

**Residual risks:**

- A plan entry can be written for a test that asserts too little. The plan proves that a test exists and is linked, not that it is meaningful; owner review of each change, the regression proof, the gate self-test pattern (a gate that passes a negative fixture fails) and independent review are the treatment.
- Shuffled order and weekly repeats find many but not all order-dependent and timing-dependent tests.
- The first release cannot show upgrade compatibility, because no earlier release exists; SW-10 stays open at least until the second release.
- Until OD-18 is answered, all review is by the owner, who is also the requester; independent review is a waiting control, never a pass.
- Hosted runner images change outside the project's control; a result from an environment whose fingerprint differs from the supported record counts as not run.

**Licensing:** pytest and its built-in JUnit XML output, and the Python standard library TOML reader, are the only test-runtime pieces relied on; coverage.py is added as a development dependency for reporting only. QEMU, `cloud-image-utils` and an Ubuntu cloud image are test tools used on the owner's host, never distributed. All are recorded through D06 review records with use `test_tool` and distribution `not_distributed`; their versions and licences are *to verify* and none is asserted here.

## Alternatives and qualification

Scored qualitatively against the [PM-14](../TECHNOLOGIES.md) selection criteria. No measurement exists; performance entries are *to measure*.

### Traceability mechanism

| Criterion (PM-14 weight) | **A1 Native pytest markers, a TOML test plan in the repository and a small standard-library checker in the existing CI (recommended)** | A2 Requirements traceability tool in the repository (for example Doorstop, Sphinx-needs or OpenFastTrace) | A3 Test management server (for example Kiwi TCMS or TestLink) | A4 Hand-maintained matrix in the documentation only |
| --- | --- | --- | --- | --- |
| Suitability (25%) | Checks exactly what TA-01 asks: ID, tier, PM-V and finding links, existence, docs agreement, results per revision | Good requirement modelling; must still be bound to pytest results and PM-V IDs by project code | Strong manual test management; weak binding to commits and CI results without integration work | Readable, but drifts and cannot fail a build |
| Security and reliability (20%) | Runs in the existing CI with no secrets; plan changes are owner-approved code-owner paths | Same, plus one more parser and file format | A new network service with accounts, backups and patching on a one-owner host; or a hosted service receiving project data | No enforcement |
| Licensing (20%) | Nothing new | One more dependency tree to review (licences to verify; some candidates are reciprocal) | Server licence and plugins to review (to verify) | Not applicable |
| Maintainability (15%) | A few hundred lines owned by the project | Tool upgrades and its own markup | Service operation and data migration | Manual effort grows with every test |
| Performance (10%) | Collection-only pass, seconds (to measure) | Similar (to measure) | Network round trips (to measure) | Not applicable |
| Portability (5%) | Any machine with Python | Python or Java runtime (to verify) | Server stack (to verify) | Any |
| Operating cost (5%) | None | None | Host resources or subscription (to verify) | Owner time |

### Fresh machine for host-tier tests

| Option | Fit | Decision |
| --- | --- | --- |
| **H1 QEMU with KVM on the owner's host, booting a pinned Ubuntu cloud image through a throwaway overlay disk and a cloud-init seed, driven by one script; plus the hosted CI runner, itself a fresh virtual machine per job, when its capability probe matches the supported record (recommended)** | Uses packages already in the Ubuntu archive, no daemon, exact supported release for release checks; pull requests get early host results at no cost where the runner supports them | Adopt |
| H2 libvirt with `virt-install` | Established, but adds a system daemon and its network and storage configuration to the owner's host | Revisit if several VM shapes are needed |
| H3 Multipass or LXD virtual machines | Convenient, but delivered as snaps with their own daemon and update channel (to verify) | Reject for the first version |
| H4 Hosted CI runner only | No owner effort, but runner images change outside project control, cannot be pinned to the supported release with certainty and are unavailable offline | Use as the early pull request signal only |
| H5 Containers only (for example Testcontainers) | Cannot test systemd units, accounts, nftables, rootless Podman under a separate account or installation | Reject for the host tier |

### Test database isolation

| Option | Fit | Decision |
| --- | --- | --- |
| **D1 Temporary PostgreSQL cluster started by the harness with `initdb` and `pg_ctl` in a temporary directory, Unix socket only, roles from the real B03 bootstrap, migrations applied once to a template database, a fresh database cloned from the template per test module; the same harness locally and in CI (recommended)** | Real roles, row-level security, triggers, commits and concurrency; cannot touch the product cluster; one setup path everywhere | Adopt |
| D2 Shared database with each test rolled back in a transaction | Fast, but hides commit-time behaviour (deferred constraints, triggers, transaction-local row-security context, concurrent sessions) that RM-03 and RM-05 tests must see | Reject |
| D3 CI service container (current D08 text) | Works in CI only; a different path on the owner's host | Replaced by D1 |
| D4 Testcontainers | Needs a Docker-compatible API socket for the owner's account and one more dependency | Reject |

### Flaky test handling

| Option | Fit | Decision |
| --- | --- | --- |
| **F1 No automatic retries; seeded shuffled order on every run; weekly repeat with three seeds; quarantine file with owner, reason, issue and expiry, rejected for any mandatory test; a mandatory test with mixed outcomes on one revision counts as failed (recommended)** | Keeps mandatory controls blocking; makes flakiness visible; small | Adopt |
| F2 Automatic reruns until a pass | Hides real intermittent defects, including race conditions in authorization and state code | Reject |
| F3 No quarantine at all | A flaky non-control test blocks all work, which in practice leads to deleted or weakened tests | Reject |

### Regression proof

| Option | Fit | Decision |
| --- | --- | --- |
| **R1 CI copies the new regression tests onto the merge base and requires an assertion failure there, then a pass on the head; a recorded exception when reproduction is infeasible (recommended)** | Mechanical evidence for every fix; no history convention | Adopt |
| R2 Reviewer judgement only | Unverifiable | Reject |
| R3 Two-commit convention (failing test first, fix second) with CI on each commit | Established, but depends on history discipline and per-commit CI runs | Reject for the first version |

## Decision and consequences

**Recommended:** A1 with H1, D1, F1 and R1.

**Test plan and IDs (A1)**

- `tests/trace/plan.toml` lists tasks (`id`, `package`, `state`: `planned`, `in_progress`, `done`) and tests (`id`, `task`, `kind`: `positive`, `negative`, `regression`, `matrix`; `tier`; `verifies`: PM-V IDs and PM-VTOP IDs; `findings`; `mandatory`; `environment`). It is the machine form of the planned test lists in the design packages, which stay the human source; a checker compares the two.
- Every test function carries `@pytest.mark.tid("<id>")` and one tier marker. A parametrized matrix test (G09, K12, W08) has one ID and reports each cell by its parameter ID.
- `tools/trace/trace.py check` fails on: a test without exactly one ID or tier; a duplicate ID; an ID not in the plan; a planned test of a `done` task that is not collected; an unknown PM-V, PM-VTOP or finding ID; a test with a PM-V link or a security negative case not marked mandatory; a mandatory PM-V portion of a `done` task without at least one negative test (`incomplete`, PM-V11-02); a test ID in a design package missing from the plan or the reverse.
- Regression test IDs are `R<issue number>-<n>`, linked to the defect issue on the repository host.

**Tiers (F1, H1)**

| Tier | Contents | Where and when | Blocking |
| --- | --- | --- | --- |
| `pr` | Unit, contract, integration on real PostgreSQL and Git (D1 harness), trace, fixture and PR record checks, D12 gate self-tests that need no virtual machine | Hosted CI, every pull request and push to main | Required checks |
| `boundary` | G09 matrix and corpus, K12 lifecycle matrix, W08 fault matrix on real Podman | Hosted CI where rootless Podman works (to verify), otherwise in the host tier | Required where it runs; always at release |
| `host` | Tests needing a fresh machine with administrator setup: installation, accounts, systemd, nftables, backup and restore, upgrade | Hosted runner when its probe matches the supported record; the owner's QEMU virtual machine before every release | Release; `not_run` on a pull request is reported, never passed |
| `live` | Live model runs (RM-10 Q tasks) | Owner's host, opt-in | Release qualification as defined in ADR 0020 |
| `perf` | B14 measurements | Owner's host | Reports only |
| `release` | All of the above on the exact release revision | `release_check.py` (D11) | Release |

**Fixtures and environment (D1)**

- `tests/fixtures/MANIFEST.toml` registers every fixture set in `tests/fixtures/`, `tests/gates/fixtures/` and `qualification/` with owner role, version, digest, purpose, users, provenance and licence, `synthetic = true`, and whether it contains labelled canaries. Existing fixture locations are kept; the manifest points to them.
- Product code reads time and randomness through ports; tests use a fixed clock and seeded identifiers. A session-end check fails when containers, temporary clusters, temporary directories or test accounts remain.
- Run metadata binds each result file to commit, tree digest, tier, seed, runner kind and an environment fingerprint (operating system release, kernel, PostgreSQL, Podman, Python, lockfile, tools lock, runner image, fixture manifest, plan and supported-combination digests).

**Change record and regression (R1)**

- The pull request template (one template, extending D06's) records linked IDs, tests added or changed, regression evidence or exception, security and licence impact, documentation changed and a reason for a large change. `pr_check.py` reads the event file as data and fails on a missing link, a code change without tests or a recorded reason, unknown test IDs, or more than 400 changed lines (placeholder; lockfile, fixtures, generated files and documentation excluded) without a reason.
- `regression-proof` runs each newly added `regression` test against the merge base and requires an assertion failure, not a collection or import error; then requires a pass on the head. An exception (for example a race or a host-only defect) waives only the before-run, must give a reason and is listed in the release record.

**Compatibility (SW-10)**

- `deploy/supported.toml` records the one supported combination of the first version (Ubuntu release from OD-03, architecture, kernel minimum, PostgreSQL major, Podman minimum, Python, nftables and restic versions, inference runtime build from the RM-10 profile) and the supported schema, configuration, API and export manifest versions, plus `upgrade_from` (the previous release only).
- Installation refuses an unsupported combination; `praxis doctor` reports it and raises an alert; `praxis upgrade` and the release check refuse it. Admission is not closed for an unsupported version alone; safeguard checks keep their own behaviour (ADR 0019 O01).
- `praxis doctor --report` writes a redacted diagnostic bundle (versions, check results, recent error codes; no content).
- The upgrade suite installs each `upgrade_from` tag in a fresh machine, loads a deterministic synthetic dataset generated by that release's own generator, upgrades to the candidate, and checks counts, identifiers, digests, isolation, audit chain, configuration migration and export compatibility.

**Evidence and closure**

- `trace.py bundle <commit>` merges all result files for one commit into a trace report per test ID, per PM-V portion and per finding, listing quarantines, regression exceptions, flaky and not-run tests with reasons. `release_check.py` fails on any failed, missing or not-run mandatory test in the release tiers, any result bound to another commit or another fixture, plan or lockfile digest, any trace error or any expired quarantine.
- `tools/trace/findings.py` (docs job) fails when a finding's register status claims closure or verification without a closure record that cites the evidence bundle, passing mandatory tests, a reviewer other than the author with recorded competence and independence, and the owner's disposition; an author-only record cannot close a finding. It also fails when a finding lacks exactly one disposition row in its primary package.

**Consequences**

- Every pull request carries machine-checked links from change to task, tests, controls and findings. Release evidence is one bundle bound to one commit.
- The owner runs the host tier in a local virtual machine before each release (duration *to measure*; unattended) and answers OD-18.
- The first version supports exactly one combination; anything else is reported as unsupported, not claimed.
- Not dependencies of the first version: a test management server, a requirements tool, a test-order or rerun plugin, Testcontainers, libvirt, Multipass or LXD, a mutation testing tool, a coverage percentage gate, browser test tools (RM-12) and load testing tools beyond B14. Each returns only with the evidence below.
- No applicable control is waived. Independent review and closure, independent adversarial testing, the assessment calendar and evidence integrity anchors wait for the gates in PM-REV-029 section 2 and block those gates until verified.
- Earlier build tasks B01, B02, B03, D04, D05, D06, D08, D11, D12, G09, K12, I11, I12, O02, O09, W07 and Q02 to Q04 gain the details listed in PM-REV-029 section 3.

**What would change the recommendation**

| Evidence | Change |
| --- | --- |
| A second language with its own tests (for example TypeScript for a UI under RM-12) | Same plan file; a marker or naming convention per language and a collector per test runner; A2 reconsidered only if the plan exceeds about 2,000 tests |
| The hosted runner cannot run rootless Podman, systemd or nftables tests (T06) | Boundary and host tiers run only in the owner's virtual machine; pull requests report them as not run; release rules unchanged |
| The owner's host has no hardware virtualization | QEMU without KVM if the measured run time is acceptable; otherwise the release host tier runs on the hosted runner on the exact release commit, with its environment fingerprint required to match the supported record |
| Cloning a template database per module is too slow (to measure) | One database per test session with explicit table truncation between modules, keeping D1's temporary cluster |
| Regression proofs often fail for reasons other than the defect | Review the exception rule; R3 considered |
| Team mode, or a qualified independent reviewer is named (OD-18) | Reviewer assignment records with competence and independence (PM-C11-03), review of each closure and release |
| Multiple repositories per project are enabled (PM-R25/PM-R26) | Cross-repository contract and partial-failure tests added as a tier |
| A second supported combination is needed (host change, ARM, hosting profile under ADR 0013) | A second row in the supported record with its own host-tier runs; no row without runs |

## Implementation and verification

Build tasks T01 to T10, their interfaces, dependencies, positive and negative tests and done conditions are in [PM-REV-029 section 3](../reviews/2026-12-25-rm11-design-package.md#3-build-plan), interleaved with the RM-02 to RM-10 tasks. Acceptance evidence maps to the PM-V portions in section 2. No task has run; no test result or measurement exists.

Before approval: owner answer to OD-18, or acceptance of its working assumption, in [PM-49](../OWNER_DECISIONS.md); approval of ADR 0012 and ADR 0018 or equivalent decisions; independent review of this record; and the RM-08 gates for affected ADR approval recorded in [PM-46](../REMEDIATION_BLOCKERS.md) (BL-004 to BL-008). Build tasks may start only after the RM-07 repository bootstrap safeguards (D01 to D05) are in place for executable code.

## Related documentation

- [Testing](../TESTING.md)
- [Software engineering](../SOFTWARE_ENGINEERING.md)
- [Testing architecture review](../reviews/2026-12-20-testing-architecture.md)
- [Control implementation design](../CONTROL_IMPLEMENTATION_DESIGN.md)
- [ADR 0018](0018-secure-delivery-supply-chain.md), [ADR 0019](0019-operational-security-backup-recovery.md), [ADR 0020](0020-ai-qualification-independent-review.md)
- [Owner decisions](../OWNER_DECISIONS.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-11 test traceability, tiers and engineering acceptance decision; unreviewed |
