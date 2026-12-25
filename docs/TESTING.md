# Automated Testing Standards

| Document control | Value |
| --- | --- |
| Identifier | PM-16 |
| Revision | 0.9 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Require repeatable test suites with delivered software and risk-based verification across software, infrastructure and AI workflows.

## Test requirements

Ship source, tests, fixtures, documented commands and CI evidence together. New behavior requires meaningful assertions. Defect fixes require regression reproductions that fail before the fix and pass after it. Define coverage targets per component based on risk; critical authorization and isolation require positive and negative cases. No fabricated coverage values.

| Layer | Proposed approach |
| --- | --- |
| Python | pytest, Ruff, mypy |
| Go | Native testing and race checks where appropriate |
| TypeScript | Vitest and Testing Library |
| Browser and workflow | Playwright |
| Service integration | Testcontainers and OpenAPI contract tests; Schemathesis candidate |
| Infrastructure | OpenTofu tests; Terratest candidate |
| Policy | OPA tests and Conftest |
| Security | Trivy, Checkov, OWASP ZAP as applicable |
| Performance and recovery | k6 candidate, fault injection and restore tests |
| AI | Deterministic mocks in routine CI; opt-in live model evaluation |

## Required scenarios

Verify tenant and scope isolation, many-to-many membership, Solo-to-Team-to-Enterprise growth, model allowlists and fallback denial, secret handling, untrusted inputs, knowledge publication and deletion, retries, cancellation, integration replay, backup restore and provider contracts.

Routine CI must run without paid services. Live model/provider tests require explicit credentials and budgets. Record test commands, environment, revision and results. Quarantined tests need an owner, rationale and expiry.

## AI evaluation design

The [AI qualification plan](AI_ENGINEERING.md) requires repeatable software and infrastructure tasks, independent review-quality fixtures, deterministic CI and separately approved live trials. Required security tests are never optional; mock tests must be supplemented by real enforcement and integration verification before acceptance.

## Software correctness and lifecycle tests

[PM-34](SOFTWARE_ENGINEERING.md) proposes state-transition and concurrency tests, schema constraint and migration tests, contract compatibility, failure/reconciliation tests and reproducible clean builds. Retain actual integration tests for required controls; mocks alone cannot establish enforcement.

## Security and compliance considerations

Use synthetic or authorized fixtures, never production secrets or unapproved client data. Security tests and policy denials are required wherever relevant.

## Approved verification architecture

The [testing architecture review](reviews/2026-12-20-testing-architecture.md) requires stable test IDs linked to requirements and findings, deterministic PR gates, real negative boundary tests and release qualification. No mandatory control can be satisfied only by a mock or waived through test quarantine.

## Control-to-test traceability

Each applicable individual requirement must map to internal controls and stable test or procedural verification IDs. Define positive and negative outcomes, environment, cadence and planned evidence before affected ADR approval. Verify actual enforcement, not only mocks. Link results to revisions, findings and controls. Required failures or missing mandatory evidence block acceptance. See [PM-39](CONTROL_REGISTER.md).

## Project and repository test boundaries

Use existing project-specific test frameworks, CI/CD and language-native tools. Apply PM-R25/PM-R26 to repository authorization, cross-repository contract and dependency changes, independent publication, partial failure reconciliation and migration parity when enabled. Do not require a separate test platform. Owner approved PM-REV-015 on 2026-12-20; actual test implementation and independent verification remain pending.

## Proposed first-version test design

2026-12-25, proposed and unreviewed: [ADR 0021](adr/0021-test-traceability-tiers-engineering-acceptance.md) and the [RM-11 design package](reviews/2026-12-25-rm11-design-package.md) propose how the requirements above are met in the first version: test plan and trace check, tiers, fixture manifest, temporary database harness, fresh-machine runner, quarantine and regression rules, supported combination record and release evidence bundle. This section links the proposal; the approved text and acceptance criteria above are unchanged.

## Acceptance criteria

- [ ] Deliver reproducible unit, integration and applicable end-to-end tests with code.
- [ ] Block merge on required failing tests.
- [ ] Record regression reproductions and risk-based coverage.
- [ ] Run independent security, infrastructure and recovery checks before relevant release acceptance.

## Related documentation

- [Assurance](ASSURANCE.md)
- [Model governance](MODEL_GOVERNANCE.md)
- [Roadmap](../ROADMAP.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
| 0.3 | 2026-12-20 | Linked proposed model qualification tests |
| 0.4 | 2026-12-20 | Recorded approved AI evaluation approach |
| 0.5 | 2026-12-20 | Linked proposed software correctness and upgrade testing |
| 0.6 | 2026-12-20 | Linked proposed verification architecture |
| 0.7 | 2026-12-20 | Required individual control-to-test traceability |
| 0.8 | 2026-12-20 | Recorded owner approval of testing treatments and project-specific verification |
| 0.9 | 2026-12-25 | Linked the proposed RM-11 first-version test design; approved text unchanged |
