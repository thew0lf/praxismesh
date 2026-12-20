# ADR 0011: Design-system-driven UI and licensing governance

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0011 |
| Revision | 0.1 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Approved directive; individual selections pending |

## Context

The approved UI and licensing directive requires consistent UX independent of implementation libraries and verified open-source licensing across all modes.

## Decision

Adopt [PM-32](../UI_DESIGN_SYSTEM.md) and [PM-33](../LICENSE_GOVERNANCE.md). Evaluate a cohesive frontend foundation and specialist dependencies only when justified. Maintain Apache-2.0, prefer permissive candidates, explicitly review reciprocal and restricted licenses, enforce SPDX inventory, SBOM and distribution obligations. Do not mandate shadcn/ui or any other library. Preserve basic-package scope and security/compliance standards.

## Consequences and verification

Evaluate actual candidates and exact dependencies before adoption; verify accessibility and release license gates. This ADR selects no dependency and approves no migration.

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Recorded approved directive |
