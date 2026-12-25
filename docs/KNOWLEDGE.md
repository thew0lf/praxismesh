# Shared Engineering Knowledge

| Document control | Value |
| --- | --- |
| Identifier | PM-05 |
| Revision | 0.5 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Specify model-independent persistent knowledge, ownership, indexing, provenance and controlled publication.

## Knowledge and memory scopes

One platform hosts independently authorized personal, client, project, team, department, enterprise and public community scopes. Global and domain patterns may be shared only after appropriate review and sanitization. Session memory is task-scoped; it is not automatically published as durable knowledge.

## Storage and retrieval

PostgreSQL and pgvector are the baseline for structured records, full-text search and semantic retrieval. Git holds versioned authoritative documents. Object storage holds artifacts. BGE-M3 is an embedding candidate; record the selected version and support reindexing. FastAPI and MCP expose scoped services.

Authorize the retrieval set before hybrid ranking. Index updates must be idempotent, track source revisions, invalidate affected caches and propagate deletions. Include scope and policy version in cache keys.

Proposed for the first version, unreviewed: [ADR 0017](adr/0017-knowledge-integrity-data-lifecycle.md) uses PostgreSQL full-text search with authorization before ranking and no result cache. It leaves out pgvector and embeddings until test questions show that full-text search misses required results. The baseline above is unchanged until that decision is approved.

## Knowledge lifecycle

```mermaid
flowchart LR
 P["Proposed"] --> V["Verified"]
 V --> A["Approved"]
 A --> S["Superseded"]
```

Record source, revision, owner, author/agent, scope, classification, evidence, timestamp, status, retention and embedding version. Agents may capture permitted observations. Approval is required for standards, architectural decisions and promotion to a wider scope. Source material is evidence, not executable instruction.

## Privacy lifecycle contracts

The [privacy architecture](PRIVACY_DATA_PROTECTION.md) requires purpose-limited capture, inherited restrictions for derivatives, explicit retention and deletion propagation across indexes, caches, artifacts, version history and backups. These owner-approved refinements require implementation and verification.

## Security and compliance considerations

Use PostgreSQL row-level security (RLS), non-bypass runtime roles and explicit scoped joins. Apply isolation to search, caches, exports, logs, artifacts and backups. Support dedicated databases/deployments when stronger isolation is required.

## Acceptance criteria

- [ ] Reject unauthorized keyword, vector and direct-ID retrieval.
- [ ] Verify membership changes, revocation and deletion propagation.
- [ ] Rebuild indexes reproducibly and verify provenance.
- [ ] Audit approved scope promotion without exposing private material.

## Related documentation

- [Organization](ORGANIZATION.md)
- [Security](SECURITY_ARCHITECTURE.md)
- [Configuration](CONFIGURATION.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
| 0.3 | 2026-12-20 | Linked proposed privacy lifecycle requirements |
| 0.4 | 2026-12-20 | Adopted approved knowledge privacy lifecycle requirements |
| 0.5 | 2026-12-25 | Linked proposed ADR 0017; existing text unchanged |
