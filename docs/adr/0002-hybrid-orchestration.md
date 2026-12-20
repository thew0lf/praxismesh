# ADR 0002: Independent orchestration and risk-based autonomy

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0002 |
| Revision | 0.1 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Architectural direction approved; implementation and independent review pending |

## Context

Routine work should be automated while complex or high-risk work remains interactive.

## Alternatives considered

A single coding host could own routing, but that would constrain model independence. Fully automatic delegation is inappropriate for protected actions.

## Decision

Use model-independent orchestration, hybrid delegation, durable task state and human approval for protected actions.

## Consequences

Workflow recovery and idempotency become explicit engineering responsibilities. Pydantic AI and Temporal require evaluation.

## Security and compliance considerations

Apply the scoped access, data protection and evidence requirements in [Security](../SECURITY_ARCHITECTURE.md) and [Compliance](../COMPLIANCE.md). This decision is not evidence of implemented controls.

## Validation criteria

- [ ] Demonstrate retry, restart, cancellation, approval and bounded local operation.

## Related documentation

- [Design specification](../ORCHESTRATION.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Expanded approved direction into an individual decision record during technical writing review |
