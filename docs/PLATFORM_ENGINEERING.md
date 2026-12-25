# DevOps and Platform Engineering Standards

| Document control | Value |
| --- | --- |
| Identifier | PM-36 |
| Revision | 0.7 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Owner-approved design; qualification and independent verification pending |

## Purpose

Deliver a reproducible, secure and operable basic package. Preserve approved portability, resilience, security, privacy, licensing and compliance requirements. Use existing platform technologies where adequate; do not create a replacement CI/CD engine, IaC platform or observability product.

## Solo cloud qualification

The owner-directed [OCI Always Free profile](OCI_SOLO_PROFILE.md) is the initial optional cloud development/integration reference. Measure minimum resources, validate cost protection and local fallback, and apply all applicable controls before affected ADR approval.

## Minimum governed deployment

Evaluate a local-first control plane, durable state, isolated execution and one approved local inference backend. Select the smallest service graph satisfying all applicable controls. Separate untrusted execution from control-plane trust and credentials; containerization and worktrees do not by themselves establish a sufficient sandbox. Require scoped identities, controlled egress, resource limits, health checks and task cleanup. Retain logical interfaces for scale-out without requiring Kubernetes, distributed queues, HA or a complete telemetry stack for Solo.

Compose, OpenTofu, Ansible and existing secret/identity services are candidates; qualify exact versions, licenses and operating footprint before adoption. Support one reproducible local profile and evaluate one reference hosting profile first. Preserve the approved target-provider contracts and expand only after conformance testing. No guarantee of free hosting or unverified provider parity.

## Infrastructure and release integrity

Version infrastructure, configuration, policy and deployment artifacts. Protect sensitive IaC state, plans and credentials; use scoped workload identities, least privilege and separate production authorization. Verify provider-native repository protection, branch/ref policy, DLP, independent review, dependency pinning, SBOM, license policy and artifact signing/provenance before enabling executable release workflows. Prefer immutable artifact promotion and verify digest and provenance at the deployment boundary. Never expose production secrets to untrusted changes or fork jobs. Document verified equivalent controls where a provider lacks a feature; do not weaken mandatory safeguards.

Use versioned deployment manifests, health and preflight checks, compatible migration contracts, verified backups, and explicit rollback or forward recovery procedures. Prevent unexpected automatic production deployment; the basic package ends with approved protected publication, not autonomous production changes.

## Enterprise service integration

Use existing enterprise services, including Entra ID, where suitable. Qualify project-side integration, scoped identity, authorization, resilience, audit evidence and revocation. Project infrastructure standards apply to PraxisMesh-managed resources, not administration of the enterprise provider. Document shared dependencies and responsibilities.

## Operational readiness

Provide essential health, redacted logs, security signals, scoped audit records, resource and cost visibility, alert delivery and safe failure behavior. Distinguish optional advanced observability infrastructure from mandatory operational and security evidence. Reuse existing monitoring and security tooling; determine alert routing and control owners before deployment.

Establish vulnerability and dependency remediation, credential rotation/revocation, exposure and incident handling, and protected evidence. Define maintenance cadence and measurable acceptance from actual scope and applicable control requirements. Test failure and recovery, including loss of policy state, database, inference backend and external integration.

Use the PM-19 consistency contract and PM-09 recovery objectives as design targets. Protect backups and keys independently; restore compatible database, Git, artifact, task and audit state. Reconcile deleted information and revoked access, verify index reconstruction, and measure complete usable RPO/RTO. Determine retention and recovery schedules from actual legal, contractual and risk obligations, not a universal duration.

## RM-02 bounded topology qualification plan

This is non-conflicting architecture preparation while RM-08 remains active. It is not a selected topology, approved ADR, executable prototype, resource provision or acceptance. Apply the relevant controls and finish the affected decision prerequisites before selecting technologies or implementing. The following options are alternatives for qualification, not additional mandatory deployment profiles.

