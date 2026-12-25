# ADR 0023: Model roles and one catalogue, with no model version in design, configuration or prompts

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0023 |
| Revision | 0.2 |
| Date | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; bounded review of revision 0.1 in comment 8075244674; corrections in 0.2 unreviewed; not approved |
| Packages | [RM-02](../REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability), [RM-04](../REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access), [RM-10](../REMEDIATION_PLAN.md#rm-10--ai-qualification-and-independent-engineering-review) |
| Design package | [PM-REV-031](../reviews/2026-12-25-model-roles-bedrock-design-package.md) (controls, build plan) |
| Source | Owner requirement relayed in comment 8074962682, part 1 |
| Builds on | [ADR 0005](0005-model-governance.md) (approved direction); [ADR 0012](0012-minimal-single-host-topology.md), [ADR 0015](0015-governed-agent-execution-tool-model-access.md), [ADR 0020](0020-ai-qualification-independent-review.md) (all Proposed) |

Status: Proposed

## Context and requirements

The owner asked on 2026-12-25 that the product not be tied to a specific model version. [PM-07](../MODEL_GOVERNANCE.md) already requires a versioned catalogue and says defaults are not hard-coded role identities. ADR 0015 (G03) and ADR 0020 (Q01) define catalogue entries, exact profiles and qualification records. What is missing is the layer between the code and an entry: today a gateway request names a model, so adopting another model could mean changing callers.

**Requirements this decision must meet:**

1. Code, design documents, configuration other than the catalogue, prompts and API requests name a *model role*, never a model or version.
2. One catalogue maps each role to a provider and model. Adopting a model is a reviewed catalogue change, not a code change.
3. A role can follow the newest approved model of a family, or be held on one model.
4. Every task and piece of evidence records the exact provider, model identifier and settings that ran.
5. A newly resolved model passes ADR 0020 qualification before real work, and the previous one stays available for rollback.
6. Local checkpoints stay pinned by digest.
7. Following the newest model is done by the catalogue itself. The request states that Claude API model identifiers are pinned snapshots and that no API alias always follows the newest model ([source named in the request](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions)). The page was not opened while writing this record; the statement is *to verify* at build time. The design is safe either way, because it never relies on an alias.

**Findings and risks touched, none closed or re-assigned:** AI-01, AI-07, AI-11, SR-05.

## Security, privacy, compliance and licensing impact

Subcontrols and tests are in [PM-REV-031 section 2](../reviews/2026-12-25-model-roles-bedrock-design-package.md#2-controls). This decision refines how PM-C15-03, PM-C04-02, PM-C04-05, PM-C05-05, PM-C09-06, PM-C10-02 and PM-C11-04 are met; it waives none. No compliance is claimed.

**Trust boundary:** the catalogue is root-owned and changed only through `praxis-maint` (ADR 0015). Model output, prompts, repository content and task requests cannot name a model, change a role or approve an entry.

**Residual risk:** a provider-hosted model can be pinned only by the provider's identifier. That is the provider's promise, not a digest PraxisMesh can check. [ADR 0024](0024-optional-enterprise-model-provider-bedrock.md) adds compensating checks. No external entry can load while [OD-02](../OWNER_DECISIONS.md) is local only.

**Licensing:** no new dependency. Each checkpoint still needs its D09 model record.

## Alternatives and qualification

Scored qualitatively; nothing has been measured.

| Criterion | **C1 Roles, families and pinned entries in one catalogue; a role moves only by a reviewed change (recommended)** | C2 Callers name a model, updated in configuration | C3 Provider or registry aliases such as "latest" | C4 Separate alias service or proxy |
| --- | --- | --- | --- | --- |
| No version outside the catalogue | Yes | No: versions spread to every caller | Yes | Yes |
| Exact record of what ran | Yes: the entry is pinned | Yes | No: the target can change without notice | Depends on the service |
| Qualification before real work | Enforced: only approved entries are resolved | Enforced per name | Cannot be enforced: a new model could arrive unqualified | Needs a second policy store |
| Rollback | Hold the role on the previous entry | Edit every caller | Not under project control | Possible |
| Added parts | A few fields and one pure function | None | None | One more service |

## Decision and consequences

**Recommended:** C1.

### Terms

- **Model role** (`primary`, `fast`, `review`): what callers ask for. This is a routing name. It is not an agent identity ([PM-03](../AGENTS.md)) or an access-control role ([ADR 0014](0014-identity-scope-ownership-isolation.md)); an agent role such as Forge is configured to use a model role.
- **Family:** an ordered list of entries, oldest to newest. The order is written by a person in a reviewed change. It is never derived from names, version strings, dates or a provider listing.
- **Entry:** one pinned model with its provider, limits, profile and qualification record.
- **Policy:** `hold` keeps a role on one entry; `follow` names one family and moves when a newer entry in it is approved.
- **Current entry:** the one entry a role resolves to, written in the catalogue. Only a reviewed change moves it.
- **Entry state:** `candidate` (qualification tasks only), `approved` (may serve real work if qualified) or `withdrawn` (serves nothing).

Withdrawal and qualification failure are different events:

| | Intentional withdrawal | Qualification failure |
| --- | --- | --- |
| Cause | A person decides the entry must not be used | A changed profile, a failed or missing record, a pending boundary run or a digest mismatch |
| Entry state | `withdrawn` | Stays `approved` |
| Reason shown | `entry_withdrawn` | The existing check reason, such as `profile_unqualified` |
| Effect on roles whose current entry it is | Suspended | Real work refused |
| How work resumes | Only a reviewed role transition to another qualified entry | The same entry passes its checks again, or a reviewed role transition |
| Older entry used automatically | Never | Never |

### One catalogue for "follow the newest" and "pinned digest"

Following decides *which entry*; the pin decides *exactly what that entry is*. They never compete, because a family can contain only pinned entries. The example is illustrative; every value in angle brackets is a placeholder.

```yaml
# config/models.yaml: the only file that may contain a model identifier
roles:
  primary: { policy: follow, family: local-code, current: local-code-b }
  fast:    { policy: follow, family: local-code, current: local-code-b }
  review:  { policy: follow, family: local-code, current: local-code-b }
families:
  local-code: [local-code-a, local-code-b, local-code-c]   # oldest to newest
entries:
  local-code-a:
    state: approved                  # previous entry, kept installed for rollback
    provider: local
    model: "<publisher model name>"
    pin: { kind: digest, value: "sha256:<checkpoint digest>" }
    profile: "<profile digest>"
    qualification_record: "<record digest>"
  local-code-b:
    state: approved                  # newest approved and current for all three roles
    provider: local
    model: "<publisher model name>"
    pin: { kind: digest, value: "sha256:<checkpoint digest>" }
    profile: "<profile digest>"
    qualification_record: "<record digest>"
  local-code-c:
    state: candidate                 # newer, but not used for real work yet
    provider: local
    model: "<publisher model name>"
    pin: { kind: digest, value: "sha256:<checkpoint digest>" }
```

The remaining entry fields of ADR 0015 (licence reference, highest classification, task kinds, context limit and others) still apply and are omitted here. A provider-hosted entry uses `pin: { kind: provider_snapshot, value: "<exact provider model id>" }`; a moving alias is refused.

### Resolution rule

1. A role resolves to its `current` entry and to nothing else, under both policies. If that entry is not `approved`, the call is denied; for a withdrawn entry the reason is `entry_withdrawn` and the role is suspended.
2. `follow` differs from `hold` only at approval: approving a newer entry of the family moves `current` of each following role to it, in the same reviewed change. Withdrawing an entry never moves `current`, so withdrawing the active entry cannot select an older one.
3. The normal ADR 0015 and ADR 0020 checks then run on that one entry: digest, limits, qualified profile and boundary suite. If a check fails, work is refused with the existing reason. The resolver **never slides back** to an older entry, because that would be a hidden fallback.
4. Resolution is a pure function of the catalogue revision. It makes no network call and does not look for new models.
5. The catalogue does not load if `current` is missing, names an unknown entry or one outside the followed family, or if a following role has a newer `approved` entry than its `current`. An entry that is `current` for a role cannot be deleted from the catalogue; removing it from the file is not a way to withdraw it.
6. A task records its resolution at admission and keeps it until it ends. A newly approved entry is used from the next task. A withdrawal or a tighter limit still applies at the next call of a running task, which is suspended. That task never continues on another entry: after a role transition it is cancelled or submitted again as a new task, which resolves again.
7. Before the next admission, a role whose current entry is withdrawn admits no real task. No request reaches any entry until a reviewed transition names one.
8. Past resolutions stay as recorded. A withdrawn entry keeps its identifier, pin, profile and qualification record in the catalogue history for as long as any record refers to it, and its identifier is never reused for another pin. Withdrawal changes what may run next, not what is recorded as having run.
9. While one local inference server serves the host, all local roles must resolve to the same entry; a catalogue that says otherwise does not load. An approval or role transition that would split them is therefore refused, and one reviewed change moves all local roles together. The three names exist from the start so that a later split needs no code change.

### Adopting a model and rolling back

| Step | What happens | Effect on real work |
| --- | --- | --- |
| 1. Add | A reviewed change adds a pinned entry as `candidate` at the end of its family, with its D09 record or supplier record | None |
| 2. Qualify | ADR 0020 suites run on the named candidate in fixture scopes | None |
| 3. Approve | `praxis model approve <entry>`, through `praxis-maint`, refuses an entry without a passed record for its current profile | Following roles use it from the next task; held roles do not move |
| 4. Withdraw | `praxis model withdraw <entry>`, through `praxis-maint`, sets `withdrawn` and lists every role and running task affected. It selects no replacement | Affected roles are suspended: running tasks at their next call, new tasks at admission |
| 5. Transition or roll back | `praxis model use --role <role> --profile <digest>` sets `hold` on an entry that passes the ADR 0020 rollback checks. `--role` may be repeated; with one local server it must cover all local roles | New tasks use the named entry. Following stops for those roles, so the rejected entry does not return by itself |
| 6. Resume following | A reviewed change sets `follow` again and names `current`, after the bad entry is withdrawn or a newer one is approved | Next task |

A person may do steps 4 and 5 together, but the replacement is always named and checked. A withdrawn entry returns only as a new candidate that passes steps 2 and 3 again.

The most recently used earlier entry of each family is kept installed, with its record, until a reviewed change removes it. A changed profile component (a template, a tool catalogue revision) invalidates the old record too, so rollback after such a change needs the old component or a requalification, as ADR 0020 already requires. Disk space for the second checkpoint is *to measure* in B14.

The initial policy is `hold` for all three roles, on the entry selected by Q10. Changing to `follow` is a catalogue change. Because approval is always a deliberate step, this is a maintenance preference and not a safety difference.

### The review role is not an independent reviewer

`review` only selects a model. In the first version all three roles resolve to one entry, so the reviewer agent and the builder share the same model and their errors are correlated, as [ADR 0020](0020-ai-qualification-independent-review.md) already states.

- Separate agent principals and contexts give separation of duties. They do not make the reviewer independent.
- Each review record holds the resolved entry of both builder and reviewer. When they match, the record and the approval summary say `same model as builder; not independent`.
- A different entry removes that label only. It is not proof of independence either; that needs a qualified person and a PM-C11-03 record.
- No role name, model name or review record can fill the reviewer identity or independence field of an acceptance, release or closure record.

### What is recorded

Each model call records: role, policy, catalogue revision, entry, provider, exact model identifier requested, model identifier reported by the server when available, pin kind and value, endpoint kind, approved processing locations, processing location reported by the server or `not_reported`, profile digest, qualification record digest and policy revision. The profile components, including every setting that was sent, are stored once per profile digest and kept as long as any record refers to them. Candidate labels (G05), review records (Q05) and qualification records (Q06) carry the same resolution. A record that names only a role is invalid evidence.

### Where a model name may appear

Only in the catalogue, D09 model and supplier records, qualification records, execution and evidence records, and dated evaluation or history documents. A repository check fails when an identifier from the catalogue appears in code, templates, prompts, contracts, other configuration or deployment files. Family names listed as candidates in existing documents are evaluation history and stay as they are.

### Proposed amendments

These take effect only if this record is approved. The earlier texts are unchanged apart from a pointer.

| Record | Proposed amendment |
| --- | --- |
| [ADR 0005](0005-model-governance.md) | No conflict. "Configurable role defaults" is read as the role map in the catalogue |
| [ADR 0012](0012-minimal-single-host-topology.md) | No conflict. "One versioned model catalog" gains roles and families; `GatewayPort.complete` takes a role instead of a model |
| [ADR 0013](0013-deployment-portability-contract.md) | Decision 3 bars cloud identifiers from database records. Execution evidence may hold provider, model and location values as opaque strings that core code never parses or branches on |
| [ADR 0015](0015-governed-agent-execution-tool-model-access.md) | `ModelRequest.model` becomes `role`; `checkpoint digest` becomes `pin`; "a catalogue change takes effect at the next call" stays true for restrictions, while a newly approved entry applies from the next task |
| [ADR 0020](0020-ai-qualification-independent-review.md) | `praxis model use` gains `--role`; `praxis model withdraw` is added; approval is an explicit state after a passed record; rollback sets `hold`; the review record names the builder and reviewer entries. The profile, gates and "no automatic fallback" are unchanged |

**Consequences**

- Callers, prompts and tasks are untouched when a model changes. The cost is one more field to read when asking which model ran; `praxis model status` shows role, policy, resolved entry, newest candidate and rollback entry.
- Newer models are not discovered automatically. In the first version nothing in PraxisMesh has network access, so a person adds the candidate. A later provider adapter may *suggest* candidates; it can never approve one.
- Changing models still costs a full qualification run.

**What would change the recommendation**

| Evidence | Change |
| --- | --- |
| Host memory allows two local models at once (B14) and a smaller one passes the gates for its task kinds | Allow `fast` to resolve to a different local entry |
| Several scopes or organizations need different role maps | Add per-scope maps in the same catalogue, limited by the policy intersection in PM-07 |

## Implementation and verification

This belongs in the first version. The small catalogue change is part of gateway task B08, with refinements in G03, Q01, Q05 and Q09; no task is added. Tests are in the package records and listed in [PM-REV-031 section 3](../reviews/2026-12-25-model-roles-bedrock-design-package.md#3-first-version-change). No task has run.

Before approval: independent review, approval of ADR 0012, ADR 0015 and ADR 0020 or equivalent decisions, and the RM-08 gates in [PM-46](../REMEDIATION_BLOCKERS.md) (BL-004 to BL-008).

## Related documentation

- [Model governance](../MODEL_GOVERNANCE.md)
- [ADR 0024: optional enterprise model provider](0024-optional-enterprise-model-provider-bedrock.md)
- [AI engineering qualification](../AI_ENGINEERING.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed model role and catalogue decision requested in comment 8074962682; unreviewed |
| 0.2 | 2026-12-25 | Corrections from review comment 8075244674: withdrawal separated from qualification failure, explicit current entry with suspend or reviewed transition, historical resolution kept, review role not independent; corrections unreviewed |
