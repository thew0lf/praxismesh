# Unified Security and Compliance Control Register

| Document control | Value |
| --- | --- |
| Identifier | PM-39 |
| Revision | 0.5 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Initial planning baseline; scope, authoritative verification and implementation pending |

## Control contract

One shared set of proposed implementation controls maps to PCI DSS, SOC 2 and ISO/IEC 27001. These are internal control families, not claims of one-to-one equivalence. Split a family into independently testable controls as needed. Each mapping row requires framework/version and exact requirement ID, applicability (applicable/not applicable/pending with rationale and scope), control ID, specific implementation, technology/ADR, accountable named owner, shared responsibility, cadence/trigger, milestone, test ID and acceptance criteria, evidence reference, status, exceptions and independent reviewer. No mandatory control may be excluded for schedule or cost. Do not mark any control implemented from design approval alone.

| Control | Purpose | Treatment | Proposed role | Proposed implementation | Verification |
| --- | --- | --- | --- | --- | --- |
| PM-C01 | Governance, scope and accountability | RM-08 | Maintainer / compliance | Document service boundary, applicable commitments, CDE influence, ISMS scope, owners, risk decisions and scope changes. | Scope and responsibility review; approved inventory and applicability records |
| PM-C02 | Risk, training and supplier management | RM-08 | Security / compliance | Risk assessment and treatment, competence, supplier terms, due diligence, independent oversight, review cadence. | Risk register, SoA, training and vendor review evidence |
| PM-C03 | Network and execution isolation | RM-04 | Platform / security | Default-deny network, runner isolation, scoped mounts, egress, approved routes, boundary diagrams. | Negative connectivity, sandbox and segmentation tests; rule reviews |
| PM-C04 | Secure configuration and inventory | RM-07 | Platform / release | Versioned hardened baselines, asset and software inventory, drift checks, restricted administration. | Configuration and drift tests; inventory and approved changes |
| PM-C05 | Identity and access management | RM-03 | Identity / security | Unique identities, MFA where applicable, scoped grants, revocation, role separation and service-account controls. | Denied access, MFA, credential lifecycle and periodic access review evidence |
| PM-C06 | Data classification, minimization and lifecycle | RM-06 | Privacy / knowledge | Exclude real payment account data from ordinary workflows; minimize, classify, retain and delete data and derivatives; document justified scope exclusions. | Synthetic data canaries, retention/deletion and restoration tests; disposal records |
| PM-C07 | Cryptography and secrets | RM-04 | Platform / security | Approved cryptography, TLS, certificate and key lifecycle, short-lived credentials, protected secret stores; never raw secrets in prompts or source. | Transport, rotation, revocation and secret scanning tests |
| PM-C08 | Malware and vulnerability management | RM-09 | Security / operations | Risk-based endpoint protection, vulnerability scans, patching, malware detection and response, approved software. | Scanner evidence, remediation and retest records; endpoint configuration |
| PM-C09 | Secure SDLC and release governance | RM-07 | Software / release | Reviewed changes, tests, DLP, license checks, SBOM, provenance, signed artifacts and protected promotion; isolated preproduction, synthetic fixtures, no test accounts in production. | Negative pipeline tests, review, artifact verification and promotion evidence |
| PM-C10 | Audit, monitoring and evidence | RM-08 | Security / assurance | Attributable, access-controlled, integrity-protected audit events; time synchronization, monitoring, retention and review per applicable requirements. | Audit completeness and tamper tests; retention and review records |
| PM-C11 | Security assessment and validation | RM-11 | Security / assurance | Applicable internal/external scans, penetration and segmentation testing; qualified independence, remediation and regression. | Authorized testing results and retests; assessor qualification where required |
| PM-C12 | Incident response and control failure | RM-09 | Security / operations | Detection, alerting, containment, reporting, investigation and recovery; accidental payment data exposure workflow. | Incident exercises, alert tests, corrective actions and redacted incident evidence |
| PM-C13 | Resilience and continuity | RM-09 | Platform / operations | Consistent encrypted backups, separate keys, recovery objectives and restoration, operational continuity and capacity. | Restore and fault tests; measured RPO/RTO and continuity exercises |
| PM-C14 | Physical and personnel safeguards | RM-08 | Operator / provider | Physical access, media protection, disposal, remote work, screening and onboarding/offboarding where applicable; provider responsibility. | Provider evidence, procedures, access and disposal records |
| PM-C15 | Processing integrity and AI governance | RM-05 | Software / AI | Typed contracts, provenance, task state, action-bound approval, bounded retries, input/output validation, independent review. | Concurrency, malformed output, replay, reconciliation and acceptance tests |
| PM-C16 | Privacy rights and authorized disclosure | RM-06 | Privacy / operator | Notices, purpose and lawful authority, approved transfers, rights workflows, vendor commitments and breach notification. | Synthetic rights/transfer tests, processing inventory, notices and response records |
| PM-C17 | Capacity and resource protection | RM-02 | Platform / AI | Bounded concurrency, quotas, budgets, health and capacity objectives, admission control and measurement. | Load, resource exhaustion and budget tests; capacity records |