| Candidate | Logical placement | Primary trade-off |
| --- | --- | --- |
| T1 — Minimal local | CLI/host adapter, control plane and durable state on a local machine; separately isolated runner boundary and approved local inference | Fewest operational dependencies; must prove host resource headroom and isolation |
| T2 — Hybrid Solo | Local engineering host, isolated runner and inference; optional private OCI reference host for authorized durable control-plane/knowledge services | Persistent remote availability and local inference; introduces authenticated network and failure/recovery dependencies |
| T3 — Separated services | Split state, execution and/or control services only where evidence demonstrates need | Stronger independent failure or scaling boundaries where justified; additional resource and operational costs |

In every option retain one authoritative task state, one scoped knowledge contract, independently attributable evidence, deterministic rule evaluation, authorization at actual resource boundaries, and explicitly isolated execution. No runner access to the control-plane database, privileged host socket, unscoped filesystem, shared raw credentials or uncontrolled egress. An authorized adapter mediates required actions. Model gateway enforces approved destination, classification and budget; local inference does not automatically imply trusted model output. Store immutable artifact digests and source revisions. Preserve multi-repository and monorepo support; knowledge retrieval and approvals remain scope-bound. An embedded decision evaluator is a candidate, not a mandatory new service. Do not require a dashboard, Kubernetes, extra broker, external inference or paid subscription to qualify the first package.

### Qualification workloads and evidence

Use an isolated synthetic fixture: one project with two repositories, including a repository with multiple components; at least two distinct ownership scopes; bounded local model input; a software task making a small tested change and a DevOps task proposing a validated infrastructure/configuration change. Both tasks must use scoped persistent knowledge, native tests and appropriate security checks, independent review, action-bound human approval and protected publication. A simulated publication target is sufficient for initial isolated failure tests; actual protected publication must later be qualified. No live infrastructure modification, real payment data, private customer information, external model disclosure or paid resources authorized. Record comparable host specification, OS/architecture, exact dependency versions, model/version and settings, input size, execution boundaries, timestamps and evidence locations. Separate inference memory/latency from platform overhead. Compare equivalent work against direct use of the selected host, without claiming speedup before measurements.

| Verification intent | Acceptance evidence | Primary finding links |
| --- | --- | --- |
| PM-VTOP-01 | Minimal service graph and responsibility/authority boundaries; each required service has a justified function and alternative comparison | PA-01, AI-10, SW-01, SW-08 |
| PM-VTOP-02 | Repeatable local installation from pinned artifacts with exact licenses, dependency tree, checksums, build and teardown record | PA-11, DO-01 |
| PM-VTOP-03 | Both bounded engineering tasks complete with persistent scoped knowledge, attributable review and actual enforcement of publication prerequisites | AI-10, SW-01, DO-01, PR-05 |
| PM-VTOP-04 | Negative tests prove runner, credential, network, scope and data separation; confirm protected actions fail safely on unavailable authorization | PA-01, SW-01, DO-01 |
| PM-VTOP-05 | Measure idle and peak CPU/RAM/disk, startup time, task latency, inference resources and queue saturation; record workload-specific target proposal and headroom | PR-01, DO-11, PR-05 |
| PM-VTOP-06 | Prove bounded admission, concurrent reservations, cancellation and recovery without duplicate external effects or cross-scope starvation | DO-11, PR-01, PR-05 |
| PM-VTOP-07 | Restore compatible state, Git, artifacts and audit records; reconcile revoked grants, deletion tombstones and uncertain actions; measure end-to-end RPO/RTO | DO-01, PR-05 |
| PM-VTOP-08 | Provider contract defines versioned inputs, outputs, required capabilities and conformance tests; no provider-specific application core dependency | PA-08, DO-09, PR-07 |
| PM-VTOP-09 | Reference hosting qualification records actual account quotas, region/shape capacity, isolated network, cost estimate, permitted resource allowlist and independent local fallback; no paid resource authorization implied | DO-09, DO-11, PR-01 |
| PM-VTOP-10 | Dependency and feature choices scored consistently against PM-14 selection gates and workload results; separate essential safeguards from optional infrastructure | PA-11, SW-08, AI-10 |
| PM-VTOP-11 | Compare ARM64/AMD64 artifacts for selected profiles, verify portability of database and artifact recovery rather than assuming provider parity | PA-08, DO-09, PR-07 |
| PM-VTOP-12 | Identify measured scale-out triggers, additional failure modes, and explicit owner-approved service objectives; reject unqualified reliability or capacity claims | DO-11, PR-05, PR-07 |

