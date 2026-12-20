# Observability, Evaluation and Cost Management

**GGCLTMGT · Revision 0.1 · 2026-12-20 · Architecture baseline; implementation pending**

OpenTelemetry, Prometheus, Grafana, optional Loki/Tempo and Langfuse. Correlate project, agent, task, model, policy and cost while excluding secrets and private prompts. Audit differs from ordinary logs.

Track provider-reported tokens, prices/version, estimated versus actual costs, local utilization, retries and context overhead. Enforce budgets and allowed providers. Benchmark representative tasks with repeatable fixtures and independent review.

Acceptance: trace correlation, redaction, policy budgets, tenant-specific reports, telemetry failure handling and no commercial dependency.
