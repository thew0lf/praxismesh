# Consolidated Engineering Findings Register

| Document control | Value |
| --- | --- |
| Identifier | PM-31 |
| Revision | 0.6 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Active tracking register |

## Purpose

Track findings from every review in one authoritative disposition register. Source reviews preserve full findings, treatments and evidence. SR identifiers remain in the security risk register and are linked through SE findings, not counted twice. Scope review PM-REV-006 is an approved delivery decision, not a numbered defect list.

## Lifecycle

Open → design addressed/approved → implemented → independently verified → closed. Documentation-only corrections may be recorded as documentation addressed; closure requires appropriate verification and acceptance. Never close implementation findings merely because a design was approved. For each ID, assign an accountable owner, affected milestone, treatment, implementation revision, test/evidence reference, reviewer and disposition. Until recorded, owners and evidence are pending. Mandatory unresolved gaps block affected release acceptance. Never include sensitive client evidence or secrets in public records.

## Findings

| ID | Priority | Finding | Status | Source |
| --- | --- | --- | --- | --- |
| TW-01 | High | Several README passages implied operational agent, knowledge and policy functionality despite the design-only status. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) |
| TW-02 | High | README principles omitted the most recent model governance, knowledge ownership and evolutionary scalability decisions. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) |
| TW-03 | High | Compliance text could imply completed control mapping; scope and formal assurance distinctions needed more precision. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) |
| TW-04 | Medium | Technical pages lacked the required identifiers, structured scope, revision history and consistent acceptance criteria. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) |
| TW-05 | Medium | ADR index summarized decisions without individual context, options, consequences and validation. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) |
| TW-06 | Medium | Multi-tenant membership, personal knowledge preservation and expansion needed clearer ownership and test scenarios. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) |
| TW-07 | Medium | Model and technology names risked being interpreted as fixed or benchmarked selections. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) |
| TW-08 | Medium | Architecture diagram omitted explicit model gateway and did not distinguish consultation from approval. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) |
| TW-09 | Medium | Roadmap deliverables were terse and lacked an explicit requirements register. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) |
| TW-10 | Medium | Solo minimality, cloud pricing assumptions and recovery targets needed qualification. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) |
| TW-11 | Medium | E2EE, audit and knowledge indexing could conflict if interpreted as unrestricted access. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) |
| TW-12 | Low | README navigation omitted Quick start; fragmented technical prose and unexplained acronyms reduced readability. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) |
| TW-13 | Medium | Review status could be confused with independent phase acceptance. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) |
| TW-14 | Medium | GitHub rendered presentation, external reference verification and full PDF document portfolio are not yet verified. | Open — treatment/verification | [Source](reviews/2026-12-20-technical-writing.md) |
| PA-01 | High | The preferred Solo deployment has too many candidate services without a defined minimum service graph. A distributed stack could defeat simplicity and low-cost objectives. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) |
| PA-02 | High | The design does not fully define authoritative tenant context, membership evaluation and database role isolation across pooled sessions, workers, search and integration paths. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) |
| PA-03 | High | Model governance cannot be presumed to cover a standalone coding host with its own credentials or direct provider access. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) |
| PA-04 | High | Workflow retry, cancellation and approval are described, but the side-effect boundary and reconciliation contract are not sufficiently precise. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) |
| PA-05 | High | Git, PostgreSQL, vector indexes, object storage and workflow history need a common consistency and recovery model. Independent backups alone do not establish recoverability of a complete project. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) |
| PA-06 | High | A Git worktree separates changes but is not a security sandbox. Agent tool and network access require an independently enforced execution boundary. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) |
| PA-07 | Medium | Simultaneous model calls may race against shared budget limits or outdated policies. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) |
| PA-08 | Medium | Multi-cloud portability is a target, but a provider-independent interface and parity test plan are not yet defined in executable form. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) |
| PA-09 | Medium | Mode expansion preserves data conceptually, but entitlement changes, ownership boundaries and schema upgrades lack a transactional migration plan. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) |
| PA-10 | Medium | Contracts for events, extensions, asynchronous delivery and version compatibility need explicit ownership. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) |
| PA-11 | Medium | The proposed stack and model families have not been validated against specific versions, licenses, workloads or resource requirements. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) |
| PA-12 | Medium | Compliance, privacy and security requirements are appropriate but the framework-specific crosswalk, threat model, data classification and operational evidence plan remain incomplete. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) |
| SE-01 | Critical | Verified tenant identity, isolation and grants | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) |
| SE-02 | Critical | Independent authorization, injection defense and runner isolation | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) |
| SE-03 | Critical | Governed model access and secret protection | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) |
| SE-04 | Critical | Action-bound approval and side-effect reconciliation | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) |
| SE-05 | Critical | Supply-chain trust and secure release process | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) |
| SE-06 | High | Knowledge integrity, integration authorization and private communication | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) |
| SE-07 | High | Resource limits, audit protection and safe policy failure | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) |
| SE-08 | High | Consistent secure recovery | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) |
| SE-09 | High | AI-assisted external attack prevention and resilient detection | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) |
| DP-01 | High | Ownership ambiguity | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) |
| DP-02 | High | Overcollection | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) |
| DP-03 | High | Unauthorized external processing | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) |
| DP-04 | High | Residency and transfers | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) |
| DP-05 | High | Incomplete deletion | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) |
| DP-06 | High | Retention conflicts | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) |
| DP-07 | High | Private conversation exposure | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) |
| DP-08 | High | Vendor accountability | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) |
| DP-09 | High | Inferred data and derived artifacts | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) |
| DP-10 | Medium | Rights and transparency | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) |
| DP-11 | Medium | Monitoring and evidence | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) |
| DP-12 | Medium | Unexpected reuse | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) |
| DP-13 | Medium | Privacy incident response | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) |
| PCI-01 | High | CDE influence despite no payment-data storage | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) |
| PCI-02 | High | Accidental payment-account-data ingestion | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) |
| PCI-03 | High | External model and plugin disclosure | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) |
| PCI-04 | High | Shared runner and control-plane scope | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) |
| PCI-05 | High | Privileged agent and human actions | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) |
| PCI-06 | High | Repository disclosure and release integrity | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) |
| PCI-07 | High | Third-party responsibility | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) |
| PCI-08 | Medium | Audit evidence coverage | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) |
| PCI-09 | Medium | Operational security tests | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) |
| PCI-10 | Medium | Physical hosting responsibilities | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) |
| PCI-11 | Medium | Scope and assessment lifecycle | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) |
| PCI-12 | High | Development and production-grade refs and environments need configurable governance with approved test data and independently enforced deployment controls. | Design approved — verification open | [Source](reviews/2026-12-20-pci-dss.md) |
| SOC-01 | High | System boundary and responsibility | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) |
| SOC-02 | High | Control ownership and cadence | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) |
| SOC-03 | High | Evidence completeness and operating effectiveness | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) |
| SOC-04 | High | Access and AI authorization | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) |
| SOC-05 | High | Change and release control | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) |
| SOC-06 | High | Third-party dependencies | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) |
| SOC-07 | High | Security monitoring and response | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) |
| SOC-08 | Medium | Availability and processing commitments | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) |
| SOC-09 | Medium | Confidentiality and privacy evidence | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) |
| SOC-10 | Medium | Framework evolution and assessment planning | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) |
| ISO-01 | High | ISMS boundary | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) |
| ISO-02 | High | Leadership and ownership | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) |
| ISO-03 | High | Risk treatment and SoA | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) |
| ISO-04 | High | Secure engineering | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) |
| ISO-05 | High | Operational readiness | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) |
| ISO-06 | High | Control accountability | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) |
| ISO-07 | Medium | People and physical controls | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) |
| ISO-08 | Medium | Internal audit and management review | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) |
| ISO-09 | Medium | Document and evidence lifecycle | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) |
| ISO-10 | Medium | Continuous improvement | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) |
| AI-01 | High | Unproven model suitability | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) |
| AI-02 | High | Tool and host capability differences | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) |
| AI-03 | High | Context trust and scope | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) |
| AI-04 | High | Unsafe output and incorrect actions | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) |
| AI-05 | High | Correlated review failures | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) |
| AI-06 | High | Unbounded agent loops and cost | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) |
| AI-07 | High | Model/prompt/tool drift | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) |
| AI-08 | Medium | Non-deterministic evaluation | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) |
| AI-09 | Medium | Knowledge capture quality | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) |
| AI-10 | Medium | Excessive first-package complexity | Design approved — verification open | [Source](reviews/2026-12-20-senior-ai-engineering.md) |
| AI-11 | Medium | Model operational compatibility | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) |
| UI-01 | Medium | Candidate/preference ambiguity and incomplete design-system acceptance | Design addressed — verification open | [Directive review](reviews/2026-12-20-ui-licensing-directive.md) |
| LIC-01 | High | License policy, asset obligations and enforcement needed | Design addressed — verification open | [Directive review](reviews/2026-12-20-ui-licensing-directive.md) |
| SW-01 | High | Unresolved software module and dependency boundaries | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) |
| SW-02 | High | Task lifecycle and transaction invariants | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) |
| SW-03 | High | Data schema and upgrade safety | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) |
| SW-04 | High | Authorization consistency across interfaces | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) |
| SW-05 | High | API, plugin and configuration contracts | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) |
| SW-06 | High | Failure handling and observable correctness | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) |
| SW-07 | High | Reproducible dependency and test gates | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) |
| SW-08 | Medium | Maintainability and unnecessary abstraction | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) |
| SW-09 | Medium | Test fixture and regression discipline | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) |
| SW-10 | Medium | Operational compatibility and supportability | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) |
| SW-11 | Medium | Code review and traceability consistency | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) |
| DO-01 | High | Unqualified minimal deployment and operational footprint | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) |
| DO-02 | High | Infrastructure state and identity protection | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) |
| DO-03 | High | Bootstrap and repository pipeline enforcement | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) |
| DO-04 | High | Build provenance and immutable promotion | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) |
| DO-05 | High | Runner lifecycle and isolation | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) |
| DO-06 | High | Consistent disaster recovery | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) |
| DO-07 | High | Operational security and incident readiness | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) |
| DO-08 | Medium | Upgrade and rollback safety | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) |
| DO-09 | Medium | Provider portability without premature parity | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) |
| DO-10 | Medium | Observability and cost overhead | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) |
| DO-11 | Medium | Capacity and availability assumptions | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) |
| DO-12 | Medium | Operational documentation and ownership | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) |
| LIC-02 | High | Exact release and distribution inventory | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) |
| LIC-03 | High | Reciprocal-license integration boundaries | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) |
| LIC-04 | High | Mixed-license edition boundaries | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) |
| LIC-05 | High | Model and runtime license independence | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) |
| LIC-06 | High | Automated license enforcement | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) |
| LIC-07 | Medium | Copied source and bundled asset provenance | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) |
| LIC-08 | Medium | License changes and exception lifecycle | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) |
| LIC-09 | Medium | Integration and packaging obligations | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) |
| PR-01 | High | Unmeasured minimum resource envelope | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) |
| PR-02 | High | Concurrent task resource exhaustion | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) |
| PR-03 | High | Retrieval and database scaling | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) |
| PR-04 | High | Failure recovery and state continuity | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) |
| PR-05 | High | Unspecified service-level acceptance | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) |
| PR-06 | Medium | Observability overhead and cardinality | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) |
| PR-07 | Medium | Scale-out and provider claims | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) |
| PR-08 | Medium | Cost and model throughput variability | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) |
| TA-01 | High | Requirement-to-test and finding traceability | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) |
| TA-02 | High | Real boundary verification | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) |
| TA-03 | High | Release and supply-chain gate verification | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) |
| TA-04 | High | State, migration and recovery verification | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) |
| TA-05 | High | AI and privacy evaluation validity | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) |
| TA-06 | Medium | Fixture ownership and repeatability | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) |
| TA-07 | Medium | Test tiers and flaky-test governance | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) |
| TA-08 | Medium | Independent review and regression evidence | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) |

## Remediation and reconciliation

Apply [PM-35](REMEDIATION_PROCESS.md) after the specialist design reviews. Reconcile every finding and linked risk to common treatment packages, owners, milestones and individual verification criteria. Resolve design blockers before implementation; preserve all original IDs and evidence obligations.

## Follow-up

- Assign accountable owners and affected milestones before implementation.
- Link treatments and verification evidence to each ID; reuse evidence for overlapping findings without automatically closing them.
- Update this register with every review and phase acceptance.
- Verify documentation-only corrections separately from operational controls.

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Consolidated 91 existing numbered review findings |
| 0.2 | 2026-12-20 | Added UI and licensing findings; 93 total |
| 0.3 | 2026-12-20 | Added SW-01–SW-11; 104 total |
| 0.4 | 2026-12-20 | Linked approved remediation and reconciliation process |
| 0.5 | 2026-12-20 | Added DO-01–DO-12; 116 total |
| 0.6 | 2026-12-20 | Added 24 licensing, performance and testing findings; 140 total |
