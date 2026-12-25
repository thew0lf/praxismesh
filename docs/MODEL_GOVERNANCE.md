# Configurable Intelligence and Model Governance

| Document control | Value |
| --- | --- |
| Identifier | PM-07 |
| Revision | 0.10 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Define how role defaults, overrides, provider restrictions and evaluation coexist in all deployment modes.

## Model catalog

Versioned entries must include provider, endpoint, model/checkpoint, license, execution location, processing region, supported capabilities, tool support, evaluation evidence, cost profile and data-handling characteristics. Defaults are recommendations, not hard-coded role identities.

## Policy resolution

Resolve user, role, team and project preferences within mandatory organization, client and classification constraints. Effective authorization is the intersection of applicable restrictions; explicit deny prevails. An unknown model or endpoint must fail closed. No unauthorized fallback, hidden escalation or direct-provider bypass.

Keycloak, Open Policy Agent (OPA) and a LiteLLM-compatible gateway are preferred candidates. The local execution boundary must enforce equivalent rules. Check provider, endpoint, version, region, data classification, capabilities and budget at dispatch and invocation.

Proposed for the first version, unreviewed: [ADR 0014](adr/0014-identity-scope-ownership-isolation.md) and [ADR 0015](adr/0015-governed-agent-execution-tool-model-access.md) enforce these rules in the core's own authorization module and model gateway, without Keycloak, OPA as a service or LiteLLM. The candidates above are unchanged until those decisions are approved.

## Advisory council and evaluation

Council membership is selectable within the same policy. If policy permits one provider or local models only, the workflow must respect that limitation. Compare candidate models using versioned fixtures across programming languages, infrastructure, security, troubleshooting, architecture, tool safety, latency and cost. Public benchmarks supplement, not replace, project-specific testing. Review checkpoint licenses before recommending or redistributing models.

## Qualification and lifecycle

[PM-30](AI_ENGINEERING.md) requires versioned model/host qualification, repeated task-based evaluation, material-change requalification and approved rollback. All model policy, privacy and safety controls remain mandatory. Owner-approved; implementation and verification pending.

## Model roles and version adoption (proposed)

Proposed 2026-12-25 in [ADR 0023](adr/0023-model-roles-single-catalogue.md), unreviewed.

- Code, design documents, prompts, requests and all other configuration must name a **model role** (`primary`, `fast`, `review`), never a model or version. A model role is not an agent identity or an access right.
- One catalogue must map each role to a provider and model. Every entry is pinned: a local checkpoint by digest, a provider-hosted model by its exact identifier. Moving aliases must be refused.
- A role either **holds** one entry or **follows** a family. Following means the newest *approved* entry in the family's reviewed order. PraxisMesh computes this itself and must not rely on a provider alias.
- A new entry starts as a candidate, must pass [ADR 0020](adr/0020-ai-qualification-independent-review.md) qualification, and is then approved by a person. Changing a model must not need a code change.
- If the resolved entry fails a check, work stops. The catalogue must not slide back to an older entry by itself. Rollback is a deliberate hold on an earlier qualified entry, which stays installed.
- Withdrawing an entry is a deliberate decision, not a failed check. It must suspend every role that uses the entry until a reviewed change names another qualified entry. Records of past use stay unchanged.
- The `review` model role must not be treated as an independent reviewer, whether or not it shares a model with the builder.
- Every task and piece of evidence must record the exact provider, model identifier, pin and settings that ran, not only the role.

## Optional enterprise providers (proposed)

Proposed 2026-12-25 in [ADR 0024](adr/0024-optional-enterprise-model-provider-bedrock.md), unreviewed. Not part of the first version.

