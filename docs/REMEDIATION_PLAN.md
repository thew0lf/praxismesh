# Architecture Remediation and Reconciliation Plan

| Document control | Value |
| --- | --- |
| Identifier | PM-37 |
| Revision | 0.94 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Owner-approved treatment plan; execution and independent acceptance pending |
| Reviewed baseline | `4be0c7771656eab8b2e1ada28457f3b68ba783f8` |

## Assessment

Reconciled all 140 numbered review findings and 18 security risks into 12 shared treatment packages. Every finding has exactly one primary package; related controls may require evidence from other packages. The register retains original IDs and dispositions. Proposed roles below are accountable-role assignments for review, not confirmation that individuals have accepted responsibility. GGCLTMGT retains project decision authority. Technical controls, qualification and independent review remain unverified.

## Owner-approved execution order

Owner approved all twelve treatment packages on 2026-12-20. Work in dependency-aware order: RM-01, RM-08, RM-02, RM-03, RM-04, RM-05, RM-06, RM-07, RM-09, RM-10, RM-11, RM-12. Begin RM-01; overlapping prerequisites, notably repository bootstrap safeguards and control mapping, must be resolved before affected activities. Approval authorizes planning and design remediation, not unqualified product implementation or paid infrastructure. Individual named owners, tests and independent closure remain pending.

## Package inventory and progress

| Package | Findings | Status |
| --- | ---: | --- |
| RM-01 | 14 | Author-level static remediation complete; independent, rendering and publication verification pending |
| RM-08 | 19 | Active; 464 provisional mappings (280 PCI, 61 SOC 2, 123 ISO); structural cross-framework checks complete for this checkpoint; all 19 findings remain open; source/condition, scope, SoA, ownership, decomposition and acceptance outstanding |
| RM-02 | 12 | Design package proposed, unreviewed: [ADR 0012](adr/0012-minimal-single-host-topology.md), [ADR 0013](adr/0013-deployment-portability-contract.md), [PM-REV-021](reviews/2026-12-25-rm02-design-package.md); owner decisions OD-01 to OD-04 open; all 12 findings open |
| RM-03 | 6 | Design package proposed, unreviewed: [ADR 0014](adr/0014-identity-scope-ownership-isolation.md), [PM-REV-022](reviews/2026-12-25-rm03-design-package.md); owner decisions OD-05 and OD-06 open; all 6 findings and SR-01, SR-02 open |
| RM-04 | 13 | Design package proposed, unreviewed: [ADR 0015](adr/0015-governed-agent-execution-tool-model-access.md), [PM-REV-023](reviews/2026-12-25-rm04-design-package.md); owner decision OD-07 open, OD-02 note added; all 13 findings and SR-03, SR-04, SR-05, SR-07, SR-15 open |
| RM-05 | 10 | Design package proposed, unreviewed: [ADR 0016](adr/0016-task-state-approval-effect-reconciliation.md), [PM-REV-024](reviews/2026-12-25-rm05-design-package.md); design corrections from review comment 8069388467 applied in revision 0.2, unreviewed; owner decision OD-08 open; all 10 findings and SR-06, SR-10, SR-12 open |
| RM-06 | 16 | Design package proposed, unreviewed: [ADR 0017](adr/0017-knowledge-integrity-data-lifecycle.md), [PM-REV-025](reviews/2026-12-25-rm06-design-package.md); owner decisions OD-09 and OD-10 open; all 16 findings and SR-09, SR-11 open |
| RM-07 | 19 | Design package proposed, unreviewed: [ADR 0018](adr/0018-secure-delivery-supply-chain.md), [PM-REV-026](reviews/2026-12-25-rm07-design-package.md); owner decisions OD-11 to OD-13 open; all 19 findings, SR-08 and BL-009 open |
| RM-09 | 16 | Design package proposed, unreviewed: [ADR 0019](adr/0019-operational-security-backup-recovery.md), [PM-REV-027](reviews/2026-12-25-rm09-design-package.md); owner decisions OD-14 and OD-15 open, OD-10 note added; all 16 findings and SR-14, SR-16, SR-17, SR-18 open |
| RM-10 | 7 | Design package proposed, unreviewed: [ADR 0020](adr/0020-ai-qualification-independent-review.md), [PM-REV-028](reviews/2026-12-25-rm10-design-package.md); owner decisions OD-16 and OD-17 open; all 7 findings open |
| RM-11 | 7 | Planned |
| RM-12 | 1 | Planned |
| **Total** | **140** | Individual dispositions in PM-31 |

See [RM-01 verification record](reviews/2026-12-20-rm01-documentation-remediation.md). Counts are derived from primary mappings, not estimates.

## Recommended sequencing

1. Confirm requirements and scope; complete authoritative framework-specific mappings, control designs, named owners, tests and evidence plans before affected ADR approval. Evaluate topology and technology against those controls (RM-02–RM-08).
2. Reconcile documentation, review packages and authorize bounded prototypes (RM-01, RM-11). Verify repository bootstrap protections before introducing executable code.
3. Prove a secure local-only engineering slice, including persistence, software and DevOps task, independent review and explicit publication (RM-03–RM-07, RM-09–RM-11).
4. Validate recovery, operational security, applicable controls and evidence continuously. Expand UI, collaboration and provider profiles only after their own acceptance.
5. Record actual owners, independently re-review proposed solutions and obtain authorized architecture acceptance. Prototype findings remain open until measured; no affected product implementation with unresolved design blockers.

## Solo reference profile qualification

RM-02 and RM-09 must evaluate [OCI Always Free](OCI_SOLO_PROFILE.md) within verified account limits, with local fallback and independent backups. RM-07 verifies chargeable-resource safeguards and deployment provenance; RM-08 verifies applicable cloud controls before affected ADR approval. No paid resources or additional services are approved by this preference.

## Shared treatment packages

### RM-01 — Documentation and evidence integrity

**Proposed owner role:** Documentation / assurance. **Target:** Before architecture acceptance; portfolio at Phase 9.

**Findings:** TW-01, TW-02, TW-03, TW-04, TW-05, TW-06, TW-07, TW-08, TW-09, TW-10, TW-11, TW-12, TW-13, TW-14.

**Recommendation and design treatment:** Retain corrected design-only claims, identifiers, revision records and individual ADRs. Reconcile documentation status, requirement links, source references and diagrams. Separate publication/rendering checks from technical control evidence; retain PDF portfolio as a distribution deliverable.

**Verification and closure:** Review each TW disposition against actual document diffs; check relative links, render Mermaid and documentation site, confirm authoritative references, visually review PDFs when generated. Independently accept documentation corrections.

### RM-02 — Minimal governed topology and portability

**Proposed owner role:** Principal architecture / platform. **Target:** Phase 1 design blocker; additional targets Phase 9.

**Findings:** PA-01, PA-08, PA-11, AI-10, SW-01, SW-08, DO-01, DO-09, DO-11, PR-01, PR-05, PR-07.

**Recommendation and design treatment:** Evaluate a modular control plane, PostgreSQL with pgvector, versioned Git knowledge, bounded worker and isolated execution boundary, one local inference backend and one host adapter. Co-locate only within compatible trust boundaries. Use transactional database state and simple bounded job admission before adopting a distributed workflow engine or event bus; compare existing libraries rather than building a general-purpose engine. Keep one local deployment and one reference hosting profile, then verify additional providers. Set numerical resource/latency objectives from measurements, not assumptions.

**Verification and closure:** Approve topology ADR and exact dependency list; clean install, measure footprint and end-to-end workload; demonstrate boundary enforcement, local-only operation and portable backup/export. Record provider differences and measured scale-out triggers.

### RM-03 — Identity, tenant ownership and data isolation

**Proposed owner role:** Security / knowledge / software. **Target:** Phase 1 design blocker; Phase 2 verification.

**Findings:** PA-02, PA-09, SE-01, DP-01, SW-03, SW-04. **Primary risk records:** SR-01, SR-02.

**Recommendation and design treatment:** Use stable principal and scope IDs, verified organization context, explicit grants and ownership distinct from visibility. Tenant-qualified constraints, transaction-local RLS context and non-owner/non-BYPASSRLS runtime roles; separate migrations and backup identities. Mode expansion changes memberships/capabilities, not data ownership. Authorization revalidated at service and data boundaries and on revocation.

**Verification and closure:** Two-tenant fixture and explicit authorized/denied cases covering direct IDs, joins, search, exports, caches, workers and pooled sessions; revoked access, migration failure and Solo-to-Team expansion tests. Demonstrate unauthorized grants and cross-tenant references fail.

### RM-04 — Governed AI execution, tool and model access

**Proposed owner role:** AI / platform / security. **Target:** Phase 1 design blocker; Phase 3 verification.

**Findings:** PA-03, PA-06, SE-02, SE-03, PCI-03, PCI-04, PCI-05, SOC-04, AI-02, AI-03, AI-04, DO-05, TA-02. **Primary risk records:** SR-03, SR-04, SR-05, SR-07, SR-15.

**Recommendation and design treatment:** Separate authenticated host, control plane, sandbox and action broker. Managed host must use governed routes; classify standalone host as external and deny when policy requires. Per-task isolation, scoped mounts, no privileged host socket, limited egress, resource limits and short-lived broker identities. Separate instruction and data, check typed tool calls, model/version/region/classification and approved provider terms; deterministic authorization is authoritative, detectors advisory. Do not allow an agent to approve its own protected action.

**Verification and closure:** Synthetic injection, malformed tool output, unauthorized model/region/fallback, direct bypass, cross-workspace canaries, secret exposure, expired credentials and cleanup tests. Verify actual enforcement, not only model behavior or mocks.

### RM-05 — Task consistency, approvals and resource controls

**Proposed owner role:** Orchestration / software / AI. **Target:** Phase 1 contract blocker; Phase 3 verification.

**Findings:** PA-04, PA-07, PA-10, SE-04, AI-06, SW-02, SW-05, SW-06, PR-02, TA-04. **Primary risk records:** SR-06, SR-10, SR-12.

