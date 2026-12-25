# Architecture Remediation and Reconciliation

| Document control | Value |
| --- | --- |
| Identifier | PM-35 |
| Revision | 0.6 |
| Updated | 2026-12-25 |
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

## Review and fix rule

Owner direction of 2026-12-25, relayed in comments 8077149950 and 8077230620. The second comment replaces the backlog part of the first: no review point is set aside. The wording below is proposed and unreviewed.

**Review**

- Each item is reviewed once, with every point in one comment, including small ones.
- A point that must be fixed before the next step relies on the item is marked **BLOCKING**. A blocking point is wrong or contradictory behavior, a security problem, or a stated requirement that was missed; the point names the requirement or test it fails.
- Points without the mark are fixed as well. They do not hold up the next step.
- Each point states the expected result, so that it can be fixed correctly the first time.
- If nothing is blocking, the review says so and the item proceeds.
- After the fix pass, only the blocking points are checked again. Finished work is not reviewed again.

**Fix**

- All points of a review, blocking or not, are fixed together in one pass. The same fix is applied wherever else the same problem occurs in the affected documents.
- A point may be left unfixed only if it is factually wrong, or if it needs the owner, outside source access or a running product. Each such point is named with its reason and what would resolve it.
- If a later review finds a problem in something already fixed, that problem is fixed too, and the requirement the plan had missed is recorded in the table below so that the next plan includes it.
- If the same item fails twice, it is replanned instead of reviewed again.

**Plan**

- A build task states its purpose, files, acceptance criteria and tests before work starts, and includes every applicable row of the table below.
- Automated checks pass before a review is requested.

This rule changes how reviews run. "The item proceeds" means the next authorized step may start. It is not an ADR approval, an architecture acceptance, a finding closure, a merge authorization or a waiver of any security or compliance gate; the sections below still apply.

### Requirements that earlier plans missed

| ID | Requirement for later plans | Found by | Problem it caused | Fixed in |
| --- | --- | --- | --- | --- |
| MR-01 | A design that relies on a setting in an outside service must state what prevents the setting from being loosened, who administers that restriction separately from the workload, and the negative test that shows it. Periodic checks alone are not enough. | Review comment 8076363592 | The corrected retention design in ADR 0024 checked for drift but did not prevent it | ADR 0024 and PM-REV-031, revision 0.3 |
| MR-02 | When a control's responsibility is narrowed, every rationale and link annotation that names the control must be corrected in the same pass. | Author check for comment 8077230620 | Six rationales and two links still gave PM-C17-04 more than technical capacity after it was narrowed | PM-45 revision 0.53 |
| MR-03 | A reference to an open question must name the question's identifier and location. | Author check for comment 8077230620 | Twelve rationales pointed to an open question that the section did not contain | PM-45 revision 0.53 |
| MR-04 | A decision record that proposes something other than what a baseline page names must add a pointer to that page in the same change. | Author check for comment 8077230620 | Seven baseline pages named candidates that proposed decisions exclude from the first version, without saying so | PM-04, PM-05, PM-07, PM-08, PM-10, PM-14 and PM-17 |

Known unfixed points in finished work are listed once in [PM-REV-032](reviews/2026-12-25-known-unfixed-points.md).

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
| 0.6 | 2026-12-25 | Added the proposed review and fix rule from comments 8077149950 and 8077230620, with the table of requirements that earlier plans missed |
