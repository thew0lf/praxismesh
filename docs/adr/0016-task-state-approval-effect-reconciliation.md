# ADR 0016: Task state authority, action-bound approval and effect reconciliation for the first version

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0016 |
| Revision | 0.2 |
| Date | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; design corrections from bounded review comment 8069388467 applied at author level and not yet reviewed; not approved |
| Package | [RM-05](../REMEDIATION_PLAN.md#rm-05--task-consistency-approvals-and-resource-controls) |
| Design package | [PM-REV-024](../reviews/2026-12-25-rm05-design-package.md) (controls, build plan, finding dispositions) |
| Builds on | [ADR 0012](0012-minimal-single-host-topology.md), [ADR 0014](0014-identity-scope-ownership-isolation.md) and [ADR 0015](0015-governed-agent-execution-tool-model-access.md) (all Proposed); [ADR 0002](0002-hybrid-orchestration.md) (approved direction) |

Status: Proposed

## Context and requirements

[PM-19](../ARCHITECTURE_CONTRACTS.md#task-state-and-external-effects) requires one authoritative task state, a stable operation identifier with immutable intent, approvals bound to actor, target, action, parameters, scope, artifact revision, policy revision and expiry, and reconciliation instead of blind retry. [PM-04](../ORCHESTRATION.md) proposes task states and names Temporal, Pydantic AI and NATS JetStream as preferred candidates, subject to a minimal Solo footprint. [ADR 0012](0012-minimal-single-host-topology.md) already places task state and job admission in PostgreSQL (build task B05) and leaves state transitions, approval binding and reconciliation to RM-05. [ADR 0014](0014-identity-scope-ownership-isolation.md) forbids agent principals from holding `approve` and left the confirmation that distinguishes the owner from a program running under the owner's login to RM-05. [ADR 0015](0015-governed-agent-execution-tool-model-access.md) makes every effect outside the sandbox go through the broker after validation and a fresh verification run, and publication only with a human-created approval whose binding is decided here.

What this record decides: the task state model and how concurrent changes are kept consistent; how an approval is created, bound and consumed; how a protected effect is recorded, executed and reconciled after a crash; how budgets are reserved under concurrency; and how interface, configuration and event contracts are versioned and bounded.

**Operating mode:** Solo, one owner, one Ubuntu host, synthetic data only during qualification ([PM-45 scope and activation contract](../CONTROL_IMPLEMENTATION_DESIGN.md#scope-and-activation-contract)); the only protected effect in the first version is publication of a validated change to the simulated local Git target (ADR 0012, B11).

**Findings treated:** PA-04, PA-07, PA-10, SE-04, AI-06, SW-02, SW-05, SW-06, PR-02, TA-04. **Risks:** SR-06, SR-10, SR-12.

**Requirements this decision must meet:**

1. Exactly one authority for task state. Every change is a legal transition from a versioned transition table, made with an optimistic concurrency check, and recorded in the same transaction as an attributable, append-only transition record. No other store, event or cache can change state. The runtime role cannot write the task, transition rule, transition record, approval or operation tables directly; every change goes through a narrow authorized transactional function that writes the state change and its record together.
2. Every protected effect has a stable operation identifier and an immutable intent that is committed, with its evidence, before the effect starts. If evidence cannot be recorded, the effect does not start.
3. An approval is created only by a human principal through a channel a program running under the owner's login cannot use on its own. It binds approver, tenant, scope, task, action, target, artifact digest, argument digest, base revision, verification result, policy revision and expiry; it is consumed by at most one successful effect; any material difference at the effect boundary denies. The confirmation is bound to the exact server challenge it answers. The first-version channel (A1) is accepted only for isolated synthetic qualification; it is not proof of human intent against a compromised owner session.
4. An effect whose outcome is uncertain is never retried blindly. It is reconciled against the target first. A consumed approval is never reused: a retry of the same operation needs its own retry authorization, which is granted only when the target proves the effect did not happen and which rechecks expiry, revocation, containment, cancellation and the exact immutable intent immediately before dispatch. Competing workers are fenced. An observation whose provenance is ambiguous is uncertain, not applied and not absent.
5. Cancellation stops future work and is serialized against dispatch. It never claims to reverse an effect that already happened.
6. Budgets (tokens, steps, commands, wall clock, queue slots) are reserved atomically before use, so concurrent requests cannot overspend. A reservation is released only when the call is proven never to have been sent; a reservation whose outcome is unknown, including a lost model response, stays charged in full until authoritative settlement. No crash, restart or terminal transition refunds it.
7. Every interface input is schema-validated with a size limit; unknown fields and unknown configuration keys are rejected; errors use a closed code list and never reveal internal detail, credentials or other tenants' existence. Digests use one exact, versioned canonical encoding that rejects duplicate keys. Closed response schemas and additive response compatibility are reconciled by an explicit producer and consumer rule.
8. Behaviour under concurrency, crash, cancellation, replay, restore and interrupted upgrade is verified against real PostgreSQL, real processes and the real Git target fixture, not mocks.
9. No new mandatory service, paid dependency or workflow engine.

## Security, privacy, compliance and licensing impact

Applicable first-version subcontrols, their PM-V verification IDs and the controls that wait are listed in [PM-REV-024 section 2](../reviews/2026-12-25-rm05-design-package.md#2-controls-that-apply-to-this-decision). In summary this decision qualifies PM-C15-04 (binding, replay, expiry and self-approval), PM-C15-05 and PM-C10-07 (intent before effect and crash reconciliation) for the first version, completes the PM-C17-02 and PM-C17-03 portions left open by RM-02 and RM-04, and supplies first-version portions of PM-C15-01, PM-C15-02, PM-C15-06, PM-C17-01, PM-C10-02, PM-C05-05, PM-C05-06, PM-C01-04, PM-C04-05, PM-C06-03, PM-C07-03, PM-C09-02 and PM-C13-03. Multi-factor authentication under PM-C05-04, evidence completeness and integrity anchors (PM-C10-03, PM-C10-04), independent review before release, full recovery objectives (PM-C13-01) and the reconciliation of a real Git host's non-idempotent calls wait for named gates. Framework links per subcontrol are in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and are not repeated. No PCI DSS, SOC 2 or ISO/IEC 27001 applicability or compliance is claimed.

**Trust boundaries added to the ADR 0012, ADR 0014 and ADR 0015 zones:**

| Boundary | Enforced by | What crosses it |
| --- | --- | --- |
| Caller to task state | Runtime role holds no `INSERT`, `UPDATE` or `DELETE` on `task`, `task_transition_rule`, `task_event`, `approval`, `operation` or the retry authorization table; it may only execute narrow transactional functions owned by a non-login role, with a fixed search path, explicit grants and tenant checks. The trigger that rejects any update not in the transition table or without a version increment stays as a second layer | Legal transitions only, each with the actor, delegation and tenant taken from the session context and the record written by the function itself |
| Owner login to approval | Separate approval socket owned by the dedicated account `praxis-approve`; reachable only through a `sudo` rule that runs one root-owned, immutable helper with no arguments, a sanitized environment and no cached authentication, after the owner's password on every use; the helper confirms one server challenge on a terminal | One approval for one displayed, digested, challenge-bound action |
| Approval to effect | `operations.begin` re-derives the action digest from current records, verifies and consumes the approval and commits the operation intent in one transaction | One operation per approval; the approval is never usable again |
| Operation to dispatch | Dispatch transaction that locks the task and operation rows, rechecks the approval or retry authorization, containment, cancellation and immutable intent, and issues a new lease epoch | At most one fenced worker per attempt |
| Operation to target | Target adapter with compare-and-swap semantics and an `observe` call; target refs under `praxis/` writable only by the control-plane account, with a target-side receive record | One effect, verifiable and attributable after the fact, or recorded as uncertain |
| Interfaces to core | JSON Schema validation with size limits before any handler runs; closed error codes on the way out | Valid, bounded, typed requests; redacted errors |

**Residual risks:**

- A program running under the owner's login can request an approval and show the owner a misleading terminal. The approval helper prints the action from the server's own records, not from the caller, escapes terminal control sequences, and requires the owner to type a confirmation code bound to the exact server challenge; the owner's password is the factor. A program that captures the owner's keystrokes or drives the owner's terminal defeats it. A1 therefore does not prove human intent against a compromised owner session, and is accepted only for isolated synthetic qualification: synthetic data and the simulated local Git target. Before any real effect where this threat applies (publication to a real Git host, real or client data, approval of real knowledge content under ADR 0017, Team mode or a network listener), a stronger trusted confirmation is required whose display and user presence a program under the owner's login cannot forge. Which mechanism is the owner's choice (OD-08); a security key (A4) is one option. No hardware purchase is assumed or authorized; if no stronger mechanism is chosen, those real effects stay blocked. This is in addition to the gate listed for PM-C05-04.
- The helper's own terminal and presence checks raise the cost of misuse but cannot distinguish the owner from a program holding the owner's password and a pseudo-terminal. This is the same residual risk as above and is accepted only for synthetic qualification.
- Host clock changes affect approval expiry and leases. One host and one clock; clock drift detection is PM-C10-07 trustworthy time under RM-09.
- Reconciliation is only as good as the target's `observe` answer. A compare-and-swap result and a readback show what the ref holds, not who wrote it; attribution also depends on restricting the writers of the target ref and on the target-side receive record. If another actor could have written the ref, or the receive record is missing or does not match, the operation stays uncertain and needs a manual reconciliation decision. A real Git host's pull request creation is not idempotent and waits for the RM-07 publication gate with its own reconciliation and attribution rule.
- A worker whose lease expired can still reach the target after another worker took over. Its database writes are rejected by the lease epoch; its target write can only succeed if the ref is still absent, and then creates the same approved commit, which the receive record attributes to the same operation.
- A model call whose response is lost may already have consumed compute. Its reservation stays charged, so the budget may show more use than happened until authoritative settlement; it never shows less.
- Cancellation cannot undo a published branch. Undoing it is a new, separately approved operation.

**Licensing:** no component is added beyond ADR 0012 and ADR 0015 (`jsonschema` there). `sudo`, Git hooks, PostgreSQL triggers and security-definer functions are part of components already in the inventory. Whether the canonical encoding is implemented in project code or with an RFC 8785 library is decided in W02 under the same licence review; no library is selected here. Exact versions and licences stay *to verify* in build task B01 under [PM-33](../LICENSE_GOVERNANCE.md).

## Alternatives and qualification

Scored qualitatively against the [PM-14](../TECHNOLOGIES.md) selection criteria. No measurement exists, so no figure is claimed; performance entries are *to measure*.

### Task state authority and durable execution

| Criterion (PM-14 weight) | **W1 PostgreSQL task table, versioned transition table enforced by trigger, optimistic version column, operation records and an in-process reconciler (recommended)** | W2 Temporal server with Python workers | W3 DBOS Transact library on the same PostgreSQL | W4 In-process state machine library (for example `transitions` or `python-statemachine`) over W1 tables | W5 NATS JetStream events as the record of state |
| --- | --- | --- | --- | --- | --- |
| Suitability (25%) | Meets requirements 1 to 6 with the database ADR 0012 already uses; admission, budget, transition and history commit together | Durable workflows and timers; a second state store beside PostgreSQL, so task state and grants cannot commit atomically | Durable steps in PostgreSQL without a server; its own workflow tables become a second state model; steps re-run on recovery, so effects still need our reconciliation | Adds transition checking in memory only; no help with concurrency or durability | Fails requirement 1 (events would compete with the database, PM-19) |
| Security and reliability (20%) | Database enforces legal transitions independently of application code; row security from ADR 0014 applies | Mature retry semantics; one more service, credentials and network path to protect | Recovery semantics are at-least-once per step (to verify); idempotency still ours | No database enforcement | At-least-once delivery and replay; ordering and deduplication ours |
| Licensing (20%) | Nothing new | Server and SDK to review (to verify) | Library to review (to verify) | Library to review (to verify) | Server to review (to verify) |
| Maintainability (15%) | About fifteen states and one table of transitions in our code; exhaustive tests are cheap | Separate service upgrades, history retention, versioned workflow code | Framework coupling in every task path | Small, but duplicates the transition table | Stream configuration and consumers |
| Performance (10%) | One transaction per transition (to measure) | Network round trips per step (to measure) | Extra writes per step (to measure) | Negligible | Network hop (to measure) |
| Portability (5%) | Any PostgreSQL | Self-hosted or vendor cloud | PostgreSQL | Any | Any |
| Operating cost (5%) | None | Memory and disk for a server (to measure) | Low | None | Memory for a server (to measure) |

### Approval confirmation channel

| Criterion (PM-14 weight) | **A1 Dedicated `praxis-approve` account and approval socket, reached only through `sudo` with the owner's password on every use, one root-owned helper without arguments, sanitized environment, no cached credentials, challenge-bound confirmation (recommended for isolated synthetic qualification only)** | A2 Owner's human socket only (ADR 0014) | A3 `pkexec` with a polkit rule | A4 A1 plus a security key through `pam_u2f` | A5 Approvals signed with a separate passphrase-protected key (`ssh-keygen -Y sign`) |
| --- | --- | --- | --- | --- | --- |
| Suitability (25%) | Meets requirement 3 with components already on every Ubuntu host | Fails requirement 3: any program under the owner's login, including a coding assistant, can approve | Similar to A1; relies on a polkit authentication agent, which a headless session may lack (to verify) | Meets requirement 3 with a physical factor | Meets requirement 3 if the key is never loaded in an agent without confirmation |
| Security and reliability (20%) | Password is a factor the coding assistant does not hold; peer credential of the dedicated account identifies the channel; `sudo` records each use | None against a local program | Comparable to A1 | Strongest; resists password capture | Key material sits in the owner's home; agent forwarding and caching are easy to misconfigure |
| Licensing (20%) | Nothing new | Nothing new | Nothing new | One PAM module to review (to verify) | Nothing new |
| Maintainability (15%) | One account, one `sudoers` fragment, one doctor check | Trivial | Polkit rule files | Device enrolment and loss procedure | Key rotation and verification code |
| Performance (10%) | Seconds per approval for the owner | None | Seconds | Seconds | Seconds |
| Portability (5%) | Any Linux with `sudo` | Any | Linux with polkit | Hardware required | Any |
| Operating cost (5%) | None | None | None | Cost of a key (to verify) | None |

### Other choices

| Responsibility | Chosen | Alternatives compared | Reason |
| --- | --- | --- | --- |
| Effect idempotency for Git publication | Compare-and-swap ref update: publish to a new branch `praxis/<task-id>` with the expected old value "absent", identified by the candidate commit hash; `observe` reads the ref and the target-side receive record; only the control-plane account can write `praxis/` refs on the target | Idempotency key table at the target; blind retry with a lock | Git refs already provide atomic compare-and-swap, and a commit hash identifies content exactly. The ref read shows content, not authorship, so attribution also needs the writer restriction and the receive record; anything else is uncertain. Exact push and hook options are *to verify* in W05 |
| Budget reservation | Conditional `UPDATE ... WHERE remaining >= amount` on a ledger row per task and per scope, in the caller's transaction; settlement is idempotent and refunds the unused part only after authoritative usage is known; a reservation with an unknown outcome stays charged | Advisory locks; Redis counters; in-memory semaphores | Atomic under concurrency without another service; survives restarts; same transaction as admission (ADR 0012) |
| Interface schemas | JSON Schema documents validated with `jsonschema` (already added by ADR 0015), one file per request and response, versioned with the API; requests closed; responses closed for the producer and read tolerantly by consumers (see Contracts) | Pydantic models; protocol buffers with gRPC; an API framework that generates OpenAPI | Reuses one validator for tools, API, bridge and configuration; schemas are language-neutral artifacts that contract tests can pin. Pydantic would add a second validation stack; gRPC a second protocol |
| Canonical action digest | SHA-256 over the exact versioned encoding `praxis-cjson-1` (defined under Contracts) of a versioned `approval-subject` document; the encoding version is part of the subject | Sorted keys only; an RFC 8785 library without a restricted value domain; digest of the human-readable summary | Sorted keys alone is not RFC 8785: key order, string escaping, number form and duplicate keys must all be fixed. `praxis-cjson-1` restricts values to a domain where RFC 8785 rules are simple to state and is qualified against RFC 8785 vectors in that domain; a summary digest would miss fields |
| Events | The append-only transition record is the only event stream; read by `praxis status`, export and evidence; versioned per event type | Event bus; outbox relay to a broker | No second consumer exists (ADR 0012); facts are recorded without a competing authority |
| Property-based state testing | Exhaustive table test over every state and every command | Hypothesis stateful testing | The state space is small enough to enumerate; no extra development dependency |

## Decision and consequences

**Recommended:** W1 with A1, compare-and-swap Git publication, ledger reservations, JSON Schema contracts and the transition record as the only event stream.

**Task state (refines ADR 0012 build task B05)**

- States, version 1: `submitted`, `queued`, `running`, `validating`, `awaiting_approval`, `publishing`, `needs_reconciliation`, `suspended`, and the outcomes `completed`, `published`, `failed`, `budget_exhausted`, `denied`, `canceled`, `rejected`. Mapping to PM-04: `planned` and `reviewing` are not separate in the first version (no planner; validation is `validating`); `accepted` is `completed` or `published`.
- Legal transitions are rows in `task_transition_rule` (version 1 listed in PM-REV-024 W01). Only the migration role can change that table. A `BEFORE UPDATE` trigger rejects a state change not listed and any update that does not increase `version` by one; the transition function updates with `WHERE id = :id AND version = :expected`, so a stale writer gets `conflict`, not a silent overwrite.
- Each transition inserts a `task_event` row (actor principal, delegation, cause, reason, from, to, version, policy revision, correlation ID, schema version) in the same transaction.
- **Write path (corrected in revision 0.2).** A legal-transition trigger alone does not stop a caller that can write tables directly from making a legal-looking update without its event, or inserting an event without a transition. The runtime role therefore holds only `SELECT` (under row security) on `task`, `task_transition_rule`, `task_event`, `approval`, `operation` and `operation_retry`, and no `INSERT`, `UPDATE`, `DELETE` or `TRUNCATE`. All writes go through narrow transactional functions in a dedicated schema, for example `task_submit`, `task_transition`, `task_request_cancel`, `approval_challenge_open`, `approval_confirm`, `approval_void`, `operation_begin`, `operation_dispatch`, `operation_record_outcome` and `operation_authorize_retry`. Each function is `SECURITY DEFINER`, owned by a non-login role that owns those tables and is subject to forced row security, declares a fixed `search_path` containing only `pg_catalog` and its own schema with `pg_temp` last, has `EXECUTE` revoked from `PUBLIC` and granted explicitly to the one role that needs it, takes tenant, actor and delegation from the transaction-local session context set by ADR 0014 (never from arguments), checks that every row it touches belongs to that tenant, accepts cause and reason only from closed lists, and writes the state change and its `task_event` row itself in the same statement sequence. The approval account's database role may execute only the approval confirmation function. The trigger stays as a second layer.
- **Lease fencing.** Every job lease and operation lease carries a lease epoch that increases each time it is granted. Every write by a worker passes its epoch, and the function refuses it when the epoch is not current, so a worker whose lease expired cannot record anything after another worker or the reconciler took over.
- A job lease that expires while a task is `running` ends the task as `failed` with reason `worker_lost` after the orphan container sweep; nothing is re-run automatically. `praxis task retry` starts a new attempt from `failed` or `budget_exhausted` with the same input digest and a new reservation.

**Approvals**

- **Scope of A1 (corrected in revision 0.2).** The channel below is accepted only for isolated synthetic qualification (synthetic data, simulated local Git target). It is not proof of human intent against a compromised owner session. Before any real effect where that threat applies, a stronger trusted confirmation is required (see Residual risks; mechanism is the owner's choice under OD-08). The server refuses to create a `publish_branch` approval through A1 for a target other than the simulated local target.
- **Challenge.** `praxis approve <task> [--valid-for 30m]` on the human socket only opens an approval challenge: the server builds the subject (below), stores it with its digest, a random 128-bit nonce, a short confirmation code derived from the nonce, the requesting principal and a challenge expiry of 2 minutes (placeholder). At most one challenge per owner is open; a request while one is open is refused, so a challenge cannot be silently replaced. Opening a challenge authorizes nothing.
- **Helper and `sudo` rule.** The owner then runs `sudo -u praxis-approve` on one helper. The `sudo` rule names exactly that helper with an empty argument list, so no other command and no argument is permitted; it resets the environment and keeps no caller variable, uses a fixed secure path, allocates a pseudo-terminal, and disables timestamp reuse so the owner's password is asked on every use (exact `sudoers` syntax on the verified Ubuntu release *to verify*). The helper is root-owned, mode 0755, in a root-owned directory chain not writable by any other account, and its digest is pinned in the install manifest and checked by `praxis doctor`; any change is a root reinstall. The helper also refuses any argument, clears its own environment to a fixed allowlist, closes inherited file descriptors above 2, uses fixed absolute paths, loads no plugins or user configuration, and, if written in Python, runs the interpreter in isolated mode. Only the owner's account has this rule; the `praxis`, `praxis-run`, `praxis-maint`, inference and agent accounts have no `sudo` rule.
- **Human presence and trusted display.** The helper refuses to run unless its standard input and output are a terminal. It connects to `/run/praxis/approve.sock`, which only `praxis-approve` can open, and receives the open challenge for the invoking owner. The server maps the peer account plus the invoking user ID that `sudo` records to the owner's human principal (new binding method `sudo_approve`); nothing the caller sends can choose the principal. The helper displays only server-supplied fields, with every control character and terminal escape sequence shown as a visible escape, together with the challenge creation time, the requesting principal and the confirmation code. The owner confirms by typing the confirmation code; a plain "yes" is not accepted. The helper returns the challenge identifier, the typed code and the subject digest it displayed. The server creates the approval only if the challenge is open, unexpired and unused, the code matches, the displayed digest equals the stored subject digest and a subject rebuilt from current records still has that digest; the challenge is then closed. These checks stop an agent from invoking the helper without the owner's password and a terminal; they do not stop a program that already controls the owner's session (residual risk above).
- The server, not the caller, builds the approval subject from its records: tenant, scope, task and input digest, action `publish_branch`, target repository and ref, expected old value, candidate commit hash and patch digest, base revision, verification result digest, policy revision (digest of the authorization capability catalogue revision, broker validation rules revision and repository protection rules), approver principal, expiry and encoding version `praxis-cjson-1`. The helper displays this summary, the owner confirms as above, and the server stores the subject with its digest. Default validity 30 minutes, configurable between 5 minutes and 24 hours.
- Approvals cannot be created through the human or agent socket, by a principal without `approve`, or for an agent principal. An approval reference that appears in model output, an outbox or a bridge call is ignored.
- Cancelling the task, containment (ADR 0015), revoking the approver's `approve` grant, or a restore (ADR 0014 I10) makes outstanding approvals unusable.

**Protected effects**

- `operations.begin` in one transaction: rebuild the subject from current records and compare its digest with the approval; check approval unexpired, unrevoked and unconsumed, approver still holding `approve`; mark it consumed; insert the operation (`intended`, operation ID, subject digest, idempotency data); record the intent through the audit writer (ADR 0012, B10); move the task to `publishing`. If any step fails, nothing is committed and no effect starts.
- A consumed approval is never usable again, by any operation, attempt or caller, including after the operation is found not applied.
- **Dispatch (corrected in revision 0.2).** `operations.execute` first runs one dispatch transaction: lock the task row and then the operation row (fixed order); recheck immediately that the authorizing record is unexpired and unrevoked (the consumed approval for attempt 0, the retry authorization for a later attempt), that the approver still holds `approve`, that no containment is active, that `cancel_requested` is not set and the task is `publishing`, and that a subject rebuilt from current records still matches the operation's immutable intent digest; increase the operation's lease epoch and mark it `in_flight` with a lease. If any check fails, nothing is sent: the operation becomes `abandoned` with the reason, and a cancel request is applied at once. Only after the dispatch transaction commits, and after confirming its lease epoch is still current, does the worker call the target with the compare-and-swap request, passing the operation ID and lease epoch for the target-side receive record. It then records `succeeded`, `not_applied` or `uncertain` with its epoch. Only a definite answer is recorded as definite; a timeout or lost connection is `uncertain`.
- **Cancellation versus dispatch.** `task_request_cancel` takes the same task row lock. A cancel that commits before the dispatch transaction prevents dispatch; a cancel that arrives after it is recorded and applied once the outcome is known. The task record states whether the effect happened; nothing claims reversal.
- **Attribution.** On the simulated target only the control-plane account can write refs under `praxis/` (filesystem permissions plus a target-side hook that refuses other writers), and the hook appends a receive record of writer account, ref, old and new value, operation ID and lease epoch. `praxis doctor` fails when any other account can write the target refs. After success, the target ref is read back and compared with the approved candidate hash (PM-C15-06, published revision equals accepted revision), and the receive record must name this operation. A compare-and-swap result and a readback alone do not establish attribution.
- **Reconciler.** It runs at control-plane start and periodically: expired `in_flight` leases become `uncertain` and their epoch is retired; each `uncertain` operation calls `observe`, which reports the ref value and the matching receive record.
  - Applied with a receive record naming this operation: `succeeded`, task `published`.
  - Ref holds the approved commit but the receive record is missing, names another writer or another operation, or the writer restriction failed its last doctor check: stays `uncertain` with reason `provenance_ambiguous`, task `needs_reconciliation`; only the owner's `praxis reconcile --resolve` can decide, with the decision recorded; no retry.
  - Not applied: see retry authorization below.
  - Ref moved elsewhere: `conflict`, task `failed`.
  - Target unreachable: stays `uncertain`, task `needs_reconciliation`, shown by `praxis status`; no retry.
- **Retry authorization for the same operation.** A retry never reuses the consumed approval. When `observe` proves the effect did not happen (ref absent, no receive record for this operation, no current lease), the reconciler may call `operation_authorize_retry`, which creates a separate `operation_retry` record bound to the same operation ID, the same immutable intent digest and the next attempt number, valid no later than the original approval's expiry, and only while fewer than three attempts were made. It is checked again in the dispatch transaction as above and consumed by that dispatch. If any condition fails, the operation becomes `abandoned` and the task returns to `awaiting_approval`; a new approval creates a new operation ID. Nothing is retried blindly.

**Budgets and backpressure (refines B05 and ADR 0015 G04)**

- Ledger rows per task (tokens, steps, commands, wall-clock deadline) and per scope (daily tokens, running and queued tasks). Each model call reserves its maximum tokens from both the task row and the scope row in one transaction with conditional updates before the call. A lowered limit applies at the next reservation.
- **Unknown outcomes stay charged (corrected in revision 0.2).** Before the request is sent, the reservation is marked `sent` in a committed write; a reservation never marked `sent` is proven unsent and may be released. A sent call whose response is lost (timeout, dropped connection, worker crash or restart) may already have used compute, so its reservation becomes `unknown` and stays charged in full against both task and scope. Terminal transitions, cancellation, restart and the reconciler release only unsent reservations; none of them refunds an `unknown` reservation. Only authoritative settlement changes it: the inference server's usage record matched by request identifier, if the selected server provides one (to verify in G04). Without authoritative usage the reserved amount is recorded as used; it is never refunded.
- **Settlement is idempotent.** Each reservation accepts one settlement, keyed by reservation and settlement identifier. A repeated identical settlement changes nothing; a conflicting second settlement is refused and recorded. Actual use above the reservation is charged in full and stops the task.
- Only failures classified as retryable without effect (a model call error, a runner start failure, a database serialization failure) are retried automatically: at most three attempts with backoff, each reserving budget again. Effectful operations are never passed to the retry helper.

**Contracts**

- API `/v1/` request and response bodies, bridge tool messages, the configuration file and each `task_event` type have a JSON Schema with `additionalProperties: false`, string and array limits and a body size limit (placeholders in PM-REV-024; one value per contract). Inputs with unknown fields are rejected; a contract test fails when a published schema changes without a version change.
- **Closed response schemas and additive compatibility (resolved in revision 0.2).** A published response schema is closed for its producer: the server validates every response against the closed schema of the exact revision it implements and never emits an undeclared field. Response schemas carry a minor revision inside `/v1` (for example `task.response.v1.1`); an additive change is a new minor revision file, never an edit of a published one. Consumers read tolerantly: the CLI validates the fields it knows against its own revision and ignores undeclared fields. The bridge forwards to an agent only fields declared in its own revision and drops the rest, so nothing unvalidated reaches an agent. Removing, renaming or changing the type or meaning of a field, or adding an error code a consumer must act on, needs `/v2`; a consumer treats an unknown error code as non-retryable `internal`.
- **Canonical encoding `praxis-cjson-1` (corrected in revision 0.2).** Sorted keys alone is not RFC 8785. Every digested document (approval subject, task input, retry authorization) is encoded as follows, and the encoding name is part of the document:
  - Values: objects, arrays, strings, integers, `true`, `false`. No `null`, no fraction or exponent, no `-0`.
  - Integers: in the range −(2^53 − 1) to 2^53 − 1; anything outside is rejected, not rounded. Written in shortest decimal form with no leading zeros or plus sign.
  - Strings: must be valid Unicode with no lone surrogate. No normalization is applied. Escapes as RFC 8785: `\"`, `\\`, `\b`, `\f`, `\n`, `\r`, `\t`, other characters below U+0020 as `\u00xx` in lowercase hexadecimal; every other character, including U+2028, U+2029 and characters outside the Basic Multilingual Plane, is written as UTF-8.
  - Object members: sorted by the UTF-16 code units of their names, as RFC 8785 requires (this differs from code point order for characters outside the Basic Multilingual Plane). Duplicate names, including names that are equal only after unescaping, are rejected at parsing and at encoding.
  - No white space outside strings.
  - Within this value domain the output is intended to equal RFC 8785 output; W02 qualifies that claim against RFC 8785 examples and project vectors before any digest is trusted. Any change to these rules is a new encoding version.
- Error envelope: `code` from a closed list, short `message`, `correlation_id`, `retryable`. No stack trace, SQL, path, credential or existence of another tenant's resource. Unauthorized and missing resources return the same `not_found`.
- Configuration carries `schema: 1`; `praxis config check` and `praxis config migrate` handle versions; unknown keys prevent start (B04).
- No token is accepted or forwarded by the bridge or the API in the first version; callers are identified by socket peer credentials (ADR 0014). Broker credentials stay audience-bound per ADR 0015.

```mermaid
stateDiagram-v2
  [*] --> submitted
  submitted --> queued
  submitted --> rejected
  queued --> running
  queued --> canceled
  queued --> denied
  running --> validating
  running --> failed
  running --> budget_exhausted
  running --> denied
  running --> canceled
  running --> suspended
  validating --> completed
  validating --> awaiting_approval
  validating --> failed
  awaiting_approval --> publishing
  awaiting_approval --> canceled
  publishing --> published
  publishing --> needs_reconciliation
  publishing --> awaiting_approval
  publishing --> failed
  needs_reconciliation --> published
  needs_reconciliation --> awaiting_approval
  needs_reconciliation --> failed
  suspended --> queued
  suspended --> awaiting_approval
  suspended --> canceled
  failed --> queued
  budget_exhausted --> queued
```

For readability the diagram omits the arrows into `suspended` from `queued`, `validating` and `awaiting_approval`, and from `validating` into `canceled`; the full table is in PM-REV-024 W01.

**Consequences**

- One database transaction decides each task change, approval consumption and operation intent, so state, history, budget and evidence cannot disagree after a crash.
- The owner types a password and a confirmation code for every publication approval. That separates the owner from agents and ordinary programs running under the owner's login, but not from a program that controls the owner's session; A1 is therefore limited to synthetic qualification, and real effects where that threat applies wait for a stronger trusted confirmation chosen under OD-08.
- Application code cannot write task, approval or operation tables except through the narrow functions, so the database, not the application, guarantees that every state change has its record.
- Temporal, DBOS, NATS, a state machine library, Pydantic, gRPC, an approval web page, multi-approver quorum, automatic compensation and a plugin system are not in the first version. Each has a trigger below.
- No applicable control is waived. MFA, evidence completeness and integrity anchors, independent review, full recovery objectives and real-host reconciliation wait for the gates in PM-REV-024 section 2 and block those gates until verified.
- ADR 0012 tasks B02, B04, B05, B10, B11, B12 and B13, ADR 0014 task I01 and ADR 0015 tasks G04, G05 and G08 gain the details in PM-REV-024 section 3.

**What would change the recommendation**

| Evidence | Change |
| --- | --- |
| A task needs durable timers, long waits across days, or child workflows that W1 code would have to re-implement | Evaluate W3 first (same database), then W2, under a new ADR |
| More than one host or worker process must coordinate task execution | Re-evaluate W2 with the topology change (ADR 0012) |
| A second consumer of task facts appears (dashboard, external notification) | Add a polling reader of `task_event`; an event bus only if polling is measured insufficient |
| OD-08 answered "use a security key" | A4: add `pam_u2f` for the approval command; same interfaces. Whether A4 alone meets the stronger trusted confirmation for real effects (display and user presence a program under the owner's login cannot forge) is qualified before those effects; no hardware purchase is assumed |
| Network listener, Team mode (OD-06) or real protected publication | PM-C05-04 applies: MFA for approval and an independent approver where required |
| Real Git host publication (RM-07) | Add pull request creation with reconciliation by searching for an existing request on the head branch before any retry |
| A plugin or external integration is approved | Add audience-scoped tokens with issuer, audience and expiry checks (PM-C05-02) and a versioned plugin contract |
| RUL-01 selects a rules engine | Approval requirements and budget rules move into it behind the same interfaces; enforcement stays at the effect boundary |

## Implementation and verification

Build tasks W01 to W09, their interfaces, dependencies, positive and negative tests and done conditions are in [PM-REV-024 section 3](../reviews/2026-12-25-rm05-design-package.md#3-build-plan), interleaved with ADR 0012 tasks B01 to B15, ADR 0014 tasks I01 to I13 and ADR 0015 tasks G01 to G10. Acceptance evidence maps to PM-V15-04, PM-V15-05 and PM-V10-07, the first-version portions of the other PM-V IDs in section 2, and completes PM-VTOP-03 and PM-VTOP-04 together with RM-02, RM-03 and RM-04. No task has run; no test result or measurement exists.

Before approval: the owner's answer to OD-08 in [PM-49](../OWNER_DECISIONS.md), approval of ADR 0012, ADR 0014 and ADR 0015 or equivalent decisions, independent review of this record, and the RM-08 gates for affected ADR approval recorded in [PM-46](../REMEDIATION_BLOCKERS.md) (BL-004 to BL-008). Build tasks may start as bounded qualification only after the RM-07 repository bootstrap safeguards are in place for executable code.

## Related documentation

- [Architecture contracts](../ARCHITECTURE_CONTRACTS.md#task-state-and-external-effects)
- [Agent orchestration](../ORCHESTRATION.md)
- [Control implementation design](../CONTROL_IMPLEMENTATION_DESIGN.md)
- [ADR 0012](0012-minimal-single-host-topology.md), [ADR 0014](0014-identity-scope-ownership-isolation.md), [ADR 0015](0015-governed-agent-execution-tool-model-access.md)
- [Owner decisions](../OWNER_DECISIONS.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-05 task state, approval and effect reconciliation decision; unreviewed |
| 0.2 | 2026-12-25 | Design corrections requested in bounded review comment 8069388467, applied at author level and unreviewed: A1 limited to isolated synthetic qualification with the compromised owner session residual risk, a root-owned no-argument helper with sanitized environment and no cached authentication, challenge-bound confirmation on a terminal and a stronger trusted confirmation before real effects (OD-08 stays the owner's choice; no hardware purchase); direct writes revoked in favour of narrow security-definer functions; consumed approvals never reused, separate same-operation retry authorization rechecked at dispatch, lease fencing, cancellation serialized against dispatch, restricted target writers and ambiguous provenance recorded as uncertain; unknown reservations kept charged, idempotent settlement; exact canonical encoding `praxis-cjson-1` with duplicate keys rejected; producer and consumer rule for closed response schemas. Recommendation, findings and gates unchanged |
