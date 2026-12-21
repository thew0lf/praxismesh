# ISO/IEC 27001 Implementation Matrix and Draft Statement of Applicability

| Document control | Value |
| --- | --- |
| Identifier | PM-42 |
| Revision | 0.4 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Initial planning baseline; scope, authoritative verification and implementation pending |

## Management-system requirements

ISO/IEC 27001:2022 and Amendment 1:2024. Clauses 4–10 cannot be excluded in a claim of conformity. Use licensed normative text for individual clauses, requirements and controls; no reproduction of standard text. This initial index is not an approved SoA. Scope, organization, risk acceptance and named owners remain pending.

| Clause | Proposed controls | Planned implementation and evidence |
| --- | --- | --- |
| 4 | PM-C01 | Context, interested parties, climate relevance, scope and ISMS boundary |
| 5 | PM-C01 | Leadership, policy, authority and responsibilities |
| 6 | PM-C01, PM-C02 | Risk criteria, treatment, SoA, objectives and change planning |
| 7 | PM-C02, PM-C10, PM-C14 | Competence, resources, awareness and controlled documentation |
| 8 | PM-C02, PM-C09, PM-C12 | Risk reassessment, operational control and treatment evidence |
| 9 | PM-C10, PM-C11 | Measurement, internal audit and management review |
| 10 | PM-C12, PM-C01 | Nonconformity, corrective action and continual improvement |

## Individual ISMS clause designs

