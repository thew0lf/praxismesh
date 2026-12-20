# DevOps and Platform Engineering Standards

| Document control | Value |
| --- | --- |
| Identifier | PM-36 |
| Revision | 0.4 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Owner-approved design; qualification and independent verification pending |

## Purpose

Deliver a reproducible, secure and operable basic package. Preserve approved portability, resilience, security, privacy, licensing and compliance requirements. Use existing platform technologies where adequate; do not create a replacement CI/CD engine, IaC platform or observability product.

## Solo cloud qualification

The owner-directed [OCI Always Free profile](OCI_SOLO_PROFILE.md) is the initial optional cloud development/integration reference. Measure minimum resources, validate cost protection and local fallback, and apply all applicable controls before affected ADR approval.

## Minimum governed deployment

Evaluate a local-first control plane, durable state, isolated execution and one approved local inference backend. Select the smallest service graph satisfying all applicable controls. Separate untrusted execution from control-plane trust and credentials; containerization and worktrees do not by themselves establish a sufficient sandbox. Require scoped identities, controlled egress, resource limits, health checks and task cleanup. Retain logical interfaces for scale-out without requiring Kubernetes, distributed queues, HA or a complete telemetry stack for Solo.

Compose, OpenTofu, Ansible and existing secret/identity services are candidates; qualify exact versions, licenses and operating footprint before adoption. Support one reproducible local profile and evaluate one reference hosting profile first. Preserve the approved target-provider contracts and expand only after conformance testing. No guarantee of free hosting or unverified provider parity.

## Infrastructure and release integrity

Version infrastructure, configuration, policy and deployment artifacts. Protect sensitive IaC state, plans and credentials; use scoped workload identities, least privilege and separate production authorization. Verify provider-native repository protection, branch/ref policy, DLP, independent review, dependency pinning, SBOM, license policy and artifact signing/provenance before enabling executable release workflows. Prefer immutable artifact promotion and verify digest and provenance at the deployment boundary. Never expose production secrets to untrusted changes or fork jobs. Document verified equivalent controls where a provider lacks a feature; do not weaken mandatory safeguards.

Use versioned deployment manifests, health and preflight checks, compatible migration contracts, verified backups, and explicit rollback or forward recovery procedures. Prevent unexpected automatic production deployment; the basic package ends with approved protected publication, not autonomous production changes.

## Enterprise service integration

Use existing enterprise services, including Entra ID, where suitable. Qualify project-side integration, scoped identity, authorization, resilience, audit evidence and revocation. Project infrastructure standards apply to PraxisMesh-managed resources, not administration of the enterprise provider. Document shared dependencies and responsibilities.

## Operational readiness

Provide essential health, redacted logs, security signals, scoped audit records, resource and cost visibility, alert delivery and safe failure behavior. Distinguish optional advanced observability infrastructure from mandatory operational and security evidence. Reuse existing monitoring and security tooling; determine alert routing and control owners before deployment.

Establish vulnerability and dependency remediation, credential rotation/revocation, exposure and incident handling, and protected evidence. Define maintenance cadence and measurable acceptance from actual scope and applicable control requirements. Test failure and recovery, including loss of policy state, database, inference backend and external integration.

Use the PM-19 consistency contract and PM-09 recovery objectives as design targets. Protect backups and keys independently; restore compatible database, Git, artifact, task and audit state. Reconcile deleted information and revoked access, verify index reconstruction, and measure complete usable RPO/RTO. Determine retention and recovery schedules from actual legal, contractual and risk obligations, not a universal duration.

## Acceptance criteria

- [x] Owner approval of platform engineering design (2026-12-20).

- [ ] Approve minimum service graph, trust boundaries and measured operating envelope.
- [ ] Demonstrate repeatable local installation and approved reference hosting.
- [ ] Verify secure repository configuration, release gates, identity, DLP and supply-chain controls.
- [ ] Verify runner isolation, environment separation, failure handling and cleanup.
- [ ] Verify upgrades, recovery, backup restore, monitoring and incident exercises.
- [ ] Record operational responsibilities, runbooks, costs, compatibility and independent verification.

## Related documentation

- [Infrastructure](INFRASTRUCTURE.md)
- [Architecture contracts](ARCHITECTURE_CONTRACTS.md)
- [Secure CI/CD](SECURE_CICD.md)
- [Environment governance](ENVIRONMENT_BRANCH_GOVERNANCE.md)
- [Observability](OBSERVABILITY.md)
- [Remediation](REMEDIATION_PROCESS.md)
- [Platform review](reviews/2026-12-20-senior-devops-platform-engineering.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Proposed minimum deployment, secure delivery and operational readiness refinements |
| 0.2 | 2026-12-20 | Recorded owner approval |
| 0.3 | 2026-12-20 | Linked optional OCI reference profile |
| 0.4 | 2026-12-20 | Clarified platform operational responsibility and service reuse |
