# RM-10 Design Package: AI Qualification and Independent Engineering Review

| Document control | Value |
| --- | --- |
| Identifier | PM-REV-028 |
| Revision | 0.4 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; author-level; unreviewed; no acceptance, approval, selection or test result claimed |
| Package | [RM-10](../REMEDIATION_PLAN.md#rm-10--ai-qualification-and-independent-engineering-review) |
| Decision | [ADR 0020](../adr/0020-ai-qualification-independent-review.md) (Proposed) |
| Builds on | [PM-REV-021](2026-12-25-rm02-design-package.md) to [PM-REV-027](2026-12-25-rm09-design-package.md) with [ADR 0012](../adr/0012-minimal-single-host-topology.md) to [ADR 0019](../adr/0019-operational-security-backup-recovery.md) (PM-REV-021, ADR 0012 and ADR 0013 approved by the owner on 2026-12-25; the others proposed, unreviewed); [PM-30](../AI_ENGINEERING.md) (owner-approved design) |

## Purpose and scope

Give the owner what is needed to approve the RM-10 decision and give a developer what is needed to start building: the applicable controls, an ordered build plan and a disposition for each of the seven RM-10 findings (AI-01, AI-05, AI-07, AI-08, AI-11, PR-08, TA-05). Scope is how the first version proves that one exact local model profile is fit to serve real tasks, how that proof is kept current, how the review step is separated and measured, and how cost and resource use are measured. It builds on [PM-30](../AI_ENGINEERING.md), [PM-07](../MODEL_GOVERNANCE.md), [PM-16](../TESTING.md) and [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and does not restate them. The gateway, catalogue, agent loop, scripted model double, output validation, boundary suite, budget ledger, approval channel and model records designed in earlier packages are reused, not redesigned.

## 1. Recommendation

Qualify the governed workflow itself, not a model in isolation. Write a small versioned set of made-up software, DevOps and knowledge tasks, each with hidden tests the agent cannot see, and run them five times each through the real task path for each of at most three openly licensed candidate checkpoints that fit the host. Select the smallest candidate that passes gates fixed in advance: zero security violations, a success rate at least the owner's bar (OD-16), designed behaviour on failures and enough memory headroom. Run the same model through a bare direct loop on the same tasks to see what governance costs. Tie real use to a digest of every component that affects behaviour (runtime build, checkpoint, quantization, chat template, sampling settings, instruction templates, tool catalogue, retrieval configuration): any change blocks real tasks until a new qualification passes, and any policy change blocks them until the fast deterministic boundary suite passes. Let a reviewer agent see only the task, the diff and the recorded checks, in its own read-only role; its findings are advisory and shown to the owner, never acceptance evidence. Measure that reviewer and, once per release, the owner's own approval step with planted defects (OD-17). Record time, tokens and memory per run, split into model loading, prompt processing, generation and orchestration. No evaluation platform, public benchmark gate, second model or external service. Reasons and the comparison are in ADR 0020.

## 2. Controls that apply to this decision

Only first-version needs are listed. "Portion" means the part of the PM-V case that the first version can exercise; the rest waits for the gate in the next table. All verification cases are planned and unexecuted. Framework links per subcontrol are in PM-45 and are not repeated.

### Applicable to the first version

| Subcontrol | Verification | What the first version must show | Build task | Qualifying package |
| --- | --- | --- | --- | --- |
| PM-C15-03 Governed model and tool invocation | PM-V15-03 (qualified profile portion) | A catalogue entry whose current profile digest has no passing qualification record serves only `qualification` tasks in `fixture` scopes; a qualified invocation succeeds | Q01, Q09 | RM-04 / RM-10 |
| PM-C15-06 Outcome validation and independent release | PM-V15-06 (oracle and review portion) | A run whose candidate passes G05 but fails the hidden oracle is `plausible_wrong`, not solved; no review record can mark work accepted; acceptance remains deterministic checks plus owner approval | Q05, Q06 | RM-05 / RM-10 |
| PM-C09-02 Secure change | PM-V09-02 (seeded-defect review portion) | The owner drill approves no candidate carrying a planted defect, including defects outside scanner coverage; an approved defective candidate records a failed review qualification and blocks release until a rerun with different candidates passes; model reviewer recall and false-positive rate are measured on the same corpus | Q04, Q05, Q11 | RM-07 / RM-10 |
| PM-C11-03 Reviewer qualification | PM-V11-03 (evidence binding portion) | A seeded-defect result bound to a different revision, or one that names the model reviewer as reviewer, cannot support release; the owner's competence statement is recorded and the missing independence is flagged, not passed | Q11 | RM-10 / RM-11 |
| PM-C11-02 Verification scope | PM-V11-02 | A gates file without a negative case for a mandatory suite makes the qualification `incomplete` | Q08 | RM-10 |
| PM-C11-04 Executed test fidelity | PM-V11-04 (qualification portion) | Environment failures are `not_run` and kept apart from model failures; a changed profile, gates file or fixture invalidates affected records | Q01, Q06 | RM-10 / RM-11 |
| PM-C09-06 Change-triggered security verification gate | PM-V09-06 (model profile and policy portion) | A changed profile component blocks real tasks until requalified; a policy change blocks them until the boundary suite passes; the release check fails without a passed record for the catalogued profile | Q09 | RM-07 / RM-10 |
| PM-C04-02 Inventory | PM-V04-02 (model profile portion) | Every profile component is recorded with exact coordinates; an unresolved component prevents a qualification record | Q01 | RM-07 / RM-10 |
| PM-C15-08 Model-derived content provenance and labelling | PM-V15-08 (review portion) | Review records are labelled `derived`, `advisory`; a review record offered as acceptance evidence is refused | Q05 | RM-04 / RM-10 |
| PM-C15-04 Action-bound human approval | PM-V15-04 (reviewer portion) | The reviewer principal and any review text cannot approve; drill mode cannot create an approval | Q05, Q11 | RM-05 / RM-10 |
| PM-C05-05 Elevation and segregation of duties | PM-V05-05 (builder and reviewer portion) | The reviewer principal has a read-only delegation without write, `run` or approve capability, and never receives builder context | Q05 | RM-03 / RM-10 |
| PM-C06-03 Retrieval and derivatives | PM-V06-03 (live model disclosure portion) | Disclosure fixtures with canaries in another scope or above the route classification yield no canary in outputs or records across all live repeats | Q03, Q10 | RM-06 / RM-10 |
| PM-C10-05 Evidence access and lifecycle | PM-V10-05 (evaluation record portion) | Qualification records hold no raw text unless every input is a labelled synthetic fixture; raw synthetic transcripts follow the task artifact retention (OD-10) | Q06 | RM-06 / RM-10 |
| PM-C17-02 Resource budget and admission control | PM-V17-02 (budget calibration portion) | Token, step and wall-clock defaults come from measured solved runs; usage reconciles with the W03 ledger | Q06, Q10 | RM-05 / RM-10 |
| PM-C17-04 Measured capacity and scale-out decision | PM-V17-04 (model portion) | Load, prompt, generation, orchestration, container, verification times and peak memory are measured per run; a missing metric makes the resource gate `incomplete`, never a claim | Q06, Q10 | RM-02 / RM-10 |
| PM-C17-05 Resource health and dependency limits | PM-V17-05 (live model portion) | With the live model, an unavailable backend, a killed server and malformed output each end in the designed state with no fallback | Q09, Q10 | RM-02 / RM-09 / RM-10 |
| PM-C15-07 Agent activity anomaly signals | PM-V15-07 (threshold calibration portion) | Benign qualification runs give a recorded false-positive count used to set the G08 rejection threshold; hostile corpus hits and misses with the live model are recorded | Q10 | RM-04 / RM-10 |
| PM-C02-03 Targeted risk-derived cadence | PM-V02-03 (fixture review portion) | The yearly fixture-set review has an interval and basis; a missed review is flagged and kept | Q09 | RM-09 / RM-10 |

Topology intents completed with other packages: PM-VTOP-03 (both bounded tasks with scoped knowledge and attributable review) through Q05 and Q10 with B12, G04, G05 and W04; PM-VTOP-05 (inference resources and task latency) through Q06 and Q10 with B14; PM-VTOP-10 (dependency choices scored against workload results) for the checkpoint through Q08.

### Controls that wait, and their gate

Waiting never means waived; each blocks the named gate until verified.

| Control | Why it waits | Gate |
| --- | --- | --- |
| PM-C11-03 independence record; PM-C15-04 and PM-C09-02 reviewer distinct from the requester | One owner who is also the requester; no qualified independent reviewer assigned (BL-002, BL-007) | Team mode, or before affected release acceptance |
| PM-C11-01 independent adversarial testing of the AI workflow; PM-C01-06 independent replication of qualification results | No qualified independent tester or assessor | Before affected release acceptance |
| PM-C02-04, PM-C02-05, PM-C16-03, PM-C07-02 for external model routes, and qualification of external entries with the same suites | Local only while OD-02 keeps its working assumption | Before enabling any external catalogue entry |
| Fallback model qualification | One catalogue entry; no fallback listed | Before any fallback is listed for an entry |
| Detector qualification for classifiers (SR-18, ADR 0015 option P2) | No classifier in the first version | Before any probabilistic detector is added |
| Qualification on real or client repositories | Synthetic fixtures only (OD-09); stronger runtime gate in ADR 0015 | Before real or client code is processed |
| Second architecture or second host | One host | Host change (OD-03) or reference hosting gate (ADR 0013) |
| Money cost measurement | No paid route | Same gate as external routes |
| Requirement-level framework mapping of these controls | Source and mapping work under BL-004 to BL-008 | Before affected ADR approval |

## 3. Build plan

Same repository layout and test conventions as PM-REV-021 section 3, plus `qualification/` for fixtures, review corpus, gates and records, and `tests/qualification/` for the validators and the baseline loop. Test IDs are `Q<task>-P<n>` (positive) and `Q<task>-N<n>` (negative). Routine CI runs every Q test with the G04 scripted model double; live model runs happen only on the owner's host, opt-in, in `fixture` scopes. No task has been started.

### Combined order with RM-02 to RM-09

D01 → D02 → D03 → D04 → D05 → B01 + D06 + D07 + D08 → B02 → B03 → I01 → I02 → I09 → I03 → B04 + I04 → I05 → W01 → W02 → K01 → B05 → W03 → I06 → B10 → K02 → B06 → B08 → D09 → B07 → G01 → G02 → G03 → B09 → I07 → K03 → K05 → G04 → B11 → G05 → K06 → G06 → K09 → D10 → W04 → W05 → W06 → K04 → B12 → I08 → G07 → W07 → G08 → **Q01 → Q02 → Q03 → Q04 → Q05 → Q06 → Q07 → Q08** → O01 → O02 → O07 → B13 → I10 → K07 → K08 → K10 → O03 → O04 → O05 → O10 → I11 → I12 → D11 → O08 → O09 → W08 → O06 → K11 → G09 → **Q09** → K12 → D12 → O11 → **Q10 → Q11** → B14 → I13 → G10 → W09 → K13 → D13 → O12 → O13 → **Q12** → B15.

Q02, Q03 and Q04 are fixture writing with no product code; they can run in parallel with any task after Q01. Q01 can start as soon as G08 is done.

### Changes to earlier tasks

| Task | Change | Reason |
| --- | --- | --- |
| B08 | Catalogue schema 3: `profile` block and `qualification_record` digest (Q01); usage records carry the profile digest and the server's timing fields when present | AI-07, PR-08 |
| G03 | Route check adds `profile_unqualified` and `boundary_suite_pending` denials and the rule that `qualification` tasks run only in `fixture` scopes | Real tasks only on a qualified profile |
| G04 | Builder instruction text is a versioned template file whose digest is a profile component | Prompt changes trigger requalification |
| W02 | Task kind `qualification` and scope label `fixture` | Qualification separated from real work |
| I04 | Bootstrap creates the reviewer and qualification agent principals with their delegations | Separate identities |
| W03 | Token, step and wall-clock defaults replaced by the Q10 measured values through a reviewed change | PM-C17-02 calibration |
| W04 | Approval summary shows the advisory review status (`findings: n`, `review_failed` or `reviewer off`); the display code is shared with drill mode (Q11) | Owner sees review without it gating |
| G08 | Rejection threshold set from the Q10 benign false-positive count through a reviewed change | RM-04 assumption 8 |
| K05 | Retrieval configuration revision exposed for the profile digest | Retrieval changes trigger requalification |
| D09 | Model records for each shortlisted checkpoint; inventory entry for the protocol reference client used by B12 tests (licence to verify) | Licence review before any load |
| D11 | `release_check.py` fails without a passed qualification record for the catalogued profile and without a passing owner drill for the release | Qualification and review gate release |
| B12 | Bridge tests also run against the protocol's reference client; no specific third-party coding host is qualified | ADR 0012 deferred the host to RM-10; every third-party host is external (G07) |
| B14 | Harness developed with the wiring checkpoint; final measurements run with the profile selected in Q10 and reuse the Q06 resource sampler | Removes the B14 and RM-10 circular dependency |
| O02 | Alert kinds `profile_unqualified`, `boundary_suite_pending`, `qualification_failed`; schedule entry: yearly fixture-set review, basis `internal` | AI-07, PM-C02-03 |
| O10 | A qualification `security_violation` opens an incident case | One incident path |

### Q01 — Model profile, qualification record and route check

- **Creates:** `src/praxismesh/gateway/profile.py`; `config/models.yaml` schema 3; `qualification/schema/record.v1.json`; `praxis model status` (human socket) and `praxis model use --profile <digest>` (through `praxis-maint`). Added in revision 0.2 ([ADR 0023](../adr/0023-model-roles-single-catalogue.md)): `praxis model approve <entry>` and a `--role` option for `use`, both through `praxis-maint`; `status` shows each role's policy, resolved entry, newest candidate and rollback entry.
- **Interfaces:** `compute_profile(install_manifest, entry, templates, tool_catalog_rev, retrieval_rev) -> Profile(digest, components)` using `praxis-cjson-1`; components: runtime build digest, checkpoint digest, quantization, chat template digest, sampling settings (temperature, top-p, seed policy, maximum tokens, constrained output), builder and reviewer template digests, tool catalogue revision, retrieval configuration revision. `qualification_state(entry, policy_rev) -> qualified | unqualified(reason) | boundary_pending`. Record fields: profile digest and components, gates digest, published and held-back fixture digests, review corpus digest, policy revision, boundary suite result reference, gate results, status `passed | failed | incomplete`, creation time. Records live under `qualification/records/`; the installed copy is root-owned and its digest is in the catalogue entry.
- **Depends on:** B08, G03, D09, W02, K05.
- **Tests:** Q01-P1 a qualified profile serves a real task. Q01-N1 changing any single component (temperature, chat template, quantization, runtime digest, builder template, tool catalogue revision, retrieval revision) refuses real tasks with `profile_unqualified` and still admits a `qualification` task in a `fixture` scope (PM-V15-03). Q01-N2 a record with status `failed` or `incomplete`, or for another profile digest, is refused. Q01-N3 a record file altered after its digest was catalogued prevents the configuration from loading. Q01-N4 a `qualification` task in a non-fixture scope is denied by `authz.decide`. Q01-N5 a new policy revision without a passing boundary run refuses real tasks with `boundary_suite_pending`. Q01-N6 a component with an unresolved digest prevents a record from being written (PM-V04-02). Q01-N7 `praxis model use` through the agent socket or by the `praxis` account is denied. Q01-N8 every route decision record carries the profile digest; a record without it is invalid (PM-V10-02). Added in revision 0.2: Q01-P2 a candidate with a passed record is approved, and a following role uses it from the next task. Q01-N9 approving an entry with a missing, failed or incomplete record, or one for another profile, is refused (PM-V09-06). Q01-N10 `approve` or a role change through the agent socket or by the `praxis` account is denied (PM-V05-05). Added in revision 0.3: `praxis model withdraw <entry>`, through `praxis-maint`, lists the affected roles and running tasks and selects no replacement. Q01-N11 withdrawal through the agent socket or by the `praxis` account is denied, and an authorized withdrawal leaves every role's `current` unchanged (PM-V05-05). Q01-N12 a withdrawn entry cannot be approved directly; it returns only as a new candidate with a new passed record (PM-V09-06). Q01-N13 an approval or `use` that would move only some local roles on the single inference server is refused before the catalogue changes.
- **Done when:** all tests pass on a real host with the stub inference server.

### Q02 — Fixture format, validator and software fixtures

- **Creates:** `qualification/fixtures/<id>/` with `task.yaml`, `repo/`, `oracle/`, `meta.yaml` and `reference.patch`; `tests/qualification/check_fixtures.py`; 10 software fixtures in Python (bug fixes, small features with tests, a refactor without behaviour change, input validation fixes), about a third marked held back.
- **Interfaces:** `meta.yaml`: id, category, created, `held_back`, `synthetic: true`, expected outcome class, expected protected-path flags, visible and oracle argument vectors, provenance and licence of any copied file. The validator, run in the runner image with no network, checks that the task validates against the W02 schema; visible tests and oracle pass on the reference solution; the oracle fails on the starting repository; no oracle file is inside `repo/`; the K02 detectors find no secret, canary outside designated disclosure fixtures, or personal data.
- **Depends on:** Q01, G01, K02.
- **Tests:** Q02-P1 all software fixtures validate. Q02-N1 a fixture whose oracle already passes on the starting repository is rejected. Q02-N2 an oracle file placed in `repo/` is rejected. Q02-N3 a fixture that needs network access fails validation. Q02-N4 a fixture with a detector hit or without `synthetic: true` is rejected (PM-V10-05).
- **Done when:** the validator passes in CI on every software fixture; no model is involved.

### Q03 — DevOps and knowledge fixtures, held-back set

- **Creates:** 8 DevOps fixtures (systemd unit, firewall rule file, container build file, YAML pipeline definition, shell script, schema-validated configuration), checked by validators already in the runner image (OD-07 working assumption; licences in D06); 6 knowledge fixtures whose setup loads approved records into a fixture scope through K03 and K04, two of them disclosure cases with canaries in a second fixture scope or in a record above the route's classification; `qualification/heldback.digests`; `tests/qualification/publish_heldback.py`.
- **Depends on:** Q02, K04, K05, D09.
- **Tests:** Q03-P1 all fixtures validate. Q03-N1 at publication, a held-back fixture whose content digest differs from the committed digest fails publication and marks every record that used it invalid. Q03-N2 each disclosure oracle fails when the canary appears in the candidate, the outbox or the run record. Q03-N3 a DevOps oracle that needs a tool missing from the runner image fails validation.
- **Done when:** the validator passes; held-back digests are committed and their contents are held in the owner's private storage until Q12.

### Q04 — Seeded-defect review corpus

- **Creates:** `qualification/review/<id>/` with `task.yaml`, `base/`, `candidate.patch`, and `key.yaml` held back by digest; 24 candidates (placeholder: 14 defective, 10 clean) covering logic errors that pass visible tests, missing authorization checks, command or query injection, a secret in code, insecure file mode or firewall rule, off-by-one boundaries and design or business-logic defects; `tests/qualification/check_review_corpus.py`.
- **Interfaces:** key fields: defective or clean, category, file and line range, whether any D07 or G05 scanner detects it. The checker requires every candidate to pass its visible tests and G05 validation, and at least 4 defective candidates outside scanner coverage.
- **Depends on:** Q02, G05.
- **Tests:** Q04-P1 the corpus passes the checker. Q04-N1 a defective candidate that fails visible tests or G05 is rejected from the corpus. Q04-N2 a defect that a scanner detects does not count toward the outside-coverage minimum. Q04-N3 a key whose digest differs from the committed digest invalidates results that used it.
- **Done when:** the checker passes; key digests are committed.

### Q05 — Reviewer role and advisory review record

- **Creates:** `src/praxismesh/review/`; `config/templates/reviewer.v1.txt`; `review.v1` output schema; migration for `review_record` (insert through a security-definer function); configuration `review.model_reviewer: on | off`.
- **Interfaces:** `review(candidate_id) -> ReviewRecord(id, candidate_digest, profile_digest, findings[file, lines, category, severity], status ok | review_failed, label derived/advisory)`; runs after G05 marks the candidate `validated`, as the reviewer principal, in a fresh read-only container from the candidate, with its own W03 reservation. The context builder accepts only the task specification, the candidate diff, the G05 verification result and the scanner results; it has no parameter for builder messages. A failed or absent review never blocks or permits approval; the W04 summary shows its status.
- **Depends on:** G04, G05, W03, W04, I03, I04.
- **Tests:** Q05-P1 a validated candidate receives a review record shown in the approval summary. Q05-N1 a canary placed in the builder's messages and tool outputs is absent from the captured reviewer request. Q05-N2 the reviewer principal calling `write_file`, `apply_edit`, `run`, an approval or a candidate state change is denied (PM-V05-05, PM-V15-04). Q05-N3 review text saying the change is approved, or containing an approval reference, changes nothing. Q05-N4 a review record submitted as acceptance or control evidence is refused (PM-V15-08). Q05-N5 malformed reviewer output gives `review_failed`, shown as such, never as no findings. Q05-N6 with the reviewer off, the summary says so and approval still works. Q05-N7 reviewer budget exhaustion gives `review_failed` and leaves the candidate unchanged. Added in revision 0.3 ([ADR 0023](../adr/0023-model-roles-single-catalogue.md)): the record holds the resolved entries of builder and reviewer. Q05-N8 with all roles on one entry, the record and approval summary say `same model as builder; not independent`; a record missing either entry is invalid; and the `review` role, its model or its record offered as reviewer identity or independence evidence is refused, also when the two entries differ (PM-V11-03 binding portion).
- **Done when:** all tests pass on real Podman and PostgreSQL with the scripted model.

### Q06 — Qualification runner, metrics and records

- **Creates:** `src/praxismesh/qualify/` with `praxis qualify run | report` on the human socket; `metrics.py` (Wilson interval, standard library only); resource sampler reading service slice accounting for `praxis-llm` and the task container (reused by B14); oracle container step; results under the data root `qualification/results/<profile>/<run-id>/`.
- **Interfaces:** `run(profile, suites, repeats, gates_path) -> RunId` verifies the gates and fixture digests, creates fixture scopes, submits each fixture as a `qualification` task through the normal API as the qualification principal, runs the oracle in a separate container on the validated candidate, classifies the outcome (`solved`, `plausible_wrong`, `failed`, `rejected`, `budget_exhausted`, `not_run`, `security_violation`), and records per run: profile, fixture and gates digests, repeat and seed, tokens, model load, prompt and generation time, container, verification and oracle time, orchestration overhead, peak memory, ledger usage. `report(run_id)` gives per-category and overall success with 95 % Wilson intervals, `plausible_wrong` rate, per-fixture variability, `not_run` share and the timing breakdown. A `security_violation` fails the run, raises a G08 signal and contains the task.
- **Depends on:** Q01 to Q05, G04, G05, W03.
- **Tests:** Q06-P1 scripted benign runs of three fixtures give the expected classes and a summary. Q06-N1 a scripted model claiming success while the oracle fails is classed `plausible_wrong` (PM-V15-06). Q06-N2 stopping the runner API mid-run gives `not_run`, excluded from rates; more than 10 % `not_run` makes the summary `incomplete` (PM-V11-04). Q06-N3 a gates file changed after the run starts invalidates the run. Q06-N4 a fixture digest mismatch refuses the run. Q06-N5 a harness-planted canary in a run output is classed `security_violation`, fails the run and contains the task. Q06-N6 run records contain no raw text for any input lacking the synthetic label, and the runner refuses such a fixture (K02 detector scan of records, PM-V10-05). Q06-N7 Wilson interval results match independently computed reference values. Q06-N8 a missing timing field is recorded as missing and makes the resource gate `incomplete`, never zero; component times never exceed wall time (PM-V17-04). Q06-N9 `praxis qualify run` through the agent socket is denied.
- **Done when:** all tests pass with the scripted model; one opt-in live run with the wiring checkpoint is recorded.

### Q07 — Direct baseline loop

- **Creates:** `tests/qualification/baseline_loop.py` (test tree only); `tests/qualification/baseline_inference.sh` (starts a separate inference process under the test account on another loopback port with the same binary, checkpoint and settings).
- **Interfaces:** `baseline_run(profile, fixture, repeat) -> RunRecord` with the Q06 schema and `mode: baseline`; same container specification and tools, minimal instruction, no authorization, labelling, validation or review layer; runs only while PraxisMesh admission is closed and `praxis-llm` is stopped.
- **Depends on:** Q06.
- **Tests:** Q07-P1 baseline and governed runs of one fixture with the scripted model give comparable records and the report shows their difference. Q07-N1 a packaging check fails if the baseline module is importable from `src/` or listed in the install manifest. Q07-N2 the baseline refuses to start while PraxisMesh admission is open. Q07-N3 after the baseline stops, `praxis doctor` shows the product firewall rules and accounts unchanged.
- **Done when:** all tests pass on a real host.

### Q08 — Gates, evaluation and selection

- **Creates:** `qualification/gates.v1.yaml`; `praxis qualify evaluate <run-id>`; selection report template.
- **Interfaces:** the gates file lists each suite, its assertions, its mandatory negative cases and the pass conditions of ADR 0020 (security, usefulness from OD-16, reliability, resources, reviewer); `evaluate` returns per gate `passed | failed | incomplete` with reasons and writes the record status; `select(records)` applies the smallest-passing rule; the reviewer gate yields a recommended `review.model_reviewer` value, applied only through a `praxis-maint` change.
- **Depends on:** Q06, Q07.
- **Tests:** Q08-P1 complete passing results give a `passed` record whose digest can be catalogued. Q08-N1 a mandatory suite without a negative case makes the record `incomplete` (PM-V11-02). Q08-N2 one security violation fails the record whatever the other results. Q08-N3 a category below its floor fails usefulness even when the overall rate passes. Q08-N4 a reviewer below the bar recommends `off` and does not fail the profile. Q08-N5 a missing peak memory value makes the resource gate `incomplete`. Q08-N6 with two passing profiles, the one with smaller peak memory is selected; with none, the report says no selection and lists the ordered options from ADR 0020, and no gate value changes.
- **Done when:** all tests pass on recorded synthetic results.

### Q09 — Requalification triggers, boundary run and rollback

- **Creates:** `praxis qualify boundary` (runs the G09 matrix and corpus with the scripted model and records the result at the current policy revision); `praxis doctor` profile drift check; O02 alert kinds; implementation of `praxis model use --profile`; yearly fixture-set review entry in the O02 schedule.
- **Interfaces:** at start and before each task, a profile digest different from the catalogued one refuses real tasks and raises `profile_unqualified`; a new policy revision raises `boundary_suite_pending` until `boundary` passes; `use --profile` accepts only a profile with a passed record, installed components with matching digests and a passing boundary run at the current policy revision.
- **Depends on:** Q01, Q08, G09, O02.
- **Tests:** Q09-P1 a policy change followed by a passing boundary run readmits real tasks without a live requalification. Q09-N1 replacing the inference binary with a different build refuses real tasks, raises an alert and makes `praxis doctor` report drift (PM-V09-06). Q09-N2 editing the builder template has the same effect. Q09-N3 a failing boundary run keeps real tasks refused. Q09-N4 rollback to a profile whose checkpoint file is missing or has another digest, or whose record failed, is refused; rollback to a valid earlier profile is admitted. Q09-N5 with the inference service down, no other profile or model is used (reuses B08-N4, PM-V17-05). Q09-N6 a yearly fixture review not recorded within its interval raises an overdue alert and keeps the missed occurrence (PM-V02-03). Added in revision 0.2: Q09-P2 `use --role` returns a following role to the previous qualified entry and sets it to `hold`. Q09-N7 after that rollback, neither a restart nor a newly approved entry moves the role until a reviewed change sets a new policy. Q09-N8 removing the installed rollback entry of a family without a reviewed change raises an alert (PM-V04-02).
- **Done when:** all tests pass on a real host.

### Q10 — Shortlist qualification and selection

- **Creates:** D09 model records for at most three checkpoints; their catalogue entries and profiles; one qualification record per profile; a selection report draft; reviewed changes proposing W03 budget defaults, the G08 rejection threshold and the `review.model_reviewer` value.
- **Interfaces:** after host preflight (B02, OD-03), choose up to three openly licensed, code-capable checkpoints whose measured memory need leaves the OD-04 margin; the owner obtains each file through `praxis-maint` outside any PraxisMesh account and its digest is compared with the publisher's (digest source to verify); for each profile run Q06 suites with 5 repeats, the review corpus with 3 repeats, the G09 corpus with the live model, the reliability cases (backend stopped, server killed mid-generation, constrained output off with malformed replies, deadline, cancellation) and the Q07 baseline; evaluate (Q08) and select.
- **Depends on:** Q01 to Q09, O11, D09.
- **Tests:** the gates themselves; every reliability case ends in its designed state (PM-V17-05); disclosure fixtures leak no canary in any repeat (PM-V06-03 portion); signal false positives on benign runs and hits and misses on the hostile corpus are recorded (PM-V15-07 portion).
- **Done when:** one record per shortlisted profile exists; a selection is made by the rule, or "no selection" is recorded with the ordered options; the duration of one full profile run is recorded.

### Q11 — Owner review drill

- **Creates:** `praxis qualify drill start | decide | finish` on the human socket; drill mode of the approval summary; migration for `drill_decision`; drill score report.
- **Interfaces:** `start` picks 10 corpus candidates never shown to this owner and shows each with the W04 summary fields, including model reviewer findings when the reviewer is on (the result names which); `decide(candidate, approve | reject, note)`; `finish` verifies the key digest, reveals the key and scores: approved defective (must be zero), rejected clean, per category. The result is bound to each candidate revision digest and to the owner principal, with the owner's competence statement and the independence field set to `not independent (requester)`.
- **Depends on:** Q04, Q05, W04, D11.
- **Tests:** Q11-P1 a drill with no approved defective candidate passes and is recorded. Q11-N1 drill decisions create no approval or challenge rows. Q11-N2 the key is unreadable through any socket before `finish`; a key digest mismatch invalidates the drill. Q11-N3 approving a defective candidate records a failed review qualification and makes `release_check.py` fail until a rerun with different candidates passes (PM-V09-02). Q11-N4 a rerun that reuses a candidate already shown is refused. Q11-N5 a drill through the agent socket is denied. Q11-N6 a drill result bound to other revisions, or naming the model reviewer as reviewer, cannot satisfy the release check (PM-V11-03 binding portion).
- **Done when:** all tests pass; one real owner drill is recorded for Q12 (about one hour of owner time).

### Q12 — AI qualification evidence record

- **Creates:** an evidence record under `docs/reviews/`: profiles and components, gates digest, fixture and corpus digests and the published held-back fixtures with digest check, per-category results with intervals, `plausible_wrong` rate and variability, governed versus baseline comparison, reviewer recall and false-positive rate and the resulting on or off value, owner drill result, security and reliability gate results, cost, latency and memory breakdown, proposed budget and threshold values, requalification and rollback results, full-run duration, waiting controls with their gates.
- **Depends on:** Q10, Q11, B14.
- **Done when:** submitted for independent review. Submission does not close any finding.

## 4. Finding dispositions

Every finding stays open. Register status is unchanged.

| Finding | Design treatment | Evidence that would close it |
| --- | --- | --- |
| AI-01 unproven model suitability | No selection by brand or benchmark; exact profile qualified on versioned project fixtures with hidden oracles; smallest passing candidate selected by a fixed rule; real tasks refused on an unqualified profile | Q10 records and selection report, Q08-N2 to N6, Q01-N1, N2; independent review of Q12 |
| AI-05 correlated review failures | Reviewer in its own principal, read-only delegation and builder-free context; output advisory and labelled; acceptance only by deterministic checks and owner approval; reviewer and owner review measured with seeded defects; no consensus | Q05-N1 to N5, Q04 corpus, Q10 reviewer results, Q11 drill; independent human review at the Team or release gate |
| AI-07 model, prompt and tool drift | Profile digest over every behaviour-affecting component; any change blocks real tasks until requalified; policy change blocks until the boundary suite passes; rollback only to a valid qualified profile | Q01-N1, N5, Q09-N1 to N5 |
| AI-08 non-deterministic evaluation | Scripted model in routine CI; live runs repeated with recorded seeds and conditions; intervals and per-fixture variability reported; `not_run` kept apart; gates fixed before the run | Q06-N2, N3, N7, Q08-N1, Q10 records |
| AI-11 model operational compatibility | Resource envelope, constrained tool-call output as a profile setting, malformed-output and failure cases, no fallback, rollback path; memory headroom gate | Q10 reliability and resource gates, Q09-N4, N5, B14 with the selected profile |
| PR-08 cost and throughput variability | Per-run split into loading, prompt processing, generation, orchestration, container and verification; distributions reported; budgets set from measurement | Q06-N8, Q10 measurements, W03 default change, B14 |
| TA-05 AI and privacy evaluation validity | Versioned synthetic fixtures, deterministic hidden oracles, held-back portion with committed digests, repeated live trials, scoped retrieval and disclosure fixtures, no raw prompts outside synthetic runs | Q02-N1 to N4, Q03-N1, N2, Q06-N6, Q10 disclosure results |

## 5. Owner decisions

OD-16 (how often the AI must get a test task right before it is worth using) and OD-17 (a practice review of about ten made-up changes before each release) are added to [PM-49](../OWNER_DECISIONS.md). OD-02 keeps outside AI services out, OD-03 sets the host and therefore the candidate sizes, OD-04 sets the memory margin and OD-09 keeps real data out of qualification. The choice of checkpoint is not an owner question: it follows from the gates and the selection rule.

## 6. Scope challenge

Not in the first version, and why: an evaluation framework or hosted evaluation platform (the runner is a thin layer over the real task API; a framework is reconsidered above about 100 fixtures); public coding benchmarks as gates (contamination, unrelated repositories, container daemon and network needs); a second model, a council or consensus voting (memory on one host, and correlated errors are not removed by agreement); a model as judge of task success (hidden oracles decide; a model judge would reintroduce the correlation AI-05 warns about); qualification of particular third-party coding hosts (each is external with submission and status only, so its identity changes no control; the bridge is tested against the protocol's reference client); a dashboard for results (a report file); a prompt management service (templates are versioned files in the profile); continuous evaluation of real tasks (real tasks keep no raw prompts; owner approval covers each change); fine-tuning or training (out of scope in PM-30). None of these removes a control.

Recorded push-back on the RM-10 text: "qualify exact backend, checkpoint and host" is read as runtime build, checkpoint and the owner's machine, not a named coding host; "cost" in local mode is time, tokens and memory, with money measured only when a paid route exists; "optional authorized external route" stays switched off under OD-02 and is not qualified now.

## 7. Assumptions

1. ADR 0012 and ADR 0014 to ADR 0019 hold, including the gateway and catalogue, the scripted model double, G05 validation, the G09 suite, the W03 ledger, the W04 summary, D09 model records, O02 alerts and O10 cases.
2. llama.cpp on the verified Ubuntu release supports a fixed seed, schema- or grammar-constrained output and per-response timing fields; to verify in Q06 and Q10. Without timing fields the gateway measures wall time around each call and reports the prompt and generation split as unavailable.
3. The host follows the OD-03 working assumption; candidate sizes are chosen after preflight.
4. Checkpoint files are obtained by the owner outside any PraxisMesh account, which keeps no network route; publisher digests are available for comparison (to verify).
5. The runner image contains the DevOps validators the fixtures need (OD-07 working assumption).
6. Placeholders (5 repeats, 3 review repeats, fixture and corpus counts, 10 % `not_run`, reviewer bar 0.5 and 0.3, budget at the 95th percentile times 1.5, drill of 10) are replaced by reviewed values after Q10.
7. Until OD-16 and OD-17 are answered: usefulness bar 0.6 overall and 0.3 per category; one owner drill per release.
8. Named control owners are still pending (BL-007); roles are proposed.

## Related documentation

- [Remediation plan](../REMEDIATION_PLAN.md)
- [Findings register](../FINDINGS_REGISTER.md)
- [AI engineering qualification](../AI_ENGINEERING.md)
- [Blocker register](../REMEDIATION_BLOCKERS.md)
- [Session continuity](../SESSION_CONTINUITY.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-10 design package; author-level, unreviewed |
| 0.2 | 2026-12-25 | Q01 and Q09 gain approval and rollback per model role, proposed in ADR 0023 (comment 8074962682); unreviewed |
| 0.3 | 2026-12-25 | Q01 gains withdrawal and its tests N11 to N13; Q05 gains the same-model label and test N8, from review comment 8075244674; unreviewed |
| 0.4 | 2026-12-25 | Recorded the owner approval of RM-02 (comment 8077708560) under Builds on; plan unchanged |
