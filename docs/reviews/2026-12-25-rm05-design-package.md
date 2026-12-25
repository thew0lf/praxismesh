# RM-05 Design Package: Task Consistency, Approvals and Resource Controls

| Document control | Value |
| --- | --- |
| Identifier | PM-REV-024 |
| Revision | 0.1 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; author-level; unreviewed; no acceptance, approval or test result claimed |
| Package | [RM-05](../REMEDIATION_PLAN.md#rm-05--task-consistency-approvals-and-resource-controls) |
| Decision | [ADR 0016](../adr/0016-task-state-approval-effect-reconciliation.md) (Proposed) |
| Builds on | [PM-REV-021](2026-12-25-rm02-design-package.md) with [ADR 0012](../adr/0012-minimal-single-host-topology.md), [PM-REV-022](2026-12-25-rm03-design-package.md) with [ADR 0014](../adr/0014-identity-scope-ownership-isolation.md), and [PM-REV-023](2026-12-25-rm04-design-package.md) with [ADR 0015](../adr/0015-governed-agent-execution-tool-model-access.md) (all proposed, unreviewed) |

## Purpose and scope

Give the owner what is needed to approve the RM-05 decision and give a developer what is needed to start building: the applicable controls, an ordered build plan and a disposition for each of the ten RM-05 findings and the three primary risk records. Scope is the first version as defined by RM-02 to RM-04: one owner, one Ubuntu host, synthetic data, local model only, and one protected effect, publication of a validated change to the simulated local Git target. It builds on [PM-19](../ARCHITECTURE_CONTRACTS.md#task-state-and-external-effects), [PM-04](../ORCHESTRATION.md) and [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and does not restate them.

## 1. Recommendation

Keep task state in the PostgreSQL database that ADR 0012 already uses, and make the database itself refuse illegal or stale changes: a versioned table of allowed transitions enforced by a trigger, a version number checked on every update, and an append-only transition record written in the same transaction. Treat each protected effect as an operation whose intent and evidence are committed before anything happens, executed with Git's compare-and-swap ref update, and reconciled by reading the target ref after a crash instead of retrying blindly. Let only the owner approve, through a separate approval account that requires the owner's password each time, and bind each approval to a server-built digest of exactly what will happen; consume it once. Reserve token and step budgets with conditional updates so parallel calls cannot overspend. Validate every interface input against a versioned JSON Schema with size limits, and return only closed, redacted error codes. No workflow engine, event bus or new service. Reasons and the comparison are in ADR 0016.

## 2. Controls that apply to this decision

Only first-version needs are listed. "Portion" means the part of the PM-V case that the first version can exercise; the rest waits for the gate in the next table. All verification cases are planned and unexecuted. Framework links per subcontrol are in PM-45 and are not repeated.

### Applicable to the first version

| Subcontrol | Verification | What the first version must show | Build task | Qualifying package |
| --- | --- | --- | --- | --- |
| PM-C15-01 Governed workflow (parent) | PM-V15-01 | Malformed input, replay, stale approval, changed artifact and unauthorized action rejected; uncertain outcome reconciled without blind retry | W01 to W08 | RM-05 |
| PM-C15-02 Typed task and revision contract | PM-V15-02 (task contract portion) | Malformed task, unknown field, non-hexadecimal or short base revision and changed input digest rejected; valid typed task stored with its input digest | W02 | RM-05 (injection portion RM-04) |
| PM-C15-04 Action-bound human approval | PM-V15-04 | Replay, changed target, changed candidate, changed policy revision, expired approval, approval by an agent or through a socket other than the approval socket, and approval after the approver lost `approve` cannot authorize the effect; a valid approval authorizes exactly one | W04, W05, W08 | RM-05 |
| PM-C15-05 Durable state and uncertain effects | PM-V15-05 | Duplicate delivery and crash after effect with lost acknowledgement end with one ref update, no blind replay and a reconciled record | W01, W05, W06, W08 | RM-05 |
| PM-C15-06 Outcome validation and independent release | PM-V15-06 (published revision portion) | Published ref equals the approved candidate hash; a mismatch is recorded as a failed operation | W05 | RM-05 / RM-10 |
| PM-C10-07 Evidence availability and trustworthy time | PM-V10-07 (intent and crash portion) | Audit store failure denies a new protected effect; crash after effect is reconciled; the incident record is kept | W05, W06 | RM-05 / RM-09 |
| PM-C10-02 Event contract and attribution | PM-V10-02 (transition, approval and operation portion) | Every transition, approval and operation record carries actor, delegation, scope, cause, operation ID, policy revision, versions and result; a record missing a field is rejected | W01, W04, W05 | RM-08 |
| PM-C17-01 Resource and capacity (parent) | PM-V17-01 | Overload rejected or queued safely; no overshoot from concurrent reservations; no cross-scope starvation | W03, W07, W08 | RM-05 |
| PM-C17-02 Resource budget and admission | PM-V17-02 (per-call ledger portion) | Parallel model-call reservations never exceed the task or scope budget; unknown budget kind denied; settlement refunds unused tokens | W03 | RM-02 / RM-05 |
| PM-C17-03 Backpressure and bounded execution | PM-V17-03 (interface and release portion) | Oversized request, rate limit and full queue rejected with a retryable code; reservations released on cancel, failure and worker loss | W02, W03, W06, W07 | RM-02 / RM-05 |
| PM-C05-05 Elevation and segregation of duties | PM-V05-05 (self-approval portion) | The executing agent and the control-plane account cannot create or consume an approval for their own action; the approval account cannot do anything else | W04 | RM-03 / RM-05 |
| PM-C01-04 Accountable authority and delegation | PM-V01-04 (protected action portion) | Self-approval and an approval under a revoked delegation or grant are rejected; approval history is kept | W04 | RM-08 |
| PM-C05-06 Revocation and entitlement reconciliation | PM-V05-06 (approval portion) | Revoking the approver's `approve` grant, cancelling the task, containment and restore all make outstanding approvals unusable | W04, W08 | RM-03 |
| PM-C09-02 Secure change | PM-V09-02 (changed revision and missing test portion) | A changed candidate revision or a candidate without a passing fresh verification run cannot be approved or published | W04, W05 | RM-07 (seeded-defect review RM-10) |
| PM-C04-05 Configuration provenance | PM-V04-05 (configuration schema portion) | Configuration without a known `schema` version or with unknown keys is rejected; migration from the previous version is recorded | W07 | RM-07 |
| PM-C06-03 Retrieval and derivatives | PM-V06-03 (error response portion) | Error responses and status output contain no synthetic canary, credential, SQL, path or other tenant's identifiers | W02, W07 | RM-06 |
| PM-C07-03 Secret reference and scoped issuance | PM-V07-03 (no passthrough portion) | The bridge and API accept and forward no caller token; an approval identifier alone authorizes nothing | W04, W07 | RM-04 |
| PM-C13-03 Isolated restoration | PM-V13-03 (operation portion) | After restore, unconsumed approvals are void, `in_flight` operations become `uncertain` and are reconciled before any new effect | W08 | RM-09 |

Topology intents completed together with RM-02, RM-03 and RM-04: PM-VTOP-03 and PM-VTOP-04 (task, approval and effect portions), through W08.

### Controls that wait, and their gate

Waiting never means waived; each blocks the named gate until verified.

| Control | Why it waits | Gate |
| --- | --- | --- |
| PM-C05-04 MFA for approval | The first version has one local owner and a password per approval through a separate account (A1); a security key is optional (OD-08) | Before any network listener, Team mode (OD-06) or real protected publication |
| PM-C15-04 and PM-C09-02 independent reviewer distinct from the requester | One owner; an independent reviewer and seeded-defect qualification are RM-10 | Team mode, or affected release acceptance |
| PM-C10-03 expected population and completeness; PM-C10-04 integrity anchors | Evidence design is RM-08 and RM-09; the first version records intent before effect and keeps history append-only | Before real protected publication |
| PM-C13-01 full restore with measured RPO and RTO | Recovery objectives are RM-09; W08 covers the reconciliation part | RM-09 build tasks |
| PM-C10-07 clock drift detection | One host clock; drift detection is RM-09 | RM-09 build tasks |
| Reconciliation of real Git host calls (pull request creation) | Only the simulated target exists | Real publication gate (RM-07) |
| PM-C05-02 token issuer, audience and expiry; versioned plugin contract | No tokens and no plugin system | First network listener, external integration or approved plugin |
| PM-C17-04 measured capacity | Measured in RM-02 B14; RM-05 placeholders are replaced by measured values (OD-04) | RM-02 B14 and OD-04 |

## 3. Build plan

Same repository layout, test conventions and pre-condition as PM-REV-021 section 3. Test IDs are `W<task>-P<n>` (positive) and `W<task>-N<n>` (negative). Concurrency and crash tests run against real PostgreSQL, real worker processes killed with `SIGKILL`, real Podman and a real bare Git repository; no mock replaces the database, the target or the process boundary. No task has been started.

### Combined order with RM-02, RM-03 and RM-04

B01 → B02 → B03 → I01 → I02 → I09 → I03 → B04 + I04 → I05 → **W01 → W02** → B05 → **W03** → I06 → B10 → B06 → B08 → B07 → G01 → G02 → G03 → B09 → I07 → G04 → B11 → G05 → G06 → **W04 → W05 → W06** → B12 → I08 → G07 → **W07** → G08 → B13 → I10 → I11 → I12 → **W08** → G09 → B14 → I13 → G10 → **W09** → B15.

W01 and W02 can start as written once I05 and B04 are done.

### Changes to earlier tasks

| Task | Change | Reason |
| --- | --- | --- |
| B02 | Add account `praxis-approve` and group of the same name; install the `sudoers` fragment for the approval helper; doctor checks from W04 | Separate approval channel (A1) |
| B04 | Third socket `/run/praxis/approve.sock`, mode 0660, group `praxis-approve`; request validation, size limit and error envelope from W02 | Approval channel; bounded, typed interface |
| B05 | Task table comes from W01; `admit` performs `submitted → queued` through the transition function in the admission transaction; reservations use the W03 ledger; an expired lease on a job without an operation ends the task `failed` with reason `worker_lost` (B05-N4 still asserts no re-run) | One state authority; only effects become uncertain |
| B10 | Audit record types for approval creation, consumption and denial, operation intent and outcome | Attributable effect evidence |
| B11 | `publish(candidate, approval_ref)` is replaced by `operations.begin` and `operations.execute`; the simulated target supports compare-and-swap ref update and `observe` | Intent before effect, reconciliation |
| B12 | Adds `praxis task cancel` and `praxis task retry`; `praxis approve` is not an API call on the human socket but runs the W04 helper | Cancellation and retry semantics; approval channel |
| B13 | Restore voids unconsumed approvals and marks `in_flight` operations `uncertain` (tested in W08) | No resurrection of approvals or blind retry after restore |
| I01 | `principal_binding.method` adds `sudo_approve` (socket `approve`, peer account `praxis-approve`, invoking user ID) | Approval caller resolution |
| G04 | Token reservation per model call through W03 instead of a per-task counter | Atomic per-call budget (PA-07) |
| G05 | Candidate stores `candidate_digest` (commit hash and patch SHA-256) and the verification result digest used in the approval subject | Approval binding to artifact and verification |
| G08 | Containment voids outstanding approvals and blocks `operations.begin`; release does not revive voided approvals | Containment covers protected effects |

### W01 — Task record, state machine and transition record

- **Creates:** migrations for `task`, `task_transition_rule`, `task_event`; trigger `task_guard`; `src/praxismesh/tasks/state.py`; `tests/integration/tasks/test_state.py`.
- **Interfaces:** `task` columns: `tenant_id`, `id`, `scope_id`, `submitter_principal_id`, `delegation_id`, `kind`, `contract_version`, `input_digest`, `base_revision`, `requested_effect`, `state`, `state_reason`, `version`, `attempt`, `cancel_requested`, `deadline`, times. `transition(ctx, task_id, expected_version, to_state, cause, reason) -> Task | Conflict | IllegalTransition`. Transition table version 1 (from: to):
  - `submitted`: `queued`, `rejected`
  - `queued`: `running`, `canceled`, `denied`, `suspended`
  - `running`: `validating`, `failed`, `budget_exhausted`, `denied`, `canceled`, `suspended`
  - `validating`: `completed`, `awaiting_approval`, `failed`, `canceled`, `suspended`
  - `awaiting_approval`: `publishing`, `canceled`, `suspended`
  - `publishing`: `published`, `needs_reconciliation`, `awaiting_approval`, `failed`
  - `needs_reconciliation`: `published`, `awaiting_approval`, `failed`
  - `suspended`: `queued`, `awaiting_approval` (only when a validated candidate exists), `canceled`
  - `failed`, `budget_exhausted`: `queued` (retry; increments `attempt`)
  - `completed`, `published`, `denied`, `canceled`, `rejected`: none

  `task_event`: `tenant_id`, `task_id`, `version`, `from_state`, `to_state`, `cause`, `reason`, `actor_principal_id`, `delegation_id`, `policy_revision`, `correlation_id`, `event_schema` (`task_event.v1`), time. Runtime role: `INSERT` and `SELECT` only. Row security and composite tenant keys per ADR 0014 (I05 check covers the new tables).
- **Depends on:** I02, I03, I05.
- **Tests:** W01-P1 every allowed pair succeeds and writes one `task_event` row with all fields. W01-N1 exhaustive: every pair not in the table is rejected by the function and, when attempted with a direct `UPDATE`, by the trigger. W01-N2 two concurrent transitions with the same expected version: exactly one succeeds, the other gets `conflict`; repeated 200 times. W01-N3 an update that changes `state` without incrementing `version` is rejected by the trigger. W01-N4 `UPDATE` or `DELETE` on `task_event` as the runtime role is denied. W01-N5 a terminal task cannot change state. W01-N6 a `task_event` row missing actor, cause or policy revision is rejected (PM-V10-02). W01-N7 a transition attempted with a context of another tenant affects no row.
- **Done when:** all tests pass on real PostgreSQL with concurrent clients.

### W02 — Task submission contract, request limits and error envelope

- **Creates:** `contracts/api/v1/task-submit.request.json`, `task.response.json`, `error.json`; `src/praxismesh/contracts/` (schema loading, validation, canonical JSON and digest); `src/praxismesh/api/errors.py` (closed code list); request middleware in `src/praxismesh/api/`.
- **Interfaces:** task submission fields: `kind` (`software_change`, `config_change`), `scope_id`, `repository_id`, `base_revision` (40 or 64 lowercase hexadecimal characters), `instruction` (at most 32 KiB), `acceptance` (argument vectors, at most 20, each at most 1 KiB), `requested_effect` (`none` or `publish_branch`), optional `limits` (each at most the configured maximum). `input_digest = sha256(canonical_json(validated request))`. Canonical JSON: sorted keys, no insignificant white space, UTF-8, strings, integers, booleans, arrays and objects only. Middleware: body limit 256 KiB (placeholder), schema validation before the handler, correlation ID on every response, redaction filter (ADR 0015 G06) on messages. Error envelope `{code, message, correlation_id, retryable}`; codes: `invalid_request`, `payload_too_large`, `unsupported_version`, `not_found`, `denied`, `conflict`, `illegal_transition`, `rate_limited`, `queue_full`, `budget_exhausted`, `dependency_unavailable`, `approval_invalid`, `outcome_uncertain`, `internal`.
- **Depends on:** B01, B04, W01.
- **Tests:** W02-P1 a valid submission creates a `submitted` task with the expected input digest. W02-N1 unknown field rejected. W02-N2 body above the limit rejected with `payload_too_large` before parsing completes. W02-N3 wrong type, over-long instruction and too many acceptance commands rejected. W02-N4 short, upper-case or non-hexadecimal base revision rejected. W02-N5 a limit above the configured maximum rejected. W02-N6 canonical digest test vectors: key order and white space do not change the digest; any value change does; a floating-point number is rejected. W02-N7 an internal exception returns `internal` with a correlation ID and no stack trace, SQL, file path or synthetic canary (PM-V06-03 portion). W02-N8 a scope of another tenant returns `not_found`, identical to a missing scope.
- **Done when:** unit and API tests pass; schema files are pinned by the contract snapshot used in W07.

### W03 — Budget ledger and per-call reservation

- **Creates:** migration for `budget_ledger` (per task and per scope rows) and `budget_reservation`; `src/praxismesh/jobs/budget.py`; changes to B05 `admit` and G04 model calls.
- **Interfaces:** `reserve(task_id, kind, amount) -> ReservationId | Exhausted`, implemented as `UPDATE budget_ledger SET reserved = reserved + :amount WHERE ... AND limit - used - reserved >= :amount` in the caller's transaction; `settle(reservation_id, actual)` moves the actual amount to `used` and returns the rest; `release_task(task_id)` on every terminal transition; kinds: `tokens`, `steps`, `commands`; wall-clock deadline stored on the task; scope rows: daily tokens, running tasks, queued tasks. `retry_no_effect(fn, policy)` retries only errors classified retryable without effect, at most three attempts with backoff, each with a new reservation.
- **Depends on:** B05, W01.
- **Tests:** W03-P1 a model call reserves, settles and refunds the unused part. W03-N1 50 concurrent reservations against a remaining budget of 10 units grant exactly 10 and never exceed the limit (PM-V17-02). W03-N2 a call whose actual use exceeds its reservation is stopped at the reservation (reuses B08-N5). W03-N3 lowering a task's limit mid-task applies at the next reservation. W03-N4 an unknown kind is denied. W03-N5 a scope that exhausts its daily tokens cannot admit new tasks, while another scope still admits (no cross-scope starvation). W03-N6 cancel, failure and `budget_exhausted` each release all open reservations; a sum check over the ledger matches the reservation rows. W03-N7 `retry_no_effect` refuses an operation marked effectful.
- **Done when:** all tests pass on real PostgreSQL with concurrent clients.

### W04 — Approval records and owner confirmation channel

- **Creates:** migration for `approval`; `src/praxismesh/approvals/`; `deploy/sudoers/praxis-approve`; helper `praxis-approve-helper` installed outside any user-writable path; `praxis approve <task> [--valid-for 30m]` and `praxis approval revoke <id>`; doctor checks.
- **Interfaces:** `subject_for(task) -> ApprovalSubject` built by the server from its records (schema `approval-subject.v1`: tenant, scope, task, input digest, action, target repository, ref `praxis/<task-id>`, expected old value `absent`, candidate digest, base revision, verification result digest, policy revision, approver, expiry); `create(ctx_approve, task_id, valid_for) -> Approval(id, subject_digest, expires_at)` accepted only on the approval socket from a principal resolved through binding `sudo_approve` and holding `approve`; `verify_and_consume(approval_id, subject, operation_id)` as one conditional update (`consumed_at IS NULL AND revoked_at IS NULL AND expires_at > now()`); `void_for_task(task_id, reason)`. Validity between 5 minutes and 24 hours, default 30 minutes. The helper prints the server's subject summary (target, ref, candidate hash, files changed, verification result, expiry) and asks for confirmation.
- **Depends on:** I01, I03, I04, B04, G05.
- **Tests:** W04-P1 the owner approves through the helper after entering the password; one approval with the expected subject digest is stored and audited. W04-N1 an approval request on the human or agent socket is denied. W04-N2 the owner account executing the helper directly, without `sudo`, cannot open the approval socket. W04-N3 an agent principal, or a principal without `approve`, cannot create an approval (PM-V05-05, PM-V01-04). W04-N4 an approval for a task with no validated candidate is refused. W04-N5 `praxis doctor` fails when the approval command can run without a password, when credential caching applies to it, when any account other than `praxis-approve` belongs to the `praxis-approve` group, or when the helper or `sudoers` fragment is writable by a non-root account (exact `sudo` behaviour on the verified release to verify). W04-N6 revoking the approver's `approve` grant, cancelling the task and containment each make an unconsumed approval unusable (PM-V05-06 portion). W04-N7 a request carrying a principal, tenant or approver field different from the resolved one is denied.
- **Done when:** all tests pass on a real host with the `sudo` rule installed; the password prompt is exercised through a pseudo-terminal in the test harness.

### W05 — Operation records and protected effect protocol

- **Creates:** migration for `operation`; `src/praxismesh/operations/` (`begin`, `execute`); `EffectTarget` port; compare-and-swap support and `observe` in the simulated Git target (B11).
- **Interfaces:** `begin(ctx, task_id, approval_id) -> Operation | Denied(code)`: in one transaction rebuild the subject, compare digests, `verify_and_consume`, insert the operation (`intended`, `operation_id`, `subject_digest`, `target`, `expected_old`, `new_commit`, `attempt = 0`), record intent through the audit writer, transition the task to `publishing`. `execute(operation_id)`: set `in_flight` with a lease, call `EffectTarget.apply(op) -> Applied | NotApplied | Unknown`, record the outcome, read back the ref and compare with `new_commit`. `EffectTarget.observe(op) -> Applied | NotApplied | Conflict | Unknown`. Operation states: `intended`, `in_flight`, `succeeded`, `not_applied`, `uncertain`, `conflict`, `abandoned`. Unique constraint: one operation per approval. Simulated target: Git push of the commit to `refs/heads/praxis/<task-id>` with an expected-absent lease and atomic update (exact options to verify).
- **Depends on:** W04, B10, B11, W01.
- **Tests:** W05-P1 an approved candidate is published once; the published ref equals the approved candidate hash (PM-V15-06 portion); audit intent precedes the target's receipt. W05-N1 the same approval used twice: the second `begin` is denied and audited (replay). W05-N2 changing the candidate, target ref, base revision or policy revision after approval makes `begin` deny with `approval_invalid` (PM-V15-04). W05-N3 an expired approval is denied. W05-N4 with the audit insert grant revoked, `begin` commits nothing and the target receives nothing (PM-V10-07, reuses B10-N4). W05-N5 a second `execute` of a succeeded operation performs no second write. W05-N6 a target ref that already exists with another commit gives `conflict`; nothing is overwritten; the task becomes `failed`. W05-N7 a target that applies the update and then drops the connection gives `uncertain`, never `not_applied`, and no automatic retry. W05-N8 two concurrent `begin` calls on one approval: exactly one operation exists. W05-N9 an approval identifier supplied in model output or an outbox is never passed to `begin` (reuses G05-N8).
- **Done when:** all tests pass on real PostgreSQL and a real bare Git repository.

### W06 — Reconciler, crash recovery, cancellation and retry

- **Creates:** `src/praxismesh/operations/reconcile.py`; start-up and periodic reconciliation (interval 60 seconds, placeholder); `praxis reconcile [--operation <id>]`; cancellation and retry handling in `src/praxismesh/tasks/`.
- **Interfaces:** `reconcile_once() -> Report`: expired `in_flight` leases become `uncertain`; for each `uncertain` operation call `observe`; `Applied` → `succeeded`, task `published`; `NotApplied` with approval unexpired, candidate and target unchanged and `attempt < 3` → `execute` again under the same operation ID; `NotApplied` otherwise → `abandoned`, task `awaiting_approval`; `Conflict` → `conflict`, task `failed`; `Unknown` → stays `uncertain`, task `needs_reconciliation`. Expired job leases with no operation → task `failed` (`worker_lost`) after the orphan container sweep (G01), reservations released. `cancel(task)`: before `publishing` transitions to `canceled`, destroys any container, releases reservations and voids approvals; during `publishing` or `needs_reconciliation` sets `cancel_requested` and is applied once the outcome is known, recording whether the effect happened. `retry(task)` from `failed` or `budget_exhausted` only.
- **Depends on:** W05, W03, G01.
- **Tests:** W06-P1 a clean run leaves nothing to reconcile. W06-N1 worker killed after the intent commit and before the push: reconciliation observes `NotApplied` and publishes exactly once. W06-N2 worker killed after the target applied the update and before the outcome was recorded: reconciliation observes `Applied`, records success and performs no second write (PM-V15-05). W06-N3 worker killed while the task is `running`: the task ends `failed` with `worker_lost`, the container is removed, reservations are released, nothing re-runs. W06-N4 target unreachable during reconciliation: the operation stays `uncertain`, the task shows `needs_reconciliation` in `praxis status`, no retry occurs. W06-N5 cancel during `publishing` with a successful push: the task ends `published` with `cancel_requested` recorded and a status message that the effect was not reversed. W06-N6 cancel during `awaiting_approval` voids the approval; a later `begin` with it is denied. W06-N7 `retry` from `published`, `completed` or `canceled` is refused with `illegal_transition`. W06-N8 three not-applied attempts end as `abandoned` and require a new approval.
- **Done when:** all tests pass with real processes, PostgreSQL, Podman and the bare Git target.

### W07 — Interface, configuration and event contract coverage

- **Creates:** schemas for every remaining `/v1` endpoint, the bridge tool messages (`contracts/bridge/v1/`), the configuration file (`contracts/config/v1.json`) and each `task_event` type; `tests/contract/test_snapshots.py`; `praxis config check | migrate`; per-principal submission rate limit.
- **Interfaces:** list endpoints return at most 100 items per page with an opaque cursor; submission rate limit 10 per minute per principal (placeholder) returning `rate_limited`; queue depth from B05 returning `queue_full`; configuration requires `schema: 1`; `config migrate` writes a new file and a record of the change, never edits in place silently; bridge forwards no headers, tokens or environment values to the API and returns only schema-valid responses; within `/v1` only additive response changes; the snapshot test fails when a published schema file changes without a new version directory.
- **Depends on:** W02, B12, G07.
- **Tests:** W07-P1 every endpoint and bridge tool validates a recorded valid example. W07-N1 a changed published schema without a version change fails the snapshot test. W07-N2 configuration without `schema`, with an unknown version or with an unknown key prevents start (PM-V04-05 portion, extends B04-N3). W07-N3 the eleventh submission within a minute returns `rate_limited`; another principal is unaffected. W07-N4 a page size above 100 is rejected. W07-N5 a bridge request carrying an `Authorization` header or token field is rejected, and nothing is forwarded (PM-V07-03 portion). W07-N6 a `task_event` row with an unknown `event_schema` is rejected. W07-N7 a response from a newer server with an extra field is accepted by the current CLI.
- **Done when:** all contract tests pass in the routine suite.

### W08 — Concurrency, fault and recovery suite

- **Creates:** `tests/consistency/` matrix runner; crash barriers implemented in the test target and test harness only (the product contains no fault-injection switch); collection check that fails when a test marked `consistency` replaces PostgreSQL, the Git target or the worker process with a test double.
- **Interfaces:** matrix of action (transition, claim, reserve, approve, begin, execute, cancel, retry, reconcile, contain) by condition (concurrent duplicate, stale version, process kill at each named barrier, target timeout, audit store failure, expired approval, revoked grant, restore from an export taken mid-operation, interrupted migration).
- **Depends on:** W01 to W07, B13, I09, I10, G08.
- **Tests:** every cell has an expected outcome and is asserted. Includes: two concurrent `cancel` and `claim` calls end in one consistent state; `contain --all` during `begin` either commits the operation before containment or denies it, never both; restore from an export taken while an operation was `in_flight` voids unconsumed approvals and reconciles the operation before any new effect (PM-V13-03 portion); restore never re-enables a consumed or voided approval; a migration interrupted between files leaves tasks and operations readable and the reconciler working after rerun (reuses I09-N3).
- **Done when:** the full matrix passes on a fresh virtual machine; results are handed to RM-09 and RM-11.

### W09 — Task consistency evidence record

- **Creates:** an evidence record under `docs/reviews/`: transition table version and digest, W01 exhaustive test output, W08 matrix results, approval and operation record samples (redacted), reconciliation reports for each crash barrier, budget ledger sum checks, contract snapshot digests, measured transition and approval overhead from B14.
- **Depends on:** W01 to W08, B14.
- **Done when:** submitted for independent review. Submission does not close any finding.

## 4. Finding dispositions

Every finding and risk stays open. Register status is unchanged.

| Finding | Design treatment | Evidence that would close it |
| --- | --- | --- |
| PA-04 retry, cancellation and approval without a precise side-effect boundary and reconciliation contract | Operation records with intent committed before effect; approval bound to a server-built subject digest; compare-and-swap effect; reconciliation by `observe`; cancellation never claims reversal | W04, W05, W06 results; W08 crash and replay cells; W09 record |
| PA-07 concurrent model calls racing budgets or outdated policy | Per-call conditional reservation; settlement and release; policy and catalogue revision re-read at every step (ADR 0015 G03-N9) | W03-N1 to W03-N6; G03-N9; W08 concurrent reserve cells |
| PA-10 event, extension, asynchronous delivery and compatibility contracts | Transition record as the only event stream with versioned types; no bus, no plugin system; versioned JSON Schemas with snapshot tests and an additive-only rule inside `/v1` | W07 results; W01-N6; plugin contract at its gate |
| SE-04 action-bound approval and side-effect reconciliation (critical) | As PA-04, plus a separate approval account and password per approval, single consumption and voiding on cancel, containment, revocation and restore | W04, W05, W06, W08 results; OD-08 answer recorded; independent review; PM-C05-04 at its gate |
| AI-06 unbounded agent loops and cost | Step, command, token and wall-clock budgets reserved outside the model; per-call reservation; `budget_exhausted` ends the task and releases resources | W03 results; G04-N5; W08 |
| SW-02 task lifecycle and transaction invariants | One table of legal transitions enforced by trigger, version check, append-only history in the same transaction, exhaustive transition tests | W01 results; W06; W08 |
| SW-05 API, plugin and configuration contracts | Typed schemas with size limits, closed error codes, configuration schema version and migration, unknown keys rejected; no plugin interface | W02 and W07 results |
| SW-06 failure handling and observable correctness | Closed error taxonomy with retryable flag; only no-effect failures retried; uncertain outcomes reconciled; redacted errors with correlation IDs | W02-N7, W03-N7, W05-N7, W06 results |
| PR-02 concurrent task resource exhaustion | Admission and queue limits (B05), per-scope ledgers, rate limit, body and page limits, container limits (ADR 0015) | W03-N5, W07-N3/N4, B05 results; PR-01 measurements in B14 |
| TA-04 state, migration and recovery verification | Real-process crash barriers, concurrency matrix, restore and interrupted migration cells; collection check against test doubles | W08 matrix and collection check; I09 and I12 results; W09 record |
| SR-06 stale approval, replay or mismatched parameters (risk record) | Subject digest, expiry, single consumption, voiding rules | W04, W05-N1 to N3, W05-N8 |
| SR-10 forged integration or delegated authorization beyond audience (risk record) | No tokens accepted or forwarded; peer-credential callers; broker credentials audience-bound (ADR 0015); approval identifiers authorize nothing alone | W07-N5, W05-N9, G06-N2; token controls at their gate |
| SR-12 automated requests, agents or indexing exhausting compute or budgets (risk record) | As PR-02 and AI-06 | W03, W07-N3, B05, G04-N5 |

## 5. Owner decisions

OD-08 (how the owner confirms a publication) is added to [PM-49](../OWNER_DECISIONS.md). OD-04 already covers the measured limits that replace the placeholders above.

## 6. Scope challenge

Not in the first version, and why: Temporal or DBOS (one host, one worker, no long timers; the database already gives one authority); NATS or another event bus and an outbox relay (no second consumer); a state machine library (the transition table is data and is enforced by the database); Pydantic or gRPC beside JSON Schema (one validator is enough); Hypothesis (the state space is enumerated exhaustively); automatic compensation or saga logic (reversal is a new approved operation); an approval web page, mobile push or multi-approver quorum (one owner; the terminal helper suffices); signed approvals with a key infrastructure (the password through a separate account meets the requirement; a security key is the upgrade path); a distributed rate limiter or Redis (one process); an OAuth token service for integrations (no tokens in the first version); cost accounting for paid providers (local model only, OD-02). None of these removes a control: each control they would serve is either met by the simpler mechanism or listed in section 2 as waiting for the gate that introduces the need.

## 7. Assumptions

1. ADR 0012, ADR 0014 and ADR 0015 hold, including the `praxis` and `praxis-maint` accounts, the two existing sockets, agent principals without `approve` and the broker validation and fresh verification run.
2. The Ubuntu release's `sudo` supports a per-command rule that always requires the invoking user's password with no cached credentials, and records the invoking user ID for the target command; to verify in W04, with a doctor check either way.
3. The owner's account does not hold a broader `sudo` rule without a password; if it does, W04-N5 fails and the owner must change it before approvals work.
4. Git on the verified release supports an atomic push with an expected-absent lease to a local bare repository; to verify in W05.
5. Only one protected effect exists in the first version (publication to the simulated target).
6. One running task at a time (OD-04 working assumption); W03 and W08 test higher concurrency anyway.
7. Placeholder values (approval validity 30 minutes, body limit 256 KiB, instruction limit 32 KiB, 100 items per page, 10 submissions per minute, 3 attempts, 60-second reconciliation interval) are replaced by measured or reviewed values under B14 and OD-04.
8. Until OD-08 is answered: password per approval, no security key.
9. Named control owners are still pending (BL-007); roles above are proposed.

## Related documentation

- [Remediation plan](../REMEDIATION_PLAN.md)
- [Findings register](../FINDINGS_REGISTER.md)
- [Security risk register](../SECURITY_RISK_REGISTER.md)
- [Blocker register](../REMEDIATION_BLOCKERS.md)
- [Session continuity](../SESSION_CONTINUITY.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-05 design package; author-level, unreviewed |