Source basis: [ISO/IEC 27001:2022 official edition listing](https://www.iso.org/standard/27001), [SIST publisher preview](https://preview.sist.si/sist-preview/82875/726bcf58250e43d9a666b4d929c8fbdb/ISO-IEC-27001-2022.pdf) (contents and printed pages 1–5, including 6.3), [BSI preview via ANSI](https://webstore.ansi.org/preview-pages/BSI/preview_30457406.pdf) (contents; its contents page omits 6.3, which is present in the SIST preview), and [NQA transition gap guide](https://www.nqa.com/getmedia/94f5e5cb-2cbe-4c97-9a3f-fe0d4ed3e0a2/Final-27001-Gap-Guide-Update-June-23.pdf) for selected change context. [Amendment 1:2024](https://www.iso.org/standard/88435.html) and [ISO/IAF joint communique](https://www.iso.org/files/live/sites/isoorg/files/standards/popular_standards/management_systems/ISO-IAF%20Joint%20Communique%20Feb%202024.pdf) confirm the climate consideration in 4.1 and note in 4.2. Visually inspected BSI contents, SIST printed page 5 and ISO/IAF communique page 2. Full licensed normative text was not acquired: clauses 7–10 below are provisional engineering designs based on the clause index, selected secondary guidance and existing project controls, not full-text verification. No standard text reproduced.

| Clause | Detailed controls | Proposed responsibility | Original PraxisMesh design | Planned verification and evidence |
| --- | --- | --- | --- | --- |
| 4.1 | PM-C01-01, PM-C02-01, PM-C13-01 | Owner / risk | Record operating context, business objectives, deployment dependencies and external/internal constraints; explicitly assess climate relevance to power, cooling, network and regional continuity without presuming the result. | PM-VISO-4-1: Review context register and evidence supporting climate relevance decision; trace material changes to risk review. |
| 4.2 | PM-C01-01, PM-C02-01, PM-C16-01 | Owner / governance | Identify actual interested parties and their applicable requirements, including relevant climate-related requirements; map which obligations the ISMS addresses and avoid unsupported contractual promises. | PM-VISO-4-2: Sample stakeholder requirements and linked obligations; check changed requirements enter review. |
| 4.3 | PM-C01-01, PM-C03-01, PM-C04-01, PM-C06-01 | Owner / architecture | Document organization, activities, assets, data, geography and service interfaces within actual ISMS boundary; distinguish product profiles from assessed organization and provider/customer responsibilities. | PM-VISO-4-3: Reconcile documented scope against architecture, inventory, flows and responsibility records; test change-triggered review. |
| 4.4 | PM-C01-01, PM-C02-01, PM-C09-01, PM-C10-01, PM-C11-01 | Owner / engineering | Define interacting governance, risk, engineering, operations, assurance and improvement processes; version process inputs, outputs and ownership. | PM-VISO-4-4: Trace representative work through process interfaces and actual documented records; identify missing handoffs. |
| 5.1 | PM-C01-01, PM-C02-01, PM-C11-01, PM-C17-01 | Top management | Document accountable leadership, resource allocation, security objectives and integration with routine engineering; review actual results and corrective decisions. | PM-VISO-5-1: Inspect management decisions, allocated resources and follow-up evidence; distinguish project ownership from independent assurance. |
| 5.2 | PM-C01-01, PM-C02-01 | Top management | Approve a security policy appropriate to the actual organization and commitments; maintain version, access and communication; link measurable objectives and improvement obligations. | PM-VISO-5-2: Inspect approved policy, distribution records and review triggered by material changes. |
| 5.3 | PM-C01-01, PM-C05-01, PM-C10-01 | Top management / ISMS owner | Assign and communicate ISMS responsibility, authority and reporting; record human owners and conflicts; agents execute bounded tasks, not accountable management roles. | PM-VISO-5-3: Sample assigned authority, acknowledgment and performance reporting; check prohibited self-approval. |
| 6.1.1 | PM-C01-01, PM-C02-01, PM-C11-01 | Risk owner | Translate context and obligations into risks, opportunities, treatment work and effectiveness checks integrated with architecture and delivery. | PM-VISO-6-1-1: Trace sampled context items to decisions, actions and outcome evidence. |
| 6.1.2 | PM-C02-01, PM-C03-01, PM-C06-01, PM-C15-01, PM-C16-01 | Risk owner / security | Define repeatable risk criteria and acceptance thresholds; assess scoped confidentiality, integrity and availability risks, owners, likelihood, impact and priorities, including AI-specific threats. | PM-VISO-6-1-2: Repeat an assessment on identical synthetic inputs and compare ranking; verify actual owners, rationale and decision records. |
| 6.1.3 | PM-C01-01, PM-C02-01, PM-C11-01 | Risk owner / assurance | Choose treatment, identify necessary controls, compare all Annex A references and additional risks, record inclusion/exclusion rationale and implementation state in SoA; require accountable risk-owner approval of treatment and residual risk. | PM-VISO-6-1-3: Trace sampled risks to treatment, SoA, evidence plan and approval; reject an undocumented omission or automatic acceptance. |
| 6.2 | PM-C01-01, PM-C02-01, PM-C10-01, PM-C17-01 | Owner / engineering | Define achievable security objectives with measures where practicable, resources, accountable owner, due date and evaluation; monitor and communicate progress without promising unqualified targets. | PM-VISO-6-2: Inspect objective register and measurement evidence; trace unmet objective to corrective decision. |
| 6.3 | PM-C01-01, PM-C02-01, PM-C09-01 | ISMS owner | Plan ISMS changes with impact, responsibility, resources, affected documents and verification; preserve architecture and launch gate separation. | PM-VISO-6-3: Trace representative approved policy or scope change through plan, review and verification. |
| 7.1 | PM-C01-01, PM-C02-01, PM-C17-01 | Owner / platform | Identify and allocate proportionate human, technical and financial resources for ISMS duties and coverage; document capacity limits and dependencies. | PM-VISO-7-1: Compare resource decisions with obligations; escalate gaps rather than assume staffing or paid services. |
| 7.2 | PM-C02-01, PM-C11-01 | Owner / assurance | Define human competence by role; retain qualified training, experience and evaluation evidence; separately qualify AI agent capabilities. | PM-VISO-7-2: Sample actual role assignments and competency evidence; verify actions addressing identified gaps. |
| 7.3 | PM-C02-01, PM-C12-01 | ISMS owner | Communicate security policy, responsibilities, contribution and consequences of nonconformance through onboarding and appropriate refreshers. | PM-VISO-7-3: Inspect role-specific awareness evidence and test harmless reporting scenario. |
| 7.4 | PM-C01-01, PM-C02-01, PM-C10-01, PM-C12-01, PM-C16-01 | ISMS owner / communications | Plan internal and external security communication with audience, topic, timing, authorized communicator and channel; restrict sensitive details. | PM-VISO-7-4: Exercise synthetic issue communication; verify scope, audience, timing and approval. |
| 7.5.1 | PM-C01-01, PM-C10-01 | ISMS owner | Maintain controlled ISMS documents and evidence inventory tied to actual processes, commitments and applicable requirements. | PM-VISO-7-5-1: Reconcile document and record register against process and evidence obligations. |
| 7.5.2 | PM-C01-01, PM-C09-01, PM-C10-01 | Document owner | Require clear document identity, revision, format, ownership, review and approval; distinguish drafts from accepted records. | PM-VISO-7-5-2: Sample document changes and verify metadata, review and accepted revision. |
| 7.5.3 | PM-C05-01, PM-C06-01, PM-C09-01, PM-C10-01, PM-C13-01 | Document owner / platform | Control authorized access, distribution, integrity, storage, revision, retention and disposition of internal and necessary external documentation. | PM-VISO-7-5-3: Test synthetic unauthorized edits, obsolete revision use and protected retrieval; review retention and external source register. |
| 8.1 | PM-C02-01, PM-C09-01, PM-C10-01, PM-C11-01 | Engineering / operations | Apply planned operational criteria to governed work and externally provided services; review unintended changes and corrective actions; retain records sufficient to demonstrate execution. | PM-VISO-8-1: Trace synthetic change and supplier action through authorization, validation and evidence; test unexpected change escalation. |
| 8.2 | PM-C02-01, PM-C04-01, PM-C15-01 | Risk owner | Reassess risks on planned schedule and significant proposed or actual changes using established criteria; preserve results and triggers. | PM-VISO-8-2: Exercise synthetic significant change and verify risk reassessment, decision and retained record. |
| 8.3 | PM-C02-01, PM-C09-01, PM-C10-01, PM-C11-01 | Risk owner / engineering | Execute approved treatment plan and record actual outcomes, exceptions and evidence; no closure solely on design publication. | PM-VISO-8-3: Trace sampled treatment to implementation reference, verification and residual-risk disposition. |
| 9.1 | PM-C10-01, PM-C11-01, PM-C17-01 | ISMS owner / assurance | Define measures, methods, measurement timing, accountable reviewers and evaluation criteria; preserve reliable evidence, trend and corrective follow-up. | PM-VISO-9-1: Inspect measurement definitions and sampled records; test stale/missing measurement alerts and review decisions. |
| 9.2.1 | PM-C01-01, PM-C11-01 | Internal audit owner | Plan internal audits against applicable ISMS requirements and actual implementation/effectiveness; distinguish author reviews from objective audits. | PM-VISO-9-2-1: Review approved audit scope and criteria, qualified reviewer and actual report; no audit claimed by mapping. |
| 9.2.2 | PM-C01-01, PM-C02-01, PM-C10-01, PM-C11-01, PM-C12-01 | Internal audit owner | Maintain risk-informed audit programme with prior findings, scope, methods, responsibilities, impartial reviewers, reporting and retained results. | PM-VISO-9-2-2: Sample audit programme and reporting; test conflict-of-interest check and corrective tracking. |
| 9.3.1 | PM-C01-01, PM-C02-01, PM-C10-01 | Top management | Schedule management review of ISMS suitability, adequacy and effectiveness with actual decision authority. | PM-VISO-9-3-1: Inspect dated management review schedule and completed review record. |
| 9.3.2 | PM-C01-01, PM-C02-01, PM-C10-01, PM-C11-01, PM-C12-01 | Top management / ISMS owner | Prepare review inputs covering earlier actions, changing context and stakeholders, performance, objectives, audits, nonconformities, risk treatment and improvement opportunities. | PM-VISO-9-3-2: Reconcile review input packet with current registers and measurement population; flag missing inputs. |
| 9.3.3 | PM-C01-01, PM-C02-01, PM-C10-01, PM-C12-01 | Top management | Record management review decisions, changes, improvement actions, owners and follow-up evidence. | PM-VISO-9-3-3: Trace sampled decisions to assigned corrective work and actual disposition. |
| 10.1 | PM-C01-01, PM-C09-01, PM-C11-01, PM-C12-01 | ISMS owner / engineering | Maintain improvement backlog derived from risk, review, incident, audit and operational evidence; assess whether changes improve the ISMS. | PM-VISO-10-1: Trace improvement proposal to measured outcome and reviewed decision. |
| 10.2 | PM-C01-01, PM-C02-01, PM-C10-01, PM-C11-01, PM-C12-01 | Corrective action owner | Contain and correct nonconformance, assess consequences and causes, look for similar failures, implement corrective action, verify effectiveness and revise ISMS as necessary. | PM-VISO-10-2: Exercise synthetic deficiency through correction, root-cause analysis, related-scope review and independent retest; retain evidence. |

### ISMS integration and verification boundaries

- Thirty leaf clauses across 4–10 are represented. Parent clauses 6.1, 7.5, 9.2 and 9.3 are covered by their child clauses, not counted separately; lettered requirements need complete licensed-text reconciliation. All management-system requirements apply to a claim of conformity. Annex A is assessed through risk treatment and the SoA, not assumed uniformly applicable or excluded based on product tier.
- Proposed schedule: review scope, context, objectives, policy, risk and ISMS performance at planned intervals and after relevant changes; define actual cadence, owner and record population during qualification. No universal annual interval is asserted for ISO clauses that require planned intervals. No actual scope, risk acceptance, resources, appointed owner, executed audit or certification is claimed.
- Include additional controls for AI-assisted risks where required; distinguish baseline product safeguards, actual organizational ISMS scope, and provider/shared responsibilities. Preserve privacy, secure communication, independent review, open-source licensing and authorized lifecycle gates. No new vendor or paid standard purchase authorized.
- Next: draft Annex A organizational controls A.5.1–A.5.37, then people, physical and technological controls. Retain full licensed ISO/IEC 27001 and relevant ISO/IEC 27002 review, Amendment 1 applicability evidence, SoA rationale, implementation state and independent acceptance under BL-006/007/008.

## Draft SoA — 93 reference controls

Assess all 93 references and any necessary additional controls. For each row, verify the exact control against licensed ISO text; document inclusion/exclusion rationale, associated risk, actual implementation status, named owner, tests and evidence. The proposed links are starting points, not definitive equivalence. Required controls cannot be excluded for small scope. Add organization-specific controls (including AI threats) when needed. Complete the individual clause subrequirements and SoA before affected ADR approval and final architecture acceptance. No exclusion or implementation status has been approved.

| Annex A reference | Proposed control family | Applicability | Inclusion/exclusion rationale | Implementation |
| --- | --- | --- | --- | --- |
| A.5.1 | PM-C01 | Pending | Pending risk justification | Not verified |
| A.5.2 | PM-C01 | Pending | Pending risk justification | Not verified |
| A.5.3 | PM-C05 | Pending | Pending risk justification | Not verified |
| A.5.4 | PM-C01 | Pending | Pending risk justification | Not verified |
| A.5.5 | PM-C02 | Pending | Pending risk justification | Not verified |
| A.5.6 | PM-C02 | Pending | Pending risk justification | Not verified |
| A.5.7 | PM-C02 | Pending | Pending risk justification | Not verified |
| A.5.8 | PM-C09 | Pending | Pending risk justification | Not verified |
| A.5.9 | PM-C04 | Pending | Pending risk justification | Not verified |
| A.5.10 | PM-C01 | Pending | Pending risk justification | Not verified |
| A.5.11 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.5.12 | PM-C06 | Pending | Pending risk justification | Not verified |
| A.5.13 | PM-C06 | Pending | Pending risk justification | Not verified |
| A.5.14 | PM-C16 | Pending | Pending risk justification | Not verified |
| A.5.15 | PM-C05 | Pending | Pending risk justification | Not verified |
| A.5.16 | PM-C05 | Pending | Pending risk justification | Not verified |
| A.5.17 | PM-C07 | Pending | Pending risk justification | Not verified |
| A.5.18 | PM-C05 | Pending | Pending risk justification | Not verified |
| A.5.19 | PM-C02 | Pending | Pending risk justification | Not verified |
| A.5.20 | PM-C02 | Pending | Pending risk justification | Not verified |
| A.5.21 | PM-C02 | Pending | Pending risk justification | Not verified |
| A.5.22 | PM-C02 | Pending | Pending risk justification | Not verified |
| A.5.23 | PM-C02 | Pending | Pending risk justification | Not verified |
| A.5.24 | PM-C12 | Pending | Pending risk justification | Not verified |
| A.5.25 | PM-C12 | Pending | Pending risk justification | Not verified |
| A.5.26 | PM-C12 | Pending | Pending risk justification | Not verified |
| A.5.27 | PM-C12 | Pending | Pending risk justification | Not verified |
| A.5.28 | PM-C10 | Pending | Pending risk justification | Not verified |
| A.5.29 | PM-C13 | Pending | Pending risk justification | Not verified |
| A.5.30 | PM-C13 | Pending | Pending risk justification | Not verified |
| A.5.31 | PM-C01 | Pending | Pending risk justification | Not verified |
| A.5.32 | PM-C09 | Pending | Pending risk justification | Not verified |
| A.5.33 | PM-C10 | Pending | Pending risk justification | Not verified |
| A.5.34 | PM-C16 | Pending | Pending risk justification | Not verified |
| A.5.35 | PM-C11 | Pending | Pending risk justification | Not verified |
| A.5.36 | PM-C01 | Pending | Pending risk justification | Not verified |
| A.5.37 | PM-C01 | Pending | Pending risk justification | Not verified |
| A.6.1 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.6.2 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.6.3 | PM-C02 | Pending | Pending risk justification | Not verified |
| A.6.4 | PM-C01 | Pending | Pending risk justification | Not verified |
| A.6.5 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.6.6 | PM-C16 | Pending | Pending risk justification | Not verified |
| A.6.7 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.6.8 | PM-C12 | Pending | Pending risk justification | Not verified |
| A.7.1 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.7.2 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.7.3 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.7.4 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.7.5 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.7.6 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.7.7 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.7.8 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.7.9 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.7.10 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.7.11 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.7.12 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.7.13 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.7.14 | PM-C14 | Pending | Pending risk justification | Not verified |
| A.8.1 | PM-C05 | Pending | Pending risk justification | Not verified |
| A.8.2 | PM-C05 | Pending | Pending risk justification | Not verified |
| A.8.3 | PM-C05 | Pending | Pending risk justification | Not verified |
| A.8.4 | PM-C05 | Pending | Pending risk justification | Not verified |
| A.8.5 | PM-C05 | Pending | Pending risk justification | Not verified |
| A.8.6 | PM-C17 | Pending | Pending risk justification | Not verified |
| A.8.7 | PM-C08 | Pending | Pending risk justification | Not verified |
| A.8.8 | PM-C08 | Pending | Pending risk justification | Not verified |
| A.8.9 | PM-C04 | Pending | Pending risk justification | Not verified |
| A.8.10 | PM-C06 | Pending | Pending risk justification | Not verified |
| A.8.11 | PM-C06 | Pending | Pending risk justification | Not verified |
| A.8.12 | PM-C06 | Pending | Pending risk justification | Not verified |
| A.8.13 | PM-C13 | Pending | Pending risk justification | Not verified |
| A.8.14 | PM-C13 | Pending | Pending risk justification | Not verified |
| A.8.15 | PM-C10 | Pending | Pending risk justification | Not verified |
| A.8.16 | PM-C10 | Pending | Pending risk justification | Not verified |
| A.8.17 | PM-C10 | Pending | Pending risk justification | Not verified |
| A.8.18 | PM-C05 | Pending | Pending risk justification | Not verified |
| A.8.19 | PM-C04 | Pending | Pending risk justification | Not verified |
| A.8.20 | PM-C03 | Pending | Pending risk justification | Not verified |
| A.8.21 | PM-C03 | Pending | Pending risk justification | Not verified |
| A.8.22 | PM-C03 | Pending | Pending risk justification | Not verified |
| A.8.23 | PM-C03 | Pending | Pending risk justification | Not verified |
| A.8.24 | PM-C07 | Pending | Pending risk justification | Not verified |
| A.8.25 | PM-C09 | Pending | Pending risk justification | Not verified |
| A.8.26 | PM-C09 | Pending | Pending risk justification | Not verified |
| A.8.27 | PM-C09 | Pending | Pending risk justification | Not verified |
| A.8.28 | PM-C09 | Pending | Pending risk justification | Not verified |
| A.8.29 | PM-C11 | Pending | Pending risk justification | Not verified |
| A.8.30 | PM-C09 | Pending | Pending risk justification | Not verified |
| A.8.31 | PM-C09 | Pending | Pending risk justification | Not verified |
| A.8.32 | PM-C09 | Pending | Pending risk justification | Not verified |
| A.8.33 | PM-C06 | Pending | Pending risk justification | Not verified |
| A.8.34 | PM-C11 | Pending | Pending risk justification | Not verified |

References: [ISO 27001](https://www.iso.org/standard/27001), [Amendment 1](https://www.iso.org/standard/88435.html), [ISO 27002](https://www.iso.org/standard/75652.html), [PM-39](CONTROL_REGISTER.md).

## Initial control design and assessment status

Use [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md) to refine each proposed family link into specific controls, verification IDs, scope and evidence. The family links are provisional and not exact equivalences. For each individual row record formal applicability and baseline relevance separately, risk/scope rationale, shared responsibility, accountable named owner, specific control design, cadence, test, implementation reference and evidence. Both applicability decisions remain pending until individual assessment. No row is approved, implemented or verified by the catalog. Authoritative text access and completeness reconciliation remain blocking.

## Acceptance criteria

- [ ] Reconcile every individual reference and applicable testing procedure with authoritative source material.
- [ ] Record formal applicability and engineering-baseline relevance separately, with risk and scope rationale.
- [ ] Assign project-side/shared responsibility, named owner, specific control design, test ID, cadence, ADR and evidence plan before affected ADR approval.
- [ ] Obtain independent verification before claiming implementation or formal assurance.

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial planning specification |
| 0.2 | 2026-12-20 | Clarified acceptance obligations and completed document history |
| 0.3 | 2026-12-20 | Linked proposed control implementation contracts; individual mapping remains blocked |
| 0.4 | 2026-12-20 | Added 30 leaf-clause designs for clauses 4–10; authorized previews and amendment checked; full normative text and Annex A drafting pending |