## Independent applicability and baseline determinations

Record two separate fields for every framework mapping: formal applicability (applicable/not applicable/pending, with scope rationale) and engineering-baseline relevance (required/not relevant/pending, with documented risk rationale). When either determination requires a control, design, implement, test and verify it before affected acceptance. A formal non-applicability decision never automatically removes a relevant baseline control. Include proportionate implementation, control owner, evidence and reviewer. Do not mark formal conformity, certification or attestation as achieved.

## Project responsibility assignment

For every required control, record the project-owned implementation, external dependency or shared responsibility, evidence source, project-side verification and accountable owner. Assess dependency failure and assurance gaps; never treat external ownership as automatic exclusion. Scope evidence collection to the project and its integrations.

## Control design and verification catalog

[PM-45](CONTROL_IMPLEMENTATION_DESIGN.md) defines initial project-level implementation bundles PM-C01-01–PM-C17-01 with stable verification intents PM-V01-01–PM-V17-01. All seventeen families are relevant to the engineering baseline; do not infer individual normative applicability from family mapping. Proposed triggers, roles and pass conditions are not executed evidence or named owner assignments. Split bundles as required; reconcile individual rows to authoritative texts and validate exact control coverage before affected ADR approval.

## Required decision order

Requirements and scope → control design and individual framework mappings → evaluate technologies against the controls → affected ADRs with impact analysis → detailed tasks and tests → implementation → independent verification. Preliminary mapping may be refined by bounded evaluation, but no affected ADR receives final approval until applicable requirements, control design, feasibility evidence and tests are resolved. Formal certification or attestation remains separately scoped.

## Extensible compliance mapping

[PM-48](RULES_ENGINE.md) defines a common decision engine and jurisdiction/sector/customer rule-pack contract. Reuse control IDs and verified evidence across applicable obligations without asserting equivalence. Record source/version, applicability facts, obligation IDs, mappings, ownership, conflicts and evidence per profile. Mandatory baseline and applicable legal requirements remain enforceable regardless of profile selection. No global country catalog is a prerequisite to the basic package.

## Framework matrices

- [PCI DSS](PCI_DSS_IMPLEMENTATION_MATRIX.md)
- [SOC 2](SOC2_IMPLEMENTATION_MATRIX.md)
- [ISO/IEC 27001 and draft SoA](ISO27001_IMPLEMENTATION_MATRIX.md)

Use the existing findings register and RM-08; no separate GRC application. Keep actual client scope and confidential operational evidence private. All initial mappings are proposed and require authoritative requirement-level verification.

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial control register |
| 0.2 | 2026-12-20 | Separated formal applicability from mandatory baseline relevance |
| 0.3 | 2026-12-20 | Required shared responsibility and project-scoped evidence |
| 0.4 | 2026-12-20 | Linked detailed control designs and stable verification intents |
| 0.5 | 2026-12-20 | Linked extensible obligation profiles and shared rules contract |
