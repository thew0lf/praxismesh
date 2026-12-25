# ADR 0017: Knowledge integrity, data classification and lifecycle for the first version

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0017 |
| Revision | 0.2 |
| Date | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; unreviewed; not approved |
| Package | [RM-06](../REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| Design package | [PM-REV-025](../reviews/2026-12-25-rm06-design-package.md) (controls, build plan, finding dispositions) |
| Builds on | [ADR 0012](0012-minimal-single-host-topology.md), [ADR 0014](0014-identity-scope-ownership-isolation.md), [ADR 0015](0015-governed-agent-execution-tool-model-access.md) and [ADR 0016](0016-task-state-approval-effect-reconciliation.md) (all Proposed); [ADR 0003](0003-federated-knowledge.md) and [ADR 0006](0006-security-compliance.md) (approved direction) |

Status: Proposed

## Context and requirements

[PM-05](../KNOWLEDGE.md) and [PM-23](../PRIVACY_DATA_PROTECTION.md) set the owner-approved knowledge and privacy direction: scoped knowledge with provenance and a proposed, verified, approved, superseded lifecycle; purpose-limited capture; derivatives inherit restrictions; deletion that reaches indexes, caches, history and backups; no secondary use by default; no silent indexing of private communications. [PM-19](../ARCHITECTURE_CONTRACTS.md#durable-knowledge-and-recovery) makes Git the authority for approved versioned documents, the database the authority for metadata and decisions, and any index a rebuildable derivative. [ADR 0012](0012-minimal-single-host-topology.md) places knowledge in a control-plane Git repository with PostgreSQL full-text search (B09) and defers pgvector until RM-06 fixtures show it is needed. [ADR 0014](0014-identity-scope-ownership-isolation.md) scopes every record by tenant and scope with row-level security (I07). [ADR 0015](0015-governed-agent-execution-tool-model-access.md) treats knowledge results as untrusted data, denies model calls whose context exceeds the route's classification limit and keeps the first version local only. [ADR 0016](0016-task-state-approval-effect-reconciliation.md) provides the owner approval channel and the action digest.

What this record decides: where knowledge content lives and how it is deleted; how data is classified and admitted; how agents capture and how knowledge becomes approved or reaches a wider scope; how retrieval is authorized and bounded; how derivatives track their sources; how retention, holds, deletion and restore fit together; how logs and evidence are minimized; and how the stores and flows that hold project data are inventoried and checked.

**Operating mode:** Solo, one owner, one Ubuntu host, the owner's own work and synthetic data only during qualification ([PM-45 scope and activation contract](../CONTROL_IMPLEMENTATION_DESIGN.md#scope-and-activation-contract)); local model only (OD-02); no collaboration, messaging or external integration feature.

**Findings treated:** SE-06, DP-02, DP-03, DP-04, DP-05, DP-06, DP-07, DP-08, DP-09, DP-10, DP-11, DP-12, PCI-02, SOC-09, AI-09, PR-03. **Risks:** SR-09, SR-11.

**Requirements this decision must meet:**

1. Every item that enters a persistent store has a tenant, scope, purpose, classification, tags and provenance before it is stored, indexed or sent to a model. Unknown classification is treated as Restricted. Real payment account data is refused, never stored.
2. Retrieval authorizes the candidate set (tenant, scope, classification, lifecycle state) before ranking, returns a bounded result and labels each result with state, classification and source revision.
3. Agent output can only become a proposal in the task's own scope, with cited sources that are checked against the actual artifacts. Approval as a standard, and any publication to a wider scope, needs a human approval bound to the exact content; an agent cannot approve its own knowledge.
4. A derivative (index row, model-produced candidate, promoted copy, export) carries the most restrictive label of its inputs and a link to each input revision. A correction, restriction, withdrawal or deletion of a source reaches each derivative before its next use, or the derivative is blocked.
5. Each data category has a retention profile; disposal runs across every store that holds it; an authorized hold suspends disposal; a conflict between a hold and a legal maximum escalates to the owner and is never resolved automatically.
6. Deletion removes active access at once, removes content from the database, the index, artifacts and Git history on the host, and records a content-free tombstone that a restore applies before restored data becomes accessible. Copies that cannot be erased selectively (exports, backup copies) are isolated and expire on a bounded schedule.
7. Logs, decision records and evidence contain identifiers, codes and digests, not prompts, content, credentials or personal details beyond what attribution needs, and have bounded retention.
8. Every store, derivative and destination holding project data is listed in a versioned inventory; anything observed but not listed is a discrepancy. Restricted-data markers are searched for at rest with qualified tools, and gaps in coverage are reported as gaps.
9. No secondary use: no training or fine-tuning path, no cross-scope retrieval, and no publication out of a client scope unless reuse is recorded as permitted for that scope. No ingestion of conversations or messages.
10. No new mandatory service, paid dependency, data loss prevention product or compliance workflow product.

## Security, privacy, compliance and licensing impact

Applicable first-version subcontrols, their PM-V verification IDs and the controls that wait are listed in [PM-REV-025 section 2](../reviews/2026-12-25-rm06-design-package.md#2-controls-that-apply-to-this-decision). In summary this decision qualifies the first-version portions of PM-C06-01 to PM-C06-08 and PM-C16-01 and PM-C16-02, completes the knowledge portion of PM-C15-08, and supplies portions of PM-C10-05, PM-C13-02, PM-C13-03, PM-C01-04, PM-C05-05 and PM-C17-03. Transfer and processor controls (PM-C16-03, PM-C02-04, PM-C02-05), the rights request workflow (PM-C16-04), privacy incident handling and notification (PM-C16-05, PM-C12-07) and collaboration controls wait for named gates. Framework links per subcontrol are in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and are not repeated. The deployment operator decides applicable law, roles and lawful basis (PM-23); this record claims no GDPR, PCI DSS, SOC 2 or ISO/IEC 27001 applicability or compliance.

**Trust boundaries added to the ADR 0012 and ADR 0014 to ADR 0016 zones:**

| Boundary | Enforced by | What crosses it |
| --- | --- | --- |
| Source to persistent store | Intake gate in the control plane: label resolution, scope purpose check, detectors (secrets, canaries, payment account numbers), size limit, closed source-type list | Labelled, permitted items; refused items leave only a decision record with a digest |
| Store to retrieval | SQL predicates on tenant, scope, classification and state before ranking, under row-level security (ADR 0014) | Bounded, labelled results within the caller's grants and the route's classification limit |
| Proposal to approved or wider scope | Owner approval channel (ADR 0016 A1) with a `knowledge-promotion.v1` subject; destination scope permission and classification ceiling checked | Exactly the approved revisions |
| Source change to derivatives | Lineage table and propagation in the same transaction as the change | Updated or blocked derivatives |
| Host to recovered state | Tombstone ledger kept outside the restore target and inside every export; restore stays closed until tombstones are applied | Only state that is not deleted |

**Residual risks:**

- Detectors miss obfuscated or unusual formats. Detection never declassifies; the owner's label and the scope ceiling still apply, and the discovery scan repeats at rest.
- An export or backup copy taken before a deletion keeps the content until it expires. The copy is isolated from ordinary processing, the restore path applies tombstones, and expiry is bounded (OD-10).
- A branch already published to a real Git host cannot be erased by PraxisMesh. Publication to a real host waits for RM-07 and runs only after the repository data loss prevention checks.
- Tombstones keep record identifiers and content digests. A digest of a short value could confirm a guess; tombstones store digests of whole revisions only, are readable only by the control plane and maintenance accounts, and are never published.
- A program running under the owner's login can still propose knowledge. Proposals are labelled unverified, expire unless approved, and approval needs the owner's password (ADR 0016).
- Knowledge promotion inherits the ADR 0016 revision 0.2 corrections: through A1 it is accepted only for isolated synthetic qualification and uses the confirmation bound to the exact server challenge; approval of real knowledge content where a compromised owner session is a threat waits for the stronger trusted confirmation chosen under OD-08. Knowledge record and revision state, like task state, is changed only through narrow authorized functions, never by direct runtime writes, with the trigger as a second layer.

**Licensing:** one tool is added, `git filter-repo`, for history removal on the host. Its version and licence are *to verify* in build task B01 under [PM-33](../LICENSE_GOVERNANCE.md); if it fails review, history removal falls back to rebuilding the scope repository from retained revisions (K08). The secret scanner is the one chosen by the RM-07 bootstrap safeguards and is reused, not selected here. PostgreSQL full-text search, `pg_dump`, systemd journal namespaces and timers are parts of components already in the inventory.

## Alternatives and qualification

Scored qualitatively against the [PM-14](../TECHNOLOGIES.md) selection criteria. No measurement exists, so no figure is claimed; performance entries are *to measure*.

### Knowledge storage and deletion

| Criterion (PM-14 weight) | **S1 PostgreSQL for proposals and every record tagged as personal data; one bare Git repository per scope for approved documents; deletion by database delete plus Git history rewrite; bounded export expiry with tombstone reconciliation (recommended)** | S2 One shared Git repository for all knowledge (ADR 0012 as first written) | S3 PostgreSQL only, no Git for knowledge | S4 Per-record encryption keys with erasure by key destruction |
| --- | --- | --- | --- | --- |
| Suitability (25%) | Meets requirements 3, 4 and 6; keeps Git authority for approved documents (PM-19) while short-lived and personal content never enters history | Every capture and deletion rewrites one history shared by all scopes; scope export and offboarding need filtering | Simplest deletion; loses Git review, diff and authority for approved documents that PM-19 requires | Erasure reaches backups without rewriting them; needs key custody, key backup and recovery design that RM-09 has not made |
| Security and reliability (20%) | Scope isolation also holds in Git; history rewrite is contained to one scope | One history mixes scopes; a mistake leaks across scopes | Row security covers everything | Strong if key handling is right; a lost key store loses all knowledge |
| Licensing (20%) | One tool to review (to verify) | Nothing new | Nothing new | Cryptographic library to review (to verify) |
| Maintainability (15%) | Two stores with a clear rule: personal or unapproved in the database, approved non-personal in Git | One store, but costly deletion | One store | Key rotation, re-encryption and recovery procedures |
| Performance (10%) | History rewrite of one small repository per deletion (to measure) | Rewrite of the whole repository (to measure) | Row delete (to measure) | Decrypt on every read (to measure) |
| Portability (5%) | Git bundles per scope | One bundle | Database dump | Keys must travel with exports |
| Operating cost (5%) | None | None | None | None |

### Retrieval

| Criterion (PM-14 weight) | **R1 PostgreSQL full-text search with authorization predicates before ranking, bounded results, no result cache (recommended)** | R2 R1 plus pgvector with a local embedding model | R3 Separate search engine (for example OpenSearch or Meilisearch) | R4 SQLite full-text index per scope |
| --- | --- | --- | --- | --- |
| Suitability (25%) | Meets requirement 2 in the database ADR 0012 already uses; scope, classification and state filters are ordinary predicates | Better recall on paraphrased questions (to measure); embeddings are derivatives that must inherit labels and be deleted too | Second store of content that must be secured, kept consistent and deleted | Per-scope isolation by file; no row security, a second store |
| Security and reliability (20%) | Row security applies; index rows are rebuilt from authoritative sources | Same, plus a second model process and an embedding derivative | Separate access control and network service | File permissions only |
| Licensing (20%) | Nothing new | Extension and model checkpoint to review (to verify) | Server to review (to verify) | Nothing new |
| Maintainability (15%) | One index and one query | Embedding versioning and reindexing | Service upgrades and sync | Many files |
| Performance (10%) | Indexed predicates and ranking (to measure in K11) | Extra memory and inference time (to measure) | Fast at scale (to measure) | Fast for small corpora (to measure) |
| Portability (5%) | Any PostgreSQL | Needs the extension | Service per host | Any |
| Operating cost (5%) | None | Memory for the embedding model (to measure) | Memory for a service (to measure) | None |

### Sensitive-data detection at intake and at rest

| Criterion (PM-14 weight) | **P1 The RM-07 secret scanner with custom patterns for canaries and payment account number candidates, plus a small deterministic check digit and length validator (recommended)** | P2 Microsoft Presidio | P3 Regular expressions only, no validation | P4 Classification by the local model |
| --- | --- | --- | --- | --- |
| Suitability (25%) | Covers the restricted markers the first version must find (credentials, synthetic canaries, payment account numbers); scans directories and Git history (to verify for the selected scanner) | Broad personal-data recognizers; far more than the first version needs | Many false positives on numeric data | Not deterministic; cannot be an authorization input (PM-48) |
| Security and reliability (20%) | Deterministic and testable with fixtures | Deterministic recognizers plus model-based ones | Deterministic but noisy | Advisory only |
| Licensing (20%) | Nothing new beyond RM-07 | Library and language models to review (to verify) | Nothing new | Nothing new |
| Maintainability (15%) | One tool, one pattern file, about fifty lines of validator | Large dependency tree | Trivial | Prompt and evaluation upkeep |
| Performance (10%) | Fast (to measure) | Slower, loads language models (to measure) | Fast | Slow (to measure) |
| Portability (5%) | Any | Any | Any | Needs the model |
| Operating cost (5%) | None | Memory (to measure) | None | Inference time |

### Other choices

| Responsibility | Chosen | Alternatives compared | Reason |
| --- | --- | --- | --- |
| Authority to approve or widen knowledge | The ADR 0016 approval channel with a new subject kind `knowledge-promotion.v1`; one approval may cover a listed set of revisions | Human socket only; automatic promotion after citation checks pass | A program under the owner's login can use the human socket (ADR 0016 A2); automatic promotion would let an agent approve its own standards (AI-09, SR-09). Reuse adds no new mechanism |
| Citation check | The broker resolves each cited repository path and revision, or knowledge revision, and confirms that any quoted text occurs there | Trust model-supplied citations; no citations | Verifies against actual artifacts (AI-09); deterministic |
| Classification scheme | Public, Internal, Confidential, Restricted (PM-23), with independent tags `personal_data`, `client_restricted`, `credential`, `payment_data` | A single sensitivity scale | PM-23 separates confidentiality from personal-data and contractual restrictions; RM-04 G03 already uses the same four levels |
| Retention enforcement | A daily systemd timer runs `praxis retention run`, which applies profiles and writes a disposal manifest | PostgreSQL scheduling extension; partition dropping | No new extension; one command covers database, Git, artifacts and exports |
| Log retention and separation | A dedicated systemd journal namespace for PraxisMesh units with its own size and age limits (exact options on the verified release *to verify*) | Log files with log rotation; the system journal | Keeps PraxisMesh logs apart from the system journal with their own retention, without another tool |
| Tombstone durability | Append-only ledger file outside the restore target, copied into every export and mirrored in a database table | Database table only | A restore of an older export would otherwise bring back an older tombstone table and resurrect deleted data |
| Retrieval cache | None in the first version | Keyed in-process cache | No measured need; avoids one more derivative to invalidate |
| Quarantine | No copy is made: a refused item leaves a decision record with a digest; a discovered item at rest is blocked from retrieval in place until the owner purges or releases it | Separate quarantine store | A second copy of restricted content would itself need protection and deletion |

## Decision and consequences

**Recommended:** S1 with R1 and P1, promotion through the ADR 0016 approval channel, lineage with in-transaction propagation, retention by timer, a dedicated journal namespace and a durable tombstone ledger.

**Labels, scopes and purpose (refines ADR 0014 I01)**

- Each scope records `purpose` (free text written by the owner), `permitted_uses` from a closed list (`task_execution`, `knowledge_retrieval`, `cross_scope_publication`), `default_classification`, `max_classification` and `retention_profile`. `cross_scope_publication` is off by default for client scopes. `model_training` is not a permitted value in the first version; there is no training or fine-tuning path.
- A label is classification plus tags. Combining labels takes the highest classification and the union of tags. Unknown classification is Restricted. Masking or redaction never lowers a label.

**Intake**

- Every write to a persistent knowledge store passes `intake.check`: scope and purpose resolved on the server; source type from a closed list (`task_observation`, `owner_note`, `repository_document`, `imported_text`); size limit; label assigned (default from the scope, owner may raise, only the owner may lower through the approval channel); detectors run. A credential, a payment account number candidate that passes the check digit and length validation, or a synthetic canary outside its fixture allowlist refuses the item. A label above the scope's `max_classification` refuses the item. Only a decision record (detector, code, digest, scope, actor) is kept.
- There is no source type for conversations, chat exports, email or messages, and the coding-host bridge has no tool that uploads a transcript.

**Knowledge records and lifecycle (refines ADR 0012 B09)**

- States: `proposed`, `approved`, `superseded`, `withdrawn`, `deleted`; flags `stale` and `quarantined`. Each revision records author principal, delegation, task, model and version when model-produced, cited sources, source revisions and label.
- Agents capture through one tool, `capture_observation`, which creates a `proposed` record in the task's own scope with at most 4 KiB of text (placeholder) and at least one citation; citations are checked before the record is stored. Unapproved proposals expire under the retention profile.
- Proposed records and every record tagged `personal_data` live in PostgreSQL only. On approval, records without that tag are committed to the scope's own bare Git repository; the database stores the commit and blob identifiers. A record whose Git blob differs from the recorded identifier at index rebuild is quarantined.
- Approval, supersession, withdrawal, reversion and publication to another scope require a `knowledge-promotion.v1` approval: tenant, source scope, destination scope, action, the set of record revisions with content digests, citation check results, resulting labels, destination ceiling and permission check, policy revision, approver and expiry. Publication to a scope whose `max_classification` is lower than the label, or out of a scope without `cross_scope_publication`, is refused.

**Retrieval (refines ADR 0012 B09 and ADR 0014 I07)**

- `search` takes the caller's context, query, scope list, the route's classification limit and whether proposals are included (off by default for agents). Tenant, scope, classification and state predicates run before ranking; results are capped at 50 (placeholder); counts excluded by classification are reported without content. Each result carries state, `stale`, label and source revision and enters model context only as untrusted data (ADR 0015 G04).
- Index rows carry tenant, scope, label, state, source revision digest and policy revision, and are rebuilt from authoritative sources.

**Lineage and propagation**

- A `derivation` row links each derivative (index row, candidate, promoted copy, export item) to its input revisions. A correction, restriction, withdrawal or deletion updates or removes index rows in the same transaction, marks dependent proposals and candidates `stale`, and blocks pending exports that include the old revision.

**Retention, holds, deletion and restore**

- Retention profiles per category: unapproved proposals, task artifacts, logs, exports and backup copies, approved knowledge, decision and audit records (audit retention is set by RM-08 and RM-09; this record keeps its content minimal). Default values are placeholders until OD-10 is answered.
- Holds are created and released only by a human on the human socket with a reason and a review date; a hold blocks disposal of the records it covers; an overdue review is flagged; a hold that would keep a record past a recorded legal maximum escalates to the owner.
- Deletion: record state `deleted` at once (no retrieval), content and index rows removed, artifacts referenced only by the record removed, Git history rewritten for approved records with `git filter-repo` followed by reflog expiry and garbage collection in that scope's repository, and a tombstone appended to the ledger. A deletion is complete on the host when a check confirms that no deleted blob is reachable and the scan finds no deleted content.
- Restore applies every tombstone from the host ledger, from the export and from any newer ledger the owner supplies, then rewrites history again where needed, before the ADR 0014 I10 confirmation can reopen the system.
- Exports record an expiry; `praxis export prune` removes expired exports in configured locations and records the disposal. Backup copies go only to owner-controlled local media in the first version; any other destination is a transfer and waits for its gate.

**Logs and evidence**

- PraxisMesh services log to their own journal namespace with bounded size and age. Log and decision records use a field allowlist per event type; the redaction filter from ADR 0015 also masks payment account number candidates and canaries; there is no debug mode that logs content.

**Inventory and discovery**

- `config/data-inventory.yaml` lists every store and derivative (database schemas, per-scope repositories, artifact directory, journal namespace, export directory, backup destination, runner temporary storage, inference process without persistence) with label ceiling, purpose, retention profile, location and owner role. `praxis data inventory check` compares observed stores and destinations with the inventory and fails on a difference.
- `praxis data scan` runs the scanner over each repository with its history, the artifact directory, a plain-text dump of application schemas, the export directory and an export of the journal namespace, and reports unsupported file types as coverage gaps. A hit blocks the affected record or location from retrieval and opens an owner action. `praxis data find --literal` uses the same path to locate a value for correction or deletion.

```mermaid
flowchart LR
  SRC["Owner note, repository document, agent observation"] --> IN["Intake gate: label, purpose, detectors"]
  IN -- refused --> DR["Decision record (digest only)"]
  IN --> P[("Proposed records, PostgreSQL")]
  P -- "owner approval (password)" --> A["Approved"]
  A -- "no personal-data tag" --> G[("Per-scope Git repository")]
  A -- "personal-data tag" --> DB[("Approved records, PostgreSQL")]
  P --> IX["Full-text index rows (derivative)"]
  G --> IX
  DB --> IX
  IX -- "authorize, then rank" --> R["Bounded, labelled results"]
  R --> CTX["Model context as untrusted data"]
  DEL["Delete"] --> TL["Tombstone ledger"]
  TL --> RS["Restore reconciliation"]
```

**Consequences**

- Agents can remember useful facts across sessions, but nothing they write is trusted, widened or kept long-term without the owner's approval.
- Personal and short-lived content never enters Git history, so erasure on the host does not depend on history rewriting except for approved documents that were wrongly labelled.
- The owner types a password to approve knowledge, as for publication (OD-08). One approval may cover several revisions.
- pgvector and embeddings, a separate search engine, Presidio or another data loss prevention product, a rights case tool, a processor register workflow, consent management, a retrieval cache and any collaboration ingestion are not in the first version. Each has a trigger below.
- No applicable control is waived. Transfer, processor, rights workflow, incident notification and collaboration controls wait for the gates in PM-REV-025 section 2 and block those gates until verified.
- ADR 0012 tasks B02, B09, B10, B13 and B14, ADR 0014 tasks I07 and I10, ADR 0015 tasks G02, G04, G05 and G06 and ADR 0016 task W04 gain the details in PM-REV-025 section 3.

**What would change the recommendation**

| Evidence | Change |
| --- | --- |
| K11 fixture questions show full-text search misses required results beyond the agreed threshold | Enable pgvector with a local embedding model (R2); embeddings become derivatives with labels, lineage and deletion like index rows |
| `git filter-repo` fails licence review or the history check | Rebuild the scope repository from retained approved revisions instead (same interface) |
| RM-09 designs key custody and recovery for backups | Re-evaluate S4 for exports and backup copies only |
| OD-09 answered: real personal data of other people or real client material will be processed | PM-C16-02 lawful basis and notice fields, PM-C16-04 rights workflow and a privacy risk assessment move into the first version before that data arrives |
| OD-02 answered to allow an outside AI service | PM-C16-03 transfer checks, PM-C02-04 processor qualification with retention, training use, human review, subprocessors, deletion and location for the exact account and endpoint, before the route can load |
| A backup destination outside owner-controlled media is wanted | Transfer and supplier controls for that destination first (RM-09) |
| Collaboration or messaging is activated (Phase 8) | Explicit participation, publication and processor authorization for private channels, with private-channel tests (DP-07, SR-11) |
| The scanner cannot cover a store or file type that the first version needs | Record the gap; keep that type out of persistent stores until a qualified detector exists |
| RUL-01 selects a rules engine | Retention, intake and publication rules move into it behind the same interfaces; enforcement stays at the store and approval boundaries |

## Implementation and verification

Build tasks K01 to K13, their interfaces, dependencies, positive and negative tests and done conditions are in [PM-REV-025 section 3](../reviews/2026-12-25-rm06-design-package.md#3-build-plan), interleaved with ADR 0012 tasks B01 to B15, ADR 0014 tasks I01 to I13, ADR 0015 tasks G01 to G10 and ADR 0016 tasks W01 to W09. Acceptance evidence maps to PM-V06-01 to PM-V06-08, PM-V16-01, PM-V16-02, the knowledge portion of PM-V15-08 and the first-version portions of the other PM-V IDs in section 2, and adds to PM-VTOP-03 (scoped knowledge). No task has run; no test result or measurement exists.

Before approval: the owner's answers to OD-09 and OD-10 in [PM-49](../OWNER_DECISIONS.md), approval of ADR 0012, ADR 0014, ADR 0015 and ADR 0016 or equivalent decisions, independent privacy and security review of this record, and the RM-08 gates for affected ADR approval recorded in [PM-46](../REMEDIATION_BLOCKERS.md) (BL-004 to BL-008). Build tasks may start as bounded qualification only after the RM-07 repository bootstrap safeguards are in place for executable code.

## Related documentation

- [Shared engineering knowledge](../KNOWLEDGE.md)
- [Privacy and data protection architecture](../PRIVACY_DATA_PROTECTION.md)
- [Architecture contracts](../ARCHITECTURE_CONTRACTS.md#durable-knowledge-and-recovery)
- [Control implementation design](../CONTROL_IMPLEMENTATION_DESIGN.md)
- [ADR 0012](0012-minimal-single-host-topology.md), [ADR 0014](0014-identity-scope-ownership-isolation.md), [ADR 0015](0015-governed-agent-execution-tool-model-access.md), [ADR 0016](0016-task-state-approval-effect-reconciliation.md)
- [Owner decisions](../OWNER_DECISIONS.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-06 knowledge integrity, classification and data lifecycle decision; unreviewed |
| 0.2 | 2026-12-25 | Aligned the knowledge promotion residual risk with the ADR 0016 revision 0.2 corrections from review comment 8069388467 (A1 limited to synthetic qualification, challenge-bound confirmation, no direct runtime writes); no other change; unreviewed |
