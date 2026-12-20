# Principal Architecture Review — Design Baseline

| Field | Value |
| --- | --- |
| Review ID | PM-REV-002 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Reviewed revision | `d1d45a01345f6a1af1c48c8a160fce2ecf85baed` |
| Reviewer | AI-assisted author, applying the principal architecture review lens; not an independent reviewer |
| Status | Review performed; findings recorded; independent acceptance pending |

## Scope and disposition

Reviewed the architecture charter, system boundaries, agent orchestration, knowledge and organization model, model governance, infrastructure, security, compliance, collaboration, dashboard, technology selection, assurance, testing, traceability and eight ADRs in the design baseline. This review evaluates design consistency and implementation readiness, not running software or verified security controls. No code was deployed.

**Disposition: retain the approved architectural direction; do not accept the foundation phase yet.** The platform is coherent at the logical level, but several contracts must be specified and proven before dependent implementation proceeds. No finding establishes an observed runtime vulnerability because no runtime exists.

## Findings

| ID | Severity | Finding and architectural risk | Required resolution and evidence |
| --- | --- | --- | --- |
| PA-01 | High | The preferred Solo deployment has too many candidate services without a defined minimum service graph. A distributed stack could defeat simplicity and low-cost objectives. | Compare a minimal single-node profile with the full stack; document required vs optional components, resource budgets, dependency graph, install/upgrade/restore steps and measured footprint. Phase 1 blocker. |
| PA-02 | High | The design does not fully define authoritative tenant context, membership evaluation and database role isolation across pooled sessions, workers, search and integration paths. | Define identity and tenant contracts, explicit grants, revocation behavior, RLS role ownership and transaction-scoped context; prove positive/negative multi-tenant tests before knowledge implementation is accepted. |
| PA-03 | High | Model governance cannot be presumed to cover a standalone coding host with its own credentials or direct provider access. | Classify managed vs external hosts; prevent bypass within managed execution; label ungoverned paths and disable them where policy requires. Validate allowed and denied calls, including direct endpoint and fallback attempts. Phase 1 design blocker. |
| PA-04 | High | Workflow retry, cancellation and approval are described, but the side-effect boundary and reconciliation contract are not sufficiently precise. | Bind approvals to exact action, scope, artifact revision and expiry. Introduce stable operation IDs, idempotency or reconciliation; prohibit blind retry on uncertain external outcomes. Verify crash/retry/replay behavior. |
| PA-05 | High | Git, PostgreSQL, vector indexes, object storage and workflow history need a common consistency and recovery model. Independent backups alone do not establish recoverability of a complete project. | Define canonical ownership, immutable references, backup manifests, consistency checkpoints and reconciliation. Demonstrate end-to-end restore including isolation, integrity and measured recovery targets. |
| PA-06 | High | A Git worktree separates changes but is not a security sandbox. Agent tool and network access require an independently enforced execution boundary. | Design per-task workspace isolation, credential scoping, filesystem and egress controls, resource limits and protected action broker. Test cross-workspace access and policy bypass. |
| PA-07 | Medium | Simultaneous model calls may race against shared budget limits or outdated policies. | Define atomic budget reservations, metering reconciliation, policy revision checks and provider error behavior. Verify parallel requests and policy revocation. |
| PA-08 | Medium | Multi-cloud portability is a target, but a provider-independent interface and parity test plan are not yet defined in executable form. | Specify capability contracts, conformance tests and provider-specific exceptions. Verify portable data exports, IaC contracts, and cross-provider recovery before claiming parity. |
| PA-09 | Medium | Mode expansion preserves data conceptually, but entitlement changes, ownership boundaries and schema upgrades lack a transactional migration plan. | Separate mode capabilities from data ownership; define reversible, versioned expansion operations, identity preservation and migration/rollback tests. |
| PA-10 | Medium | Contracts for events, extensions, asynchronous delivery and version compatibility need explicit ownership. | Define schema versions, event authority, deduplication, compatibility policy and source-of-truth rules; use contract and replay tests. |
| PA-11 | Medium | The proposed stack and model families have not been validated against specific versions, licenses, workloads or resource requirements. | Record evidence-backed technology ADRs, dependency and checkpoint license review, local model benchmarks and a measured resource budget. No candidate is represented as proven. Phase 1 selection blocker for mandatory dependencies. |
| PA-12 | Medium | Compliance, privacy and security requirements are appropriate but the framework-specific crosswalk, threat model, data classification and operational evidence plan remain incomplete. | Complete scoped threat modeling, data-flow diagrams, applicable framework mapping and evidence owners. Security requirements apply from Phase 1, not only the hardening phase. |

## Proposed design contracts

The companion [Architecture contracts](../ARCHITECTURE_CONTRACTS.md) specifies proposed refinements consistent with the approved principles. It does not select new mandatory technologies, change the user's approved operating modes or declare implementation findings resolved.

## Review checkpoints

- [ ] Phase 1: approve minimum Solo profile, service ownership and trust boundaries, governed-host model, threat/data-flow model and required dependency decisions.
- [ ] Before accepting knowledge services: prove tenant isolation, scope publication, revocation and recovery.
- [ ] Before accepting orchestration: prove sandboxing, model policy, budgets, action approvals, idempotency and reconciliation.
- [ ] Before accepting collaboration: prove membership, event contracts, compatibility and in-place growth.
- [ ] Before public runtime release: verify provider claims, security/compliance evidence, installation, recovery and performance.
- [ ] Obtain independent principal architecture review and authorized human acceptance.

All twelve findings are open for design approval or implementation evidence. The proposed contracts mitigate ambiguities at the documentation level only.

## Technical references reviewed

- [PostgreSQL row security policies](https://www.postgresql.org/docs/17/ddl-rowsecurity.html): table ownership and privileged-role bypass require careful database role design. Version 17 documentation is a reference, not a selected runtime version.
- [Temporal activity definition](https://docs.temporal.io/activity-definition): retried activities require idempotent side-effect design.
- [Model Context Protocol authorization](https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization): audience validation and avoiding token passthrough are relevant to integration trust boundaries. The cited revision is a reference, not a selected protocol version.

These references support specific design concerns; this review does not verify every proposed dependency or its license.

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Recorded architecture findings, proposed refinements and acceptance blockers |
