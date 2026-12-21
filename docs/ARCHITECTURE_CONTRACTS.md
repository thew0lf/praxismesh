# Architecture Contracts and Implementation Boundaries

| Document control | Value |
| --- | --- |
| Identifier | PM-19 |
| Revision | 0.3 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Proposed refinements from principal architecture review; independent acceptance pending |

## Purpose and scope

Define the cross-cutting contracts that must be resolved before implementation. These are proposed design constraints, not implemented functionality or an approved change to the existing technology selections.

## Minimal deployment and component ownership

One codebase and stable interfaces support all modes. Begin by measuring the smallest fully governed Solo profile rather than requiring the full distributed technology catalog. Candidate components may run in the same process or host where the trust model allows; maintain logical interfaces and independent authorization. Separate physical services only when isolation, scaling or reliability justifies them.

| Logical responsibility | Required capability in Solo | Scale-out or optional capability |
| --- | --- | --- |
| Identity and policy | Authenticated owner, scoped authorization and model restrictions | Federation, delegated administration and external identity adapters |
| Knowledge | Durable scoped records, source provenance and backup | Dedicated tenant databases, read replicas, distributed indexing |
| Task execution | Durable task state, isolated execution, explicit approvals | Distributed queues and workflow workers |
| Model access | Approved local model and provider-independent contract | Additional providers and distributed inference |
| Interfaces | CLI/API; dashboard as the planned first-class experience | Enterprise collaboration and integration profiles |
| Operations | Audit, health, backup and basic metrics | Distributed traces, HA, enterprise observability |

The service graph and resource envelope require an explicit Phase 1 ADR and measured prototype. Temporal, NATS, identity services and separate telemetry systems must not become mandatory solely because they appear in the technology catalog. No security capability is optional.

## Identity, tenant context and ownership

Every request has an authenticated principal, explicit tenant/organization context, authorized resource scope, action and policy revision. Resolve memberships and grants on the server; do not trust caller-supplied tenant IDs without validation. Background tasks and agents receive separate, short-lived scoped identities. Resource ownership is independent of the operating mode.

Use explicit membership and grant relationships. Tenant-qualified foreign keys and unique constraints should prevent cross-tenant references. Deny by default. Privileged migrations, backups and maintenance must use separate audited identities; application runtime roles must neither own protected tables nor hold superuser or BYPASSRLS privileges. Use forced RLS where appropriate. Set verified scope transaction-locally and ensure pooled connections cannot inherit prior tenant context. Test read, write, bulk operations, search, cache, exports, workers and revoked grants. A scope identifier is not itself an access grant.

Personal knowledge within a managed organization remains private from other ordinary members; administrative access, retention and export must be defined explicitly. Do not promise immunity from organization-mandated controls or from the operator of the underlying infrastructure.

## Managed execution and model access

```mermaid
flowchart LR
 H["Authenticated engineer or host"] --> O["Task and policy service"]
 O --> W["Isolated managed runner"]
 W --> B["Tool/action broker"]
 W --> M["Governed model endpoint"]
 B --> X["Authorized external resource"]
 M --> L["Approved local inference"]
 M --> R["Approved remote provider"]
 O --> A["Audit and evidence"]
 B --> A
 M --> A
```

A managed host must use approved model endpoints and tool brokers with scoped credentials and enforceable egress. A standalone host using its own account or provider credentials is an external integration; PraxisMesh cannot claim to control actions outside its execution boundary. Organization policy may prohibit that path. Document each host's actual enforcement capability before listing it as governed.

At each protected invocation revalidate identity, current policy, endpoint, model version, classification, region and approval. Deny unknown or unauthorized paths. Reserve budgets atomically before concurrent calls, reconcile actual usage and release abandoned reservations. If required policy state is unavailable, fail closed. MCP and other service tokens must be audience-scoped; do not forward a caller's token to a different audience.

A worktree provides change isolation, not an execution security boundary. Enforce filesystem, process, credential, network and resource limits in a separate runner/broker boundary. No default host socket, unrestricted network access or broad shared credentials.

## Task state and external effects

Choose a single authoritative task state store/workflow engine through an ADR. Events distribute facts, not a competing authoritative state. Define a stable operation identifier and immutable action intent. Protected approval must bind actor, target, action, parameters or digest, scope, relevant artifact revision, policy revision and expiry. Invalidate it when material inputs change; audit approvals separately from execution.

