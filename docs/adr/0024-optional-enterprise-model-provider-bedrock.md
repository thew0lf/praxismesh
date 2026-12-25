# ADR 0024: Optional enterprise model provider through a gateway adapter, starting with Amazon Bedrock

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0024 |
| Revision | 0.3 |
| Date | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; deferred until after the first version; bounded reviews of revision 0.1 in comment 8075244674 and of 0.2 in comment 8076363592; additions in 0.3 unreviewed; not approved |
| Packages | [RM-04](../REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access), with RM-05, RM-06, RM-08, RM-09 and RM-10 portions |
| Design package | [PM-REV-031](../reviews/2026-12-25-model-roles-bedrock-design-package.md) (switch-on controls, build tasks M01 to M12) |
| Source | Owner requirement relayed in comment 8074962682, part 2 |
| Builds on | [ADR 0023](0023-model-roles-single-catalogue.md), [ADR 0012](0012-minimal-single-host-topology.md), [ADR 0013](0013-deployment-portability-contract.md), [ADR 0015](0015-governed-agent-execution-tool-model-access.md), [ADR 0016](0016-task-state-approval-effect-reconciliation.md), [ADR 0020](0020-ai-qualification-independent-review.md) (all Proposed); [ADR 0005](0005-model-governance.md) (approved direction) |

Status: Proposed

## Context and requirements

The owner asked that an organization be able to run Claude and other approved models in its own Amazon Web Services (AWS) account through Amazon Bedrock. ADR 0015 already defines external catalogue entries that cannot load while [OD-02](../OWNER_DECISIONS.md) is local only. This record decides how such a provider is attached, where its credentials live and what must be true before it is used.