- Local inference stays the default. An external provider must be off until [OD-02](OWNER_DECISIONS.md) permits it and every [switch-on control](reviews/2026-12-25-model-roles-bedrock-design-package.md#4-controls-that-must-pass-before-the-adapter-is-switched-on) has passed. The only earlier use is the authorized qualification stage, with synthetic data. Any real work, whatever its classification, also needs independent acceptance of the boundary evidence.
- Amazon Bedrock is the first planned provider, in the organization's own AWS account, with one account per organization. Provider names and types stay inside its adapter so that others can follow the same contract.
- Only the gateway's adapter may hold provider credentials. They must be short-lived and least-privilege. The runner never holds them.
- Processing location must be explicit. Geographic or global routing needs a transfer record that approves the complete set of destination regions. An unknown or changed set must be refused, and the actual region must not be inferred from the endpoint that was called.
- The provider's retention policy in force must be verified explicitly for each endpoint, region, project and model. Where zero retention is required, an inherited or default value must be refused, and so must a model that cannot meet it. Stateful API storage and invocation logging are checked separately.
- Where zero retention is required, the provider account must also refuse changes that would loosen it, under administration separate from the workload. Periodic checks alone are not enough. This does not protect against an administrator who can remove the restriction, and "zero retention" must not be presented as a promise that nothing is kept.
- If the provider fails, work must stop with a clear reason. It must never move to another provider, location, routing mode or endpoint.
- The core must not depend on optional provider features.

## Data processing restrictions

The [privacy architecture](PRIVACY_DATA_PROTECTION.md) requires purpose, data classification, provider retention/training terms, processing location and transfer authorization checks at model invocation. Model approval alone does not authorize disclosure. The design is owner-approved; detailed deployment policies require approval and verification.

## Security and compliance considerations

Record selection reason, model, policy revision, allowed/denied decision, usage and approvals. Avoid retaining raw prompts by default. Organizational restrictions cannot be bypassed by a lower-level preference.

## Acceptance criteria

- [ ] Verify authorized role defaults and overrides.
- [ ] Reject disallowed models, endpoints, regions and fallbacks.
- [ ] Test policy changes mid-task, budget exhaustion and direct-call bypass attempts.
- [ ] Provide a local-only configuration and auditable council selection.

Proposed with ADR 0023 and ADR 0024:

- [ ] Adopt and roll back a model by a catalogue change alone, with no code change.
- [ ] Show a followed role using the newest approved entry, never a candidate.
- [ ] Show that withdrawing the active entry suspends its roles, during a task and before the next one, without selecting an older entry.
- [ ] Show that retention drift, a retaining override, stateful storage and a changed destination set each block an external entry.
- [ ] Show that the real provider account refuses attempts to loosen zero retention, before an entry that requires it is activated.
- [ ] Show evidence that names the exact model and settings for every call.
- [ ] Verify all switch-on controls before enabling an enterprise provider.

## Related documentation

- [Agents](AGENTS.md)
- [Configuration](CONFIGURATION.md)
- [Testing](TESTING.md)
- [Model roles and Bedrock design package](reviews/2026-12-25-model-roles-bedrock-design-package.md) (Proposed, unreviewed)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
| 0.3 | 2026-12-20 | Linked proposed privacy-aware model processing contracts |
| 0.4 | 2026-12-20 | Adopted approved model privacy requirements |
| 0.5 | 2026-12-20 | Linked AI qualification and lifecycle review |
| 0.6 | 2026-12-20 | Recorded approved AI lifecycle design |
| 0.7 | 2026-12-25 | Added proposed model role, version adoption and optional enterprise provider rules from comment 8074962682 (ADR 0023, ADR 0024); approved text unchanged |
| 0.8 | 2026-12-25 | Corrected the proposed withdrawal, review role, retention, destination and activation rules from review comment 8075244674; approved text unchanged |
| 0.9 | 2026-12-25 | Added the proposed preventive retention restriction from review comment 8076363592; approved text unchanged |
| 0.10 | 2026-12-25 | Linked proposed ADR 0014 and ADR 0015 for policy enforcement; approved text unchanged |
