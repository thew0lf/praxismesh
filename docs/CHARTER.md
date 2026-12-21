# Architecture Charter

| Document control | Value |
| --- | --- |
| Identifier | PM-01 |
| Revision | 0.12 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Define the binding architectural principles for the GGCLTMGT PraxisMesh project. The platform is intended for independent software, DevOps and platform engineers, teams and enterprises.

## Mission

Deliver correct, verified engineering outcomes using local engineering agents, optional technical consultants, persistent knowledge and human collaboration. The engineer retains decision authority. Software engineering and DevOps/platform engineering are equal disciplines.

## Principles

| Principle | Requirement |
| --- | --- |
| Best Tool for the Job | Select technology through documented evaluation of suitability, security, reliability, licensing, maintainability, interoperability, performance and cost. |
| Open Source by Design | The self-hosted core must operate without required proprietary services or paid model subscriptions. |
| Modern UI and UX by Design | Establish a cohesive accessible design system independently of component libraries; evaluate technologies before adoption. |
| Open-Source Licensing by Design | Verify direct and transitive licenses, assets, distribution obligations, SPDX inventory and SBOM; enforce approved license policy in CI/CD. |
| Compliance by Design | Map applicable PCI DSS, SOC 2 and ISO/IEC 27001 requirements to implemented controls and evidence. |
| Extensibility and Interoperability by Design | Provide versioned contracts and replaceable adapters. |
| Cloud, Model and Language Agnosticism | Permit provider, model and component-language changes without redesigning unrelated services. |
| Configurable Intelligence by Design | Support validated role defaults, authorized overrides and enforceable model restrictions. |
| Security and Privacy by Design | Use zero trust, least privilege, data minimization and explicit sharing. Enforce purpose-limited processing, separate personal and organization-managed ownership, regional restrictions, approved provider terms and verified data lifecycle controls by default. |
| AI-Assisted Adversarial Threat Prevention by Design | Require layered prevention, detection, containment and recovery against AI-specific and AI-assisted attacks; deterministic authorization remains authoritative in every operating mode. |
| Secure CI/CD and Repository Data Loss Prevention by Design | Prevent unauthorized publication of secrets and sensitive information through layered workspace, commit, push, repository and pipeline controls, including AI-generated changes. |
| Environment and Branch Governance by Design | Configure source-ref and runtime classifications independently, enforce approved test-data handling and environment isolation, and require protected, attributable production promotion. |
| Secure Communication by Design | Protect human-to-human, human-to-agent and agent-to-agent exchanges. |
| Collaboration and Unified Engineering Experience | Provide native dashboard, CLI and API access with optional external integrations. |
| Human-in-the-Loop | Automate within approved scope; require human decisions for major designs and protected actions. |
| Resilience by Design | Recover durable state and reproduce infrastructure using tested procedures. |
| Independent Knowledge Ownership | Keep personal, client, project, team and organization knowledge separately authorized. |
| Multi-Tenancy and Organizational Scalability | Support multiple organizations, teams, projects and many-to-many memberships. |
| Progressive Delivery by Design | Deliver a minimal governed package first; reuse proven components, challenge scope creep and require explicit approval of material expansion. Integrate rather than replace established communication and engineering tools. |
| Simplicity and Evolutionary Scalability by Design | Use one codebase; permit in-place growth from Solo to Team to Enterprise with complexity introduced only as needed. |

## Requirement language

**Must** identifies a binding requirement. **Should** identifies a preferred approach subject to a documented exception. **May** identifies an optional capability. Candidate technologies are not claims of implementation, superiority or verified compatibility. Changes to accepted direction require an architecture decision record (ADR).

## Security and compliance standards by default

