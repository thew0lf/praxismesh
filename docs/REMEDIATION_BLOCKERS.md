# Remediation Blocker Register

| Document control | Value |
| --- | --- |
| Identifier | PM-46 |
| Revision | 0.1 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Active |

## Rules

Keep the current package active until all feasible corrective work is performed and each remaining dependency has a specific resolution plan. An actual external dependency is not an approval to skip unfinished work. Never declare completion from an author's review. Revisit each record at its trigger and before its blocking gate. GGCLTMGT retains decision authority; proposed responsible roles below are not accepted named assignments. Record named assignments when confirmed. Continue independent, non-conflicting work only where it advances the current package or resolves a dependency; do not switch the primary remediation package while feasible current-package work remains. Do not purchase standards or represent unauthorised access as approved.

| Blocker | Package | Status and evidence | Proposed responsible role | Resolution / acceptance | Revisit trigger and blocking gate |
| --- | --- | --- | --- | --- | --- |
| BL-001 | RM-01 / TW-14 | Open: rendered Mermaid, light/dark and accessibility evidence absent | Documentation / assurance | Render diagrams and site with supported tooling, verify actual output and accessibility, record versions and results | Before final architecture acceptance; retest after relevant documentation changes |
| BL-002 | RM-01 / TW-01–14 | Open: no independent reviewer | Project owner / independent reviewer | Assign qualified reviewer distinct from author; record scope, evidence, corrections and explicit acceptance | Before final architecture acceptance |
| BL-003 | RM-01 / TW-14 | Open: planned PDF portfolio | Documentation / publication | Generate versioned documents, visually review every page, link artifacts to source revision | Phase 9 publication gate, earlier if needed for independent review |
| BL-004 | RM-08 / PCI source access | Access obstacle reduced: council's direct PDF endpoint fails, but [readable college-hosted PCI SSC v4.0.1 June 2024 copy](https://www.middlebury.edu/sites/default/files/2025-01/PCI-DSS-v4_0_1.pdf) has 397 pages, with cover and edition confirmed; not byte-compared with publisher copy | Security / assurance | Reconcile copy with publisher edition and official change notices; record requirement IDs, conditions, page references and verification procedures; independently check completeness | Now, RM-08 before affected ADR approval |
| BL-005 | RM-08 / SOC 2 source access | Open: official AICPA page identified; authorized detailed criteria and description criteria not yet inspected | Compliance / assurance | Locate authorized accessible copies; if access requires account, identify specific access requirement; reconcile all criteria, scope and evidence | Now, RM-08 before affected ADR approval |
| BL-006 | RM-08 / ISO source access | Open: ISO and IEC official edition pages confirmed; full normative text not reviewed | Compliance / assurance | Check authorized institutional access and licensed source options; request only necessary access from owner if unavoidable; reconcile clauses and Annex A/SoA | Now, RM-08 before affected ADR approval |
| BL-007 | RM-08 / named control ownership | Open: roles proposed, individuals unconfirmed | Project owner | Establish actual scope, named accountable owners, responsibility and independent reviewer assignments | RM-08, before affected ADR approval |
| BL-008 | RM-08 / individual mapping | Open: PM-45 has initial control bundles; exact requirement mappings and tests unresolved | Compliance / engineering | Reconcile every requirement, separate formal applicability and baseline relevance, design controls, stable specific verification IDs, evidence and scope; record discrepancies and independent review | Now, after relevant source access; before affected ADR approval |

## Update history

2026-12-20: established individual blockers and gates. Researched alternative PCI source; no normative mapping claimed complete. RM-08 remains active.

## Related documentation

[Remediation plan](REMEDIATION_PLAN.md), [Remediation process](REMEDIATION_PROCESS.md), [RM-08 evidence](reviews/2026-12-20-rm08-control-design.md), [RM-01 evidence](reviews/2026-12-20-rm01-documentation-remediation.md).

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Created active blocker register and revisit gates |
