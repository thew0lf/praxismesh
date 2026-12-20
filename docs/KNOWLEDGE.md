# Shared Engineering Knowledge

**GGCLTMGT · Revision 0.1 · 2026-12-20 · Architecture baseline; implementation pending**

One infrastructure, separately authorized knowledge bases: personal, client, project, team, department, enterprise and public community. Global/domain reusable patterns must be sanitized and approved before publication outside restricted scope. Session state is task-scoped.

PostgreSQL + pgvector + full-text search; Git authoritative documents; object storage artifacts; BGE-M3 candidate embeddings; FastAPI/MCP; event-driven indexer. Filter authorized scope before ranking. Record source revision, author, scope, classification, evidence, status, timestamps, embedding version and retention. Reindex reproducibly and propagate deletions.

Knowledge lifecycle: proposed → verified → approved → superseded. Automatic capture of permitted observations; no blanket prompt retention. Explicit approval for standards, decisions and scope promotion. Treat retrieved content as untrusted evidence.

RLS and non-bypass runtime roles; scope caches, exports, logs, artifacts and backups. Optional dedicated databases for stronger isolation.

Acceptance: test unauthorized retrieval, cross-project membership, vector leakage, revoked permissions, deletion, index rebuild and publication audit. See [Organization](ORGANIZATION.md).
