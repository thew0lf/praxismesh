# Environment and Branch Governance by Design

| Document control | Value |
| --- | --- |
| Identifier | PM-26 |
| Revision | 0.2 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Owner-approved architecture; policy implementation and verification pending |

## Purpose and scope

Support configurable development and production-grade engineering workflows across Solo, Team and Enterprise, all supported source-control hosts and deployment targets. Separate source-control classification from actual runtime environment classification. A branch name or tag alone does not establish environment isolation or authorize a deployment.

## Branch and ref policy

| Example classification | Required behavior |
| --- | --- |
| Feature or development | Approved fixtures, isolated development resources, baseline security and publication checks |
| Integration or QA | Controlled test data, automated integration and regression tests |
| UAT | Approved representative test data and acceptance evidence |
| Release candidate | Protected review, release qualification and artifact provenance |
| Production-grade | Strict merge and release controls, independent review and protected deployment authorization |
| Hotfix | Expedited authorized workflow with mandatory security, approval and rollback controls intact |

These names are examples, not required branch names. Support trunk-based development, GitFlow, release branches, tags and approved alternative workflows. Classify exact refs and patterns, default branches, protected release tags, forks, temporary environments and artifact sources. An organization may classify its main branch as development-grade while a protected signed release tag identifies a production-grade artifact. Unknown or ambiguous refs must not authorize production deployment.

## Configurable policy contract

Version and validate policies by organization, client, project and repository. Resolve allowed ref types/patterns, source and target classifications, permitted merge strategies, required reviews and checks, authorized actors, permitted data classes and fixture types, target environment, model routes, runner identity, artifact attestations, approval rules and exception expiry. A lower-level rule may strengthen but not weaken mandatory requirements. Resolve conflicting policies conservatively. Restrict policy changes to authorized maintainers and require independent review of changes that affect production protection. Record policy revision with each decision. Apply the same rules to UI, CLI, agent, API and integration paths.

## Runtime separation and test data

Separate development, testing and production with enforced identity and access controls, appropriately isolated networks, data stores, secrets, service accounts, runners and deployment permissions. A development job must not inherit production credentials or direct production data access. Account for shared control planes and connected systems during compliance scoping.

Use synthetic fixtures by default. Allow authorized anonymized or otherwise approved representative nonproduction datasets only after classification, minimization, ownership and privacy review. Masked or pseudonymized data may remain regulated. Prohibit secrets, real payment card data and unauthorized client information in source control, regardless of branch. Any authorized real-data testing outside ordinary PraxisMesh workflows requires separately assessed and approved handling; no branch-level override can weaken PCI data exclusion or privacy requirements.

Keep test fixtures, test accounts, seed scripts and development-only configuration out of deployed production components when applicable. A production-grade source branch may retain approved synthetic test source and fixtures for repeatable CI. Distinguish source test assets from production packages, runtime accounts and data. Verify packaged artifacts and deployment state; do not remove necessary regression tests merely to promote code.

## Promotion and release governance

Build from an approved immutable revision. Record source commit, artifact digest, build provenance, test results, security checks and applicable change approval. Prefer promotion of the same qualified immutable artifact through environments rather than rebuilding unreviewed content for production. If a rebuild is necessary, require equivalent qualification and provenance. Protect release tags and deployment environments independently. Validate deployment configuration, migration, test-account exclusion and rollback/recovery readiness. Reject stale approval or changed artifact. Enforce separation of duties and independent review appropriate to risk and applicable compliance obligations; limited staffing requires documented procedural controls, not agent self-approval.

## Compliance alignment

Map these design controls to PCI DSS v4.0.1 Requirement 6.5, including 6.5.3 (environment separation), 6.5.4 (separate production and pre-production functions and accountability), 6.5.5 (restrictions on live PAN in pre-production) and 6.5.6 (removal of test data and test accounts before production). PraxisMesh's default real-account-data exclusion is stricter than the standard's limited CDE exception for pre-production live PAN. Apply applicable change management requirements, including 6.5.1 and 6.5.2. Subsequent SOC 2 and ISO/IEC 27001 reviews must map their relevant controls. Branch protection complements, but does not replace, actual environment segregation and assessment.

## Acceptance criteria

- [x] Owner approval of the architectural principle and design (2026-12-20).
- [ ] Implement and validate configurable branch/ref and deployment policy schemas.
- [ ] Test custom branch names, protected tags, trunk-based workflows, hotfixes and ambiguous refs.
- [ ] Demonstrate development/production identity, credential, network and data separation.
- [ ] Verify approved fixture handling, sensitive-data denial and production package/runtime exclusion of test data/accounts.
- [ ] Reject unauthorized merges, stale approvals, changed artifacts and unapproved deployments through UI, CLI, API and agents.
- [ ] Verify immutable artifact promotion, evidence traceability and rollback.
- [ ] Confirm provider-native enforcement capabilities and document gaps before claiming support.

## Related documentation

- [Secure CI/CD](SECURE_CICD.md)
- [PCI DSS architecture](PCI_DSS.md)
- [Privacy architecture](PRIVACY_DATA_PROTECTION.md)
- [Testing](TESTING.md)
- [PCI SSC document library](https://www.pcisecuritystandards.org/document_library/)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Proposed configurable development and production-grade branch and environment governance |
| 0.2 | 2026-12-20 | Recorded owner approval; retained implementation and verification criteria |