**Provider facts in this record are mostly not verified.** The [Bedrock page named in the request](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock) was not opened while writing. The exception is a small set of retention and routing facts that the reviewer checked on 2026-12-25 and reported in comments 8075244674 and 8076363592, from the [AWS data retention page](https://docs.aws.amazon.com/bedrock/latest/userguide/data-retention.html) and the [AWS article on enforcing zero data retention](https://aws.amazon.com/blogs/security/enforce-zero-data-retention-on-amazon-bedrock-with-bedrock-projects-and-service-control-policies/):

- Retention settings are specific to an endpoint and a region. Projects can override them, and models have their own defaults.
- With cross-region processing, retained data can be placed in the destination regions.
- IAM (AWS Identity and Access Management) policies and AWS organization service control policies (SCPs) can restrict which retention mode may be set. To be complete, the restriction must cover both endpoint namespaces, and project creation and update as well as account-level writes.
- `GetAccountDataRetention` and `GetProject` read the settings in both namespaces, and a project can be configured explicitly.
- A model lists its allowed retention modes (`allowed_modes`). Eligibility for zero data retention depends on the account and the model.
- Source-region retention is documented for cross-region inference, in the AWS article.
- State kept by API features is separate from the retention setting. `store=false` on the Responses API is not enough for zero data retention.
- Some versions of the AWS documentation state a service-terms exception to zero retention.

These facts are recorded on the reviewer's report; the pages were not opened for this revision. Facts the architecture depends on are listed under [provider facts needed before acceptance](#provider-facts-needed-before-acceptance). Prices, model and region lists and exact permission names change often and stay build-time checks in M04, M07 and M10. The design treats an unknown answer as "not allowed".

**This record is deferred and holds nothing else back.** Its open provider facts and its qualification block only this record and tasks M01 to M12. Review of the first version, of ADR 0023 and of the RM-02 to RM-12 packages does not wait for them.

**Requirements this decision must meet:**

1. Off by default and absent from the first version. Local inference stays the default. OD-02 still decides whether anything may leave the computer.
2. All calls go through the existing gateway, catalogue, classification, budget and qualification checks.
3. Credentials are short-lived, come from an IAM role with least permission, and never reach the runner, the model, a prompt, the database, a log or an export.
4. The organization chooses where its data is processed, and a broader location is never chosen silently.
5. If the provider is unavailable, work stops with a clear reason. It never moves to another provider, region, routing mode or endpoint.
6. AWS names and types stay inside the adapter; the same contract admits other enterprise providers.
7. The core never depends on a feature that Bedrock lacks.

**Findings and risks touched, none closed or re-assigned:** PA-03, PA-08, SE-03, PCI-03, DP-03, DP-08, PR-08, SR-05, SR-07.

## Security, privacy, compliance and licensing impact

The controls that must pass before switch-on are in [PM-REV-031 section 4](../reviews/2026-12-25-model-roles-bedrock-design-package.md#4-controls-that-must-pass-before-the-adapter-is-switched-on). Every one is mandatory before real work uses this route, regardless of operating mode; an earlier stage allows synthetic qualification tasks only. Provider certifications do not transfer to PraxisMesh, and no compliance is claimed.

| Trust boundary | Enforced by | What crosses it |
| --- | --- | --- |
| Control plane to adapter | Local socket open only to the `praxis` account; adapter re-checks the root-owned catalogue | A neutral request for one approved entry |
| Adapter to AWS | Host firewall for the adapter account only, verified TLS, IAM role limited to approved models and locations | Minimized, classified context; the model reply |
| Organization to organization | One AWS account and one adapter instance per organization | Nothing |
| Runner to AWS | No network (ADR 0015) and no credential | Nothing |

**Residual risks**

- Once text is sent, the provider's terms and the organization's AWS settings govern it. Local deletion cannot recall it.
- A provider snapshot identifier cannot be checked like a file digest. Reply checks and repeated fixture runs detect some changes, not all.
- AWS administrators of the organization can change logging, permissions or network settings outside PraxisMesh. Checks detect this at the next check, not instantly.
- The [preventive retention guardrail](#preventive-retention-guardrail) stops ordinary and workload administrators from loosening retention. It gives **no protection from an administrator who can change or remove the guardrail itself**. If that happens between two checks, content sent in that time may be kept by the provider and cannot be recalled.
- "Zero retention" here means the configured setting. The provider's service terms may allow exceptions, so PraxisMesh must not state or show that nothing is ever kept.
- The region that actually processed a request may not be reported. PraxisMesh can then show only the approved set of regions, not the actual one.
- A credential for obtaining short-lived sessions still has to exist on a host outside AWS. It is limited to that one use.

**Licensing:** the AWS software development kit (SDK) and its dependencies need [PM-33](../LICENSE_GOVERNANCE.md) review. It is installed only with the optional adapter, so the open-source core has no proprietary dependency.

## Alternatives and qualification

Scored qualitatively; nothing has been measured.

### How the provider is attached

| Criterion | A1 Adapter inside the control-plane process | **A2 Small adapter process under its own account, part of the gateway (recommended)** | A3 LiteLLM proxy service | A4 Callers use the AWS SDK |
| --- | --- | --- | --- | --- |
| Credential exposure | Same process as the database and broker | Only the adapter account can read it | Proxy holds it, with a wider feature set | Spread across callers |
| Network | Opens a route for the control plane | Only the adapter account gets a route | Only the proxy gets a route | Any caller |
| AWS types contained | By import rule only | By process and import rule | Behind another project's types | No |
| Added parts | SDK in the core | One optional process and socket | A service with many unused providers; licence and version to review | None |
| Decision | Reject | Adopt | Reconsider when three or more providers are in use | Reject |

This revisits option M2 (LiteLLM) in ADR 0015, which was to be reconsidered with the first external provider.

### Endpoint

| Criterion | **E1 Messages API endpoint, `bedrock-mantle` (preferred, as requested)** | E2 `bedrock-runtime` (alternative) |
| --- | --- | --- |
| Request shape | The Messages API shape, so a direct-API adapter could share most of the mapping (to verify) | AWS-specific invocation shapes (to verify) |
| Models | Which approved models and vendors it serves is to verify | Expected to be the route for models E1 does not serve (to verify) |
| Identifiers, permissions, logging, private networking | To verify separately | To verify separately; may differ from E1 |
| Retention settings | Specific to this endpoint and region (reviewer-checked) | Specific to this endpoint and region; a result for E1 says nothing about E2 |

The endpoint kind is part of the entry and its qualified profile. Moving an entry between E1 and E2 is therefore a new entry with its own qualification, never a runtime switch. E2 is built only when an approved model or a mandatory control needs it.

### Credentials

| Option | Decision |
| --- | --- |
| **K1 Short-lived session from an IAM role.** On an AWS host: the host's workload role. Elsewhere: federation from the organization's identity provider, or certificate-based role access (IAM Roles Anywhere). Availability to verify | Adopt |
| K2 Interactive sign-in by a person, giving a time-limited session | Allowed for the synthetic qualification in M11 only; unsuitable for unattended work |
| K3 Long-lived Bedrock API keys or IAM user access keys | Not the default. The first adapter does not accept them; allowing one would need a new decision with a stated reason and expiry |

## Decision and consequences

**Recommended:** A2 with E1 and K1.

```mermaid
flowchart LR
  LOOP["Agent loop"] --> GW["Gateway: role, catalogue, classification, budget"]
  GW -->|"default"| LLM["Local inference"]
  GW -. "off by default" .-> AD["Provider adapter: own account, own credential"]
  AD -. "verified TLS" .-> BR["Bedrock in the organization's AWS account"]
  RUN["Runner: no network, no credential"]
  LOOP --> RUN
```

### Provider contract

- `ModelProviderPort`: `describe()`, `complete(request) -> result | ProviderError`, `check() -> findings`. Local inference and every enterprise provider implement it.
- The neutral request holds: entry, messages, tool definitions, maximum output, the settings in the qualified profile, deadline and reservation reference.
- The neutral result holds: content, tool-call proposals, stop reason, usage, requested and reported model identifiers, processing location as reported or `not_reported`, and provider request reference.
- Error kinds: `unavailable`, `throttled`, `timeout_outcome_unknown`, `credentials_unavailable`, `access_denied`, `model_unavailable`, `invalid_request`, `response_mismatch`, `content_refused`.
- Catalogue terms are neutral as well: `processing.mode` (`single_region`, `geography`, `global`), `processing.source`, `processing.locations` (the complete approved destination set), `retention.required` (`zero` or a stated period), `credential_ref`, `endpoint_ref`, `retention_ref`, `supplier_ref`, `transfer_ref`, `organization`.
- AWS account numbers, role names, region codes and endpoint names live only in a root-owned adapter settings file, referenced by name. Evidence may hold them as opaque text ([ADR 0023](0023-model-roles-single-catalogue.md#proposed-amendments)).
- A setting the model does not accept is an error when the catalogue loads. It is never dropped or changed silently.

### Credentials and permissions

- Only the adapter account can use the credential source. The SDK's search for other credential locations is disabled, so an owner's personal AWS sign-in is never picked up.
- The role may only invoke the listed models at the chosen endpoint and location, plus the read-only calls M07 needs. It cannot enable or subscribe to models, write any retention or project setting in either endpoint namespace, change logging, manage keys or permissions, or create API keys. The retention reads are `GetAccountDataRetention` and `GetProject`; how far they can be limited to one project is part of qualification. Other exact permission names are *to verify*.
- Sessions use the shortest practical lifetime (placeholder: one hour) and exist in memory only. An expired session that cannot be renewed stops work.

### Location, retention and logging

| Routing | Where a request may be processed | Rule |
| --- | --- | --- |
| Single region | The chosen region | Default |
| Geographic | Any region the provider lists in that geography | Needs a transfer record approving the complete destination set, for processing and for retained data |
| Global | Any region the provider uses for global routing | Refused unless the complete destination set is known and a transfer record approves every region in it. A general acceptance of "worldwide" is not enough. Never for data with a location restriction |

- An entry without a stated routing mode does not load. If a model is offered only with broader routing, it is unavailable to an organization that has not accepted that routing.
- **Complete set:** the destinations the provider currently publishes for the exact model, source region and routing mode must equal the approved set. An unknown, incomplete, added or removed region blocks the entry until the transfer record is reviewed again.
- **Actual region:** the region of the endpoint that was called is recorded as the *source*. It is never recorded or shown as the place where processing happened. The actual region is recorded only when the provider reports it for that request; otherwise the record says `not_reported` with the approved set. A reported region outside the set gives `response_mismatch`, disables the entry and opens an exposure case.
- Storage of logs and the location of support access are recorded separately, because processing location alone does not settle residency.

**Effective retention policy.** The entry states the retention it requires. The starting value is `zero`; a longer period needs a supplier record that accepts that exact period. Before use, M07 resolves and records the policy that is in force for the exact account, endpoint, region, project and model:

1. Read each level separately: the endpoint and region setting, the project override and the model default. A result for one endpoint or region is never applied to another.
2. When zero retention is required, zero must be set explicitly for the project the adapter uses. An inherited, default, unset or unreadable value is refused, even if it would currently resolve to zero, because a later change elsewhere could alter it unnoticed. Every request names the approved project; a request without a project, or with another one, is not sent.
3. A model that needs or defaults to retention that cannot be set to the required value is incompatible. The model's allowed modes and its zero-retention eligibility are checked for the selected model and account. They are never inferred from the model family, another version or another account. If the answer is no or unknown, the entry is denied; the requirement is not lowered and no other model is chosen.
4. For cross-region routing, the check covers the source region and every region in the approved set. The AWS article documents source-region retention, but every region must still comply until its exact effect on the chosen endpoint and routing mode is confirmed in qualification.
5. The check is repeated at its interval and after any known change. A difference from the recorded policy is drift: new tasks are refused, running tasks are suspended at their next call and the owner is alerted. Returning to the earlier value needs a new passing check.
6. Where zero is required, the preventive guardrail below is mandatory as well. A check only finds a change after it has happened, so a passing check never replaces the guardrail, and the guardrail never replaces the check.

#### Preventive retention guardrail

An entry that requires zero retention cannot be activated, even for synthetic qualification, unless AWS itself refuses a change that would loosen retention. The organization sets this up in its own account; PraxisMesh supplies a policy template, checks it and never holds permission to change it.

| Part | Requirement |
| --- | --- |
| Mechanism | A deny rule on the retention mode. An SCP applied from outside the workload account is preferred, because the workload account's administrators cannot remove it. An IAM-only restriction is acceptable only if the people it restricts cannot change it. |
| Namespaces | Both endpoint namespaces, for E1 and for E2, including the one PraxisMesh does not use |
| Account writes | Any account-level write of a mode other than zero is denied, in every region |
| Project writes | Creating or updating a project with a mode other than zero is denied, so a project override cannot loosen the account setting |
| Missing mode | A retention or project write that does not state a mode is denied, not treated as harmless. A return to an inherited or default mode is denied in the same way. If this also blocks an unrelated project change, that change must state zero again |
| Separate administration | The people and roles that can change or detach the guardrail are named. They are not the workload administrators, the adapter role or the requester, and they sign in with multiple factors. A guardrail change is approved and recorded before it is made |
| Evidence | A dated record of the exact policy text, where it is attached and who administers it, plus [refused attempts in the real account](../reviews/2026-12-25-model-roles-bedrock-design-package.md#guardrail-fixtures) |
| Change or removal | A guardrail that is changed, detached, unreadable or past its review date counts as drift under rule 5. The fixtures must pass again before the entry is used |

*To verify in qualification:* the exact namespace, action and condition names, how a missing mode is evaluated, and which accounts an SCP does not bind. In particular, the workload account must be one that the SCP does bind. If the guardrail cannot cover every part above, zero cannot be required reliably and the entry is not activated.

**Limit of the claim.** The guardrail protects against mistakes and against administrators it binds. It does not protect against anyone able to remove it, and it does not change what the provider's service terms allow. Before activation, the supplier record must reconcile those terms, including any exception to zero retention, for the exact account, endpoint and model. Documents, status output and evidence say "zero retention configured", never "nothing is retained".

**Four separate questions.** Passing one says nothing about the others:

| Question | Rule |
| --- | --- |
| Does the provider retain request and reply content? | Effective retention policy and preventive guardrail above |
| Does an API feature keep state, such as stored replies, conversations, files, batches or caches? | Not used. The adapter sends the explicit "do not store" setting where one exists, but that setting alone (for example `store=false` on the Responses API) is never evidence of zero retention. An endpoint that stores by default without a way to switch it off is refused. Prompt caching stays off unless the supplier record shows that it meets the same retention and location rules |
| Does invocation logging copy content to the organization's own storage? | Off, or approved and bounded, as described below |
| Do abuse monitoring or human review keep or expose content? | Stated in the supplier record; unknown means blocked |

- Before use, the supplier record states for the exact account, endpoint and model: retention period, use for training, human review and abuse monitoring, subprocessors, deletion and any service-terms exception to zero retention. Unknown means blocked ([PM-23](../PRIVACY_DATA_PROTECTION.md)).
- Provider-side logging of prompts and replies stays off. If the organization must have it, it goes to storage in its own account and region, encrypted, access-limited, with a retention period and a deletion path, and is treated as the same classification as the content.
- AWS activity logs (who called what, without content) are enabled in the organization's account. PraxisMesh stores its usual decision record and no raw prompts.
- Highest classification per entry starts at Internal. Confidential needs its own approval. Restricted data, credentials and payment data are never sent.

### Networking

- Only the adapter account gets an outbound route; `praxis`, `praxis-run` and `praxis-llm` keep none.
- A private endpoint in the organization's network is preferred when the host can reach one. Its availability for each endpoint and region is *to verify*.
- Otherwise the adapter uses the public endpoint through a destination allowlist, covering only the inference and session endpoints. A host firewall filters addresses, not names, so M02 must show how the name restriction is enforced.
- Certificate and name checks cannot be disabled, and redirects are refused.

### Organization separation

One organization has its own AWS account, role, adapter instance, service account, settings, budget and logs. A catalogue entry belongs to exactly one organization, and the gateway checks it against the task's tenant. No credential or entry is shared. PraxisMesh never pools several clients in one provider account.

### Budget and hard stops

- The hard stop is local. Before sending, W03 reserves the worst-case cost: input size plus maximum output, at a dated price table approved with the entry. Missing or expired prices deny the call. Limits apply per task, per day and per month for the organization.
- An unanswered request stays charged, as W03 already requires. SDK automatic retries are off, because a hidden retry could be billed without a reservation.
- AWS budget alerts are a second warning. They can lag behind use and are not the hard stop (to verify).
- Reaching a limit suspends the task with `budget_exhausted`. Raising a limit is a human action through `praxis-maint`.

### Model access and qualification

- Model access is enabled by the organization's AWS administrator, accepting any vendor terms. PraxisMesh cannot request it.
- Each entry passes the ADR 0020 suites through the real route. Its profile replaces checkpoint, quantization, chat template and runtime digests with: provider, endpoint kind, exact model identifier, processing mode, adapter version and API version. The host-memory gate is replaced by latency and cost gates.
- A reported model identifier that differs from the expected one gives `response_mismatch`: the reply is discarded and the entry stops serving. If the endpoint does not report one, that gap is stated in the qualification record.
- A small fixture subset is repeated on a schedule (placeholder: weekly) to detect drift. A result below the gates is a qualification failure: real work is refused with `profile_unqualified` until the entry is fully requalified. It does not set the entry to `withdrawn` and selects no other entry ([ADR 0023](0023-model-roles-single-catalogue.md#terms)).
- Provider end-of-life dates are recorded and raise an alert (placeholder: 90 days before). A retired model stops; it is not replaced automatically.
- Held-back fixtures sent to a provider count as disclosed and are replaced before the next selection.

### Failure behaviour

| Condition | Result |
| --- | --- |
| Unavailable or throttled, no reply started | At most three attempts to the same endpoint, each newly reserved and rechecked, then suspend with `provider_unavailable` or `provider_throttled` |
| Timeout or connection lost after sending | No automatic retry; reservation stays charged; suspend with `provider_outcome_unknown` |
| Credential expired or access denied | Suspend with `provider_credentials_unavailable` or `provider_access_denied`; owner alert |
| Model removed or retired by the provider, or model or region mismatched | Suspend with `provider_model_unavailable` or `provider_response_mismatch`; entry disabled; no other entry is selected |
| Account, retention, guardrail, storage or destination check failed, stale or unknown | Refuse new tasks; suspend running tasks at the next call with `provider_policy_unverified`; owner alert |
| Provider refuses the content | Step fails and is recorded; it is not sent elsewhere |

A person may choose another qualified entry through a reviewed catalogue change, including the local one, after the usual checks. A fallback list that crosses provider, location, routing mode or endpoint does not load.

### Features the core must not depend on

The core uses only: messages, client-side tool definitions, a stop reason and usage counts. The list below is a **starting checklist, not a verified comparison**. M04 confirms each line against current documentation for both endpoints and records the result.

| Direct-API feature that may be missing or different on Bedrock (to verify) | PraxisMesh position |
| --- | --- |
| Server-run tools: web search, web fetch, code execution | Not used; tools run through the PraxisMesh catalogue |
| Provider-hosted tool connections (Model Context Protocol connector), agent or skill hosting | Not used; ADR 0015 keeps dispatch local |
| File storage service | Not used; context is sent in the request |
| Stored replies or server-side conversation state | Not used; each request carries its own context and is sent with storage switched off |
| Message batches in the direct-API form | Not used; may be an adapter optimization later |
| Model listing service | Not used; the catalogue is the list |
| Usage, cost and administration services | Not used; the W03 ledger is authoritative |
| Token counting before a call | Optional; otherwise a conservative local estimate is reserved |
| Prompt caching, structured output, reasoning settings, beta features | Optional entry capabilities in the profile; absence must not break a task |
| Same-day availability of new models | Not assumed; an entry exists only after qualification |

### Provider facts needed before acceptance

The recommendation holds only if these facts are true. Each needs an answer from public provider documentation, with source, date and reader, before this record is accepted. Reading documentation needs no AWS account, call or spending. None is a test result.

"Documented" means the reviewer found the documentation answer; the named remainder is still to be shown in qualification. Two facts are checked, two are documented with a remainder, one is partly documented and six are open.

| ID | Fact | Status on 2026-12-25 | If the answer is no or stays unknown |
| --- | --- | --- | --- |
| PF-01 | E1 accepts short-lived IAM role sessions, and permission can be limited to chosen models, endpoint and locations | Open; exact IAM capability not verified in the review | K1 with E1 is not feasible; compare E2 again |
| PF-02 | Retention settings are endpoint- and region-specific, with project overrides and model defaults | Checked by the reviewer; sources above | Not applicable |
| PF-03 | The value in force at each level can be read with read-only permission, and zero can be set explicitly per project | Documented (comment 8076363592): `GetAccountDataRetention` and `GetProject` in both namespaces, and explicit project configuration. Remainder for M03, M07 and M10: exact resource scoping | Zero cannot be shown; no activation where zero is required |
| PF-04 | It can be determined which models are incompatible with zero retention | Documented (comment 8076363592): each model's `allowed_modes`, with eligibility specific to account and model. Remainder for M07 and M10: the selected model and account, never inferred from the family | Treat the model as incompatible |
| PF-05 | Every feature of the endpoint that keeps state is documented and can be left unused or switched off | Open; full feature inventory missing. Known so far (comment 8076363592): `store=false` on the Responses API alone is not enough for zero retention | The endpoint is refused |
| PF-06 | Cross-region processing can place retained data in destination regions | Checked by the reviewer; sources above | Not applicable |
| PF-07 | The complete destination set is published for each routing mode, and it is documented which region's retention setting applies | Partly documented (comment 8076363592): the AWS article documents source-region retention. Still open: the complete destination list | Only single-region routing is possible |
| PF-08 | Whether the reply or an activity record reports the actual processing region | Open | The record stays `not_reported`; the design still holds |
| PF-09 | What invocation logging covers for E1, and that its state can be read | Open | Logging cannot be shown to be off; the endpoint is refused |
| PF-10 | The host can reach E1 through a private endpoint, or through a public name that can be allowlisted | Open; private networking not verified in the review | M02 has no enforceable route; the adapter is not feasible |
| PF-11 | E1 returns usage counts, a stop reason and client-side tool calls | Open | The core contract or W03 settlement cannot be met; compare E2 again |

Build-time checks that may stay open at acceptance: which models are offered in which regions, the members of a destination set on a given day, prices, quotas, end-of-life dates and exact permission names. They are still checked before activation.

### Proposed amendments

These take effect only if this record is approved. Earlier texts are unchanged apart from a pointer.

| Record | Proposed amendment |
| --- | --- |
| [ADR 0005](0005-model-governance.md) | No conflict. "Unauthorized fallback" is made explicit: no fallback across provider, location, routing mode or endpoint |
| [ADR 0012](0012-minimal-single-host-topology.md) | The external route becomes an optional adapter process under its own account, outside the control-plane process. The first version keeps its five processes |
| [ADR 0013](0013-deployment-portability-contract.md) | No conflict with hosting: using Bedrock does not make AWS a hosting profile, and OCI stays the next hosting provider. The identifier exception is in ADR 0023 |
| [ADR 0015](0015-governed-agent-execution-tool-model-access.md) | M2 (LiteLLM) is revisited and not chosen. The adapter, as well as the broker, may hold one credential of its own; the endpoint rule admits the adapter socket for an activated external entry; entries gain processing mode, organization and price reference |
| [ADR 0020](0020-ai-qualification-independent-review.md) | A second profile form for provider-hosted models, latency and cost gates instead of host memory, scheduled drift checks |

**Consequences**

- An organization gains a governed route to stronger models at the cost of an AWS account, supplier and transfer work, running costs and one more process to operate.
- Without the adapter, nothing changes: no SDK, credential, account or network route exists.
- The contract is proved by a second, fake provider in tests. No second real provider is promised.

**What would change the recommendation**

| Evidence | Change |
| --- | --- |
| E1 lacks an approved model, private networking or a mandatory log control (M04, M07) | Use E2 for the affected entries |
| No acceptable short-lived credential source exists for the organization's host | Do not activate; host PraxisMesh where a workload role is available |
| The organization cannot apply a complete, separately administered retention guardrail | Do not activate any entry that requires zero retention |
| Three or more external providers are in use | Compare the adapters with LiteLLM again |

## Implementation and verification

Build tasks M01 to M12 are in [PM-REV-031 section 5](../reviews/2026-12-25-model-roles-bedrock-design-package.md#5-build-plan-after-the-first-working-version), after the first working version. Nothing here authorizes an AWS account, spending, credentials, product code or external model use.

Before approval: an answer to every open or partly documented [provider fact](#provider-facts-needed-before-acceptance), independent review, approval of ADR 0023 and the ADRs it builds on, individual control reconciliation for this route, and the RM-08 gates in [PM-46](../REMEDIATION_BLOCKERS.md) (BL-004 to BL-008). Switch-on additionally needs an owner answer to OD-02 that permits it, and activation for any real work needs independent acceptance of the boundary evidence.

## Related documentation

- [Model governance](../MODEL_GOVERNANCE.md)
- [Privacy and data protection](../PRIVACY_DATA_PROTECTION.md)
- [Security risk register](../SECURITY_RISK_REGISTER.md)
- [Owner decisions](../OWNER_DECISIONS.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed optional enterprise provider decision requested in comment 8074962682; unreviewed |
| 0.2 | 2026-12-25 | Corrections from review comment 8075244674: explicit effective retention policy, stateful storage separated from logging, complete destination set, no inferred region, provider facts needed before acceptance; corrections unreviewed |
| 0.3 | 2026-12-25 | Additions from review comment 8076363592: mandatory preventive retention guardrail with separate administration, explicit project on every request, model- and account-specific eligibility, service-terms limit on zero retention claims, updated PF-03, PF-04, PF-05 and PF-07, deferral does not block other reviews; unreviewed |
