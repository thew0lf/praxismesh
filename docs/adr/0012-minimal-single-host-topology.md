# ADR 0012: Minimal single-host topology for the first version

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0012 |
| Revision | 0.4 |
| Date | 2026-12-26 |
| Owner | GGCLTMGT |
| Status | Approved by the owner on 2026-12-25; implementation and independent review pending |
| Package | [RM-02](../REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability) |
| Design package | [PM-REV-021](../reviews/2026-12-25-rm02-design-package.md) (controls, build plan, finding dispositions) |

Status: Approved (owner, 2026-12-25)

## Context and requirements

The first version must be the smallest governed engineering package that works for one owner on one Ubuntu host ([PM-27](../DELIVERY_SCOPE.md), [ADR 0010](0010-progressive-delivery.md)). The candidate catalog in [PM-14](../TECHNOLOGIES.md) lists far more services than one owner needs (PA-01, AI-10, SW-08), none of which is qualified against versions, licences or workloads (PA-11). [PM-19](../ARCHITECTURE_CONTRACTS.md) requires one codebase, logical module boundaries independent of deployment, and physical separation only where isolation, scaling or reliability justifies it. [PM-36](../PLATFORM_ENGINEERING.md#rm-02-bounded-topology-qualification-plan) records three candidate topologies (T1 minimal local, T2 hybrid with OCI, T3 separated services) and twelve planned qualification intents, PM-VTOP-01 to PM-VTOP-12.

**Operating mode:** Solo, one owner, one host, synthetic data only during qualification ([PM-45 scope and activation contract](../CONTROL_IMPLEMENTATION_DESIGN.md#scope-and-activation-contract)). Team and Enterprise modes keep the same logical modules and are not built now.

**Findings treated:** PA-01, PA-08, PA-11, AI-10, SW-01, SW-08, DO-01, DO-09, DO-11, PR-01, PR-05, PR-07. PA-08, DO-09 and PR-07 are treated mainly in [ADR 0013](0013-deployment-portability-contract.md).

**Requirements this decision must meet** (from PM-19, PM-27, PM-34 and PM-36):

1. One authoritative task state; events are not a competing authority.
2. Untrusted execution separated from control-plane state, credentials and network, by an operating system boundary rather than a Git worktree.
3. The runner has no access to the database, no privileged host socket, no broad host mount, no shared raw credentials and no uncontrolled egress.
4. Model access goes through a governed gateway that fails closed on an unknown endpoint or model.
5. Bounded admission, concurrency, deadlines and budget reservation before work starts (PM-C17).
6. Repeatable installation from pinned inputs, portable backup and export, and measured footprint before any capacity claim.
7. No mandatory proprietary or paid dependency, dashboard, Kubernetes, distributed queue or extra broker.

## Security, privacy, compliance and licensing impact

The applicable first-version subcontrols, their verification IDs, and the controls that wait for a later gate are listed in [PM-REV-021 section 2](../reviews/2026-12-25-rm02-design-package.md#2-controls-that-apply-to-this-decision). In summary, this decision places the boundaries that PM-C03-02, PM-C03-03, PM-C03-04, PM-C04-02, PM-C04-03, PM-C04-05, PM-C05-03, PM-C05-05, PM-C07-03, PM-C07-04, PM-C09-03, PM-C09-05, PM-C10-07, PM-C13-02, PM-C13-04, PM-C15-05 and PM-C17-02 to PM-C17-05 test. It does not qualify them. Execution isolation sufficiency is qualified under RM-04, tenant isolation under RM-03, approval binding and reconciliation under RM-05, and recovery objectives under RM-09.

**Trust zones** (recorded for PM-C03-02):

| Zone | Runs as | Holds | May reach |
| --- | --- | --- | --- |
| Owner session | Owner's login account | CLI, coding host | Control-plane API socket only (group membership) |
| Control plane | Dedicated system account `praxis` | Database access, Git canonical clones, artifacts, secret references | PostgreSQL socket, runner API socket, inference port, Git host (outbound HTTPS, host adapter only) |
| State | PostgreSQL service account | Authoritative records | Nothing outbound |
| Runner | Dedicated unprivileged account `praxis-run`, rootless containers | Per-task copy of source only | Nothing: no network, no host sockets |
| Inference | Dedicated account `praxis-llm` | Model checkpoint | Nothing outbound; reachable only from `praxis` |

**Residual risks:** all components share one kernel, so a kernel or container-runtime escape from the runner reaches the host as `praxis-run`; the runner account owns nothing else, but the risk remains and is qualified by RM-04, which may add a stronger runtime (see *What would change the recommendation*). The owner's own account can reach the control-plane API; distinguishing the owner from an agent acting through the owner's coding host for protected approvals is an RM-04/RM-05 design dependency, not solved here. One host is a single failure domain; independent backup copies are RM-09.

**Licensing:** every component below must pass PM-33 review of the exact version before adoption (build task B01). Licence names in this record are *to verify*; none is asserted.

## Alternatives and qualification

### Topology alternatives

Scored qualitatively against the PM-14 selection criteria; no measurement exists yet, so no figure is claimed.

| Criterion (PM-14 weight) | T1 Minimal single host (recommended) | T1-C Same graph, all services as containers via Compose | T2 Hybrid: local runner and inference, control plane and knowledge on OCI | T3 Separated services from the full catalog |
| --- | --- | --- | --- | --- |
| Suitability (25%) | Meets all seven requirements with five processes | Same logical graph; adds a container layer to services that do not need it | Adds remote availability the single owner has not asked for | Built for multi-team scale the first version does not have |
| Security and reliability (20%) | Fewest boundaries to verify; operating system accounts plus rootless containers; one failure domain | Same, but a rootful container engine socket would be root-equivalent and must be avoided | Adds authenticated network path, provider responsibility (PM-C02-04, PM-C14-02) and split-store recovery | Many more identities, secrets and network paths to protect and test |
| Licensing (20%) | Few components to review | Same plus compose tooling | Same plus provider terms | Largest review set, mixed licences (to verify) |
| Maintainability (15%) | Distribution packages plus one Python application | Image rebuilds for every service | Two hosts, two configurations, network | Many services, upgrade ordering |
| Performance (10%) | No network hops; inference shares host resources with everything else (to measure) | Similar (to measure) | Network latency between control plane and runner (to measure) | Overhead of extra services (to measure) |
| Portability (5%) | Same packages exist on AMD64 and ARM64 Ubuntu (to verify) | Images per architecture | Tied to one provider until ADR 0013 contract is proven | Portable but heavy |
| Operating cost (5%) | Owner's existing host; no cloud | Same | Free-tier capacity not guaranteed (PM-38) | Highest resource use |
| Mandatory controls applicable now | Local subset only | Same | Adds supplier, provider physical and cloud network controls | Adds controls for every extra service |

### Component choices inside T1

| Responsibility | Chosen for the first version | Alternatives compared | Reason |
| --- | --- | --- | --- |
| Control plane | One Python process, modular monolith (task, knowledge, policy, gateway, broker, audit modules), local HTTP API on a Unix domain socket | Separate services per module; Go control plane | PM-34 modular core; one language; module boundaries enforced by import contracts rather than network hops (SW-01, SW-08) |
| Task state and job admission | PostgreSQL tables owned by the task module; job claim with row locking and leases (`FOR UPDATE SKIP LOCKED`); admission and budget reservation in the same transaction | Temporal; NATS JetStream; a PostgreSQL queue library such as Procrastinate; Celery with Redis | Only option where the admission decision, budget reservation and task record commit atomically (PM-C17-02) without a second authority (PM-C15-05). Temporal and NATS add a service and a second state store. A queue library keeps its own job table, so reservations would still need our tables; reconsider if the claim code grows beyond leasing, deadlines and cancellation |
| Durable state | PostgreSQL from the Ubuntu archive, Unix socket only, no TCP listener | SQLite; separate database per module | Already the intended knowledge baseline (PM-38); roles and row security needed by RM-03; SQLite lacks separate database roles |
| Retrieval | PostgreSQL full-text search over records rebuilt from Git revisions | pgvector with an embedding model from day one | Avoids a second model process until RM-06 retrieval fixtures show full-text search is insufficient; pgvector stays the planned next step in the same database |
| Knowledge documents | Git repository owned by the control plane | Database-only documents | PM-19 names Git as authority for approved versioned documents |
| Artifacts | Content-addressed files (SHA-256 name) in a directory owned by `praxis`, write-once | SeaweedFS or another S3-compatible store | No service needed for one host; the S3-compatible interface stays a later adapter |
| Isolated execution | Rootless Podman under the separate `praxis-run` account; per-task container with no network, read-only image pinned by digest, all capabilities dropped, no new privileges, CPU, memory and process limits | Rootful Docker Engine; bubblewrap; gVisor; Kata or Firecracker microVMs; systemd-nspawn | Rootless avoids a root-equivalent daemon socket (PM-36); established image and resource-limit tooling. bubblewrap lacks image management and needs separate cgroup handling. gVisor and microVMs are stronger but add a runtime or virtualization dependency; RM-04 decides whether the threat model requires them |
| Control plane to runner | Podman REST API socket of the `praxis-run` account, exposed to the `praxis` group only; never mounted into containers | Control plane runs containers as itself; sudo wrapper | Keeps runner escape away from the control-plane account and its database access |
| Data flow to and from runner | One-way: control plane writes a Git bundle of the pinned source revision into a per-task inbox; runner writes a patch series and results into an outbox; control plane validates before use | Shared writable worktree | No shared writable file system; the runner never sees canonical clones or credentials |
| Agent loop | Runs in the control-plane worker, which calls the gateway and sends tool commands for execution inside the runner | Agent process inside the runner with model access | Runner keeps no network at all; model output stays an untrusted proposal executed only inside the sandbox |
| Local inference | One llama.cpp server instance under `praxis-llm`, bound to loopback, with a host firewall rule allowing only the `praxis` account | Ollama; vLLM | Single binary with an OpenAI-compatible interface and no model registry egress. Ollama adds a daemon that pulls models. vLLM targets data-centre GPUs. Model and checkpoint selection stays with RM-10 (AI-01) |
| Model gateway | In-process gateway module with a versioned model catalog and fail-closed policy | LiteLLM proxy service | One local backend does not need a proxy service; LiteLLM remains a candidate when more providers are approved |
| External model route | Present in the interface, disabled in configuration (see OD-02) | Enabled by default | Keeps the first version local only until RM-04 and RM-06 controls are designed |
| Coding-host integration | Thin MCP bridge over standard input and output that calls the local API | Native plugin per host | One adapter; the exact host is qualified under RM-10, and its managed or external classification under RM-04 |
| Git hosting | One host adapter for the public repository host; until RM-07 qualifies publication, the target is a simulated local bare repository | Several adapters | PM-27 and PM-36 |
| Secrets | systemd encrypted service credentials, referenced by name | OpenBao; plain files | Built into the host service manager; no extra service. OpenBao waits for Team mode or a second host |
| Identity | Operating system accounts; API socket peer credentials map the calling account to a stable principal ID | Keycloak; external identity provider | One owner on one host; principal IDs follow RM-03 so a later identity provider maps onto them |
| Rules evaluation | Embedded module behind the PM-48 contract | Separate OPA service | RUL-01 has not selected an engine; embedded keeps the option open without a service |
| Logs and health | systemd journal with structured, redacted records; `praxis status` and `praxis doctor` commands | OpenTelemetry collector, Prometheus, Grafana | PM-36 and DO-10: essential telemetry without an observability stack |
| Audit evidence | Separate PostgreSQL schema writable only through an insert-only role | Separate audit service | Placement only; integrity anchors and completeness are RM-08 and RM-09 |
| Backup and export | `praxis export`: logical database dump, Git bundles, artifacts and a manifest with digests; optional encrypted copy with restic | pgBackRest with continuous archiving | Portable and simple; pgBackRest is reconsidered under RM-09 if the 15-minute recovery point target needs it |
| Installation | Versioned install script plus `praxis doctor` preflight and drift check; distribution packages; Python dependencies locked with uv | Ansible; Compose | One host does not need a configuration management tool; Ansible returns with the reference hosting profile |

## Decision and consequences

**Recommended:** adopt T1 for the first version. Five processes on one Ubuntu host: the PraxisMesh control plane, PostgreSQL, the rootless Podman API service for the runner account, the llama.cpp server, and short-lived runner containers. Everything else in the PM-14 catalog is not used in the first version.

```mermaid
flowchart LR
  subgraph OWNER["Owner account"]
    CLI["praxis CLI"]
    HOST["Coding host + MCP bridge"]
  end
  subgraph CP["Account praxis"]
    API["Local API (Unix socket)"]
    CORE["Modular core: tasks, knowledge, policy, gateway, broker, audit"]
    GIT["Git clones and knowledge repo"]
    ART["Artifact files"]
  end
  DB[("PostgreSQL, Unix socket only")]
  subgraph RUN["Account praxis-run"]
    PAPI["Podman API socket"]
    C["Task container: no network"]
  end
  LLM["llama.cpp server, account praxis-llm"]
  GH["Git host (simulated until RM-07)"]
  CLI --> API
  HOST --> API
  API --> CORE
  CORE --> DB
  CORE --> GIT
  CORE --> ART
  CORE --> PAPI
  PAPI --> C
  CORE --> LLM
  CORE --> GH
```

**Consequences**

- The service graph is small enough to install, back up and measure in a working session; the cost is a single failure domain and shared host resources, accepted for one owner.
- Temporal, NATS, Keycloak, OpenBao, SeaweedFS, LiteLLM, OPA as a service, OpenTelemetry, Prometheus, Grafana, Compose, Ansible, OpenTofu and pgvector embeddings are not dependencies of the first version. Each stays a candidate behind an existing logical interface and returns only with measured need or a new mode (PR-07, PM-C17-04).
- Scale-out triggers are measured, not assumed: a threshold breach under PM-C17-04 produces a proposed resource change for an owner decision under PM-C01-05, never automatic provisioning.
- No applicable control is waived. Controls owned by RM-03 to RM-09 remain mandatory at their gates; this decision only fixes where they are enforced.

**What would change the recommendation**

| Evidence | Change |
| --- | --- |
| RM-04 threat model finds rootless containers insufficient for untrusted agent commands | Add gVisor as the Podman runtime, or a microVM runner, in the same runner zone |
| Measured peak memory of inference plus a task exceeds the host (B14) | Move inference to a second host or a smaller checkpoint (RM-10); not a distributed stack |
| Owner needs access from more than one machine or continuous availability | Re-evaluate T2 under ADR 0013 with supplier and network controls |
| Team mode is approved | Add an identity provider and per-tenant controls (RM-03); reconsider a secret store service |
| Job claim code needs scheduling, priorities or retries beyond leases, deadlines and cancellation | Adopt an established PostgreSQL queue library instead of extending our own |
| RM-06 retrieval fixtures show full-text search misses required results | Enable pgvector and an embedding endpoint on the same host |

## Implementation and verification

Build tasks B01 to B15, their interfaces, dependencies, positive and negative tests and done conditions are in [PM-REV-021 section 3](../reviews/2026-12-25-rm02-design-package.md#3-build-plan). Acceptance evidence maps to PM-VTOP-01 to PM-VTOP-08, PM-VTOP-10 and PM-VTOP-12 and the PM-V IDs in section 2. PM-VTOP-09 and PM-VTOP-11 wait for the reference hosting gate (ADR 0013). B01 has been started; its state is in PM-REV-021. No measurement exists.

2026-12-25: the owner approved this decision and the start of product code. The items below were listed as conditions for approval; they were not completed by it and stay open, with OD-01 to OD-03 continuing on their working assumptions.

Before approval: owner answers to OD-01 to OD-03 in [PM-49](../OWNER_DECISIONS.md), independent review of this record, and the RM-08 gates recorded in [PM-46](../REMEDIATION_BLOCKERS.md) for affected ADR approval (BL-004 to BL-008). Build tasks may start as bounded qualification only after the repository bootstrap safeguards in RM-07 are in place for executable code.

## Proposed amendments

Proposed 2026-12-25, unreviewed and not in force; the text above is unchanged. [ADR 0023](0023-model-roles-single-catalogue.md#proposed-amendments): gateway calls name a model role instead of a model. [ADR 0024](0024-optional-enterprise-model-provider-bedrock.md#proposed-amendments): after the first version, an optional external provider runs as a separate process under its own account.

## Related documentation

- [Platform engineering and topology qualification](../PLATFORM_ENGINEERING.md#rm-02-bounded-topology-qualification-plan)
- [Architecture contracts](../ARCHITECTURE_CONTRACTS.md)
- [Delivery scope](../DELIVERY_SCOPE.md)
- [Control implementation design](../CONTROL_IMPLEMENTATION_DESIGN.md)
- [ADR 0013](0013-deployment-portability-contract.md)
- [Owner decisions](../OWNER_DECISIONS.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-02 topology decision; unreviewed |
| 0.2 | 2026-12-25 | Added a pointer to amendments proposed in ADR 0023 and ADR 0024 (comment 8074962682); decision text unchanged |
| 0.3 | 2026-12-25 | Recorded owner approval (comment 8077708560); decision text unchanged |
| 0.4 | 2026-12-26 | Noted that build task B01 has started; decision text unchanged |
