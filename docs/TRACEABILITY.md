# Architecture Requirements Traceability

| Document control | Value |
| --- | --- |
| Identifier | PM-18 |
| Revision | 0.37 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Map the approved architectural requirements to design specifications, planned phases and evidence. Identifiers introduced here are documentation references, not implemented control IDs.

## Requirement register

| ID | Requirement | Design | Planned verification phase |
| --- | --- | --- | --- |
| PM-R01 | Open-source, Apache-2.0 core; best tool for job | [Charter](CHARTER.md), [Technology](TECHNOLOGIES.md) | 1, 9 |
| PM-R02 | Solo-first, one codebase, evolutionary growth | [Organization](ORGANIZATION.md) | 2, 8 |
| PM-R03 | Personal, client, team, project and enterprise knowledge ownership | [Knowledge](KNOWLEDGE.md), [Organization](ORGANIZATION.md) | 2, 8 |
| PM-R04 | Multi-tenant, many-to-many memberships | [Organization](ORGANIZATION.md) | 2, 8 |
| PM-R05 | Hybrid engineering delegation and human approvals | [Orchestration](ORCHESTRATION.md) | 3, 5 |
| PM-R06 | Configurable models, restrictions and independent consultation | [Model governance](MODEL_GOVERNANCE.md), [Agents](AGENTS.md) | 3, 4 |
| PM-R07 | Scoped memory, hybrid retrieval and provenance | [Knowledge](KNOWLEDGE.md) | 2 |
| PM-R08 | Portable OCI, AWS, GCP, Azure and local deployments | [Infrastructure](INFRASTRUCTURE.md) | 1, 9 |
| PM-R09 | Backup, recovery and reproducibility | [Infrastructure](INFRASTRUCTURE.md) | 2, 6, 9 |
| PM-R10 | Security, privacy and secure communication in all modes | [Security](SECURITY_ARCHITECTURE.md) | All; formal validation 6 |
| PM-R11 | PCI DSS, SOC 2, ISO/IEC 27001 control alignment | [Compliance](COMPLIANCE.md) | Pre-implementation mapping; all phases; validation 6 |
| PM-R12 | Native collaboration and extensible integrations | [Collaboration](COLLABORATION.md) | 8 |
| PM-R13 | Dashboard, CLI, APIs and model hosts | [Dashboard](DASHBOARD.md) | 3, 8 |
| PM-R14 | Disciplined polyglot technology and licensing | [Technology](TECHNOLOGIES.md) | All |
| PM-R15 | Automated tests and independent review gates | [Testing](TESTING.md), [Assurance](ASSURANCE.md) | All |
| PM-R16 | Observability, model evaluation and cost attribution | [Observability](OBSERVABILITY.md) | 7 |
| PM-R17 | Professional GGCLTMGT docs and open-source distribution | [Standards](../DOCUMENTATION_STANDARDS.md) | 1, 9 |
| PM-R18 | AI-assisted adversarial threat prevention, detection, containment and recovery in all modes | [AI threat defense](AI_THREAT_DEFENSE.md), [Threat model](THREAT_MODEL.md) | All; formal validation 6 |
| PM-R19 | Privacy-by-default, purpose-limited processing, ownership, regional restrictions, retention, deletion and controlled reuse | [Privacy architecture](PRIVACY_DATA_PROTECTION.md) | All; formal validation 6 |
| PM-R20 | Layered repository data-loss prevention and secure CI/CD for human and agent changes | [Secure CI/CD](SECURE_CICD.md) | 1 and all subsequent phases |
| PM-R21 | Configurable environment/ref governance, approved test data, isolated runtime access and protected production promotion | [Environment governance](ENVIRONMENT_BRANCH_GOVERNANCE.md) | 1 and all subsequent phases |
| PM-R22 | Basic-package-first progressive delivery, reuse-before-build and proactive scope governance | [Delivery scope](DELIVERY_SCOPE.md), [ADR 0010](adr/0010-progressive-delivery.md) | All phases |
| PM-R23 | Design-system-driven accessible UI with evaluated technology choices | [Design system](UI_DESIGN_SYSTEM.md) | Applicable UI phases |
| PM-R24 | Apache-2.0 license governance, verified dependency/asset obligations and release enforcement | [License governance](LICENSE_GOVERNANCE.md) | All phases |

