# Multi-Cloud Infrastructure and Recovery

| Document control | Value |
| --- | --- |
| Identifier | PM-09 |
| Revision | 0.7 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Define portable deployment targets, operational profiles, private connectivity and recovery objectives. Costs and recovery times are estimates or targets until measured.

## Deployment targets

| Target | Intent |
| --- | --- |
| Oracle Cloud Infrastructure (OCI) | Preferred initial low-cost knowledge hosting candidate |
| Amazon Web Services (AWS) | Interchangeable deployment and optional backup storage |
| Google Cloud (GCP) | Interchangeable deployment |
| Microsoft Azure | Interchangeable deployment |
| Local / on-premises | Fully self-hosted independent deployment |

Use OpenTofu provider modules with a shared input/output contract, Ansible for configuration and Compose for the minimal deployment. Validate ARM64 and AMD64. Provider changes must not require application code changes. OCI free-tier entitlement, capacity, service scope and pricing must be verified for the selected account and region; zero cost is not guaranteed.

Private connectivity candidates are NetBird and Headscale; Tailscale is an optional integration. Separate durable state from inference and runner compute.

## Solo OCI reference environment

Use the optional [OCI Always Free profile](OCI_SOLO_PROFILE.md) as the preferred cloud development and integration target for Solo. Local remains fully supported; verify tenancy quotas, costs, capacity, recovery and applicable control design before affected ADRs. No automatic paid upgrade or unapproved production use.

## Initial delivery qualification

[PM-36](PLATFORM_ENGINEERING.md) proposes a minimal governed local-first profile and one reference hosting profile, with all provider targets preserved. Treat deployment technologies as evaluation candidates. Verify installation, operational security and the complete recovery contract before acceptance.

## Project-scoped operational objectives

Recovery, monitoring, backup, cost and performance objectives apply to PraxisMesh-managed state and project-specific resources. Reuse qualified enterprise backup, identity and monitoring services where available. Verify project recoverability and integration behavior during dependency outages; distinguish external availability commitments from project objectives. No guarantee or administration of provider-wide services.

## Performance and reliability qualification

Apply the owner-approved [PM-REV-014](reviews/2026-12-20-performance-reliability-scalability.md) to the minimal local and optional OCI Solo reference profiles. Measure resource footprint, bound concurrency and qualify recovery and dependency failure behavior. Scale only for demonstrated capacity or isolation needs. Existing RPO and RTO are design targets, not verified outcomes. Respect the project responsibility boundary.

## Recovery objectives

| Objective | Design target |
| --- | --- |
| Recovery point objective (RPO) | 15 minutes |
| Recovery time objective (RTO) | 2 hours |
| Daily recovery points | 30 days |
| Monthly recovery points | 12 months |
| Restore exercises | Monthly |

Use pgBackRest, PostgreSQL write-ahead log archiving, encrypted Restic backups, Git remotes and independent local/off-site copies. Actual recovery capability must be tested. Retention may be adjusted to satisfy applicable legal and client requirements.

Proposed for the first version, unreviewed: [ADR 0019](adr/0019-operational-security-backup-recovery.md) keeps these targets as design targets and proposes 15-minute encrypted restic snapshots of one consistent manifest, an owner-held external copy (OD-14) and automated monthly restore verification, without pgBackRest until measurement requires it. It states that the 15-minute recovery point holds only while the host disk survives, and replaces the 12-month monthly recovery points for the first version with the retention period chosen under OD-10, so that deleted content does not persist for a year. The targets above are unchanged until that decision is approved.

## Cost model

Estimate compute, storage, data transfer, backups, IP/networking, identity and inference separately. Solo should minimize operational overhead; Team and Enterprise enable additional capacity and services when necessary.

## Security and compliance considerations

Use private services, scoped identities, encrypted storage and backups, separate key protection and authenticated gateways. Confirm cloud service and region scope for applicable compliance controls.

## Acceptance criteria

- [ ] Demonstrate a reproducible local deployment and test each provider module.
- [ ] Verify ARM64/AMD64 images and provider contract compatibility.
- [ ] Restore independently encrypted backups across providers; measure RPO and RTO.
- [ ] Record region-specific costs, drift and rollback results.

## Related documentation

- [Architecture](ARCHITECTURE.md)
- [Compliance](COMPLIANCE.md)
- [Observability](OBSERVABILITY.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
| 0.3 | 2026-12-20 | Linked proposed platform engineering standards |
| 0.4 | 2026-12-20 | Added OCI Solo reference profile and free-tier qualification |
| 0.5 | 2026-12-20 | Scoped operational objectives to PraxisMesh resources |
| 0.6 | 2026-12-20 | Recorded approved project-scoped reliability and capacity treatments |
| 0.7 | 2026-12-25 | Linked the proposed RM-09 recovery design (ADR 0019); targets unchanged |
