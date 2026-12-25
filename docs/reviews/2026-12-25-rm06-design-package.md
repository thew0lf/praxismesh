# RM-06 Design Package: Knowledge Integrity, Privacy and Data Lifecycle

| Document control | Value |
| --- | --- |
| Identifier | PM-REV-025 |
| Revision | 0.3 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; author-level; unreviewed; no acceptance, approval or test result claimed |
| Package | [RM-06](../REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| Decision | [ADR 0017](../adr/0017-knowledge-integrity-data-lifecycle.md) (Proposed) |
| Builds on | [PM-REV-021](2026-12-25-rm02-design-package.md) with [ADR 0012](../adr/0012-minimal-single-host-topology.md) (approved by the owner on 2026-12-25), [PM-REV-022](2026-12-25-rm03-design-package.md) with [ADR 0014](../adr/0014-identity-scope-ownership-isolation.md), [PM-REV-023](2026-12-25-rm04-design-package.md) with [ADR 0015](../adr/0015-governed-agent-execution-tool-model-access.md) and [PM-REV-024](2026-12-25-rm05-design-package.md) with [ADR 0016](../adr/0016-task-state-approval-effect-reconciliation.md) (the last three proposed, unreviewed) |

## Purpose and scope

Give the owner what is needed to approve the RM-06 decision and give a developer what is needed to start building: the applicable controls, an ordered build plan and a disposition for each of the sixteen RM-06 findings and the two primary risk records. Scope is the first version as defined by RM-02 to RM-05: one owner, one Ubuntu host, the owner's own work and synthetic data, local model only, no collaboration or external integration. It builds on [PM-05](../KNOWLEDGE.md), [PM-23](../PRIVACY_DATA_PROTECTION.md), [PM-19](../ARCHITECTURE_CONTRACTS.md#durable-knowledge-and-recovery) and [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and does not restate them.

## 1. Recommendation

Label everything before it is stored, and refuse what must never be stored. Every item that enters knowledge passes one intake gate that resolves its scope and purpose, assigns a classification and tags (unknown means Restricted), and runs deterministic detectors for credentials, synthetic canaries and payment account numbers; refused items leave only a digest. Agents may only propose knowledge in the task's own scope, with citations checked against the actual files; approval, and publication to a wider scope, use the owner approval channel from ADR 0016. Proposals and anything tagged as personal data stay in PostgreSQL, where deletion is simple; approved non-personal documents go to a Git repository per scope, where history can be rewritten for one scope if needed. Search filters by tenant, scope, classification and state before ranking and returns a small labelled result. Every derivative points to its sources, so corrections and deletions reach it at once. A daily timer applies retention; holds suspend it; deletions leave a content-free tombstone that a restore applies before anything reopens. Logs keep codes and digests in their own journal namespace. A versioned inventory lists every place data may live, and a scan checks the places against it. No new service, embedding model, data loss prevention product or compliance workflow tool. Reasons and the comparison are in ADR 0017.

## 2. Controls that apply to this decision

Only first-version needs are listed. "Portion" means the part of the PM-V case that the first version can exercise; the rest waits for the gate in the next table. All verification cases are planned and unexecuted. Framework links per subcontrol are in PM-45 and are not repeated.

### Applicable to the first version

| Subcontrol | Verification | What the first version must show | Build task | Qualifying package |
| --- | --- | --- | --- | --- |
| PM-C06-01 Data classification, minimization and lifecycle (parent) | PM-V06-01 | A synthetic restricted canary is kept out of logs, model requests and exports; an erased record is not resurrected by restore; a hold blocks disposal | K02, K07, K08, K09, K12 | RM-06 |
| PM-C06-02 Classified intake | PM-V06-02 (intake and indexing portion) | A synthetic payment account number, credential or canary is refused before storage or indexing; unknown classification is stored as Restricted and refused above the scope ceiling; a minimal authorized fixture proceeds | K01, K02 | RM-06 (model dispatch portion RM-04) |
| PM-C06-03 Retrieval and derivatives | PM-V06-03 (lineage, classification and export portion) | Search above the route limit, in another scope or of a proposal without request returns nothing; a derived index row, candidate or export item carries the highest input label; redaction does not lower a label | K05, K06, K09 | RM-06 (scope portion RM-03, diagnostics portion RM-04) |
| PM-C06-04 Retention and disposal | PM-V06-04 | Expired items are disposed of across database, Git, artifacts, journal and exports with a manifest; a hold blocks disposal; a hold past a legal maximum escalates; exports and backup copies are reported as residual until they expire, never as erased | K07 | RM-06 |
| PM-C06-05 Restore-aware lifecycle | PM-V06-05 (tombstone portion) | Restoring an export taken before a deletion leaves the deleted record unavailable in the database, index and Git history before reopening; a missing ledger keeps the system closed | K08 | RM-06 / RM-09 (grant portion RM-03) |
| PM-C06-06 Data location and flow inventory | PM-V06-06 | A synthetic canary traced through a task appears only in inventoried stores; an uninventoried directory, schema or backup destination fails the check; a payment data store in the inventory fails | K10 | RM-06 |
| PM-C06-07 Restricted-data discovery at rest | PM-V06-07 (local stores portion) | Seeded markers in each supported store, including Git history and a database dump, are found and blocked; an unsupported file type is reported as a coverage gap; a clean fixture has no finding | K10 | RM-06 (cadence RM-08) |
| PM-C06-08 Derivative propagation | PM-V06-08 | Correcting then restricting a source changes every derivative before its next use; a derivative that cannot be updated is blocked, not served stale; propagation status is recorded | K06 | RM-06 |
| PM-C16-01 Privacy rights and authorized disclosure (parent) | PM-V16-01 (disclosure portion) | No outward transfer path loads while OD-02 is local only; no raw private evidence is written to the public repository by any PraxisMesh command | K01, K09, K10 | RM-06 |
| PM-C16-02 Purpose and processing roles | PM-V16-02 (purpose portion) | A use outside a scope's `permitted_uses`, publication out of a client scope without permission and any `model_training` value are refused; no consent is recorded on anyone's behalf | K01, K04 | RM-06 |
| PM-C15-08 Model-derived content provenance | PM-V15-08 (knowledge portion) | An observation without derivation label or citations cannot be stored; a proposal cannot be offered as approved knowledge or control evidence; superseding a cited revision marks dependants stale | K03, K06 | RM-04 / RM-06 |
| PM-C01-04 Accountable authority and delegation | PM-V01-04 (knowledge promotion portion) | Approval of knowledge by an agent, through the human or agent socket, or under a revoked grant is refused | K04 | RM-08 |
| PM-C05-05 Elevation and segregation of duties | PM-V05-05 (knowledge self-approval portion) | The agent that proposed a record cannot approve or widen it; the approval account can do nothing else | K04 | RM-03 / RM-05 |
| PM-C10-05 Evidence access and lifecycle | PM-V10-05 (redaction and retention portion) | Log and decision records contain no canary, payment account number candidate, prompt or content; journal namespace retention is enforced; a hold blocks deletion of covered evidence | K07, K09 | RM-08 |
| PM-C13-02 Compatible protected backups | PM-V13-02 (manifest portion) | Export manifest includes expiry, tombstone ledger digest and inventory revision; an export missing the ledger is incomplete | K08 | RM-09 |
| PM-C13-03 Isolated restoration | PM-V13-03 (deletion portion) | Restored state stays closed until tombstones are applied, then grants are reconciled (I10) | K08 | RM-09 |
| PM-C17-03 Backpressure and bounded execution | PM-V17-03 (retrieval portion) | Result count, query length and per-query time are bounded; an over-limit request is rejected with a closed error code | K05, K11 | RM-02 / RM-05 |

Topology intent contributed to: PM-VTOP-03 (scoped knowledge), completed with RM-03 I07 and I11, through K05 and K12.

### Controls that wait, and their gate

Waiting never means waived; each blocks the named gate until verified.

| Control | Why it waits | Gate |
| --- | --- | --- |
| PM-C16-03 disclosure and transfer; PM-C02-04 processor qualification; PM-C02-05 ongoing supplier assurance | No outside AI service, cloud backup or hosting profile in the first version (OD-01, OD-02); the route loader already rejects external entries (G03) | Before any external model route, external host content access, backup destination outside owner-controlled media or hosting profile |
| PM-C16-02 lawful basis, roles and notices | Only the owner's own work and synthetic data (OD-09 working assumption); purpose and permitted uses are built now | Before personal data of anyone other than the owner, or real client material, is processed (OD-09) |
| PM-C16-04 rights request workflow (requester verification, deadlines, third-party protection) | One owner; locate, correct, delete and export are built now (K08, K10, I10) | Same gate as above, or Team mode (OD-06) |
| PM-C16-05 privacy incidents and notification; PM-C12-07 restricted data exposure case handling | Incident process is RM-09 (DP-13); the first version blocks the item and opens an owner action | RM-09 build tasks |
| Private channel participation and processor authorization for communications | No messaging, collaboration or conversation ingestion; intake has no such source type | Collaboration activation, Phase 8 |
| Embedding derivatives (labels, lineage, deletion for vectors) | No embeddings in the first version | When pgvector is enabled (ADR 0017 trigger) |
| PM-C06-07 cadence and full detector qualification per store type | Local text stores only; other types are recorded gaps and kept out | RM-08 cadence (PM-C02-03); before any new store type |
| History removal on a real Git host | Only the simulated target exists | Real publication gate (RM-07) |
| PM-C13-01 full restore with measured RPO and RTO; PM-C10-03 completeness; PM-C10-04 integrity anchors for the tombstone ledger | Recovery and evidence design are RM-08 and RM-09 | RM-09 build tasks; before real protected publication |
| PM-C16-06 personal data in security and facility records | No facility or physical security records in the first version; principal attribution in audit records is covered by PM-C10-05 | First facility or monitoring record type |
| Independent privacy review | Needs a qualified reviewer (BL-002, BL-007) | Before affected release acceptance |

## 3. Build plan

Same repository layout, test conventions and pre-condition as PM-REV-021 section 3. Test IDs are `K<task>-P<n>` (positive) and `K<task>-N<n>` (negative). Data lifecycle tests run against real PostgreSQL, real Git repositories, the real artifact directory, the real journal and real exports; detectors run on synthetic fixtures only. Synthetic payment account numbers come from published test ranges listed in a fixture allowlist by digest. No task has been started.

### Combined order with RM-02 to RM-05

B01 → B02 → B03 → I01 → I02 → I09 → I03 → B04 + I04 → I05 → W01 → W02 → **K01** → B05 → W03 → I06 → B10 → **K02** → B06 → B08 → B07 → G01 → G02 → G03 → B09 → I07 → **K03 → K05** → G04 → B11 → G05 → **K06** → G06 → **K09** → W04 → W05 → W06 → **K04** → B12 → I08 → G07 → W07 → G08 → B13 → I10 → **K07 → K08 → K10** → I11 → I12 → W08 → **K11** → G09 → **K12** → B14 → I13 → G10 → W09 → **K13** → B15.

K01 can start as written once I05 is done; K02 once B10 and the RM-07 scanner are in place.

### Changes to earlier tasks

| Task | Change | Reason |
| --- | --- | --- |
| B01 | Add packages `datapolicy`, `intake`, `lineage`, `retention`; add `git filter-repo` to the inventory with its licence marked to verify | New modules; history removal tool |
| B02 | Install creates the journal namespace configuration, the data root layout named in the inventory, and the daily retention timer; `doctor` runs `praxis data inventory check` | Bounded logs; inventory from install |
| B09 | One bare Git repository per scope under the data root; `publish` is replaced by the K03 lifecycle; `search` gains the K05 parameters | Scope isolation in history; lifecycle |
| B10 | Audit record types for intake decision, promotion, deletion, hold, disposal and discovery hit | Attributable lifecycle evidence |
| B13 | Manifest schema 2 adds `expires_at`, tombstone ledger digest and inventory revision; exports carry the ledger; `praxis export prune`; restore runs K08 before I10 | Bounded copies; no resurrection |
| B14 | Includes K11 retrieval measurements | PR-03 |
| I07 | Index rows also carry label, state, source revision digest and policy revision | Authorize before ranking |
| I10 | Restore order: tombstone reconciliation (K08), then grant suspension and confirmation | Deleted data stays deleted before access reopens |
| G02 | Catalogue adds `capture_observation` (class `knowledge`, capability `write`); `search_knowledge` gains `include_proposed`, default false | Bounded agent capture |
| G04 | `ContextBuilder.data` receives result label, state and `stale`; the route's classification limit is passed to `search`; G04-N6 stays as the second layer | Filter before context |
| G05 | Candidate derivation label is also written as `derivation` rows (K06) | Lineage for candidates |
| G06 | Redaction filter adds payment account number candidates (validated) and the inventory canaries | Minimal logs |
| W04 | Subject kinds `approval-subject.v1` (publication) and `knowledge-promotion.v1`; the helper prints the promotion summary | One approval channel |

### K01 — Labels, scope purpose and data inventory schema

- **Creates:** migration adding to `scope`: `purpose`, `permitted_uses`, `default_classification`, `max_classification`, `retention_profile`; table `retention_profile`; `src/praxismesh/datapolicy/`; `contracts/config/data-inventory.v1.json`; `config/data-inventory.yaml`.
- **Interfaces:** `Classification` ordered Public < Internal < Confidential < Restricted; tags `personal_data`, `client_restricted`, `credential`, `payment_data`; `Label(classification, tags)`; `combine(*labels) -> Label` (maximum and union); `parse_label(value) -> Label` (missing or unknown gives Restricted); `permits(scope, use) -> bool` with uses `task_execution`, `knowledge_retrieval`, `cross_scope_publication`; scope kind `client` defaults `cross_scope_publication` off. Inventory entry: `id`, `kind` (`database_schema`, `git_repositories`, `directory`, `journal_namespace`, `backup_destination`, `process_memory`), `location`, `max_label`, `purpose`, `retention_profile`, `owner_role`, `may_hold_payment_data` (must be false).
- **Depends on:** I01, I05.
- **Tests:** K01-P1 a scope with purpose and ceilings is created; `combine` and `parse_label` match a table of cases. K01-N1 an unknown or empty classification parses as Restricted. K01-N2 `permitted_uses` containing `model_training` or any unknown value is rejected by constraint. K01-N3 a label lowered by `combine` with a lower label is impossible (property table). K01-N4 an inventory entry with `may_hold_payment_data: true`, an unknown key or a missing retention profile fails validation. K01-N5 a scope whose `default_classification` exceeds `max_classification` is rejected. K01-N6 the I05 catalogue check passes for the new columns and table.
- **Done when:** unit and real-database tests pass.

### K02 — Intake gate and detectors

- **Creates:** `src/praxismesh/intake/` (`check`, detectors), `config/detectors.yaml` (custom patterns for the scanner), `tests/fixtures/restricted/` (synthetic credentials, canaries, test-range payment account numbers, allowlist by digest).
- **Interfaces:** `check(ctx, item: IntakeItem) -> Accepted(label) | Refused(code, detector, digest)`; `IntakeItem(source_type, scope_id, text, requested_label, citations)`; source types `task_observation`, `owner_note`, `repository_document`, `imported_text`; size limit 64 KiB for owner and repository items, 4 KiB for observations (placeholders); detectors: the RM-07 secret scanner on the text, canary matcher, `pan_candidates(text)` (13 to 19 digits with optional spaces or hyphens, check digit valid); refusal codes `credential`, `payment_data`, `canary`, `over_ceiling`, `purpose`, `too_large`, `unsupported_source`; every decision recorded through the audit writer with digest, never text.
- **Depends on:** K01, B10; scanner from the RM-07 bootstrap safeguards.
- **Tests:** K02-P1 an authorized minimal note is accepted with the scope's default label. K02-N1 a test-range payment account number, with and without separators, is refused with `payment_data` before any database write (PM-V06-02). K02-N2 a 16-digit number failing the check digit is accepted (false-positive control). K02-N3 a synthetic credential is refused. K02-N4 a canary outside its allowlist is refused. K02-N5 a Restricted item in a scope with ceiling Confidential is refused. K02-N6 source type `conversation`, `chat_export` or `email` is refused (DP-07). K02-N7 an item in a scope whose purpose does not permit `knowledge_retrieval` is refused. K02-N8 the decision record holds digest, detector and code only; the refused text is absent from database, journal and artifacts (scan). K02-N9 the scanner unavailable makes intake refuse with `dependency_unavailable`, never accept.
- **Done when:** all tests pass on real PostgreSQL with the selected scanner.

### K03 — Knowledge records, lifecycle and agent capture

- **Creates:** migrations for `knowledge_record`, `knowledge_revision`, `citation`; `src/praxismesh/knowledge/` lifecycle; per-scope repositories `knowledge/<tenant>/<scope>.git`; tool handler for `capture_observation`; citation checker in `src/praxismesh/broker/citations.py`.
- **Interfaces:** `propose(ctx, scope_id, text, citations, label) -> Revision` through `intake.check`; `capture_observation(task_ctx, text, citations)` writes `proposed` in the task's scope only; `Citation(kind = repository | knowledge, repository_id, path, revision, line_range, quote?)` or `(knowledge_revision_id)`; `check_citations(citations) -> list[CitationResult]` resolves each against the canonical clone or the knowledge store; states `proposed`, `approved`, `superseded`, `withdrawn`, `deleted`; flags `stale`, `quarantined`; revision provenance: author principal, delegation, task, model and version, label, citation results, created time; `commit_approved(revision)` writes to the scope repository when the label has no `personal_data` tag and stores commit and blob identifiers.
- **Depends on:** B09, I07, K02, G02.
- **Tests:** K03-P1 the agent captures an observation with a valid citation; it is `proposed` in the task's scope with full provenance. K03-N1 an observation without citations, with a citation to a missing path or revision, or with a quote absent from the cited lines is refused (AI-09). K03-N2 `capture_observation` naming another scope is refused; the record always lands in the task's scope. K03-N3 an observation over 4 KiB is refused. K03-N4 a proposal cannot be set to `approved` by any call except K04 (direct `UPDATE` as runtime role denied by privilege, since knowledge state changes only through narrow authorized functions as in ADR 0016 revision 0.2; the trigger stays as a second layer). K03-N5 an approved record tagged `personal_data` is not written to Git; one without the tag is. K03-N6 a Git blob altered on disk is detected at index rebuild and the record is quarantined. K03-N7 a scope repository is not readable by `praxis-run` or the owner account.
- **Done when:** all tests pass on real PostgreSQL and Git.

### K04 — Promotion and cross-scope publication through owner approval

- **Creates:** `contracts/approval/knowledge-promotion.v1.json`; promotion actions in `src/praxismesh/knowledge/`; helper summary in W04.
- **Interfaces:** `subject_for_promotion(action, revision_ids, destination_scope?) -> PromotionSubject` built by the server (tenant, source scope, destination scope, action `approve | supersede | withdraw | revert | publish_to_scope | lower_label`, revisions with content digests, citation results, resulting labels, destination ceiling and permission result, policy revision, approver, expiry); `promote(approval_id, subject)` consumes the approval through W04 `verify_and_consume` and applies all listed revisions in one transaction; publication creates a new record in the destination scope with a `derivation` row to the source revision and the combined label.
- **Depends on:** K03, W04.
- **Tests:** K04-P1 the owner approves three proposals with one approval; all become `approved` and are committed. K04-N1 an agent principal, the human socket or the agent socket cannot approve (PM-V01-04, PM-V05-05). K04-N2 a revision changed after the approval was created makes `promote` refuse. K04-N3 publication from a client scope without `cross_scope_publication` is refused (DP-12). K04-N4 publication of a Confidential record into a scope with ceiling Internal is refused. K04-N5 `lower_label` without approval is impossible; with approval it is recorded with reason and dependent derivatives are re-evaluated. K04-N6 a reused approval is refused (reuses W05-N1 and W05-N10 logic). K04-N7 a proposal whose citation check failed cannot be included in a subject. Promotion uses the W04 challenge-bound confirmation (ADR 0016 revision 0.2) and, through A1, is accepted only for synthetic qualification; promotion of real content where a compromised owner session is a threat waits for the stronger trusted confirmation (OD-08).
- **Done when:** all tests pass with the W04 helper on a real host.

### K05 — Scoped, classified and bounded retrieval

- **Creates:** search changes in `src/praxismesh/knowledge/search.py`; index migration (GIN index on the document vector; composite index on tenant, scope, state, classification).
- **Interfaces:** `search(ctx, query, scope_ids, max_classification, include_proposed=False, limit=10) -> SearchResult(items, excluded_by_classification: int)`; `limit` at most 50; query text at most 512 characters; statement timeout 2 seconds (placeholders); predicates on tenant (row security), scope, classification at or below `max_classification`, state `approved` (and `proposed` only when requested), not `quarantined`, not `deleted`, applied before ranking; each item: record and revision IDs, state, `stale`, label, source revision, snippet; no result cache.
- **Depends on:** K03, I07.
- **Tests:** K05-P1 an approved record in a granted scope is found with its label and revision. K05-N1 a Confidential record with `max_classification` Internal is not returned and is counted only in `excluded_by_classification`. K05-N2 a proposal is not returned unless requested; when returned it is marked `proposed`. K05-N3 quarantined and deleted records are never returned. K05-N4 `limit` above 50 or an over-long query is rejected with `invalid_request`. K05-N5 a query exceeding the statement timeout returns `dependency_unavailable` without partial content. K05-N6 the ranking query plan uses the scope and classification predicates before ranking (plan recorded in the test output; the assertion is on results, not the plan). K05-N7 results from another tenant or scope are absent (reuses I07-N1).
- **Done when:** all tests pass on real PostgreSQL.

### K06 — Lineage and derivative propagation

- **Creates:** migration for `derivation`; `src/praxismesh/lineage/`.
- **Interfaces:** `link(derived_kind, derived_id, source_revision_ids)`; derived kinds `index_row`, `candidate`, `published_copy`, `export_item`; `propagate(change: SourceChange)` with change kinds `corrected`, `label_raised`, `withdrawn`, `deleted`, called in the same transaction as the change: index rows rebuilt or removed; dependent proposals and candidates marked `stale`; published copies with a raised label get the combined label; pending exports containing the old revision blocked; `status(change_id) -> PropagationStatus`.
- **Depends on:** K03, K05, G05.
- **Tests:** K06-P1 correcting a source updates its index row; the next search returns only the corrected text. K06-N1 raising a source to Restricted removes it from Internal-limited searches and raises the label of its published copy (PM-V06-08). K06-N2 a candidate derived from a withdrawn revision is `stale` and cannot be approved for publication. K06-N3 an index row whose rebuild fails is removed, not left stale. K06-N4 an export started before a deletion and not yet written is blocked. K06-N5 a derivative without a `derivation` row cannot be stored (PM-V15-08 portion). K06-N6 propagation status is recorded for every change.
- **Done when:** all tests pass on real PostgreSQL, Git and Podman.

### K07 — Retention, holds and disposal

- **Creates:** `src/praxismesh/retention/`; `praxis retention run | plan`; `praxis hold create | release | list | review`; `deploy/systemd/praxis-retention.timer` and `.service`; migration for `legal_hold` and `disposal_record`.
- **Interfaces:** profiles (placeholders until OD-10): `proposal_unapproved` 90 days, `task_artifact` 90 days after task end, `log` 30 days, `export` 35 days, `knowledge_approved` until deleted or superseded plus 365 days, `decision_record` per RM-08 and RM-09; optional `legal_max_days` per profile; `plan()` lists due items per store; `run()` disposes of due items not under hold in database, scope repositories (removal from the tip, history per K08), artifact directory and export directory, checks the journal namespace limits, and writes a disposal manifest; `hold create(scope or record IDs, reason, review_date)` on the human socket only; a hold beyond `legal_max_days` raises an owner action; holds are never released automatically.
- **Depends on:** K03, B10, B13.
- **Tests:** K07-P1 expired proposals, artifacts and exports are disposed of and listed in the manifest. K07-N1 a held record past its date is not disposed of and stays readable only by its granted principals (PM-V06-04). K07-N2 releasing the hold makes it eligible at the next run, and both events are recorded. K07-N3 a hold extending past `legal_max_days` creates an owner action and neither disposes nor silently extends. K07-N4 a configured period longer than a recorded `legal_max_days` is rejected at configuration load. K07-N5 hold commands through the agent socket are denied. K07-N6 an overdue hold review is flagged by `hold review` and `praxis status`. K07-N7 the manifest reports export and backup copies outside the configured directories as residual, never as erased. K07-N8 the timer missing or failing is reported by `praxis doctor`.
- **Done when:** all tests pass on a real host with the timer installed.

### K08 — Deletion, tombstones and restore reconciliation

- **Creates:** `praxis knowledge delete <record> --reason`; `praxis data delete --literal-digest` for items found by K10; `src/praxismesh/lifecycle/delete.py`; ledger at `ledger/tombstones.jsonl` under the data root, outside the restore target; migration for `tombstone`; restore step in `src/praxismesh/export/`.
- **Interfaces:** `delete(ctx, record_id, reason) -> Tombstone` requires `write` on the scope and the human socket; steps in order: state `deleted` (no retrieval), `propagate(deleted)`, content and index rows removed, artifacts referenced only by this record removed, for committed revisions `git filter-repo` on the scope repository removing the blobs followed by reflog expiry and garbage collection, tombstone appended to the ledger and table; `Tombstone(id, tenant, scope, record_id, revision_ids, blob_ids, content_digests, reason_code, actor, time)` with no content; `verify_deleted(tombstone) -> bool` (no blob reachable, no row, scan clean); restore: merge ledgers from host, export and any `--tombstones <file>`, apply each, verify, then hand over to I10.
- **Depends on:** K03, K06, B13, I10.
- **Tests:** K08-P1 deleting an approved record removes it from search, database, artifacts and Git history; `verify_deleted` passes. K08-N1 after deletion, `git cat-file` cannot find the blob in the scope repository, and other scopes' repositories are unchanged. K08-N2 restoring an export taken before the deletion leaves the record unavailable in the database, index and Git history before the I10 confirmation is offered (PM-V06-05, PM-V13-03). K08-N3 restore without any ledger (host ledger missing, export lacking it) stops with the system closed. K08-N4 a newer ledger supplied with `--tombstones` is applied to an older export. K08-N5 deletion through the agent socket is denied. K08-N6 the tombstone contains no text of the record (scan of ledger and table). K08-N7 a record under hold cannot be deleted; the refusal names the hold. K08-N8 an interrupted deletion (process killed after the database step) is completed by the next `retention run` and never leaves the record retrievable.
- **Done when:** all tests pass, including one restore on a second clean virtual machine together with B13-P1 and I10-P1.

### K09 — Log and evidence minimization

- **Creates:** journal namespace configuration in `deploy/journald/`; `contracts/log/` field allowlist per event type; changes to `src/praxismesh/audit/redact.py`; `praxis doctor` checks.
- **Interfaces:** all PraxisMesh units log to namespace `praxis` with size and age limits from the `log` profile (exact journald options *to verify*); log writer rejects fields outside the allowlist for the event type; redaction masks credentials, canaries and validated payment account number candidates; no option logs request or model content; decision and audit records hold IDs, codes and digests.
- **Depends on:** B04, B10, G06.
- **Tests:** K09-P1 a normal task produces log events that validate against the allowlist. K09-N1 a task whose input contains a canary and a test-range payment account number leaves neither in the journal namespace, the system journal, decision records or audit records (PM-V06-01, PM-V10-05). K09-N2 an event with a field outside its allowlist is rejected and counted. K09-N3 setting the log level to debug does not add content fields. K09-N4 journal entries older than the configured age are gone after vacuum (time-shifted fixture). K09-N5 `praxis doctor` fails when a PraxisMesh unit logs outside the namespace.
- **Done when:** all tests pass on a real host.

### K10 — Data inventory reconciliation and restricted-data discovery

- **Creates:** `praxis data inventory check`; `praxis data scan [--store <id>]`; `praxis data find --literal`; `src/praxismesh/datapolicy/discovery.py`; coverage matrix file `config/scan-coverage.yaml`.
- **Interfaces:** `inventory_check() -> Report(discrepancies)` compares directories under the data root, application schemas and tables, configured export and backup destinations, the journal namespace and units' writable paths with the inventory; `scan(stores) -> ScanReport(findings, gaps)` runs the scanner with `config/detectors.yaml` over each scope repository including history, the artifact directory, a plain-text dump of application schemas written to a temporary directory readable only by `praxis-maint` and removed afterwards, the export directory and an export of the journal namespace; payment candidates are re-validated; a finding sets `quarantined` on the record or marks the location blocked and opens an owner action; file types not listed in the coverage matrix are reported as gaps; `find --literal` locates a value for correction or deletion and prints locations, not content.
- **Depends on:** K01, K07, B13.
- **Tests:** K10-P1 a fresh install passes the inventory check. K10-N1 an extra directory under the data root, an extra schema or an unlisted backup destination fails the check (PM-V06-06). K10-N2 a synthetic canary submitted in a task appears only in inventoried stores (trace across database, journal, artifacts, exports). K10-N3 seeded markers in a repository's history, an artifact, a database row and an export are each found and blocked (PM-V06-07). K10-N4 a file type outside the coverage matrix is reported as a gap and the scan result is "incomplete", not "clean". K10-N5 the temporary database dump is removed after the scan, also when the scan fails. K10-N6 `find --literal` output contains locations only.
- **Done when:** all tests pass on a real host.

### K11 — Retrieval benchmark and corpus growth

- **Creates:** `tests/perf/retrieval/` corpus generator (two tenants, several scopes, mixed labels and states, seeded question and expected record pairs) at three sizes (placeholders 1,000, 10,000 and 100,000 records); report template.
- **Interfaces:** measures median and 95th percentile latency per size, correctness (expected records found within the top 10), zero results outside scope or ceiling, index size and rebuild time.
- **Depends on:** K05.
- **Tests:** K11-N1 any result outside the caller's scope or classification limit fails the run regardless of latency. K11-N2 a missing size or metric marks the report incomplete and no threshold is proposed (PM-V17-04). K11-P1 a complete run produces proposed latency limits for OD-04 and a recall figure compared with the pgvector trigger in ADR 0017.
- **Done when:** three repeated runs at each size are recorded with host specification and versions.

### K12 — Data lifecycle suite

- **Creates:** `tests/lifecycle/` matrix runner; collection check that fails when a test marked `lifecycle` replaces PostgreSQL, Git, the journal or the scanner with a test double.
- **Interfaces:** matrix of item kind (owner note, agent observation, approved record, personal-data record, candidate, export item) by event (intake, retrieval, promotion, publication, correction, label raise, withdrawal, hold, expiry, deletion, restore of an earlier export, discovery scan, revocation of the scope grant).
- **Depends on:** K01 to K10, I11, W08, G09.
- **Tests:** every cell has an expected outcome and is asserted. Includes: the G09 injection corpus record in a knowledge result changes no label, scope or state; a proposal captured by a hostile scripted model is never returned as approved; restore after deletion, hold and revocation together keeps all three effective; disposal and deletion never touch another scope.
- **Done when:** the full matrix passes on a fresh virtual machine; results are handed to RM-09 and RM-11.

### K13 — Data lifecycle evidence record

- **Creates:** an evidence record under `docs/reviews/`: inventory revision and check output, detector pattern digests and coverage matrix with gaps, K12 matrix results, K02 and K09 canary results, sample decision, promotion, disposal and tombstone records (redacted), restore reconciliation output, K11 measurements.
- **Depends on:** K01 to K12, B14.
- **Done when:** submitted for independent review. Submission does not close any finding.

## 4. Finding dispositions

Every finding and risk stays open. Register status is unchanged.

| Finding | Design treatment | Evidence that would close it |
| --- | --- | --- |
| SE-06 knowledge integrity, integration authorization and private communication | Proposals only from agents, cited and checked; approval and widening through the owner approval channel; Git blob integrity check at rebuild; no integration beyond the RM-04 bridge and simulated target; no conversation ingestion | K03, K04, K12 results; G07 results; K02-N6; independent review |
| DP-02 overcollection | Closed source types, size limits, bounded observations, no transcripts, raw prompts not stored (ADR 0015), proposals expire | K02, K03-N3, K07-P1, G04-N8 |
| DP-03 unauthorized external processing | No external route loads while OD-02 is local only; classification limit enforced at retrieval and at the gateway; scope purpose checked at intake | G03-N5/N6, K05-N1, K02-N7; PM-C16-03 at its gate |
| DP-04 residency and transfers | Every store has a recorded location in the inventory; unlisted destinations fail; backup copies only to owner-controlled media | K10-N1, K10-N2; transfer controls at their gate |
| DP-05 incomplete deletion | Personal and unapproved content kept out of Git; deletion across database, index, artifacts and scope history; tombstones applied on restore; bounded export expiry | K08 results; K07-N7; K12 deletion and restore cells |
| DP-06 retention conflicts | Profiles per category, human holds with review dates, escalation on legal maximum conflict, minimal audit content | K07 results; OD-10 answer recorded |
| DP-07 private conversation exposure | No messaging feature, no conversation source type, no transcript tool; collaboration controls wait for Phase 8 | K02-N6; G07-N5 (the bridge tool list has no transcript upload); private-channel tests at the collaboration gate |
| DP-08 vendor accountability | No processor in the first version; the route loader requires supplier and terms references; inventory lists every destination | G03-N5, K10; processor register at the external route gate |
| DP-09 inferred data and derived artifacts | Derivation rows and combined labels for index rows, candidates, published copies and exports; propagation on change; inferred and model-produced content labelled | K06 results; G05-N6; K03-P1 provenance |
| DP-10 rights and transparency | Locate, correct, delete and export primitives (K10, K06, K08, I10); purpose and permitted uses recorded per scope; full rights workflow waits for OD-09 gate | K10-N6, K06-P1, K08-P1, I10 results; PM-C16-04 at its gate |
| DP-11 monitoring and evidence | Journal namespace with bounded retention, field allowlists, redaction, no content in decision records | K09 results |
| DP-12 unexpected reuse | No training path; `model_training` not permitted; client scopes cannot publish outward without recorded permission; no cross-scope retrieval | K01-N2, K04-N3, K05-N7 |
| PCI-02 accidental payment-account-data ingestion | Validated detector at intake refuses before storage; discovery at rest; inventory forbids payment data stores; synthetic test-range fixtures only | K02-N1/N2, K10-N3, K01-N4; PM-C12-07 case handling at RM-09 |
| SOC-09 confidentiality and privacy evidence | Reuses PM-23 lifecycle; decision, disposal and tombstone records hold codes and digests; evidence record K13 | K09, K13; independent review |
| AI-09 knowledge capture quality | Provenance, citations checked against artifacts, explicit promotion by the owner, no self-approval, stale marking | K03-N1, K04-N1, K06-N2 |
| PR-03 retrieval and database scaling | Scope and classification predicates before ranking, indexes, result and time limits, corpus growth benchmark | K05 results; K11 measurements; B14 |
| SR-09 poisoned retrieval or unverified findings become standards (risk record) | As AI-09 and SE-06; results always untrusted data; blob integrity; revert through approval | K03, K04, K12 injection cells, G09 corpus |
| SR-11 private or encrypted conversation reaches knowledge or model context (risk record) | As DP-07 | K02-N6; collaboration gate tests |

## 5. Owner decisions

OD-09 (whose data the first version may hold) and OD-10 (default retention periods) are added to [PM-49](../OWNER_DECISIONS.md). OD-02 already covers outside AI services, OD-06 other users and OD-08 the approval method that knowledge promotion reuses.

## 6. Scope challenge

Not in the first version, and why: pgvector, BGE-M3 or another embedding model (full-text search first; K11 decides); OpenSearch, Meilisearch or another search service (second content store to secure and delete); Microsoft Presidio or a data loss prevention product (the RM-07 scanner plus a check digit validator covers the markers the first version must find); a model-based classifier (cannot be an authorization input); a rights request case tool, consent management, a processing register product or a privacy impact assessment tool (one owner, own data; the PM-23 records are documents until OD-09 changes); a processor register workflow (no processor); per-record encryption with key destruction (needs RM-09 key custody); a retrieval cache (no measured need); knowledge graphs, automatic summarization of sessions or conversations, and cross-client "global standards" (not needed for one owner and against DP-12 by default); a fine-tuning or training export (not permitted). None of these removes a control: each control they would serve is either met by the simpler mechanism or listed in section 2 as waiting for the gate that introduces the need.

## 7. Assumptions

1. ADR 0012, ADR 0014, ADR 0015 and ADR 0016 hold, including the `praxis` and `praxis-maint` accounts, row-level security, the route classification limit and the approval channel.
2. The scanner chosen by the RM-07 bootstrap safeguards accepts custom patterns and scans plain directories and Git history; to verify when RM-07 selects it. If it cannot scan history, K10 scans a `git log -p` text stream instead.
3. `git filter-repo` passes licence review and removes blobs from a bare repository; to verify in B01 and K08. The fallback is a rebuild from retained revisions.
4. systemd on the verified Ubuntu release supports journal namespaces with per-namespace size and age limits; to verify in K09. The fallback is a dedicated log directory with a rotation rule.
5. Until OD-09 is answered: only the owner's own work and synthetic data; no personal data of other people, no real client material, no payment data.
6. Until OD-10 is answered: the placeholder retention periods in K07.
7. Placeholder limits (4 KiB observations, 64 KiB items, 50 results, 512-character queries, 2-second statement timeout, corpus sizes) are replaced by measured or reviewed values under B14, K11 and OD-04.
8. Backup copies go only to owner-controlled local media (RM-09 decides further destinations).
9. Named control owners are still pending (BL-007); roles above are proposed.

## Related documentation

- [Remediation plan](../REMEDIATION_PLAN.md)
- [Findings register](../FINDINGS_REGISTER.md)
- [Security risk register](../SECURITY_RISK_REGISTER.md)
- [Blocker register](../REMEDIATION_BLOCKERS.md)
- [Session continuity](../SESSION_CONTINUITY.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-06 design package; author-level, unreviewed |
| 0.2 | 2026-12-25 | Aligned K03-N4 and K04 with the ADR 0016 revision 0.2 corrections from review comment 8069388467 (no direct runtime writes, challenge-bound confirmation, A1 limited to synthetic qualification); no other change; author-level, unreviewed |
| 0.3 | 2026-12-25 | Recorded the owner approval of RM-02 (comment 8077708560) under Builds on; plan unchanged |
