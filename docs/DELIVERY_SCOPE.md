# Progressive Delivery and Scope Governance

| Document control | Value |
| --- | --- |
| Identifier | PM-27 |
| Revision | 0.8 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Owner-approved delivery policy |

## Purpose

Deliver a useful basic package before expanding into the full architectural vision. Retain the approved security, privacy, compliance and evolutionary scalability requirements. The basic package is the first delivery milestone of the same product, not a separate edition or a lower-security tier.

## Basic package boundary

| Capability | First delivery |
| --- | --- |
| Engineering interface | CLI and one approved coding-host integration |
| Knowledge | Persistent scoped project/personal knowledge, retrieval, provenance and approved publication |
| Execution | Bounded software and DevOps tasks, one evaluated local inference backend and optional approved external access |
| Assurance | Independent review, tests, evidence, human approval and protected publication |
| Source control | Git and one initial host adapter |
| Security | Applicable identity, isolation, model/data policy, AI threat defense, secrets and repository DLP |
| Environment governance | Configurable development and protected publication policies; no autonomous production deployment |
| Operations | Reproducible minimal installation, essential logs, backup and verified restoration |

Demonstrate a complete software task and infrastructure task, including knowledge reuse across sessions. Compare against direct use of the existing engineering host using repeatable evaluation criteria. Establish measured resource and setup targets before choosing mandatory dependencies. Keep the stable ownership and membership schema needed for later growth. A basic dashboard may be added after the core workflow works; the first package must not depend on it.

## Solo deployment target

Prefer optional [OCI Always Free](OCI_SOLO_PROFILE.md) for cloud development and integration while preserving local operation. Use one eligible host initially if measured capacity and mandatory safeguards permit. Do not make free resources or proprietary managed services mandatory.

## Multi-repository foundation and modernization

The basic package, including Solo, must support multiple existing Git repositories per project and multiple components in a monorepo, with repository-specific policy and authorized shared context. See [PM-43](REPOSITORY_ONBOARDING.md) and ONB-01–03. Local Git and one qualified provider adapter are the initial target; additional adapters and advanced discovery remain incremental. Preserve source/target identity, revision, requirements, tasks and evidence to enable future modernization [PM-44](MODERNIZATION_MIGRATION.md). Dedicated migration automation follows basic-package acceptance and is not required for initial release.

## Technology-aware security

Track [PM-47](TECHNOLOGY_AWARE_SECURITY.md) / PM-R27. Qualify required scanners for supported basic-package workflows, independently of AI availability. Reuse existing scanners and CI; no mandatory vendor, broad initial catalog or new scanning service. Additional adapters are incremental, but applicable controls cannot be deferred.

## Shared rules capability

