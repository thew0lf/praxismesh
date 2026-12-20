# Repository and Codebase Onboarding Architecture

| Document control | Value |
| --- | --- |
| Identifier | PM-43 |
| Revision | 0.2 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Owner-agreed foundational direction; contracts, implementation and verification pending |

## Scope

A project is a logical engineering boundary, not a repository. All modes, including the basic Solo package, must support multiple existing repositories and multiple components within a monorepo. Repositories can contain applications, APIs, microservices, infrastructure, databases, automation, shared libraries and documentation. Support local checkouts and authorized remote Git URLs with one qualified provider adapter initially. Preserve provider-independent identifiers and extension contracts for mixed Git providers; do not require all provider adapters in the first milestone.

## Proposed contracts

- Stable tenant, project, repository and component identities; repository membership and cross-project reuse are explicitly authorized, not inferred from a URL. Maintain repository origin, checkout location, default ref, component roots, language/toolchain, role, relationships and policy revision. Do not put credentials in URLs or metadata.
- Establish explicit project membership, repository grants, permitted operations and model/data policies. Shared project knowledge may be retrieved only within the intersection of actor, repository, project, tenant and destination authorization. No automatic cross-repository visibility.
- Register existing local Git working copies without modifying or overwriting user changes; alternatively create an authorized checkout. Inspect uncommitted state, nested repositories, submodules, symlinks and path boundaries. Record source revisions and use separate workspaces for managed changes. A Git worktree is not a security boundary.
- Discover languages, manifests, documented contracts, tests, CI/CD, branch policies and existing instructions. Treat repository content as untrusted data; never grant permissions or execute scripts merely because a repository says to. Validate findings and approve onboarding scope before indexing or execution. Do not ingest secrets, private data or ignored content by default.
- Track explicit and discovered relationships between components and repositories, including service/API contracts, libraries, schemas and infrastructure dependencies. Record provenance and revision; manually declared relationships suffice initially. No requirement for a separate dependency-graph service.
- Plan cross-repository tasks against pinned revisions; record individual changes, dependencies, tests, approvals and publication results. Each repository retains its own permissions, release policy and versioning. No atomicity claim across independent Git providers; reconcile partial failures and require authorized compensation or follow-up. Never silently push, merge, deploy or roll back external changes.
- Reuse Git and existing provider tooling. Use scoped credentials and protected publication, enforce PM-25/PM-26 and PM-39; support provider-specific features only after qualification. Existing enterprise identity and infrastructure remain outside general administration scope.

## Delivery plan

| Milestone | Target | Acceptance |
| --- | --- | --- |
| ONB-01 | Architecture remediation; before affected ADRs | Approved project/repository/component model, authorization, checkout, revision, provenance and publication contracts; map applicable controls and test IDs |
| ONB-02 | Phase 1–2; basic package | Register two or more authorized repositories and a monorepo fixture; discover components and retrieve scoped knowledge; demonstrate unauthorized access denied and dirty local checkout preserved |
| ONB-03 | Phase 3–5; basic package | Demonstrate one coordinated software/infrastructure task across two repositories, explicit dependency and contract tests, independent review, separate approvals and protected publication; simulate partial failure |
| ONB-04 | Later incremental extension | Additional provider adapters, richer dependency discovery and cross-repository coordination only when justified; qualify each provider and security boundary |

## Acceptance criteria

- [ ] Approve ONB-01 contracts and control mappings before affected ADR approval.
- [ ] Verify ONB-02–03 with actual multi-repository, monorepo, denied-access, dirty-checkout and partial-publication fixtures.
- [ ] Qualify additional providers individually before enabling ONB-04.

## Related documents

[Architecture contracts](ARCHITECTURE_CONTRACTS.md), [Delivery scope](DELIVERY_SCOPE.md), [Environment governance](ENVIRONMENT_BRANCH_GOVERNANCE.md), [Secure CI/CD](SECURE_CICD.md), [Control register](CONTROL_REGISTER.md), [Modernization](MODERNIZATION_MIGRATION.md), [Remediation plan](REMEDIATION_PLAN.md).

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial planning specification |
| 0.2 | 2026-12-20 | Clarified acceptance obligations and completed document history |
