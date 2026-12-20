# Architecture Remediation and Reconciliation

| Document control | Value |
| --- | --- |
| Identifier | PM-35 |
| Revision | 0.5 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Owner-approved governance and treatment plan; execution pending |

## Purpose

Resolve the design risks identified by all specialist reviews before final architecture acceptance and before affected implementation. Reconcile overlapping findings into common treatment work packages while retaining every original ID and its individual verification obligation. This is a pre-implementation governance review, not an additional recurring phase gate or a new software product.

## Required sequence

1. Complete the remaining specialist design reviews and reconcile their numbered findings into PM-31.
2. Inventory every finding and linked security risk. Check source coverage, duplicates, dependencies, severity and existing approved decisions.
3. Resolve design issues through concrete contracts, specifications, ADRs and acceptance criteria. Complete applicable individual framework mappings and control designs in [PM-39](CONTROL_REGISTER.md) before affected ADR approval. Group common treatments without merging or deleting original findings. Record actual accountable owners, target deliverables, verification and dependencies.
4. Independently re-review the affected architecture and treatments; record reviewer identity, scope, evidence and residual design risks. An author review is not independent acceptance.
5. Obtain authorized architecture acceptance before affected product implementation. Unresolved blocking design decisions prevent acceptance. Where a measured prototype is necessary to resolve a design decision, authorize a bounded, isolated evaluation; do not treat it as accepted product implementation.
6. Implement controls alongside capabilities and collect evidence. No applicable security, privacy, licensing or compliance requirement may be deferred for schedule convenience.
7. Verify each original finding against its acceptance criteria, record independent evidence and obtain authorized closure. Do not close a finding solely because an architecture, shared treatment or risk decision was approved.

## Active blocker management

Use [PM-46](REMEDIATION_BLOCKERS.md) for each outstanding dependency, responsible role or confirmed owner, resolution criteria, revisit trigger and blocking gate. Exhaust feasible work within the active package before switching to another. Routine corrective work needs no repeated approval; material decisions and external access remain subject to authorization.

## Disposition

Use PM-31 as the authoritative register; retain the original review records and PM-21 risk references. Distinguish design resolution, implementation and independent verification. Documentation-only corrections can be verified before implementation; technical findings cannot be represented as fixed until verified. Document a justified applicability decision when a finding concerns a capability outside the enabled scope; retain the obligation for later activation. Mandatory unresolved gaps block affected release. Residual risk acceptance cannot waive a mandatory control.

## Reconciliation baseline

[PM-37](REMEDIATION_PLAN.md) maps every current finding and security risk to proposed shared treatments, with role assignments and verification criteria. Owner approved the treatment plan on 2026-12-20. Actual accountable owners, individual design resolution, independent re-review and implementation evidence remain required.

## Remediation review exit

- [ ] Every source finding is reconciled to a treatment, named accountable owner, milestone and measurable verification.
- [ ] Blocking design decisions are resolved, including minimum governed Solo topology, authority, trust boundaries and verified individual requirement mappings; no affected ADR approved without compliance impact assessment.
- [ ] Common treatments trace to all relevant original IDs without duplicate implementation work.
- [ ] Approved architecture and roadmap are reconciled and independently reviewed.
- [ ] Authorized human accepts the architecture; implementation and evidence obligations remain tracked.

## Related documentation

- [Findings register](FINDINGS_REGISTER.md)
- [Assurance](ASSURANCE.md)
- [Delivery scope](DELIVERY_SCOPE.md)
- [Architecture contracts](ARCHITECTURE_CONTRACTS.md)
- [Roadmap](../ROADMAP.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Recorded approved pre-implementation remediation and reconciliation process |
| 0.2 | 2026-12-20 | Linked draft reconciliation baseline |
| 0.3 | 2026-12-20 | Required pre-ADR compliance planning |
| 0.4 | 2026-12-20 | Recorded authorization to execute remediation plan |
| 0.5 | 2026-12-20 | Recorded owner-directed no-abandonment and blocker tracking policy |
