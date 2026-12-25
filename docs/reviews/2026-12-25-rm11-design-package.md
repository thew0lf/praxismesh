# RM-11 Design Package: Testing, Maintenance and Engineering Acceptance

| Document control | Value |
| --- | --- |
| Identifier | PM-REV-029 |
| Revision | 0.2 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; author-level; unreviewed; no acceptance, approval, selection or test result claimed |
| Package | [RM-11](../REMEDIATION_PLAN.md#rm-11--testing-maintenance-and-engineering-acceptance) |
| Decision | [ADR 0021](../adr/0021-test-traceability-tiers-engineering-acceptance.md) (Proposed) |
| Builds on | [PM-REV-021](2026-12-25-rm02-design-package.md) to [PM-REV-028](2026-12-25-rm10-design-package.md) with [ADR 0012](../adr/0012-minimal-single-host-topology.md) to [ADR 0020](../adr/0020-ai-qualification-independent-review.md) (PM-REV-021, ADR 0012 and ADR 0013 approved by the owner on 2026-12-25; the others proposed, unreviewed); [PM-16](../TESTING.md), [PM-34](../SOFTWARE_ENGINEERING.md), [PM-REV-011](2026-12-20-senior-software-engineering.md) and [PM-REV-015](2026-12-20-testing-architecture.md) (owner-approved design) |

## Purpose and scope

Give the owner what is needed to approve the RM-11 decision and give a developer what is needed to start building: the applicable controls, an ordered build plan and a disposition for each of the seven RM-11 findings (SW-09, SW-10, SW-11, TA-01, TA-06, TA-07, TA-08). Scope is how tests are identified, linked and checked; which tests run where and when; how fixtures and test environments are isolated and repeated; how flaky tests and regressions are handled; what each change records; which version combinations are supported and how upgrades are tested; how results are bound to a revision for release; and how a finding can be closed. It builds on PM-16, PM-34, the testing architecture review and [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and does not restate them. CI, required checks, result classes, gate self-tests, the scripted model, configuration migration, migrations, upgrade and rollback designed in earlier packages are reused, not redesigned.

## 1. Recommendation

Keep test governance inside the tools already chosen: pytest, the repository host's CI and a few short standard-library scripts. Give every test one ID and one tier marker; hold the plan of tests, their PM-V and finding links and whether they are mandatory in one TOML file that a checker compares with the code and with the design packages. Run deterministic unit, contract and real-database integration tests on every pull request; run boundary, host and upgrade tests in a throwaway virtual machine made from a pinned Ubuntu cloud image with QEMU on the owner's computer before each release, and on pull requests too wherever the hosted runner can run them. Start a temporary PostgreSQL cluster per test session and a fresh database per test module, the same way locally and in CI. Shuffle test order with a recorded seed, never retry automatically, and allow quarantine only for non-mandatory tests, with an owner and an expiry. Prove each defect fix by running its new regression test against the code before the fix. Write down the one supported version combination and test upgrades from the previous release with a generated synthetic dataset. Bind all results to one commit in a trace report that the release check reads, and refuse any finding closure that lacks an independent review record. No test management system, requirements tool, rerun plugin, container test library or VM manager daemon. Reasons and the comparison are in ADR 0021.

## 2. Controls that apply to this decision

Only first-version needs are listed. "Portion" means the part of the PM-V case that the first version can exercise; the rest waits for the gate in the next table. All verification cases are planned and unexecuted. Framework links per subcontrol are in PM-45 and are not repeated.

### Applicable to the first version

| Subcontrol | Verification | What the first version must show | Build task | Qualifying package |
| --- | --- | --- | --- | --- |
| PM-C11-02 Verification scope | PM-V11-02 (test plan portion) | A mandatory PM-V portion of a finished task without a negative test makes the trace check `incomplete`; a test ID planned in a design package but missing from the plan, or the reverse, fails | T01 | RM-11 (RM-10 for the qualification gates file) |
| PM-C11-04 Executed test fidelity | PM-V11-04 (test result portion) | Passed, failed, skipped, not run, quarantined-failed and flaky stay distinct; a result file from another commit, or whose fixture, plan or lockfile digest changed, is invalid; an environment that does not match the supported record gives not run, never passed | T03, T06, T08 | RM-11 / RM-10 |
| PM-C11-05 Correction and retest | PM-V11-05 (regression and closure portion) | A regression test that passes on the code before the fix fails the proof; a closure request with a failed retest or without a reviewer is refused | T04, T09 | RM-11 |
| PM-C11-03 Reviewer qualification | PM-V11-03 (closure binding portion) | A closure record whose reviewer is the author, or whose evidence bundle is for another commit, cannot close a finding; missing independence is flagged, not passed | T09 | RM-10 / RM-11 |
| PM-C11-01 Security assessment and validation (parent) | PM-V11-01 (enforcement test portion) | A mandatory test in the integration, boundary, lifecycle or host tier that replaces an enforcement module with a test double fails collection; a finding cannot close without linked passing evidence and a reviewer | T03, T09 | RM-11 / RM-04 |
| PM-C01-06 Independent assessment and correction tracking | PM-V01-06 (finding closure portion) | A synthetic author-only report cannot close a finding; it stays open until a qualified review and a passing retest are recorded | T09 | RM-08 / RM-11 |
| PM-C09-02 Secure change | PM-V09-02 (change record portion) | A code change without tests or a recorded reason, a change record without a linked task, requirement or finding, and a result bound to a changed revision each fail acceptance | T04, T08 | RM-07 / RM-11 |
| PM-C09-01 Secure SDLC and release governance (parent) | PM-V09-01 (fixture portion) | A fixture without the synthetic label, or with a detector hit outside a labelled canary fixture, fails the fixture check | T02 | RM-07 / RM-11 |
| PM-C09-05 Reproducible release and recovery | PM-V09-05 (upgrade compatibility portion) | Upgrade from the previous signed release with the generated dataset keeps counts, identifiers, digests, isolation and the audit chain; a previous-version configuration migrates; a newer export is refused | T05, T07 | RM-07 / RM-09 / RM-11 |
| PM-C09-06 Change-triggered security verification gate | PM-V09-06 (test result portion) | A missing, stale, not-run or failed mandatory result in the release tiers fails the release check | T08 | RM-07 / RM-11 |
| PM-C09-07 Secure development procedure and accountable roles | PM-V09-07 (test procedure portion) | Every result file records the plan digest and procedure revision; a result produced under a superseded plan is invalid for release | T08 | RM-07 / RM-11 |
| PM-C04-05 Configuration provenance | PM-V04-05 (compatibility portion) | An unsupported PostgreSQL major, Podman version or schema version is refused at installation and reported by `praxis doctor` | T05 | RM-07 / RM-11 |
| PM-C04-02 Inventory | PM-V04-02 (test tool portion) | QEMU, the cloud image, pytest and coverage.py appear in the inventory with exact coordinates; an image file whose digest differs from the lock stops the run | T06 | RM-07 / RM-11 |
| PM-C10-05 Evidence access and lifecycle | PM-V10-05 (test evidence portion) | Result files, trace reports and the diagnostic bundle contain no synthetic secret value and no file content; a canary in a test log appears only redacted | T05, T08 | RM-08 / RM-11 |
| PM-C05-05 Elevation and segregation of duties | PM-V05-05 (test governance portion) | A change from the automated contributor identity to the plan, quarantine, fixture manifest or supported record cannot merge without the owner's approval | T01, T03 (with D05) | RM-07 / RM-11 |
| PM-C02-03 Targeted risk-derived cadence | PM-V02-03 (test cadence portion) | The weekly repeat run and quarantine expiry review have an interval and basis; a missed weekly run is flagged and kept | T03 (with O02) | RM-09 / RM-11 |

Topology intents completed with other packages: PM-VTOP-02 (repeatable installation from pinned inputs) through the T06 fresh machine with B02 and D11; PM-VTOP-07 (portable backup and restore) through the T07 export compatibility check with B13 and O05.

### Controls that wait, and their gate

Waiting never means waived; each blocks the named gate until verified.

| Control | Why it waits | Gate |
| --- | --- | --- |
| PM-C11-03 assignment-time qualification and independence records; PM-C01-06 independent assessment; closure of any finding | No qualified independent reviewer named (BL-002, BL-007; OD-18 working assumption) | Before any finding closure, release acceptance, real or client data, or Team mode |
| PM-C11-01 independent adversarial, penetration and segmentation testing | No qualified independent tester; authorized scope not set | Before affected release acceptance |
| PM-C11-06 assessment programme schedule and population | Formal assessment obligations and scope are open under BL-007 and BL-008 | Before the first protected release, or when an applicable obligation is confirmed |
| PM-C10-04 integrity anchors for test evidence bundles and release records | Evidence integrity design is RM-08 and RM-09 | Before protected publication (same gate as RM-07) |
| Cross-repository contract and partial-failure tests (PM-R25, PM-R26) | One repository per project in the first version | Multi-repository enablement |
| A second supported combination (other Ubuntu release, architecture or hosting profile) | One host (OD-03) | Host change or reference hosting gate (ADR 0013) |
| PM-47 TAS-03 normalized scanner findings for the technologies of projects PraxisMesh works on | Target-project scanning (TAS-02) is not decided; PraxisMesh's own scanners are covered by D07, D12 and O08 | Adoption of TAS-02 adapters |
| Browser and component tests (PM-16 TypeScript and Playwright rows) | No user interface in the first version | RM-12 UI gate |
| Load testing beyond B14 | One task at a time (OD-04 working assumption) | Scale-out decision under PM-C17-04 |
| Upgrade compatibility evidence | No earlier release exists | Second release |
| Requirement-level framework mapping of these controls | Source and mapping work under BL-004 to BL-008 | Before affected ADR approval |

## 3. Build plan

Same repository layout and test conventions as PM-REV-021 section 3, plus `tests/trace/` (plan, run metadata schema, enforcement module list), `tests/support/` (harnesses), `tests/fixtures/MANIFEST.toml`, `tests/quarantine.toml`, `tools/trace/` (standard-library checkers), `tests/host/` (fresh machine runner) and `deploy/supported.toml`. Test IDs for these tasks are `T<task>-P<n>` (positive) and `T<task>-N<n>` (negative). Checkers are tested by running them against synthetic fixture repositories and plans built in temporary directories. No task has been started.

### Combined order with RM-02 to RM-10

D01 → D02 → D03 → D04 → D05 → B01 + D06 + D07 + D08 → **T01 → T03 → T04 → T09 → T06** → B02 → B03 + **T02** → I01 → I02 → I09 → I03 → B04 + I04 → I05 → W01 → W02 → K01 → B05 → W03 → I06 → B10 → K02 → B06 → B08 → D09 → B07 → G01 → G02 → G03 → B09 → I07 → K03 → K05 → G04 → B11 → G05 → K06 → G06 → K09 → D10 → W04 → W05 → W06 → K04 → B12 → I08 → G07 → W07 → **T05** → G08 → Q01 → Q02 → Q03 → Q04 → Q05 → Q06 → Q07 → Q08 → O01 → O02 → O07 → B13 → I10 → K07 → K08 → K10 → O03 → O04 → O05 → O10 → I11 → I12 → **T08** → D11 → O08 → O09 → **T07** → W08 → O06 → K11 → G09 → Q09 → K12 → D12 → O11 → Q10 → Q11 → B14 → I13 → G10 → W09 → K13 → D13 → O12 → O13 → Q12 → **T10** → B15.

T01, T03, T04 and T09 can start as written once D05 and the B01 pull request are merged. T06 comes before B02 because B02's own tests need the fresh machine; it starts with a smoke payload and needs only D01 and T01.

### Changes to earlier tasks

| Task | Change | Reason |
| --- | --- | --- |
| B01 | The skeleton's tests carry `tid` and tier markers once T01 lands; coverage.py added as a development dependency (licence to verify) for reporting on `authz`, `gateway`, `broker`, `state` and `runner` modules only, with no percentage gate until measured | TA-01; PM-16 risk-based coverage without invented values |
| B02 | "Fresh Ubuntu virtual machine" means the T06 runner; B02-P1 and B02-N5 run through it | One fresh-machine method |
| B03 | Integration tests use the T02 harness; the harness reuses B03's role bootstrap SQL | One database setup path |
| D04 | `ci.yml` adds jobs `trace`, `pr-record`, `regression-proof` and `host` (probe-gated); `weekly.yml` adds the three-seed repeat and the quarantine expiry check | TA-07, TA-08 |
| D05 | Required checks add `trace`, `pr-record` and `regression-proof`, and `host` only after T06 shows the hosted runner passes its probe; CODEOWNERS covers `tests/trace/`, `tests/quarantine.toml`, `tests/fixtures/MANIFEST.toml` and `deploy/supported.toml` | Owner approval of test governance changes |
| D06 | One pull request template, extended by T04; review records for pytest, coverage.py, QEMU, `cloud-image-utils` and the cloud image with use `test_tool` | One template; inventory |
| D08 | Integration tests use the T02 temporary cluster instead of a PostgreSQL service container; "required" means `mandatory = true` in the plan; result classes come from T03 | One setup path locally and in CI |
| D11 | `release_check.py` calls `trace.py bundle` (T08) and fails on its rules; host tests run through T06 `vm.sh`; T07 upgrade suite added once a previous release exists; release record adds the trace report, supported record digest, quarantine list, regression exceptions and flaky list | Release bound to complete evidence |
| D12 | Negative fixtures for the T01, T03, T04 and T09 checkers added to the self-test matrix | Checkers proven against negatives |
| G09, K12 | Their no-test-double collection checks are generalized by T03 to every mandatory test in the integration, boundary, lifecycle and host tiers, using `tests/trace/enforcement_modules.toml` | PM-16: mocks cannot establish enforcement |
| I11, I12 | The two-tenant fixture is registered in the T02 manifest; I12-N5 runs inside the T07 suite | One fixture corpus; SW-03 upgrade evidence |
| O02 | Schedule entries: weekly repeat run review and quarantine expiry review, basis `internal` | PM-C02-03 |
| O09 | O09-P1 extended by T07 with dataset invariants | SW-10 |
| W07 | `config migrate` fixtures for each supported earlier configuration version (T05) | SW-10 |
| Q02 to Q04 | Qualification fixtures and the review corpus are registered in the T02 manifest; their own validators stay | One manifest |

### T01 — Test IDs, plan file and trace check

- **Creates:** root `tests/conftest.py` registering markers `tid(id)`, `verifies(*ids)`, `regression(issue)` and the tier markers `unit`, `contract`, `integration`, `boundary`, `lifecycle`, `host`, `live`, `perf`; `tests/trace/plan.toml`; `tools/trace/trace.py` (`collect`, `check`, `docs-diff`); `tools/trace/seed_from_docs.py` (one-time extraction of planned test IDs and PM-V links from PM-REV-021 to PM-REV-029, output reviewed by hand); CI job `trace`.
- **Interfaces:** plan entries `[[task]] id, package, state` and `[[test]] id, task, kind (positive|negative|regression|matrix), tier, verifies[], findings[], mandatory, environment`. `collect` runs `pytest --collect-only` with a small plugin that writes `(nodeid, tid, tier, verifies)` as JSON. `check(plan, collected, docs) -> errors[], incomplete[]` applies the ADR 0021 rules; PM-V IDs are read from PM-45, PM-VTOP IDs from PM-36, finding IDs from PM-31. `docs-diff` lists IDs in the design packages' **Tests** lines missing from the plan and plan IDs missing from the packages. Standard library only (`tomllib`; Python 3.11 or later, to verify against the supported Ubuntu release).
- **Depends on:** B01, D04, D05.
- **Tests:** T01-P1 the B01 skeleton tests with IDs pass the check. T01-N1 a test without `tid` fails. T01-N2 two functions with the same ID fail. T01-N3 an ID not in the plan fails. T01-N4 a planned test of a `done` task that is not collected fails. T01-N5 an unknown PM-V or finding ID fails. T01-N6 a test with a PM-V link and `mandatory = false` fails. T01-N7 a `done` task whose mandatory PM-V portion has only positive tests is reported `incomplete` and fails the job (PM-V11-02). T01-N8 a test ID present in a design package and absent from the plan fails `docs-diff`, and the reverse. T01-N9 a test without a tier marker fails.
- **Done when:** all tests pass; `plan.toml` holds every planned test ID of PM-REV-021 to PM-REV-029 with `docs-diff` empty; `trace` is a required check through a reviewed settings change.

### T03 — Tiers, seeded order, result classes and quarantine

- **Creates:** collection hook in `tests/conftest.py` that shuffles order with `PRAXIS_TEST_SEED` (random when unset, always recorded); `tests/quarantine.toml`; `tools/trace/trace.py results` and `quarantine-check`; the generalized no-test-double check with `tests/trace/enforcement_modules.toml`; tier selection script `tools/trace/run_tier.sh <tier>`; weekly three-seed repeat in `weekly.yml`.
- **Interfaces:** quarantine entry `tid, reason, owner_role, issue, created, expires` (at most 14 days, one renewal; placeholder). `results(junit_files, plan, quarantine) -> classes`: `passed`, `failed`, `skipped`, `not_run`, `quarantined_failed`, `flaky` (both outcomes on one commit). A quarantined test still runs; its failure does not fail the `pr` job and is listed. A mandatory test that is skipped, not run, quarantined or flaky counts as failed. The dependency check rejects rerun plugins. Test doubles are created only through `tests/support/doubles.py`; requesting one for a module in the enforcement list from a mandatory test in the integration, boundary, lifecycle or host tier fails collection.
- **Depends on:** T01, D08.
- **Tests:** T03-P1 the same seed reproduces the same order and outcomes. T03-N1 a quarantine entry for a mandatory test is rejected. T03-N2 an expired entry fails the job. T03-N3 an entry without owner role or issue fails. T03-N4 a quarantined failing non-mandatory test is reported `quarantined_failed` and the job passes. T03-N5 a fixture test that depends on order is reported `flaky` by the three-seed weekly run. T03-N6 a mandatory test with mixed outcomes on one commit fails the gate. T03-N7 adding a rerun plugin to the development dependencies fails. T03-N8 a mandatory integration test that replaces `authz` with a double fails collection (PM-V11-01 portion). T03-N9 a missed weekly run is flagged overdue in the O02 schedule once O02 exists, keeping the missed occurrence (PM-V02-03).
- **Done when:** all tests pass in CI and the weekly run has executed once.

### T04 — Pull request record, regression proof and change size

- **Creates:** `.github/pull_request_template.md` (extends the D06 template); `tools/trace/pr_check.py`; CI jobs `pr-record` and `regression-proof`; shared safeguard path list `tools/trace/safeguard_paths.txt`, also read by D04 and D11.
- **Interfaces:** template sections: links (task, finding or requirement IDs, or `docs-only`), tests added or changed, regression (issue and test IDs, or `exception: <reason>`), security impact, licence impact, documentation changed (paths or `none: <reason>`), large change reason. `pr_check.py <event-file>` reads the body from the event JSON file as data and fails on: no known ID; a change under `src/`, `deploy/` or `migrations/` without a test file change or a `no-test-reason`; listed test IDs not collected; a pull request that closes an issue labelled `defect` without a regression section; more than 400 changed lines (placeholder; lockfile, fixtures, generated files and documentation excluded) without a reason. Safeguard path changes are listed in the job summary. `regression-proof`: for each newly added test marked `regression`, create a temporary worktree at the merge base, copy only the regression test files and the fixtures they declare, run them and require an assertion failure (pytest outcome `failed` in the call phase, not a collection, import or setup error); then require a pass on the head. Both commit IDs and outcomes go into the job summary.
- **Depends on:** T01, T03, D04, D05.
- **Tests:** T04-P1 a synthetic fix pull request with a correct regression test passes both jobs. T04-N1 a body without any known ID fails. T04-N2 a `src/` change without tests and without a reason fails (PM-V09-02 portion). T04-N3 a regression test that passes on the merge base fails the proof (PM-V11-05 portion). T04-N4 a regression test that fails on the merge base only through an import error fails as "not a reproduction". T04-N5 a body containing `$(touch /tmp/x)` and backticks is handled as text and creates no file. T04-N6 a 600-line change without a reason fails. T04-N7 a listed test ID that is not collected fails. T04-N8 an exception with a reason skips only the before-run; the head run is still required.
- **Done when:** all tests pass against fixture repositories and on one real pull request; both jobs are required.

### T09 — Finding disposition and closure check

- **Creates:** `tools/trace/findings.py` (standard library); closure record template `docs/reviews/closure-record-template.md`; the check added to the D04 `docs` job.
- **Interfaces:** `check(register, packages, closure_records) -> errors[]`: each finding in PM-31 has exactly one disposition row in the design package of its primary treatment; a register status that claims closure, verification or acceptance (a fixed vocabulary in the checker: "Closed", "Verified", "Accepted"; "verification open" is not a claim) needs a closure record that names the finding, the evidence bundle commit, the mandatory test IDs and their results, a reviewer who is not the author of the evidence, the reviewer's competence and independence statement and the owner's disposition, with date and source. A record whose independence field is `not independent` cannot support closure. Recovery deficiency closures cite PM-C13-05 evidence and security finding closures cite PM-C11-05 evidence; one cannot stand in for the other.
- **Depends on:** T01, D04.
- **Tests:** T09-P1 a synthetic register with a complete closure record passes. T09-N1 a status changed to closed without a record fails. T09-N2 an author-only record fails (PM-V01-06). T09-N3 a record citing a bundle with a failed or not-run mandatory test fails. T09-N4 a record whose bundle is for another commit than the one named fails (PM-V11-03 portion). T09-N5 a finding without a disposition row, or with two, fails. T09-N6 a recovery deficiency closed with only a security retest fails.
- **Done when:** all tests pass; the check runs on the current register with zero errors and no status changed.

### T06 — Fresh machine runner for the host tier

- **Creates:** `tests/host/vm.sh` (QEMU with KVM, Ubuntu cloud image pinned by file digest in `tools/delivery/tools.lock`, per-run qcow2 overlay, cloud-init seed with a per-run SSH key, user-mode networking, `git bundle` of the exact commit copied in, results copied out, overlay deleted); `tests/host/run.sh` (runs inside any fresh supported machine: capability probe, then the selected tier); `tests/host/probe.py`; CI job `host` on the hosted runner, which calls `run.sh` directly because the runner is itself a fresh virtual machine.
- **Interfaces:** `vm.sh --commit <sha> --tier host|boundary|release` → result directory with JUnit XML and run metadata. Installation inside the machine uses the real `install.sh` path: the bundled commit is tagged in the machine's clone with a per-run key listed in a test-only allowed-signer file, so signature verification runs unchanged and no bypass flag exists. The probe compares operating system release, architecture, cgroup v2, subordinate IDs and root access with `deploy/supported.toml` (or the pinned values before T05); a mismatch makes every selected test `not_run` with reason `environment_unsupported`.
- **Depends on:** T01, D01; B02 then uses it.
- **Tests:** T06-P1 a smoke payload runs in a fresh machine and returns results with the environment fingerprint. T06-N1 a marker file written in run 1 is absent in run 2. T06-N2 an image file whose digest differs from the lock stops before boot. T06-N3 a probe mismatch gives `not_run` for every host test, never passed. T06-N4 results whose recorded commit differs from the bundled commit are rejected. T06-N5 the runner uses no PraxisMesh account, socket or data directory on the owner's host and needs no root on the owner's host beyond membership of the `kvm` group. T06-N6 the hosted runner job holds no secret and reports its probe outcome.
- **Done when:** all tests pass on the owner's host; the hosted runner probe outcome is recorded (rootless Podman, systemd and nftables support there are to verify); the measured duration of one smoke run is recorded.

### T02 — Fixture manifest, test database harness and isolation check

- **Creates:** `tests/fixtures/MANIFEST.toml`; `tools/trace/fixtures.py check`; `tests/support/pg.py`; `tests/support/clock.py`; `tests/support/ids.py`; `tests/support/leaks.py`.
- **Interfaces:** manifest entry `id, path, owner_role, version, digest, purpose, used_by[], provenance, licence, synthetic, contains_canaries`; the digest is SHA-256 over sorted relative paths and contents. `fixtures.py check` fails on an unregistered directory under `tests/fixtures/`, `tests/gates/fixtures/` or `qualification/`, a digest change without a version change, `synthetic` missing or false, a Gitleaks (D01 rules) or K02 detector hit outside an entry with `contains_canaries = true`, or a file over 1 MiB (placeholder) without a reason. `pg.py`: session fixture runs `initdb` and `pg_ctl` in a temporary directory with `listen_addresses` empty and the socket in that directory, applies the B03 role bootstrap and all migrations to `praxis_template`, and gives each test module a database created from the template; it refuses any socket path outside its directory and checks the PostgreSQL major against the pinned value (later the supported record), giving `not_run` on a mismatch. `clock.py` and `ids.py` supply a fixed clock and seeded identifiers through the product's ports. `leaks.py` fails the session when containers of the test account, temporary clusters, temporary directories or test operating system accounts remain.
- **Depends on:** T01, T03, D01; merges with B03.
- **Tests:** T02-P1 two integration modules each see an empty migrated database. T02-N1 rows written in one module are absent in the next. T02-N2 a leftover container, cluster or temporary directory fails the session. T02-N3 an unregistered fixture directory fails. T02-N4 a fixture changed without a version change fails. T02-N5 a synthetic credential in a fixture not marked for canaries fails (PM-V09-01 fixture portion). T02-N6 a PostgreSQL major other than the pinned one gives `not_run` for integration tests. T02-N7 the harness refuses to connect to the product's socket path.
- **Done when:** all tests pass locally and in CI with the same harness, and B03's integration tests run on it.

### T05 — Supported combination record, compatibility check and diagnostic report

- **Creates:** `deploy/supported.toml`; compatibility section of `praxis doctor`; `praxis doctor --report`; `install.sh` and `praxis upgrade` refusal of unsupported combinations; `config migrate` fixtures per supported earlier configuration version in `tests/fixtures/config/`.
- **Interfaces:** record fields: Ubuntu release, architecture, kernel minimum, PostgreSQL major, Podman minimum, Python, nftables, restic, inference runtime build digest, schema version range, configuration schema versions accepted by `config migrate`, API version, export manifest versions accepted by restore, `upgrade_from` tags; unknown keys rejected. `doctor` compares observed versions and reports `supported` or `unsupported(field, observed, expected)`; `unsupported` raises an O02 alert once O02 exists and blocks `praxis upgrade` and the release check, without closing admission. `--report` writes versions, check results and the last 50 error codes to a file readable only by the owner; it contains no file content, prompts or credentials.
- **Depends on:** B02, B04, W07, T02.
- **Tests:** T05-P1 a supported machine reports `supported`. T05-N1 a PostgreSQL major outside the record is reported and installation refuses (PM-V04-05 portion). T05-N2 an unknown key in the record fails loading. T05-N3 a release whose schema change is incompatible with an `upgrade_from` tag fails the release check. T05-N4 the diagnostic bundle contains no canary and no file content (K02 scan, PM-V10-05 portion). T05-N5 a configuration file of each supported earlier version migrates; one of an unsupported version is refused with `config_version_unsupported`. T05-N6 `--report` through the agent socket is denied.
- **Done when:** all tests pass; the T02 and T06 pinned values are replaced by reads of the record.

### T08 — Test evidence bundle and release integration

- **Creates:** `tests/trace/run-metadata.v1.json`; metadata writer in the conftest plugin; `tools/trace/trace.py bundle` and `report`; changes to `tools/delivery/release_check.py`.
- **Interfaces:** run metadata: commit, tree digest, tier, seed, runner kind (`hosted`, `owner_vm`, `owner_host`), start and end time, environment fingerprint, plan digest, fixture manifest digest, lockfile digest, tools lock digest, supported record digest, procedure revision. `bundle(commit, result_dirs) -> report` accepts only results for that commit with matching digests, and reports per test ID, per PM-V portion and per finding: planned, implemented, outcome, environment; plus quarantines, regression exceptions, flaky and not-run tests with reasons. `release_check.py` fails on any mandatory test in the release tiers that is failed, missing, not run or flaky; any invalid result file; any trace error; any expired quarantine; any first-version finding whose disposition names tests with none implemented. Logs and reports pass through the D01 redaction.
- **Depends on:** T01 to T06, I12. D11 is built after it and calls it.
- **Tests:** T08-P1 a complete synthetic bundle passes. T08-N1 a JUnit file from another commit is rejected. T08-N2 a fixture changed after the run invalidates its results (PM-V11-04). T08-N3 a mandatory test not run in the host tier fails the release check (PM-V09-06). T08-N4 a missing tier fails it. T08-N5 the report lists not-run and failed separately. T08-N6 a result produced under an older plan digest is invalid (PM-V09-07 portion). T08-N7 a canary printed by a test appears only redacted in the report.
- **Done when:** all tests pass; `release_check.py` uses the bundle on a dry run.

### T07 — Representative dataset and upgrade compatibility suite

- **Creates:** `tests/fixtures/dataset/generate.py` (`make_dataset(seed, size="small")` through the real API and migrations: the I11 two-tenant fixture, tasks in every W01 state, consumed, expired and voided approvals, completed and uncertain operations, approved, proposed and tombstoned knowledge records, a hold, alerts and an incident case); `tests/host/test_upgrade.py`; invariant checks.
- **Interfaces:** for each `upgrade_from` tag: in a fresh machine install that signed tag, run that tag's own generator, take an export, upgrade with `praxis upgrade` (O09) to the candidate, then check counts and identifiers, artifact digests, I11 isolation subset, audit chain verification, configuration migration, restore of the earlier export into the candidate, and refusal of an export from a newer manifest version. With no earlier release the suite reports `not_run` with reason `no_previous_release`.
- **Depends on:** T05, T06, T08, O09, I12, B13.
- **Tests:** T07-P1 upgrade from the previous tag keeps every invariant. T07-N1 a fixture migration that drops a column the previous version still reads, in the expand phase, fails the "previous version starts on the expanded schema" check (reuses O09-N3). T07-N2 an earlier export restores into the candidate; a newer one is refused (reuses B13-N3). T07-N3 the generator gives the same digest for the same seed. T07-N4 an earlier configuration migrates. T07-N5 with no earlier tag the suite is `not_run`, never passed.
- **Done when:** all tests pass with a synthetic earlier tag created in the test machine; the real result exists only from the second release.

### T10 — Testing and engineering acceptance evidence record

- **Creates:** an evidence record under `docs/reviews/`: plan digest and trace report for the release candidate, `docs-diff` result, fixture manifest digest, host-tier runs with environment fingerprints, hosted runner probe result, quarantine and flaky history, regression proofs and exceptions, coverage report for the listed modules, supported record and upgrade results (or `no_previous_release`), closure check result, the waiting controls with their gates.
- **Depends on:** T01 to T09, Q12, O13, D13.
- **Done when:** submitted for independent review. Submission does not close any finding.

## 4. Finding dispositions

Every finding stays open. Register status is unchanged.

| Finding | Design treatment | Evidence that would close it |
| --- | --- | --- |
| SW-09 test fixture and regression discipline | One fixture manifest with owners, versions, digests and synthetic checks; isolated temporary database per module; fixed clock and seeded IDs; regression proof against the merge base for every defect fix; scripted model in routine CI and real boundaries in the boundary and host tiers, with test doubles barred from mandatory tests there | T02-N1 to N7, T03-N8, T04-P1 and N3 to N8 on real defect pull requests, host-tier results in a T08 bundle; independent review |
| SW-10 operational compatibility and supportability | One written supported combination, checked at installation, by `praxis doctor` and at release; redacted diagnostic report; configuration migration fixtures; upgrade from the previous release with a generated dataset; rollback and forward recovery reused from D11 and O09; nothing outside the record claimed | T05-N1 to N6, T07 results at the second release, O09 and D11-N6 results |
| SW-11 code review and traceability consistency | Pull request record with links, tests, regression, security, licence and documentation; size limit with reason; owner approval of agent changes and no self-approval (D05, W04); self-merges listed in the release record (D11) | T04 results, D05 settings export, a sample of merged pull requests passing `pr-record`; independent review |
| TA-01 requirement-to-test and finding traceability | Stable IDs and tier markers; plan file with PM-V and finding links and mandatory flags; trace check including agreement with the design packages; per-finding trace report; one disposition row per finding | T01-N1 to N9, `docs-diff` empty, T08 report with no unmapped mandatory PM-V portion for the first-version scope, T09-N5 |
| TA-06 fixture ownership and repeatability | Fixture manifest; temporary cluster harness; session-end leak check; pinned cloud image and throwaway overlay; seeded order; environment fingerprint in every result | Two runs of one commit on fresh machines with the same seed giving the same outcomes; T02, T06-N1 to N4 |
| TA-07 test tiers and flaky-test governance | Six tiers with defined place and blocking rule; no automatic retries; seeded shuffle; weekly three-seed repeat; quarantine with owner, issue and expiry, rejected for mandatory tests | T03-P1, N1 to N9; pipeline configuration and quarantine list in the release record |
| TA-08 independent review and regression evidence | Regression proof; documented exceptions in the release record; finding closure only with an independent review record; seeded-defect drill for the owner's review (RM-10 Q11) | T04 proofs, T09-N1 to N6; reviewer records once a reviewer is named (OD-18) |

## 5. Owner decisions

OD-18 (who, other than the owner and the AI agents that wrote the work, will check evidence before any finding is marked fixed) is added to [PM-49](../OWNER_DECISIONS.md). OD-03 sets the supported Ubuntu release and whether the host has hardware virtualization; OD-11 and OD-12 give the required checks and the owner's approval of agent changes; OD-17 gives the owner's review drill. Tiers, quarantine limits, size limits, the fixture rules and the fresh-machine method are technical and decided in ADR 0021.

## 6. Scope challenge

Not in the first version, and why: a test management server or hosted test service (a new service with accounts and data for one owner; the plan file and CI do the job); a requirements traceability tool (one more format and licence review for what a short checker does); Testcontainers (needs a Docker-compatible socket; the temporary cluster is simpler); libvirt, Multipass or LXD (daemons and update channels where one QEMU command line suffices); a rerun or test-order plugin (reruns hide defects; shuffling is ten lines in the conftest); a line-coverage percentage gate (PM-REV-015 prefers risk-based assertions; coverage is reported for high-risk modules until targets can be set from measurement); mutation testing (useful later for `authz`; reconsidered after the first release); property-based testing libraries (no current test needs one; W01 tests the transition table exhaustively); browser tests (no UI, RM-12); load testing tools (B14 measures the one-task envelope); a dashboard (a report file). None of these removes a control.

Recorded push-back on the RM-11 text: "real database/runner integration" in every pull request is kept for the database and, where the hosted runner allows it, for the runner; otherwise runner and host tests block release, not each pull request, because running them per pull request would need a self-hosted runner that RM-07 rejected. "Compatibility tests" cover one supported combination and the previous release only; a wider matrix waits for a second host or hosting profile. "Independent verification and human closure" cannot be met by the owner alone; it is a waiting control under OD-18, not something the first version claims.

## 7. Assumptions

1. ADR 0012 and ADR 0014 to ADR 0020 hold, including D04, D05, D08, D11, D12, W07, I09, I11, I12, G04, G09, K12, O02, O09 and the Q tasks.
2. The supported Ubuntu release ships Python 3.11 or later (standard library TOML reader), PostgreSQL with `initdb` and `pg_ctl`, QEMU and `cloud-image-utils`; to verify in B01, T02 and T06.
3. Ubuntu cloud images are published with checksums that can be pinned; to verify in T06.
4. Hosted runners for this public repository give a fresh virtual machine with administrator access at no cost; whether they support rootless Podman, systemd units and nftables tests is to verify in T06. Without it, the boundary and host tiers run only in the owner's virtual machine.
5. The owner's host supports hardware virtualization (KVM) and the owner's account may join the `kvm` group; to verify by B02 preflight under OD-03.
6. pytest writes JUnit XML with per-test properties from the conftest plugin; to verify in T01, otherwise the plugin writes its own JSON next to it.
7. Placeholders (400 changed lines, 14-day quarantine with one renewal, three weekly seeds, 1 MiB fixture size, previous release only for upgrade, last 50 error codes) are replaced by reviewed values after the first months of use.
8. Until OD-18 is answered: no independent reviewer is named, no finding closes, evidence records are submitted and wait, and the first version is used only by the owner with synthetic data.
9. Named control owners are still pending (BL-007); roles are proposed.

## Related documentation

- [Remediation plan](../REMEDIATION_PLAN.md)
- [Findings register](../FINDINGS_REGISTER.md)
- [Testing](../TESTING.md)
- [Blocker register](../REMEDIATION_BLOCKERS.md)
- [Session continuity](../SESSION_CONTINUITY.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-11 design package; author-level, unreviewed |
| 0.2 | 2026-12-25 | Recorded the owner approval of RM-02 (comment 8077708560) under Builds on; plan unchanged |
