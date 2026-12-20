# Senior Software Engineering Design Review

| Field | Value |
| --- | --- |
| Review ID | PM-REV-011 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Reviewed revision | `19c7b48f04c363e0ba6a626222274df40c27b761` |
| Reviewer | AI-assisted documentation author applying the senior software engineering lens |
| Status | Owner-approved design; findings and independent acceptance pending |

## Scope and disposition

Reviewed the system architecture, architecture contracts, configuration, testing, contribution rules and basic-package delivery scope. The project remains in architecture and design. The review evaluates specifications and identifies implementation risks, not runtime defects. Preserve the approved mission and existing governance. Propose the minimal modular application approach and correctness contracts in [PM-34](../SOFTWARE_ENGINEERING.md). No new mandatory dependency, service, language or product feature is selected.

## Findings

| ID | Priority | Finding | Proposed treatment | Verification | Target phase |
| --- | --- | --- | --- | --- | --- |
| SW-01 | High | Unresolved software module and dependency boundaries | Prefer a modular application core with explicit domain ownership and dependency direction. Separate runner/security boundaries where required; avoid mandatory microservices. | Architecture dependency tests; demonstrate minimum service graph | Phase 1 |
| SW-02 | High | Task lifecycle and transaction invariants | Define legal state transitions, concurrent updates, durable intent, authoritative state and reconciliation. Reuse the PM-19 operation contract. | Concurrent transitions, crash/replay and idempotency tests | Phases 1, 3 |
| SW-03 | High | Data schema and upgrade safety | Version migrations, tenant-qualified constraints and compatible schema changes; separate migration identity; test upgrade and recovery with representative data. | Fresh install, upgrade, constraint, failure and restore tests | Phases 1, 2 |
| SW-04 | High | Authorization consistency across interfaces | Centralize policy decisions and enforce at service, data and execution boundaries; validate CLI/API/host paths, tenant grants and revocation. | Positive and negative integration tests across enabled interfaces | Phases 1–3 |
| SW-05 | High | API, plugin and configuration contracts | Specify typed inputs and outputs, versioning, validation, bounded payloads, safe errors and compatibility; reject unknown security-sensitive configuration. | Schema, negative, backwards compatibility and contract tests | Phases 1–3 |
| SW-06 | High | Failure handling and observable correctness | Define explicit error taxonomy, retryable vs terminal outcomes, timeouts and cancellation; redact diagnostics and correlate operations without storing sensitive context. | Fault injection, safe error and reconciliation tests | Phases 1–3 |
| SW-07 | High | Reproducible dependency and test gates | Lock exact dependencies, review license/security changes, enforce lint/type/test/DLP/SBOM checks and verify real integration behavior. | Reproducible clean build, CI denial and artifact evidence | Phase 1 |
| SW-08 | Medium | Maintainability and unnecessary abstraction | Use conventional idioms and existing libraries. Add languages, services, plugin abstractions and frameworks only with demonstrated need and ADR. | Dependency review and small end-to-end software/DevOps slice | Phase 1 |
| SW-09 | Medium | Test fixture and regression discipline | Maintain synthetic fixtures, meaningful assertions and defect reproductions; mock external models in routine CI but exercise real boundaries separately. | Regression fails before fix and passes after; integration qualification | All affected phases |
| SW-10 | Medium | Operational compatibility and supportability | Define supported version combinations, configuration migration, diagnostic commands and rollback/forward recovery; avoid claiming untested provider parity. | Compatibility matrix, upgrade and diagnostic tests | Phase 1 onward |
| SW-11 | Medium | Code review and traceability consistency | Require small reviewable changes, linked requirements/findings, tests, security/licensing impact and documentation; prohibit self-approval of protected actions. | Review evidence and finding disposition checks | All affected phases |

All findings remain open pending implementation and verification. Priorities are design judgments. Link overlapping PA, SE, DP, PCI, SOC, ISO and AI findings to common evidence without duplicating control implementations or automatically closing related findings. Record actual accountable owners before affected implementation. Mandatory gaps block acceptance.

## Owner decision — approved 2026-12-20

The owner approved PM-34, including a modular core as the preferred initial architecture for evaluation, explicit state and data invariants, contract-first interfaces, reproducible development and verification. Preserve independently enforced security boundaries and basic-package-first delivery. Select actual topology and dependencies only after the planned Phase 1 prototype and ADR.

## Related documentation

- [Software engineering standards](../SOFTWARE_ENGINEERING.md)
- [Findings register](../FINDINGS_REGISTER.md)
- [Architecture contracts](../ARCHITECTURE_CONTRACTS.md)
- [Delivery scope](../DELIVERY_SCOPE.md)
- [Testing](../TESTING.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Recorded software design findings and proposed treatments |
| 0.2 | 2026-12-20 | Recorded owner approval; findings remain open |
