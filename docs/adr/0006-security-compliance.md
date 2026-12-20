# ADR 0006: Security, privacy and compliance by design

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0006 |
| Revision | 0.1 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Architectural direction approved; implementation and independent review pending |

## Context

Security controls and applicable compliance alignment are required in every operating mode.

## Alternatives considered

Enterprise-only controls would undermine the Solo-first baseline. Provider certifications do not establish application compliance.

## Decision

Use zero-trust access, scoped identity, secure communications, evidence collection and PCI DSS, SOC 2 and ISO/IEC 27001 control alignment.

## Consequences

Formal scope, framework crosswalks, independent assessment and E2EE/audit trade-offs need validation.

## Security and compliance considerations

Apply the scoped access, data protection and evidence requirements in [Security](../SECURITY_ARCHITECTURE.md) and [Compliance](../COMPLIANCE.md). This decision is not evidence of implemented controls.

## Validation criteria

- [ ] Test authorization and protected communication; map evidence to applicable controls.

## Related documentation

- [Design specification](../SECURITY_ARCHITECTURE.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Expanded approved direction into an individual decision record during technical writing review |
