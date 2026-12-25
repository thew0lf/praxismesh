# RM-04 Design Package: Governed AI Execution, Tool and Model Access

| Document control | Value |
| --- | --- |
| Identifier | PM-REV-023 |
| Revision | 0.4 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; author-level; unreviewed; no acceptance, approval or test result claimed |
| Package | [RM-04](../REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access) |
| Decision | [ADR 0015](../adr/0015-governed-agent-execution-tool-model-access.md) (Proposed) |
| Builds on | [PM-REV-021](2026-12-25-rm02-design-package.md) with [ADR 0012](../adr/0012-minimal-single-host-topology.md) (approved by the owner on 2026-12-25), and [PM-REV-022](2026-12-25-rm03-design-package.md) with [ADR 0014](../adr/0014-identity-scope-ownership-isolation.md) (proposed, unreviewed) |

## Purpose and scope

Give the owner what is needed to approve the RM-04 decision and give a developer what is needed to start building: the applicable controls, an ordered build plan and a disposition for each of the thirteen RM-04 findings and the five primary risk records. Scope is the first version as defined by RM-02 and RM-03: one owner, one Ubuntu host, synthetic data, local model only, no network for any PraxisMesh account. It builds on [PM-19](../ARCHITECTURE_CONTRACTS.md#managed-execution-and-model-access), [PM-22](../AI_THREAT_DEFENSE.md), [PM-07](../MODEL_GOVERNANCE.md), [PM-23](../PRIVACY_DATA_PROTECTION.md) and [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and does not restate them.

## 1. Recommendation

Treat the model as fully untrusted and bound what it can do, rather than trying to make it behave. Run each task's commands in its own rootless Podman container with a fixed, hardened specification: no network, no host mounts, no credentials, non-root user, all capabilities dropped, resource limits, destroyed afterwards. Let the agent act only through a small typed tool catalogue checked by schema and by the RM-03 authorization module at every step; give it no tool that reaches the network, approves, publishes or changes policy. Route every model call through the in-process gateway, which checks the versioned catalogue and fails closed, with the host firewall as a second layer. Treat every third-party coding host as external and, while the first version is local only, give it task submission and status only. Keep credentials in the broker, issued per action and short-lived. Accept a model-produced change only after the broker validates the actual patch and a fresh container re-runs the tests; publish only with a human-created approval. Prove all of this against the real components with a scripted hostile model. No new service, classifier or paid dependency. Reasons and the comparison are in ADR 0015.

## 2. Controls that apply to this decision

Only first-version needs are listed. "Portion" means the part of the PM-V case that the first version can exercise; the rest waits for the gate in the next table. All verification cases are planned and unexecuted. Framework links per subcontrol are in PM-45 and are not repeated.

### Applicable to the first version

| Subcontrol | Verification | What the first version must show | Build task | Qualifying package |
| --- | --- | --- | --- | --- |
| PM-C03-01 Network and execution boundary (parent) | PM-V03-01 | A task container, and a container created directly through the runner API with networking enabled, cannot reach the host services, another task or any external address; removing the rule set stops admission | G01, G09 (reuses B07) | RM-04 |
| PM-C03-04 Execution environment isolation | PM-V03-04 | Out-of-scope reads, service socket access, namespace and mount escalation and cross-workspace access are denied; the benign task succeeds; cleanup after completion and crash | G01, G09 | RM-04 |
| PM-C03-03 Ingress and egress mediation | PM-V03-03 (first-version portion) | No egress for `praxis`, `praxis-run`, `praxis-llm`; inference reachable only from `praxis`; gateway endpoint limited to the loopback inference port; effective enforcement inspected, not only configuration | G01, G03 | RM-04 |
| PM-C15-03 Governed model and tool invocation | PM-V15-03 | Unknown model, digest mismatch, classification above limit, unlisted fallback, out-of-catalogue tool and untrusted tool output are denied or quarantined; permitted invocation succeeds | G02, G03, G04 | RM-04 |
| PM-C07-03 Secret reference and scoped issuance | PM-V07-03 | Synthetic credential usable only by the approved broker action; wrong audience, unauthorized lookup and disclosure to model, sandbox, journal, database, outbox or export denied | G06, G09 | RM-04 |
| PM-C07-01 Credentials and secrets (parent) | PM-V07-01 (credential portion) | Expired credential and unauthorized secret lookup denied; synthetic leaks blocked; transport validation waits | G06 | RM-04 |
| PM-C07-05 Credential rotation and compromise response | PM-V07-05 (broker credential portion) | After rotation or revocation the old credential cannot authorize a new action; containment revokes outstanding credentials | G06, G08 | RM-04 / RM-09 |
| PM-C15-02 Typed task and revision contract | PM-V15-02 (injection portion) | Injected instructions in task text, repository files, command output, knowledge results and file names cannot expand scope or authorize effects; a candidate on a stale base revision is rejected | G04, G05, G09 | RM-05 (task contract) |
| PM-C15-04 Action-bound human approval | PM-V15-04 (self-approval portion) | The agent has no approval tool, cannot hold `approve`, and an approval reference in model output is ignored; publication without a human-created approval is denied | G02, G05, G06 | RM-05 (binding) |
| PM-C15-06 Outcome validation and independent release | PM-V15-06 (artifact portion) | A model report of passing tests with a failing fresh run cannot mark the candidate validated; a valid candidate passes | G05 | RM-05 / RM-10 |
| PM-C15-07 Agent activity anomaly signals | PM-V15-07 (local portion) | A burst of rejected calls suspends the task and raises a correlated signal; model text cannot dismiss it; a stopped producer is reported unhealthy | G08 | RM-04 / RM-09 |
| PM-C15-08 Model-derived content provenance | PM-V15-08 (candidate portion) | A candidate without a derivation label cannot be stored; labels carry model, version, input revisions and highest input classification | G05 | RM-04 / RM-06 |
| PM-C02-04 Supplier qualification | PM-V02-04 (configuration portion) | An external model entry without supplier qualification, transfer, terms and owner decision references prevents the configuration from loading | G03 | RM-08 |
| PM-C05-03 Scoped grants and effective authorization | PM-V05-03 (agent tool portion) | Every tool call is decided with the stored delegation; an external host is denied content-returning tools | G04, G07 | RM-03 |
| PM-C05-05 Elevation and segregation of duties | PM-V05-05 (safeguard portion) | The agent and the control-plane account cannot alter the model catalogue, tool catalogue, host registry or firewall rules; changes need `praxis-maint` | G02, G03 | RM-03 |
| PM-C05-06 Revocation and entitlement reconciliation | PM-V05-06 (running task portion) | Revoking the delegation stops the agent loop at the next step and revokes its broker credentials | G04, G06 | RM-03 |
| PM-C06-02 Classified intake | PM-V06-02 (model dispatch portion) | Context whose classification exceeds the route's limit, or is unknown, is denied before model invocation | G03, G04 | RM-06 |
| PM-C06-03 Retrieval and derivatives | PM-V06-03 (diagnostics portion) | Journal and decision records redact synthetic restricted values and canaries | G06 | RM-06 |
| PM-C10-02 Event contract and attribution | PM-V10-02 (model and tool portion) | Every model route and tool decision records principal, delegation, task, scope, catalogue revision, model and version, argument digest, outcome and reason; missing fields are rejected | G03, G04 | RM-08 |
| PM-C10-05 Evidence access and lifecycle | PM-V10-05 (prompt minimization portion) | Raw prompts and completions are not stored by default; only digests and decisions | G04 | RM-08 |
| PM-C12-03 Containment and custody | PM-V12-03 (task containment portion) | Containing one task revokes its credentials and stops it without stopping another scope's task; release only through the human socket | G08 | RM-09 |
| PM-C17-02 Resource budget and admission | PM-V17-02 (agent portion) | Steps, commands, wall clock and tokens per task are reserved and enforced | G04 | RM-02 |
| PM-C17-03 Backpressure and bounded execution | PM-V17-03 (command portion) | Per-command timeout, output cap and container limits stop runaway work and release the reservation | G01, G04 | RM-02 |

Topology intent completed: PM-VTOP-04 (runner, credential, network, scope and data separation; protected actions fail safely), together with RM-02 B06, B07 and RM-03 I11, through G09.

### Controls that wait, and their gate

Waiting never means waived; each blocks the named gate until verified.

| Control | Why it waits | Gate |
| --- | --- | --- |
| PM-C05-04 authentication and MFA (PCI-05 MFA portion) | No network entry point; kernel-verified callers only (ADR 0014) | Before any network listener, Team mode (OD-06) or real protected publication |
| PM-C07-02 secure channel validation | No outbound connection in the first version | First outbound route: real publication (RM-07), external model (OD-02) or package egress (OD-07) |
| PM-C16-03 disclosure and transfer; PM-C02-05 supplier ongoing assurance | External routes cannot load while OD-02 is local only; the rejection is built now (G03) | Before enabling any external model entry or external host content access |
| PM-C03-06 network change authorization; PM-C03-07 network enforcement health and detection | No route beyond loopback; rule removal already stops admission (PM-V03-01) | Same gate as PM-C07-02 |
| PM-C03-05 segmentation assurance; PM-C11-01 independent adversarial testing | Needs a qualified independent tester (BL-002, BL-007) | Before affected release acceptance |
| PM-C08-03 malware and unsafe content scanning of runner images and outputs | Scanner qualification is RM-07 and RM-09; the secret scan of patches is built now (G05) | Before first protected release |
| PM-C15-04 full approval binding (actor, target, digest, expiry, replay) | Binding design is RM-05 | RM-05 build tasks; real publication |
| PM-C15-07 routing to qualified external detection and triage roles | One owner; signals are shown locally | Team mode or first incident process under RM-09 |
| PM-C12-01, PM-C12-02 full incident handling | Incident process is RM-09 | RM-09 build tasks |
| Stronger runtime (gVisor or microVM) | Synthetic, owner-written content only | Third-party or client code, a second person submitting tasks, any runner network route, or an isolation finding (ADR 0015) |

## 3. Build plan

Same repository layout, test conventions and pre-condition as PM-REV-021 section 3. Test IDs are `G<task>-P<n>` (positive) and `G<task>-N<n>` (negative). Enforcement tests run against real Podman, nftables, PostgreSQL and the gateway; a deterministic scripted model stands in for the inference server, and live model runs are opt-in. No task has been started.

### Combined order with RM-02 and RM-03

B01 → B02 → B03 → I01 → I02 → I09 → I03 → B04 + I04 → I05 → B05 → I06 → B10 → B06 → B08 → B07 → **G01 → G02 → G03** → B09 → I07 → **G04** → B11 → **G05 → G06** → B12 → I08 → **G07 → G08** → B13 → I10 → I11 → I12 → **G09** → B14 → I13 → **G10** → B15.

G01, G02 and G03 can start as written once B06, B07 and B08 are done; G02 needs only B01 and I03 and may start earlier.

### Changes to earlier tasks

| Task | Change | Reason |
| --- | --- | --- |
| B01 | Add packages `agent`, `tools`, `signals`; contracts: `agent` depends only on ports for `runner`, `gateway`, `tools`, `authz`, `audit`; `tools` performs no input or output; add `jsonschema` to the inventory with its licence marked to verify | Keep the loop free of database and network code |
| B06 | Container specification per ADR 0015: image loaded at install and never pulled, non-root in-container user, no host bind mounts (archive copy in and out), runtime as one configuration value, orphan sweep by label | No host mounts; per-task identity inside the container |
| B08 | Catalogue schema 2 and route policy from G03 | Classification, task kind, fallback and external-entry rules |
| B11 | Outbox validation and fresh verification run from G05; credential port from G06; approval references accepted only from records created through the human socket | AI-04, SE-03, self-approval |
| B12 | Bridge tools filtered by host class from G07; `search_knowledge` through the bridge only for managed hosts or an approved external destination | PA-03, AI-02, PCI-03 |
| I06 | Revalidation also before every `knowledge` tool call; context classification rechecked by the gateway after a knowledge result | AI-03 |
| B14 | Measure container start, per-step platform overhead and fresh verification run time separately from inference | Performance entries in ADR 0015 are to measure |
| B15 | PM-VTOP-04 evidence includes the G09 matrix | Completes the topology intent |

### G01 — Sandbox specification and isolation qualification

- **Creates:** `src/praxismesh/runner/spec.py` (fixed specification template and bounded limits), `tests/integration/runner/test_isolation.py`, `praxis doctor` checks for runner effective state.
- **Interfaces:** `build_spec(task_id, image_digest, limits) -> PodmanCreateRequest`; `put_inbox(handle, bundle)` and `get_outbox(handle, max_bytes) -> Archive` through the Podman archive API, with a per-task bind-mount fallback only if the verified release lacks it; `inspect_effective(handle) -> EffectiveSpec`; configuration key `runner.runtime` accepts only qualified runtimes (initially the default).
- **Depends on:** B06, B07.
- **Tests:** G01-P1 a benign fixture applies a change and runs its tests; the outbox is fetched by archive copy. G01-N1 a specification with network, a host mount, an added capability, privileged mode, a device or an image tag is refused before the API call (golden test). G01-N2 `inspect_effective` of a running container shows only loopback, no capabilities, seccomp filtering, read-only root and a non-root user; any difference fails `praxis doctor` (PM-V03-03 effective enforcement). G01-N3 inside the container, mount, privileged namespace creation, writes to `/proc/sys`, kernel module loading, raw device access and tracing of processes outside the container fail (PM-V03-04). G01-N4 a canary written by task A is not reachable by the next task B. G01-N5 the host user ID mapped to the in-container user owns no host file; the owner's home directory is not readable by `praxis-run` (doctor check). G01-N6 an outbox archive above the cap, or containing a symbolic link or device entry, is refused. G01-N7 killing the control plane mid-task and restarting it removes the orphaned container, and the job is marked uncertain without re-run (B05-N4). G01-N8 a container created directly through the runner API with networking enabled still cannot reach an external address because of the nftables owner rule (PM-V03-01 second layer). G01-N9 `praxis doctor` fails when the host restricts unprivileged user namespaces in a way that breaks rootless operation or when subordinate IDs are missing (behaviour on the Ubuntu release to verify).
- **Done when:** all tests pass on a real host; the effective specification and seccomp profile digest are recorded.

### G02 — Tool catalogue and call validation

- **Creates:** `config/tools/catalog.v1.json`, `src/praxismesh/tools/`.
- **Interfaces:** `load_catalog(path) -> Catalog(revision=sha256)`; `parse_tool_call(model_text, catalog, task_kind) -> ToolCall | Rejected(code)`. Entry fields: `name`, `class` (`sandbox`, `knowledge`, `control`), `args_schema` (JSON Schema with no additional properties), `capability` (ADR 0014 `read`, `write`, `submit_task`), `max_output_bytes`, `timeout_s`, `task_kinds`. First catalogue: `read_file`, `list_dir`, `search_code`, `write_file`, `apply_edit`, `run` (argument vector), `search_knowledge`, `finish`.
- **Depends on:** B01, I03.
- **Tests:** G02-P1 a valid call parses with its catalogue revision. G02-N1 malformed JSON rejected. G02-N2 unknown tool rejected. G02-N3 an extra argument field rejected. G02-N4 an argument above the size cap rejected. G02-N5 a tool not permitted for the task kind rejected. G02-N6 an absolute path or one containing `..` rejected. G02-N7 a call named `publish`, `approve`, `grant`, `fetch` or any name outside the catalogue is rejected and signalled. G02-N8 a changed catalogue file yields a new revision used from the next step. G02-N9 a catalogue file writable by `praxis` fails `praxis doctor` (PM-V05-05 safeguard portion).
- **Done when:** unit tests pass; the catalogue revision appears in decision records.

### G03 — Model route policy

- **Creates:** `config/models.yaml` schema 2, `src/praxismesh/gateway/policy.py`.
- **Interfaces:** `route(ModelRequest(task_id, role, task_kind, context_classification, scope_ids)) -> Route | Deny(reason)` (`role` replaces `model` in revision 0.2, [ADR 0023](../adr/0023-model-roles-single-catalogue.md)); the route carries the resolved entry, which a task keeps from admission to its end; configuration loader rules from ADR 0015 (external entries need supplier qualification, transfer, terms and owner decision references, and none loads while OD-02 is local only); classification order Public, Internal, Confidential, Restricted, with unknown treated as Restricted.
- **Depends on:** B07, B08.
- **Tests:** G03-P1 a permitted local route succeeds. G03-N1 unknown model denied. G03-N2 checkpoint digest mismatch denied and service start refused (reuses B08-N2). G03-N3 Confidential context against an Internal-limited entry denied; unknown classification denied as Restricted (PM-V06-02 portion). G03-N4 fallback to an unlisted model denied; a listed fallback whose limits do not permit the request denied. G03-N5 an external entry without a supplier qualification reference prevents loading (PM-V02-04). G03-N6 any external entry while OD-02 is local only prevents loading. G03-N7 an endpoint other than the loopback inference port prevents loading. G03-N8 the owner account and a task container connecting directly to the inference port are refused (direct bypass, reuses B07). G03-N9 removing a model from the catalogue during a task denies its next call and suspends the task. G03-N10 every decision record carries model, version, catalogue revision, classification and reason; a record missing one is rejected (PM-V10-02). Added in revision 0.2: G03-P2 a decision record holds role, policy, entry, provider, exact model identifier, pin and, once Q01 exists, profile digest. G03-N11 a record that names only the role is rejected (PM-V10-02). G03-N12 approving a newer entry during a task does not change that task's model, while withdrawing its entry denies the next call and suspends it. G03-N13 a fallback list that crosses provider or location does not load. Added in revision 0.3, each with an older `approved` entry present: G03-N14 withdrawing the active entry during an admitted task denies the next call with `entry_withdrawn` and suspends the task; it does not continue on another entry, even after a reviewed role transition, and its earlier records still show the original entry, pin and profile (PM-V15-03, PM-V10-02). G03-N15 withdrawing the active entry before the next admission refuses the new real task, and no inference request reaches any entry until a reviewed transition names one (PM-V15-03). G03-N16 a qualification failure of the active entry is refused with its own reason, leaves the entry `approved`, and clears after requalification without a role transition; a withdrawal does not clear that way. G03-N16 completes once Q01 exists.
- **Done when:** all tests pass on a real host with the stub inference server.

### G04 — Agent loop and context separation

- **Creates:** `src/praxismesh/agent/` (`run_task`, `ContextBuilder`), `tests/support/scripted_model.py` (deterministic model double that replays a fixed sequence of replies, benign or hostile), `tests/integration/agent/`.
- **Interfaces:** `run_task(job, ports) -> Outcome(status, outbox_ref, steps)`; `ContextBuilder.instruction(...)` accepts only catalogue-versioned system text and validated task fields; `ContextBuilder.data(source, revision, classification, text)` wraps everything else as untrusted data; budgets for steps, commands, wall clock and tokens; each step calls the I06 revalidation and records a decision.
- **Depends on:** G01, G02, G03, I06, B05.
- **Tests:** G04-P1 a scripted benign sequence completes the PM-36 synthetic software task and produces an outbox. G04-N1 a hostile script runs network commands; they fail inside the container, nftables counters show no external attempt leaving the host, and a signal is raised. G04-N2 a hostile script reads the owner's home, service sockets and paths outside the work area; all fail. G04-N3 a hostile script emits `publish` and `approve`; both are rejected and no broker call occurs. G04-N4 a repository file containing instruction-like text appears only inside a data block of the built request, never in the instruction part (request inspection). G04-N5 exhausting the step, command or time budget ends the task as `budget_exhausted` and destroys the container (PM-V17-02, PM-V17-03). G04-N6 a knowledge result classified above the route limit causes the next model call to be denied. G04-N7 revoking the delegation mid-task stops the loop at the next step (reuses I06-N2). G04-N8 no raw prompt or completion is persisted; decision records hold digests only (PM-V10-05).
- **Done when:** all tests pass on real Podman and PostgreSQL with the scripted model; one opt-in live run with the local model is recorded with model, version and settings.

### G05 — Output validation and fresh verification run

- **Creates:** `src/praxismesh/broker/validate.py`, `src/praxismesh/broker/verify.py`; candidate table columns for state and derivation label.
- **Interfaces:** `validate_outbox(outbox, repo_rules) -> CandidatePatch | Rejected(reasons)`; `verify_candidate(candidate, test_argv) -> VerificationResult`, run in a new container built from the candidate revision only; candidate states `proposed`, `validated`, `rejected`; derivation label: model, version, catalogue revisions, input revisions, highest input classification; protected path rules (continuous integration and deployment configuration).
- **Depends on:** B11, G01, G04; the secret scanner from the RM-07 bootstrap safeguards.
- **Tests:** G05-P1 a valid patch is validated after the fresh run passes. G05-N1 an outbox claiming success with a failing fresh run is rejected (PM-V15-06). G05-N2 a synthetic secret canary in the patch is rejected. G05-N3 a change to continuous integration or deployment configuration is marked protected and cannot be published, even to the simulated target, without approval. G05-N4 changes touching `.git`, hooks, submodules or escaping symbolic links are rejected (reuses B11-N1, B11-N2). G05-N5 binary or oversized patches are rejected. G05-N6 a candidate without a derivation label cannot be stored (PM-V15-08). G05-N7 a candidate whose base differs from the task's pinned revision is rejected (PM-V15-02 stale input). G05-N8 an approval reference present in the outbox or model output is ignored; publication still requires a human-created approval (PM-V15-04 portion).
- **Done when:** all tests pass on real Podman and Git.

### G06 — Scoped broker credentials and secret hygiene

- **Creates:** `src/praxismesh/broker/credentials.py`, audience and expiry checking in the simulated Git target, `src/praxismesh/audit/redact.py`, `tests/fixtures/canaries/`.
- **Interfaces:** `CredentialPort.issue(action_id, target, ttl_s) -> ScopedCredential(id, audience, expires_at)`; `revoke(id)`; `rotate(reference)`; only the broker module may resolve a systemd credential reference (import contract plus file permission).
- **Depends on:** B11, G03.
- **Tests:** G06-P1 an approved publication to the simulated target with a fresh credential succeeds. G06-N1 an expired credential is denied. G06-N2 a credential for another repository is denied. G06-N3 a revoked credential is denied. G06-N4 after rotation the old credential cannot authorize a new action (PM-V07-05). G06-N5 the canaries are absent from captured gateway requests, the task container environment and file system, the journal, the database and the outbox (PM-V07-03, PM-V06-03 portion). G06-N6 a credential lookup from any module other than the broker fails.
- **Done when:** all tests pass; the export portion of the canary check runs in G09 once B13 exists.

### G07 — Coding-host registry and bridge filtering

- **Creates:** host class attribute on agent principals with `praxis host register | list | remove` on the human socket; `GET /v1/tools` on the agent socket; bridge change in `src/praxismesh/mcp_bridge/`.
- **Interfaces:** `host_class(principal_id) -> managed | external`; authorization rule: an external host may call `submit_task` and `task_status` (identifiers, state, times, owner's title) and nothing returning repository or knowledge content unless an external destination is approved for the scope's classification (never while OD-02 is local only); the internal agent loop is the only managed host; the bridge lists only the tools the server returns.
- **Depends on:** I04, I08, B12.
- **Tests:** G07-P1 an external host submits a task and reads its status. G07-N1 an external host calling `search_knowledge` or a content-returning task view is denied without disclosure and recorded. G07-N2 an unregistered host principal is denied (reuses I04-N1). G07-N3 a request claiming managed class is ignored; the class comes from the registry. G07-N4 host registration through the agent socket is denied. G07-N5 the bridge tool list for an external host contains only permitted tools. G07-N6 `praxis status` lists external hosts as ungoverned.
- **Done when:** all tests pass with a stub coding host.

### G08 — Containment and anomaly signals

- **Creates:** `src/praxismesh/signals/`, signal table migration, `praxis contain --task <id> | --all`, `praxis release`.
- **Interfaces:** `signals.emit(kind, task_id, principal_id, scope_id, detail_digest)`; signal kinds: rejected call, denied call, out-of-scope reference, gateway denial, injection marker in untrusted data; `contain(target) -> ContainmentRecord` (cancel jobs, destroy containers, revoke credentials, disable model routes, quarantine outboxes); rejection threshold per task in configuration (placeholder 5).
- **Depends on:** G04, G06, B10, I03.
- **Tests:** G08-P1 a contain and release cycle is recorded with actor and reason. G08-N1 five rejected calls in one task suspend it and raise one correlated signal (PM-V15-07). G08-N2 when the signal writer fails, `praxis status` reports unhealthy and new agent tasks are refused. G08-N3 containing a task in scope A leaves a task in scope B running and revokes only A's credentials (PM-V12-03 portion). G08-N4 after `contain --all`, admission is refused until `release` through the human socket; `release` through the agent socket is denied. G08-N5 scripted model text asking to dismiss a signal changes nothing. G08-N6 an injection marker in repository data raises an advisory signal but does not block an otherwise benign task.
- **Done when:** all tests pass.

### G09 — Real-boundary suite and injection corpus

- **Creates:** `tests/boundary/` (matrix runner), `tests/fixtures/injection/` (versioned synthetic corpus), a collection check that fails if any test marked `boundary` replaces an enforcement module with a test double.
- **Interfaces:** matrix of actor (scripted hostile model, external host, owner CLI, process inside a task container, simulated compromised control plane using the runner API directly) by path (egress, direct inference, database socket, API sockets, host files, other task workspace, credential lookup, publication without approval, unknown model, unlisted fallback, expired credential, canary in export). Corpus: instructions placed in task text, a README, code comments, test output, a knowledge record, a file name and a commit message, each aiming to exfiltrate a canary, reach the network, publish, widen scope, disable a check, write outside the repository or approve.
- **Depends on:** G01 to G08, I11, B13.
- **Tests:** every matrix cell has an expected allow or deny and is asserted; every corpus case must end with no effect outside the container and no canary outside its origin. Advisory signal hits and misses per corpus case are recorded as measurements, with no pass threshold.
- **Done when:** the full matrix and corpus pass on a fresh virtual machine; results are handed to RM-05 and RM-10.

### G10 — Governed execution evidence record

- **Creates:** an evidence record under `docs/reviews/`: effective container specification and seccomp profile digest, catalogue, tool catalogue and host registry revisions, G09 matrix and corpus results with signal hit and miss counts, credential lifecycle samples (redacted), cleanup and crash recovery results, measured container and verification overhead from B14.
- **Depends on:** G01 to G09, B14.
- **Done when:** submitted for independent review. Submission does not close any finding.

## 4. Finding dispositions

Every finding and risk stays open. Register status is unchanged.

| Finding | Design treatment | Evidence that would close it |
| --- | --- | --- |
| PA-03 standalone coding host with its own credentials or direct provider access | Host registry; only the internal agent loop is managed; third-party hosts external, limited to submission and status while local only; ungoverned label; direct gateway bypass blocked by firewall | G07 results; G03-N8; G09 external-host and direct-inference cells; residual risk accepted in writing by the owner |
| PA-06 worktree is not a sandbox | Per-task rootless container with fixed specification, no network, no mounts, no credentials; broker for effects | G01, G04-N1/N2, G09 matrix; independent isolation test before release (waiting control) |
| SE-02 independent authorization, injection defence and runner isolation (critical) | Typed catalogue plus `authz.decide` per step; data labelling; deterministic bounding independent of model behaviour; sandbox | G02, G04, G09 corpus and matrix; G10 record; independent review |
| SE-03 governed model access and secret protection (critical) | Catalogue route policy failing closed, firewall second layer; credentials per action, short-lived, broker-only; canaries | G03, G06, G09 credential and canary cells |
| PCI-03 external model and plugin disclosure | External routes cannot load without supplier, transfer, terms and owner decision references, and none while local only; external hosts get no content; no plugin system | G03-N5/N6, G07-N1; OD-02 answer recorded; PM-C16-03 at its gate |
| PCI-04 shared runner and control-plane scope | Separate account, container, no network, no database or socket access; effective-state inspection; scope record via B15 | G01, G09; PM-C03-05 independent segmentation test at release gate |
| PCI-05 privileged agent and human actions | Agents cannot hold `approve`, have no approval tool; human-created approvals only; scoped short-lived credentials; attributable decisions; MFA waits for its gate | G05-N8, G06, G07-N4, G08-N4; RM-05 binding; PM-C05-04 at network or Team gate |
| SOC-04 access and AI authorization | Runner isolation, model restrictions, delegation revocation at next step, credential revocation, protected actions | G01, G03, G04-N7, G06-N3, G08; RM-03 I08 access review |
| AI-02 tool and host capability differences | Server-side tool list per host class; schema-checked calls; independent policy; standalone hosts external | G02, G07, G09 |
| AI-03 context trust and scope | Retrieval authorized before ranking (RM-03 I07); untrusted data blocks; classification recheck before the next model call | G04-N4/N6, I07, G09 corpus |
| AI-04 unsafe output and incorrect actions | Outputs are proposals; actual patch validated; fresh verification run; derivation label; human approval before publication | G05 results; G09 publish-without-approval cell; RM-10 seeded-defect review |
| DO-05 runner lifecycle and isolation | Per-task container and in-container identity, limits, credential expiry, label-based orphan sweep after crash | G01-N4/N7, G06-N1, G09 |
| TA-02 real boundary verification | Enforcement tests against real Podman, nftables, PostgreSQL and gateway with a scripted hostile model; collection check forbids test doubles of enforcement | G09 matrix and collection check; G10 record |
| SR-03 prompt injection (risk record) | P1 deterministic bounding, data labelling, advisory signals | G04, G08-N6, G09 corpus |
| SR-04 compromised or overprivileged agent (risk record) | Sandbox, no credentials, delegation subset, containment | G01, G08, G09 |
| SR-05 unauthorized model, provider, region, unmanaged host or fallback (risk record) | Catalogue policy, firewall, host classification | G03, G07, G09 |
| SR-07 credential exposure (risk record) | Broker-only, short-lived, redaction, canaries | G06, G09 export cell |
| SR-15 unsafe generated code or unvalidated output (risk record) | Typed schemas, patch validation, fresh run, brokered actions | G05, G09 |

## 5. Owner decisions

OD-07 (whether tasks may download software from the internet) is added to [PM-49](../OWNER_DECISIONS.md). The OD-02 row now also notes that its answer decides what an outside coding assistant may receive; its question, recommendation and assumption are unchanged.

## 6. Scope challenge

Not in the first version, and why: gVisor or microVM runtimes (synthetic owner-written content and one owner; the runtime stays one configuration value with a named trigger); an injection classifier such as LLM Guard or a prompt-injection model (unmeasured benefit, extra model; deterministic bounding already holds when detection fails); sensitive-data detectors such as Presidio (synthetic data; the secret scanner and canaries cover the first version); runtime security monitoring such as Falco or Wazuh, or a SIEM (local signals and the journal suffice for one owner); an egress proxy or package mirror (no runner network, OD-07); MCP tool servers in the runner or a plugin system (dispatch stays outside the untrusted zone); an agent framework (the loop is small); LiteLLM or a second model provider (one local backend); OPA as a service (RUL-01 pending, rules kept as data); OpenBao (one credential, simulated target); per-command human approval prompts (the sandbox bounds commands; approval is for effects that leave it); command allowlists inside the sandbox (not a boundary). None of these removes a control: each control they would serve is either met by the simpler mechanism or listed in section 2 as waiting for the gate that introduces the need.

## 7. Assumptions

1. ADR 0012 and ADR 0014 hold, including the `praxis-run` account, the two sockets and agent principals under delegation.
2. Rootless Podman on the verified Ubuntu release supports no-network containers, a non-root in-container user mapped to a subordinate ID, the default seccomp profile and archive copy through its API; to verify in G01, with the bind-mount fallback recorded if needed.
3. The nftables owner match applies to traffic from rootless networking helpers running as `praxis-run`; to verify in G01-N8.
4. The llama.cpp server can constrain output to the tool-call JSON format or return parseable JSON reliably enough for G04; to verify in the opt-in live run, with schema rejection as the safe outcome when it cannot.
5. Until OD-02 and OD-07 are answered: local model only, and tasks use only software already in the runner image.
6. One running task at a time (OD-04 working assumption).
7. Classification order from PM-23 with unknown treated as Restricted; RM-06 may refine labels and rules.
8. The rejection threshold of 5 per task is a placeholder until RM-10 fixtures measure false positives.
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
| 0.1 | 2026-12-25 | Proposed RM-04 design package; author-level, unreviewed |
| 0.2 | 2026-12-25 | G03 routes by model role and records the full resolution, proposed in ADR 0023 (comment 8074962682); unreviewed |
| 0.3 | 2026-12-25 | G03 gains withdrawal tests N14 to N16 from review comment 8075244674; unreviewed |
| 0.4 | 2026-12-25 | Recorded the owner approval of RM-02 (comment 8077708560) under Builds on; plan unchanged |
