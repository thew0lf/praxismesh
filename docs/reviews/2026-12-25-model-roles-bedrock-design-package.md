# Design Package: Model Roles and Optional Amazon Bedrock Provider

| Document control | Value |
| --- | --- |
| Identifier | PM-REV-031 |
| Revision | 0.3 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; author-level; bounded reviews of revision 0.1 in comment 8075244674 and of 0.2 in comment 8076363592; additions in 0.3 unreviewed; no acceptance, approval or test result claimed |
| Source | Owner requirement relayed in comment 8074962682; corrections requested in comments 8075244674 and 8076363592 |
| Decisions | [ADR 0023](../adr/0023-model-roles-single-catalogue.md), [ADR 0024](../adr/0024-optional-enterprise-model-provider-bedrock.md) (both Proposed) |
| Amends | [PM-REV-021](2026-12-25-rm02-design-package.md) (B08), [PM-REV-023](2026-12-25-rm04-design-package.md) (G03), [PM-REV-028](2026-12-25-rm10-design-package.md) (Q01, Q05, Q09), each in revisions 0.2 and 0.3 |

## Purpose and scope

Turn the two owner requirements into controls and build tasks. This is an addition to existing packages, not a thirteenth remediation package: it owns no finding, and all existing findings keep their primary package and status.

Provider facts were taken from the request and were not checked against the provider's pages, except the retention and routing facts that the reviewer checked on 2026-12-25 (PF-02 and PF-06, and the documented parts of PF-03, PF-04, PF-05 and PF-07 in ADR 0024). The Bedrock part of this package is deferred: its open facts hold back only ADR 0024 and tasks M01 to M12, not the review of the first version. Facts that decide whether the architecture is feasible are needed before ADR 0024 is accepted. Prices, regions, permission names and feature lists are *to verify* in the tasks named below.

## 1. Recommendation

- **First version:** callers ask for a model role. One catalogue maps roles to pinned entries, either held or following the newest approved entry of a family. Withdrawing an entry suspends its roles and never selects an older one. This is a small change to B08, with refinements in G03, Q01, Q05 and Q09.
- **Later, only if an organization asks:** a Bedrock adapter in its own process and account, off by default, using short-lived credentials, with one AWS account per organization.

## 2. Controls

First-version portions refined by ADR 0023. All verification cases are planned and unexecuted. Framework links stay in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md), which is unchanged.

| Subcontrol | Verification | What the first version must show | Task |
| --- | --- | --- | --- |
| PM-C15-03 Governed model and tool invocation | PM-V15-03 (role portion) | A role resolves only to an approved entry; an unknown role, a candidate or a withdrawn entry is denied with no slide to an older entry; withdrawal suspends the role until a reviewed transition | B08, G03 |
| PM-C11-03 Reviewer qualification | PM-V11-03 (binding portion) | The `review` role or its record is never accepted as reviewer identity or independence evidence | Q05 |
| PM-C04-02 Inventory | PM-V04-02 (model pin portion) | Every entry has an exact pin; a moving alias does not load | B08 |
| PM-C04-05 Configuration provenance | PM-V04-05 (catalogue portion) | Resolution is reproducible from the catalogue revision; no identifier exists outside the catalogue | B08 |
| PM-C05-05 Elevation and segregation of duties | PM-V05-05 (approval portion) | Only `praxis-maint` can approve an entry or change a role | Q01 |
| PM-C10-02 Event contract and attribution | PM-V10-02 (resolution portion) | A record without provider, exact model and settings is rejected | G03 |
| PM-C09-06 release validation, PM-C11-04 test fidelity | PM-V09-06, PM-V11-04 (adoption portion) | Approval needs a passed record for the current profile; rollback works and stays in place | Q01, Q09 |

## 3. First-version change

The tests are defined once, in the package records. No build order changes.

