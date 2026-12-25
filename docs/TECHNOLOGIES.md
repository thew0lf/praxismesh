# Technology Selection and Licensing

| Document control | Value |
| --- | --- |
| Identifier | PM-14 |
| Revision | 0.6 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Document technology candidates and the evaluation policy. The table is not a validated dependency lockfile.

## Selection gates

Reject components that make a proprietary service or paid subscription mandatory for the core. Review security maintenance, reproducibility, portability and license obligations before comparative scoring.

| Criterion | Weight |
| --- | ---: |
| Technical suitability | 25% |
| Security and reliability | 20% |
| Open-source licensing | 20% |
| Maintainability and community | 15% |
| Performance | 10% |
| Portability and interoperability | 5% |
| Operating cost | 5% |

## Candidate baseline

| Responsibility | Candidate technologies |
| --- | --- |
| AI, API and knowledge | Python, FastAPI, Pydantic, uv, Alembic |
| Runners and CLI | Go when justified |
| Web | Evaluate React, TypeScript, Vite and cohesive UI candidates against PM-32; no mandatory library |
| Performance-critical components | Rust only with measured justification |
| Agents and workflows | Pydantic AI, Temporal |
| Inference and gateway | LiteLLM Core, llama.cpp, vLLM |
| Knowledge | PostgreSQL, pgvector, full-text search, Git, BGE-M3 |
| Artifacts | S3-compatible interface, SeaweedFS candidate |
| Identity and policy | Keycloak, OpenBao, OPA, Conftest |
| Shared decision rules | OPA/Rego and CEL initial comparison; narrow typed reference; DMN/Drools demand-driven |
| Networking | NetBird, Headscale, optional Tailscale |
| Events and chat | NATS JetStream, Matrix |
| Infrastructure | OpenTofu, Ansible, Docker Engine or Podman, Compose |
| Telemetry | OpenTelemetry, Prometheus, Grafana; optional Loki, Tempo, Langfuse |
| Quality | Ruff, mypy, pytest, native Go tests, Vitest, Playwright |
| Delivery and docs | GitHub Actions, Renovate, SBOM, Cosign, SemVer, MkDocs Material |

See [PM-48 preliminary technology evaluation](RULES_ENGINE.md#rul-01-preliminary-technology-evaluation) for candidate scope, source evidence, restricted evaluation contracts and common synthetic corpus. No candidate selected or benchmarked.

For the first version, [ADR 0012](adr/0012-minimal-single-host-topology.md) (approved by the owner on 2026-12-25) lists the candidates in this table that the first version does not use, including Temporal, NATS, Keycloak, OpenBao, SeaweedFS, LiteLLM, OPA as a service, the telemetry stack and pgvector embeddings. ADR 0013 to ADR 0022 in the [decision index](adr/README.md) record the choices for each area, with the status of each. For areas whose decision is still proposed, the table stays the candidate list.

## License governance

Apply [PM-33](LICENSE_GOVERNANCE.md) to exact direct/transitive versions, copied component code, fonts, icons, themes, templates, model checkpoints and bundled assets. Enforce SPDX inventory, SBOM, notices and release policy. No candidate is approved by listing it here.

## Decision record

Evaluate alternatives with repeatable workloads and evidence. Record exact versions, supported platforms, dependency graph, SPDX identifiers, redistribution obligations and operational footprint. Open-weight models require separate checkpoint license review; open weights are not automatically open source. Apache-2.0 does not relicense dependencies. Copyleft components require review of integration and distribution boundaries. GitHub is the intended distribution channel, not a runtime prerequisite.

## Security and compliance considerations

Check known vulnerabilities, release provenance, dependency updates, permission model and transitive licensing. Do not claim blanket license compatibility or vendor benchmarks.

## Acceptance criteria

- [ ] Complete version-specific license and dependency review.
- [ ] Prove minimal Solo operation and test ARM64/AMD64.
- [ ] Benchmark candidate components against representative workloads.
- [ ] Document alternatives and acceptance in individual ADRs.

## Related documentation

- [Charter](CHARTER.md)
- [Testing](TESTING.md)
- [Infrastructure](INFRASTRUCTURE.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
| 0.3 | 2026-12-20 | Incorporated directive licensing and candidate policy |
| 0.4 | 2026-12-20 | Linked rules-engine candidate research without selecting dependencies |
| 0.5 | 2026-12-25 | Linked proposed ADR 0012 and the decision index; candidate table unchanged |
| 0.6 | 2026-12-25 | Recorded owner approval of ADR 0012; candidate table unchanged |
