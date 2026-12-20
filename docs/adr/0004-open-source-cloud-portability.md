# ADR 0004: Open-source core and cloud portability

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0004 |
| Revision | 0.2 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Architectural direction approved; implementation and independent review pending |

## Context

The core must be usable without paid providers and deployable across OCI, AWS, GCP, Azure and local infrastructure.

## Alternatives considered

Provider-native implementations can optimize a single platform but increase lock-in. Terraform's current licensing requires separate evaluation.

## Decision

Use an Apache-2.0 project, open-source runtime dependencies and OpenTofu provider modules with a common contract. Keep commercial integrations optional.

Apply [ADR 0011](0011-design-system-licensing.md) and PM-33 to actual dependency and distribution choices.

## Consequences

Provider parity and license compatibility require ongoing verification; no guarantee of free cloud capacity.

## Security and compliance considerations

Apply the scoped access, data protection and evidence requirements in [Security](../SECURITY_ARCHITECTURE.md) and [Compliance](../COMPLIANCE.md). This decision is not evidence of implemented controls.

## Validation criteria

- [ ] Test provider module contracts, license obligations and cross-provider restore.

## Related documentation

- [Design specification](../INFRASTRUCTURE.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Expanded approved direction into an individual decision record during technical writing review |
| 0.2 | 2026-12-20 | Linked approved license governance |