Track [PM-48](RULES_ENGINE.md) / PM-R28. Qualify the smallest shared deterministic evaluator and required basic-package domain integrations; no separate mandatory rules service or jurisdiction catalog. Reuse current scheduler and domain enforcement boundaries. Jurisdiction packs follow demonstrated need and actual applicability. [PM-36 topology qualification](PLATFORM_ENGINEERING.md#rm-02-bounded-topology-qualification-plan) records candidate options and planned verification, not a selected implementation.

## Incremental extensions

Deliver expanded advisory councils, dashboard modules, team and enterprise collaboration, provider modules, integrations, distributed execution and advanced observability through measured demand and phase acceptance. Preserve the nine-phase roadmap and fourteen review gates. Apply all relevant safeguards as each capability is enabled; phase gates are scoped to actual deliverables. Do not defer required security or applicable compliance merely to shorten delivery.

## Non-negotiable security and compliance

Scope reduction applies to optional product features, not applicable security or compliance requirements. Determine applicability and map requirements to controls, owners and tests before affected implementation. Implement, verify and collect evidence for applicable controls as each capability is delivered; unresolved blocking gaps prevent release acceptance. A required control may be satisfied through a verified existing tool or documented operating procedure rather than custom software. A control is not inapplicable merely because the package is small. Record justified scope exclusions separately from deferred optional tooling. Formal examinations or certifications have their own scope, prerequisites and timing.

## Security standards across operating modes

The [charter](CHARTER.md) establishes relevant PCI DSS, SOC 2 and ISO/IEC 27001 safeguards as mandatory baseline engineering standards independent of formal assessment obligations. Solo may use simpler equivalent implementations and proportionate evidence; it is not a lower-security edition. Apply risk and scope justification, not certification status, when determining control relevance.

## Project responsibility boundary

Reuse authorized existing identity, source control, monitoring, backup and collaboration services. Manage only PraxisMesh-specific resources, data and integration configurations. No general enterprise infrastructure administration, duplicated enterprise services or organization-wide audit platform. Govern explicitly authorized engineering tasks separately from the platform's own operational responsibilities.

## Reuse before build

Use suitable existing open-source components and optional vendor integrations rather than recreating established capabilities. Compare adoption, adaptation and custom implementation with evidence of suitability, licensing, security, operational overhead and lifecycle cost. Build custom code only for genuine engineering differentiation or a documented unmet requirement.

PraxisMesh is not a replacement for Slack, Microsoft Teams, Git hosting, CI/CD engines, cloud providers, model training, GRC or SIEM products. Native collaboration is limited to engineering task context, decisions, evidence, approvals and related conversations; integrate external communication systems where useful. Keep external services optional for the self-hosted core.

## Scope challenge and change control

Human and AI contributors, including planning and review agents, must proactively challenge requests that expand the first package, duplicate existing tools, introduce unnecessary services or delay delivery. Present the concern respectfully, explain dependencies and trade-offs, and recommend a smaller solution, reuse or deferral. Do not silently expand scope or accept a proposal simply because it was suggested.

Before adding a capability, record:

- The specific engineer workflow and problem it solves.
- Whether it is necessary for the current milestone, mandatory for security/compliance, or an optional future extension.
- Existing products/components and why reuse or an adapter is insufficient.
- Incremental implementation, operational, maintenance and security cost, including likely delivery impact.
- Measurable acceptance criteria and a recommended disposition: accept, simplify, reuse, defer or reject.

Default to backlog or rejection for optional work without demonstrated current need. Obtain explicit owner approval before changing the milestone or adding mandatory infrastructure. Maintain a decision record for material changes. The engineer retains final decision authority. Do not treat scope challenge as permission to bypass required safety, policy or compliance controls.

## Acceptance criteria

- [ ] Approve a minimal governed Solo service graph and dependency set.
- [ ] Prove both software and DevOps workflows with durable knowledge, independent review and protected publication.
- [ ] Verify applicable controls, recovery and repeatable installation.
- [ ] Record evidence of reuse-before-build decisions and scope dispositions.
- [ ] Obtain authorized milestone acceptance before expanding the package.

## Related documentation

- [Charter](CHARTER.md)
- [Architecture contracts](ARCHITECTURE_CONTRACTS.md)
- [Scope review](reviews/2026-12-20-project-scope.md)
- [Roadmap](../ROADMAP.md)
- [ADR 0010](adr/0010-progressive-delivery.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Adopted basic-package-first delivery, reuse-before-build and proactive scope challenge |
| 0.2 | 2026-12-20 | Clarified mandatory compliance boundary for basic-package delivery |
| 0.3 | 2026-12-20 | Recorded Solo hosting preference without expanding basic package |
| 0.4 | 2026-12-20 | Preserved mandatory baseline without unnecessary administrative overhead |
| 0.5 | 2026-12-20 | Reinforced project-only operational scope |
| 0.6 | 2026-12-20 | Recorded foundational multi-repository scope and staged modernization |
| 0.7 | 2026-12-20 | Tracked technology-aware security and staged scanner coverage |
| 0.8 | 2026-12-20 | Linked minimal rules capability and bounded topology qualification |
