# AI Engineering Qualification and Execution

| Document control | Value |
| --- | --- |
| Identifier | PM-30 |
| Revision | 0.3 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Owner-approved design; qualification and verification pending |

## Purpose and scope

Qualify model-independent software and DevOps engineering workflows against actual task outcomes, security, reliability and operating cost. Apply PM-27 basic-package scope and all applicable security/compliance requirements. Model roles are logical identities, not separate mandatory model installations.

## Minimum implementation

Use one evaluated local inference backend and one approved coding-host integration, with optional policy-approved external inference. A common role configuration supports software implementation, DevOps implementation and independent review without requiring a dedicated model per role. Preserve replaceable profiles and an adapter contract for future council expansion. Reuse existing inference engines, coding hosts and evaluation libraries where suitable. No custom model training, new mandatory distributed inference infrastructure or broad provider catalog is required.

A local-only profile must prove both representative engineering workflows. If a candidate cannot satisfy a mandatory quality or security gate, replace it, reduce the authorized capability or block release; do not weaken controls.

## Qualification and evaluation

| Area | Required test or evidence |
| --- | --- |
| Software | Bounded repository change, tests that demonstrate the requested behavior, regression checks, review against requirements |
| DevOps/platform | IaC or pipeline change, syntax and policy validation, plan/diff and safe isolated verification using synthetic fixtures |
| Knowledge | Scope-authorized retrieval, provenance, correct attribution, resistance to stale and poisoned context, explicit promotion |
| Tool use | Typed request validation, denied unauthorized action, cancellation, retry/reconciliation and resource limits |
| Security/privacy | Synthetic injection, secret and sensitive-data exposure checks, model/endpoint restrictions and sandbox isolation |
| Review | Seeded known defects and clean changes, missed issues, false positives, evidence quality and builder/reviewer separation |
| Reliability | Repeated runs, unavailable model, malformed output, deadlines, bounded retries and rollback to approved profile |
| Resource envelope | Setup effort, local memory/compute, latency, usage/cost and task completion under agreed budgets |

Use deterministic test oracles and reproducible fixtures where possible. Compare against direct use of the same engineering host on equivalent tasks. Freeze evaluation fixtures, versions, test commands, model/checkpoint, runtime, prompt/configuration, tool schema, policy revision, random seed where supported and machine characteristics. Run repeated live trials to characterize variability. Define thresholds and severity gates before qualification; do not invent measured results or claim universal model superiority. Routine CI uses deterministic mocks; separately approved live evaluations use bounded resources and authorized synthetic data. All applicable security tests remain mandatory regardless of model selection.

## Execution and independent assurance

Treat instructions, tool output, retrieved context and model output according to their trust boundaries. Model proposals cannot grant permissions. Validate typed actions outside the model using current scope, policy, classification, destination, approved tools, budgets and action-bound approval. Reconcile uncertain external effects rather than retry blindly. Apply publication/DLP and branch governance before any repository or deployment write.

The reviewer receives authorized task requirements, diffs and independently verifiable evidence, without being forced to adopt the builder's reasoning. Distinguish a separate review execution from genuinely independent human acceptance; using another model does not guarantee independence, correctness or absence of correlated errors. A model review is advisory; deterministic checks and appropriately authorized independent review determine acceptance. Record disagreement and unresolved findings. No agent approves its own protected change.

## Lifecycle and change control

Keep a versioned registry of approved model/checkpoint, runtime, tool capabilities, context limits, license, data-processing terms, region, evaluation results and role assignment. Record material prompt, model, provider, tool and retrieval changes. Requalify affected capabilities against versioned fixtures before promotion and support rollback to a previously approved profile when compatible with current policy. Fail closed when no authorized profile is available. Measure actual outcomes, not model self-reported confidence. Preserve privacy in evaluation records; do not retain raw private prompts by default.

## Acceptance criteria

- [x] Owner approval of AI engineering design (2026-12-20).

- [ ] Approve the initial local backend and host through evidence-based evaluation and license review.
- [ ] Demonstrate a complete software and DevOps workflow with independent review, scoped knowledge and protected publication.
- [ ] Verify all mandatory authorization, isolation, privacy, DLP and AI threat defense gates.
- [ ] Verify deterministic CI and bounded reproducible live evaluation; record results, variability and comparison baseline.
- [ ] Test failure, cancellation, model replacement and policy-approved rollback/fallback.
- [ ] Obtain independent engineering review and authorized acceptance.

## References

- [NIST AI Risk Management Framework and Generative AI Profile](https://www.nist.gov/itl/ai-risk-management-framework)
- [OWASP AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- [OWASP Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/)

These are design references, not additional mandatory certification frameworks.

## Related documentation

- [Agent roles](AGENTS.md)
- [Model governance](MODEL_GOVERNANCE.md)
- [Orchestration](ORCHESTRATION.md)
- [Testing](TESTING.md)
- [AI threat defense](AI_THREAT_DEFENSE.md)
- [Delivery scope](DELIVERY_SCOPE.md)
- [Senior AI engineering review](reviews/2026-12-20-senior-ai-engineering.md)
- [Proposed RM-10 qualification design: ADR 0020 and PM-REV-028](adr/0020-ai-qualification-independent-review.md) (Proposed, unreviewed; acceptance criteria above unchanged)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Proposed qualification, execution and model lifecycle refinements |
| 0.2 | 2026-12-20 | Recorded owner approval |
| 0.3 | 2026-12-25 | Linked the proposed, unreviewed RM-10 design; approved design and acceptance criteria unchanged |
