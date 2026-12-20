# Software Engineering Architecture and Quality Standards

| Document control | Value |
| --- | --- |
| Identifier | PM-34 |
| Revision | 0.2 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Owner-approved design; implementation and independent verification pending |

## Purpose and scope

Deliver maintainable, verifiable software for the basic package while preserving one core architecture across Solo, Team and Enterprise. Apply PM-19, PM-27, PM-30 and all applicable security, privacy, compliance and license requirements. This specification defines implementation expectations, not new product features.

## Application structure

Prefer a modular application core with explicit responsibilities for task management, knowledge, identity/policy, model access, assurance and integration. Keep deployment topology separate from logical modules. A modular monolith is a candidate for the initial control plane, not a mandate to colocate untrusted execution or bypass isolation. Independently enforce runner, credentials, data and model access boundaries. Select the smallest governed service graph through evidence and an ADR.

Define dependency direction, module-owned data and public contracts. Domain/application behavior must not depend directly on a particular model vendor, transport or UI library. Use conventional language idioms and established libraries; introduce adapters at actual variability boundaries. Do not build a universal framework, custom ORM, workflow engine or plugin marketplace simply because future expansion is possible. Additional languages and services require a concrete need, lifecycle cost and approved decision.

## Correctness and state

- Define legal task-state transitions, invariants, ownership, concurrency semantics and atomic updates. Use the existing action-intent and reconciliation contract; never treat external side effects as part of an atomic database transaction.
- Version schema migrations and protect tenant-qualified integrity with database constraints and scoped non-bypass runtime roles. Validate migration prerequisites, failure recovery and compatible upgrades using synthetic representative data.
- Maintain one authoritative source per resource, derived indexes and explicit publication/reconciliation boundaries. Avoid dual writes without a failure-recovery contract.
- Validate input and output schemas, resource limits, serialization and compatibility at API, CLI, integration and model-tool boundaries. Treat unknown security-sensitive configuration as invalid and fail closed.
- Enforce current policy at actual service and execution boundaries, not only in clients. Use safe error responses and redacted correlation identifiers; classify retryable, terminal and uncertain outcomes. Bound retries, deadlines and cancellation; reconcile uncertain effects.

## Development and verification

Use version-controlled source, configuration schemas, migrations, test fixtures, dependency lockfiles and reproducible build commands. Follow native tooling and style per selected language. Enforce the applicable PM-25 repository DLP, PM-26 environment/ref governance and PM-33 license policy from the start. Protect test information, credentials, build outputs, logs and evidence.

Each meaningful change must include requirements or finding references, acceptance criteria, focused implementation, automated tests, security and license impact where applicable, and updated documentation. Fixes require a regression reproduction where technically feasible; explain any exception. Independently review protected changes. Use deterministic mocks for routine external AI testing; verify real storage, authorization, runner and provider integration boundaries before accepting them. Use existing test and CI tools rather than building substitutes.

## Basic package acceptance

Demonstrate one complete software task and one DevOps task through the approved initial host and CLI, authorized knowledge, bounded execution, independent review, tests, evidence and protected publication. Prove fresh install, upgrade, configuration validation, failure recovery, permission denial and restore. Measure operational overhead and compare outcomes with the existing coding host. Establish the minimum service graph and exact versioned dependencies before implementation acceptance. No autonomous production deployment or broad integration catalog is required.

## Acceptance criteria

- [x] Owner approval of software engineering design (2026-12-20).

- [ ] Approve module boundaries, dependency rules and minimum service graph.
- [ ] Verify state transitions, concurrency, schema integrity and safe migrations.
- [ ] Verify authorization, input validation, bounded failures and recovery.
- [ ] Verify reproducible builds, dependency inventory, automated tests and release gates.
- [ ] Complete both basic-package workflows with independent review and traceable evidence.
- [ ] Resolve applicable mandatory findings and obtain independent acceptance.

## Related documentation

- [Architecture contracts](ARCHITECTURE_CONTRACTS.md)
- [Delivery scope](DELIVERY_SCOPE.md)
- [Configuration](CONFIGURATION.md)
- [Testing](TESTING.md)
- [License governance](LICENSE_GOVERNANCE.md)
- [Findings register](FINDINGS_REGISTER.md)
- [Senior software engineering review](reviews/2026-12-20-senior-software-engineering.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Proposed software architecture, correctness and maintainability refinements |
| 0.2 | 2026-12-20 | Recorded owner approval; retained evidence gates |
