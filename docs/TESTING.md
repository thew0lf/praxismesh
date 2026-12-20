# Automated Testing Standards

**GGCLTMGT · Revision 0.1 · 2026-12-20 · Architecture baseline; implementation pending**

Ship source, tests, fixtures, repeatable commands and CI evidence. New behavior needs tests; defects require regression reproduction failing before and passing after. Coverage targets set by component risk; critical authorization and isolation need positive and negative cases.

| Layer | Tools |
| --- | --- |
| Python | pytest |
| Go | native testing |
| TypeScript | Vitest, Testing Library |
| Browser | Playwright |
| Services | Testcontainers, OpenAPI contract tests, Schemathesis candidate |
| Infrastructure | OpenTofu tests, Terratest candidate |
| Security/policy | OPA tests, Conftest, Trivy, Checkov, OWASP ZAP |
| Load/recovery | k6 candidate, fault and restore tests |
| AI | deterministic mocks in CI, opt-in versioned live evaluations |

Required scenarios: cross-tenant and scope denials, many-to-many membership, Solo→Team→Enterprise growth, model allowlists/fallback, credential handling, untrusted instructions, publication, indexing/deletion, retries/cancellation, integration replay, backups and provider contracts.

CI works without paid services. Live provider tests explicitly configured with budgets; no secrets in fixtures. Publish results and block on failures. No runtime tests exist yet in this documentation-only baseline.