All requirements have design references; implementation evidence remains pending. Link each ID to acceptance tests, commit and review evidence as work progresses.

| PM-R25 | Multi-repository and monorepo project onboarding, scoped knowledge and governed cross-repository tasks | [PM-43](REPOSITORY_ONBOARDING.md) | Architecture; 1–5 basic package; incremental adapters |
| PM-R26 | Application modernization and migration planning, source/target traceability and controlled verification | [PM-44](MODERNIZATION_MIGRATION.md) | Enabling contracts in basic package; dedicated workflows after acceptance |
| PM-R27 | Technology-aware deterministic security scanning; vendor-neutral profiles and evidence | [PM-47](TECHNOLOGY_AWARE_SECURITY.md) | TAS-01–04; mandatory applicable safeguards from basic package; additional adapters incremental |
| PM-R28 | Shared deterministic rules and decision engine; pluggable jurisdiction/sector profiles and domain enforcement contracts | [PM-48](RULES_ENGINE.md) | RUL-01–04; minimum applicable integrations in basic package, additional packs demand-driven |

Track ONB-01–04 and MOD-01–05 against the specifications and roadmap; acceptance evidence and named owners remain pending. These are owner-agreed capability directions, not additional closed review findings.

## Architecture review traceability

The [principal architecture review](reviews/2026-12-20-principal-architecture.md) adds PA-01 through PA-12 as open findings. The [proposed architecture contracts](ARCHITECTURE_CONTRACTS.md) map these concerns to the existing requirements; they do not replace PM-R01 through PM-R17 or imply implementation evidence.

## Security review traceability

[Security engineering findings](reviews/2026-12-20-security-engineering.md), the [threat model](THREAT_MODEL.md) and [risk register](SECURITY_RISK_REGISTER.md) refine PM-R03, PM-R04, PM-R05, PM-R06, PM-R07, PM-R09, PM-R10, PM-R11, PM-R14 and PM-R15. The [AI threat defense architecture](AI_THREAT_DEFENSE.md) is owner-approved as PM-R18 and supplements existing requirements. Specific treatment plans, ratings and verification remain subject to review.

## Privacy review traceability

[Privacy review PM-REV-004](reviews/2026-12-20-privacy-data-protection.md) records DP-01 through DP-13. [PM-23](PRIVACY_DATA_PROTECTION.md) records approved refinements to PM-R02, PM-R03, PM-R04, PM-R06, PM-R07, PM-R08, PM-R09, PM-R10, PM-R11, PM-R16 and PM-R18. Owner approved the architectural refinements as PM-R19 on 2026-12-20. Deployment-specific policy and verification remain pending.

## PCI DSS review traceability

[PM-REV-005](reviews/2026-12-20-pci-dss.md) records PCI-01 through PCI-12. [PM-24](PCI_DSS.md) maps twelve PCI DSS requirement families to proposed controls and evidence, refining PM-R05, PM-R06, PM-R10, PM-R11, PM-R15, PM-R18, PM-R19 and PM-R20. Owner approved PM-24 design on 2026-12-20. Full scoped applicability, authoritative requirement mapping and verification remain pending.

## Environment and branch governance traceability

[PM-26](ENVIRONMENT_BRANCH_GOVERNANCE.md) refines PM-R05, PM-R10, PM-R11, PM-R15, PM-R19 and PM-R20. Owner approved PM-R21 on 2026-12-20; implementation evidence remains pending.

## SOC 2 review traceability

[PM-REV-007](reviews/2026-12-20-soc2.md) records SOC-01 through SOC-10. [PM-28](SOC2.md) maps common criteria and additional categories to existing controls and proposes shared evidence refinements for PM-R09, PM-R10, PM-R11, PM-R15 and PM-R18–PM-R22. Owner approved PM-28 on 2026-12-20. Applicable criterion-level mapping and evidence remain deployment-specific. No new architectural requirement is introduced.

## ISO/IEC 27001 review traceability

