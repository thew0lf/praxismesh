# Implementation Roadmap

**Status:** Planned. No phase has received final engineering acceptance. Security, testing, documentation and compliance apply continuously, beginning with Phase 1. The author-level technical writing review is recorded in [review PM-REV-001](docs/reviews/2026-12-20-technical-writing.md); it does not satisfy independent phase acceptance.

## Delivery strategy

The approved [basic package and scope governance](docs/DELIVERY_SCOPE.md) establishes the first usable milestone across relevant phase deliverables. Optional extensions remain staged; applicable safeguards and the fourteen phase gates remain mandatory. Material additions require owner approval. Mandatory security and applicable compliance requirements are not optional scope additions. Determine requirement-level applicability and planned evidence before affected implementation; implement and verify controls as each capability is delivered. Phase 6 consolidates validation and readiness, not initial security implementation.

## Security standards by default

Apply relevant PCI DSS, SOC 2 and ISO/IEC 27001 controls as mandatory engineering standards across all modes, independent of formal assessment obligations. Record formal applicability and baseline relevance separately in [PM-39](docs/CONTROL_REGISTER.md); resolve required controls before affected ADR approval and verify before acceptance. Use proportionate implementations without weakening safeguards.

## Project responsibility boundary

Apply operational and control requirements to PraxisMesh-managed components, project resources, data and integration boundaries. Reuse existing enterprise services and verify shared responsibilities and project-side controls. Do not duplicate enterprise-wide administration.

## Capability milestones

Track requirements, tasks, owners, dependencies, acceptance tests and evidence in versioned specifications and linked issue records when implementation planning begins. Owner approval is not implementation completion. No fixed delivery dates are assumed.

| ID | Deliverable | Target | Status |
| --- | --- | --- | --- |
| ONB-01 / MOD-01 | Multi-repository and monorepo contracts; source/target revision and evidence links | Architecture remediation, before affected ADRs | Planned |
| ONB-02 | Local/remote onboarding, component discovery and scoped knowledge | Phases 1–2, basic package | Planned |
| ONB-03 | Governed cross-repository task and verification | Phases 3–5, basic package | Planned |
| ONB-04 | Additional Git adapters and deeper dependency discovery | Incremental after initial qualification | Future |
| MOD-02 | Modernization assessment and migration plan | After basic-package acceptance | Future |
| MOD-03 | Bounded migration pilot and parity verification | After MOD-02 and target ADR approval | Future |
| MOD-04 | Controlled cross-service/data migration and cutover | Demand-driven after pilot | Future |
| MOD-05 | Reusable migration workflows | After demonstrated benefit | Future |
| TAS-01 | Technology-aware security discovery, scanner contract, control and license design | Before affected ADR approval | Backlog |
| TAS-02 | Minimum qualified existing scanner integrations for supported basic-package workflows | Phases 1–5 | Backlog |
| TAS-03 | Findings, provenance, deterministic gates, offline freshness, exceptions and evidence tests | Before affected release acceptance | Backlog |
| TAS-04 | Additional language/provider adapters and authorized cloud/dynamic scanning | Incremental, subject to applicable control requirements | Future |
| RUL-01 | Shared rules contract, conflict resolution, extension schema and technology evaluation | Before affected ADR approval | Backlog |
| RUL-02 | Smallest qualified shared evaluator and necessary basic-package integrations | Phases 1–5 | Backlog |
| RUL-03 | Lifecycle, enforcement, evidence, failure and applicable profile qualification | Before affected acceptance | Backlog |
| RUL-04 | Additional domain adapters and jurisdiction/sector packs | Incremental, demand-driven; applicable obligations remain mandatory | Future |

See [repository onboarding](docs/REPOSITORY_ONBOARDING.md) and [modernization and migration](docs/MODERNIZATION_MIGRATION.md). Preserve the nine delivery phases and mandatory gates; no migration product is required for the initial release.

