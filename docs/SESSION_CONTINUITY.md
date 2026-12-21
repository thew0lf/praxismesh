# Session Continuity and Work Preservation

**Status:** Owner-directed process; independent review pending.

## Start of session

1. Read the latest repository branch, commit, agent instructions, roadmap, remediation plan, findings, risk and blocker registers.
2. Reconcile the last available handoff, open issues, pull requests, working changes and newly recovered owner requests against these records.
3. Preserve previously approved decisions. Do not repeat approval requests unless the decision changes materially or a conflict requires owner resolution.
4. Resume the current package at the first incomplete feasible action. Preserve the approved sequence, prerequisites and blocking gates.

## During work

- Map each new owner request to an existing requirement, decision, work item or explicitly tracked backlog item. Record its source, scope, status, dependencies and acceptance conditions; distinguish proposed from approved.
- Preserve original finding and risk IDs; no silent deletion, deferral, weakening or closure. Keep reasons, owners or proposed roles, revisit triggers and evidence for outstanding work.
- Update affected specifications, traceability, roadmap and evidence as work progresses. Distinguish author review, implementation, executed verification and independent acceptance.
- Keep private conversations and restricted source material in authorized private storage. Only authorized project requirements and sanitized engineering evidence may enter the public repository. Follow all publication checks in [PM-25](SECURE_CICD.md).

## Handoff record

Before ending a session, record:

- Verified repository branch and commit; uncommitted changes and outstanding reviews.
- New requests, decisions and approvals, mapped to durable records.
- Completed actions and supporting evidence; incomplete actions and dependencies.
- Active package, exact next executable action, and deferred work with revisit gates.
- Any conversation context unavailable or not yet reconciled.

Maintain this record in authorized persistent storage. A missing transcript is a recovery gap, not evidence that work was abandoned or a requirement was revoked. A handoff is not an approval or evidence of implementation.

## Current verified checkpoint

The prior verified published checkpoint is `f98529be7b56a45674c135c27d57a9250cf76ddc` (Requirements 1–10, 192 IDs). This batch adds Requirement 11 (21 draft mappings), for 213 source-linked IDs including historical 6.4.1, 8.3.10 and 10.7.1. Selected Requirement 11 source excerpts checked; complete reconciliation remains pending. README attribution stays in footer only. Resume Requirement 12 after verifying actual repository head. BL-009 remains a product launch/release-readiness dependency; current architecture documentation and ongoing engineering proceed. PM-R27 and all nine blocker IDs remain tracked. See the [plan](REMEDIATION_PLAN.md), [blockers](REMEDIATION_BLOCKERS.md) and [roadmap](../ROADMAP.md).

## Verification

Confirm that every recovered request has a durable disposition, all unresolved findings and blockers retain their identifiers, and the next action agrees with the current repository. Record any gaps. Never infer that unavailable conversation history is complete.