Regardless of whether an individual engineer, small business or enterprise is formally subject to PCI DSS, SOC 2 or ISO/IEC 27001, PraxisMesh shall adopt relevant controls from these frameworks as mandatory baseline engineering and operational standards. Given the increasing sophistication of AI-assisted cyberattacks, security, privacy, resilience, accountability and secure development are foundational requirements rather than optional considerations. Absence of a formal compliance obligation shall not justify weakening these controls or engineering standards. Assess every framework requirement for formal applicability and separately for relevance to the security baseline. Document the rationale, risk and verification for each determination. Apply controls proportionately to risk and operating scope; use simpler equivalent implementations and reuse existing evidence, not weaker safeguards. Formal certification, attestation and assessments remain dependent on organizational scope and applicable obligations. Do not claim compliance from control adoption alone.

## Shared rules and extensible compliance

Use a reusable deterministic [rules and decision engine](RULES_ENGINE.md) across engineering, operations, AI, security, compliance and other appropriate domains. Domain services retain enforcement and execution responsibility. Compose versioned jurisdiction and sector packs as needed; do not hardcode a country catalog or weaken the mandatory international baseline. EU and France are initial candidates; other regions are demand-driven. No applicable legal obligation may be disabled by configuration.

## Project responsibility boundary

PraxisMesh shall manage, secure, monitor and verify its own components, project-specific resources, data, engineering workflows and integration boundaries. Leverage existing enterprise services wherever appropriate without duplicating their capabilities or assuming responsibility for their broader administration, availability or compliance. Assess external dependencies for their impact on PraxisMesh security, reliability, privacy and applicable control requirements. Document shared responsibilities, integration configuration, evidence and dependency failure handling. This boundary applies to all operating modes and reviews; it does not waive project-side controls or obligations.

For example, integrate with Microsoft Entra ID, Git hosting, enterprise SIEM, backup services and collaboration platforms without becoming their administrator or replacement. Explicitly authorized engineering tasks against external systems remain governed by project scope, least privilege and human authorization; this is not blanket permission to manage enterprise infrastructure.

## Architecture decision prerequisite

Before final approval of affected ADRs, reconcile individual applicable security, privacy and compliance requirements against authoritative sources; map them to specific control designs, accountable owners, test IDs and planned evidence. Evaluate alternatives against those controls. Draft ADRs and bounded evaluations may precede final selection; unresolved mandatory requirements block approval. Finalize implementation tasks after selection. No applicable control may be deferred for cost, schedule or operating mode.

See [PM-39](CONTROL_REGISTER.md).

## Security and compliance considerations

Core security controls are mandatory across all operating modes. Compliance alignment is not certification; scope and evidence require separate assessment.

## Acceptance criteria

- [ ] Trace every principle to a design document and roadmap deliverable.
- [ ] Demonstrate self-hosted operation without commercial dependencies.
- [ ] Record accepted exceptions and superseding ADRs.

## Related documentation

- [Architecture](ARCHITECTURE.md)
- [Compliance](COMPLIANCE.md)
- [Privacy and data protection](PRIVACY_DATA_PROTECTION.md)
- [Assurance](ASSURANCE.md)
- [Requirements traceability](TRACEABILITY.md)
- [Delivery and scope governance](DELIVERY_SCOPE.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
| 0.3 | 2026-12-20 | Recorded owner approval of AI-assisted adversarial threat prevention |
| 0.4 | 2026-12-20 | Incorporated owner-approved privacy and data protection refinements |
| 0.5 | 2026-12-20 | Adopted owner-approved repository and CI/CD protection |
| 0.6 | 2026-12-20 | Adopted owner-approved environment and branch governance |
| 0.7 | 2026-12-20 | Adopted approved progressive delivery, reuse-before-build and scope challenge |
| 0.8 | 2026-12-20 | Incorporated approved UI and licensing directive |
| 0.9 | 2026-12-20 | Required control planning before affected ADR approval |
| 0.10 | 2026-12-20 | Recorded owner-approved mandatory risk-based security baseline |
| 0.11 | 2026-12-20 | Recorded owner-approved project responsibility boundary |
| 0.12 | 2026-12-20 | Recorded shared rules engine and demand-driven compliance profiles |