For each external side effect, use supported idempotency keys, a durable operation record and reconciliation against the target system. If completion is uncertain and safe deduplication is unavailable, suspend for reconciliation rather than retry blindly. Cancellation stops future work but does not imply external side effects were reversed. Document compensation and rollback limitations.

## Durable knowledge and recovery

| Data | Intended authoritative source |
| --- | --- |
| Approved versioned documents | Git revision |
| Membership, grants, knowledge metadata and decisions | Transactional database |
| Artifact bytes | Immutable artifact storage with checksum references |
| Search/vector representation | Derived index; rebuild from authorized source revisions |
| Workflow execution | Selected workflow/state authority |
| Audit evidence | Protected attributable event records; retention and integrity defined separately |

Define a publication and reconciliation protocol for writes spanning stores. Never treat an index as the authority. Track revision IDs, immutable content references, indexing checkpoints and tombstones. For backups, capture a manifest of compatible database recovery points, Git revisions, artifact versions and workflow/audit checkpoints. Test cross-store consistency on restoration, including missing objects, derived index rebuild, deleted data handling, access revocation and secret rotation. Measure RPO and RTO for the complete usable platform, not only PostgreSQL.

## Project repository and modernization contracts

Design [PM-43](REPOSITORY_ONBOARDING.md) as a foundational one-to-many project/repository and repository/component model, with independent authorization and provenance. Preserve stable component identities, source and target revisions, requirements, cross-repository dependency links and task/evidence associations to enable [PM-44](MODERNIZATION_MIGRATION.md). Resolve schema, grants, isolation, safe checkout and partial publication failure semantics before affected ADR approval. No dedicated migration engine or provider-specific data model is required.

## Cross-domain decision contract

Apply [PM-48](RULES_ENGINE.md): trusted typed facts, pinned rule revisions, deterministic evaluation, typed decisions and obligations, scoped evidence and domain-side enforcement. Preserve protected-action denial on unknown applicable obligations; do not let rule evaluation own workflow state or side effects. Evaluate minimum embedded topology and reuse before adding a distributed service.

## Expansion and interoperability

Mode expansion is a controlled capability and membership operation, not implicit data publication. Version schema changes, preserve stable IDs, and test rollback or forward recovery. Maintain portable exports with explicit scope, ownership, provenance, schema version and integrity verification.

Version API, plugin and event contracts. Specify authoritative ownership of synchronized fields, replay/deduplication and compatibility expectations. Define provider capability differences instead of claiming uniform functionality. Run provider-specific conformance tests before declaring support.

## Security and compliance considerations

Map data classification, trust boundaries, protected actions and evidence access in the threat model before implementation. These contracts apply across Solo, Team and Enterprise. Validate applicable PCI DSS, SOC 2 and ISO/IEC 27001 controls independently; no control is asserted operational by this document.

## Acceptance criteria

- [ ] Approve minimal governed Solo service graph and measure its resource envelope.
- [ ] Demonstrate tenant-qualified integrity, pooled-session isolation, scoped authorization and revocation.
- [ ] Demonstrate managed host enforcement and deny unauthorized external model calls.
- [ ] Demonstrate isolated runner boundaries, action-bound approvals and crash/retry reconciliation.
- [ ] Verify concurrent budget enforcement and policy changes during execution.
- [ ] Restore a consistent project and evidence set across stores; measure end-to-end recovery.
- [ ] Validate mode expansion, provider contracts and plugin/event compatibility.
- [ ] Record independent review and human acceptance of the required decisions.

## Related documentation

- [System architecture](ARCHITECTURE.md)
- [Organization](ORGANIZATION.md)
- [Knowledge](KNOWLEDGE.md)
- [Model governance](MODEL_GOVERNANCE.md)
- [Orchestration](ORCHESTRATION.md)
- [Infrastructure](INFRASTRUCTURE.md)
- [Security architecture](SECURITY_ARCHITECTURE.md)
- [Principal architecture review](reviews/2026-12-20-principal-architecture.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Proposed contract refinements and verification criteria from architecture review |
| 0.2 | 2026-12-20 | Added project repository and migration-enabling design contracts |
| 0.3 | 2026-12-20 | Linked shared decision and rule package contracts |
