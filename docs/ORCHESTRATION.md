# Agent Orchestration

**GGCLTMGT · Revision 0.1 · 2026-12-20 · Architecture baseline; implementation pending**

Hybrid delegation: routine tasks automatic within scope; moderate tasks coordinated planning and review; complex work interactive; architectural decisions may invoke the council; high-risk actions require explicit approval. Unexpected risk escalates. Risk is not change size.

Task contract: task ID, actor, organization/client/project, role, policy version, input provenance, tool allowlist, budget, stop condition, acceptance criteria, artifacts and idempotency key. States include submitted, planned, awaiting approval, queued, running, reviewing, accepted, failed and canceled.

Pydantic AI and Temporal are baseline candidates; prove minimal Solo footprint. MCP provides tools/resources; A2A provides agent interoperability; NATS JetStream candidate for durable events, not competing workflow authority. REST APIs for services.

Acceptance: restart/resume, cancellation, bounded retry, deduplication, tool authorization, protected approvals and policy-safe escalation.