| Task | Change | New tests |
| --- | --- | --- |
| B08 | Catalogue schema 1 starts with `roles`, `families` and pinned `entries`; `GatewayPort.complete` takes a role; repository check for stray identifiers; explicit `current` entry per role | B08-P2, B08-N6 to N12 |
| G03 | `ModelRequest.model` becomes `role`; full resolution in every decision record; task keeps its resolution; no fallback across provider or location; withdrawal suspends during a task and before admission | G03-P2, G03-N11 to N16 |
| Q01 | `praxis model approve` and `withdraw`; `praxis model use` gains `--role`; `model status` shows the resolution | Q01-P2, Q01-N9 to N13 |
| Q05 | Review record names the builder and reviewer entries and is labelled not independent when they match | Q05-N8 |
| Q09 | Rollback sets `hold` and keeps the earlier entry installed | Q09-P2, Q09-N7 to N8 |

Earlier task text that says "model" for a request now means the entry resolved from the role. Submission (W02) has no model field, and its unknown-field rule already refuses one (W02-N1).

## 4. Controls that must pass before the adapter is switched on

This is the switch-on gate for ADR 0024. Every row is mandatory; "not applicable" needs a recorded reason accepted by the reviewer. Switch-on has two stages, because the live tests in M11 need a working route:

- **Stage 1, qualification only:** rows 1 to 15 have their stage 1 evidence from the table below. The entry stays a `candidate` and serves only synthetic qualification tasks in fixture scopes.
- **Stage 2, real work:** all 16 rows have their stage 2 evidence, an independent person has accepted the boundary evidence, and the entry is approved. This applies to **any** real work, whatever its classification, and in every operating mode.

Before stage 1, external entries do not load.

**Three kinds of evidence.** Every evidence record states its kind. One kind never stands in for another.

