# OCI Always Free — Solo Reference Profile

| Document control | Value |
| --- | --- |
| Identifier | PM-38 |
| Revision | 0.2 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Owner-directed reference environment; topology and qualification pending |

## Purpose and scope

Prefer OCI Always Free as the optional zero-cost cloud development and integration environment for PraxisMesh Solo. Retain fully local operation and cloud portability. Local inference remains independent of cloud-hosted durable knowledge. No free-tier availability, eligibility or cost guarantee. Do not use this development profile for unapproved client, regulated, or production workloads. Qualify such workloads separately with appropriate commitments and applicable controls.

## Planning envelope

The owner-supplied OCI resource summary dated 2026-12-20 provides the planning inputs below. Oracle's official Always Free resource page was rechecked on 2026-12-20: A1 1,500 OCPU-hours and 9,000 GB-hours monthly (2 OCPUs/12 GB aggregate for free tenancies), two E2.1.Micro instances, 200 GB boot/block storage and five volume backups are confirmed as published allowances; actual tenancy capacity is not established. Verify current official documentation, actual tenancy quotas, account type, home-region capacity, supported shapes and charges before provisioning. Introductory trial credits are not Always Free capacity.

| Resource | Planning allowance from supplied summary | Proposed use |
| --- | --- | --- |
| Ampere A1 Flex | 2 OCPUs, 12 GB RAM aggregate | One Arm64 modular-core and durable knowledge development host, subject to measured qualification |
| E2.1.Micro | Two AMD64 VMs, 1 GB RAM each | Optional lightweight compatibility and integration tests; not assumed adequate for isolated engineering tasks |
| Boot and block volumes | 200 GB combined | OS, persistent state and test artifacts; leave recovery and growth headroom |
| Volume backups | Five | Optional qualified recovery points |
| Object Storage | 20 GB combined for eligible free-only account | Encrypted selected artifacts and backups, within verified limits |
| Vault | 150 secrets in supplied summary | Optional secrets integration, subject to actual free eligibility |
| Network | Two VCNs for eligible free-only account; 10 TB monthly outbound transfer | Private development networking and approved egress; traffic allowance is not storage |
| Bastion, logging, monitoring | Subject to verified quotas and eligibility | Restricted administration, security and operational evidence |

Start with one Arm instance and provision additional hosts only for justified validation. Do not preselect a dedicated model inference service, Kubernetes, distributed orchestration, or multiple databases. Qualify PostgreSQL/pgvector as the intended portable knowledge baseline; do not substitute proprietary Oracle database features solely because they are free. Apply resource limits, local/remote execution trust boundaries and measured storage/memory requirements. The supplied older 4 OCPU/24 GB A1 figures must not be assumed available.

## Security, compliance and cost protection

Apply PM-39 and all framework-specific matrices before affected ADR approval. Treat the cloud profile as a separate deployment scope with documented identity, private networking, runner isolation, encryption, controlled egress, protected backups, audit and provider responsibilities. Use only authorized synthetic test data. No mandatory controls are waived for free-tier constraints.

Use OpenTofu/provider-compatible IaC after exact-version qualification. Pin images and dependencies; verify ARM64 and AMD64 builds. Document tenancy-specific quotas and approved free resource identifiers. Prevent deployment of unapproved paid shapes and services; budgets and alerts are not hard spending limits. Never automatically upgrade an account to paid or provision chargeable resources without owner authorization. If capacity is unavailable, pause or use local deployment instead.

Free compute may be reclaimed or unavailable. Maintain independent encrypted backups and tested portable restoration. Do not generate artificial workloads to evade idle policies. Record actual cost, resource use, quotas and operational evidence. Confirm authoritative terms and service-specific limits at each deployment.

## Acceptance criteria

- [ ] Verify current tenancy eligibility, free quotas and regional capacity against authoritative OCI sources.
- [ ] Measure the minimum topology within the verified resource envelope; qualify ARM64/AMD64 where used.
- [ ] Verify secure provisioning, teardown, isolation, secret handling, backups and restoration.
- [ ] Verify paid-resource denial and alerting; document residual billing risk.
- [ ] Demonstrate local fallback and portable state restoration.
- [ ] Obtain control mapping, technology ADR and independent verification before accepted deployment.

## References

- [Oracle Cloud Free Tier](https://www.oracle.com/cloud/free/)
- [Always Free resources](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm)
- [OCI pricing](https://www.oracle.com/cloud/price-list/)
- [Infrastructure architecture](INFRASTRUCTURE.md)
- [Unified controls](CONTROL_REGISTER.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Incorporated owner direction and supplied OCI resource planning summary |
| 0.2 | 2026-12-20 | Confirmed published core compute and block-storage allowances |
