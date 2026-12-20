# ADR 0010: Progressive delivery, reuse and scope discipline

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0010 |
| Revision | 0.1 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Owner-approved decision |

## Context

The full PraxisMesh vision includes numerous integrations, enterprise deployment profiles and governance capabilities. Simultaneous implementation would increase complexity and delay practical engineering value.

## Alternatives considered

Delivering the entire technology and integration catalog first increases dependency and validation burden. A reduced standalone product with weaker security would undermine the approved architecture. A basic package on the same core architecture preserves the growth path while limiting initial delivery scope.

## Decision

Adopt Progressive Delivery by Design. Deliver the smallest useful governed engineering package first, integrate proven tools where possible, and require a documented need and explicit owner approval for material scope expansion. Human and AI contributors must challenge unnecessary complexity and duplication. Do not replace Slack, Teams or existing general-purpose engineering infrastructure.

## Consequences

Additional functionality is staged rather than discarded. Applicable security and compliance controls remain mandatory. The initial dependency set requires separate technical evaluation and acceptance. The nine phases and fourteen review gates are retained.

## Verification

- [ ] Demonstrate the basic package workflow and measured operating envelope.
- [ ] Review new scope requests against the approved policy.
- [ ] Record dependency reuse and justified custom development.

## Related documentation

- [Delivery and scope governance](../DELIVERY_SCOPE.md)
- [Project scope review](../reviews/2026-12-20-project-scope.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Recorded owner approval |
