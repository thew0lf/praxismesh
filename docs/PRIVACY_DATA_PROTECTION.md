# Privacy and Data Protection Architecture

| Document control | Value |
| --- | --- |
| Identifier | PM-23 |
| Revision | 0.2 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Owner-approved architecture; deployment policies and control verification pending |

## Purpose and scope

Apply privacy and data protection by design and by default across Solo, Team and Enterprise, local and cloud deployments, and all engineering knowledge, model, communication, integration and operational flows. Protect personal data, confidential client information, intellectual property and credentials without treating all of those categories as legally identical.

The deployment operator determines applicable law, contractual commitments, processing roles and the permitted purposes of processing. PraxisMesh supplies configurable safeguards and evidence workflows. A self-hosted operator may be a controller, processor or another party depending on actual processing; a software publisher is not automatically the processor of every self-hosted installation. Assess regional privacy and sector-specific obligations separately.

## Data ownership and access

| Scope | Ownership and privacy boundary |
| --- | --- |
| Individually owned personal workspace | Individual controls publication and permitted export, subject to applicable law and obligations. |
| Private work workspace within an organization | Private from ordinary coworkers by default; organization ownership, lawful administrative access, retention and export restrictions are explicitly defined. |
| Client engagement | Client contractual and processing restrictions govern access, sharing, retention, transfers and return/deletion. |
| Project and team | Access granted to authorized members; memberships do not expose unrelated personal or client records. |
| Department and enterprise | Shared approved content within explicit organizational grants. |
| Public community | Explicitly authorized publication after confidentiality, privacy and licensing checks. |

Record data owner, custodian/controller context, tenant, scope, permitted purpose, classification, access grants, provenance and retention profile separately. Visibility is not proof of legal ownership or portability. Solo-to-Team-to-Enterprise expansion preserves identity, scope and access boundaries. Joining a separate organization does not automatically import independently owned knowledge; offboarding does not authorize export of client or organization-owned work. Privileged access is limited, attributable and governed by a documented policy.

## Data inventory and classification

| Data class | Handling default |
| --- | --- |
| Public | Approved publication; still check purpose, licensing and personal-data obligations. |
| Internal | Authorized organization or project use; external disclosure requires policy permission. |
| Confidential | Restricted scope, approved destinations, encryption, retention and access controls. |
| Restricted | Explicit authorized purpose, heightened isolation and locally approved processing by default; external processing requires a separately approved exception and applicable safeguards. |
| Secrets and credentials | Separate secrets service, scoped brokered access; never include raw credentials in model context. |

Classify source code, prompts, documents, attachments, conversations, model outputs, embeddings, task state, telemetry, artifacts and backups. Tag personal data, regulated data and contractual restrictions independently of confidentiality class. Unknown classification must not authorize external processing. Derived records inherit source restrictions until reviewed; combinations of apparently harmless data may require higher protection. Pseudonymized data can remain personal data.

## Purpose-limited processing and AI model access

Before retrieval, model dispatch or external integration, verify the principal, tenant, allowed purpose, authorized scope, classification, processor, endpoint, location, retention and transfer conditions. Minimize context to the task. Redact or tokenize identifying information when suitable, but do not treat detection or redaction as a guarantee of anonymity. Keep original data within its authorized boundary. Process locally when required by policy.

No use of private, client or enterprise content for product training, fine-tuning, cross-client memory or unrelated improvement by default. Secondary use requires a separately assessed purpose, authorization and applicable legal basis. An approved provider must have documented terms for retention, training use, human review, subprocessors, deletion and processing geography for the exact account, endpoint and feature. Unknown or incompatible terms fail closed. Do not infer zero retention from a model brand or a gateway setting.

## Regional processing and data sovereignty

```mermaid
flowchart TB
 C["Authorized scope and purpose"] --> P["Data classification and location policy"]
 P --> S["Approved storage / replicas / backups"]
 P --> L["Approved local processing / embeddings"]
 P --> G["Governed external transfer gate"]
 G --> M["Approved model or integration endpoint"]
 P --> A["Scoped telemetry and audit"]
 G -. "Denied transfer" .-> D["Policy decision / local alternative"]
```

