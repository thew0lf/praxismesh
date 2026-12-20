# Testing Architecture Design Review

| Field | Value |
| --- | --- |
| Review ID | PM-REV-015 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Reviewed revision | `328536999ad62d82193860d55aa97e116d1a966e` |
| Reviewer | AI-assisted documentation author |
| Status | Owner-approved design; implementation and independent verification pending |

## Scope

Review PM-16, PM-30, PM-34, PM-36, assurance and mandatory security/compliance requirements. There is no runnable implementation or test suite in the reviewed design baseline. This review defines test architecture, not test results.

## Findings and proposed corrective actions

| ID | Priority | Finding | Treatment | Verification |
| --- | --- | --- | --- | --- |
| TA-01 | High | Requirement-to-test and finding traceability | Assign stable test IDs and link each mandatory requirement/finding to test, environment, evidence and disposition. | Complete traceability with no unmapped mandatory control |
| TA-02 | High | Real boundary verification | Exercise actual database policies, runner isolation, broker authorization and model route enforcement, including denied paths. | Integration and adversarial tests |
| TA-03 | High | Release and supply-chain gate verification | Test CI failure behavior, secret and license denial, provenance and protected publication. | Synthetic negative CI tests and release evidence |
| TA-04 | High | State, migration and recovery verification | Test concurrency, retries, cancellation, interrupted upgrades and consistent restore. | Fault injection and replay/restore evidence |
| TA-05 | High | AI and privacy evaluation validity | Use versioned synthetic cases, deterministic oracles, repeated approved live trials, scoped retrieval and disclosure tests. | Evaluation results and policy denials |
| TA-06 | Medium | Fixture ownership and repeatability | Version seed data, isolation, setup/teardown and environment configuration; exclude unauthorized data. | Reproducible clean test run |
| TA-07 | Medium | Test tiers and flaky-test governance | Separate fast PR checks from scheduled or release qualification; require owner and expiry for quarantines; never suppress mandatory gates. | Pipeline coverage and quarantine review |
| TA-08 | Medium | Independent review and regression evidence | Require defect reproductions where feasible, review evidence and documented exceptions; preserve independent acceptance. | Before/after regression and reviewer records |

## Recommendation

Use existing native test frameworks and a small shared synthetic fixture corpus. Run deterministic checks in every PR, real integration and negative security tests on affected changes, and full qualified end-to-end, restore, release and AI evaluation checks before relevant acceptance. Do not use mocks or model self-assessment as sole evidence for real controls. Prioritize risk-based assertions over a blanket coverage percentage.

## Owner decision — approved 2026-12-20

Owner approved all eight proposed treatments, including project-specific, cross-repository and future modernization verification. Actual technology selection, implementation, tests and independent acceptance remain outstanding. All findings are open. No new mandatory service, product feature or waiver of applicable security/compliance is introduced. Reconcile overlapping findings through [PM-35](../REMEDIATION_PROCESS.md).
