# ADR 0015: Governed agent execution, tool mediation and model access for the first version

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0015 |
| Revision | 0.2 |
| Date | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; unreviewed; not approved |
| Package | [RM-04](../REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access) |
| Design package | [PM-REV-023](../reviews/2026-12-25-rm04-design-package.md) (controls, build plan, finding dispositions) |
| Builds on | [ADR 0012](0012-minimal-single-host-topology.md) and [ADR 0014](0014-identity-scope-ownership-isolation.md) (both Proposed); [ADR 0005](0005-model-governance.md) and [ADR 0009](0009-ai-threat-prevention.md) (approved direction) |

Status: Proposed

## Context and requirements

[ADR 0009](0009-ai-threat-prevention.md) and [PM-22](../AI_THREAT_DEFENSE.md) set the direction: deterministic authorization is authoritative, detectors are advisory, execution is isolated. [PM-19](../ARCHITECTURE_CONTRACTS.md#managed-execution-and-model-access) states the managed execution contract and [PM-07](../MODEL_GOVERNANCE.md) the model catalogue and fail-closed resolution. [ADR 0012](0012-minimal-single-host-topology.md) placed the pieces on one host: the agent loop runs in the control-plane worker, untrusted commands run in rootless Podman containers under the separate account `praxis-run` with no network, the model gateway is an in-process module in front of one local llama.cpp server, and the action broker publishes only to a simulated local target. [ADR 0014](0014-identity-scope-ownership-isolation.md) gave agents their own principals acting under a recorded delegation, and one authorization module, `authz.decide`, called before every model call, runner command and broker action.

What is still missing, and what this record decides: how strong the execution sandbox must be, what an agent is allowed to ask for and how each request is checked, how model routes and coding hosts are classified and enforced, how credentials stay out of reach of the model and the sandbox, how model output is validated before it has any effect outside the sandbox, and how the boundary is tested for real.

**Operating mode:** Solo, one owner, one Ubuntu host, synthetic data only during qualification ([PM-45 scope and activation contract](../CONTROL_IMPLEMENTATION_DESIGN.md#scope-and-activation-contract)), local model only while [OD-02](../OWNER_DECISIONS.md) keeps its working assumption.

**Findings treated:** PA-03, PA-06, SE-02, SE-03, PCI-03, PCI-04, PCI-05, SOC-04, AI-02, AI-03, AI-04, DO-05, TA-02. **Risks:** SR-03, SR-04, SR-05, SR-07, SR-15.

**Requirements this decision must meet:**

1. The model is treated as fully untrusted. Its output is a proposal; no model output, and no content it reads, can widen scope, reach the network, read a credential, approve, publish or change policy. This holds even if the model follows an injected instruction perfectly.
2. Every agent request is a typed tool call checked against a versioned tool catalogue and authorized by `authz.decide` with the task's stored principal, delegation, tenant and scope before it runs. Malformed, unknown or out-of-catalogue calls are rejected and recorded.
3. Untrusted commands run per task in an operating-system-enforced sandbox: no network, no host mounts beyond the task's own inputs and outputs, no host or service sockets, no credentials, all capabilities dropped, resource limits, cleanup after completion and after a crash. A Git worktree is not a boundary.
4. Model access goes only through the gateway, which checks model, version, location, classification, task kind and budget against the catalogue and fails closed. No unlisted fallback. The host firewall independently prevents any PraxisMesh account from reaching another endpoint.
5. A coding host is classified as managed only when PraxisMesh controls all of its model calls and tool effects; every other host is external and receives only what policy allows for an external destination.
6. Credentials are referenced, not copied; they are issued per broker action, scoped to one target and short-lived, never placed in model context, sandbox, journal, database or export.
7. Effects outside the sandbox happen only through the broker, after deterministic validation of the actual artifact and a fresh verification run that does not trust the model's own report. Protected effects need an approval that only a human principal can create; an agent cannot approve its own action.
8. Enforcement is verified against the real components (Podman, nftables, PostgreSQL, gateway), including denied paths, with a scripted adversarial model rather than relying on the behaviour of a real model.
9. No new mandatory service, paid dependency or classifier.

## Security, privacy, compliance and licensing impact

Applicable first-version subcontrols, their PM-V verification IDs and the controls that wait are listed in [PM-REV-023 section 2](../reviews/2026-12-25-rm04-design-package.md#2-controls-that-apply-to-this-decision). In summary this decision qualifies PM-C03-01, PM-C03-04, PM-C15-03 and PM-C07-03 for the first version, supplies the first-version portions of PM-C03-03, PM-C07-01, PM-C07-05, PM-C15-02, PM-C15-04, PM-C15-06, PM-C15-07, PM-C15-08, PM-C02-04, PM-C05-03, PM-C05-05, PM-C05-06, PM-C06-02, PM-C06-03, PM-C10-02, PM-C10-05, PM-C12-03 and PM-C17-02/03, and leaves PM-C05-04 (multi-factor authentication (MFA)), PM-C07-02, PM-C16-03, PM-C03-05, PM-C03-06, PM-C03-07, PM-C08-03 and PM-C11-01 waiting for named gates. Framework links per subcontrol are in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and are not repeated. No PCI DSS, SOC 2 or ISO/IEC 27001 applicability or compliance is claimed.

**Trust boundaries added to the ADR 0012 and ADR 0014 zones:**

| Boundary | Enforced by | What crosses it |
| --- | --- | --- |
| Model output to agent loop | Tool catalogue schema validation, then `authz.decide` with stored task context | Only catalogued tool calls with valid arguments |
| Agent loop to task container | Podman API of `praxis-run`; container specification fixed in code | `exec` of an argument vector with timeout and output cap; archive copy in and out |
| Task container to anything else | No network namespace interface, user namespace with a non-root in-container user, dropped capabilities, seccomp, no host mounts, nftables owner rules as a second layer | Nothing; outputs are pulled by the control plane |
| Untrusted content to model context | Context builder labels every non-instruction input as data with source, revision and classification | Data blocks only; never system instructions |
| Agent loop to model | Gateway route decision against the catalogue; nftables limits the inference port to the `praxis` account | Requests to catalogued, policy-permitted models only |
| Candidate change to effect | Broker validation, fresh verification run, human-created approval reference (binding by RM-05) | Validated candidate revisions only |
| Coding host to control plane | Agent socket (ADR 0014) plus host class from the registry | For external hosts: task submission and status only while OD-02 is local only |

**Residual risks:**

- One kernel serves the host and every task container. A kernel or runtime escape lands as an unprivileged subordinate user ID of `praxis-run` that owns no host files, but it is still on the owner's computer. Accepted for synthetic qualification data; the gate for a stronger runtime is in *What would change the recommendation*.
- All task containers run under the same `praxis-run` account, so an escape from one could reach another task's container. The default of one running task (OD-04 working assumption) limits exposure; the per-task cross-workspace canary is tested anyway.
- Any program running under the owner's own login account, including a coding assistant with its own online model account, can use the human socket or its own provider directly. PraxisMesh cannot govern that path; it labels such hosts external and limits what it gives them, and the confirmation for protected actions is RM-05 ([ADR 0014](0014-identity-scope-ownership-isolation.md) residual risks).
- Advisory injection signals will miss attacks and raise false alarms; they never authorize or deny. Requirement 1 bounds what a successful injection can do, but a model can still produce a plausible but wrong change inside the sandbox; the fresh verification run and human review before publication (RM-05, RM-10) are the treatment.

**Licensing:** no component beyond ADR 0012 is added except the Python `jsonschema` library; its licence and version are *to verify* in build task B01 under [PM-33](../LICENSE_GOVERNANCE.md). Podman, its OCI runtime, its default seccomp profile and gVisor licences are *to verify*; none is asserted here.

## Alternatives and qualification

Scored qualitatively against the [PM-14](../TECHNOLOGIES.md) selection criteria. No measurement exists, so no figure is claimed; performance entries are *to measure*.

### Execution sandbox

| Criterion (PM-14 weight) | **S1 Rootless Podman, default runtime, hardened fixed specification (recommended)** | S2 S1 with gVisor (`runsc`) as the runtime | S3 MicroVM per task (Kata Containers or Firecracker) | S4 bubblewrap or systemd sandboxing without images | S5 Git worktree under a separate account |
| --- | --- | --- | --- | --- | --- |
| Suitability (25%) | Meets requirement 3 with the component ADR 0012 already uses | Meets requirement 3 with a smaller kernel attack surface | Meets requirement 3 with a separate guest kernel | No image management; reproducible toolchains harder | Fails requirement 3 (PA-06) |
| Security and reliability (20%) | Kernel shared; user namespace, seccomp, no network, no capabilities | Most system calls handled in user space; compatibility gaps for some build tools (to verify) | Strongest separation; more moving parts | Similar kernel features, more hand-built configuration to get right | No network or file system boundary |
| Licensing (20%) | Already reviewed under B01 | One more runtime to review (to verify) | Hypervisor and guest image to review | Small | Nothing new |
| Maintainability (15%) | Distribution package | Separate package source outside the Ubuntu archive (to verify) | Kernel images, KVM access, more upgrades | Custom cgroup and namespace wiring | Trivial |
| Performance (10%) | Container start per task (to measure) | System call overhead on builds and tests (to measure) | VM start per task (to measure) | Fast (to measure) | Fastest |
| Portability (5%) | AMD64 and ARM64 packages (to verify) | Architecture support (to verify) | Needs hardware virtualization | Linux only | Any |
| Operating cost (5%) | None | Low | Higher memory per task | None | None |

### Tool mediation and authorization

| Option | Fit | Decision |
| --- | --- | --- |
| **T1 In-process typed tool catalogue (JSON Schema documents, validated with `jsonschema`), authorization through `authz.decide`, effects outside the sandbox only through the broker (recommended)** | One process, no extra service; catalogue digest is the tool policy revision; schemas share the format coding-host tool protocols use | Adopt |
| T2 Model Context Protocol (MCP) tool servers inside the runner, called by the model directly | Puts tool dispatch inside the untrusted zone and needs a channel from runner to model | Reject for the first version |
| T3 General agent framework tool layer | Large dependency surface for a loop of a few hundred lines; framework defaults may add network tools | Reject |
| T4 Policy engine (OPA or CEL) for tool authorization | RUL-01 has not selected an engine ([PM-48](../RULES_ENGINE.md)); the first-version rules are capability and allowlist checks | Revisit when RUL-01 selects an engine; the catalogue keeps rules as data so they can move |

### Model route enforcement

| Option | Fit | Decision |
| --- | --- | --- |
| **M1 In-process gateway policy over a versioned catalogue, plus host firewall owner rules (recommended, ADR 0012)** | Two independent layers; no extra process | Adopt |
| M2 LiteLLM proxy as a separate service | Useful when several providers are approved; one local backend does not need it | Revisit with the first approved external provider |
| M3 Egress allowlist proxy only, no catalogue | Controls destinations but not model, version, classification or task kind | Reject as the only layer |

### Injection defence

| Option | Fit | Decision |
| --- | --- | --- |
| **P1 Deterministic bounding (requirements 1 to 7), instruction and data separation with labelled data blocks, simple deterministic signals (recommended)** | Holds even when injection succeeds; no model or classifier dependency | Adopt |
| P2 P1 plus an advisory classifier (for example LLM Guard or a prompt-injection model) | Extra model, memory and false positives; effectiveness unknown (to measure) | Revisit when RM-10 fixtures show a measured benefit |
| P3 Classifier as a gate | Contradicts ADR 0009; a missed detection would authorize | Reject |

### Coding-host classification

| Option | Fit | Decision |
| --- | --- | --- |
| **H1 Host registry; the internal agent loop is the only managed host; every third-party coding host is external and gets submission and status tools only while OD-02 is local only (recommended)** | Matches PM-19; no claim of control PraxisMesh does not have | Adopt |
| H2 Accept a host's self-declared class | A host could claim managed status | Reject |
| H3 Disable all coding-host integration | Loses the one approved host integration (PM-30) for little gain: status-only tools disclose almost nothing | Reject |

## Decision and consequences

**Recommended:** S1 with T1, M1, P1 and H1.

**Sandbox (refines ADR 0012 build task B06)**

- One container per task, created from an image referenced by digest and loaded at install (`--pull=never`), destroyed at the end of the task, and removed by an orphan sweep at control-plane start for any container labelled with a task that is not running.
- Fixed specification, not configurable: no network (`--network=none`), all capabilities dropped, no new privileges, default seccomp profile with its digest recorded, read-only root file system, size-limited temporary work area, non-root user inside the container mapped to a subordinate ID of `praxis-run`, process, memory (no swap), CPU and open file limits, no devices, environment built from an allowlist with no proxy or credential variables. Configuration can tighten limits within bounds but cannot change network, mounts, privileges or image source.
- No host bind mounts. The control plane copies the task's Git bundle into the created container and copies the outbox archive out through the Podman API, with a size cap. If the API cannot do this on the verified Podman release (*to verify* in G01), per-task read-only inbox and write-only outbox directories are the fallback.
- The specification sent to Podman is checked by a golden test, and the effective settings of a running container are inspected by `praxis doctor`, so enforcement is verified, not assumed from configuration.
- The OCI runtime is one configuration value. Only the default runtime is qualified for the first version; `runsc` is accepted only after the G01 and G09 suites pass with it.

**Agent loop and tools**

- The loop runs in the control-plane worker. Each step: build context, call the gateway, validate the reply as a tool call, call `authz.decide` with the stored task context, dispatch, cap and label the result, record the decision. Per-task budgets: maximum steps, commands, wall clock and tokens (reserved through B05).
- Tool classes: `sandbox` tools (`read_file`, `list_dir`, `search_code`, `write_file`, `apply_edit`, `run` with an argument vector and timeout) execute inside the task container; `knowledge` tools (`search_knowledge`) execute in the control plane under the task's database context and return labelled data; `finish` ends the loop. There is no tool for network access, Git remotes, approval, publication, grants, configuration, other tasks or the host.
- Command allowlists inside the sandbox are not used as a security boundary; the sandbox is the boundary. Path checks in tool arguments exist to keep records clean and reject obvious misuse.
- Context: trusted instructions are the catalogue-versioned system text and the validated task specification. Repository content, command output, knowledge results and file names enter only as data blocks labelled with source, revision, classification and `untrusted`. When a knowledge result raises the context classification, the gateway route is rechecked before the next call.
- Raw prompts and completions are not stored by default (PM-07); decision records keep digests, tool names, argument digests, outcome and reasons.

**Model routes and coding hosts**

- Catalogue entries (refines B08): name, provider, location (`local` or `external`), endpoint, model, checkpoint digest, licence reference, region, highest permitted classification (PM-23 classes; unknown classification is treated as Restricted), permitted task kinds, context limit, explicit fallback list. External entries additionally require supplier qualification, transfer record, provider terms (retention and training) and owner decision references; an external entry without them, or any external entry while OD-02 is local only, prevents the configuration from loading.
- Route decision: deny an unknown model, a checkpoint digest mismatch, a classification above the entry's limit, an unpermitted task kind, a fallback not listed for the entry or not itself permitted, and an endpoint other than the loopback inference port. A catalogue change takes effect at the next call of a running task.
- Policy files (catalogue, tool catalogue, host registry, nftables rules) are owned by root and only readable by `praxis`, so a compromised control-plane process cannot persistently change policy; changes go through `praxis-maint` and are recorded.
- Host registry: each coding host has its own agent principal (ADR 0014) with a class. The internal agent loop is the only managed host. Third-party hosts are external; while OD-02 is local only they may call `submit_task` and `task_status` (identifiers, state, times and the owner's title) and nothing that returns repository or knowledge content. The bridge lists only the tools the server allows for its principal. `praxis status` labels external hosts as ungoverned.

**Credentials**

- `CredentialPort.issue(action, target, ttl)` returns a credential bound to one broker action and one target, with an expiry; `revoke` invalidates it. The only first-version credential is for the simulated Git target, which checks audience and expiry so the tests are real. The real Git host adapter maps the same interface to the host's short-lived, repository-scoped tokens at the RM-07 publication gate (token type and lifetime *to verify*).
- Long-lived secrets stay in systemd service credentials, resolved only inside the broker. A redaction filter on journal output and synthetic canaries prove absence from model requests, the sandbox, the journal, the database, the outbox and exports.

**Output validation and protected effects**

- The outbox patch is validated before it becomes a candidate: paths inside the repository only; no `.git`, hooks, submodule or symbolic link escape; size and binary limits; secret scan with the scanner the RM-07 bootstrap safeguards already use; changes to continuous integration or deployment configuration flagged as protected.
- The candidate revision is verified again in a fresh container from the candidate alone; the model's own report of passing tests is not evidence. A candidate is `validated` only when the fresh run passes, and is labelled as model-derived with model, version and input revisions (PM-C15-08).
- Publication and any other protected effect require an approval reference created through the human socket by a human principal; the agent catalogue has no approval tool, agent principals cannot hold `approve` (ADR 0014), and an approval reference appearing in model output is ignored. Approval binding to actor, target, digest and expiry is RM-05.

**Containment and signals**

- Deterministic signals for rejected or denied tool calls, schema failures, out-of-scope references, gateway denials and injection markers found in untrusted data are recorded and shown by `praxis status`. A configurable count of rejections in one task suspends it for owner review. Model output cannot dismiss a signal. A silent signal producer is reported unhealthy.
- `praxis contain --task <id> | --all` cancels jobs, destroys containers, revokes broker credentials, disables model routes and quarantines outboxes; only the human socket can release containment.

```mermaid
flowchart LR
  subgraph CP["Account praxis (control plane)"]
    LOOP["Agent loop"]
    VAL["Tool-call validation (catalogue)"]
    AZ["authz.decide"]
    GW["Model gateway (catalogue policy)"]
    BRK["Broker: validate, fresh run, publish"]
    CRED["Credential port (short-lived)"]
  end
  LLM["llama.cpp (praxis-llm, loopback)"]
  subgraph RUN["Account praxis-run"]
    C["Task container: no network, no mounts, no credentials"]
  end
  HUM["Human socket: approval"]
  TGT["Simulated Git target"]
  LOOP --> GW --> LLM
  LLM -. "proposal" .-> VAL --> AZ
  AZ -->|"sandbox tool"| C
  C -. "outbox archive" .-> BRK
  HUM --> BRK
  CRED --> BRK
  BRK --> TGT
```

**Consequences**

- The first version can run model-driven engineering tasks whose worst case, if the model is fully hostile, is wasted work inside a disposable container and recorded signals; nothing leaves the sandbox without validation and a human approval.
- Tasks have no network: dependencies must already be in the runner image (OD-07). Images with toolchains are larger and are rebuilt when toolchains change.
- gVisor, microVMs, an agent framework, MCP servers in the runner, a classifier, an egress proxy, LiteLLM, OPA as a service, OpenBao and runtime monitoring such as Falco are not dependencies of the first version. Each returns only with the evidence below.
- No applicable control is waived. MFA, transport security, transfer assessment, network change and detection controls, malware scanning and independent isolation testing wait for the gates in PM-REV-023 section 2 and block those gates until verified.
- ADR 0012 build tasks B01, B06, B08, B11, B12, B14 and B15 and ADR 0014 task I06 gain the details listed in PM-REV-023 section 3.

**What would change the recommendation**

| Evidence | Change |
| --- | --- |
| Tasks run on repository content not written by the owner or synthetic fixtures (third-party or client code), any person other than the owner submits tasks, or the runner needs any network route | Qualify S2 (gVisor) with the same suites and make it the default if compatible; otherwise S3 |
| Independent isolation testing (PM-C03-05, PM-C11-01) finds a weakness S1 cannot close | S2 or S3 for all tasks |
| OD-07 answered "tasks must download packages" | Add one egress path for `praxis-run` through a package mirror or allowlist proxy restricted to named registries, with PM-C03-03, PM-C03-06, PM-C03-07 and PM-C07-02 moved into the first version |
| OD-02 answered "outside AI services allowed" | Enable external catalogue entries only with supplier qualification (PM-C02-04, PM-C02-05), transfer assessment (PM-C16-03), transport validation (PM-C07-02) and an nftables route to that endpoint only; consider M2 |
| RM-10 fixtures show an advisory classifier catches injection the deterministic signals miss, at an acceptable false-positive rate | Add P2 as an advisory signal source only |
| A coding host can be configured so that all its model calls go through the gateway and all its tools run in the sandbox, and this is verified | Register it as managed and allow content tools within its scope |
| RUL-01 selects a rules engine | Move tool and route rules into it behind the same interfaces |

## Implementation and verification

Build tasks G01 to G10, their interfaces, dependencies, positive and negative tests and done conditions are in [PM-REV-023 section 3](../reviews/2026-12-25-rm04-design-package.md#3-build-plan), interleaved with ADR 0012 tasks B01 to B15 and ADR 0014 tasks I01 to I13. Acceptance evidence maps to PM-V03-01, PM-V03-04, PM-V15-03 and PM-V07-03, the first-version portions of the other PM-V IDs in section 2, and completes PM-VTOP-04 together with RM-02 and RM-03. No task has run; no test result or measurement exists.

Before approval: owner answers to OD-02 and OD-07 in [PM-49](../OWNER_DECISIONS.md), approval of ADR 0012 and ADR 0014 or equivalent decisions, independent review of this record, and the RM-08 gates for affected ADR approval recorded in [PM-46](../REMEDIATION_BLOCKERS.md) (BL-004 to BL-008). Build tasks may start as bounded qualification only after the RM-07 repository bootstrap safeguards are in place for executable code.

## Proposed amendments

Proposed 2026-12-25, unreviewed and not in force; the text above is unchanged. [ADR 0023](0023-model-roles-single-catalogue.md#proposed-amendments): route requests name a model role, entries carry a pin, and a newly approved entry applies from the next task while restrictions still apply at the next call. [ADR 0024](0024-optional-enterprise-model-provider-bedrock.md#proposed-amendments): revisits option M2 and defines the adapter credential, endpoint rule and extra entry fields for an activated external provider.

## Related documentation

- [Architecture contracts](../ARCHITECTURE_CONTRACTS.md#managed-execution-and-model-access)
- [AI threat defense](../AI_THREAT_DEFENSE.md)
- [Model governance](../MODEL_GOVERNANCE.md)
- [Privacy and data protection](../PRIVACY_DATA_PROTECTION.md)
- [Control implementation design](../CONTROL_IMPLEMENTATION_DESIGN.md)
- [ADR 0012](0012-minimal-single-host-topology.md), [ADR 0014](0014-identity-scope-ownership-isolation.md)
- [Owner decisions](../OWNER_DECISIONS.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-04 governed execution, tool and model access decision; unreviewed |
| 0.2 | 2026-12-25 | Added a pointer to amendments proposed in ADR 0023 and ADR 0024 (comment 8074962682); decision text unchanged |
