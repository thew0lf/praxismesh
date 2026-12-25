# RM-03 Design Package: Identity, Tenant Ownership and Data Isolation

| Document control | Value |
| --- | --- |
| Identifier | PM-REV-022 |
| Revision | 0.2 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; author-level; unreviewed; no acceptance, approval or test result claimed |
| Package | [RM-03](../REMEDIATION_PLAN.md#rm-03--identity-tenant-ownership-and-data-isolation) |
| Decision | [ADR 0014](../adr/0014-identity-scope-ownership-isolation.md) (Proposed) |
| Builds on | [PM-REV-021](2026-12-25-rm02-design-package.md) and [ADR 0012](../adr/0012-minimal-single-host-topology.md) (both approved by the owner on 2026-12-25) |

## Purpose and scope

Give the owner what is needed to approve the RM-03 decision and give a developer what is needed to start building: the applicable controls, an ordered build plan and a disposition for each of the six RM-03 findings and the two primary risk records. Scope is the first version as defined by RM-02: one owner, one Ubuntu host, synthetic data, no cloud, no network listener. It builds on [PM-19](../ARCHITECTURE_CONTRACTS.md#identity-tenant-context-and-ownership), [PM-06](../ORGANIZATION.md), [PM-23](../PRIVACY_DATA_PROTECTION.md#data-ownership-and-access), [PM-43](../REPOSITORY_ONBOARDING.md) and [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and does not restate them.

## 1. Recommendation

Use operating system accounts, verified through Unix socket peer credentials, mapped to a principal registry in PostgreSQL, with distinct human and agent principals and agent access only through a recorded delegation. Keep all tenants in one database and enforce isolation twice: one application authorization module called by every interface, and PostgreSQL row-level security forced on every table with tenant-qualified composite keys and transaction-local context. Record ownership and custody on each scope, separately from grants. Apply schema changes through ordered SQL files with an expand-then-contract rule and a schema version gate. Rehearse Solo-to-Team expansion as a recorded, reversible grant operation in tests; do not build Team mode. No identity server, authorization service or policy engine is added. Reasons and the full comparison are in ADR 0014.

## 2. Controls that apply to this decision

Only first-version needs are listed. "Portion" means the part of the PM-V case that the first version can exercise; the rest waits for the gate shown in the next table. All verification cases are planned and unexecuted. Framework links for each subcontrol are in PM-45 and are not repeated.

### Applicable to the first version

| Subcontrol | Verification | What the first version must show | Build task | Qualifying package |
| --- | --- | --- | --- | --- |
| PM-C05-02 Principal and credential lifecycle | PM-V05-02 (portion) | Distinct human, agent and service principals with stable IDs; an enabled operating system account absent from the registry, a disabled principal, and a binding presented on the wrong socket are denied; attribution survives disabling | I01, I04, I08 | RM-03 |
| PM-C05-03 Scoped grants and effective authorization | PM-V05-03 | Two-tenant and two-scope cases deny direct IDs, joins, search, exports, background tasks, audit reads and stale pooled context; a principal without `export` is denied export; the owner account and `praxis-run` cannot query the database directly; valid access succeeds | I02, I03, I05, I06, I07, I11 | RM-03 |
| PM-C05-05 Elevation and segregation of duties | PM-V05-05 (portion) | Runtime role cannot migrate, own tables or bypass RLS; migration and backup run only as `praxis-maint`; an agent cannot grant itself or another principal any capability, nor hold `approve` or `publish` | I01, I02, I08 | RM-03 (self-approval portion RM-05) |
| PM-C05-06 Revocation and entitlement reconciliation | PM-V05-06 (portion) | Revoking a human or a delegation during queued and running work stops it at the next step; restoring an older export does not reactivate revoked grants; a grant past expiry or without a recorded reason is flagged by the access review | I06, I08, I10 | RM-03 / RM-09 |
| PM-C05-07 Identity procedure and accountable administration | PM-V05-07 (portion) | Grant administration through the agent socket or by a principal without `admin_grants` is denied; administration permissions reconcile with the assigned administrator list | I08 | RM-03 |
| PM-C01-04 Accountable authority and delegation | PM-V01-04 (portion) | Every grant and delegation names a human granter; a revoked delegation cannot act; history is kept | I01, I08 | RM-08 |
| PM-C06-03 Retrieval and derivatives | PM-V06-03 (scope portion) | Search index rows carry tenant and scope; cross-scope search fails for the record and its derived index rows | I07 | RM-06 |
| PM-C06-05 Restore-aware lifecycle | PM-V06-05 (grant portion) | Restored state with revoked grants stays closed until reconciled | I10 | RM-06 / RM-09 |
| PM-C10-02 Event contract and attribution | PM-V10-02 (authorization portion) | Allowed protected and all denied decisions are recorded with principal, delegation, tenant, scope, action, policy revision and reason; a record missing a required field is rejected | I03 | RM-08 |
| PM-C10-05 Evidence access and lifecycle | PM-V10-05 (cross-scope read portion) | Audit records are tenant-scoped; cross-tenant audit read is denied | I05, I11 | RM-08 |
| PM-C09-05 Reproducible release and recovery | PM-V09-05 (schema portion) | Fresh install, upgrade from the previous schema with the two-tenant fixture, interrupted migration and changed migration checksum all end in a known, recoverable state | I09, I12 | RM-07 / RM-09 |
| PM-C13-03 Isolated restoration | PM-V13-03 (identity portion) | Old-state restore cannot resurrect revoked access | I10 | RM-09 |

Topology intents contributed to: PM-VTOP-03 (scoped knowledge) and PM-VTOP-04 (scope and data separation), completed with RM-04 and RM-05 as recorded in PM-REV-021.

### Controls that wait, and their gate

Waiting never means waived; each blocks the named gate until verified.

| Control | Why it waits | Gate |
| --- | --- | --- |
| PM-C05-04 authentication factors, MFA, session expiry and protected recovery | No network entry point and no sessions: each request is authenticated by the kernel-verified caller. The extra confirmation for protected actions is designed by RM-05 | Before any network listener, Team mode (OD-06) or real protected publication |
| PM-C05-02 issuer, audience and expiry checks for tokens | No tokens in the first version | Same gate as PM-C05-04 |
| PM-C05-08 grant prerequisites | No grant in the first version requires an eligibility or acknowledgement prerequisite | Team mode, or the first custodial or protected grant that an applicable obligation conditions |
| PM-C05-09 environment-bound identities | Only one synthetic qualification environment exists | Before a second environment or any promotion path (RM-07) |
| PM-C05-07 procedure communication to other administrators | One administrator | Team mode |
| PM-C05-06 shared-credential rotation on offboarding | No shared credential exists | First shared credential |
| PM-C05-05 self-approval prohibition and emergency access | Approval binding is RM-05 | RM-05 build tasks |
| PM-C16-04 rights requests; scoped personal export command | One owner with full-system export (B13); the ownership-based export decision is built and tested now (I10) | Team mode, or the first real personal data of another person (RM-06) |
| PCI DSS Appendix A1 formal applicability | Depends on actual multi-tenant service-provider scope | Before PraxisMesh holds data of any party other than the owner (BL-007, BL-008) |
| PM-C03-05 and PM-C11-01 independent isolation testing | Needs a qualified independent tester | Before affected release acceptance |

## 3. Build plan

Same repository layout, test conventions and pre-condition as PM-REV-021 section 3. Test IDs are `I<task>-P<n>` (positive) and `I<task>-N<n>` (negative). No task has been started.

### Combined order with RM-02

B01 → B02 → B03 → **I01 → I02 → I09 → I03** → B04 + **I04** → **I05** → B05 → **I06** → B10 → B06 → B08 → B07 → B09 → **I07** → B11 → B12 → **I08** → B13 → **I10** → **I11 → I12** → B14 → **I13** → B15.

I01, I02 and I09 can start as written once B03 is done.

### Changes to RM-02 tasks

| Task | Change | Reason |
| --- | --- | --- |
| B03 | Add operating system account `praxis-maint`; map `praxis_migrate` and `praxis_backup` only from it; give `praxis_migrate` table ownership and the RLS bypass attribute, `praxis_backup` read and bypass; confirm `praxis_app` holds neither | Separate migration and backup identities (requirement 7) |
| B04 | Two sockets: `/run/praxis/api.sock` (human) and `/run/praxis/agent.sock` (agent), both group `praxis-clients`; caller resolution from I04 | Distinct agent attribution |
| B12 | B12-P1 changes to: CLI submissions resolve to the human principal, bridge submissions to the agent principal acting under the owner's delegation; the bridge uses the agent socket | Agent and human principals must stay distinct (SE-01) |
| B13 | Restore ends in the reconciliation state defined by I10 | No resurrection of revoked access |

### I01 — Identity, scope and grant schema

- **Creates:** migration files for `tenant`, `party`, `principal`, `principal_binding`, `scope`, `tenant_membership`, `scope_grant`, `delegation`, `repository`, `component`; `src/praxismesh/identity/` (data classes, repository functions).
- **Interfaces:** UUID primary keys; every tenant-owned table has `UNIQUE (tenant_id, id)` and composite foreign keys; `principal.kind` in (`human`, `agent`, `service`), `status` in (`active`, `disabled`), nullable `external_issuer`, `external_subject`; `principal_binding(method='unix_peer', uid, socket)`; `scope.kind` in (`personal`, `project`, `client`, `team`), `owner_party_id`, `custodian_party_id`; `scope_grant(principal_id, scope_id, capabilities, granted_by, reason, expires_at, revoked_at, revoked_by)`; `delegation(agent_principal_id, human_principal_id, capabilities, task_id, expires_at, revoked_at)`; `repository` and `component` belong to one project scope. A check constraint rejects `approve` and `publish` for agent principals' grants and delegations.
- **Depends on:** B03.
- **Tests:** I01-P1 a valid two-tenant fixture loads. I01-N1 a grant in tenant A referencing a scope in tenant B fails by constraint, also when run as `praxis_migrate`. I01-N2 a delegation granting `approve` to an agent fails. I01-N3 deleting a principal referenced by an audit record fails; disabling succeeds. I01-N4 a grant without `granted_by` or with a non-human granter fails. I01-N5 a repository attached to a non-project scope fails.
- **Done when:** all tests pass on real PostgreSQL; the schema is the shared fixture base for all later tasks.

### I02 — Row-level security and transaction context

- **Creates:** RLS policy migration; `state.transaction(ctx)` in `src/praxismesh/state/`; pool reset hook.
- **Interfaces:** `transaction(ctx: AuthContext)` is the only way to obtain a cursor; it sets `praxis.tenant_id`, `praxis.principal_id` and `praxis.delegation_id` with transaction-local `set_config`. Policies: `tenant_id = current tenant` and, for scoped tables, `scope_id` in the live grants of the current principal (intersected with the delegation for agents); missing setting returns no rows and rejects writes. `ENABLE` and `FORCE ROW LEVEL SECURITY` on every application table.
- **Depends on:** I01.
- **Tests:** I02-P1 a principal reads and writes its granted scope. I02-N1 no context set: select returns zero rows and insert fails. I02-N2 pool of one connection: a transaction for tenant A followed by one without context sees nothing of A. I02-N3 a transaction for tenant A cannot insert a row with tenant B's ID. I02-N4 `praxis_app` attempting `SET row_security = off` or `ALTER TABLE ... DISABLE ROW LEVEL SECURITY` is denied. I02-N5 a grant revoked in one transaction is not usable in the next.
- **Done when:** all tests pass with concurrent clients on real PostgreSQL.

### I03 — Authorization module and decision record

- **Creates:** `src/praxismesh/authz/` (capability catalogue with a version used as policy revision, `decide`), decision record writer using `praxis_audit_writer`.
- **Interfaces:** `decide(ctx, action, resource_ref) -> Allow | Deny(reason)`; `resource_ref` is resolved on the server to tenant and scope before deciding; caller-supplied tenant or scope that differs from the resolved one is denied. Records every deny and every decision on `admin_grants`, `export`, `approve` and `publish`.
- **Depends on:** I01, B10 audit schema (the record writer may stub to a table until B10 lands).
- **Tests:** I03-P1 a granted action is allowed and its decision record has all fields. I03-N1 unknown action denied. I03-N2 a resource ID from another tenant is denied without revealing existence (same response as not found). I03-N3 an agent whose delegation lacks a capability its human holds is denied. I03-N4 an agent whose human lost the grant is denied although the delegation is live. I03-N5 a decision record missing the policy revision is rejected (PM-V10-02).
- **Done when:** unit tests and real-database tests pass.

### I04 — Caller resolution and bootstrap

- **Creates:** caller resolution in `src/praxismesh/api/`; `praxis install-identity` step called by `deploy/install.sh`.
- **Interfaces:** `resolve_caller(socket, peer_uid) -> AuthContext | Deny`; install creates one tenant, the owner's person party and an organization party per OD-05, one human principal bound to the installing user ID on the human socket and one agent principal bound to the same user ID on the agent socket with a delegation of `read`, `write`, `submit_task`.
- **Depends on:** B04, I01, I03.
- **Tests:** I04-P1 owner on the human socket resolves to the human principal; on the agent socket to the agent principal with its delegation. I04-N1 an operating system account in `praxis-clients` without a binding is denied and logged (PM-V05-02). I04-N2 a disabled principal is denied. I04-N3 a request carrying a tenant or principal header different from the resolved one is denied. I04-N4 running install twice does not create a second owner or tenant.
- **Done when:** all tests pass on a real host.

### I05 — Tenant-qualified table convention check

- **Creates:** `tests/integration/test_schema_isolation_catalog.py`.
- **Interfaces:** reads the PostgreSQL catalog; every table in application schemas must have `tenant_id`, RLS enabled and forced, composite foreign keys to tenant-owned parents, and no grant to `praxis_app` beyond the declared ones; exceptions only through a reviewed allowlist file.
- **Depends on:** I02; re-run by every later migration (B05, B09, B10).
- **Tests:** I05-P1 current schema passes. I05-N1 a fixture table without `tenant_id` fails. I05-N2 a fixture table without forced RLS fails. I05-N3 a single-column foreign key to a tenant-owned table fails. I05-N4 audit tables are covered (PM-V10-05).
- **Done when:** the check runs in the routine test suite and fails the build on violation.

### I06 — Job and worker context

- **Creates:** context fields and checks in `src/praxismesh/jobs/` and the worker loop.
- **Interfaces:** `admit` stores tenant, scope, principal and delegation with the job; `claim` and each step (`before_model_call`, `before_runner_exec`, `before_broker_action`) call `authz.decide` with the stored context inside a fresh `transaction`.
- **Depends on:** B05, I03.
- **Tests:** I06-P1 an authorized job completes. I06-N1 revoking the grant while queued: the claim is refused and the job ends as `denied`. I06-N2 revoking the delegation while running: the next step is denied, the runner is destroyed and the job ends as `denied`, with no further model or broker call. I06-N3 a job of tenant A claimed by the worker cannot read tenant B rows. I06-N4 a job whose stored scope differs from its task's scope is rejected at admission.
- **Done when:** all tests pass on real PostgreSQL and a real runner.

### I07 — Scoped knowledge search

- **Creates:** scope columns and policies on B09 knowledge and index tables; search through `transaction`.
- **Interfaces:** unchanged `search(query, scope, limit)`; results only from scopes the context holds `read` on; index rows carry tenant and scope of their source record.
- **Depends on:** B09, I05.
- **Tests:** I07-P1 a record in a granted scope is found. I07-N1 an identical term in tenant B and in the owner's personal scope does not appear for an agent delegated only project access. I07-N2 a derived index row whose source scope was revoked is not returned. I07-N3 after index rebuild, scope columns match source records.
- **Done when:** all tests pass on real PostgreSQL and Git.

### I08 — Grant administration and access review

- **Creates:** `praxis access grant | revoke | list | review` in `src/praxismesh/cli/`; API endpoints on the human socket only.
- **Interfaces:** grant and revoke require `admin_grants` and a reason; `review` lists every grant and delegation with granter, reason, expiry and last use, flags expired, reason-less and overdue-review entries (review interval in configuration, default 90 days until RM-08 sets it), and reconciles administrators against the configured administrator list.
- **Depends on:** I03, I04.
- **Tests:** I08-P1 owner grants and revokes a capability; both are recorded. I08-N1 any grant command through the agent socket is denied (PM-V05-07). I08-N2 an agent cannot grant itself or extend its delegation. I08-N3 a grant of `approve` to an agent is rejected. I08-N4 an expired grant is ignored by RLS and flagged by `review`. I08-N5 a principal with `admin_grants` not on the administrator list is flagged.
- **Done when:** all tests pass.

### I09 — Migration runner and schema version gate

- **Creates:** `praxis migrate` runner in `src/praxismesh/state/migrate.py`; `schema_migrations` table; start-up version check.
- **Interfaces:** applies numbered SQL files in order under an advisory lock, one transaction per file where possible; stores file checksum; refuses a changed checksum of an applied file; refuses without a pre-migration export newer than the configured interval unless an owner override with reason is recorded; the control plane refuses to start on an unknown or newer schema version.
- **Depends on:** B03. The export check uses B13 when it exists; until then the override path is the only path and is recorded.
- **Tests:** I09-P1 fresh install applies all files. I09-N1 an edited applied file stops the runner. I09-N2 two concurrent runners: one waits, no file is applied twice. I09-N3 a failing file leaves the previous version recorded and reruns cleanly after a fix (PM-V09-05). I09-N4 control plane refuses to start against a newer schema version. I09-N5 the runner refuses to run as `praxis`.
- **Done when:** all tests pass on real PostgreSQL.

### I10 — Restore reconciliation, offboarding and export decision

- **Creates:** restore reconciliation in `src/praxismesh/export/`; `praxis principal disable`; `authz` export rule.
- **Interfaces:** after `praxis restore`, every grant and delegation other than the owner's own human grants is set to `suspended_after_restore`, and agent principals are disabled, until the owner confirms them with `praxis access review --confirm`; `principal disable` revokes the principal's grants and delegations and keeps its records; export is allowed only with `export`, and only when the scope is owned by the caller's own party or is owned by the tenant's organization party and the caller is a human tenant administrator; agents never export.
- **Depends on:** B13, I08.
- **Tests:** I10-P1 after confirmation the restored system serves the owner. I10-N1 a grant revoked after the export was taken is not usable after restore (PM-V05-06, PM-V13-03). I10-N2 a disabled principal's queued job is denied. I10-N3 a second human in tenant A holding `read` and `export` on a tenant-owned project scope, but not `admin_grants`, cannot export it; the owner as administrator can; an agent with any delegation cannot. I10-N4 a personal scope remains owned by its person after the person's tenant membership ends; ownership columns are unchanged (DP-01).
- **Done when:** all tests pass, including one restore on a second clean virtual machine together with B13-P1.

### I11 — Two-tenant isolation suite

- **Creates:** `tests/integration/isolation/` with the shared fixture: tenants A and B; in A the owner, a second human and an agent; personal, project and client scopes; repositories in two projects.
- **Interfaces:** one parameterized matrix of interface (human socket, agent socket, CLI, bridge, worker, search, export authorization, audit read, direct database role) by case (direct ID, join through a granted parent, search term, bulk list, export, stale pooled context, revoked grant, expired delegation).
- **Depends on:** I02 to I10, B12.
- **Tests:** every cell has a positive or negative expectation; I11-N cells assert denial with no existence disclosure. Includes the PM-V05-03 cases for export without grant and direct database query by the owner account and `praxis-run`. Records request latency with and without RLS for B14.
- **Done when:** the full matrix passes on real PostgreSQL; results are handed to RM-04 and RM-06.

### I12 — Mode expansion and upgrade rehearsal

- **Creates:** `tests/integration/test_mode_expansion.py`, `tests/integration/test_upgrade.py`; `identity.expand_mode(tenant, plan) -> OperationId` and `identity.reverse(operation_id)`.
- **Interfaces:** an expansion plan lists principals, memberships and grants to add and the new mode capability; applied in one transaction with a stable operation ID and recorded; reverse revokes exactly what was added.
- **Depends on:** I08, I09, I11.
- **Tests:** I12-P1 expansion adds a second human with project access; the project is visible to them. I12-N1 after expansion the owner's personal scope stays invisible to the new member. I12-N2 no `owner_party_id` or `custodian_party_id` changes. I12-N3 reversal leaves the grant population identical to before. I12-N4 a failure part-way leaves no partial expansion. I12-N5 upgrade from the previous released schema with the two-tenant fixture keeps all IDs and passes I11 afterwards (SW-03).
- **Done when:** all tests pass on real PostgreSQL. Team mode itself is not built.

### I13 — Identity evidence record

- **Creates:** an evidence record under `docs/reviews/`: role and privilege dump for the four database roles, RLS catalog check output, I11 matrix results, decision record samples (redacted), restore reconciliation result, upgrade result, measured RLS overhead.
- **Depends on:** I01 to I12.
- **Done when:** submitted for independent review. Submission does not close any finding.

## 4. Finding dispositions

Every finding and risk stays open. Register status is unchanged.

| Finding | Design treatment | Evidence that would close it |
| --- | --- | --- |
| PA-02 tenant context, membership evaluation and database role isolation across pooled sessions, workers, search and integrations | ADR 0014: server-side caller resolution, one authorization module, transaction-local context, forced RLS, non-owner runtime role, job context revalidated per step, bridge on its own socket | I02, I06, I07, I11 results; I13 role dump; independent review |
| PA-09 mode expansion without transactional migration plan | Expansion is a recorded, reversible grant operation; no data move or ownership change; expand-then-contract schema rule | I12 expansion, reversal, partial-failure and upgrade results |
| SE-01 verified tenant identity, isolation and grants (critical) | Kernel-verified caller mapped to registered principal; distinct agent principals with delegation; two enforcement layers; composite tenant keys | I01, I04, I08, I10, I11 results; independent isolation test before release acceptance (waiting control) |
| DP-01 ownership ambiguity | Owner party and custodian party on each scope, separate from grants; export decided by ownership; offboarding keeps ownership | I10-N3, I10-N4, I12-N2 results; OD-05 answer recorded |
| SW-03 data schema and upgrade safety | Ordered checked SQL files, advisory lock, schema version gate, pre-migration export, separate migration identity, tenant-qualified constraints | I01-N1, I09 and I12-N5 results; I05 catalog check in routine builds |
| SW-04 authorization consistency across interfaces | Every interface calls `authz.decide`; database enforces the same scope independently | I11 matrix across all enabled interfaces; I03 tests |
| SR-01 credential impersonation or privilege escalation (risk record) | No human passwords or tokens; peer credentials; agents cannot escalate; residual owner-account risk handed to RM-05 | I04, I08 results; RM-05 confirmation design for protected actions |
| SR-02 cross-tenant or project access (risk record) | As PA-02 and SE-01 | I11 matrix; I07 search results |

## 5. Owner decisions

OD-05 (who owns project work) and OD-06 (whether anyone else uses the first version) are added to [PM-49](../OWNER_DECISIONS.md) with recommendations and working assumptions.

## 6. Scope challenge

Not in the first version, and why: an identity server or enterprise identity provider integration (no network entry point and one person; the registry keeps external subject columns for later); MFA (no network entry point; the protected-action confirmation is RM-05); a relationship-based authorization service (direct grants plus one delegation level are enough); schema or database per tenant (one owner; composite keys and RLS isolate); Team mode commands and tenant administration screens (rehearsed in tests only); scoped personal export command (full-system export suffices for one owner; the ownership rule is built and tested); per-record ownership (scope-level ownership covers the stated cases); repository-level grants (project grants plus checked permitted operations); an authorization cache (live checks keep revocation immediate). None of these removes a control: each control they would serve is either met by the simpler mechanism or listed in section 2 as waiting for the gate that introduces the need.

## 7. Assumptions

1. ADR 0012 topology, including the `praxis-clients` group and the two Unix sockets, holds; if ADR 0012 changes, I04 changes with it.
2. The PostgreSQL release from the Ubuntu archive supports forced RLS, transaction-local settings and peer authentication with identity maps; exact release to verify in B02.
3. A request or step-level revocation boundary is acceptable; a single model call or runner command already in progress finishes or times out before the denial takes effect.
4. Until OD-05 is answered, project, client and team scopes are owned by an organization party representing the owner, and personal scopes by the owner as a person.
5. Until OD-06 is answered, the owner is the only human principal; a second human principal exists only in test fixtures.
6. The 90-day access review interval is a placeholder until RM-08 records the applicable cadence under PM-C02-03.
7. Named control owners are still pending (BL-007); roles above are proposed.

## Related documentation

- [Remediation plan](../REMEDIATION_PLAN.md)
- [Findings register](../FINDINGS_REGISTER.md)
- [Security risk register](../SECURITY_RISK_REGISTER.md)
- [Blocker register](../REMEDIATION_BLOCKERS.md)
- [Session continuity](../SESSION_CONTINUITY.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-03 design package; author-level, unreviewed |
| 0.2 | 2026-12-25 | Recorded the owner approval of RM-02 (comment 8077708560) under Builds on; plan unchanged |
