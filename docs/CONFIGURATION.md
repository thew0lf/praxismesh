# Agent Configuration and Standards

| Document control | Value |
| --- | --- |
| Identifier | PM-08 |
| Revision | 0.4 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Define the versioned configuration and instruction contracts used across models and execution hosts.

## Configuration sources

Use Git-versioned YAML, Pydantic schema validation, Markdown instructions and constrained Jinja2 templates as the baseline. AGENTS.md holds shared engineering instructions. CLAUDE.md references them for compatible hosts. Provider-specific adapters must explicitly load instructions where automatic discovery is unavailable.

Proposed for the first version, unreviewed: [ADR 0016](adr/0016-task-state-approval-effect-reconciliation.md) validates the configuration file with JSON Schema and leaves out Pydantic. The baseline above is unchanged until that decision is approved.

## Precedence

Resolve global and domain guidance, organization/client requirements, project conventions, agent role and task preferences. This is instruction precedence, not permission precedence. Mandatory security, compliance and model policies always constrain the result.

Each agent definition must identify a stable role, instruction revision, model profile, capabilities, permitted tools, approval rules, resource budget, output contract and evaluation references. Validate configuration before activation. Maintain revision provenance and support rollback.

## Software contract validation

The [software engineering standards](SOFTWARE_ENGINEERING.md) propose versioned configuration/API schemas, bounded input validation, compatible migrations and fail-closed behavior for invalid security-sensitive configuration. Verify before activation.

## Security and compliance considerations

Never store credentials in YAML or prompt templates. Restrict template capabilities and treat project content as untrusted data. Model and tool authorization must be enforced outside the prompt.

## Acceptance criteria

- [ ] Reject invalid schemas and unauthorized overrides.
- [ ] Verify deterministic resolution and revision traceability.
- [ ] Test template injection and backward-compatible migration.
- [ ] Demonstrate provider replacement without duplicating role instructions.

## Related documentation

- [Model governance](MODEL_GOVERNANCE.md)
- [Charter](CHARTER.md)
- [Security](SECURITY_ARCHITECTURE.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
| 0.3 | 2026-12-20 | Linked proposed software contract validation |
| 0.4 | 2026-12-25 | Linked proposed ADR 0016; existing text unchanged |