Track [PM-47](docs/TECHNOLOGY_AWARE_SECURITY.md) / [issue #1](https://github.com/thew0lf/praxismesh/issues/1), including SEC-001–SEC-018 and TAS-01–04. Existing mandatory security controls remain required; no scanner vendor or duplicate scanning platform is mandated. RM-08 remains active.

## Pre-implementation architecture remediation

- [x] Approve [architecture remediation and reconciliation](docs/REMEDIATION_PROCESS.md)
- [x] Prepare remaining specialist design reviews (licensing, performance and testing)
- [x] Prepare [owner decision packet and reconciliation review](docs/reviews/2026-12-20-architecture-reconciliation.md)
- [x] Confirm PCI DSS and SOC 2 architectural design decisions
- [x] Approve open-source licensing review and treatments (PM-REV-013)
- [x] Approve performance, reliability and scalability review and treatments (PM-REV-014)
- [x] Approve testing architecture review and treatments (PM-REV-015)
- [x] Obtain owner approval of consolidated remediation plan and execution order (PM-37)
- [x] Complete RM-01 author-level static documentation remediation; [verification record](docs/reviews/2026-12-20-rm01-documentation-remediation.md)
- [ ] Independently review RM-01; complete rendering/accessibility and planned publication verification; retain TW-14 open
- [x] Record initial RM-08 control designs and verification intents ([PM-45](docs/CONTROL_IMPLEMENTATION_DESIGN.md), [PM-REV-018](docs/reviews/2026-12-20-rm08-control-design.md))
- [ ] Obtain authorized standards, reconcile individual controls and scope, assign named owners and complete pre-ADR mapping; RM-08 remains open
- [x] Establish [active blocker register PM-46](docs/REMEDIATION_BLOCKERS.md) and revisit gates
- [x] Reconcile PCI Requirement 1 source IDs and draft individual verification intents ([PM-40](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-1-source-reconciliation)); independent review and scope pending
- [x] Reconcile PCI Requirement 2 source IDs and draft individual verification intents ([PM-40](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-2-source-reconciliation)); independent review and scope pending
- [x] Reconcile PCI Requirement 3 IDs and draft verification intents ([PM-40](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-3-source-reconciliation)); detailed source conditions, scope and independent review pending
- [x] Reconcile PCI Requirement 4 IDs and draft verification intents ([PM-40](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-4-source-reconciliation)); detailed source conditions, scope and independent review pending
- [x] Reconcile PCI Requirement 5 IDs and draft verification intents ([PM-40](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-5-source-reconciliation)); detailed source conditions, scope and independent review pending
- [x] Reconcile PCI Requirement 6 IDs and draft verification intents ([PM-40](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-6-source-reconciliation)); 6.4.1 historical; detailed source conditions, scope and independent review pending
- [x] Reconcile PCI Requirement 7 IDs and draft verification intents ([PM-40](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-7-source-reconciliation)); formal scope and independent review pending
- [x] Reconcile PCI Requirement 8 IDs and draft verification intents ([PM-40](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-8-source-reconciliation)); 8.3.10 historical; formal scope and independent review pending
- [x] Reconcile PCI Requirement 9 IDs and draft verification intents ([PM-40](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-9-source-reconciliation)); physical responsibility, formal scope and independent review pending
- [x] Reconcile PCI Requirement 10 IDs and draft verification intents ([PM-40](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-10-source-reconciliation)); 10.7.1 historical; formal scope and independent review pending
- [x] Draft PCI Requirement 11 mappings and verification intents ([PM-40](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-11-source-reconciliation)); selected source excerpts checked; full reconciliation, formal scope and independent review pending
- [x] Draft PCI Requirement 12 mappings and verification intents ([PM-40](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md#requirement-12-source-reconciliation)); selected source excerpts checked; full reconciliation, scope and independent review pending
- [x] Draft PCI Appendix A1/A2 mappings and verification intents ([PM-40](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md#appendix-a1-and-a2-source-reconciliation)); scope and independent review pending
- [x] Draft PCI Appendix A3 mappings and initial B–G disposition ([PM-40](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md#appendix-a3-source-reconciliation)); designation and scope remain pending
- [x] Cross-check main PCI identifier set, all 280 detail/test IDs and control references; refine selected source conditions ([PM-40](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md#identifier-and-selected-source-reconciliation--2026-12-20))
- [ ] Complete authoritative PCI per-row source, testing procedures, locators, conditions and applicability reconciliation including remaining appendix details (BL-004/007/008); retain before affected ADRs/acceptance
- [x] Draft SOC 2 CC1–CC5 criterion mappings (17 of 61 provisional IDs; [PM-41](docs/SOC2_IMPLEMENTATION_MATRIX.md#cc15-control-environment-information-risk-monitoring-and-control-activities)); clean source and formal scope pending
- [x] Draft SOC 2 CC6–CC9 criterion mappings ([PM-41](docs/SOC2_IMPLEMENTATION_MATRIX.md#cc69-access-operations-change-and-risk-mitigation)); 33 common criteria draft-mapped
- [x] Draft SOC 2 availability, processing integrity, confidentiality and privacy mappings ([PM-41](docs/SOC2_IMPLEMENTATION_MATRIX.md#additional-trust-services-category-designs)); all 61 provisional criterion IDs mapped
- [ ] Obtain clean AICPA source and Description Criteria; complete SOC 2 authoritative source/index, engagement scope, guidance, commitments and applicability review (BL-005/007/008)
- [x] Draft ISO/IEC 27001 clauses 4–10 (30 leaf clauses; [PM-42](docs/ISO27001_IMPLEMENTATION_MATRIX.md#individual-isms-clause-designs)); full licensed text verification pending
- [x] Draft ISO Annex A organizational control designs (37 references; [PM-42](docs/ISO27001_IMPLEMENTATION_MATRIX.md#annex-a-organizational-control-designs)); formal source and SoA review pending
- [x] Draft ISO Annex A people and physical controls (22 references; [PM-42](docs/ISO27001_IMPLEMENTATION_MATRIX.md#annex-a-people-and-physical-control-designs)); formal source and SoA review pending
- [x] Draft ISO Annex A technological controls (34 references; [PM-42](docs/ISO27001_IMPLEMENTATION_MATRIX.md#annex-a-technological-control-designs)); all 93 Annex A and 30 leaf-clause designs drafted
- [x] Consolidate RM-08 author-level cross-framework structural checks and record all 19 open finding/evidence gaps ([review](docs/reviews/2026-12-20-rm08-control-design.md#cross-framework-consolidation--author-level-structural-review)); no acceptance implied
- [x] Complete initial decomposition of all 17 control families and perform [whole-tree author-level static audit](docs/reviews/2026-12-21-static-control-audit.md) (74 subcontrols, 388 narrower links; no operational acceptance)
- [ ] Resolve the explicit 206 unlinked rows and 1,168 parent-pair gaps through semantic narrower-control mapping; continue feasible PCI/SOC 2/ISO source, applicability, SoA and evidence planning (BL-004–008); retain named-owner and independent acceptance prerequisites
- [ ] Complete feasible RM-08 reconciliation; resolve or explicitly track external access dependencies before moving to the next package
- [ ] Execute remaining remediation packages in dependency-aware order without approving affected ADRs while mandatory gaps remain
- [x] Draft reconciliation of all 140 findings and 18 risks in [PM-37](docs/REMEDIATION_PLAN.md)
- [ ] Approve proposed treatments, assign actual accountable owners and individual verification criteria
- [ ] Complete [unified control register](docs/CONTROL_REGISTER.md), [PCI DSS](docs/PCI_DSS_IMPLEMENTATION_MATRIX.md), [SOC 2](docs/SOC2_IMPLEMENTATION_MATRIX.md) and [ISO 27001/SoA](docs/ISO27001_IMPLEMENTATION_MATRIX.md) authoritative mappings, scope, designs, owners and tests before affected ADR approval
- [ ] Evaluate technology against applicable controls; approve affected ADRs; finalize implementation tasks
- [ ] Resolve blocking design issues and reconcile contracts, ADRs and roadmap
- [ ] Independently re-review treatments and obtain final architecture acceptance before affected product implementation

## Phase 1 · Foundation and CI

- [ ] Qualify optional [OCI Always Free Solo profile](docs/OCI_SOLO_PROFILE.md), verify actual tenancy quotas, resource and cost safeguards, local fallback, and applicable pre-ADR controls

- [x] Approve platform engineering design PM-36
- [ ] Qualify minimum deployment, CI/CD bootstrap and operational readiness

- [x] Approve software engineering design PM-34
- [ ] Resolve and verify [software engineering standards](docs/SOFTWARE_ENGINEERING.md), including module boundaries, schema and contract design, dependency rules and reproducible builds

- [ ] Implement [license governance](docs/LICENSE_GOVERNANCE.md) checks and SBOM in CI/CD

- [x] Establish [consolidated findings register](docs/FINDINGS_REGISTER.md)
- [ ] Assign owners, milestones and verification evidence; resolve applicable blocking findings before acceptance

- [x] Approve ISO/IEC 27001 readiness architecture PM-29
- [x] Approve AI engineering qualification design PM-30
- [ ] Define and verify the initial backend/host evaluation and acceptance criteria in [PM-30](docs/AI_ENGINEERING.md)

- [ ] Establish [ISO/IEC 27001 ISMS scope and control plan](docs/ISO27001.md), assess all Annex A controls using authorized standard text, and approve applicable treatments and SoA before affected implementation

- [ ] Establish applicable PCI DSS, SOC 2 and ISO/IEC 27001 requirement-level control mappings, owners, verification criteria and evidence plans before affected implementation; maintain them throughout delivery. Record justified applicability exclusions.

- [x] Approve progressive delivery, basic-package-first scope, reuse-before-build and proactive scope challenge
- [ ] Define and validate the minimal governed service graph and basic package acceptance criteria

- [x] Approve Environment and Branch Governance by Design
- [ ] Implement [environment and branch governance](docs/ENVIRONMENT_BRANCH_GOVERNANCE.md); define configurable ref/data/target policies and verify protected promotion and environment isolation

- [x] Approve [PCI DSS architectural scope policy and control design](docs/PCI_DSS.md), including payment-data exclusion and CDE-connected engineering boundaries
- [ ] Determine actual CDE scope, reconcile authoritative PCI requirements and verify risk-based baseline controls before affected acceptance

- [x] Approve mandatory secret and sensitive-information protection across source control and CI/CD
- [ ] Implement and verify [secure CI/CD publication controls](docs/SECURE_CICD.md), including pre-push and managed-agent API writes

- [x] Approve privacy architecture PM-23
- [ ] Treat [privacy review findings](docs/reviews/2026-12-20-privacy-data-protection.md); establish ownership, processing and lifecycle contracts

- [x] Approve AI-Assisted Adversarial Threat Prevention by Design as an architectural principle
- [ ] Review [security threat model](docs/THREAT_MODEL.md), approve [risk register](docs/SECURITY_RISK_REGISTER.md) treatments and verify the [AI threat defense architecture](docs/AI_THREAT_DEFENSE.md) design; track applicable security blockers

The [principal architecture review](docs/reviews/2026-12-20-principal-architecture.md) records open design risks. The [proposed architecture contracts](docs/ARCHITECTURE_CONTRACTS.md) must receive independent review. Do not accept Phase 1 with unresolved blocking design decisions.

- [ ] Approve the minimum governed Solo service graph and measure its resource envelope
- [ ] Specify trust boundaries, tenant and membership contracts, managed host enforcement, runner isolation and protected action contracts
- [ ] Establish authoritative task/data ownership, cross-store recovery and compatibility contracts
- [ ] Complete initial data-flow and threat models; record phase-specific security acceptance criteria

- [ ] Validate architecture and individual ADRs through independent review
- [ ] Verify GitHub rendering, diagram syntax and documentation-site publishing
- [ ] Establish requirements traceability and evidence records
- [ ] Confirm technology versions, licensing and minimal Solo footprint
- [ ] reproducible toolchain
- [ ] test and CI scaffolding

### Completion gates

- [ ] Principal architecture review
- [ ] Senior AI engineering review
- [ ] Senior software engineering review
- [ ] Senior DevOps and platform engineering review
- [ ] Security engineering review
- [ ] Privacy and data protection review
- [ ] PCI DSS control review
- [ ] SOC 2 control review
- [ ] ISO/IEC 27001 control review
- [ ] Open-source licensing review
- [ ] Performance and reliability review
- [ ] Documentation accuracy review
- [ ] Automated test and regression validation
- [ ] Final engineering acceptance

Evidence: pending.

## Phase 2 · Knowledge platform and organizational schema

- [ ] Implement organization schema, scoped personal/team/project knowledge and row-level security (RLS)
- [ ] hybrid retrieval
- [ ] provenance
- [ ] backup restore
- [ ] membership tests

### Completion gates

- [ ] Principal architecture review
- [ ] Senior AI engineering review
- [ ] Senior software engineering review
- [ ] Senior DevOps and platform engineering review
- [ ] Security engineering review
- [ ] Privacy and data protection review
- [ ] PCI DSS control review
- [ ] SOC 2 control review
- [ ] ISO/IEC 27001 control review
- [ ] Open-source licensing review
- [ ] Performance and reliability review
- [ ] Documentation accuracy review
- [ ] Automated test and regression validation
- [ ] Final engineering acceptance

Evidence: pending.

## Phase 3 · Agent orchestration and model governance

- [ ] Qualify the basic package software and DevOps workflows, scoped tools, independent review and model lifecycle according to approved AI qualification criteria

- [ ] Local runner
- [ ] Implement gateway and runner model policy, approved defaults and denied fallback tests
- [ ] workflows
- [ ] CLI
- [ ] mock end-to-end

### Completion gates

- [ ] Principal architecture review
- [ ] Senior AI engineering review
- [ ] Senior software engineering review
- [ ] Senior DevOps and platform engineering review
- [ ] Security engineering review
- [ ] Privacy and data protection review
- [ ] PCI DSS control review
- [ ] SOC 2 control review
- [ ] ISO/IEC 27001 control review
- [ ] Open-source licensing review
- [ ] Performance and reliability review
- [ ] Documentation accuracy review
- [ ] Automated test and regression validation
- [ ] Final engineering acceptance

Evidence: pending.

## Phase 4 · Technical advisory council

- [ ] Authorized configurable models
- [ ] independent consultation
- [ ] approval

### Completion gates

- [ ] Principal architecture review
- [ ] Senior AI engineering review
- [ ] Senior software engineering review
- [ ] Senior DevOps and platform engineering review
- [ ] Security engineering review
- [ ] Privacy and data protection review
- [ ] PCI DSS control review
- [ ] SOC 2 control review
- [ ] ISO/IEC 27001 control review
- [ ] Open-source licensing review
- [ ] Performance and reliability review
- [ ] Documentation accuracy review
- [ ] Automated test and regression validation
- [ ] Final engineering acceptance

Evidence: pending.

## Phase 5 · Engineering assurance

- [ ] Regression harness
- [ ] protected actions
- [ ] evidence records

### Completion gates

- [ ] Principal architecture review
- [ ] Senior AI engineering review
- [ ] Senior software engineering review
- [ ] Senior DevOps and platform engineering review
- [ ] Security engineering review
- [ ] Privacy and data protection review
- [ ] PCI DSS control review
- [ ] SOC 2 control review
- [ ] ISO/IEC 27001 control review
- [ ] Open-source licensing review
- [ ] Performance and reliability review
- [ ] Documentation accuracy review
- [ ] Automated test and regression validation
- [ ] Final engineering acceptance

Evidence: pending.

## Phase 6 · Security and compliance hardening

- [ ] Reconcile ISO/IEC 27001 SoA, risk treatment, operating evidence, internal audit, management review and assessment readiness

- [ ] Validate applicable [SOC 2 readiness controls](docs/SOC2.md), control ownership and recurring evidence using shared control records; confirm scope and criteria before independent assessment

- [ ] Reconcile and validate applicable PCI DSS v4.0.1 subrequirement mappings, provider responsibilities, collected evidence and scoped assessment readiness

- [ ] Verify privacy controls, authorized processing, deletion/recovery reconciliation, rights workflows and applicable privacy obligations

- [ ] Verify AI threat prevention, detection, containment and recovery controls as approved; review residual risks

- [ ] Reconcile and validate framework-specific PCI DSS, SOC 2 and ISO/IEC 27001 control crosswalks and operational evidence
- [ ] threat tests
- [ ] recovery and incident exercises

### Completion gates

- [ ] Principal architecture review
- [ ] Senior AI engineering review
- [ ] Senior software engineering review
- [ ] Senior DevOps and platform engineering review
- [ ] Security engineering review
- [ ] Privacy and data protection review
- [ ] PCI DSS control review
- [ ] SOC 2 control review
- [ ] ISO/IEC 27001 control review
- [ ] Open-source licensing review
- [ ] Performance and reliability review
- [ ] Documentation accuracy review
- [ ] Automated test and regression validation
- [ ] Final engineering acceptance

Evidence: pending.

## Phase 7 · Observability and evaluation

- [ ] Telemetry
- [ ] model benchmarks
- [ ] budgets and cost attribution

### Completion gates

- [ ] Principal architecture review
- [ ] Senior AI engineering review
- [ ] Senior software engineering review
- [ ] Senior DevOps and platform engineering review
- [ ] Security engineering review
- [ ] Privacy and data protection review
- [ ] PCI DSS control review
- [ ] SOC 2 control review
- [ ] ISO/IEC 27001 control review
- [ ] Open-source licensing review
- [ ] Performance and reliability review
- [ ] Documentation accuracy review
- [ ] Automated test and regression validation
- [ ] Final engineering acceptance

Evidence: pending.

## Phase 8 · Dashboard and collaboration

- [ ] Evaluate frontend candidates against [design system](docs/UI_DESIGN_SYSTEM.md), accessibility and license requirements before selection

- [ ] Native UI
- [ ] communication
- [ ] plugin SDK
- [ ] Verify in-place Solo-to-Team-to-Enterprise growth, multi-team/project memberships and private knowledge preservation

### Completion gates

- [ ] Principal architecture review
- [ ] Senior AI engineering review
- [ ] Senior software engineering review
- [ ] Senior DevOps and platform engineering review
- [ ] Security engineering review
- [ ] Privacy and data protection review
- [ ] PCI DSS control review
- [ ] SOC 2 control review
- [ ] ISO/IEC 27001 control review
- [ ] Open-source licensing review
- [ ] Performance and reliability review
- [ ] Documentation accuracy review
- [ ] Automated test and regression validation
- [ ] Final engineering acceptance

Evidence: pending.

## Phase 9 · Public distribution

- [ ] Verified deployment targets
- [ ] signed releases
- [ ] examples
- [ ] Generate and visually validate individual and consolidated PDF architecture portfolio

### Completion gates

- [ ] Principal architecture review
- [ ] Senior AI engineering review
- [ ] Senior software engineering review
- [ ] Senior DevOps and platform engineering review
- [ ] Security engineering review
- [ ] Privacy and data protection review
- [ ] PCI DSS control review
- [ ] SOC 2 control review
- [ ] ISO/IEC 27001 control review
- [ ] Open-source licensing review
- [ ] Performance and reliability review
- [ ] Documentation accuracy review
- [ ] Automated test and regression validation
- [ ] Final engineering acceptance

Evidence: pending.
