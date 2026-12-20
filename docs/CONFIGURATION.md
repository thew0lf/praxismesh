# Agent Configuration and Standards

**GGCLTMGT · Revision 0.1 · 2026-12-20 · Architecture baseline; implementation pending**

Git-versioned YAML, Pydantic schema validation, Markdown and constrained Jinja2 templates. AGENTS.md contains shared instructions; CLAUDE.md explicitly references them. Generate compatible host adapters rather than assume universal discovery.

Resolve global, domain, organization/client, project, role and task preferences under mandatory security constraints. Lower-level instructions cannot weaken policy. Agent records include stable identity, role, instruction revision, model profile, tools, approval rules, budget, output schema and evaluation references. Credentials never appear in configuration templates.

Acceptance: invalid schema, conflicting policies, unauthorized model substitution, template injection and backward-compatible migration.