Define permitted storage and processing locations per tenant, client and project, with stricter policies taking precedence. Include inference, embedding, reranking, replicas, backups, logs, telemetry, support access, integrations and subprocessors. Residency is not the same as lawful international transfer or sovereignty. Assess actual destinations, access arrangements and transfer safeguards when applicable; do not assume regional endpoint selection settles all obligations. If no permitted path is available, fail closed or select an explicitly authorized local alternative. A regional deployment or dedicated database may be required for incompatible client policies.

## Lifecycle, retention and erasure

| Data category | Default or policy |
| --- | --- |
| Raw task context and intermediate reasoning artifacts | Keep only as needed for execution; persist selected authorized artifacts, not blanket prompt histories. |
| Personal, project and shared knowledge | Purpose-specific scope retention, review and explicit publication. |
| Communications | Configurable scope retention; encrypted channels are not silently indexed. |
| Operational logs | Minimal metadata, redaction and bounded purpose-specific retention. |
| Audit evidence | Protected minimal attributable records, approved retention and access; avoid raw personal content. |
| Backups | Bounded recovery retention; encrypted, scoped restoration and deletion reconciliation. |

Do not prescribe universal legal retention periods. Establish schedules by data type, purpose, jurisdiction, contract and operator obligations. Reconcile recovery targets with deletion commitments. A deletion request must locate authoritative records and derived copies, suspend affected retrieval, remove or restrict eligible active data, invalidate caches and indexes, propagate tombstones, and track vendor deletion where applicable. Git history and immutable archives require deliberate storage choices and remediation processes; deleting a current file is not deletion of historical copies. Avoid storing erasable personal data in immutable public Git history.

For backups that cannot be selectively erased, isolate them from ordinary processing, apply an approved expiry schedule, and reconcile deletion/revocation records before restored data becomes accessible. Verify restoration does not revive deleted or restricted content. Legal holds must be authorized, narrowly scoped, reviewed and released when no longer required. Document lawful exceptions, not blanket indefinite retention.

## Rights, transparency and incident response

Maintain an inventory of processing activities and data locations, role and purpose records, notices, provider assessments and authorized request workflows. Support access, correction, deletion, restriction, portability/export and objection where applicable. Authenticate requesters proportionately; prevent disclosure of other people's data or protected client information. Track obligations, deadlines, exception reasons and completion evidence. Provide data protection impact assessment (DPIA) workflows where required or appropriate for risk, and a documented incident response procedure with applicable notification decisions and timeframes.

## Security and compliance considerations

Apply least privilege, encryption, scoped model access, secrets isolation and AI threat defense to all personal and confidential data. Privacy and security controls complement one another. Relevant legal and contractual obligations must be established for each deployment. GDPR Articles 5, 6, 12–22, 25, 28, 30, 32–35 and Chapter V provide relevant design references where GDPR applies. NIST Privacy Framework 1.1 provides a voluntary risk-management reference. Separate PCI DSS, SOC 2 and ISO/IEC 27001 reviews will establish their applicable control mappings.

## Acceptance criteria

- [x] Owner approval of privacy architecture and design principles (2026-12-20).
- [ ] Approve deployment-specific data ownership, purpose and classification policies.
- [ ] Verify personal/work/client boundaries and controlled export during membership changes and mode expansion.
- [ ] Verify external processing checks, approved provider terms and denial of unauthorized fallback.
- [ ] Trace storage, computation, backup, telemetry and integration destinations under regional restrictions.
- [ ] Verify end-to-end deletion, derivative removal, backup restoration reconciliation and hold handling.
- [ ] Exercise authorized individual rights requests and privacy incident response.
- [ ] Record operator-specific applicable requirements, roles, processing inventory and risk treatments.
- [ ] Obtain independent privacy review and authorized acceptance.

## References

- [EU General Data Protection Regulation (official text)](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/)
- [NIST Privacy Framework 1.1](https://csrc.nist.gov/pubs/cswp/40/nist-privacy-framework-11/final)
- [UK ICO: AI security and data minimisation guidance](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/how-should-we-assess-security-and-data-minimisation-in-ai)

## Related documentation

- [Organizational scalability](ORGANIZATION.md)
- [Shared engineering knowledge](KNOWLEDGE.md)
- [Model governance](MODEL_GOVERNANCE.md)
- [AI threat defense](AI_THREAT_DEFENSE.md)
- [Compliance](COMPLIANCE.md)
- [Privacy review](reviews/2026-12-20-privacy-data-protection.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial privacy and data protection design from review |
| 0.2 | 2026-12-20 | Recorded owner approval; retained deployment-specific policy and verification gates |
