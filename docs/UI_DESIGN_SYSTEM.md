# Modern UI and UX by Design

| Document control | Value |
| --- | --- |
| Identifier | PM-32 |
| Revision | 0.2 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Approved directive; technology selection pending |

## Design system

PraxisMesh is design-system-driven, not component-library-driven. Define consistent tokens for color, typography, spacing, themes, responsive layout, navigation, component behavior and interaction states. Target WCAG 2.2 AA, including keyboard navigation, focus management, contrast, accessible names and feedback. Support light, dark and system themes. Keep tokens and interaction contracts independent of vendor APIs where useful without building an unnecessary abstraction framework.

## Evaluation and delivery

Evaluate a cohesive component foundation against actual task, knowledge and approval workflows, accessibility, performance, security, extensibility, maintainability, community health, testability and licensing. Illustrative candidates include shadcn/ui, React Aria, Base UI, Radix UI and Mantine; specialist candidates include Apache ECharts and Monaco Editor where justified. React, TypeScript, Vite and styling frameworks remain candidates, not mandatory choices. Prefer one cohesive foundation; do not install overlapping libraries or replace a suitable technology merely for preference. Compare alternatives in an ADR and verify exact versions, licenses, transitive dependencies and distributed assets from authoritative sources before adoption.

The basic package remains CLI/host-first; dashboard delivery follows the approved scope. No new UI library or migration is approved by this directive. Apply the same core security, accessibility and design standards across all operating modes. Preserve independent GGCLTMGT branding and exclude employer-specific conventions and proprietary information.

## Acceptance criteria

- [ ] Document candidate comparisons and evaluate a small prototype before selecting foundational dependencies.
- [ ] Verify WCAG 2.2 AA with automated and manual accessibility tests.
- [ ] Verify responsive layouts, themes, accessible feedback, authorization and scope switching.
- [ ] Verify distributed assets and dependency licenses before release.

## Proposed first-version design

[ADR 0022](adr/0022-terminal-interaction-contract-ui-gate.md) (Proposed, unreviewed) and the [RM-12 design package](reviews/2026-12-25-rm12-design-package.md) propose how this directive applies to the command-line first version and the gate a browser interface must pass. They select no dependency. The directive text and acceptance criteria above are unchanged and remain open.

## References

- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [Dashboard](DASHBOARD.md)
- [Technology selection](TECHNOLOGIES.md)
- [Delivery scope](DELIVERY_SCOPE.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Adopted approved UI directive without selecting dependencies |
| 0.2 | 2026-12-25 | Linked the proposed RM-12 design without changing the directive or its acceptance criteria |
