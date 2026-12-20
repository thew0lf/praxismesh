# ADR 0003: Federated knowledge ownership and memberships

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0003 |
| Revision | 0.1 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Architectural direction approved; implementation and independent review pending |

## Context

Personal, client, project, team and organization knowledge must be shared only within authorized scopes.

## Alternatives considered

A single unrestricted store leaks context; one physical database per scope creates unnecessary default overhead.

## Decision

Use logical scoped knowledge bases, many-to-many membership, PostgreSQL RLS and explicit publication; allow dedicated isolation where necessary.

## Consequences

Queries, vector ranking, caches and exports must enforce scope; cross-scope reuse requires review.

## Security and compliance considerations

Apply the scoped access, data protection and evidence requirements in [Security](../SECURITY_ARCHITECTURE.md) and [Compliance](../COMPLIANCE.md). This decision is not evidence of implemented controls.

## Validation criteria

- [ ] Test unauthorized retrieval, promotion, revocation and multi-team membership.

## Related documentation

- [Design specification](../KNOWLEDGE.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Expanded approved direction into an individual decision record during technical writing review |
