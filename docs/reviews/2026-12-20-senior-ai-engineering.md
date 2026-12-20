# Senior AI Engineering Design Review

| Field | Value |
| --- | --- |
| Review ID | PM-REV-009 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Reviewed revision | `a1bde31a9f95a55a017379ad44438677569f063d` |
| Reviewer | AI-assisted documentation author applying the senior AI engineering lens |
| Status | Owner-approved design; findings and independent acceptance pending |

## Scope and disposition

Reviewed agent roles, orchestration, model governance, testing and delivery scope against the approved architecture, AI threat defense and privacy requirements. Referenced NIST AI RMF and OWASP agent security guidance. Retain the existing architecture and basic-package boundary. Add qualification and lifecycle details in [PM-30](../AI_ENGINEERING.md). No model or backend selected without evidence.

## Findings

| ID | Priority | Finding | Required treatment |
| --- | --- | --- | --- |
| AI-01 | High | Unproven model suitability | Evaluate exact checkpoint/provider versions on representative software and platform tasks; no automatic selection by brand or public benchmark. |
| AI-02 | High | Tool and host capability differences | Validate host enforcement, schema-conformant tool requests and independent policy; classify standalone hosts as external. |
| AI-03 | High | Context trust and scope | Authorize retrieval before ranking; separate trusted instructions and data; test injection, stale sources, disclosure and derived content. |
| AI-04 | High | Unsafe output and incorrect actions | Treat model outputs as proposals; validate actual diffs, commands, tool arguments and test results independently before protected actions. |
| AI-05 | High | Correlated review failures | Separate builder and reviewer contexts and permissions; measure review accuracy; require human or deterministic evidence for acceptance, not model consensus. |
| AI-06 | High | Unbounded agent loops and cost | Enforce task deadlines, token/tool limits, concurrency and atomic budgets outside the model; fail closed and reconcile usage. |
| AI-07 | High | Model/prompt/tool drift | Version deployment profiles, instruction templates, tool schemas, evaluation fixtures and policies; requalify material changes and support rollback. |
| AI-08 | Medium | Non-deterministic evaluation | Repeat live trials with versioned cases, record conditions and variability; use deterministic fixtures and mocks in routine CI. |
| AI-09 | Medium | Knowledge capture quality | Require provenance, scope and explicit promotion; verify citations against actual artifacts and prevent self-approved standards. |
| AI-10 | Medium | Excessive first-package complexity | Use one evaluated local backend, one coding-host adapter and role-configurable execution/review; defer full council, training and distributed inference unless required by evidence. |
| AI-11 | Medium | Model operational compatibility | Measure resource envelope, tool capability, latency and cost; record failure handling and approved fallback without weakening policy. |

All findings remain open for treatment and verification. Priorities reflect design risk. No additional product features or mandatory services are proposed.

## Owner decision — approved 2026-12-20

The owner approved the qualification and execution refinements. Keep role identities independent of model selection; choose the minimum eligible runtime and one coding-host adapter after evaluation. Require demonstrated software and DevOps outcomes and independent evidence, with all applicable security and compliance controls. Avoid adding models or agent frameworks without a demonstrated need.

## Related documentation

- [AI engineering](../AI_ENGINEERING.md)
- [Delivery scope](../DELIVERY_SCOPE.md)
- [Testing](../TESTING.md)
- [Principal architecture review](2026-12-20-principal-architecture.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Recorded AI engineering findings and qualification plan |
| 0.2 | 2026-12-20 | Recorded owner approval; findings remain open |
