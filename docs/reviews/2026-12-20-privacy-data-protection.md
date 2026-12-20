# Privacy and Data Protection Review

| Field | Value |
| --- | --- |
| Review ID | PM-REV-004 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Reviewed revision | `6548ec6f4199fd9b704e7a7be1b3bcc9a73b7b41` |
| Reviewer | AI-assisted documentation author applying the privacy engineering lens |
| Status | Design refinements approved by owner; independent acceptance pending |

## Scope and disposition

Reviewed organizational ownership, shared knowledge, model governance, compliance and the approved AI threat defense architecture alongside the existing architecture and security review contracts. Used GDPR, NIST Privacy Framework 1.1 and UK ICO AI guidance as design references. Applicability is deployment-specific; this is a design review rather than legal advice or a jurisdiction-by-jurisdiction compliance assessment.

Retain the approved federated knowledge, model governance and evolutionary scalability architecture. Propose explicit privacy-by-default, data ownership, purpose, processing-location, processor and lifecycle contracts in [PM-23](../PRIVACY_DATA_PROTECTION.md).

## Findings

All findings are open. Priorities are preliminary design judgments, not measured residual risks or observed privacy incidents.

| ID | Priority | Area | Finding |
| --- | --- | --- | --- |
| DP-01 | High | Ownership ambiguity | Personal knowledge in managed organizations may be mistaken for portable personally owned data. |
| DP-02 | High | Overcollection | Automatic memory capture could retain confidential data, identifiers or whole conversations unnecessarily. |
| DP-03 | High | Unauthorized external processing | Approved model alone does not establish permission to disclose the task's data. |
| DP-04 | High | Residency and transfers | Processing, support, telemetry, backups or provider subprocessors may move data outside authorized geography. |
| DP-05 | High | Incomplete deletion | Copies in embeddings, Git history, caches, snapshots, logs and provider systems may survive erasure. |
| DP-06 | High | Retention conflicts | Immutable audit, legal holds and deletion requirements may conflict. |
| DP-07 | High | Private conversation exposure | Private or encrypted messages could be indexed or forwarded without participant authorization. |
| DP-08 | High | Vendor accountability | Provider and subprocessor roles, terms and transfer mechanisms may not be documented. |
| DP-09 | High | Inferred data and derived artifacts | Embeddings, summaries, generated code and model outputs may preserve identifiers or sensitive attributes. |
| DP-10 | Medium | Rights and transparency | Operators may be unable to locate, correct, export or restrict personal data. |
| DP-11 | Medium | Monitoring and evidence | Telemetry and security evidence may capture prompt bodies, identity details or secrets unnecessarily. |
| DP-12 | Medium | Unexpected reuse | Client knowledge could be used for global standards, product improvement or fine-tuning beyond original authorization. |
| DP-13 | Medium | Privacy incident response | Operators may lack evidence and decision workflows for a suspected personal data breach. |

## Treatment and verification

| ID | Proposed treatment | Verification | Proposed owner role |
| --- | --- | --- | --- |
| DP-01 | Separate owner, custodian, tenant, visibility and portability; preserve explicit grants when expanding or leaving. | Scope, offboarding, export and administrative-access tests. | Organization / privacy |
| DP-02 | Purpose-bound collection, minimization, explicit capture policy and ephemeral defaults for raw task context. | Synthetic sensitive-data fixtures; compare permitted capture and rejection. | Knowledge / AI |
| DP-03 | Evaluate data category, purpose, provider terms, retention, training use, endpoint and permitted region before each transfer. | Deny unauthorized data, training terms, endpoint and fallback. | AI / privacy |
| DP-04 | Maintain per-scope location and transfer policies across storage, computation, replication, support and all egress. | Trace destinations; exercise restricted region and unavailable endpoint cases. | Platform / privacy |
| DP-05 | Deletion orchestration, lineage, tombstones, bounded backups and vendor deletion workflows; restore reconciliation. | End-to-end deletion and restore tests including replicas and derived stores. | Knowledge / platform |
| DP-06 | Purpose-specific retention, controlled hold workflow, minimal audit data and documented exceptions. | Expiration, hold, release and deletion verification. | Privacy / compliance |
| DP-07 | Explicit participation, publication and processor authorization; no silent indexing or monitoring. | Private-channel, model-disclosure and revoked-membership cases. | Collaboration / privacy |
| DP-08 | Data flow inventory, approved processor register, applicable contracts and periodic reassessment. | Provider onboarding record; revoke an approved processor and verify denial. | Privacy / procurement |
| DP-09 | Inherit source restrictions by default; classify derivatives, provenance and review before publication. | Derived artifact classification and scope promotion tests. | Knowledge / AI |
| DP-10 | Scoped request workflow, identity verification, discovery and authorized export; track deadlines and exceptions. | Synthetic access, correction, export and deletion requests. | Privacy / knowledge |
| DP-11 | Minimal event schemas, redaction, scoped access, purpose-specific retention and controlled diagnostic opt-in. | Log and trace canaries; cross-tenant telemetry denial. | Security / operations |
| DP-12 | No secondary training or cross-scope reuse by default; separate explicit purpose and authorization. | Denied cross-client retrieval, publication and training export. | AI / privacy |
| DP-13 | Identify affected data and roles, contain, record timeline, notify applicable parties within relevant deadlines. | Tabletop with jurisdiction-specific obligations and response owners. | Privacy / security |

High-priority findings require approved design treatment before dependent implementation and verified controls before affected release acceptance. Assign actual owners, applicable obligations, deadlines, evidence references and residual risk during phase planning.

## Owner decision — approved 2026-12-20

The owner approved the following refinements to the existing Security and Privacy by Design principle:

- Private personal and private organization-managed work knowledge remain distinct; access, ownership and portability are explicitly governed.
- Data classification, purpose and approved processing geography constrain all retrieval, inference and external transfers.
- No secondary training or cross-client reuse by default.
- Data lifecycle management includes derived artifacts, backups, scoped retention, rights requests and deletion verification.

## Follow-up

- [x] Owner approval of PM-23 design refinements (2026-12-20).
- [ ] Confirm processing roles, data flows, applicable jurisdictions and contractual obligations per deployment.
- [ ] Establish named owners, retention policies, processor assessments and DPIA triggers.
- [ ] Verify proposed controls and record residual privacy risk.
- [ ] Independent privacy engineering and legal/compliance review where applicable.

## Related documentation

- [Privacy and data protection architecture](../PRIVACY_DATA_PROTECTION.md)
- [Security threat model](../THREAT_MODEL.md)
- [Security risk register](../SECURITY_RISK_REGISTER.md)
- [Compliance](../COMPLIANCE.md)
- [Assurance](../ASSURANCE.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Privacy design findings, proposed treatments and acceptance criteria |
| 0.2 | 2026-12-20 | Recorded owner approval of design; findings remain open for treatment and verification |