**Recommendation and design treatment:** Choose one task-state authority; version legal transitions and optimistic concurrency checks. Persist operation intent before external effects; approvals bind actor, target, action, argument digest, scope, artifact, policy revision and expiry. Stable operation ID, supported idempotency or reconciliation, no blind retries of uncertain outcomes. Version schemas, events and configuration, audience-scoped integration tokens, bounded payloads, backpressure, atomic budget reservations and redacted errors.

**Verification and closure:** Concurrent state/budget updates, invalid transition, stale approval, replay, changed-input, cancellation, uncertain completion, worker crash, wrong-audience token and malformed/oversized request tests. Demonstrate correct reconciliation and no duplicate protected effects.

### RM-06 — Knowledge integrity, privacy and data lifecycle

**Proposed owner role:** Knowledge / privacy / security. **Target:** Phase 1 policy; Phases 2–3 enabled functions; collaboration before Phase 8 activation.

**Findings:** SE-06, DP-02, DP-03, DP-04, DP-05, DP-06, DP-07, DP-08, DP-09, DP-10, DP-11, DP-12, PCI-02, SOC-09, AI-09, PR-03. **Primary risk records:** SR-09, SR-11.

**Recommendation and design treatment:** Authorize retrieval before ranking; retain source revisions, lineage and scope. Purpose-bound capture, classification and minimization; derivatives inherit restrictions. Explicit publication and processing authorization, provider terms/regions, separate personal and managed knowledge, no secondary training by default. Retention/hold rules, deletion tombstones, cache/index invalidation, restore reconciliation and vendor deletion; no silent indexing of private communications. Exclude actual card data and use synthetic fixtures. Design rights and breach workflows without building an unnecessary GRC product.

**Verification and closure:** Cross-scope keyword/vector and direct-ID denial; poisoning and stale-source fixtures; classification and transfer denial; delete/restore/revocation tests, retention/hold exercise, rights workflow, telemetry canaries, provider term change and private-message publication denial. Benchmark scoped search and corpus growth.

### RM-07 — Secure delivery, licensing and supply-chain integrity

**Proposed owner role:** Release / security / licensing. **Target:** Phase 1 bootstrap and before every adoption or release.

**Findings:** SE-05, PCI-06, PCI-12, SOC-05, ISO-04, LIC-01, LIC-02, LIC-03, LIC-04, LIC-05, LIC-06, LIC-07, LIC-08, LIC-09, SW-07, DO-02, DO-03, DO-04, TA-03. **Primary risk records:** SR-08.

**Recommendation and design treatment:** Apply layered pre-commit, outgoing-history and server-side/managed publication controls. Classify refs and real environments independently; isolated PR jobs, scoped workload identity, protected production promotion, synthetic approved data. Review exact dependencies, editions, checkpoints and assets, SPDX expressions, obligations and distribution; SBOM, notices and signed/attested immutable artifacts. Protect IaC state and plans, pin actions, scan artifacts and verify actual host capability. Reuse existing scanners and CI; do not introduce a license or CI platform.

**Verification and closure:** Synthetic DLP and secret tests (including intermediate commits), protected merge/tag and API publication denial, pipeline isolation, unauthorized apply, license denial, SBOM completeness, provenance/tampering and artifact promotion tests. Review actual repo rules, dependencies and distribution evidence before release.

### RM-08 — Unified compliance, accountability and control evidence

**Proposed owner role:** Compliance / assurance / security. **Target:** Phase 1 applicability and mapping; continuous evidence; Phase 6 consolidation.

**Findings:** PA-12, PCI-01, PCI-07, PCI-08, PCI-10, PCI-11, SOC-01, SOC-02, SOC-03, SOC-06, SOC-10, ISO-01, ISO-02, ISO-03, ISO-06, ISO-07, ISO-08, ISO-09, ISO-10. **Primary risk records:** SR-13.

**Recommendation and design treatment:** One control/evidence register with framework version, applicability, scope, risk, owner, control, expected cadence, test, evidence hash, exception and remediation. Assess CDE influence and responsibility; define scoped SOC system/commitments and ISMS with SoA including all Annex A reference controls, necessary additional controls and justified exclusions. Obtain authorized standard text and map individual requirements before affected implementation. Reuse evidence across frameworks, protect audit completeness and separation of duties; assign organizational and supplier responsibilities and independent review.

**Implementation planning:** Complete [PM-39](CONTROL_REGISTER.md), [PM-40](PCI_DSS_IMPLEMENTATION_MATRIX.md), [PM-41](SOC2_IMPLEMENTATION_MATRIX.md) and [PM-42](ISO27001_IMPLEMENTATION_MATRIX.md) before affected ADR approval and final architecture acceptance. Record individual requirement, control design, technology, owner, test, cadence, evidence, applicability and responsibility. Revisit previous findings when mapping reveals a conflict.

**Verification and closure:** Review applicability and all required control mappings with authorized sources, SoA, supplier responsibility matrix, audit population completeness, evidence integrity, review cadence, exceptions and corrective actions. Record actual owners and qualified independent assessment; do not claim formal compliance from architecture alone.

### RM-09 — Operational security, recovery and resilience

**Proposed owner role:** Platform / security / operations. **Target:** Phase 1 operational design; recovery Phase 2; continuous validation.

**Findings:** PA-05, SE-07, SE-08, SE-09, DP-13, PCI-09, SOC-07, SOC-08, ISO-05, DO-06, DO-07, DO-08, DO-10, DO-12, PR-04, PR-06. **Primary risk records:** SR-14, SR-16, SR-17, SR-18.

**Recommendation and design treatment:** Define compatible restore manifest across database, Git, artifacts, task/evidence records; protected separate backup keys, derived-index rebuild and deletion/revocation reconciliation. Maintain health, security alerts, protected audit and redacted telemetry; fail closed on missing policy, emergency stop, credential revocation, incident and patch procedures. Version releases, preflight and forward recovery. Keep existing RPO/RTO as design targets, use bounded telemetry cardinality and retention.

**Verification and closure:** Restore complete usable system, verify integrity and revoked grants/deleted data, measure RPO/RTO. Simulate dependency loss, policy failure, security alert, incident containment, patch and interrupted upgrade. Verify detector false positives/negatives, resource limits, alert delivery and audit integrity.

### RM-10 — AI qualification and independent engineering review

**Proposed owner role:** AI / assurance. **Target:** Phase 1 selection criteria; Phase 3 qualification.

**Findings:** AI-01, AI-05, AI-07, AI-08, AI-11, PR-08, TA-05.

**Recommendation and design treatment:** Qualify exact backend, checkpoint and host using versioned synthetic software and IaC tasks, deterministic assertions, repeated live trials and measured correctness, latency, resource usage and cost. Use independent review context, seeded defects and human acceptance; avoid relying on model consensus. Requalify changes to model, prompts, tools, retrieval or policy. Use one evaluated backend and optional authorized external route.

**Verification and closure:** Compare direct-host baseline and governed workflow; measure task correctness, seeded-defect detection, false positives, policy denials, cost and variability; test approved rollback/fallback and local-only operation. Keep no private raw prompts by default.

### RM-11 — Testing, maintenance and engineering acceptance

**Proposed owner role:** Software / QA / assurance. **Target:** Phase 1 test design; all affected releases.

**Findings:** SW-09, SW-10, SW-11, TA-01, TA-06, TA-07, TA-08.

**Recommendation and design treatment:** Use stable test IDs with requirement/finding references and shared synthetic fixtures. Native unit and contract tests, real database/runner integration, deterministic PR gates and scoped live AI evaluation. Maintain compatibility and upgrade tests, meaningful assertions and reproducible regression before/after; quarantine only with owner/expiry and never suppress mandatory controls. Independent verification and human closure.

**Verification and closure:** Complete requirement/finding-to-test traceability, clean reproducible CI, synthetic negative checks, compatibility and regression evidence, documented reviewed exceptions, independent reviewer and authorized acceptance.

### RM-12 — Accessible UI and design-system boundary

**Proposed owner role:** Frontend / accessibility / licensing. **Target:** Before affected UI implementation; Phase 8 verification.

**Findings:** UI-01.

**Recommendation and design treatment:** Preserve CLI-first basic package. Define accessible tokens, navigation, feedback, responsive patterns and light/dark/system themes independently of component library. Evaluate one cohesive foundation and specialist dependencies only when needed; no mandatory shadcn/ui or React selection.

**Verification and closure:** Evaluate prototype against WCAG 2.2 AA, keyboard/focus, themes and responsive behavior; verify authorization, licensing and bundled assets before UI release.


## RM-08 execution evidence

[PM-REV-018](reviews/2026-12-20-rm08-control-design.md) records the initial control-design treatment for all 19 findings and SR-13. [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md) establishes 17 control bundles and 17 stable verification intents. Full authoritative text access, individual mapping, scope, named owners and qualification remain blockers; do not approve affected ADRs. Keep RM-08 active. Complete feasible source acquisition and individual mapping first; track external dependencies in [PM-46](REMEDIATION_BLOCKERS.md).

PCI Requirement 1 reconciliation is recorded in [PM-40](PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-1-source-reconciliation). Continue the remaining requirements and appendices; see PM-46 for SOC 2/ISO access and acceptance gates. No individual finding is closed.

PCI Requirement 2 adds 11 mapped IDs in [PM-40](PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-2-source-reconciliation), cumulative 30. Resume at Requirement 3 while preserving all gates.

PCI Requirements 3–4 add 35 source-linked design and verification intents in PM-40 (65 cumulative); resume at Requirement 5. Complete source applicability and procedure reconciliation before affected ADR approval. No finding closure.

PCI Requirement 5 adds 13 source-linked design and verification intents in PM-40 (78 cumulative). Continue Requirement 6, preserving source, scope, ownership and independent acceptance obligations. No finding closure.

PCI Requirement 6 adds 19 source-linked IDs including superseded 6.4.1 (97 cumulative). Continue Requirement 7. Publication bootstrap remains tracked separately in PM-46; no finding closure.

PCI Requirement 7 adds 12 source-linked design and verification intents (109 cumulative including historical 6.4.1). Continue Requirement 8; BL-009 remains open. No finding closure.

## Project responsibility qualification

Apply the owner-approved charter boundary across RM-01–RM-12. Identify project-owned resources, external service responsibilities, integration controls and dependency evidence. Reuse enterprise services instead of recreating them. Verify project-side controls and dependency failure behavior; do not extend operational objectives to provider-wide infrastructure.

