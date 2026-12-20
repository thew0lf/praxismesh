# Technology Selection and Licensing

**GGCLTMGT · Revision 0.1 · 2026-12-20 · Architecture baseline; implementation pending**

Open-source core is a mandatory gate; commercial integrations optional. Evaluate technical suitability 25%, security/reliability 20%, license 20%, maintainability 15%, performance 10%, portability 5%, cost 5%.

| Responsibility | Baseline / candidate |
| --- | --- |
| AI, API and knowledge | Python, FastAPI, Pydantic, uv, Alembic |
| Runners/CLI | Go where justified |
| Web | React/TypeScript, Vite |
| Performance | Rust only with evidence |
| Agents/workflows | Pydantic AI, Temporal |
| Inference/gateway | LiteLLM Core, llama.cpp, vLLM |
| Knowledge | PostgreSQL, pgvector, Git, BGE-M3 |
| Storage | S3-compatible interface, SeaweedFS candidate |
| Identity/security | Keycloak, OpenBao, OPA, Conftest |
| Network | NetBird/Headscale, optional Tailscale |
| Events/chat | NATS JetStream, Matrix |
| Infrastructure | OpenTofu, Ansible, Docker Engine/Podman, Compose |
| Telemetry | OpenTelemetry, Prometheus, Grafana, optional Loki/Tempo/Langfuse |
| Delivery | GitHub Actions, Renovate, SBOM, Cosign, SemVer |

Validate exact versions, dependency licenses and SPDX, security maintenance, ARM64/AMD64 and integration compatibility. Open-weight models need separate license review. Copyleft distribution boundaries require review; Apache-2.0 does not relicense dependencies. No benchmark or integration test is claimed.
