<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-dark.svg">
  <img src="docs/assets/logo.svg" alt="PraxisMesh" width="110">
</picture>

# PraxisMesh

### An Open Engineering Intelligence Project

**Multiple models. Shared knowledge. Unified engineering.**

Solo-first · Designed for enterprise growth · Model-agnostic · Multi-cloud · Open source by design

![Status](https://img.shields.io/badge/Status-Architecture%20%26%20Design-64748b)
![License](https://img.shields.io/badge/License-Apache--2.0-blue.svg)

[Quick start](#quick-start) · [Architecture](#architecture) · [Operating modes](#operating-modes) · [Engineering agents](#engineering-agents) · [Technologies](#technologies) · [Security](#security-and-compliance) · [Roadmap](#roadmap) · [Documentation](#documentation)

</div>

---

## Why PraxisMesh

Engineering intelligence should not depend on one model, programming language, cloud provider or proprietary ecosystem. PraxisMesh is designed to unite specialized local engineering agents, optional frontier-model consultants, persistent engineering knowledge and human collaboration.

**The engineer owns the decisions. The platform preserves the knowledge.**

The objective is correct, verified engineering outcomes across software development, DevOps and platform engineering, from an independent consultant to a distributed engineering organization.

## PraxisMesh in 60 seconds

```mermaid
flowchart LR
    H[Engineer] --> P[Primary engineering interface]
    P --> O[Hybrid orchestration]
    O --> E[Software and DevOps agents]
    O -. On demand .-> C[Independent advisory council]
    C --> H
    E --> R[Independent assurance]
    R --> Q[Automated validation]
    Q --> H
    O <--> K[(Shared engineering knowledge)]
    E <--> K
    R <--> K
```

## Architecture

```mermaid
flowchart TB
    U[Principal Software DevOps Platform Engineer]
    U --> UI[Dashboard / CLI / Claude Code / OpenCode]
    UI <--> G[Authenticated API and integration gateway]
    G <--> O[Model-independent orchestration]
    O <--> M[Policy-controlled model gateway]
    M <--> S[Local software agents]
    M <--> D[Local DevOps and platform agents]
    M -. Consultation .-> C[Frontier advisory council]
    O --> B[Authorized action broker]
    B --> X[Isolated execution workspace]
    C -. Recommendations .-> U
    O <--> A[Independent assurance agents]
    O <--> K[Shared engineering knowledge]
    K --> PG[(PostgreSQL / pgvector)]
    K --> Git[Versioned knowledge]
    G <--> I[Collaboration and plugin adapters]
    O --> V[Testing and approval gates]
    V --> U
```

The design permits automatic delegation for routine tasks within authorized scope. Complex work requires interactive planning; high-risk actions require explicit approval and appropriate independent validation. The advisory council is optional and does not own engineering decisions.

See [Architecture](docs/ARCHITECTURE.md), [Agent architecture](docs/AGENTS.md) and [Orchestration](docs/ORCHESTRATION.md).

## Operating modes

| Mode | Intended experience |
| --- | --- |
| Solo | Low-overhead personal engineering environment, private knowledge, local agents and optional consultants |
| Team | Shared workspaces, human/agent messaging, project channels and collaborative decisions |
| Enterprise | Multiple teams, federated identity, cross-team policy and scalable operations |

One codebase. Security and compliance capabilities are foundational in every mode, not premium features. Solo-to-Team-to-Enterprise growth preserves identity, personal knowledge, projects, history and evidence without implicit sharing. See [organizational scalability](docs/ORGANIZATION.md).

## Engineering agents

Claude Code with Opus is the preferred initial interactive profile; an open-source OpenCode path is also planned. Local software and platform agents are intended to perform engineering work across languages. Independent review agents will evaluate findings. Agent identities are separate from configurable model profiles; the selection of specific checkpoints is subject to licensing, capability and reproducible evaluation.

## Technical advisory council

On-demand, independent high-capability models provide alternative designs, trade-offs and risk analysis. The planned workflow collects each initial recommendation independently and presents the evidence for the engineer's decision. External providers are optional. Role defaults and council membership are configurable, subject to organization, team and project restrictions that must be enforced at execution boundaries. See [model governance](docs/MODEL_GOVERNANCE.md).

## Shared engineering knowledge

Versioned engineering documentation, persistent memory, evidence, task state and decision records will be shared through an authenticated knowledge API and MCP. Scope-aware hybrid retrieval is intended to combine exact technical terms with semantic search. Proposed findings do not silently become approved engineering standards. Personal, client, project, team, department and enterprise knowledge are independently scoped. Many-to-many memberships never merge unrelated knowledge bases.

## Dashboard and collaboration

After the CLI-first basic package, a web dashboard is planned for agent configuration, execution, consultations, knowledge, approvals, integration management, security and costs. The CLI and API must remain independently usable. Solo, Team and Enterprise share the same communication architecture.

## Integrations

The basic package is designed for multiple existing Git repositories per project and multiple components within a monorepo, with local Git and one qualified remote provider adapter. Additional integrations are staged. Reuse authorized existing Git hosts, CI/CD, identity (including Entra ID where appropriate), project management and collaboration services; do not assume their enterprise-wide administration. See [repository onboarding](docs/REPOSITORY_ONBOARDING.md) and [planned modernization workflows](docs/MODERNIZATION_MIGRATION.md).

## Technologies

The following evaluation candidates are organized by engineering responsibility. Listing a component does not select it or require a separate service; the minimum topology and exact versions remain subject to qualification. See [Technology evaluation](docs/TECHNOLOGIES.md) for alternatives, licensing gates and validation.

| Layer | Evaluation candidates |
| --- | --- |
| Application and interfaces | Python, FastAPI, Pydantic; Go; frontend candidates subject to evaluation |
| Agent and workflow execution | Pydantic AI, MCP; evaluate simple bounded dispatch first; Temporal and A2A only where justified |
| Model access | LiteLLM Core, llama.cpp, vLLM |
| Knowledge | PostgreSQL, pgvector, Git, BGE-M3 candidate |
| Events and collaboration | Native task context first; NATS JetStream and Matrix optional candidates |
| Identity and policy | Keycloak, OpenBao, OPA, Conftest |
| Infrastructure | OpenTofu, Ansible, Docker Engine / Podman, Compose |
| Observability | OpenTelemetry, Prometheus, Grafana, optional Loki, Tempo, Langfuse |
| Quality and security | pytest, Ruff, mypy, Playwright, Trivy, Checkov, Cosign, SBOM |
| Documentation and delivery | Markdown, Mermaid, MkDocs Material, GitHub Actions |

## Deployment

The target providers are Oracle OCI, AWS, Google Cloud, Microsoft Azure and local/on-premises infrastructure. Provider-specific modules will expose a common deployment contract. The optional [OCI Always Free Solo profile](docs/OCI_SOLO_PROFILE.md) is the preferred cloud development and integration reference; verify actual eligibility, capacity, costs and recovery. Local operation remains supported. No cloud provider is mandatory.

## Quick start

Start with the [architecture charter](docs/CHARTER.md), [system architecture](docs/ARCHITECTURE.md) and [implementation roadmap](ROADMAP.md).

## Security and compliance

Zero trust, least privilege, client and project isolation, secure communication, scoped agent identities, encrypted backups, policy-controlled external context and auditable actions are design requirements. Relevant SOC 2, ISO/IEC 27001 and PCI DSS safeguards are mandatory engineering standards even without formal compliance obligations. Map formal applicability and risk-based baseline relevance separately before affected ADR approval. Individual control designs, tests and evidence remain pending in the [control register](docs/CONTROL_REGISTER.md). Alignment does not constitute certification, attestation or a PCI assessment. See [Security](docs/SECURITY_ARCHITECTURE.md), [Compliance](docs/COMPLIANCE.md) and [SECURITY.md](SECURITY.md).

## Design principles

Best Tool for the Job · Open Source by Design · Modern UI and UX by Design · Open-Source Licensing by Design · Security and Compliance Standards by Default · Project Responsibility Boundary · Compliance by Design · Extensibility by Design · Cloud, Model and Language Agnosticism · Security and Privacy by Design · AI-Assisted Adversarial Threat Prevention by Design · Secure CI/CD and Repository Data Loss Prevention by Design · Environment and Branch Governance by Design · Human-in-the-Loop · Interoperability and Resilience by Design · Unified Engineering Experience · Collaboration and Secure Communication by Design · Progressive Delivery by Design · Simplicity by Design · Configurable Intelligence by Design · Independent Knowledge Ownership · Multi-Tenancy and Organizational Scalability · Evolutionary Scalability by Design. See the [architecture charter](docs/CHARTER.md) for binding definitions.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for individually tracked phase deliverables and mandatory review gates.

## Project status

**Architecture and design.** Specialist design reviews and the remediation plan are owner-approved; architecture remediation and qualification are in progress. The repository holds delivery checks and an empty package skeleton; there is no usable product yet. Progress is tracked in the [roadmap](ROADMAP.md).

## Review gates

Every significant phase requires independent architecture, AI, software, platform, security, privacy, compliance, licensing, reliability, documentation and test reviews. Findings and evidence must be recorded before acceptance. See [Engineering assurance](docs/ASSURANCE.md) and [Testing standards](docs/TESTING.md).

## Documentation

| Document | Contents |
| --- | --- |
| [Architecture charter](docs/CHARTER.md) | Foundational principles and requirements |
| [Architecture](docs/ARCHITECTURE.md) | Components, boundaries and operating modes |
| [Engineering agents](docs/AGENTS.md) | Roles, profiles and advisory council |
| [Orchestration](docs/ORCHESTRATION.md) | Routing, execution and escalation |
| [Shared engineering knowledge](docs/KNOWLEDGE.md) | Memory, indexing, provenance and isolation |
| [Agent configuration](docs/CONFIGURATION.md) | Instructions, schemas and precedence |
| [Infrastructure](docs/INFRASTRUCTURE.md) | Multi-cloud deployment and recovery |
| [Security architecture](docs/SECURITY_ARCHITECTURE.md) | Identity, communication and threat controls |
| [Compliance](docs/COMPLIANCE.md) | Control mapping and evidence |
| [Collaboration](docs/COLLABORATION.md) | Human and agent communication, plugin contracts |
| [Dashboard](docs/DASHBOARD.md) | Unified engineering experience |
| [Technologies](docs/TECHNOLOGIES.md) | Selection criteria and licensing |
| [Engineering assurance](docs/ASSURANCE.md) | Independent reviews and acceptance |
| [Observability](docs/OBSERVABILITY.md) | Telemetry, cost and evaluation |
| [Documentation standards](DOCUMENTATION_STANDARDS.md) | GGCLTMGT documentation requirements |
| [Architecture decisions](docs/adr/README.md) | Accepted decisions and open validations |
| [Model governance](docs/MODEL_GOVERNANCE.md) | Model defaults, restrictions and policy |
| [Organizational scalability](docs/ORGANIZATION.md) | Knowledge ownership and in-place growth |
| [Testing](docs/TESTING.md) | Mandatory automated test suites |
| [Requirements traceability](docs/TRACEABILITY.md) | Approved requirements, design references and verification |
| [Technical writing review](docs/reviews/2026-12-20-technical-writing.md) | Findings, corrections and remaining acceptance work |
| [Architecture contracts](docs/ARCHITECTURE_CONTRACTS.md) | Proposed implementation boundaries and trust contracts |
| [Principal architecture review](docs/reviews/2026-12-20-principal-architecture.md) | Findings and required verification |
| [Threat model](docs/THREAT_MODEL.md) | STRIDE and AI threat analysis |
| [Security risk register](docs/SECURITY_RISK_REGISTER.md) | Risk treatments and verification |
| [AI threat defense](docs/AI_THREAT_DEFENSE.md) | Prevention, detection, containment and recovery architecture |
| [Security engineering review](docs/reviews/2026-12-20-security-engineering.md) | Security design findings |
| [Privacy and data protection](docs/PRIVACY_DATA_PROTECTION.md) | Ownership, data processing, residency and lifecycle |
| [Privacy engineering review](docs/reviews/2026-12-20-privacy-data-protection.md) | Privacy findings and verification requirements |
| [Secure CI/CD](docs/SECURE_CICD.md) | Secret and sensitive-information leakage prevention |
| [PCI DSS architecture](docs/PCI_DSS.md) | Payment-data boundaries and control alignment |
| [PCI DSS design review](docs/reviews/2026-12-20-pci-dss.md) | Scope findings and verification |
| [Environment and branch governance](docs/ENVIRONMENT_BRANCH_GOVERNANCE.md) | Configurable development and production-grade policies |
| [Project scope and delivery review](docs/reviews/2026-12-20-project-scope.md) | Assessment and proposed delivery priorities |
| [Delivery scope governance](docs/DELIVERY_SCOPE.md) | Basic package, reuse and scope challenge |
| [SOC 2 readiness](docs/SOC2.md) | Control alignment and reusable evidence |
| [SOC 2 design review](docs/reviews/2026-12-20-soc2.md) | Readiness findings and scope |
| [ISO/IEC 27001 readiness](docs/ISO27001.md) | ISMS, risk treatment and Statement of Applicability |
| [ISO design review](docs/reviews/2026-12-20-iso27001.md) | Readiness findings |
| [AI engineering qualification](docs/AI_ENGINEERING.md) | Model selection, evaluation and execution assurance |
| [Senior AI engineering review](docs/reviews/2026-12-20-senior-ai-engineering.md) | Findings and qualification plan |
| [Consolidated findings](docs/FINDINGS_REGISTER.md) | Review findings and closure tracking |
| [Design system](docs/UI_DESIGN_SYSTEM.md) | Accessible UI and evaluation |
| [License governance](docs/LICENSE_GOVERNANCE.md) | Dependency and asset licensing |
| [Software engineering standards](docs/SOFTWARE_ENGINEERING.md) | Module boundaries, correctness and quality |
| [Senior software engineering review](docs/reviews/2026-12-20-senior-software-engineering.md) | Findings and verification |
| [Platform engineering standards](docs/PLATFORM_ENGINEERING.md) | Secure delivery and operational readiness |
| [DevOps and platform review](docs/reviews/2026-12-20-senior-devops-platform-engineering.md) | Findings and verification |
| [Architecture remediation](docs/REMEDIATION_PROCESS.md) | Reconciliation and acceptance |
| [Open-source licensing review](docs/reviews/2026-12-20-open-source-licensing.md) | Licensing qualification and release gates |
| [Performance and reliability review](docs/reviews/2026-12-20-performance-reliability-scalability.md) | Measured capacity, resilience and scalability |
| [Testing architecture review](docs/reviews/2026-12-20-testing-architecture.md) | Verification and regression architecture |
| [Remediation plan](docs/REMEDIATION_PLAN.md) | Shared treatments and evidence |
| [Architecture reconciliation and owner decision packet](docs/reviews/2026-12-20-architecture-reconciliation.md) | Owner-approved design direction; independent acceptance pending |
| [Unified control register](docs/CONTROL_REGISTER.md) | Pre-ADR security and compliance planning |
| [PCI implementation matrix](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md) | Individual requirement planning |
| [SOC 2 implementation matrix](docs/SOC2_IMPLEMENTATION_MATRIX.md) | Criterion planning |
| [ISO 27001 implementation matrix](docs/ISO27001_IMPLEMENTATION_MATRIX.md) | Clause and Annex A planning; draft SoA |
| [OCI Solo reference profile](docs/OCI_SOLO_PROFILE.md) | Optional free-tier development and integration environment |
| [Repository onboarding](docs/REPOSITORY_ONBOARDING.md) | Multi-repository and monorepo project foundation |
| [Modernization and migration](docs/MODERNIZATION_MIGRATION.md) | Future migration capabilities and staged delivery |
| [Shared control implementation design](docs/CONTROL_IMPLEMENTATION_DESIGN.md) | Proposed project control contracts and verification intents |
| [RM-08 remediation record](docs/reviews/2026-12-20-rm08-control-design.md) | Control designs and outstanding normative mapping |
| [Technology-aware security](docs/TECHNOLOGY_AWARE_SECURITY.md) | Proposed scanner architecture, SEC requirements and backlog |
| [Shared rules engine](docs/RULES_ENGINE.md) | Reusable cross-domain decisions and pluggable compliance profiles |
| [Roadmap](ROADMAP.md) | Phased delivery |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Human and AI-generated contributions meet the same standards.

## License

Apache License 2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

Copyright © 2026 GGCLTMGT.
