# RM-02 Design Package: Minimal Governed Topology and Portability

| Document control | Value |
| --- | --- |
| Identifier | PM-REV-021 |
| Revision | 0.6 |
| Updated | 2026-12-26 |
| Owner | GGCLTMGT |
| Status | Approved by the owner on 2026-12-25; author-level; independent review pending; no test result claimed |
| Package | [RM-02](../REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability) |
| Decisions | [ADR 0012](../adr/0012-minimal-single-host-topology.md), [ADR 0013](../adr/0013-deployment-portability-contract.md) (both approved 2026-12-25) |

## Purpose and scope

Give the owner what is needed to approve the RM-02 decisions and give a developer what is needed to start building: the applicable controls, an ordered build plan and a disposition for each of the twelve RM-02 findings. Scope is the first version: one owner, one Ubuntu host, synthetic data, no cloud. It builds on [PM-36](../PLATFORM_ENGINEERING.md#rm-02-bounded-topology-qualification-plan), [PM-19](../ARCHITECTURE_CONTRACTS.md), [PM-27](../DELIVERY_SCOPE.md) and [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and does not restate them.

## 1. Recommendation

Adopt candidate T1 from PM-36: a modular Python control plane, PostgreSQL, rootless Podman runner containers under a separate account, one llama.cpp inference server and Git, all on one host, communicating over Unix sockets and loopback restricted by account. Task state and job admission live in PostgreSQL tables; no workflow engine, event bus, identity server, secret server, object store or observability stack in the first version. Only a local deployment profile is built; OCI and other providers follow a provider-neutral capability contract after the first version works. Reasons and the full comparison are in the ADRs.

## 2. Controls that apply to this decision

Only first-version needs are listed. "Placement" means this package fixes where the control is enforced and a build task produces its first evidence; the owning package still qualifies it. All verification cases below are planned and unexecuted. Framework links for each subcontrol are in PM-45 and are not repeated.

### Applicable to the first version

| Subcontrol | Verification | What the first version must show | Build task | Qualifying package |
| --- | --- | --- | --- | --- |
| PM-C17-02 Resource budget and admission | PM-V17-02 | Parallel admissions never exceed configured concurrency or budget; unknown cost-bearing request denied | B05 | RM-02 |
| PM-C17-03 Backpressure and bounded execution | PM-V17-03 | Full queue rejects safely; cancellation releases reservations; worker loss does not cause blind re-run; no cross-scope starvation | B05, B06 | RM-02 |
| PM-C17-04 Measured capacity and scale-out decision | PM-V17-04 | Measured envelope from both synthetic workloads; incomplete data blocks any capacity claim; breach yields a proposed change for owner decision (OD-04) | B14 | RM-02 |
| PM-C17-05 Resource health and dependency limits | PM-V17-05 | Inference down, disk full and quota exhaustion cause safe stop without bypassing controls | B08, B14 | RM-02 / RM-09 |
| PM-C03-02 Network and trust boundary inventory | PM-V03-02 | Trust zones in ADR 0012 compared with effective sockets, listeners and firewall rules; unexpected listener fails preflight | B02, B15 | RM-02 |
| PM-C03-03 Ingress and egress mediation | PM-V03-03 (first-version portion) | No outbound network for any PraxisMesh account in the first version; inference reachable only from the control-plane account | B07 | RM-04 |
| PM-C03-01 parent | PM-V03-01 (deny on policy loss) | Missing firewall rule set stops task admission | B07 | RM-04 |
| PM-C03-04 Execution environment isolation | PM-V03-04 | Runner cannot read host paths, reach database or API sockets, or open network connections; authorized benign task succeeds | B06 | RM-04 |
| PM-C04-02 Inventory | PM-V04-02 | Exact versions, digests and licences of all components, including model checkpoint and runner image | B01, B02, B15 | RM-07 |
| PM-C04-03 Hardening | PM-V04-03 | Service hardening options, no default credentials, no unintended listener | B02, B04 | RM-07 |
| PM-C04-05 Configuration provenance | PM-V04-05 | Profile and configuration bound to source revision; unknown or tampered configuration rejected | B02, B04 | RM-07 |
| PM-C05-03 Scoped grants and effective authorization (topology portion) | PM-V05-03 (data-store portion) | Only the control-plane account reaches the database; owner and runner accounts cannot | B03 | RM-03 |
| PM-C05-05 Elevation and segregation of duties | PM-V05-05 | Runtime role cannot migrate or alter audit rows; migration and backup roles separate | B03 | RM-03 |
| PM-C07-03 Secret reference and scoped issuance | PM-V07-03 | Git host credential held only by the control plane through a service credential reference; absent from runner, logs and database | B11 | RM-04 |
| PM-C07-04 At-rest encryption and key separation (export portion) | PM-V07-04 | Encrypted export copy readable only with the separate backup key | B13 | RM-09 |
| PM-C09-03 Supply chain and licensing | PM-V09-03 | Pinned inputs; disallowed licence or missing digest fails | B01, B06 | RM-07 |
| PM-C09-05 Reproducible release and recovery | PM-V09-05 | Clean install and interrupted migration recover through the documented path | B02, B03 | RM-07 / RM-09 |
| PM-C10-07 Evidence availability (protected effect portion) | PM-V10-07 | Protected effect denied when its intent cannot be recorded | B10 | RM-08 / RM-09 |
| PM-C13-02 Compatible protected backups | PM-V13-02 | Export manifest with digests; missing object fails | B13 | RM-09 |
| PM-C13-03 Isolated restoration (portability portion) | PM-V13-03 | Restore to a second clean host passes preflight and integrity checks | B13 | RM-09 |
| PM-C13-04 Dependency continuity | PM-V13-04 | Inference loss preserves safeguards; no unapproved fallback | B08 | RM-09 |
| PM-C15-05 Durable state and uncertain effects (topology portion) | PM-V15-05 | One state authority; a lease-expired job is marked uncertain, not re-run | B05 | RM-05 |
| PM-C01-02 Scope and impact inventory | PM-V01-02 | Synthetic-only local scope record listing accounts, stores, routes and planned effects | B15 | RM-08 |

Topology intents applicable now: PM-VTOP-01 to PM-VTOP-08, PM-VTOP-10 and PM-VTOP-12, with PM-VTOP-03 and PM-VTOP-04 completed together with RM-03, RM-04 and RM-05.

### Controls that wait, and their gate

Waiting never means waived; each blocks the named gate until verified.

| Control | Why it waits | Gate |
| --- | --- | --- |
| PM-C02-04, PM-C02-05 supplier qualification and assurance; PM-C16-03 transfer | No external model or cloud provider in the first version (OD-01, OD-02) | Before enabling an external model route or any hosting profile |
| PM-C14-02 provider physical evidence | Local host only; the owner's premises are recorded as scope evidence, not a pass | Reference hosting gate (ADR 0013) |
| PM-C03-06 network change authorization; PM-C03-07 network detection | No network path beyond loopback in the first version | Before the first outbound route (real Git publication or hosting profile) |
| PM-C07-02 secure channel validation | No outbound TLS until real publication is enabled | Same gate as real publication (RM-07) |
| PM-C03-05 independent segmentation assurance | Requires qualified independent tester | Before affected release acceptance |
| PM-C05-04 authentication and MFA at network entry points | API is a local socket only; approval factor design is RM-04/RM-05 | Before any network-exposed listener, Team mode, or protected publication |
| PM-C04-01 protected infrastructure state | No infrastructure-as-code state in the first version | Reference hosting gate |
| PM-C13-01 full recovery with measured RPO/RTO, PM-C13-05 reopening | Recovery objectives are RM-09 | RM-09, Phase 2 recovery verification |
| PM-C10-04 integrity anchors, PM-C10-03 completeness | Evidence design is RM-08/RM-09 | Before protected publication |
| PM-C08-02 to PM-C08-04 vulnerability coverage of runner image and host packages | Scanner qualification is RM-07/RM-09 | Before first protected release |
| PM-VTOP-09 reference hosting, PM-VTOP-11 second architecture | No hosting profile in the first version | Reference hosting gate |

## 3. Build plan

Repository layout used below: `src/praxismesh/<module>/`, `migrations/`, `deploy/`, `tests/unit/`, `tests/integration/` (real PostgreSQL and Podman), `tests/host/` (fresh virtual machine). Test IDs are `B<task>-P<n>` (positive) and `B<task>-N<n>` (negative); each links to the PM-V ID shown. B01 has been started; its state is under the task. No other task here has been started.

**Pre-condition for all tasks:** the RM-07 repository bootstrap safeguards for executable code (secret scanning before commit and push, dependency licence check) are in place, and the assumptions for OD-01 to OD-03 hold.

**Order:** B01 → B02 → B03 → B04 → B05 → B10 → B06 → B08 → B07 → B09 → B11 → B12 → B13 → B14 → B15. B01 to B04 can start as written.

### B01 — Repository skeleton and dependency rules

- **Creates:** `pyproject.toml`, `uv.lock`, empty packages `api`, `cli`, `config`, `doctor`, `state`, `tasks`, `jobs`, `runner`, `gateway`, `broker`, `knowledge`, `artifacts`, `audit`, `export`, `mcp_bridge`; import contracts file; `tests/unit/test_import_contracts.py`; dependency inventory generated from the lockfile.
- **Interfaces:** dependency direction: `api`, `cli`, `mcp_bridge` → `tasks`, `knowledge`; `tasks` → ports for `jobs`, `runner`, `gateway`, `broker`, `audit`; only `state` imports the database driver; no module imports `api` or `cli`; adapters depend on ports, never the reverse.
- **Depends on:** RM-07 bootstrap safeguards.
- **Tests:** B01-P1 contracts pass. B01-N1 a fixture importing the driver outside `state` fails. B01-N2 `gateway` importing `runner` fails. B01-N3 a fixture dependency with a disallowed licence fails the licence check (PM-V09-03).
- **Done when:** a clean clone runs `uv sync --frozen` and the unit tests pass; the inventory lists direct and transitive packages with version, digest and licence, each licence marked verified or to verify (PM-V04-02).
- **As built (2026-12-26, unreviewed):** `tools/check_import_contracts.py` checks `src/praxismesh` against `tools/import-contracts.toml`. It is project code, because the contracts also cover rules that are not about imports between packages (no input or output in `tools`, one output module in `cli`), and it adds no dependency. Everything that is not listed is refused, so a later task that needs a new dependency between packages adds it to the contracts and to the table in the test. `agent` is held to the same rule as `tools`: no input or output. The interface of a package is its module `port`. The contracts name `psycopg` as the database driver; it is not installed, and its reciprocal licence needs a review before B03 adds it. `tools/delivery/supply_chain.py inventory` lists the packages of `uv.lock` with version, digests and licence, and fails on a licence outside the PM-33 list. The one exception is a development tool that has a review record and is not given to others: it is listed as to verify. D06 extended this script with the policy file, the SBOM and the stricter rules, and wrote the locked versions in the records; [PM-REV-026](2026-12-25-rm07-design-package.md) describes them. From the later packages: the packages of PM-REV-023 and PM-REV-025 exist, coverage.py, mypy and ruff are locked but not used yet, and `jsonschema` and `git filter-repo` have records but are not installed. The tests use `unittest`; pytest comes with T01. Not done yet: no licence is verified by a person. The records cover the Python packages, PostgreSQL, the driver and the two planned components; those for Podman, llama.cpp, Git and restic are still to be written, each before the task that installs it.

### B02 — Host profile, service accounts and preflight

- **Creates:** `deploy/profiles/contract.yaml`, `deploy/profiles/local-ubuntu.yaml`, `deploy/sysusers/praxis.conf` (accounts `praxis`, `praxis-run`, `praxis-llm`, group `praxis-clients`), `deploy/install.sh`, `deploy/uninstall.sh`, `src/praxismesh/doctor/`.
- **Interfaces:** `praxis doctor [--json]` returns zero only when every mandatory capability in the contract is met; named checks: OS release and architecture, cgroup v2, subordinate ID ranges for `praxis-run`, rootless Podman usable by `praxis-run`, PostgreSQL version and socket-only, listeners limited to the allowlist, free disk, firewall rule set loaded.
- **Depends on:** B01; OD-03 assumption.
- **Tests:** B02-P1 fresh Ubuntu virtual machine passes after install. B02-N1 an extra TCP listener owned by a PraxisMesh account fails (PM-V03-02). B02-N2 PostgreSQL listening on TCP fails. B02-N3 missing subordinate IDs fails. B02-N4 unknown key in the profile fails (PM-V04-05). B02-N5 uninstall leaves no account, unit or data directory.
- **Done when:** install from pinned inputs on a fresh virtual machine is recorded with package versions and checksums (PM-VTOP-02 portion) and all tests pass.

### B03 — PostgreSQL roles, connection boundary and migration baseline

- **Creates:** `deploy/postgres/` (client authentication and identity map fragments, `listen_addresses` empty), `migrations/` baseline, `src/praxismesh/state/` (connection factory, transaction helper).
- **Interfaces:** roles `praxis_migrate` (owns schemas; used only by `praxis migrate`), `praxis_app` (runtime; not owner; no superuser or row-security bypass), `praxis_audit_writer` (insert only on the audit schema), `praxis_backup` (read only, used by export). Operating system account `praxis` maps to the runtime and audit roles only.
- **Depends on:** B02. RM-03 adds tenant columns and row security on top.
- **Tests:** B03-P1 runtime role reads and writes application tables. B03-N1 runtime role `ALTER TABLE` denied (PM-V05-05). B03-N2 update or delete of an audit row denied. B03-N3 TCP connection refused. B03-N4 owner account and `praxis-run` cannot connect (PM-V05-03 data-store portion). B03-N5 interrupted migration leaves a recoverable state and reruns cleanly (PM-V09-05).
- **Done when:** all tests pass against a real PostgreSQL in integration tests.

### B04 — Control-plane service and local API

- **Creates:** `deploy/systemd/praxis.service` (hardening options set), `src/praxismesh/api/`, `src/praxismesh/config/`, `praxis status`.
- **Interfaces:** HTTP API version `/v1/` on `/run/praxis/api.sock`, mode 0660, group `praxis-clients`; caller identity from socket peer credentials mapped to a stable principal ID (schema from RM-03); `/v1/health`; configuration schema rejects unknown keys and unknown model endpoints; no TCP listener.
- **Depends on:** B03.
- **Tests:** B04-P1 owner runs `praxis status`. B04-N1 account outside the group cannot open the socket. B04-N2 group member without a registered principal is denied and logged. B04-N3 unknown configuration key prevents start. B04-N4 hardening report recorded and compared with the baseline (PM-V04-03).
- **Done when:** service starts under the `praxis` account and all tests pass.

### B05 — Job admission, leases and resource budgets

- **Creates:** `src/praxismesh/jobs/`; migration for jobs, limits and reservations tables.
- **Interfaces:** `admit(task_id, scope_id, request) -> Admitted | Queued | Rejected(reason)`, in one transaction with the budget reservation; `claim(worker_id) -> Job | None` using row locks that skip locked rows, with a lease; `heartbeat`, `complete`, `cancel`. Limits from configuration: global and per-scope concurrency, queue depth, deadline, token budget. Default until OD-04 is answered: one running task.
- **Depends on:** B03. RM-05 owns task-state transitions; B05 owns only admission and claim.
- **Tests:** B05-P1 an admitted job is claimed and completed. B05-N1 fifty parallel admissions against a limit of one start exactly one and never exceed the budget (PM-V17-02). B05-N2 full queue returns `Rejected` with reason (PM-V17-03). B05-N3 cancelling a queued job releases its reservation. B05-N4 killing a worker lets the lease expire and marks the job uncertain without re-running it (PM-V15-05). B05-N5 a flooding scope does not block another scope's admission. B05-N6 an unknown cost-bearing request type is denied.
- **Done when:** all tests pass against real PostgreSQL with concurrent clients.

### B06 — Runner account and rootless container launcher

- **Creates:** `deploy/systemd/praxis-runner-api.socket` and `.service` (Podman API service running as `praxis-run`, socket group `praxis`), runner base image definition pinned by digest, `src/praxismesh/runner/`.
- **Interfaces:** `RunnerPort.start(task_id, image_digest, inbox_bundle, limits) -> RunHandle`; `exec(handle, argv, timeout) -> ExecResult`; `collect(handle) -> Outbox`; `destroy(handle)`. The container specification is fixed in code: no network, read-only root, temporary writable work area, all capabilities dropped, no new privileges, CPU, memory and process limits, read-only inbox and writable outbox only, image by digest only.
- **Depends on:** B02, B04, B05.
- **Tests:** B06-P1 a benign fixture applies a change and runs its tests. B06-N1 reading the owner's home or the control-plane data directory fails (PM-V03-04). B06-N2 the API and database sockets are absent inside the container. B06-N3 any outbound connection fails. B06-N4 a process bomb is capped. B06-N5 a memory hog is stopped and reported as a resource failure (PM-V17-03). B06-N6 an image referenced by tag, a host mount request or a network request is rejected before start. B06-N7 after `destroy`, and after a control-plane crash followed by the orphan sweep, no container or volume remains.
- **Done when:** all tests pass on a real host; results are handed to RM-04 for isolation sufficiency review.

### B07 — Host network restrictions

- **Creates:** `deploy/nftables/praxis.nft`; preflight check in `doctor`.
- **Interfaces:** inference port on loopback accepts only the `praxis` account; outbound traffic from `praxis`, `praxis-run` and `praxis-llm` is dropped in the first version (publication is simulated locally).
- **Depends on:** B02, B08.
- **Tests:** B07-P1 `praxis` reaches the inference port. B07-N1 the owner account is refused. B07-N2 each PraxisMesh account is refused when connecting to an external address (PM-V03-03 portion). B07-N3 with the rule set removed, the control plane refuses new admissions (PM-V03-01).
- **Done when:** all tests pass on a real host.

### B08 — Inference service slot and model gateway

- **Creates:** `deploy/systemd/praxis-llm.service` (llama.cpp server as `praxis-llm`, loopback), `config/models.yaml` (name, checkpoint digest, licence reference, location, capabilities, context limit), `src/praxismesh/gateway/`. Added in revision 0.2 ([ADR 0023](../adr/0023-model-roles-single-catalogue.md)): the catalogue starts with `roles` (`primary`, `fast`, `review`; `hold` or `follow`; an explicit `current` entry since revision 0.3), `families` (ordered entries) and pinned `entries` with a state; `tools/check_model_names.py` in routine CI.
- **Interfaces:** `GatewayPort.complete(request, scope, reservation) -> ModelResult`; the request names a model role, never a model, and `resolve(role, catalogue) -> Entry | Deny(reason)` is a pure function (revision 0.2); checks catalog entry, local-only setting (OD-02) and remaining token reservation; records usage.
- **Depends on:** B04, B05; checkpoint chosen under RM-10 (a small openly licensed checkpoint may be used for wiring after licence review).
- **Tests:** B08-P1 deterministic stub server in routine CI; opt-in live run on the host. B08-N1 a model not in the catalog is denied. B08-N2 checkpoint digest mismatch prevents service start. B08-N3 an external endpoint in configuration is rejected while OD-02 is local only. B08-N4 backend unavailable suspends the task as dependency unavailable, with no fallback (PM-V17-05, PM-V13-04). B08-N5 token use beyond the reservation stops the call. Added in revision 0.2: B08-P2 changing only the catalogue moves a following role to a newer approved stub entry, with no code change; a held role stays. B08-N6 a newer `candidate` or a `withdrawn` entry is never resolved for a real task, and an unknown role is denied (PM-V15-03). B08-N7 an entry without an exact pin, or with an alias as its model, does not load (PM-V04-02). B08-N8 when the resolved entry fails its digest check, the call is denied and no older entry is used. B08-N9 a catalogue identifier planted in code, a template, a prompt, a contract or another configuration file fails the repository check (PM-V04-05). B08-N10 a catalogue whose local roles resolve to different entries on the single inference server does not load. Added in revision 0.3: B08-N11 withdrawing the current entry of a following role while an older entry is still `approved` makes `resolve` return `Deny(entry_withdrawn)`, never the older entry (PM-V15-03). B08-N12 a catalogue does not load when a role's `current` is missing or unknown, when a following role's `current` lies outside its family or is older than another `approved` entry of it, or when a role's current entry has been deleted instead of withdrawn (PM-V04-05).
- **Done when:** all tests pass; the live run is recorded with model, version and settings.

### B09 — Knowledge repository and rebuildable search

- **Creates:** `src/praxismesh/knowledge/`; migration for knowledge records and a full-text index.
- **Interfaces:** `publish(record, scope) -> revision`; `search(query, scope, limit)`; `rebuild_index(revision)`.
- **Depends on:** B03. RM-03 and RM-06 add scope authorization and classification.
- **Tests:** B09-P1 a published record is found with its Git revision. B09-N1 after dropping the index, rebuild returns identical results. B09-N2 a record referencing a missing Git revision is rejected. B09-N3 result count never exceeds the limit.
- **Done when:** all tests pass on real PostgreSQL and Git.

### B10 — Artifact store and audit append

- **Creates:** `src/praxismesh/artifacts/`, `src/praxismesh/audit/`; audit schema migration.
- **Interfaces:** `artifacts.put(bytes) -> sha256`, `artifacts.get(sha256)` verifies the digest; files read-only and owned by `praxis`. `audit.record(event)` through `praxis_audit_writer`; `audit.record_intent(operation)` must succeed before any protected effect (contract from PM-19).
- **Depends on:** B03.
- **Tests:** B10-P1 put and get round trip. B10-N1 a tampered file is detected. B10-N2 a duplicate put is idempotent. B10-N3 `praxis-run` cannot read the store. B10-N4 with the audit insert grant revoked, a protected effect is denied (PM-V10-07).
- **Done when:** all tests pass.

### B11 — Action broker and simulated Git publication

- **Creates:** `src/praxismesh/broker/` with a Git host adapter interface and a local bare-repository target; service credential reference for the future real host.
- **Interfaces:** `apply_patch(task_id, outbox) -> CandidateRevision` in a scratch clone with hooks disabled; `publish(candidate, approval_ref) -> PublicationResult`, which refuses without an approval reference (binding defined by RM-05).
- **Depends on:** B06, B10. RM-05 approval binding and RM-07 publication controls gate real publication.
- **Tests:** B11-P1 a valid patch publishes to the simulated target. B11-N1 a patch adding a hook or touching `.git` is rejected. B11-N2 a symbolic link escaping the work tree is rejected. B11-N3 publish without approval reference is denied and recorded. B11-N4 a synthetic credential canary never appears in the journal, database or runner outbox (PM-V07-03). B11-N5 a real remote host in configuration is rejected while publication is unqualified.
- **Done when:** all tests pass.

### B12 — CLI task flow and coding-host bridge

- **Creates:** task commands in `src/praxismesh/cli/`; `src/praxismesh/mcp_bridge/`.
- **Interfaces:** `praxis task submit | status | show | cancel`; bridge tools `submit_task`, `task_status`, `search_knowledge`; the bridge holds no credentials and talks only to the API socket.
- **Depends on:** B04, B05, B09.
- **Tests:** B12-P1 CLI and bridge submissions resolve to the same principal. B12-N1 approval and publication operations are not reachable through the bridge. B12-N2 a malformed task payload is rejected (PM-V15-02 portion).
- **Done when:** all tests pass with a stub coding host.

### B13 — Export, restore and portability check

- **Creates:** `src/praxismesh/export/`; `praxis export --to <dir>`, `praxis restore --from <dir>`; manifest schema version 1 (database dump digest, Git bundle digests, artifact digests, profile and schema versions, creation time); optional encrypted copy with a separate key.
- **Depends on:** B03, B09, B10.
- **Tests:** B13-P1 export, then restore on a second clean virtual machine; preflight passes and record counts and digests match (PM-V13-02, PM-V13-03, PM-VTOP-07 portion). B13-N1 an altered file stops restore. B13-N2 a missing artifact stops restore. B13-N3 a newer manifest schema stops restore. B13-N4 restore into a non-empty installation is refused. B13-N5 the encrypted copy cannot be read without the backup key (PM-V07-04).
- **Done when:** all tests pass; deletion and revocation reconciliation stays with RM-09 and RM-03.

### B14 — Measurement harness and envelope report

- **Creates:** `tests/perf/` harness and two synthetic workloads from PM-36 (a small tested software change; a validated configuration change); report template.
- **Interfaces:** per-account resource accounting from service slices; idle and peak CPU, memory and disk; install time; task latency with inference separated from platform overhead; behaviour at queue saturation.
- **Depends on:** B05 to B12; model from RM-10.
- **Tests:** B14-N1 any failed run or missing metric marks the report incomplete and no threshold is proposed (PM-V17-04). B14-P1 a complete run produces proposed thresholds and a proposed resource change record for OD-04.
- **Done when:** three repeated runs of both workloads are recorded with host specification, versions and settings.

### B15 — Topology evidence pack

- **Creates:** an evidence record under `docs/reviews/`: effective versus intended trust zones and listeners, final dependency inventory, negative test summary, synthetic scope record (PM-V01-02, PM-V03-02, PM-VTOP-01, PM-VTOP-10, PM-VTOP-12).
- **Depends on:** B01 to B14; RM-03, RM-04 and RM-05 for PM-VTOP-03 and PM-VTOP-04.
- **Done when:** submitted for independent review. Submission does not close any finding.

## 4. Finding dispositions

Every finding stays open. Its register status is unchanged.

| Finding | Design treatment | Evidence that would close it |
| --- | --- | --- |
| PA-01 too many services, no minimum graph | ADR 0012: five processes, everything else not used, required versus optional recorded | B15 graph and inventory; B02 clean install; B14 footprint; PM-VTOP-01, -02, -05 |
| PA-08 no executable portability interface | ADR 0013 capability contract, local profile, provider identifiers outside the core | B02 contract conformance; B13 restore on second host; PM-VTOP-08 |
| PA-11 stack not validated against versions, licences, workloads | Component choices with alternatives; licences to verify in B01 inventory; model left to RM-10 | B01 inventory with verified licences; B14 measured workloads; PM-VTOP-02, -10 |
| AI-10 excessive first-package complexity (design approved, verification open) | One local backend, one coding-host bridge, agent loop in control plane, external route off | B08 and B12 tests; PM-VTOP-03 with RM-10 qualification |
| SW-01 module and dependency boundaries | Modular monolith with import contracts; runner separated by account and container | B01 contract tests; B06 boundary tests; PM-VTOP-01, -04 |
| SW-08 unnecessary abstraction | Ports only at real variability points (runner, gateway, Git host); no workflow engine, queue library or plugin system | B01 contract review; B15 inventory; PM-VTOP-10 |
| DO-01 unqualified minimal deployment | Local profile, preflight, separate runner account, socket-only state | B02, B03, B06, B07 tests; B14; PM-VTOP-02, -04, -05 |
| DO-09 provider parity | Local first; OCI and others only after contract conformance | PM-VTOP-08 now; PM-VTOP-09 and -11 at the reference hosting gate |
| DO-11 capacity and availability assumptions | Limits enforced from configuration; one running task by default; no availability promise for one host | B05 tests; B14 measurements; PM-VTOP-05, -06, -12 |
| PR-01 unmeasured resource envelope | Measurement harness with incomplete-data rule | B14 report on the owner's host; PM-VTOP-05 |
| PR-05 unspecified service-level acceptance | Targets proposed from measurements, then owner decision (OD-04) | B14 report plus recorded owner decision; PM-VTOP-05, -12 |
| PR-07 scale-out and provider claims | Scale-out only from measured thresholds and owner decision; no provider claim before conformance | PM-C17-04 record; PM-VTOP-08, -12 |

## 5. Owner decisions

OD-01 to OD-04 are recorded in [PM-49](../OWNER_DECISIONS.md) with recommendations and working assumptions.

## 6. Scope challenge

Not in the first version, and why: the workflow engine (the database already provides one state authority); the event bus (no second consumer); the identity server and the secret server (one owner, one host; operating system accounts and service credentials are enough); the object store (files with digests are enough); the observability stack (journal and status commands meet DO-10); vector embeddings (full-text search first, measured by RM-06); infrastructure-as-code and configuration management (no cloud host); the dashboard (PM-27); a second inference backend or external model route (AI-10, OD-02). None of these removes a security or compliance control: the controls they would have supported are either met by the simpler component or wait for the gate that introduces the component.

## 7. Assumptions

1. The host is a current Ubuntu LTS release with systemd, cgroup v2 and distribution packages for PostgreSQL and Podman; exact releases and package versions to verify in B02.
2. llama.cpp server, Podman's REST API service under a non-root account, and service credentials behave as described; to verify in B06 and B08.
3. Python remains the single application language (PM-14 candidate); no Go or Rust component in the first version.
4. The public repository host is the later Git host adapter target; the first version publishes only to a simulated local target.
5. Named control owners are still pending (BL-007); roles above are proposed.

## Related documentation

- [Remediation plan](../REMEDIATION_PLAN.md)
- [Findings register](../FINDINGS_REGISTER.md)
- [Blocker register](../REMEDIATION_BLOCKERS.md)
- [Session continuity](../SESSION_CONTINUITY.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-02 design package; author-level, unreviewed |
| 0.2 | 2026-12-25 | B08 gains model roles, pinned entries and a stray identifier check, proposed in ADR 0023 (comment 8074962682); unreviewed |
| 0.3 | 2026-12-25 | B08 gains an explicit current entry and withdrawal tests N11 and N12 from review comment 8075244674; unreviewed |
| 0.4 | 2026-12-25 | Recorded owner approval of RM-02 (comment 8077708560); plan unchanged |
| 0.5 | 2026-12-26 | Recorded how B01 was built and what is outstanding; plan unchanged |
| 0.6 | 2026-12-26 | Updated the B01 record for the licence rules of build task D06; plan unchanged |
