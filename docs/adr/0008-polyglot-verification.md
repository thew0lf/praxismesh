# ADR 0008: Disciplined polyglot engineering and verification

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0008 |
| Revision | 0.1 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Architectural direction approved; implementation and independent review pending |

## Context

Choose the best language for each component and deliver verified software.

## Alternatives considered

Mandating Python everywhere limits technical fit; unrestricted language proliferation adds maintenance cost.

## Decision

Use Python, Go and TypeScript where justified; Rust only with measured benefit. Require reproducible tests, independent phase reviews and ADRs.

## Consequences

Interfaces must be language-independent; each additional technology requires suitability and license evaluation.

## Security and compliance considerations

Apply the scoped access, data protection and evidence requirements in [Security](../SECURITY_ARCHITECTURE.md) and [Compliance](../COMPLIANCE.md). This decision is not evidence of implemented controls.

## Validation criteria

- [ ] Verify component contracts, unit/integration tests, dependency evidence and acceptance gates.

## Related documentation

- [Design specification](../TESTING.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Expanded approved direction into an individual decision record during technical writing review |
