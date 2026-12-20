# Configurable Intelligence and Model Governance

**GGCLTMGT · Revision 0.1 · 2026-12-20 · Architecture baseline; implementation pending**

Catalog models by provider, endpoint, version, license, execution location, region, capabilities, evaluation and costs. Role defaults are configurable; user/team/project overrides may only narrow or operate within authorized policy. Organization constraints and client/classification rules intersect. Deny wins; unknown models fail closed. No unauthorized fallback, hidden escalation or gateway bypass.

Keycloak identity, OPA and LiteLLM-compatible gateway; local runners enforce policy too. Check model, endpoint, version, data classification, region, tool access and budgets at dispatch and invocation. Record model, policy revision, reason, decision and usage without private prompt bodies by default.

Council membership is configurable and subject to the same allowlists. If policy permits only one model or provider, disclose reduced diversity. Local-only deployment is supported.

Benchmark model checkpoints against multi-language software, infrastructure, security, troubleshooting, architecture, tool safety, cost and latency; review licensing separately. Public rankings supplemental.

Acceptance: test role defaults, override, conflicting policies, prohibited regions, unavailable providers, denied fallback, budget exhaustion, direct-call bypass and audit.
