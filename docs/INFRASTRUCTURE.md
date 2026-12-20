# Multi-cloud Infrastructure and Recovery

**GGCLTMGT · Revision 0.1 · 2026-12-20 · Architecture baseline; implementation pending**

OCI preferred initial low-cost knowledge host, AWS, GCP, Azure and local/on-premises are interchangeable targets. OpenTofu provider modules share an input/output contract; Ansible and Compose configure services. OCI free capacity and costs are not guaranteed. Verify ARM64 and AMD64. No mandatory cloud.

Private networking via NetBird/Headscale candidates or optional Tailscale. Authenticated gateway; no public database. Separate persistent knowledge and inference.

Recovery baseline: pgBackRest, WAL archiving, encrypted Restic backups, independent copies in local and cloud object storage, Git remotes; keys protected separately. Target RPO 15 minutes, RTO 2 hours, 30 daily and 12 monthly recovery points, monthly restore exercises. Targets pending actual tests. Retention respects client obligations.

Acceptance: local deploy, provider contracts, cross-provider restoration, drift/rollback tests and measured recovery. Cost estimates include storage, networking, backup and inference.