## Multi-repository and modernization planning

Review PM-R25/PM-R26 and ONB-01/MOD-01 during architecture reconciliation. RM-03 resolves project/repository/component ownership and authorization; RM-04 checkout/execution boundaries; RM-05 cross-repository state and partial effects; RM-06 scoped knowledge and provenance; RM-07 protected publication/provider qualification; RM-08 applicable controls; RM-11 cross-repository tests. RM-02 validates measured resource footprint. Preserve existing review findings and mappings; these scope requirements are tracked separately. Dedicated MOD-02–05 remain future milestones, not new initial-release blockers.

## Technology-aware security backlog

PM-R27 / [PM-47](TECHNOLOGY_AWARE_SECURITY.md) preserves SEC-001–SEC-018. Integrate the proposed requirements into RM-08 control design, RM-04 execution isolation, RM-07 secure delivery/licensing, RM-09 continuous vulnerability management, RM-11 test/evidence and PM-43 onboarding. TAS-01 is a pre-ADR design obligation; TAS-02/03 qualify required safeguards as delivered; TAS-04 expands supported adapters incrementally. Reuse existing tools and CI, not a standalone scanner platform. No change to the active RM-08 source reconciliation or blocker register. Existing findings retain their IDs and dispositions.

## Scope and decision boundaries

All applicable security, privacy, licensing and compliance controls remain mandatory. Reuse established components and existing evidence tools. No additional product capability, mandatory service or license exception is approved by this plan. A minimal topology is a candidate for bounded qualification; exact dependencies, resource measurements, control mappings and authorized assessment scope require approval and evidence. Keep original release gates and nine phases.

## Exit conditions

- [x] Every current finding and security risk mapped to a shared treatment.
- [x] Owner approved consolidated treatment plan and execution order (2026-12-20).
- [ ] Confirm proposed roles, named accountable owners, individual verification and milestones.
- [ ] Resolve blocking design decisions and record accepted ADRs and applicable control mappings.
- [ ] Independently re-review treatments and validate bounded qualification results.
- [ ] Obtain owner architecture acceptance before affected product implementation.
- [ ] Implement and independently verify each finding before closure.

## Related documents

- [Findings register](FINDINGS_REGISTER.md)
- [Remediation process](REMEDIATION_PROCESS.md)
- [Architecture contracts](ARCHITECTURE_CONTRACTS.md)
- [Risk register](SECURITY_RISK_REGISTER.md)
- [Delivery scope](DELIVERY_SCOPE.md)

PCI Requirement 8 adds 29 source-linked design and verification intents (138 cumulative including two historical IDs). Continue Requirement 9. No finding closure.

PCI Requirement 9 adds 27 source-linked design and verification intents (165 cumulative including two historical IDs). Continue Requirement 10. No finding closure.

PCI Requirement 10 adds 27 source-linked design and verification intents (192 cumulative including three historical IDs). Continue Requirement 11. No finding closure.

PCI Requirement 11 adds 21 draft design and verification intents (213 cumulative including three historical IDs). Selected source excerpts checked; full reconciliation remains open. Continue Requirement 12. No finding closure.

PCI Requirement 12 adds 37 draft design and verification intents (250 cumulative including three historical IDs). All 12 main groups have draft mappings; reconcile Appendix A and remaining source conditions, then SOC 2 and ISO 27001. No finding closure.

Appendix A1/A2 adds 10 source-linked design and verification intents (260 cumulative IDs, including three historical main rows). Continue A3. No finding closure.

Appendix A3 adds 20 source-linked design intents (280 cumulative including three historical main rows). Initial B–G disposition recorded. Next: complete PCI source/index and applicability reconciliation, then SOC 2 and ISO 27001. No finding closure.

PCI structural reconciliation: all 250 main IDs match a separate non-authoritative index; all 280 detailed IDs match unique verification IDs and defined control references. Seven selected design corrections applied. Full normative procedure and applicability review remains open in BL-004/007/008; proceed with feasible SOC 2 criteria drafting without claiming PCI acceptance or closing findings.

SOC 2 CC1–CC5: 17 draft designs and verification intents published against selected criterion and point-of-focus excerpts from the AICPA red-lined reference. Continue CC6–CC9; preserve clean edition, Description Criteria, actual engagement scope and PCI reconciliation dependencies. No finding closure.

SOC 2 CC6–CC9 adds 16 draft designs and verification intents, completing all 33 common criterion drafts. Continue availability, processing integrity, confidentiality and privacy category mappings. Clean edition, Description Criteria, formal engagement scope, ownership and independent acceptance remain open. No finding closure.

SOC 2 additional categories: 28 draft designs added (3 availability, 5 processing integrity, 2 confidentiality, 18 privacy); all 61 provisional criteria mapped. Continue ISO/IEC 27001 drafting while retaining SOC 2 clean-source, Description Criteria, full source/index, actual scope and acceptance dependencies. No finding closure.

ISO/IEC 27001 clauses 4–10: 30 leaf-clause draft designs and test intents. Authorized previews confirm structure and selected requirements through 6.3; ISO/IAF amendment guidance checked. Clauses 7–10 full text and all lettered requirements remain to be reconciled with licensed sources. Next: Annex A organizational control drafts. No finding closure.

ISO Annex A organizational controls: 37 draft designs and verification intents added (67 ISO designs cumulative). BIS-hosted adoption text and a secondary control index support preliminary reconciliation; PDF visual retrieval failed and full licensed-source qualification remains outstanding. Next: A.6 and A.7. No finding closure.

Shared rules engine (PM-R28/PM-48) is a cross-cutting capability; compliance profiles are one consumer. Define minimum contract before affected ADRs. EU/France initial candidates; Australia, China and other packs demand-driven. No exhaustive country mapping or change to active RM-08 order. Resume ISO A.6/A.7; preserve all existing findings, risks and blockers.

ISO Annex A people and physical controls: 22 draft designs and verification intents added (89 ISO total; 430 combined compliance designs). International edition listing and public index checked; full licensed text and actual scope/SoA remain pending. PM-R28 rules capability retained as cross-cutting, with no country-specific mapping or HR/facility-management feature expansion. Next: A.8 technological controls. No finding closure.

ISO Annex A technological controls: 34 draft designs and verification intents added (123 ISO total; 464 combined compliance designs). All planned framework inventories now draft-mapped, not verified normative completeness. Official international edition and public technical-control index checked. Next: RM-08 cross-framework structural and applicability/evidence gap review; retain all source, scope, ownership, SoA and independent acceptance prerequisites. No finding closure.

