# Observability, Evaluation and Cost Management

| Document control | Value |
| --- | --- |
| Identifier | PM-17 |
| Revision | 0.7 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Define privacy-aware metrics, traces, logs, AI evaluation and expenditure attribution.

## Telemetry

OpenTelemetry, Prometheus and Grafana form the candidate baseline; Loki, Tempo and Langfuse are optional. Correlate task, agent, model, organization/project, policy revision and outcome. Distinguish operational logs from protected audit records. Advanced telemetry infrastructure is optional for the minimal deployment; essential health, security alerts, audit records and applicable evidence are mandatory. See [platform standards](PLATFORM_ENGINEERING.md).

For the first version, [ADR 0012](adr/0012-minimal-single-host-topology.md) (approved by the owner on 2026-12-25) and [ADR 0019](adr/0019-operational-security-backup-recovery.md) (proposed, unreviewed) use the host journal, timed health checks and alert records in PostgreSQL, without OpenTelemetry, Prometheus or Grafana. The candidate baseline above is unchanged until both decisions are approved.

## Cost and evaluation

Track provider-reported tokens, cache usage where available, versioned prices and currency, estimated versus actual cost, local resource use, retries and handoff overhead. Attribute expenditure to authorized individuals, teams and projects. Enforce configured budgets and report failures without unauthorized model escalation.

Evaluate representative multi-language coding, infrastructure, architecture, troubleshooting, security and tool-use workloads using versioned fixtures, comparable environments and independent review. Record quality, latency and cost together.

## Security and compliance considerations

Exclude secrets and private prompt bodies by default. Apply scoped dashboard access and retention. Control telemetry egress and redact sensitive fields before collection.

## Approved performance qualification

The [performance review](reviews/2026-12-20-performance-reliability-scalability.md) recommends measured resource envelopes, scoped SLOs, bounded concurrency, retrieval benchmarks, failure testing and telemetry overhead limits. Establish numerical acceptance criteria before tests; do not assert unmeasured results.

The owner-approved [PM-REV-014](reviews/2026-12-20-performance-reliability-scalability.md) requires measurable project-scoped resource, throughput, latency, reliability and cost qualification; establish numerical acceptance thresholds before affected acceptance, preserve audit completeness and qualify external dependency failures. No measurements are asserted.

## Acceptance criteria

- [ ] Demonstrate trace correlation and tenant-specific cost reporting.
- [ ] Verify redaction, budget enforcement and telemetry failure handling.
- [ ] Compare models using repeatable evaluation evidence.
- [ ] Operate the core without mandatory commercial observability.

## Related documentation

- [Model governance](MODEL_GOVERNANCE.md)
- [Security](SECURITY_ARCHITECTURE.md)
- [Testing](TESTING.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
| 0.3 | 2026-12-20 | Distinguished optional telemetry infrastructure from mandatory operational evidence |
| 0.4 | 2026-12-20 | Linked proposed performance qualification |
| 0.5 | 2026-12-20 | Recorded approved performance qualification |
| 0.6 | 2026-12-25 | Linked proposed ADR 0012 and ADR 0019; existing text unchanged |
| 0.7 | 2026-12-25 | Recorded owner approval of ADR 0012 |
