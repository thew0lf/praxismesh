# GGCLTMGT Documentation Standards

| Document control | Value |
| --- | --- |
| Identifier | PM-STD-01 |
| Revision | 0.3 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Design baseline; independent acceptance pending |

## README

Product name first; GGCLTMGT secondary. Preserve the centered header, accessible light/dark logo, concise tagline, accurate badges, navigation, Mermaid diagrams, technology table, implementation boundary, roadmap, review gates, documentation index and Apache-2.0 notice. Publish only verified installation commands and CI status. Use planned or proposed language for unimplemented capabilities. State the development phase concisely in the status section or badge; avoid repeating negative or defensive disclaimers throughout public-facing documentation. Describe objectives and progress positively and precisely without overstating capabilities. Keep material limitations, security boundaries and verification evidence in the relevant technical documents and review records.

## Technical pages

Use a unique document identifier, revision, date, owner, status, purpose and scope, decision or design, security/compliance considerations, verifiable acceptance criteria, related references and revision history. Define abbreviations on first use where useful. Use descriptive headings and links. Use **must** for binding requirements, **should** for preferred approaches and **may** for optional capabilities.

## Architecture decisions and evidence

ADRs record context, options, decision, consequences, status and validation criteria. Maintain traceability from requirements to implementation and verification evidence. Do not invent benchmark results, compatibility, compliance, review completion or deployment success.

## Publication and review

Update documentation with code. Validate relative links, anchors, diagram syntax, terminology, accessibility, factual claims and version consistency. Use a separate technical writing review before baseline acceptance and each significant release. An author's review must be labeled as such. Generate individual and consolidated PDF architecture documents from versioned Markdown when the publishing pipeline is available.

## Acceptance criteria

- [ ] Independent technical writing review recorded against the release revision.
- [ ] GitHub and documentation-site rendering, including diagrams and light/dark assets, verified.
- [ ] Links, terminology, requirements and implementation claims checked.
- [ ] Required phase gates completed with evidence.

## Related documentation

- [Architecture charter](docs/CHARTER.md)
- [Engineering assurance](docs/ASSURANCE.md)
- [Technical writing review](docs/reviews/2026-12-20-technical-writing.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial standards |
| 0.2 | 2026-12-20 | Formalized page template, requirement language and review evidence |
| 0.3 | 2026-12-20 | Clarified concise, constructive project-status language and placement of material limitations |
