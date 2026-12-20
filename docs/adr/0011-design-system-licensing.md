# ADR 0011: Design-system-driven UI and licensing governance

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0011 |
| Revision | 0.2 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Approved directive; individual selections pending |

## Context

The approved UI and licensing directive requires consistent UX independent of implementation libraries and verified open-source licensing across all modes.

## Alternatives considered

Mandating one UI library would simplify early selection but risk unsuitable components and unnecessary lock-in. Selecting unrelated UI libraries per feature would fragment accessibility, interaction and visual consistency. A cohesive design-system contract with evaluated implementation candidates preserves consistency without a mandatory library. Blanket license exclusion would discard suitable options; unrestricted adoption would risk incompatible obligations. Evaluate exact integration and distribution instead.

## Decision

Adopt [PM-32](../UI_DESIGN_SYSTEM.md) and [PM-33](../LICENSE_GOVERNANCE.md). Evaluate a cohesive frontend foundation and specialist dependencies only when justified. Maintain Apache-2.0, prefer permissive candidates, explicitly review reciprocal and restricted licenses, enforce SPDX inventory, SBOM and distribution obligations. Do not mandate shadcn/ui or any other library. Preserve basic-package scope and security/compliance standards.

## Consequences

Evaluate actual candidates and exact dependencies before adoption. This ADR selects no dependency and approves no migration.

## Security and compliance considerations

Verify accessible interaction, project authorization, asset provenance, exact license obligations and applicable security controls before selection. Keep the dashboard optional for the basic package.

## Validation criteria

- [ ] Evaluate the proposed UI foundation for accessibility, responsive behavior, keyboard navigation and consistency.
- [ ] Verify exact component, copied source and asset licenses, SBOM and distribution obligations.
- [ ] Confirm controls and independent verification before affected acceptance.

## Related documentation

- [UI design system](../UI_DESIGN_SYSTEM.md)
- [License governance](../LICENSE_GOVERNANCE.md)
- [Delivery scope](../DELIVERY_SCOPE.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Recorded approved directive |
| 0.2 | 2026-12-20 | Completed ADR structure without changing approved decision |