[PM-REV-008](reviews/2026-12-20-iso27001.md) records ISO-01 through ISO-10. [PM-29](ISO27001.md) refines PM-R09, PM-R10, PM-R11, PM-R15 and PM-R18–PM-R22 through ISMS requirements, risk treatment and shared evidence. Individual Annex A assessment and SoA require actual scope and authorized standard text.

## Senior AI engineering review traceability

[PM-REV-009](reviews/2026-12-20-senior-ai-engineering.md) records AI-01 through AI-11. [PM-30](AI_ENGINEERING.md) proposes qualification refinements to PM-R05, PM-R06, PM-R07, PM-R10, PM-R15, PM-R16 and PM-R18–PM-R22. Owner approved AI qualification design on 2026-12-20; implementation evidence remains pending. No new mandatory dependency.

## UI and licensing directive traceability

[PM-REV-010](reviews/2026-12-20-ui-licensing-directive.md) identifies UI-01 and LIC-01. PM-R23 and PM-R24 implement the approved direction; candidate selection and enforcement verification remain open. See the [consolidated findings register](FINDINGS_REGISTER.md) for dispositions.

## Senior software engineering review traceability

[PM-REV-011](reviews/2026-12-20-senior-software-engineering.md) records SW-01 through SW-11. [PM-34](SOFTWARE_ENGINEERING.md) proposes refinements to PM-R02, PM-R04–PM-R07, PM-R09–PM-R15 and PM-R18–PM-R24. Findings are tracked in PM-31. Owner approved PM-34 on 2026-12-20; implementation verification remains pending. No new product scope or dependency is introduced.

## Senior DevOps and platform engineering review traceability

[PM-REV-012](reviews/2026-12-20-senior-devops-platform-engineering.md) records DO-01–DO-12. [PM-36](PLATFORM_ENGINEERING.md) proposes refinements to PM-R02, PM-R08–PM-R11, PM-R14–PM-R16 and PM-R18–PM-R24. Reconcile shared treatments through PM-35. Owner approved PM-36 on 2026-12-20; implementation verification remains pending.

## Remaining specialist review traceability

PM-REV-013 (LIC-02–LIC-09), PM-REV-014 (PR-01–PR-08), and PM-REV-015 (TA-01–TA-08) refine PM-R08–PM-R11, PM-R14–PM-R16 and PM-R18–PM-R24. See PM-31 and the source reviews for verification obligations. Owner approved PM-REV-013, PM-REV-014 and PM-REV-015 on 2026-12-20. Individual treatment and verification remain outstanding. No additional mandatory dependencies.

## Documentation remediation traceability

[PM-REV-017](reviews/2026-12-20-rm01-documentation-remediation.md) records the RM-01 author-level consistency and mapping checks, corrections and remaining independent validation. TW-01–TW-14 retain original dispositions.

## Reconciliation traceability

[PM-37](REMEDIATION_PLAN.md) maps all 140 review findings and 18 risks to 12 shared treatments. PM-31 preserves original dispositions. Owner approved PM-37 on 2026-12-20. Actual control mappings, accountable owners, design resolutions and independent verification remain outstanding.

## Solo cloud reference traceability

PM-R02, PM-R08, PM-R09 and PM-R11 apply to [PM-38](OCI_SOLO_PROFILE.md). Verify free eligibility, measured minimum topology, cost safeguards, portability, backup/restore and applicable controls before affected technology ADRs.

## Security standards by default

PM-R11 and PM-R18 require relevant framework controls as mandatory engineering standards in all modes, independent of formal compliance obligations. [PM-39](CONTROL_REGISTER.md) distinguishes formal applicability and baseline relevance, with risk justification, design and evidence for each.

## Project responsibility boundary

The owner-approved [charter](CHARTER.md) scopes operational responsibility to PraxisMesh components, project resources, data and integrations. Trace project-side controls, dependency assurance, shared responsibilities and evidence to PM-R11 and related requirements.

## Control implementation traceability

