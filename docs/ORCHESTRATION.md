# Agent Orchestration

| Document control | Value |
| --- | --- |
| Identifier | PM-04 |
| Revision | 0.3 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Specify hybrid task delegation, the task contract and durable execution boundaries.

## Risk-based routing

| Task class | Intended handling |
| --- | --- |
| Routine | Automatic delegation within authorized scope |
| Moderate | Coordinated planning, execution and independent review |
| Complex | Interactive planning and targeted specialists |
| Architectural | On-demand advisory council and human design decision |
| High risk | Explicit approval before protected action and documented rollback |

Risk is based on impact, reversibility, sensitivity and uncertainty, not change size. Unexpected complexity or conflicting requirements must trigger escalation.

Use the [shared rules engine](RULES_ENGINE.md) for applicable classification, routing, approval requirements, model eligibility and task budgets. Orchestration retains durable workflow state and execution ownership; a rule result is not authority to execute. Revalidate protected actions at the actual enforcement point.

## Execution contract

Each task must record its identifier, actor, organization/client/project scope, role, policy revision, input provenance, authorized tools, budget, deadline or stop condition, acceptance criteria, artifacts and idempotency key. Proposed states: submitted, planned, awaiting approval, queued, running, reviewing, accepted, failed and canceled. Persist decisions and side effects separately.

Pydantic AI and Temporal are preferred candidates, subject to proof of compatibility and a minimal Solo footprint. MCP provides scoped tool and resource access; A2A supports cross-agent exchanges. NATS JetStream may distribute events without becoming a competing workflow authority.

## Security and compliance considerations

Check permissions and approval state before tool execution and again after policy changes. Retrying a workflow must not repeat non-idempotent side effects without reconciliation.

## Acceptance criteria

- [ ] Verify restart and resume, cancellation and bounded retries.
- [ ] Verify duplicate suppression and recovery after partial side effects.
- [ ] Reject unauthorized escalation, tools and protected actions.
- [ ] Measure Solo operational overhead before requiring distributed services.

## Related documentation

- [Architecture](ARCHITECTURE.md)
- [Model governance](MODEL_GOVERNANCE.md)
- [Assurance](ASSURANCE.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
| 0.3 | 2026-12-20 | Linked shared deterministic decision contract for routing and approvals |
