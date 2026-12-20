# ADR 0005: Configurable model governance

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0005 |
| Revision | 0.1 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Architectural direction approved; implementation and independent review pending |

## Context

Individuals and enterprises may require different models, providers and processing regions.

## Alternatives considered

Hard-coded defaults prevent enterprise adoption; prompt-only restrictions can be bypassed.

## Decision

Use configurable role defaults, an approved catalog, effective policy intersections and fail-closed enforcement at gateway and runner.

## Consequences

Unauthorized fallback is prohibited; restricted council diversity must be disclosed.

## Security and compliance considerations

Apply the scoped access, data protection and evidence requirements in [Security](../SECURITY_ARCHITECTURE.md) and [Compliance](../COMPLIANCE.md). This decision is not evidence of implemented controls.

## Validation criteria

- [ ] Test allowed/denied models, overrides, fallback and policy change mid-task.

## Related documentation

- [Design specification](../MODEL_GOVERNANCE.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Expanded approved direction into an individual decision record during technical writing review |
