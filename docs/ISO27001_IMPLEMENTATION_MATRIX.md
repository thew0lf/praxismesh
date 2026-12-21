# ISO/IEC 27001 Implementation Matrix and Draft Statement of Applicability

| Document control | Value |
| --- | --- |
| Identifier | PM-42 |
| Revision | 0.5 |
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
| A.5.1 | PM-C01, PM-C02 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.2 | PM-C01, PM-C05 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.3 | PM-C01, PM-C05, PM-C09, PM-C11 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.4 | PM-C01, PM-C02, PM-C10 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.5 | PM-C01, PM-C02, PM-C12, PM-C16 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.6 | PM-C02, PM-C08 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.7 | PM-C02, PM-C08, PM-C10, PM-C15 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.8 | PM-C01, PM-C02, PM-C09, PM-C11 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.9 | PM-C04, PM-C06, PM-C15 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.10 | PM-C01, PM-C05, PM-C06, PM-C15 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.11 | PM-C04, PM-C05, PM-C06, PM-C14 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.12 | PM-C06, PM-C16 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.13 | PM-C06, PM-C10, PM-C15 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.14 | PM-C03, PM-C05, PM-C06, PM-C07, PM-C15, PM-C16 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.15 | PM-C03, PM-C05, PM-C14 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.16 | PM-C05, PM-C10 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.17 | PM-C05, PM-C07 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.18 | PM-C05, PM-C10, PM-C11 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.19 | PM-C02, PM-C06, PM-C07, PM-C16 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.20 | PM-C01, PM-C02, PM-C06, PM-C16 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.21 | PM-C02, PM-C08, PM-C09 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.22 | PM-C02, PM-C10, PM-C12 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.23 | PM-C02, PM-C03, PM-C06, PM-C07, PM-C13 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.24 | PM-C01, PM-C10, PM-C12, PM-C13 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.25 | PM-C10, PM-C12, PM-C16 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.26 | PM-C05, PM-C10, PM-C12, PM-C13 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.27 | PM-C09, PM-C11, PM-C12 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.28 | PM-C06, PM-C07, PM-C10, PM-C12 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.29 | PM-C03, PM-C05, PM-C12, PM-C13 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.30 | PM-C11, PM-C13, PM-C17 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.31 | PM-C01, PM-C02, PM-C16 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.32 | PM-C02, PM-C06, PM-C09 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.33 | PM-C06, PM-C07, PM-C10, PM-C13 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.34 | PM-C05, PM-C06, PM-C15, PM-C16 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.35 | PM-C01, PM-C11 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.36 | PM-C01, PM-C10, PM-C11, PM-C12 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
| A.5.37 | PM-C01, PM-C09, PM-C10, PM-C12, PM-C13 | Pending | [Draft risk relevance and design](#annex-a-organizational-control-designs); formal rationale pending | Not verified |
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

## Annex A organizational control designs

Source basis: [ISO/IEC 27001 edition listing](https://www.iso.org/standard/27001), publicly indexed [Bureau of Indian Standards adoption PDF](https://www.services.bis.gov.in/tmp/LITD23420436_29122022_1.pdf) (Table A.1 organizational entries, extracted text available), and [Citation ISO control index](https://www.qmsuk.com/iso-standards/iso-27001/iso-27001-controls) (A.5.1–A.5.37). The BIS source page-image retrieval failed; edition provenance, full licensed normative text and relevant ISO/IEC 27002 guidance remain to be qualified. All designs are original project planning, not reproduction of normative text or approved SoA.

| Reference / risk relevance | Proposed detailed controls | Proposed accountability | Original PraxisMesh design | Proposed cadence | Planned verification and evidence |
| --- | --- | --- | --- | --- | --- |
| A.5.1 / Policy governance | PM-C01-01, PM-C02-01 | ISMS / accountable owner | Approve and distribute versioned security policies covering human and agent activity; obtain appropriate acknowledgments. | On material change and planned review | PM-VISO-A-5-1: Inspect approved revisions, distribution and acknowledgments. |
| A.5.2 / Accountability | PM-C01-01, PM-C05-01 | ISMS / accountable owner | Assign human control owners, delegated authorities and reporting paths across all modes and shared service boundaries. | On role or scope change | PM-VISO-A-5-2: Compare responsibility records to actual grants and decisions. |
| A.5.3 / Conflicting duties | PM-C01-01, PM-C05-01, PM-C09-01, PM-C11-01 | ISMS / accountable owner | Prevent execution agents and change authors from accepting their own protected work; document independent reviewer availability and constraints. | Each protected decision | PM-VISO-A-5-3: Attempt synthetic self-approval and verify denial and escalation. |
| A.5.4 / Management oversight | PM-C01-01, PM-C02-01, PM-C10-01 | ISMS / accountable owner | Require accountable management to enforce security procedures and review deviations, resources and corrective actions. | Planned review and deviation | PM-VISO-A-5-4: Sample actual management decisions and corrective records. |
| A.5.5 / Authority contacts | PM-C01-01, PM-C02-01, PM-C12-01, PM-C16-01 | ISMS / accountable owner | Maintain verified relevant regulatory and emergency contacts by actual jurisdiction and service scope; authorize disclosure through designated humans. | On jurisdiction change and planned review | PM-VISO-A-5-5: Check current contact register and tabletop escalation. |
| A.5.6 / Professional engagement | PM-C02-01, PM-C08-01 | ISMS / accountable owner | Maintain relevant security advisory sources, professional networks and responsible disclosure channels; do not assume membership or subscription. | Planned review | PM-VISO-A-5-6: Inspect source inventory and examples of actionable intelligence. |
| A.5.7 / Threat intelligence | PM-C02-01, PM-C08-01, PM-C10-01, PM-C15-01 | ISMS / accountable owner | Ingest approved advisories and analyze relevance to assets, dependencies, model/tool boundaries and AI-assisted abuse; prioritize actionable treatments. | Recurring monitoring and material threat discovery | PM-VISO-A-5-7: Replay a synthetic advisory and trace relevance analysis, ownership and remediation. |
| A.5.8 / Project security | PM-C01-01, PM-C02-01, PM-C09-01, PM-C11-01 | ISMS / accountable owner | Integrate threat modeling, risk treatment, review and test requirements into planning, architecture and delivery; distinguish development and launch gates. | Each governed project or change | PM-VISO-A-5-8: Trace synthetic requirement to risk, control design, verification and acceptance gate. |
| A.5.9 / Asset ownership | PM-C04-01, PM-C06-01, PM-C15-01 | ISMS / accountable owner | Maintain scoped inventory of code, infrastructure, identities, data, knowledge, models, tools, licenses and accountable owners. | On change and planned reconciliation | PM-VISO-A-5-9: Compare representative actual inventory to deployment and repository evidence. |
| A.5.10 / Acceptable use | PM-C01-01, PM-C05-01, PM-C06-01, PM-C15-01 | ISMS / accountable owner | Document approved purposes, handling rules and permitted model/tool actions; prevent unauthorized destinations and execution scope. | On onboarding, policy change and governed action | PM-VISO-A-5-10: Test synthetic prohibited use and inspect policy acknowledgments. |
| A.5.11 / Asset return | PM-C04-01, PM-C05-01, PM-C06-01, PM-C14-01 | ISMS / accountable owner | Recover devices, credentials, information and access on contract or role change; retain authorized records and confirm client asset return. | On departure or assignment change | PM-VISO-A-5-11: Exercise synthetic offboarding and verify custody, revocation and disposition. |
| A.5.12 / Classification | PM-C06-01, PM-C16-01 | Data / privacy owner | Classify project information by confidentiality, integrity and availability needs and applicable commitments; inherit classification across derivatives. | At intake and material change | PM-VISO-A-5-12: Test synthetic classification and derived-record policy inheritance. |
| A.5.13 / Labels | PM-C06-01, PM-C10-01, PM-C15-01 | Data / privacy owner | Attach machine-readable classification, ownership and scope to data and artifacts; communicate labels without exposing confidential values. | At creation, import and reclassification | PM-VISO-A-5-13: Inspect labels through retrieval, export and transformed artifacts. |
| A.5.14 / Secure transfer | PM-C03-01, PM-C05-01, PM-C06-01, PM-C07-01, PM-C15-01, PM-C16-01 | Data / privacy owner | Authorize source, destination, purpose and channel for information exchanges; encrypt where required and prevent restricted material in public Git or unauthorized models. | Each governed transfer | PM-VISO-A-5-14: Test synthetic allowed and prohibited transfers and redacted audit evidence. |
| A.5.15 / Access governance | PM-C03-01, PM-C05-01, PM-C14-01 | Identity / security | Define risk-based physical and logical access policy, default-deny scope and business-justified approvals. | At policy and grant change | PM-VISO-A-5-15: Review policy and test isolated unauthorized access. |
| A.5.16 / Identity lifecycle | PM-C05-01, PM-C10-01 | Identity / security | Maintain unique attributable human and workload identities with authorized provisioning, update, expiry and revocation. | Each identity lifecycle event | PM-VISO-A-5-16: Exercise synthetic account provisioning, ownership change and revocation. |
| A.5.17 / Credential handling | PM-C05-01, PM-C07-01 | Identity / security | Protect authentication information with approved secret stores and secure enrollment/recovery; prevent credential leakage to logs, agents and source. | On issuance, recovery and rotation | PM-VISO-A-5-17: Test synthetic secret redaction, recovery authorization and revoked factor denial. |
| A.5.18 / Entitlement review | PM-C05-01, PM-C10-01, PM-C11-01 | Identity / security | Authorize, review, modify and revoke effective privileges, including temporary agent grants and provider access. | Each grant change and risk-based review | PM-VISO-A-5-18: Inspect sampled grants and exercise expired or excessive entitlement denial. |
| A.5.19 / Supplier risk | PM-C02-01, PM-C06-01, PM-C07-01, PM-C16-01 | Supplier / platform owner | Assess actual provider security, data access, criticality, concentration and exit risk before onboarding; include model, tool and hosting services. | Before approval and material change | PM-VISO-A-5-19: Inspect assessments and test rejection of unqualified supplier integration. |
| A.5.20 / Supplier terms | PM-C01-01, PM-C02-01, PM-C06-01, PM-C16-01 | Supplier / platform owner | Document relevant security, privacy, incident, continuity, subcontracting and evidence responsibilities in applicable agreements. | Before contractual commitment and on change | PM-VISO-A-5-20: Compare actual agreement coverage to responsibility and risk records. |
| A.5.21 / Supply-chain integrity | PM-C02-01, PM-C08-01, PM-C09-01 | Supplier / platform owner | Track dependency provenance, model artifacts, build inputs and transitive supplier risks; qualify sources, licenses and security evidence. | At acquisition, build and significant change | PM-VISO-A-5-21: Inspect synthetic software bill of materials, provenance and dependency gate results. |
| A.5.22 / Supplier service review | PM-C02-01, PM-C10-01, PM-C12-01 | Supplier / platform owner | Monitor agreed services, evidence freshness, incidents and material changes; require remediation or authorized exit when gaps arise. | Risk-based review and change notification | PM-VISO-A-5-22: Simulate expired supplier evidence and trace escalation, treatment and reapproval. |
| A.5.23 / Cloud governance | PM-C02-01, PM-C03-01, PM-C06-01, PM-C07-01, PM-C13-01 | Supplier / platform owner | Define acquisition, operation, change and exit controls with provider-specific shared responsibilities; verify portability and data disposal for actual services. | Before onboarding and at change or exit | PM-VISO-A-5-23: Inspect selected profile responsibilities; exercise isolated backup portability and scoped provider revocation. |
| A.5.24 / Incident readiness | PM-C01-01, PM-C10-01, PM-C12-01, PM-C13-01 | Security / incident owner | Maintain documented incident roles, contacts, escalation, evidence handling and response exercises; identify actual coverage limitations. | Planned exercise and material change | PM-VISO-A-5-24: Tabletop an isolated incident and verify accountable response and coverage. |
| A.5.25 / Event triage | PM-C10-01, PM-C12-01, PM-C16-01 | Security / incident owner | Classify events by actual security impact, affected scope and escalation criteria; preserve accountable decisions. | Each qualifying event | PM-VISO-A-5-25: Inject benign synthetic alerts and verify classification and incident routing. |
| A.5.26 / Incident response | PM-C05-01, PM-C10-01, PM-C12-01, PM-C13-01 | Security / incident owner | Contain, investigate, correct and recover through authorized procedures; assess notification requirements and restrict agent actions. | Each incident | PM-VISO-A-5-26: Tabletop synthetic incident with scoped containment and recovery verification. |
| A.5.27 / Incident learning | PM-C09-01, PM-C11-01, PM-C12-01 | Security / incident owner | Translate root causes and lessons into control improvements, regression tests and tracked corrective work. | After incident or exercise | PM-VISO-A-5-27: Trace synthetic lessons to corrective changes and retest. |
| A.5.28 / Evidence custody | PM-C06-01, PM-C07-01, PM-C10-01, PM-C12-01 | Security / incident owner | Collect only authorized relevant evidence, preserve provenance, integrity, chain of custody and access restrictions; assess legal obligations. | Each evidence collection | PM-VISO-A-5-28: Verify synthetic evidence hashes, custody events and unauthorized access denial. |
| A.5.29 / Disruption security | PM-C03-01, PM-C05-01, PM-C12-01, PM-C13-01 | ISMS / accountable owner | Preserve access, isolation and confidentiality during recovery and degraded operation; require approved exceptions and protected reopening. | During disruption and exercises | PM-VISO-A-5-29: Exercise isolated failover and verify equivalent safeguards or controlled shutdown. |
| A.5.30 / Continuity readiness | PM-C11-01, PM-C13-01, PM-C17-01 | Continuity / platform | Define recovery objectives from actual impact and commitments; qualify backup, restore and alternative processing capabilities. | Risk-based exercise and material change | PM-VISO-A-5-30: Measure isolated restore and fallback results against approved objectives. |
| A.5.31 / Obligation register | PM-C01-01, PM-C02-01, PM-C16-01 | ISMS / accountable owner | Identify applicable legal, regulatory and contractual obligations by actual entity, data and jurisdiction; link each to control and review owner. | On material change and planned review | PM-VISO-A-5-31: Trace sampled obligations to decisions, treatment and current source evidence. |
| A.5.32 / Intellectual property | PM-C02-01, PM-C06-01, PM-C09-01 | Release / licensing | Track code, model, dataset, dependency and asset rights; qualify Apache-2.0 compatibility, distribution terms and third-party notices before use or release. | At acquisition, change and release | PM-VISO-A-5-32: Review synthetic incompatible dependency and missing notice; verify gate rejection. |
| A.5.33 / Record protection | PM-C06-01, PM-C07-01, PM-C10-01, PM-C13-01 | ISMS / accountable owner | Protect required records against loss, destruction, falsification and unauthorized release; apply purpose-specific retention and restore verification. | At creation and lifecycle review | PM-VISO-A-5-33: Test isolated unauthorized mutation, recovery and authorized disposal. |
| A.5.34 / Personal information | PM-C05-01, PM-C06-01, PM-C15-01, PM-C16-01 | Data / privacy owner | Identify actual privacy roles, processing purposes and obligations; enforce scoped access, minimization, rights handling and authorized disclosures. | At new processing, transfer and rights request | PM-VISO-A-5-34: Exercise synthetic personal-data intake, correction, deletion and prohibited transfer. |
| A.5.35 / Independent review | PM-C01-01, PM-C11-01 | Independent assurance | Arrange competent impartial reviews of security design and operation at planned intervals and significant changes; track limitations and findings. | Planned review and significant change | PM-VISO-A-5-35: Inspect reviewer independence and actual report; reject unsupported acceptance claims. |
| A.5.36 / Policy conformity | PM-C01-01, PM-C10-01, PM-C11-01, PM-C12-01 | ISMS / accountable owner | Review actual adherence to approved policies, rules and standards; track deviations, remediation and retest rather than silently accepting exceptions. | Planned review and deviation | PM-VISO-A-5-36: Sample control execution and trace nonconformity to corrective verification. |
| A.5.37 / Operating procedures | PM-C01-01, PM-C09-01, PM-C10-01, PM-C12-01, PM-C13-01 | Engineering / operations | Maintain accessible versioned runbooks for build, deployment, incident response, backups, access and operations; link current procedures to actual execution evidence. | On procedure change and scheduled exercise | PM-VISO-A-5-37: Execute representative isolated runbook steps and inspect revision, outcome and gap records. |

### SoA and integration boundaries

- The topic column identifies proposed engineering risk relevance only. Formal inclusion/exclusion, specific risk linkage, named ownership, actual implementation state and evidence remain pending under clause 6.1.3. No control excluded; no control marked implemented. Assess additional project-specific controls beyond Annex A, including model/tool and AI-assisted threats.
- Preserve baseline safeguards in all operating modes, including Secure Communication by Design, human accountability, provider neutrality, open-source license governance and lifecycle-specific acceptance gates. Actual ISMS scope, legal duties and shared provider responsibilities must be established independently.
- Use synthetic tests in authorized isolated environments. No live resource operations, contract acceptance, supplier selection, license purchase, examination or certification authorized or claimed.
- Next: A.6 people and A.7 physical controls, then A.8 technological controls. Retain complete licensed-source reconciliation and SoA approval under BL-006/007/008.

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
| 0.5 | 2026-12-20 | Added 37 organizational control designs and verification intents; licensed-source and SoA approval remain pending |
