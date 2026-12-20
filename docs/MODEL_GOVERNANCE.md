# Configurable Intelligence and Model Governance

| Document control | Value |
| --- | --- |
| Identifier | PM-07 |
| Revision | 0.6 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Define how role defaults, overrides, provider restrictions and evaluation coexist in all deployment modes.

## Model catalog

Versioned entries must include provider, endpoint, model/checkpoint, license, execution location, processing region, supported capabilities, tool support, evaluation evidence, cost profile and data-handling characteristics. Defaults are recommendations, not hard-coded role identities.

## Policy resolution

Resolve user, role, team and project preferences within mandatory organization, client and classification constraints. Effective authorization is the intersection of applicable restrictions; explicit deny prevails. An unknown model or endpoint must fail closed. No unauthorized fallback, hidden escalation or direct-provider bypass.

Keycloak, Open Policy Agent (OPA) and a LiteLLM-compatible gateway are preferred candidates. The local execution boundary must enforce equivalent rules. Check provider, endpoint, version, region, data classification, capabilities and budget at dispatch and invocation.

## Advisory council and evaluation

Council membership is selectable within the same policy. If policy permits one provider or local models only, the workflow must respect that limitation. Compare candidate models using versioned fixtures across programming languages, infrastructure, security, troubleshooting, architecture, tool safety, latency and cost. Public benchmarks supplement, not replace, project-specific testing. Review checkpoint licenses before recommending or redistributing models.

## Qualification and lifecycle

[PM-30](AI_ENGINEERING.md) requires versioned model/host qualification, repeated task-based evaluation, material-change requalification and approved rollback. All model policy, privacy and safety controls remain mandatory. Owner-approved; implementation and verification pending.

## Data processing restrictions

The [privacy architecture](PRIVACY_DATA_PROTECTION.md) requires purpose, data classification, provider retention/training terms, processing location and transfer authorization checks at model invocation. Model approval alone does not authorize disclosure. The design is owner-approved; detailed deployment policies require approval and verification.

## Security and compliance considerations

Record selection reason, model, policy revision, allowed/denied decision, usage and approvals. Avoid retaining raw prompts by default. Organizational restrictions cannot be bypassed by a lower-level preference.

## Acceptance criteria

- [ ] Verify authorized role defaults and overrides.
- [ ] Reject disallowed models, endpoints, regions and fallbacks.
- [ ] Test policy changes mid-task, budget exhaustion and direct-call bypass attempts.
- [ ] Provide a local-only configuration and auditable council selection.

## Related documentation

- [Agents](AGENTS.md)
- [Configuration](CONFIGURATION.md)
- [Testing](TESTING.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
| 0.3 | 2026-12-20 | Linked proposed privacy-aware model processing contracts |
| 0.4 | 2026-12-20 | Adopted approved model privacy requirements |
| 0.5 | 2026-12-20 | Linked AI qualification and lifecycle review |
| 0.6 | 2026-12-20 | Recorded approved AI lifecycle design |