RM-08 consolidation: [structural review](reviews/2026-12-20-rm08-control-design.md#cross-framework-consolidation--author-level-structural-review) records 464 distinct draft verification IDs, 1509 valid shared-control links and each of the 19 open finding dispositions. Rechecked publisher access. Continue available PCI source/condition reconciliation, then remaining feasible SOC 2/ISO work; do not accept or abandon RM-08. No change to authorized execution order.

PCI source follow-up: actual visual checks of printed pages 25–26, 152 and 369–379 plus publisher FAQ/guidance checks are recorded in PM-40. PM-48 now adds six timing/exception verification intents (16 total) reusable across domains. Individual PCI source and procedure reconciliation, SOC 2 clean text/Description Criteria, ISO licensed text, scope, ownership and independent acceptance remain open. Next: audit high-impact individual PCI conditions/locators and correct discrepancies rather than repeat inventory counting. No finding closure.

PCI high-impact source pass: 11 requirement rows refined using 13 actually inspected page images, with specific procedure locators and additional evidence qualification. Retain other PCI source/condition work and SOC 2/ISO dependencies; prepare bounded RM-02 topology options without accepting affected ADRs. No finding closed.

Non-conflicting RM-02 preparation: [PM-36](PLATFORM_ENGINEERING.md#rm-02-bounded-topology-qualification-plan) records three candidate topologies, twelve planned qualification IDs mapped to all twelve RM-02 findings, synthetic software/DevOps workloads and a provider capability contract. RM-08 remains primary and all source, scope, owner and independent acceptance dependencies are retained. No topology/technology selection, prototype execution, resource provisioning or finding closure.

SOC 2 source follow-up: rechecked clean TSC and Description Criteria account requirements, corrected exposure-draft announcement dates, and prepared nine system-description work items (PM-41). Non-conflicting RUL-01 preparation: PM-48 compares OPA, CEL, DMN and a narrow typed reference, with 16 common synthetic scenarios tied to existing verification IDs. Exact source/conditions, implementation selection, measurements and independent acceptance remain pending. Owner review queue in session continuity; no change to RM-08 primary sequence.

RM-08 decomposition follow-up: [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#rm-08-independently-testable-subcontrols) adds twenty narrower control and verification designs covering scope, risk/supplier qualification, audit evidence and physical/people responsibilities, with 98 initial validated parent-compatible crosswalk links. Rechecked PCI scoping source and publisher access; all remaining source, actual applicability, ownership, detailed decomposition and independent acceptance remain open. Owner review queue marked reviewed in conversation; not final acceptance. Next: extend requirement-to-subcontrol crosswalk and derive remaining architecture-package control boundaries; continue candidate qualification preparation without selecting technologies prematurely.

2026-12-21: owner approved the detailed RM-08 design direction and continuation. PM-45 adds 22 independently testable proposed subcontrols for five execution and deployment families with 132 parent-compatible links. Total narrower controls: 42 across nine families. Remaining source, formal applicability, scope, named ownership, narrower mapping and independent acceptance remain open. Continue the eight remaining control families, then reconcile candidate requirements and prepare bounded RM-02/RUL-01 evaluation. No final ADR, product implementation or finding closure.

2026-12-21: owner approved continuation and requested checks. PM-45 contains 74 narrower designs across all 17 families and 388 representative links. Initial decomposition complete; exact requirement-level coverage, source, applicability, ownership and independent acceptance remain open. Static audit follows; no finding closed.

2026-12-21: [whole-tree static audit](reviews/2026-12-21-static-control-audit.md) completed on the 94-file checkpoint. All structural ID, assignment and reference checks passed after correcting parser artifacts; 206 entirely unlinked framework rows and 1,168 parent-pair gaps remain. Use the explicit worklist, prioritize applicable basic-package requirements, and add genuinely relevant narrower tests as needed. All nine blockers, independent acceptance and source/actual scope dependencies remain. No finding closed.

2026-12-21 follow-up: reviewed draft requirement assertions against existing narrower controls for all previously unlinked SOC 2 and ISO rows and seven PCI audit-event rows. Added 87 targeted links. Revalidated all 475 unique links against the 464 existing verification rows and their parent families. Coverage: 304/464 rows, 423/1509 parent pairs; 160 rows and 1086 parent pairs remain. These are draft semantic mappings and structural checks, not source or runtime verification. Historical source inspection statements have not been independently reproduced; treat them as provisional, including national adoption references. International ISO/IEC remains the baseline. No new source access, independent acceptance or runtime tests claimed.

2026-12-21 follow-up: assigned initial narrower-control links for all 160 previously unlinked PCI draft rows based on their existing design assertions. Added 161 links. All 464 framework rows now have at least one narrower-control link; 636 unique links cover 584/1509 parent-family pairs, leaving 925 parent pairs without narrower coverage. Historical and conditional PCI rows retain their original disposition; a crosswalk link neither activates a historical requirement nor authorizes an excluded feature. All link identifiers and parent compatibility were revalidated. This is an initial draft crosswalk, not a complete semantic or normative validation, implemented control, or executed test. Remaining pairs require actual design review and source/scope reconciliation; do not mechanically generate links simply to eliminate gaps.

2026-12-21: reconciled all 125 remaining audit-family parent pairs against existing draft requirement assertions. Added PM-C10-08 for procedure/accountability evidence governance where existing event-specific controls were insufficient. All 168 PM-C10 pairs now have initial narrower coverage; 75 subcontrols, 761 links, 709/1509 covered parent pairs; 800 remain. This is a draft design reconciliation and structural validation, not full normative review, actual applicability or executed controls.

2026-12-22, proposed and unreviewed: reconciled all 97 uncovered PM-C05 identity pairs in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#identity-family-semantic-reconciliation): 46 linked to existing subcontrols, 14 linked to new PM-C05-07 to PM-C05-09, 37 unresolved with reasons. Zero structural errors; 78 subcontrols, 822 links, 769/1509 covered parent pairs; 740 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-22, proposed and unreviewed: reconciled all 55 uncovered PM-C03 network and execution boundary pairs in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#network-and-execution-boundary-family-semantic-reconciliation): 12 linked to existing subcontrols, 8 linked to new PM-C03-06 and PM-C03-07, 35 unresolved with reasons. Zero structural errors; 80 subcontrols, 842 links, 789/1509 covered parent pairs; 720 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-22, proposed and unreviewed: reconciled all 33 uncovered PM-C15 governed workflow pairs in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#governed-workflow-family-semantic-reconciliation): 8 linked to existing subcontrols, 6 linked to new PM-C15-07 and PM-C15-08, 19 unresolved with reasons. Zero structural errors; 82 subcontrols, 858 links, 803/1509 covered parent pairs; 706 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-22, proposed and unreviewed: reconciled all 80 uncovered PM-C06 data protection and lifecycle pairs in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#data-protection-and-lifecycle-family-semantic-reconciliation): 16 linked to existing subcontrols, 13 linked to new PM-C06-06 to PM-C06-08, 51 unresolved with reasons. Zero structural errors; 85 subcontrols, 893 links, 832/1509 covered parent pairs; 677 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-22, proposed and unreviewed: reconciled all 49 uncovered PM-C09 software change and release pairs in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#software-change-and-release-family-semantic-reconciliation): 10 linked to existing subcontrols, 14 linked to new PM-C09-06 and PM-C09-07, 25 unresolved with reasons. Zero structural errors; 87 subcontrols, 918 links, 856/1509 covered parent pairs; 653 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-22, proposed and unreviewed: reconciled all 67 uncovered PM-C02 risk, supplier and competence pairs in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#risk-supplier-and-competence-family-semantic-reconciliation): 6 linked to existing subcontrols, 4 linked to new PM-C02-07, 57 unresolved with reasons. Zero structural errors; 88 subcontrols, 929 links, 866/1509 covered parent pairs; 643 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-22, proposed and unreviewed: reconciled all 55 uncovered PM-C11 assurance and testing pairs in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#assurance-and-testing-family-semantic-reconciliation): 18 linked to existing subcontrols, 10 linked to new PM-C11-06, 27 unresolved with reasons. Zero structural errors; 89 subcontrols, 961 links, 894/1509 covered parent pairs; 615 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-22, proposed and unreviewed: reconciled all 22 uncovered PM-C16 privacy and personal data pairs in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#privacy-and-personal-data-family-semantic-reconciliation): 4 linked to existing subcontrols, 3 linked to new PM-C16-06, 15 unresolved with reasons. Zero structural errors; 90 subcontrols, 968 links, 901/1509 covered parent pairs; 608 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-22, proposed and unreviewed: reconciled all 34 uncovered PM-C01 scope, governance and accountability pairs in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#scope-governance-and-accountability-family-semantic-reconciliation): 7 linked to existing subcontrols, 4 linked to new PM-C01-07, 23 unresolved with reasons. Zero structural errors; 91 subcontrols, 979 links, 912/1509 covered parent pairs; 597 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-22, proposed and unreviewed: reconciled all 27 uncovered PM-C13 backup and recovery pairs in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#backup-and-recovery-family-semantic-reconciliation): 8 linked to existing subcontrols, 5 linked to new PM-C13-06, 14 unresolved with reasons. Zero structural errors; 92 subcontrols, 993 links, 925/1509 covered parent pairs; 584 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-23, proposed and unreviewed: reconciled all 31 uncovered PM-C14 physical, device and media pairs in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#physical-device-and-media-family-semantic-reconciliation): 8 linked to existing subcontrols, 8 linked to new PM-C14-06 and PM-C14-07, 15 unresolved with reasons. Zero structural errors; 94 subcontrols, 1010 links, 941/1509 covered parent pairs; 568 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-23, proposed and unreviewed: reconciled all 52 uncovered PM-C04 configuration and component inventory pairs in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#configuration-and-component-inventory-family-semantic-reconciliation): 7 linked to existing subcontrols, 6 linked to new PM-C04-06, 39 unresolved with reasons. Zero structural errors; 95 subcontrols, 1023 links, 954/1509 covered parent pairs; 555 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-23, proposed and unreviewed: reconciled all 72 uncovered PM-C07 cryptography and key lifecycle pairs in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#cryptography-and-key-lifecycle-family-semantic-reconciliation): 3 linked to existing subcontrols, 12 linked to new PM-C07-06 to PM-C07-08, 57 unresolved with reasons. Zero structural errors; 98 subcontrols, 1040 links, 969/1509 covered parent pairs; 540 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-23, proposed and unreviewed: reconciled all 39 uncovered PM-C08 threat exposure and malware pairs in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#threat-exposure-and-malware-family-semantic-reconciliation): 1 linked to existing subcontrols, 11 linked to new PM-C08-06 and PM-C08-07, 27 unresolved with reasons. Zero structural errors; 100 subcontrols, 1053 links, 981/1509 covered parent pairs; 528 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-23, proposed and unreviewed: reconciled all 86 uncovered PM-C12 incident detection and response pairs in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#incident-detection-and-response-family-semantic-reconciliation): 14 linked to existing subcontrols, 13 linked to new PM-C12-06 to PM-C12-08, 59 unresolved with reasons. Zero structural errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: reconciled the single uncovered PM-C17 resource and capacity pair in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#resource-and-capacity-family-semantic-reconciliation): none linked, no new subcontrol, 1 unresolved with a reason (ISO 5.1 leadership and resource decisions belong to PM-C01-05 and PM-C01-07). Zero structural errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the recorded PM-C05 review corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#identity-correction-pass): tightened PM-V05-02, PM-V05-03, PM-V05-05, PM-V05-06 and PM-V05-07; marked PCI 6.2.3.1 partial; kept PCI 3.7.6 unresolved. No link added or removed. Zero structural errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, 37 of them PM-C05. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the recorded PM-C03 review corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#network-and-execution-boundary-correction-pass): tightened the PM-C03-07 contract and PM-V03-07 with detection content currency, unavailable or failed content update and covert outbound channel cases; kept PCI 6.2.4, 7.2.1, 7.3.3 and 10.6.2 unresolved for PM-C03. No link added or removed. Zero structural errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, 35 of them PM-C03. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: reviewed the recorded PM-C15 corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#governed-workflow-correction-pass): both requests naming PM-C15 were already satisfied by the first pass, and no recorded comment asks for a PM-C15 subcontrol, link, assertion or test change. No link added or removed. Zero structural errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, 19 of them PM-C15. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: reviewed the recorded PM-C06 corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#data-protection-correction-pass): the pair reconciliation request was already satisfied by the first pass, and the retention and hold ownership boundary stated in the PM-C13 review already matches PM-C06-04 and PM-C13-06. No recorded comment asks for a PM-C06 subcontrol, link, assertion or test change. No link added or removed. Zero structural errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, 51 of them PM-C06. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the recorded PM-C09 review corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#software-change-and-release-correction-pass): tightened the PM-C09-02 contract and PM-V09-02 with seeded-defect review effectiveness, and the PM-C09-06 contract and PM-V09-06 with unclassifiable change, safeguard loss, incomplete or stale scan result, configuration deviation and overdue patch cases; marked PCI 2.2.1, 6.3.3 and the earlier PCI 6.2.3 link as partial; kept PCI 11.4.2, 11.4.3 and SOC CC5.2 unresolved for PM-C09. No link added or removed. Zero structural errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, 25 of them PM-C09. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the recorded PM-C02 review corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#risk-supplier-and-competence-correction-pass): tightened the PM-C02-07 contract and PM-V02-07 so a migration plan, its approval or a risk acceptance cannot authorize continued use of a mandatorily prohibited protocol or suite, with a negative fixture; tightened the PM-C02-05 contract and PM-V02-05 with provider evidence scoped to each relied-on location and overdue location review cases. No link added or removed. Zero structural errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, 57 of them PM-C02. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the recorded PM-C11 review corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#assurance-and-testing-correction-pass): tightened the PM-C11-03 contract and PM-V11-03 with assignment-time qualification and independence rejection and an independent check of PM-C09-02 seeded-defect review evidence; tightened the PM-C11-05 contract and PM-V11-05 so recovery deficiencies and security findings close separately. Marked the PCI 11.1.2 link to PM-C11-03 partial, kept PCI 6.2.3 unresolved for PM-C11 and tracked questionable PM-C11-01 parent references for explicit reconciliation. No link added or removed. Zero structural errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, 27 of them PM-C11. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the recorded PM-C16 review corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#privacy-and-personal-data-correction-pass). The PM-C16-06 contract and PM-V16-06 now reject a configured retention period longer than the recorded legal maximum. They also suspend disposal of a record under a recorded legal hold until the hold is released, and escalate a hold that would exceed the legal maximum without choosing either automatically. SOC 2 CC7.4 and ISO A.8.33 stay unresolved for PM-C16. No link added or removed. Zero structural errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, 15 of them PM-C16. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the recorded PM-C01 review corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#scope-governance-and-accountability-correction-pass). The PM-C01-07 contract and PM-V01-07 now require an explicit recorded disposition for every context item, which may be no action with rationale. They also require a measure for every objective, or a recorded justification with an owner-approved alternative evaluation where it cannot practicably be measured, and never a silent omission. The ISO A.5.36 link to PM-C01-06 is marked partial and limited to corrective closure; periodic adherence sampling stays an explicit gap. ISO A.8.27 stays unresolved for PM-C01. No link added or removed. Zero structural errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, 23 of them PM-C01. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the recorded PM-C13 review corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#backup-and-recovery-correction-pass). The PM-C13-06 contract and PM-V13-06 now distinguish decrypt-only retirement from destruction: a retired key version cannot encrypt a new backup copy, and destruction stays blocked until disposition of the last dependent copy is recorded, after which the block is released to PM-C07-08. A copy set without a copy whose failure domain, including identity and key dependencies, is explicitly independent of the primary state is an open recovery deficiency, not a flag. PM-V13-02 gained a PM-C07-04 integration fixture for copied-backup unreadability, and PM-C13-05 and PM-V13-05 now close a recovery deficiency only after a passing restore retest. The SOC 2 CC7.4 and ISO A.5.23 links are marked partial; PCI 3.5.1.2 and 6.5.1 stay unresolved for PM-C13. No link added or removed. Zero structural errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, 14 of them PM-C13. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the recorded PM-C14 review corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#physical-device-and-media-correction-pass). PM-C14-07 and PM-V14-07 now state PM-C14-07 as the admission posture decision owner with explicit baseline, session, network, malware and encryption interfaces. They reject an exception that would override a mandatory prohibition, honour an exception only within its recorded scope while its compensating measures are present, and end affected sessions when posture becomes stale or an exception expires. PM-C14-06 and PM-V14-06 add missing escort, departure before credential expiry, actual entry denial after termination and overdue access review fixtures; a recorded absence of a project-controlled area is scope evidence, not a pass or applicability decision. PM-C14-02 and PM-V14-02 require provider evidence current under PM-C02-05 for each relied-on location. The PCI 9.4.4 and ISO A.5.11 links are marked partial; PCI 9.4.5 and 9.4.5.1 stay unresolved for PM-C14. No link added or removed. Zero structural errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, 15 of them PM-C14. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the recorded PM-C04 review corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#configuration-and-component-inventory-correction-pass). PM-C04-06 and PM-V04-06 now reconcile the inventory against a discovery source independent of the inventory and of each safeguard's own enrollment records. Missing or stale enrollment evidence fails closed, a registered asset absent from the scan population is flagged, and an exception that would waive a mandatory safeguard is rejected. PM-C04-06 is stated as the population comparison owner only, consuming without duplicating PM-C14-07 admission decisions. PM-C04-02 and PM-V04-02 now supply exact artifact coordinates for PM-C08-06 matching, record an unresolvable version as unresolved and flag an unchanged installed version after a recorded remediation. Following the later PM-C08 review, advisory matching stays with PM-V08-06; the PCI 6.3.1 and 6.3.3 and ISO A.8.8 links to PM-C04-02 are marked partial. Trustworthy time, trust separation and media disposal remain with PM-C10-07, PM-C03-04 and PM-C14-04. The prior candidate comparison needs the owner to supply the candidate reference, and first-pass PM-C04 links stay provisional. No link added or removed. Zero structural errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, 39 of them PM-C04. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending. Superseded 2026-12-24, appended without changing the entry above: comment 8043371022 supplied the candidate references, and the [PM-C04 candidate comparison](CONTROL_IMPLEMENTATION_DESIGN.md#configuration-and-component-inventory-candidate-comparison) completed the comparison, so no owner action remains for it. An [artifact provenance gap](CONTROL_IMPLEMENTATION_DESIGN.md#configuration-and-component-inventory-second-correction-pass) remains open: the candidates exist only as unreviewed issue comments, not pinned repository artifacts.

2026-12-24, proposed and unreviewed: applied the recorded PM-C07 review corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#cryptography-and-key-lifecycle-correction-pass). PM-C07-06 and PM-V07-06 now evaluate exceptions with the shared PM-48 exception semantics without changing scope, permit exceptions only for items classified as exception-eligible, treat an unclassified item as a mandatory prohibition and terminate established connections at exception expiry or loss of compensating protection. PM-C07-07 and PM-V07-07 inventory certificate and trust material metadata and reconcile discovery coverage against an independent population; an unknown in-scope location prevents a complete result. PM-C07-08 and PM-V07-08 integrate with PM-C13-06 restore and dependency release, deny a new backup copy under a retired key, enumerate every recoverable key copy including wrapped and exported copies, require completed provider deletion and reject cryptographic erasure for an unqualified media type or provider method. The PCI 3.6.1.4 and ISO A.8.33 dispositions are marked partial, and the PCI 9.4.7, SOC 2 CC6.5 and ISO A.7.14 links are conditional on a qualified erasure method. Default credential replacement, verifier storage, audit secret exclusion, cryptographic code misuse and per-scope key deletion stay unresolved for PM-C07. First-pass PM-C07 links remain provisional. No link added or removed. Zero structural errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, 57 of them PM-C07. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the recorded PM-C08 review corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#threat-exposure-and-malware-correction-pass). PM-C08-06 and PM-V08-06 keep scanner qualification and exact advisory matching, consume the PM-C04-02 coordinates and unresolved versions, and report an unavailable or stale advisory source, an unsupported ecosystem and an incomplete scan as not passed, which keeps PM-C09-06 promotion blocked. PM-C08-04 and PM-V08-04 run release-based limits, including one month for applicable critical and high patches, from the upstream release time, never reset them and count installation only on the observed fixed version. PM-C08-07 and PM-V08-07 report observed protection state only, measured against the independently reconciled PM-C04-06 population, and detect altered protection and missing telemetry without relying on producer self-report; PM-C04-06 keeps population and readiness, and PM-C14-07 keeps admission and revocation. Partial PM-C08-06 links were added to PCI 6.3.1 and ISO A.8.8 on already covered pairs, and PCI A1.2.3 is marked partial pending the PM-C12 private reporting channel. General monitoring rows and intrusion detection content currency stay outside PM-C08. First-pass PM-C08 links remain provisional. No link removed. Zero structural errors; 103 subcontrols, 1083 links, 1008/1509 covered parent pairs; 501 remain, 27 of them PM-C08. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the recorded PM-C12 review corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#incident-detection-and-response-correction-pass). PM-C12-06 and PM-V12-06 keep restricted intake, original receipt time and escalation, and add an authenticated private tenant reporting channel, cross-tenant denial of report content, reporter identity and report existence, routing only to authorized responders, and routing of privacy complaints and conduct concerns to PM-C16-05 and vulnerability reports to PM-C08-06 without duplicate cases, with a linked incident triage record when active compromise is indicated. PM-C12-07 and PM-V12-07 add discovery findings, a sensitive authentication data assessment, unknown source escalation, closure only after verified cleanup, obligation-specific residual backup disposition with access isolation and restore prevention instead of generic expiry, and reexposure after closure denied and reopening the case; case handling never permits keeping prohibited data, PM-C06 keeps prevention and retention, and PM-C13 keeps recovery. PM-C12-08 and PM-V12-08 add a 12-month review and exercise baseline or stricter applicable interval, a primary, backup and coverage window per role, and revision approver, reason, trigger and acknowledgment evidence. Eight partial links were added on already covered pairs: PM-C12-06 to PCI A1.2.3 and ISO A.6.8, PM-C12-07 to PCI 12.10.7 and A3.2.5.2, and PM-C12-08 to PCI 12.10.1, 12.10.2 and 12.10.6 and ISO A.5.24. PCI 3.2.1, 3.3.1 and 6.5.5 and the PM-C12-03 link to SOC 2 CC7.4 are marked partial. PCI 12.10.3 24-hour availability, alert routing timeliness and questionable PM-C12-01 parent references remain open. First-pass PM-C12 links remain provisional. No link removed. Zero structural errors; 103 subcontrols, 1091 links, 1008/1509 covered parent pairs; 501 remain, 59 of them PM-C12. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the recorded PM-C17 review corrections in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#resource-and-capacity-correction-pass). PM-C17-04 and PM-V17-04 now turn a capacity threshold breach into a proposed resource change supplied as a PM-C01-05 review input, deny a paid or distributed scale-out before an explicit owner decision is recorded, and state that PM-C17-04 supplies technical capacity evidence only. PM-C01-05 and PM-V01-05 now keep a management review open while the PM-C17-04 capacity input or a recorded resource decision is missing, and reject an acknowledgment-only decision. The PM-C17-04 links to ISO 6.2, 7.1 and 9.1 are marked partial; ISO 5.1 stays unresolved for PM-C17 with its parent reference unchanged pending source reconciliation. No link added or removed. Zero structural errors; 103 subcontrols, 1091 links, 1008/1509 covered parent pairs; 501 remain, 1 of them PM-C17. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the PM-C14 review corrections recorded after the first PM-C14 correction pass in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#physical-device-and-media-follow-up-correction-pass). The review placed media inventory omission and dated media inventory reconciliation in PM-V14-04. The PM-C14-04 contract and PM-V14-04 now keep an inventory entry for each media item and treat an item found in custody, transfer, location or disposal records without an entry as an omission that blocks its transfer or reuse. They also verify the inventory at the approved interval and after material change, escalating an overdue verification and keeping a verification open while a discrepancy lacks investigation and corrective action. PM-C14-04 links were added to PCI 9.4.5, as partial and limited to media items, and to PCI 9.4.5.1. The PM-C04-04 link to PCI 9.4.5.1 was removed, because configuration drift is not media inventory evidence, and the earlier PM-C04-02 link to PCI 9.4.5 is recorded as partial, limited to component discrepancy. PCI 9.4.4 and ISO A.5.11 stay partial, and the nine earlier PM-C14 corrections were confirmed unchanged. Zero structural errors; 103 subcontrols, 1092 links, 1009/1509 covered parent pairs; 500 remain, 13 of them PM-C14 and 40 of them PM-C04. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: compared the first-pass PM-C04 dispositions pair by pair with the two earlier candidate reviews in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#configuration-and-component-inventory-candidate-comparison), completing the comparison the PM-C04 correction pass left for the owner. Of 52 pairs, 20 agree and 32 differ. The PCI 2.1.1 link to PM-C04-03 and the ISO A.7.13 link to PM-C04-04 are marked partial. Seven pairs that both candidates linked to PM-C04-02 stay unresolved because no PM-V04-02 fixture exercises them, and no candidate draft subcontrol was adopted. Disputed first-pass links stay provisional; candidate agreement is not independent verification. No link added or removed. Zero structural errors; 103 subcontrols, 1092 links, 1009/1509 covered parent pairs; 500 remain, 40 of them PM-C04. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the PM-C14 review corrections in comment 8044852443 in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#physical-device-and-media-second-follow-up-correction-pass). The PCI 9.4.5.1 link to PM-C14-04 is now provisional, pending authoritative source and interval qualification under BL-004 and executed omission and overdue fixtures. The later comment supersedes the follow-up pass decision not to mark it partial. The PM-C14-04 contract records the 12-month interval as a draft reading, and the PM-C14 crosswalk link rows now annotate partial and provisional links. The other 17 requested PM-C14 corrections were already satisfied by earlier passes. No link added or removed. Zero structural errors; 103 subcontrols, 1092 links, 1009/1509 covered parent pairs; 500 remain, 13 of them PM-C14. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the PM-C04 review corrections in comment 8044852443 in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#configuration-and-component-inventory-second-correction-pass). The historical PM-C04 correction entries in this plan, the blocker register, the continuity record, the static audit and PM-45 that say the owner must supply the candidate reference are kept, each with an appended supersession note pointing to the candidate comparison and the remaining artifact provenance gap. The PM-C04 crosswalk link rows now annotate partial and provisional links. Of 26 requested PM-C04 corrections, 24 were already satisfied by earlier passes and 2 were applied; none declined and none needs the owner. No link added or removed. Zero structural errors; 103 subcontrols, 1092 links, 1009/1509 covered parent pairs; 500 remain, 40 of them PM-C04. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-24, proposed and unreviewed: applied the PM-C12 review corrections in comment 8044852443 in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#incident-detection-and-response-second-correction-pass). The PM-C12-03 links to PCI 12.10.7 and A3.2.5.2 are annotated (partial, access restriction only) in the link row, and scope rows state that they are not discovery, removal, notification, recovery or prevention evidence. The PM-C12 link rows now annotate as (partial) every link that a disposition records as partial: SOC 2 CC7.4 for PM-C12-03, PCI A1.2.3 and ISO A.6.8 for PM-C12-06, PCI 3.2.1, 3.3.1, 6.5.5, 12.10.7 and A3.2.5.2 for PM-C12-07, and PCI 12.10.1, 12.10.2 and 12.10.6 and ISO A.5.24 for PM-C12-08. The open 24-hour response coverage, alert routing deadline, notification and recovery, and prohibited-data prevention gaps are retained. Of 19 requested PM-C12 corrections, 17 were already satisfied by the earlier PM-C12 correction pass or confirm its results, and 2 were applied; none declined and none needs the owner. No link added or removed. Zero structural errors; 103 subcontrols, 1092 links, 1009/1509 covered parent pairs; 500 remain, 59 of them PM-C12. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-25, proposed and unreviewed: applied the PM-C12 review corrections in comment 8048958359 in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md#incident-detection-and-response-third-correction-pass). The PM-C12-03 contract limits read, export and restore access to affected originals and derived copies during a restricted data exposure case to responders assigned to the case, and keeps case evidence in a separate store only they can read. PM-V12-03 adds a planned, unexecuted negative fixture: access by an unassigned operator, a user of an unrelated tenant or a responder whose assignment has been revoked is denied and logged, an assigned responder keeps access, and case evidence is absent from the affected locations. Of 22 requested PM-C12 corrections, 21 were already satisfied by the earlier PM-C12 correction passes or confirm their results, and 1 was applied; none declined and none needs the owner. The PM-C12-03 links to PCI 12.10.7 and A3.2.5.2 stay partial, access restriction only, and provisional. No link added or removed. Zero structural errors; 103 subcontrols, 1092 links, 1009/1509 covered parent pairs; 500 remain, 59 of them PM-C12. All 19 RM-08 findings and nine blockers remain open; independent semantic review pending.

2026-12-25, proposed and unreviewed: prepared the documentation requested in comment 8044852443 under the owner approval in comment 8067795290. The PM-C17-04 link row in PM-45, recorded in its resource and capacity link annotation section, now marks ISO 6.2, 7.1 and 9.1 partial, technical capacity only; the PM-C14, PM-C04 and PM-C12 annotations were already in place. The [consolidated unresolved-question register](reviews/2026-12-25-rm08-unresolved-question-register.md) records 204 distinct questions from all 204 execution-side reports, of which 148 contain questions: 98 open, 47 partly answered and 44 answered by a cited later comment, with the rest addressed but unconfirmed, overtaken or not carried forward. The [verification evidence package guide](reviews/2026-12-25-rm08-verification-evidence-guide.md) publishes the [measured evidence](reviews/2026-12-25-rm08-measured-evidence.md) and [full checker output](reviews/2026-12-25-rm08-checker-output.json) for input commit `38ee617` with repeat commands, expected results and limits. A structural pass is not semantic acceptance. No link added or removed. Zero structural errors; 103 subcontrols, 1092 links, 1009/1509 covered parent pairs; 500 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review and test execution pending.

2026-12-25, proposed and unreviewed: under the owner direction in comment 8068053706, RM-08 drafting stops except for requested corrections, its findings and gates stay open, and RM-02 starts. The [RM-02 design package](reviews/2026-12-25-rm02-design-package.md) (PM-REV-021) recommends PM-36 candidate T1 for the first version in [ADR 0012](adr/0012-minimal-single-host-topology.md): one Ubuntu host with a modular control plane, PostgreSQL, rootless runner containers under a separate account, one local inference server and Git, with task state and job admission in the database and no workflow engine, event bus, identity or secret server, object store or observability stack. [ADR 0013](adr/0013-deployment-portability-contract.md) adds a provider-neutral capability contract with only the local profile built; OCI and other providers wait for the reference hosting gate. The package lists the applicable PM-C subcontrols and PM-V IDs, the controls that wait and their gates, fifteen ordered build tasks B01 to B15 and a disposition for each of the twelve findings. Owner decisions OD-01 to OD-04 are recorded in the new [owner decision list](OWNER_DECISIONS.md) (PM-49). Both ADRs are Proposed; affected ADR approval still requires the RM-08 gates (BL-004 to BL-008), owner answers and independent review. No product code, test execution, measurement or provisioning. All 12 RM-02 findings remain open. Next: requested corrections, then RM-03.

2026-12-25, proposed and unreviewed: recorded the RM-08 evidence-review follow-ups in comment 8068411789. The verification evidence package guide (PM-REV-019, revision 0.2) now reads the published checker output from evidence-publishing commit `8b58aa4` with `git show` instead of the detached input checkout, keeps NF-2 and NF-4 recorded as reconstructed fixtures, adds a step that records exact edits and all nine checker input digests for future independent verification, and tracks these as ER-01 to ER-03. The unresolved-question register (PM-REV-020, revision 0.2) marks RQ-X-11 answered: the partial annotation convention applies to already established partial dispositions when their family or package is reviewed, unreviewed classifications wait, and there is no blanket annotation pass or reopening of finished families. Measured evidence unchanged. No link added or removed. Zero structural errors; 103 subcontrols, 1092 links, 1009/1509 covered parent pairs; 500 remain. All 19 RM-08 findings and nine blockers remain open; independent semantic review and test execution pending. RM-02 was not interrupted or queued again; RM-03 follows.

2026-12-25, proposed and unreviewed: the [RM-03 design package](reviews/2026-12-25-rm03-design-package.md) (PM-REV-022) recommends, in [ADR 0014](adr/0014-identity-scope-ownership-isolation.md), operating system accounts verified by Unix socket peer credentials and mapped to a principal registry; distinct human and agent principals, with agent access only through a recorded delegation; one database for all tenants with two independent enforcement layers, one authorization module called by every interface and forced row-level security with tenant-qualified composite keys and transaction-local context; ownership and custody recorded per scope, separately from grants; ordered checked SQL migrations with an expand-then-contract rule and a schema version gate; and Solo-to-Team expansion rehearsed in tests as a recorded, reversible grant operation. No identity server, authorization service or policy engine is added. The package lists the applicable PM-C05, PM-C01, PM-C06, PM-C09, PM-C10 and PM-C13 subcontrol portions and PM-V IDs, the controls that wait and their gates, thirteen build tasks I01 to I13 interleaved with RM-02 tasks B01 to B15, recorded changes to B03, B04, B12 and B13, and a disposition for each of the six findings and SR-01, SR-02. Owner decisions OD-05 and OD-06 are added to [PM-49](OWNER_DECISIONS.md). ADR 0014 is Proposed; approval still requires ADR 0012 or an equivalent topology decision, the RM-08 gates (BL-004 to BL-008), owner answers and independent review. No product code, test execution or measurement. PM-45 unchanged. All 6 RM-03 findings remain open. Next: requested corrections, then RM-04.

2026-12-25, proposed and unreviewed: the [RM-04 design package](reviews/2026-12-25-rm04-design-package.md) (PM-REV-023) recommends, in [ADR 0015](adr/0015-governed-agent-execution-tool-model-access.md), treating the model as fully untrusted and bounding its effects: one rootless Podman container per task with a fixed hardened specification (no network, no host mounts, no credentials, non-root user, dropped capabilities, limits, cleanup after completion and crash); a typed tool catalogue checked by schema and by the RM-03 authorization module at every step, with no tool for network, approval, publication or policy; the in-process model gateway enforcing a versioned catalogue (model, version, location, classification, task kind, explicit fallback) with the host firewall as a second layer; every third-party coding host classified external and limited to task submission and status while the first version is local only; per-action short-lived broker credentials; patch validation and a fresh verification run before any candidate is accepted, and publication only with a human-created approval; deterministic advisory signals and a containment command; and a real-boundary test suite with a scripted hostile model. gVisor or a microVM runtime, classifiers, runtime monitoring, an egress proxy, MCP servers in the runner, an agent framework, LiteLLM, OPA as a service and OpenBao are not in the first version, each with a recorded trigger. The package lists the applicable PM-C03, PM-C15, PM-C07, PM-C02, PM-C05, PM-C06, PM-C10, PM-C12 and PM-C17 subcontrol portions and PM-V IDs, the controls that wait and their gates, ten build tasks G01 to G10 interleaved with RM-02 and RM-03 tasks, recorded changes to B01, B06, B08, B11, B12, B14, B15 and I06, and a disposition for each of the thirteen findings and SR-03, SR-04, SR-05, SR-07, SR-15. Owner decision OD-07 is added to [PM-49](OWNER_DECISIONS.md), and OD-02 gains a note that its answer also governs what an outside coding assistant may receive. The findings register now links the RM-03 and RM-04 packages. ADR 0015 is Proposed; approval still requires ADR 0012 and ADR 0014 or equivalent decisions, the RM-08 gates (BL-004 to BL-008), owner answers and independent review. No product code, test execution or measurement. PM-45 unchanged. All 13 RM-04 findings remain open. Next: requested corrections, then RM-05.

2026-12-25, proposed and unreviewed: the [RM-05 design package](reviews/2026-12-25-rm05-design-package.md) (PM-REV-024) recommends, in [ADR 0016](adr/0016-task-state-approval-effect-reconciliation.md), keeping task state in PostgreSQL with a versioned transition table enforced by a trigger, an optimistic version check and an append-only transition record written in the same transaction; operation records whose intent and evidence commit before any protected effect, Git compare-and-swap publication and reconciliation by reading the target instead of blind retry; approvals created only through a separate `praxis-approve` account that requires the owner's password each time, bound to a server-built digest of actor, scope, task, action, target, candidate, base revision, verification result, policy revision and expiry, consumed once and voided on cancel, containment, revocation and restore; per-call conditional budget reservations with settlement and release; and versioned JSON Schema contracts with size limits and closed, redacted error codes. Temporal, DBOS, an event bus, a state machine library, Pydantic, gRPC, automatic compensation and a plugin contract are not in the first version, each with a recorded trigger. The package lists the applicable PM-C15, PM-C10, PM-C17, PM-C05, PM-C01, PM-C09, PM-C04, PM-C06, PM-C07 and PM-C13 subcontrol portions and PM-V IDs, the controls that wait and their gates, nine build tasks W01 to W09 interleaved with the RM-02, RM-03 and RM-04 tasks, recorded changes to B02, B04, B05, B10, B11, B12, B13, I01, G04, G05 and G08, and a disposition for each of the ten findings and SR-06, SR-10, SR-12. Owner decision OD-08 is added to [PM-49](OWNER_DECISIONS.md). The findings register links the package. ADR 0016 is Proposed; approval still requires ADR 0012, ADR 0014 and ADR 0015 or equivalent decisions, the RM-08 gates (BL-004 to BL-008), the OD-08 answer and independent review. No product code, test execution or measurement. PM-45 unchanged. All 10 RM-05 findings remain open. Next: requested corrections, then RM-06.

2026-12-25, proposed and unreviewed: the [RM-06 design package](reviews/2026-12-25-rm06-design-package.md) (PM-REV-025) recommends, in [ADR 0017](adr/0017-knowledge-integrity-data-lifecycle.md), one intake gate that resolves scope and purpose, assigns a classification and tags (unknown treated as Restricted) and refuses credentials, synthetic canaries and validated payment account numbers before storage, keeping only a digest; agent capture limited to cited, checked proposals in the task's own scope, with approval and cross-scope publication through the ADR 0016 owner approval channel; proposals and personal-data records in PostgreSQL and approved non-personal documents in one Git repository per scope; full-text retrieval that filters tenant, scope, classification and state before ranking with bounded results and no cache; lineage rows with in-transaction propagation to derivatives; retention by a daily timer, human holds with escalation on legal maximum conflicts, deletion across database, index, artifacts and scope history with a content-free tombstone ledger that restore applies before reopening; a dedicated journal namespace with field allowlists and redaction; and a versioned data inventory with reconciliation and restricted-data discovery at rest using the RM-07 scanner. pgvector and embeddings, a search service, Presidio or a data loss prevention product, rights or consent tools, a processor register workflow, per-record key erasure, a retrieval cache and collaboration ingestion are not in the first version, each with a recorded trigger. The package lists the applicable PM-C06, PM-C16, PM-C15, PM-C01, PM-C05, PM-C10, PM-C13 and PM-C17 subcontrol portions and PM-V IDs, the controls that wait and their gates, thirteen build tasks K01 to K13 interleaved with the RM-02 to RM-05 tasks, recorded changes to B01, B02, B09, B10, B13, B14, I07, I10, G02, G04, G05, G06 and W04, and a disposition for each of the sixteen findings and SR-09, SR-11. Owner decisions OD-09 and OD-10 are added to [PM-49](OWNER_DECISIONS.md). The findings register links the package. ADR 0017 is Proposed; approval still requires ADR 0012, ADR 0014, ADR 0015 and ADR 0016 or equivalent decisions, the RM-08 gates (BL-004 to BL-008), the OD-09 and OD-10 answers and independent privacy and security review. No product code, test execution or measurement. PM-45 unchanged. All 16 RM-06 findings remain open. Next: requested corrections, then RM-07.

2026-12-25, proposed and unreviewed: the RM-05 design corrections requested in bounded review comment 8069388467 of commit `b2bc117`, applied in one pass on the RM-06 head `72b3f1b` after the RM-06 package finished, without interrupting it. ADR 0016 revision 0.2 and PM-REV-024 revision 0.2 (section 8): first, the A1 approval channel is accepted only for isolated synthetic qualification, with the compromised owner session residual risk stated; `sudo` runs only one root-owned, digest-pinned helper with no arguments, a reset environment and no cached authentication; the helper requires a terminal, shows only escaped server fields and accepts a typed code bound to the exact server challenge; real effects where the threat applies need a stronger trusted confirmation, with OD-08 the owner's choice and no hardware purchase. Second, the runtime role loses direct writes to task, transition rule, event, approval and operation tables in favour of narrow security-definer functions with a fixed search path, a non-login owner, explicit grants and tenant checks. Third, a consumed approval is never reused; a same-operation retry needs a separate retry authorization rechecked with expiry, revocation, containment, cancellation and immutable intent immediately before dispatch; lease epochs fence workers; cancellation is serialized against dispatch; target writers are restricted and ambiguous provenance stays uncertain. Fourth, lost model responses stay charged until authoritative settlement, settlement is idempotent, the canonical encoding `praxis-cjson-1` is specified exactly with duplicate keys rejected and RFC 8785 qualification, and closed response schemas are reconciled with additive compatibility. New and changed tests: W01-N8 to N13, W02-N9 to N12, W03-N8 to N10, W04-N8 to N17, W05-N10 to N13, W06-N9 to N12, W07-N8 to N10. Dependent RM-06 references aligned (ADR 0017 and PM-REV-025 revision 0.2, K03-N4 and K04); OD-08 working assumption annotated in PM-49 revision 0.6. Recommendation unchanged. No product code, test execution or measurement. PM-45 unchanged. All 10 RM-05 findings, SR-06, SR-10, SR-12 and every gate remain open; RM-02, RM-03 and RM-04 full reviews remain outstanding. Next: reviewer disposition of these corrections, then RM-07.

2026-12-25, proposed and unreviewed: the [RM-09 design package](reviews/2026-12-25-rm09-design-package.md) (PM-REV-027) recommends, in [ADR 0019](adr/0019-operational-security-backup-recovery.md), operating the first version with the host's own facilities and one backup tool: a separate `praxis-backup` account takes one consistent snapshot every 15 minutes of database, Git refs, artifacts, audit checkpoint and tombstone ledger under one manifest and a lifecycle lock, stored encrypted in a local restic repository and copied to an owner-held external drive when it is connected, with a copy register and deficiency reporting; restore runs the existing grant, approval, operation and tombstone reconciliation and stays closed until `praxis reopen` passes; a one-minute health timer closes admission on security control failures until the owner reopens and on resource failures until they clear, and a stale health state also closes it; alerts are shown only on the host; a small incident case record enforces receipt time, containment links, notification assessment and closure with corrective evidence; the audit schema gains a hash chain with checkpoints in backups and daily completeness reconciliation; a findings table applies release-based vulnerability deadlines and blocks release when overdue; `praxis upgrade` preflights, snapshots and recovers forward. pgBackRest, filesystem snapshots, OCI or other cloud backup, a metrics or alerting stack, a host intrusion detection agent, a ticketing tool and a malware scanner are not in the first version, each with a recorded trigger. The 15-minute recovery point is stated to hold only while the host disk survives, and the PM-09 12-month monthly recovery points are replaced for the first version by the OD-10 retention period. The package lists the applicable PM-C13, PM-C12, PM-C10, PM-C08, PM-C09, PM-C07, PM-C05, PM-C04, PM-C17, PM-C14, PM-C16, PM-C15 and PM-C02 subcontrol portions and PM-V IDs, the controls that wait and their gates, thirteen build tasks O01 to O13 interleaved with the RM-02 to RM-07 tasks, recorded changes to B02, B03, B10, B13, B14, I09, K07, K08, K09, D07, D11 and G08, and a disposition for each of the sixteen findings and SR-14, SR-16, SR-17, SR-18. Owner decisions OD-14 and OD-15 are added to [PM-49](OWNER_DECISIONS.md), and OD-10 gains a note. The findings register links the package. ADR 0019 is Proposed; approval still requires ADR 0012 and ADR 0014 to ADR 0018 or equivalent decisions, the RM-08 gates (BL-004 to BL-008), the OD-10, OD-14 and OD-15 answers and independent review. No product code, test execution or measurement. PM-45 unchanged. All 16 RM-09 findings remain open. Next: requested corrections, then RM-10.

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Reconciled findings and risks; proposed common design treatments and verification |
| 0.2 | 2026-12-20 | Expanded RM-08 with pre-ADR implementation planning |
| 0.3 | 2026-12-20 | Incorporated OCI qualification into shared treatments |
| 0.4 | 2026-12-20 | Scoped treatment packages to project responsibility |
| 0.5 | 2026-12-20 | Mapped new capability requirements to existing treatments |
| 0.6 | 2026-12-20 | Recorded owner approval and dependency-aware execution order |
| 0.7 | 2026-12-20 | Recorded verified package counts and RM-01 progress |
| 0.8 | 2026-12-20 | Recorded RM-01 static completion and retained verification obligations |
| 0.9 | 2026-12-20 | Recorded RM-08 control design and source-access blockers |
| 0.10 | 2026-12-20 | Recorded active blocker register and PCI source access progress |
| 0.11 | 2026-12-20 | Linked technology-aware scanning backlog without changing active remediation priority |
| 0.12 | 2026-12-20 | Recorded RM-08 PCI Requirement 1 mapping progress |
| 0.13 | 2026-12-20 | Recorded PCI Requirement 2 mapping |
| 0.14 | 2026-12-20 | Recorded Requirements 3–4 design reconciliation |
| 0.15 | 2026-12-20 | Recorded Requirement 5 design reconciliation and remaining dependencies |
| 0.16 | 2026-12-20 | Recorded Requirement 6 reconciliation and publication dependency |
| 0.17 | 2026-12-20 | Recorded Requirement 7 design reconciliation |
| 0.18 | 2026-12-20 | Recorded Requirement 8 identity and authentication reconciliation |
| 0.19 | 2026-12-20 | Recorded Requirement 9 physical security reconciliation |
| 0.20 | 2026-12-20 | Recorded Requirement 10 logging and security-control failure reconciliation |
| 0.21 | 2026-12-20 | Recorded Requirement 11 security testing design reconciliation |
| 0.22 | 2026-12-20 | Recorded Requirement 12 governance and incident-response design mapping |
| 0.23 | 2026-12-20 | Recorded Appendix A1/A2 multi-tenant and legacy-protocol mappings |
| 0.24 | 2026-12-20 | Recorded A3 mappings and initial B–G appendix disposition |
| 0.25 | 2026-12-20 | Recorded PCI identifier consistency and selected source reconciliation; SOC 2 next feasible drafting task |
| 0.26 | 2026-12-20 | Recorded SOC 2 CC1–CC5 criterion mapping progress |
| 0.27 | 2026-12-20 | Recorded SOC 2 CC6–CC9 and completion of common criterion drafting |
| 0.28 | 2026-12-20 | Recorded SOC 2 additional category drafts; 61 total criterion intents |
| 0.29 | 2026-12-20 | Recorded ISO ISMS clause draft mapping progress; retained source and acceptance dependencies |
| 0.30 | 2026-12-20 | Recorded ISO organizational control mapping progress |
| 0.31 | 2026-12-20 | Recorded cross-domain rules engine and pluggable profiles |
| 0.32 | 2026-12-20 | Recorded ISO A.6/A.7 draft mapping and rules integration boundaries |
| 0.33 | 2026-12-20 | Recorded completion of provisional ISO draft inventory; cross-framework consolidation next |
| 0.34 | 2026-12-20 | Consolidated framework mapping consistency, evidence crosswalk and finding-level gaps |
| 0.35 | 2026-12-20 | Recorded PCI timing/assessment source pass and reusable rules contract |
| 0.36 | 2026-12-20 | Refined PCI high-impact evidence requirements and locators |
| 0.37 | 2026-12-20 | Prepared bounded RM-02 topology and portability qualification without changing primary remediation sequence |
| 0.38 | 2026-12-20 | Prepared SOC 2 description work, rules candidate comparison and owner review queue |
| 0.39 | 2026-12-21 | Added primary RM-08 subcontrols and evidence qualification |
| 0.40 | 2026-12-21 | Recorded owner direction and expanded shared subcontrol designs |
| 0.41 | 2026-12-21 | Completed initial control family decomposition |
| 0.42 | 2026-12-21 | Recorded executed static audit and remaining exact mapping gaps |
| 0.43 | 2026-12-21 | Expanded narrower control crosswalk |
| 0.44 | 2026-12-21 | Completed initial framework row coverage; retained pair-level reconciliation |
| 0.45 | 2026-12-21 | Reconciled audit-family narrower design links |
| 0.46 | 2026-12-22 | Recorded proposed identity family pair reconciliation |
| 0.47 | 2026-12-22 | Recorded proposed network and execution boundary family pair reconciliation |
| 0.48 | 2026-12-22 | Recorded proposed governed workflow family pair reconciliation |
| 0.49 | 2026-12-22 | Recorded proposed data protection and lifecycle family pair reconciliation |
| 0.50 | 2026-12-22 | Recorded proposed software change and release family pair reconciliation |
| 0.51 | 2026-12-22 | Recorded proposed risk, supplier and competence family pair reconciliation |
| 0.52 | 2026-12-22 | Recorded proposed assurance and testing family pair reconciliation |
| 0.53 | 2026-12-22 | Recorded proposed privacy and personal data family pair reconciliation |
| 0.54 | 2026-12-22 | Recorded proposed scope, governance and accountability family pair reconciliation |
| 0.55 | 2026-12-22 | Recorded proposed backup and recovery family pair reconciliation |
| 0.56 | 2026-12-23 | Recorded proposed physical, device and media family pair reconciliation |
| 0.57 | 2026-12-23 | Recorded proposed configuration and component inventory family pair reconciliation |
| 0.58 | 2026-12-23 | Recorded proposed cryptography and key lifecycle family pair reconciliation |
| 0.59 | 2026-12-23 | Recorded proposed threat exposure and malware family pair reconciliation |
| 0.60 | 2026-12-23 | Recorded proposed incident detection and response family pair reconciliation |
| 0.61 | 2026-12-24 | Recorded proposed resource and capacity family pair reconciliation |
| 0.62 | 2026-12-24 | Recorded proposed PM-C05 review corrections |
| 0.63 | 2026-12-24 | Recorded proposed PM-C03 review corrections |
| 0.64 | 2026-12-24 | Recorded proposed PM-C15 correction pass with no change required |
| 0.65 | 2026-12-24 | Recorded proposed PM-C06 correction pass with no change required |
| 0.66 | 2026-12-24 | Recorded proposed PM-C09 review corrections |
| 0.67 | 2026-12-24 | Recorded proposed PM-C02 review corrections |
| 0.68 | 2026-12-24 | Recorded proposed PM-C11 review corrections |
| 0.69 | 2026-12-24 | Recorded proposed PM-C16 review corrections |
| 0.70 | 2026-12-24 | Recorded proposed PM-C01 review corrections |
| 0.71 | 2026-12-24 | Recorded proposed PM-C13 review corrections |
| 0.72 | 2026-12-24 | Recorded proposed PM-C14 review corrections |
| 0.73 | 2026-12-24 | Recorded proposed PM-C04 review corrections |
| 0.74 | 2026-12-24 | Recorded proposed PM-C07 review corrections |
| 0.75 | 2026-12-24 | Recorded proposed PM-C08 review corrections |
| 0.76 | 2026-12-24 | Recorded proposed PM-C12 review corrections |
| 0.77 | 2026-12-24 | Recorded proposed PM-C17 review corrections |
| 0.78 | 2026-12-24 | Recorded proposed PM-C14 follow-up review corrections |
| 0.79 | 2026-12-24 | Recorded proposed PM-C04 candidate comparison |
| 0.80 | 2026-12-24 | Recorded proposed PM-C14 second follow-up review corrections |
| 0.81 | 2026-12-24 | Recorded proposed PM-C04 second review corrections and candidate reference supersession |
| 0.82 | 2026-12-24 | Recorded proposed PM-C12 second review corrections |
| 0.83 | 2026-12-25 | Recorded proposed PM-C12 third review corrections |
| 0.84 | 2026-12-25 | Recorded the proposed PM-C17-04 link annotation, unresolved-question register and verification evidence package requested in comment 8044852443 |
| 0.85 | 2026-12-25 | Recorded the proposed RM-02 design package under the owner direction in comment 8068053706 |
| 0.86 | 2026-12-25 | Recorded the proposed RM-08 evidence-guide and register follow-ups from comment 8068411789 |
| 0.87 | 2026-12-25 | Recorded the proposed RM-03 design package under the owner direction in comment 8068053706 |
| 0.88 | 2026-12-25 | Recorded the proposed RM-04 design package under the owner direction in comment 8068053706 |
| 0.89 | 2026-12-25 | Recorded the proposed RM-05 design package under the owner direction in comment 8068053706 |
| 0.90 | 2026-12-25 | Recorded the proposed RM-06 design package under the owner direction in comment 8068053706 |
| 0.91 | 2026-12-25 | Recorded the proposed RM-05 design corrections from review comment 8069388467 |
| 0.92 | 2026-12-25 | Recorded the proposed RM-07 design package under the owner direction in comment 8068053706 |
| 0.93 | 2026-12-25 | Recorded the proposed RM-09 design package under the owner direction in comment 8068053706 |
| 0.94 | 2026-12-25 | Recorded the proposed RM-10 design package under the owner direction in comment 8068053706 |