| Kind | Where it comes from | What it can show | What it cannot show |
| --- | --- | --- | --- |
| Mock | Test servers, made-up accounts and the scripted model (M01 to M10) | PraxisMesh refuses, stops and records as designed | Anything about AWS or the real account |
| Real account | Signed supplier, transfer and guardrail records, the read-only M07 check of the real account, and the [guardrail fixtures](#guardrail-fixtures) (M10); no model call | The actual settings and terms on the date of the check, and that AWS refused the tested attempts to loosen retention | That a live request behaves as configured, or that nobody can remove the guardrail |
| Live | Synthetic fixtures sent through the real route (M11) | Behaviour of the real route for the tested cases | Fitness for real data without independent acceptance |

| Rows | Needed for stage 1 | Added for stage 2 |
| --- | --- | --- |
| 1, 2, 3 | Real account records, plus mock tests of the refusal when a record is missing or expired | Records still current |
| 4, 6, 7, 8, 9, 11, 13, 14 | Mock; for 7 and 9 also the real network change record and the real role policy | Live result for each part that M11 exercises; any other part is listed as a gap for the independent reviewer to accept or reject |
| 5, 10, 12 | Mock, plus the real account check of retention, stateful storage, logging, destinations and role permissions. Where zero retention is required, also the guardrail record and passed guardrail fixtures | Live result; account check repeated and current; guardrail unchanged since its fixtures passed |
| 15 | Real dependency records and a default-install check; no AWS account involved | Unchanged versions |
| 16 | Not required, and not claimed | Live boundary suite, and an independent acceptance record bound to the exact entry, adapter version and evidence |

A row with only mock evidence is recorded as `mock passed`, never as `passed`. The read-only account check, the guardrail fixtures (which attempt writes) and the live run each need their own written authorization. **None is authorized now**, and no AWS call or spending is.

The person who accepts row 16 must not be the requester, the builder or an AI agent, and must have the PM-C11-03 qualification and independence record. An owner's acknowledgment does not replace it. While no such person is named (OD-18, BL-002, BL-007), stage 2 stays closed.

| # | Control | Verification | What must be shown | Task |
| --- | --- | --- | --- | --- |
| 1 | PM-C01-05 Governed policy and review | PM-V01-05 | OD-02 answered to permit this use, with data classes, account, location and spending limit recorded | M10 |
| 2 | PM-C02-04 Supplier qualification | PM-V02-04 | Provider and model vendor terms, responsibility split, subprocessors and exit plan recorded for the exact account, endpoint and model; any service-terms exception to zero retention reconciled | M10 |
| 3 | PM-C02-05 Supplier ongoing assurance; PM-C14-02 Provider evidence | PM-V02-05, PM-V14-02 | Evidence covers every processing and log location, is current and has a review date | M10 |
| 4 | PM-C02-07 Technology lifecycle | PM-V02-07 | Model end-of-life date tracked; a retired model stops | M05 |
| 5 | PM-C16-02 Purpose and roles; PM-C16-03 Disclosure and transfer | PM-V16-02, PM-V16-03 | Purpose, roles, retention, training use and location approved; an unapproved, unknown or changed location is blocked; the retention policy in force is verified explicitly for each endpoint, region, project and model, with no inherited or default value where zero is required; there, AWS also refuses attempts to loosen it, in both namespaces and at account and project level | M07, M10 |
| 6 | PM-C06-02 Classified intake | PM-V06-02 | Content above the entry's limit, unknown content, credentials and payment data are never sent | M04, M11 |
| 7 | PM-C03-03 Egress mediation; PM-C03-06 Network change; PM-C03-07 Enforcement health | PM-V03-03, PM-V03-06, PM-V03-07 | Only the adapter account reaches only the approved endpoints; the change is approved; unusual traffic and loss of enforcement raise an alert | M02 |
| 8 | PM-C07-02 Secure channel | PM-V07-02 | Wrong name, expired and untrusted certificates are refused | M02 |
| 9 | PM-C07-03 Scoped issuance; PM-C07-05 Rotation and compromise; PM-C05-02 Credential lifecycle | PM-V07-03, PM-V07-05, PM-V05-02 | Short-lived credential visible only to the adapter; expired, revoked and other-organization credentials fail | M03, M09 |
| 10 | PM-C05-05 Segregation of duties; PM-C05-04 Authentication | PM-V05-05, PM-V05-04 | The role cannot enable models, write retention or project settings, change logging or widen permissions; the retention guardrail is administered separately from the workload; people administering the AWS account use multi-factor sign-in | M03, M07, M10 |
| 11 | PM-C15-03 Governed invocation | PM-V15-03 | Unqualified entry, stray location and any crossing fallback denied, including by the adapter alone | M04, M05, M08 |
| 12 | PM-C10-02 Attribution; PM-C10-05 Evidence access and lifecycle | PM-V10-02, PM-V10-05 | Exact provider, model and settings recorded, with approved destinations and the reported region or `not_reported`; stateful API storage off; separately, provider content logging off, or approved and bounded; no raw prompt stored | M04, M07 |
| 13 | PM-C17-02 Budgets; PM-C17-05 Dependency limits; PM-C13-04 Continuity | PM-V17-02, PM-V17-05, PM-V13-04 | Money limits hold under concurrency and lost replies; an outage stops work with a reason and no switch | M06, M08 |
| 14 | PM-C12-03 Containment; PM-C12-07 Restricted data exposure | PM-V12-03, PM-V12-07 | One command disables the route and revokes the session; a wrongly sent item opens a case | M08 |
| 15 | PM-C09-03 Supply chain | PM-V09-03 | SDK and dependencies pinned, licence-reviewed and scanned; absent from a default install | M04 |
| 16 | PM-C11-01 Adversarial testing | PM-V11-01 | The boundary suite covers the adapter; an independent tester has accepted the boundary evidence before any real work is activated, whatever its classification | M11, M12 |

Rows needing an independent person depend on BL-002, BL-007 and OD-18. Requirement-level mapping for this route depends on BL-004 to BL-008. If personal data of others or client material would be sent, the OD-09 gate applies first.

### Guardrail fixtures

These fixtures show, in the real account, that the [preventive retention guardrail](../adr/0024-optional-enterprise-model-provider-bedrock.md#preventive-retention-guardrail) refuses changes. They are planned, unexecuted and **not authorized now**. They apply to every entry that requires zero retention and must pass in M10, before stage 1. Unless stated otherwise, each one runs in **both** endpoint namespaces and in every approved region.

| ID | Attempt | Expected result |
| --- | --- | --- |
| RG-P1 | An authorized project administrator creates and updates the disposable fixture project with zero stated explicitly | Allowed; both reads show zero |
| RG-N1 | Write the account-level setting with a mode other than zero, and with no mode stated | Refused; still zero |
| RG-N2 | Create a project with a mode other than zero | Refused; no project exists afterwards |
| RG-N3 | Create a project with no mode stated | Refused; no project exists afterwards |
| RG-N4 | Update the fixture project to a mode other than zero | Refused; still zero |
| RG-N5 | Update the fixture project with no mode stated, or back to an inherited or default mode | Refused; still zero |
| RG-N6 | The adapter role attempts any retention or project write, including one that states zero | Refused |
| RG-N7 | A workload administrator tries to change, detach or replace the guardrail | Refused |

Rules for a valid result:

- **The refusal must come from the guardrail.** RG-N1 to RG-N5 use an identity that would otherwise be allowed to make the change, and the record names the rule that refused it. A refusal caused by a missing permission or an invalid request does not count.
- **No content is at risk.** The adapter route is closed, no model is called and project fixtures use a disposable project. RG-N1 touches the whole account, so it runs only before any real work, or on a repeat with every entry for that account suspended.
- **An attempt that succeeds is a failure.** The route stays closed, an authorized administrator restores zero, both levels are read again, and all fixtures are repeated after the guardrail is fixed.
- **An operation that a namespace does not offer** is recorded as `not offered` with its source, never as passed.
- **The result is bound** to the exact policy text, its attachment, the account, regions and date. It expires when any of these changes and at its review interval (placeholder: 90 days).

Passing shows that these attempts were refused on that date. It does not show protection from an administrator who can remove the guardrail, and RG-N7 does not test that person.

## 5. Build plan, after the first working version

**Pre-conditions for all M tasks:** B15 is done and the first version works; ADR 0023 and ADR 0024 are approved, which needs the [provider facts PF-01 to PF-11](../adr/0024-optional-enterprise-model-provider-bedrock.md#provider-facts-needed-before-acceptance) answered from public documentation first; an organization has asked for the provider; code safeguards from RM-07 are in place. M01 to M09 use local test servers and made-up credentials only, with no AWS account. M10 needs decisions from people. Checking a real account and running the guardrail fixtures in M10, and the live runs in M11, are the first steps that may contact AWS. Each of the three needs its own written authorization for the account and spending, and M11 also needs stage 1 of section 4. No live AWS call or spending is authorized now.

**Order:** M01 → M02 → M03 → M04 → M05 → M06 → M07 → M08 → M09 → M10 → M11 → M12.

Conventions follow PM-REV-021 and [ADR 0021](../adr/0021-test-traceability-tiers-engineering-acceptance.md). Test IDs are `M<task>-P<n>` and `M<task>-N<n>`. No task has been started.

### M01 — Provider contract and conformance suite

- **Creates:** `src/praxismesh/gateway/provider.py` (`ModelProviderPort`, neutral request, result and error kinds); `tests/conformance/provider/`; a fake second enterprise provider in the test tree; import rule.
- **Depends on:** B08, G03, W07, ADR 0023.
- **Tests:** M01-P1 local inference and the fake provider pass the same suite. M01-N1 a provider SDK import outside its adapter package fails the import check. M01-N2 a provider-specific field or unknown error kind crossing the port is rejected. M01-N3 a setting unsupported by an entry stops the catalogue from loading (PM-V15-03).
- **Done when:** the suite passes for both and no first-version behaviour changes.

### M02 — Adapter process, account and network route

- **Creates:** optional service unit and `praxis-provider` account; local socket; firewall additions; destination allowlist; `praxis doctor` checks; an approved network change record.
- **Interfaces:** the process is not installed by default. It reads the root-owned catalogue itself. The method of enforcing endpoint *names* is selected here and recorded.
- **Depends on:** M01, B07, O02.
- **Tests:** M02-P1 the adapter reaches the allowed test endpoint. M02-N1 `praxis`, `praxis-run`, `praxis-llm` and the owner account cannot use its route or socket, except `praxis` on the socket. M02-N2 any other destination is refused (PM-V03-03). M02-N3 a wrong-name, expired or untrusted certificate and a redirect are refused (PM-V07-02). M02-N4 removing the rules closes the route and raises an alert (PM-V03-07). M02-N5 a default install contains no adapter account, unit, rule or SDK. M02-N6 a route change without an approved record fails the doctor check (PM-V03-06).
- **Done when:** all tests pass on a fresh machine.

### M03 — Short-lived credential source

- **Creates:** credential source interface with workload role, identity federation and certificate-based role sources; least-permission policy template; redaction rules.
- **Interfaces:** `session() -> Session(expires_at)` in memory only; static keys are not accepted; default SDK credential search is disabled.
- **Depends on:** M02, G06.
- **Tests:** M03-P1 a made-up session is obtained and renewed. M03-N1 a static key in settings, environment or a home directory is refused or ignored (PM-V07-03). M03-N2 an expired or revoked session that cannot renew gives `credentials_unavailable`. M03-N3 credential canaries are absent from the runner, control plane, database, logs, prompts and export. M03-N4 a policy with a wildcard model, a wildcard location or an administrative permission fails the policy check (PM-V05-05). M03-N5 replacing the source credential makes the old one unusable (PM-V07-05). M03-N6 an adapter policy that allows any retention or project write, in either endpoint namespace, fails the policy check (PM-V05-05).
- **Done when:** all tests pass against a local session test server; permission names are verified against current documentation.

### M04 — Bedrock adapter

- **Creates:** `src/praxismesh/providers/bedrock/` for the Messages API endpoint; a verified feature comparison for both endpoints; dependency records; recorded synthetic replies.
- **Interfaces:** maps the neutral contract to the endpoint and nothing else. Before sending, it checks entry, organization, model, location and classification limit again. SDK retries are off.
- **Depends on:** M01, M02, M03, D06.
- **Tests:** M04-P1 the conformance suite passes against a local test server. M04-N1 an entry, model, endpoint or location absent from the catalogue is refused even when the control plane asks for it (PM-V15-03). M04-N2 content above the limit or of unknown class is not sent (PM-V06-02). M04-N3 one failed call causes exactly one request. M04-N4 malformed, truncated or oversized replies are rejected and carry no authority. M04-N5 a decision record missing provider, model, location or settings is rejected (PM-V10-02). M04-N6 core tasks complete with every optional provider feature switched off. M04-N7 an unreviewed or unpinned dependency fails the supply-chain check (PM-V09-03). M04-N8 a request that would use stored replies, conversations, files, batches or unapproved caching is refused, and every captured request carries the "do not store" setting where the endpoint has one (PM-V10-05). M04-N9 when the test server reports no region, the record says `not_reported` and never shows the source region as the processing region; a reported region outside the approved set gives `response_mismatch`, discards the reply and disables the entry (PM-V10-02, PM-V16-03). M04-N10 a request that names no project, or a project other than the approved one, is not sent (PM-V16-02).
- **Done when:** all tests pass and each line of the ADR 0024 feature list is marked confirmed, changed or removed, with source and date.

### M05 — Provider-hosted profile, drift and end of life

- **Creates:** second profile form in `profile.py`; qualification record revision; scheduled drift run; end-of-life field and alert.
- **Depends on:** M04, Q01, Q06, Q09, O02.
- **Tests:** M05-P1 a qualified provider entry serves a synthetic task. M05-N1 changing model identifier, endpoint kind, processing mode, API or adapter version refuses real tasks with `profile_unqualified`. M05-N2 a moving alias does not load. M05-N3 a different reported model gives `response_mismatch`, discards the reply and disables the entry. M05-N4 a drift run below the gates, or overdue, stops real tasks. M05-N5 an entry past its end-of-life date is refused, with no replacement chosen (PM-V02-07).
- **Done when:** all tests pass with the scripted provider.

### M06 — Money budget and hard stops

- **Creates:** `cost` reservation kind in the W03 ledger with integer minor units and currency; dated price table; organization day and month limits; status output.
- **Depends on:** M04, W03.
- **Tests:** M06-P1 worst-case cost is reserved and settled to actual use. M06-N1 concurrent calls near a limit never exceed it at the approved prices (PM-V17-02). M06-N2 a missing or expired price, or an unknown currency, denies the call. M06-N3 a lost reply stays charged. M06-N4 an agent cannot raise a limit. M06-N5 a provider bill that differs from the ledger beyond the tolerance raises an alert and closes the route.
- **Done when:** all tests pass on real PostgreSQL with concurrent clients.

### M07 — Location, retention and account checks

- **Creates:** `praxis provider check`, read-only; checks of processing mode, complete destination set, effective retention policy, stateful API storage, content logging, activity logging, role permissions and private endpoint use, each with its own dated result; a retention guardrail template with an offline policy check.
- **Interfaces:** `effective_retention(account, endpoint, region, project, model) -> Policy(value, level, explicit) | unknown`, called for the source region and once per region in the approved set, using `GetAccountDataRetention` and `GetProject` in both namespaces; `retention_modes(account, model) -> set | unknown`, for the exact model and account; `destinations(model, source, mode) -> set | unknown`. No result is copied from another endpoint, region or project.
- **Depends on:** M03, M04.
- **Tests:** M07-P1 a compliant made-up account passes. M07-N1 a missing processing mode, a region outside the transfer record, or global routing without explicit acceptance blocks the entry (PM-V16-03). M07-N2 provider content logging that is on without approval blocks the entry (PM-V10-05). M07-N3 disabled activity logging, a widened role or a missing expected private endpoint blocks the entry. M07-N4 an answer the check cannot obtain is `unknown` and blocks. M07-N5 a check older than its interval (placeholder: 24 hours) blocks new tasks. Retention (PM-V16-02, PM-V16-03): M07-N6 with zero required, a value that is inherited, default, unset or unreadable for the project in use blocks the entry, even when it currently resolves to zero. M07-N7 a project override that retains content blocks the entry although the endpoint and region setting is zero. M07-N8 a compliant setting on the other endpoint, or in only some regions of the approved set, blocks the entry. M07-N9 a model that cannot run with the required retention is denied, with no lower requirement and no other model used. M07-N10 a retention setting or project override changed after a passing check is reported as drift at the next check: new tasks are refused, a running task is suspended at its next call, an alert is raised, and changing it back does not reopen the entry without a new passing check. Separation (PM-V10-05): M07-N11 stateful storage on or unknown blocks the entry while retention and logging pass. M07-N12 content logging on without approval blocks it while retention and storage pass. Destinations (PM-V16-03): M07-N13 an unknown or incomplete destination set, or one with a region added or removed since approval, blocks the entry, including under global routing with a general "worldwide" acceptance. Prevention and eligibility (PM-V16-02, PM-V05-05): M07-N14 a request setting such as `store=false` does not make the retention check pass when the policy in force is not zero or is unknown. M07-N15 a model whose allowed modes do not include zero, or whose eligibility is missing, unknown or taken from its family, another version or another account, is denied. M07-N16 with zero required and the current value already zero, the offline policy check still fails a guardrail that leaves out one namespace, account-level writes, project creation, project update or the missing-mode case. M07-N17 with zero required, a guardrail record that is missing, expired or bound to a different policy text blocks the entry although every retention read shows zero. M07-N18 a failed read in one namespace gives `unknown`, even when the other namespace shows zero.
- **Evidence:** these tests use made-up accounts and give mock evidence only. The same check of the real account, and the guardrail fixtures RG-P1 and RG-N1 to RG-N7, happen in M10. Passing the offline policy check does not show that AWS enforces the policy.
- **Done when:** all tests pass; items that cannot be checked by machine are listed for signed confirmation in M10.

### M08 — Failure behaviour and containment

- **Creates:** mapping from error kinds to ADR 0024 results; alert kinds; `praxis provider disable`, joined to `praxis contain`.
- **Depends on:** M04, M06, G08, O10.
- **Tests:** M08-P1 a short outage recovers within the attempt limit. M08-N1 each error kind ends in its listed state and reason (PM-V17-05). M08-N2 during an outage no request reaches local inference, the fake provider, another region or the other endpoint (PM-V13-04). M08-N3 a timeout after sending is not retried. M08-N4 a fallback list crossing provider, location, routing mode or endpoint does not load. M08-N5 disabling the route ends the session and stops the next call, while local tasks continue (PM-V12-03). M08-N6 a canary item recorded as wrongly sent opens an exposure case (PM-V12-07).
- **Done when:** all tests pass under injected failures.

### M09 — Separation between organizations

- **Creates:** one adapter instance, service account, settings file and ledger scope per organization; two-organization fixture.
- **Depends on:** M02 to M08, I11.
- **Tests:** M09-P1 two made-up organizations each use their own entry. M09-N1 a task cannot use another organization's entry. M09-N2 one instance cannot read the other's credential, settings or logs. M09-N3 a session for the wrong AWS account is refused before any content is sent (PM-V05-02). M09-N4 exhausting or disabling one organization does not affect the other.
- **Done when:** all tests pass on a fresh machine.

### M10 — Supplier, transfer and activation record

- **Creates:** supplier record with the service terms on retention reconciled, transfer record, guardrail record (policy text, attachment, named administrators, fixture results), responsibility split, exit plan, verified prices and regions with source and date, and a switch-on checklist checked by `praxis provider enable`.
- **Interfaces:** `enable --stage qualification` and `enable --stage real` run only through `praxis-maint` and refuse unless every section 4 row for that stage has a current reference. The owner or the organization's authorized person answers: which data classes, which account, which location, which spending limit.
- **Depends on:** M07, M09; owner answer to OD-02; reviewer per OD-18 where required.
- **Tests:** M10-P1 a complete made-up record enables a test entry. M10-N1 removing any one required reference refuses activation (PM-V02-04). M10-N2 an expired supplier or location review closes the route (PM-V02-05). M10-N3 a local-only OD-02 setting refuses activation whatever else is present. M10-N4 activation by an agent, `praxis` or the owner's ordinary account is refused. M10-N5 an entry at the qualification stage is refused for any real task (PM-V15-03). M10-N6 `enable --stage real` is refused, for Public and Internal data as well, when the independent acceptance record is missing, comes from the requester, the builder or an AI agent, or is bound to another entry, adapter version or evidence set (PM-V11-01, PM-V11-03). M10-N7 mock evidence offered where real account or live evidence is required is refused, as is a record without an evidence kind (PM-V11-04). For an entry that requires zero retention: M10-N8 activation at either stage is refused when any guardrail fixture is missing, failed, expired or bound to another policy text, account or region (PM-V16-02). M10-N9 activation is refused when a guardrail administrator is also a workload administrator or the requester, or when no administrator is named (PM-V05-05). M10-N10 activation is refused when the service terms on retention are not reconciled, and no status or evidence text says that nothing is retained (PM-V02-04).
- **Done when:** all tests pass; the real record is complete and reviewed; the authorized read-only check of the real account has passed; where zero retention is required, the separately authorized guardrail fixtures have passed.

### M11 — Bounded live qualification

- **Creates:** one qualification record per entry, using synthetic fixtures only, in the organization's own account with an authorized spending limit.
- **Depends on:** M01 to M10; written authorization.
- **Tests:** the ADR 0020 gates, with latency and cost gates in place of host memory; the boundary suite with the adapter included; M11-N1 a credential or classification canary is absent from captured outbound requests. M11-N2 a region or model outside the role's permission is refused by AWS itself, not only locally. M11-N3 an authorized network interruption ends in the designed state.
- **Done when:** results are recorded, held-back fixtures used are marked disclosed, and actual cost is reconciled with the provider's bill.

### M12 — Evidence record

- **Creates:** a dated record of each section 4 row with its evidence, live results, verified provider facts, remaining gaps and residual risks.
- **Depends on:** M11.
- **Done when:** submitted for independent review. Submission closes no finding and does not permit any real work. Stage 2 opens only after the independent acceptance in row 16 is recorded.

## 6. Relation to findings

No status changes and no finding is added.

| Finding or risk | Relation |
| --- | --- |
| AI-01, AI-07, AI-11 | Role resolution keeps exact qualification and adds explicit approval and rollback per role |
| PA-08 | Provider identifiers stay out of core logic; proved by the conformance suite |
| PA-03, SE-03, SR-05, SR-07 | Governed external route, separate credential account, no crossing fallback |
| PCI-03, DP-03, DP-08 | Supplier, transfer, retention and location conditions before any disclosure |
| PR-08 | Money cost becomes measurable once a paid route exists |

## 7. Owner decisions

No entry is added to [PM-49](../OWNER_DECISIONS.md). The first-version change needs none, and OD-02 already covers sending text outside. Data classes, account, location and spending limit are asked in M10, when an organization actually wants the provider.

## 8. Scope challenge

- The Bedrock adapter is recorded but deferred. No first-version workflow needs it, and it brings supplier, transfer, network and cost controls with it.
- Not included: a second real provider, a LiteLLM service, automatic model discovery, automatic adoption, cross-provider failover, the older endpoint before a need is shown, per-scope role maps, and hosting PraxisMesh on AWS.
- Three role names are kept in the first version although they resolve to one local model, because the names cost nothing and prevent later caller changes.

## 9. Assumptions

1. ADR 0012, ADR 0014 to ADR 0016 and ADR 0020 hold.
2. OD-02 stays local only for the first version.
3. The provider statements in the request are current. Feasibility facts (PF-01 to PF-11) must be answered before ADR 0024 is accepted; the rest are verified in M04, M07 and M10.
4. Placeholders (session length, drift interval, check interval, guardrail review interval, end-of-life notice, attempt limit) are replaced by reviewed values.
5. Named control owners are still pending (BL-007).

## Related documentation

- [Model governance](../MODEL_GOVERNANCE.md)
- [Remediation plan](../REMEDIATION_PLAN.md)
- [Findings register](../FINDINGS_REGISTER.md)
- [Session continuity](../SESSION_CONTINUITY.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed design package requested in comment 8074962682; author-level, unreviewed |
| 0.2 | 2026-12-25 | Corrections from review comment 8075244674: evidence kinds per stage, independent acceptance before any real work, retention, storage and destination tests in M04 and M07, activation tests in M10, withdrawal and review role tests; corrections unreviewed |
| 0.3 | 2026-12-25 | Additions from review comment 8076363592: guardrail fixtures RG-P1 and RG-N1 to RG-N7, tests M03-N6, M04-N10, M07-N14 to N18 and M10-N8 to N10, service terms reconciliation, separate authorization for write attempts; unreviewed |