PM-R11 uses [PM-39](CONTROL_REGISTER.md), [PM-40](PCI_DSS_IMPLEMENTATION_MATRIX.md), [PM-41](SOC2_IMPLEMENTATION_MATRIX.md) and [PM-42](ISO27001_IMPLEMENTATION_MATRIX.md). Link framework IDs, controls, scope, design, ADRs, tasks, test IDs, owners, cadence and evidence. Phase 6 consolidates operating evidence, not initial mapping.

## Shared control design traceability

PM-R10/PM-R11/PM-R15/PM-R18 use [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md) for project control design and verification intents; [PM-REV-018](reviews/2026-12-20-rm08-control-design.md) links RM-08 findings and SR-13. Authoritative row-level mapping and actual evidence remain outstanding.

## Security and compliance considerations

Traceability records must not contain confidential client data, credentials or sensitive evidence in the public repository.

## Acceptance criteria

- [ ] Verify coverage against approved requirements and ADRs.
- [ ] Attach implementation and test evidence to applicable requirement IDs.
- [ ] Track changes, exceptions and final acceptance.

## Related documentation

- [Roadmap](../ROADMAP.md)
- [Charter](CHARTER.md)
- [Assurance](ASSURANCE.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
| 0.3 | 2026-12-20 | Linked architecture findings and proposed contract refinements |
| 0.4 | 2026-12-20 | Mapped security review findings and proposed AI threat defense |
| 0.5 | 2026-12-20 | Added approved AI threat prevention requirement PM-R18 |
| 0.6 | 2026-12-20 | Linked privacy findings and proposed architecture refinements |
| 0.7 | 2026-12-20 | Recorded approved privacy requirement PM-R19 and corrected requirement table continuity |
| 0.8 | 2026-12-20 | Added approved CI/CD protection requirement PM-R20 |
| 0.9 | 2026-12-20 | Linked PCI review findings and repository DLP |
| 0.10 | 2026-12-20 | Linked proposed configurable environment and ref policy |
| 0.11 | 2026-12-20 | Added approved requirement PM-R21 |
| 0.12 | 2026-12-20 | Added approved progressive delivery requirement PM-R22 |
| 0.13 | 2026-12-20 | Linked SOC 2 design findings and shared control evidence |
| 0.14 | 2026-12-20 | Linked ISO readiness findings |
| 0.15 | 2026-12-20 | Linked AI engineering findings |
| 0.16 | 2026-12-20 | Added directive requirements and recorded AI approval |
| 0.17 | 2026-12-20 | Linked software engineering findings and proposed implementation standards |
| 0.18 | 2026-12-20 | Recorded software engineering approval |
| 0.19 | 2026-12-20 | Linked platform findings and operational readiness |
| 0.20 | 2026-12-20 | Linked remaining specialist reviews and recorded platform approval |
| 0.21 | 2026-12-20 | Linked comprehensive treatment mapping |
| 0.22 | 2026-12-20 | Corrected PM-R11 timing and linked implementation matrices |
| 0.23 | 2026-12-20 | Linked Solo OCI qualification requirements |
| 0.24 | 2026-12-20 | Traced approved mandatory risk-based baseline |
| 0.25 | 2026-12-20 | Recorded PCI design approval |
| 0.26 | 2026-12-20 | Recorded SOC 2 design approval |
| 0.27 | 2026-12-20 | Recorded open-source licensing approval |
| 0.28 | 2026-12-20 | Recorded project responsibility boundary traceability |
| 0.29 | 2026-12-20 | Added stable requirement IDs and milestone traceability |
| 0.30 | 2026-12-20 | Recorded performance, reliability and scalability approval |
| 0.31 | 2026-12-20 | Recorded testing review approval |
| 0.32 | 2026-12-20 | Recorded consolidated remediation approval |
| 0.33 | 2026-12-20 | Linked RM-01 verification record |
| 0.34 | 2026-12-20 | Recorded whole-tree static verification and remaining independent review |
| 0.35 | 2026-12-20 | Linked control designs and verification traceability |
| 0.36 | 2026-12-20 | Added PM-R27 and SEC-001–SEC-018 specification reference |
| 0.37 | 2026-12-20 | Added PM-R28 and RUL-01–04 for reusable rules and compliance profiles |