All twelve RM-02 findings remain open for verification. The table is a traceability/qualification plan, not a claim that the tests have run. PM-VTOP IDs are additional to the 464 compliance and 16 rules-engine verification intents; they do not replace those cases. Use PM-C03/04/05/06/07/09/10/11/13/15/17 as applicable, and relevant PM-40–42 requirement-specific cases; resolve exact normative applicability and narrower implementation requirements before affected ADR approval. PM-R27 scanner coverage and PM-R28 rules evaluator contracts remain mandatory where relevant. RUL-01 includes evaluation of minimal embedded and separate engine options; no engine selected. 

### Provider interface and acceptance sequencing

Describe a portable capability contract for approved compute/runner placement, network isolation, secret references, durable storage, artifact access, backup/export, health and evidence, and cost controls. Each provider/profile declares supported capabilities, configuration schema, responsibility split, limitations and conformance status. Keep provider identifiers and infrastructure state outside core business entities. A missing mandatory capability denies the affected profile; optional capability absence selects a documented fallback. Local qualification precedes optional reference-host activation; OCI capacity and current free eligibility are rechecked for the actual account/region before any provisioning. Do not treat a budget alert as a spending cap. Preserve AWS/GCP/Azure and other supported target profiles for incremental qualification, without a requirement to provision every provider for the first milestone.

Next decision work: derive exact control and acceptance requirements from RM-08, compare existing components and the three topology candidates on the same workload and risk boundaries, prepare a proposed ADR and bounded implementation plan, obtain required approval, then execute the authorized isolated prototype. No provisional measurements, resource capacity, dependency selection, costs or acceptance invented. Retain launch controls at their designated gate.

2026-12-25: [ADR 0012](adr/0012-minimal-single-host-topology.md) adopts T1 for the first version and [ADR 0013](adr/0013-deployment-portability-contract.md) the provider capability contract with a local profile only; build tasks and control mapping are in [PM-REV-021](reviews/2026-12-25-rm02-design-package.md). The owner approved both on 2026-12-25; independent review is pending, and the twelve verification intents above are unchanged and unexecuted.

## Acceptance criteria

- [x] Owner approval of platform engineering design (2026-12-20).

- [ ] Approve minimum service graph, trust boundaries and measured operating envelope.
- [ ] Demonstrate repeatable local installation and approved reference hosting.
- [ ] Verify secure repository configuration, release gates, identity, DLP and supply-chain controls.
- [ ] Verify runner isolation, environment separation, failure handling and cleanup.
- [ ] Verify upgrades, recovery, backup restore, monitoring and incident exercises.
- [ ] Record operational responsibilities, runbooks, costs, compatibility and independent verification.

## Related documentation

- [Infrastructure](INFRASTRUCTURE.md)
- [Architecture contracts](ARCHITECTURE_CONTRACTS.md)
- [Secure CI/CD](SECURE_CICD.md)
- [Environment governance](ENVIRONMENT_BRANCH_GOVERNANCE.md)
- [Observability](OBSERVABILITY.md)
- [Remediation](REMEDIATION_PROCESS.md)
- [Platform review](reviews/2026-12-20-senior-devops-platform-engineering.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Proposed minimum deployment, secure delivery and operational readiness refinements |
| 0.2 | 2026-12-20 | Recorded owner approval |
| 0.3 | 2026-12-20 | Linked optional OCI reference profile |
| 0.4 | 2026-12-20 | Clarified platform operational responsibility and service reuse |
| 0.5 | 2026-12-20 | Added bounded topology options, twelve qualification intents and provider capability contract |
| 0.6 | 2026-12-25 | Linked proposed RM-02 ADRs and design package |
| 0.7 | 2026-12-25 | Recorded owner approval of ADR 0012 and ADR 0013 |
