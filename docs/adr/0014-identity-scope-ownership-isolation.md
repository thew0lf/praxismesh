# ADR 0014: Identity, scope ownership and tenant data isolation for the first version

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0014 |
| Revision | 0.1 |
| Date | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; unreviewed; not approved |
| Package | [RM-03](../REMEDIATION_PLAN.md#rm-03--identity-tenant-ownership-and-data-isolation) |
| Design package | [PM-REV-022](../reviews/2026-12-25-rm03-design-package.md) (controls, build plan, finding dispositions) |
| Builds on | [ADR 0012](0012-minimal-single-host-topology.md) (Proposed), [ADR 0003](0003-federated-knowledge.md) (approved direction) |

Status: Proposed

## Context and requirements

[ADR 0003](0003-federated-knowledge.md) set the direction: logical scoped knowledge bases, many-to-many membership, PostgreSQL row-level security (RLS) and explicit publication. [PM-19](../ARCHITECTURE_CONTRACTS.md#identity-tenant-context-and-ownership), [PM-06](../ORGANIZATION.md) and [PM-23](../PRIVACY_DATA_PROTECTION.md#data-ownership-and-access) state the contract. What is missing is a concrete, testable design that fits the first version in [ADR 0012](0012-minimal-single-host-topology.md): one owner, one Ubuntu host, operating system accounts, a local API on a Unix socket, PostgreSQL reached only by the control-plane account, and synthetic data only.

**Operating mode:** Solo. Team and Enterprise are not built, but the schema and authorization rules must let them be added by adding principals, memberships and grants, without moving data or changing ownership.

**Findings treated:** PA-02, PA-09, SE-01, DP-01, SW-03, SW-04. **Risks:** SR-01, SR-02. Repository and component ownership from PM-R25 and ONB-01 ([PM-43](../REPOSITORY_ONBOARDING.md)) is included as the remediation plan assigns it to RM-03.

**Requirements this decision must meet:**

1. Every request resolves, on the server, to a stable principal, one tenant, a resource scope, an action and a policy revision. A caller-supplied tenant or scope ID is a claim to check, never a grant.
2. Human, agent and service principals are distinct. An agent acts only under a recorded delegation with a subset of the delegating human's capabilities and cannot grant, approve or extend its own access.
3. Deny by default at two independent boundaries: the application authorization module and the database (RLS plus tenant-qualified keys). Neither depends on the other being correct.
4. Tenant context is set per transaction and cannot leak between pooled connections or jobs.
5. Workers, search, exports, audit reads and the coding-host bridge pass through the same decision; revocation takes effect at the next transaction or step, without restart.
6. Ownership, custody, tenant, scope and visibility are separate attributes. Visibility never implies ownership or portability; a mode change never transfers ownership.
7. Runtime database role is neither table owner, superuser nor holder of the RLS bypass attribute. Migration and backup run as separate identities.
8. Schema changes are versioned, checked, forward-compatible within a release and recoverable; the application refuses to run against an unknown schema version.
9. No new mandatory service. No identity server, authorization service or external policy engine in the first version.

## Security, privacy, compliance and licensing impact

Applicable first-version subcontrols, their PM-V verification IDs and the controls that wait are listed in [PM-REV-022 section 2](../reviews/2026-12-25-rm03-design-package.md#2-controls-that-apply-to-this-decision). In summary this decision implements the first-version portions of PM-C05-02, PM-C05-03, PM-C05-05, PM-C05-06 and PM-C05-07, and places the boundary that PM-C06-03, PM-C06-05, PM-C10-02, PM-C10-05, PM-C01-04, PM-C09-05 and PM-C13-03 test. PM-C05-04 (authentication factors and multi-factor authentication (MFA) at network entry points), PM-C05-08 and PM-C05-09 wait for named gates. Framework links for each subcontrol are in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and are not repeated. PCI DSS Appendix A1 is not assumed applicable: it depends on actual multi-tenant service-provider scope ([PM-40](../PCI_DSS_IMPLEMENTATION_MATRIX.md)); the tenant isolation it describes is built anyway as a baseline safeguard.

**Trust boundaries added to the ADR 0012 zones:**

| Boundary | Enforced by | What crosses it |
| --- | --- | --- |
| Owner session to control plane, human socket | Socket group plus peer credentials mapped to a registered human principal | Requests attributed to the human principal |
| Owner session to control plane, agent socket | Separate socket; any connection maps to the agent principal bound to that socket, under a delegation | Requests attributed to the agent principal acting for the human |
| Control plane to PostgreSQL | Runtime role `praxis_app` with RLS forced; tenant and principal set per transaction | Only rows the principal is granted |
| Maintenance to PostgreSQL | Roles `praxis_migrate` and `praxis_backup`, mapped only from a separate maintenance account `praxis-maint` | Schema changes; whole-database export |

**Residual risks:**

- RLS defends against query and authorization-module defects, not against a compromised control-plane process, which can set any tenant context. Process compromise is contained by the ADR 0012 account separation and qualified by RM-04.
- Any program running under the owner's login account can open the human socket and act as the owner, including a coding assistant the owner runs. The agent socket gives correct attribution only to software that uses it. Protected actions (grant changes, approval, publication) therefore need a confirmation that software under the owner account cannot complete on its own; RM-05 designs that confirmation. Until it exists, protected actions stay limited to the simulated publication target of ADR 0012, and grant changes are recorded and reviewable.
- Restoring an older export restores older grants. The restore path suspends every non-owner grant and delegation until the owner confirms them (build task I10), so no revoked access returns silently.
- One kernel and one database cluster serve all tenants. Physical separation for a tenant that needs it waits for evidence (see *What would change the recommendation*).

**Licensing:** no new component beyond ADR 0012. PostgreSQL and the Python database driver licences are *to verify* in RM-02 build task B01; none is asserted here.

## Alternatives and qualification

Scored qualitatively against the [PM-14](../TECHNOLOGIES.md) selection criteria; no measurement exists, so no figure is claimed.

### Data isolation

| Criterion (PM-14 weight) | D1 Application checks only, shared tables with tenant column | **D2 Application checks plus RLS plus tenant-qualified keys (recommended)** | D3 Schema per tenant | D4 Database per tenant or per scope | D5 External authorization service (relationship or policy engine) plus D1 |
| --- | --- | --- | --- | --- | --- |
| Suitability (25%) | Simple; one missed filter leaks data | Meets requirements 1 to 7 with one database; matches ADR 0003 | Tenant separation only; scopes inside a tenant still need RLS or checks | Strongest separation; heavy for one owner; cross-scope publication becomes cross-database | Rich relationships the first version does not have |
| Security and reliability (20%) | Single boundary (fails requirement 3) | Two independent boundaries; composite keys block cross-tenant references even for bypass roles | Search path and pooled-connection mistakes become cross-tenant leaks | Isolation by connection; many credentials and backups to manage | Adds a service, a network path and a second state store that can disagree with the database |
| Licensing (20%) | Nothing new | Nothing new | Nothing new | Nothing new | Engine licence and dependencies (to verify) |
| Maintainability (15%) | Easy until it fails | Policies are SQL in migrations; a catalog test proves every table is covered | Migrations run once per tenant | Migrations, backups and monitoring per database | Two models to keep consistent |
| Performance (10%) | Fastest (to measure) | Policy subquery on each row access (to measure in B14 and I11) | Similar to D2 (to measure) | Connection count grows with tenants (to measure) | Network call per decision unless cached; caching weakens revocation (to measure) |
| Portability (5%) | Any SQL database | PostgreSQL-specific policies | PostgreSQL-specific | Any | Engine-specific |
| Operating cost (5%) | None | None | Low | Grows with tenants | Extra process and memory |
| Mode expansion (PA-09) | Add rows | Add principals, memberships, grants; no data move | New schema per tenant | New database per tenant | Add relationships |

### Identity source

| Option | Fit for the first version | Decision |
| --- | --- | --- |
| **I1 Operating system accounts plus a principal registry in PostgreSQL (recommended)** | Socket peer credentials give a kernel-verified user ID with no password, token or extra service; the registry adds stable principal IDs, kinds, status and later external subjects | Adopt |
| I2 Keycloak with OpenID Connect (OIDC) | Second service, database and upgrade path; protects network entry points the first version does not have | Wait for Team mode or the first network listener |
| I3 Existing enterprise identity provider over OIDC | Reuse is preferred by the charter when one exists; the owner has not named one and the first version has no network entry point | Map later onto the registry's external issuer and subject columns |
| I4 Local API tokens or passwords | Adds secrets to store, rotate and leak, and adds nothing over peer credentials on one host | Reject |

### Schema migration mechanism

| Option | Fit | Decision |
| --- | --- | --- |
| **M1 Ordered plain SQL files, applied by a small runner that takes an advisory lock, verifies checksums of applied files and records the version (recommended)** | RLS policies, grants and composite keys are SQL anyway; no extra dependency | Adopt |
| M2 Alembic | Established; requires SQLAlchemy, which the first version otherwise does not use | Adopt if the runner needs more than apply, verify and lock |
| M3 Sqitch or Flyway | Established; adds a Perl or Java runtime | Reject for the first version |

## Decision and consequences

**Recommended:** D2 with I1 and M1.

**Identity**

- Principals have a stable random UUID, a kind (`human`, `agent`, `service`), a status (`active`, `disabled`) and, for humans, a link to a party (the legal person or organization that can own data). Principal IDs are never reused or deleted; disabling keeps attribution.
- A principal binding maps a verified caller to a principal: for the first version, method `unix_peer` with the user ID and the socket it arrived on. The human socket and the agent socket are separate bindings, so a binding presented on the wrong socket is rejected, which is the local equivalent of an audience check.
- An agent principal acts only under a delegation: delegating human, capability subset, optional task, expiry. The effective capability of an agent is the intersection of its delegation and the human's current grants, so revoking the human revokes the agent.
- The install step creates one tenant, the owner's party records, one human principal bound to the installing account and one agent principal for the coding-host bridge. Any other caller, including an enabled operating system account not in the registry, is denied and logged.
- External identity providers later map to the registry by issuer and subject; principal IDs do not change.

**Tenant, scope and ownership**

- Tenant: an isolated organization context. The first version has one real tenant; tests use two.
- Scope: a container for data inside a tenant, with kind `personal`, `project`, `client` or `team` (`team` is accepted by the schema but not activated in Solo). Each scope records an owning party and a custodian party separately. Records inherit ownership from their scope; per-record ownership is not built.
- Repository and component: resources inside exactly one project scope. Access follows the project grant; repository-specific permitted operations are checked by the authorization module (RM-04 and RM-07 define them). Cross-project reuse waits for explicit publication under RM-06.
- Grant: principal, scope, capability set, granted by (must be a human principal holding grant administration), reason, expiry, revocation time and revoker. Capabilities: `read`, `write`, `submit_task`, `export`, `admin_grants`; `approve` and `publish` are reserved for RM-05 and RM-07 and cannot be granted to agent principals.
- Membership of a tenant does not grant access to any scope. A personal scope is granted only to its owning person and agents delegated by that person.
- Export decisions use ownership, not visibility: a principal may export a scope only with the `export` capability and only if the scope is owned by the principal's own party, or is owned by the tenant's organization party and the principal is a human tenant administrator (holds `admin_grants`). Agents never export. Leaving a tenant never authorizes export of tenant-owned work; personal scopes stay with their owning person.

**Enforcement**

- One authorization module, `authz.decide(context, action, resource) -> Allow | Deny(reason)`, called by every API handler, worker step, search, export and audit read. Deny decisions and all decisions on protected actions are recorded with principal, delegation, tenant, scope, action, policy revision and reason. No authorization cache in the first version.
- Every application table holds `tenant_id`; every scoped table also holds `scope_id`. Primary and unique keys include `tenant_id`; foreign keys are composite (`tenant_id`, `id`), so a cross-tenant reference fails as a constraint error regardless of role.
- RLS is enabled and forced on every application table. Policies compare `tenant_id` with the transaction setting `praxis.tenant_id`, and `scope_id` with the scopes the current principal holds a live grant for. When a setting is missing, policies return no rows and reject writes.
- The state module is the only way to open a transaction. It sets `praxis.tenant_id`, `praxis.principal_id` and, for agents, `praxis.delegation_id` with transaction-local `set_config(..., true)` after the authorization module has resolved them. Connections are reset when returned to the in-process pool. No external connection pooler is used in the first version.
- Jobs record tenant, scope, principal and delegation at admission. A worker re-establishes and revalidates that context on claim and before every model call, runner command and broker action, so a revocation stops the task at its next step.
- Roles: `praxis_migrate` owns schemas and holds the RLS bypass attribute for data migrations; `praxis_backup` holds it for whole-database export; both are mapped only from the maintenance account `praxis-maint`, used through `sudo` by the owner. `praxis_app` and `praxis_audit_writer` (from ADR 0012) hold neither ownership nor bypass.

**Schema changes**

- Numbered SQL files; the runner refuses a changed checksum for an applied file, takes an advisory lock and applies each file in one transaction where PostgreSQL allows.
- Expand then contract: a release only adds compatible structure; removal of a column or table happens in a later release after no code reads it. No down migrations; recovery is restore from the pre-migration export plus a forward fix, consistent with RM-09 forward recovery.
- The control plane checks the recorded schema version at start and refuses an unknown or newer version.
- `praxis migrate` requires a pre-migration export taken within a configured interval, or an explicit recorded override by the owner.

**Mode expansion**

- Solo to Team is one recorded operation with a stable operation ID: set the tenant mode capability, add principals, memberships and grants. It moves no data and changes no owner or custodian. Its reverse revokes exactly what it added. Team mode itself is not built; the first version rehearses the operation in tests only (build task I12).

```mermaid
flowchart LR
  subgraph OWNER["Owner account"]
    CLI["praxis CLI"]
    BR["Coding-host bridge"]
  end
  HS["Human socket"]
  AS["Agent socket"]
  CLI --> HS
  BR --> AS
  HS --> ID["Caller to principal (peer credentials + registry)"]
  AS --> ID
  ID --> AZ["authz.decide (grants, delegation, policy revision)"]
  AZ --> TX["State module: SET LOCAL tenant, principal, delegation"]
  TX --> DB[("PostgreSQL: RLS forced, composite tenant keys")]
  AZ --> AU["Decision record"]
```

**Consequences**

- One database and one authorization path cover all interfaces; the cost is a PostgreSQL-specific policy layer and a per-row policy check whose overhead must be measured.
- Keycloak, an enterprise identity provider, OpenFGA, SpiceDB, OPA as a service, schema-per-tenant and database-per-tenant are not dependencies of the first version. Each returns only with the evidence listed below.
- No applicable control is waived. Authentication factors, eligibility prerequisites and environment-bound identities wait for the gates in PM-REV-022 section 2 and block those gates until verified.
- ADR 0012 build tasks B03, B04 and B12 change slightly: see PM-REV-022 section 3.

**What would change the recommendation**

| Evidence | Change |
| --- | --- |
| Owner answers OD-06 that another person needs access, or a network listener is approved | Add OIDC through an existing identity provider if one exists, otherwise Keycloak; add PM-C05-04 MFA; map external subjects onto existing principals |
| A client contract or classification requires physical separation for one tenant | Database per tenant for that tenant only (ADR 0003 allows dedicated isolation); D2 stays for the rest |
| Measured RLS overhead (I11, B14) makes common requests miss the owner-accepted targets (OD-04) | Keep tenant-only RLS, move scope checks to the authorization module, and re-run the isolation suite |
| Grant structure needs inheritance, nested teams or relationship queries beyond direct grants and one delegation level | Evaluate OpenFGA or SpiceDB against the same isolation suite |
| The migration runner needs branching, dependency ordering or data migration helpers | Adopt Alembic |
| An external connection pooler becomes necessary | Use transaction pooling only with transaction-local settings, and re-run the pooled-session tests (I02, I11) before enabling it |

## Implementation and verification

Build tasks I01 to I13, their interfaces, dependencies, positive and negative tests and done conditions are in [PM-REV-022 section 3](../reviews/2026-12-25-rm03-design-package.md#3-build-plan), interleaved with ADR 0012 tasks B01 to B15. Acceptance evidence maps to PM-V05-02, PM-V05-03, PM-V05-05, PM-V05-06 and PM-V05-07 (first-version portions), PM-V06-03, PM-V06-05, PM-V10-02, PM-V10-05, PM-V01-04 and PM-V09-05 portions, and contributes to PM-VTOP-03 and PM-VTOP-04. No task has run.

Before approval: owner answers to OD-05 and OD-06 in [PM-49](../OWNER_DECISIONS.md), ADR 0012 approval or an equivalent topology decision, independent review of this record, and the RM-08 gates for affected ADR approval recorded in [PM-46](../REMEDIATION_BLOCKERS.md) (BL-004 to BL-008). Build tasks may start as bounded qualification only after the RM-07 repository bootstrap safeguards are in place for executable code.

## Related documentation

- [Architecture contracts](../ARCHITECTURE_CONTRACTS.md#identity-tenant-context-and-ownership)
- [Organizational scalability](../ORGANIZATION.md)
- [Privacy and data protection](../PRIVACY_DATA_PROTECTION.md)
- [Repository onboarding](../REPOSITORY_ONBOARDING.md)
- [Control implementation design](../CONTROL_IMPLEMENTATION_DESIGN.md)
- [ADR 0003](0003-federated-knowledge.md), [ADR 0012](0012-minimal-single-host-topology.md)
- [Owner decisions](../OWNER_DECISIONS.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-03 identity, ownership and isolation decision; unreviewed |
