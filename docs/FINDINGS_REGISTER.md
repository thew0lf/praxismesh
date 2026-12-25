# Consolidated Engineering Findings Register

| Document control | Value |
| --- | --- |
| Identifier | PM-31 |
| Revision | 0.25 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Active tracking register |

## Purpose

Track findings from every review in one authoritative disposition register. Source reviews preserve full findings, treatments and evidence. SR identifiers remain in the security risk register and are linked through SE findings, not counted twice. Scope review PM-REV-006 is an approved delivery decision, not a numbered defect list.

## Lifecycle

Open → design addressed/approved → implemented → independently verified → closed. Documentation-only corrections may be recorded as documentation addressed; closure requires appropriate verification and acceptance. Never close implementation findings merely because a design was approved. For each ID, assign an accountable owner, affected milestone, treatment, implementation revision, test/evidence reference, reviewer and disposition. Until recorded, owners and evidence are pending. Mandatory unresolved gaps block affected release acceptance. Never include sensitive client evidence or secrets in public records.

## Findings

| ID | Priority | Finding | Status | Source | Primary treatment |
| --- | --- | --- | --- | --- | --- |
| TW-01 | High | Several README passages implied operational agent, knowledge and policy functionality despite the design-only status. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) | [RM-01](REMEDIATION_PLAN.md#rm-01--documentation-and-evidence-integrity) |
| TW-02 | High | README principles omitted the most recent model governance, knowledge ownership and evolutionary scalability decisions. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) | [RM-01](REMEDIATION_PLAN.md#rm-01--documentation-and-evidence-integrity) |
| TW-03 | High | Compliance text could imply completed control mapping; scope and formal assurance distinctions needed more precision. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) | [RM-01](REMEDIATION_PLAN.md#rm-01--documentation-and-evidence-integrity) |
| TW-04 | Medium | Technical pages lacked the required identifiers, structured scope, revision history and consistent acceptance criteria. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) | [RM-01](REMEDIATION_PLAN.md#rm-01--documentation-and-evidence-integrity) |
| TW-05 | Medium | ADR index summarized decisions without individual context, options, consequences and validation. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) | [RM-01](REMEDIATION_PLAN.md#rm-01--documentation-and-evidence-integrity) |
| TW-06 | Medium | Multi-tenant membership, personal knowledge preservation and expansion needed clearer ownership and test scenarios. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) | [RM-01](REMEDIATION_PLAN.md#rm-01--documentation-and-evidence-integrity) |
| TW-07 | Medium | Model and technology names risked being interpreted as fixed or benchmarked selections. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) | [RM-01](REMEDIATION_PLAN.md#rm-01--documentation-and-evidence-integrity) |
| TW-08 | Medium | Architecture diagram omitted explicit model gateway and did not distinguish consultation from approval. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) | [RM-01](REMEDIATION_PLAN.md#rm-01--documentation-and-evidence-integrity) |
| TW-09 | Medium | Roadmap deliverables were terse and lacked an explicit requirements register. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) | [RM-01](REMEDIATION_PLAN.md#rm-01--documentation-and-evidence-integrity) |
| TW-10 | Medium | Solo minimality, cloud pricing assumptions and recovery targets needed qualification. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) | [RM-01](REMEDIATION_PLAN.md#rm-01--documentation-and-evidence-integrity) |
| TW-11 | Medium | E2EE, audit and knowledge indexing could conflict if interpreted as unrestricted access. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) | [RM-01](REMEDIATION_PLAN.md#rm-01--documentation-and-evidence-integrity) |
| TW-12 | Low | README navigation omitted Quick start; fragmented technical prose and unexplained acronyms reduced readability. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) | [RM-01](REMEDIATION_PLAN.md#rm-01--documentation-and-evidence-integrity) |
| TW-13 | Medium | Review status could be confused with independent phase acceptance. | Documentation addressed | [Source](reviews/2026-12-20-technical-writing.md) | [RM-01](REMEDIATION_PLAN.md#rm-01--documentation-and-evidence-integrity) |
| TW-14 | Medium | GitHub rendered presentation, external reference verification and full PDF document portfolio are not yet verified. | Open — treatment/verification | [Source](reviews/2026-12-20-technical-writing.md) | [RM-01](REMEDIATION_PLAN.md#rm-01--documentation-and-evidence-integrity) |
| PA-01 | High | The preferred Solo deployment has too many candidate services without a defined minimum service graph. A distributed stack could defeat simplicity and low-cost objectives. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) | [RM-02](REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability) |
| PA-02 | High | The design does not fully define authoritative tenant context, membership evaluation and database role isolation across pooled sessions, workers, search and integration paths. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) | [RM-03](REMEDIATION_PLAN.md#rm-03--identity-tenant-ownership-and-data-isolation) |
| PA-03 | High | Model governance cannot be presumed to cover a standalone coding host with its own credentials or direct provider access. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) | [RM-04](REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access) |
| PA-04 | High | Workflow retry, cancellation and approval are described, but the side-effect boundary and reconciliation contract are not sufficiently precise. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) | [RM-05](REMEDIATION_PLAN.md#rm-05--task-consistency-approvals-and-resource-controls) |
| PA-05 | High | Git, PostgreSQL, vector indexes, object storage and workflow history need a common consistency and recovery model. Independent backups alone do not establish recoverability of a complete project. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| PA-06 | High | A Git worktree separates changes but is not a security sandbox. Agent tool and network access require an independently enforced execution boundary. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) | [RM-04](REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access) |
| PA-07 | Medium | Simultaneous model calls may race against shared budget limits or outdated policies. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) | [RM-05](REMEDIATION_PLAN.md#rm-05--task-consistency-approvals-and-resource-controls) |
| PA-08 | Medium | Multi-cloud portability is a target, but a provider-independent interface and parity test plan are not yet defined in executable form. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) | [RM-02](REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability) |
| PA-09 | Medium | Mode expansion preserves data conceptually, but entitlement changes, ownership boundaries and schema upgrades lack a transactional migration plan. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) | [RM-03](REMEDIATION_PLAN.md#rm-03--identity-tenant-ownership-and-data-isolation) |
| PA-10 | Medium | Contracts for events, extensions, asynchronous delivery and version compatibility need explicit ownership. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) | [RM-05](REMEDIATION_PLAN.md#rm-05--task-consistency-approvals-and-resource-controls) |
| PA-11 | Medium | The proposed stack and model families have not been validated against specific versions, licenses, workloads or resource requirements. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) | [RM-02](REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability) |
| PA-12 | Medium | Compliance, privacy and security requirements are appropriate but the framework-specific crosswalk, threat model, data classification and operational evidence plan remain incomplete. | Open — treatment/verification | [Source](reviews/2026-12-20-principal-architecture.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| SE-01 | Critical | Verified tenant identity, isolation and grants | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) | [RM-03](REMEDIATION_PLAN.md#rm-03--identity-tenant-ownership-and-data-isolation) |
| SE-02 | Critical | Independent authorization, injection defense and runner isolation | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) | [RM-04](REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access) |
| SE-03 | Critical | Governed model access and secret protection | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) | [RM-04](REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access) |
| SE-04 | Critical | Action-bound approval and side-effect reconciliation | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) | [RM-05](REMEDIATION_PLAN.md#rm-05--task-consistency-approvals-and-resource-controls) |
| SE-05 | Critical | Supply-chain trust and secure release process | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| SE-06 | High | Knowledge integrity, integration authorization and private communication | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| SE-07 | High | Resource limits, audit protection and safe policy failure | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| SE-08 | High | Consistent secure recovery | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| SE-09 | High | AI-assisted external attack prevention and resilient detection | Open — treatment/verification | [Source](reviews/2026-12-20-security-engineering.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| DP-01 | High | Ownership ambiguity | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) | [RM-03](REMEDIATION_PLAN.md#rm-03--identity-tenant-ownership-and-data-isolation) |
| DP-02 | High | Overcollection | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| DP-03 | High | Unauthorized external processing | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| DP-04 | High | Residency and transfers | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| DP-05 | High | Incomplete deletion | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| DP-06 | High | Retention conflicts | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| DP-07 | High | Private conversation exposure | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| DP-08 | High | Vendor accountability | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| DP-09 | High | Inferred data and derived artifacts | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| DP-10 | Medium | Rights and transparency | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| DP-11 | Medium | Monitoring and evidence | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| DP-12 | Medium | Unexpected reuse | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| DP-13 | Medium | Privacy incident response | Open — treatment/verification | [Source](reviews/2026-12-20-privacy-data-protection.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| PCI-01 | High | CDE influence despite no payment-data storage | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| PCI-02 | High | Accidental payment-account-data ingestion | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| PCI-03 | High | External model and plugin disclosure | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) | [RM-04](REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access) |
| PCI-04 | High | Shared runner and control-plane scope | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) | [RM-04](REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access) |
| PCI-05 | High | Privileged agent and human actions | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) | [RM-04](REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access) |
| PCI-06 | High | Repository disclosure and release integrity | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| PCI-07 | High | Third-party responsibility | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| PCI-08 | Medium | Audit evidence coverage | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| PCI-09 | Medium | Operational security tests | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| PCI-10 | Medium | Physical hosting responsibilities | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| PCI-11 | Medium | Scope and assessment lifecycle | Open — treatment/verification | [Source](reviews/2026-12-20-pci-dss.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| PCI-12 | High | Development and production-grade refs and environments need configurable governance with approved test data and independently enforced deployment controls. | Design approved — verification open | [Source](reviews/2026-12-20-pci-dss.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| SOC-01 | High | System boundary and responsibility | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| SOC-02 | High | Control ownership and cadence | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| SOC-03 | High | Evidence completeness and operating effectiveness | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| SOC-04 | High | Access and AI authorization | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) | [RM-04](REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access) |
| SOC-05 | High | Change and release control | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| SOC-06 | High | Third-party dependencies | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| SOC-07 | High | Security monitoring and response | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| SOC-08 | Medium | Availability and processing commitments | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| SOC-09 | Medium | Confidentiality and privacy evidence | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| SOC-10 | Medium | Framework evolution and assessment planning | Open — treatment/verification | [Source](reviews/2026-12-20-soc2.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| ISO-01 | High | ISMS boundary | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| ISO-02 | High | Leadership and ownership | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| ISO-03 | High | Risk treatment and SoA | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| ISO-04 | High | Secure engineering | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| ISO-05 | High | Operational readiness | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| ISO-06 | High | Control accountability | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| ISO-07 | Medium | People and physical controls | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| ISO-08 | Medium | Internal audit and management review | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| ISO-09 | Medium | Document and evidence lifecycle | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| ISO-10 | Medium | Continuous improvement | Open — treatment/verification | [Source](reviews/2026-12-20-iso27001.md) | [RM-08](REMEDIATION_PLAN.md#rm-08--unified-compliance-accountability-and-control-evidence) |
| AI-01 | High | Unproven model suitability | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) | [RM-10](REMEDIATION_PLAN.md#rm-10--ai-qualification-and-independent-engineering-review) |
| AI-02 | High | Tool and host capability differences | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) | [RM-04](REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access) |
| AI-03 | High | Context trust and scope | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) | [RM-04](REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access) |
| AI-04 | High | Unsafe output and incorrect actions | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) | [RM-04](REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access) |
| AI-05 | High | Correlated review failures | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) | [RM-10](REMEDIATION_PLAN.md#rm-10--ai-qualification-and-independent-engineering-review) |
| AI-06 | High | Unbounded agent loops and cost | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) | [RM-05](REMEDIATION_PLAN.md#rm-05--task-consistency-approvals-and-resource-controls) |
| AI-07 | High | Model/prompt/tool drift | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) | [RM-10](REMEDIATION_PLAN.md#rm-10--ai-qualification-and-independent-engineering-review) |
| AI-08 | Medium | Non-deterministic evaluation | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) | [RM-10](REMEDIATION_PLAN.md#rm-10--ai-qualification-and-independent-engineering-review) |
| AI-09 | Medium | Knowledge capture quality | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| AI-10 | Medium | Excessive first-package complexity | Design approved — verification open | [Source](reviews/2026-12-20-senior-ai-engineering.md) | [RM-02](REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability) |
| AI-11 | Medium | Model operational compatibility | Open — treatment/verification | [Source](reviews/2026-12-20-senior-ai-engineering.md) | [RM-10](REMEDIATION_PLAN.md#rm-10--ai-qualification-and-independent-engineering-review) |
| UI-01 | Medium | Candidate/preference ambiguity and incomplete design-system acceptance | Design addressed — verification open | [Directive review](reviews/2026-12-20-ui-licensing-directive.md) | [RM-12](REMEDIATION_PLAN.md#rm-12--accessible-ui-and-design-system-boundary) |
| LIC-01 | High | License policy, asset obligations and enforcement needed | Design addressed — verification open | [Directive review](reviews/2026-12-20-ui-licensing-directive.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| SW-01 | High | Unresolved software module and dependency boundaries | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) | [RM-02](REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability) |
| SW-02 | High | Task lifecycle and transaction invariants | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) | [RM-05](REMEDIATION_PLAN.md#rm-05--task-consistency-approvals-and-resource-controls) |
| SW-03 | High | Data schema and upgrade safety | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) | [RM-03](REMEDIATION_PLAN.md#rm-03--identity-tenant-ownership-and-data-isolation) |
| SW-04 | High | Authorization consistency across interfaces | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) | [RM-03](REMEDIATION_PLAN.md#rm-03--identity-tenant-ownership-and-data-isolation) |
| SW-05 | High | API, plugin and configuration contracts | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) | [RM-05](REMEDIATION_PLAN.md#rm-05--task-consistency-approvals-and-resource-controls) |
| SW-06 | High | Failure handling and observable correctness | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) | [RM-05](REMEDIATION_PLAN.md#rm-05--task-consistency-approvals-and-resource-controls) |
| SW-07 | High | Reproducible dependency and test gates | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| SW-08 | Medium | Maintainability and unnecessary abstraction | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) | [RM-02](REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability) |
| SW-09 | Medium | Test fixture and regression discipline | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) | [RM-11](REMEDIATION_PLAN.md#rm-11--testing-maintenance-and-engineering-acceptance) |
| SW-10 | Medium | Operational compatibility and supportability | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) | [RM-11](REMEDIATION_PLAN.md#rm-11--testing-maintenance-and-engineering-acceptance) |
| SW-11 | Medium | Code review and traceability consistency | Open — treatment/verification | [Source](reviews/2026-12-20-senior-software-engineering.md) | [RM-11](REMEDIATION_PLAN.md#rm-11--testing-maintenance-and-engineering-acceptance) |
| DO-01 | High | Unqualified minimal deployment and operational footprint | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) | [RM-02](REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability) |
| DO-02 | High | Infrastructure state and identity protection | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| DO-03 | High | Bootstrap and repository pipeline enforcement | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| DO-04 | High | Build provenance and immutable promotion | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| DO-05 | High | Runner lifecycle and isolation | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) | [RM-04](REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access) |
| DO-06 | High | Consistent disaster recovery | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| DO-07 | High | Operational security and incident readiness | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| DO-08 | Medium | Upgrade and rollback safety | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| DO-09 | Medium | Provider portability without premature parity | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) | [RM-02](REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability) |
| DO-10 | Medium | Observability and cost overhead | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| DO-11 | Medium | Capacity and availability assumptions | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) | [RM-02](REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability) |
| DO-12 | Medium | Operational documentation and ownership | Open — treatment/verification | [Source](reviews/2026-12-20-senior-devops-platform-engineering.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| LIC-02 | High | Exact release and distribution inventory | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| LIC-03 | High | Reciprocal-license integration boundaries | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| LIC-04 | High | Mixed-license edition boundaries | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| LIC-05 | High | Model and runtime license independence | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| LIC-06 | High | Automated license enforcement | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| LIC-07 | Medium | Copied source and bundled asset provenance | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| LIC-08 | Medium | License changes and exception lifecycle | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| LIC-09 | Medium | Integration and packaging obligations | Open — treatment/verification | [Source](reviews/2026-12-20-open-source-licensing.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| PR-01 | High | Unmeasured minimum resource envelope | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) | [RM-02](REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability) |
| PR-02 | High | Concurrent task resource exhaustion | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) | [RM-05](REMEDIATION_PLAN.md#rm-05--task-consistency-approvals-and-resource-controls) |
| PR-03 | High | Retrieval and database scaling | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) | [RM-06](REMEDIATION_PLAN.md#rm-06--knowledge-integrity-privacy-and-data-lifecycle) |
| PR-04 | High | Failure recovery and state continuity | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| PR-05 | High | Unspecified service-level acceptance | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) | [RM-02](REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability) |
| PR-06 | Medium | Observability overhead and cardinality | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) | [RM-09](REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| PR-07 | Medium | Scale-out and provider claims | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) | [RM-02](REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability) |
| PR-08 | Medium | Cost and model throughput variability | Open — treatment/verification | [Source](reviews/2026-12-20-performance-reliability-scalability.md) | [RM-10](REMEDIATION_PLAN.md#rm-10--ai-qualification-and-independent-engineering-review) |
| TA-01 | High | Requirement-to-test and finding traceability | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) | [RM-11](REMEDIATION_PLAN.md#rm-11--testing-maintenance-and-engineering-acceptance) |
| TA-02 | High | Real boundary verification | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) | [RM-04](REMEDIATION_PLAN.md#rm-04--governed-ai-execution-tool-and-model-access) |
| TA-03 | High | Release and supply-chain gate verification | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) | [RM-07](REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| TA-04 | High | State, migration and recovery verification | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) | [RM-05](REMEDIATION_PLAN.md#rm-05--task-consistency-approvals-and-resource-controls) |
| TA-05 | High | AI and privacy evaluation validity | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) | [RM-10](REMEDIATION_PLAN.md#rm-10--ai-qualification-and-independent-engineering-review) |
| TA-06 | Medium | Fixture ownership and repeatability | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) | [RM-11](REMEDIATION_PLAN.md#rm-11--testing-maintenance-and-engineering-acceptance) |
| TA-07 | Medium | Test tiers and flaky-test governance | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) | [RM-11](REMEDIATION_PLAN.md#rm-11--testing-maintenance-and-engineering-acceptance) |
| TA-08 | Medium | Independent review and regression evidence | Open — treatment/verification | [Source](reviews/2026-12-20-testing-architecture.md) | [RM-11](REMEDIATION_PLAN.md#rm-11--testing-maintenance-and-engineering-acceptance) |

## Remediation and reconciliation

All 140 findings have a primary treatment package in [PM-37](REMEDIATION_PLAN.md). RM-01 author-level static remediation is recorded in [PM-REV-017](reviews/2026-12-20-rm01-documentation-remediation.md); no finding disposition was changed. Proposed roles, phase targets and common verification are documented there; actual accountable owners and individual evidence remain pending. Original dispositions are unchanged.

Apply [PM-35](REMEDIATION_PROCESS.md) after the specialist design reviews. Reconcile every finding and linked risk to common treatment packages, owners, milestones and individual verification criteria. Resolve design blockers before implementation; preserve all original IDs and evidence obligations.

## RM-08 treatment evidence

[PM-REV-018](reviews/2026-12-20-rm08-control-design.md) traces all 19 RM-08 findings and SR-13 to initial control designs and verification intents in [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md). No individual disposition changes; normative mapping, scope, named owners and independent evidence remain outstanding.

## RM-02 treatment evidence

[PM-REV-021](reviews/2026-12-25-rm02-design-package.md) records a design treatment and closing-evidence plan for all twelve RM-02 findings, with [ADR 0012](adr/0012-minimal-single-host-topology.md) and [ADR 0013](adr/0013-deployment-portability-contract.md). The owner approved the design on 2026-12-25 (comment 8077708560); independent review is pending. No disposition changes; AI-10 keeps its existing status and the other eleven remain open.

## RM-03 treatment evidence

[PM-REV-022](reviews/2026-12-25-rm03-design-package.md) records a proposed, unreviewed design treatment and closing-evidence plan for all six RM-03 findings and SR-01, SR-02, with proposed [ADR 0014](adr/0014-identity-scope-ownership-isolation.md). No disposition changes; all six remain open. Entry added on 2026-12-25 with the RM-04 entry, because the RM-03 package did not add one.

## RM-04 treatment evidence

[PM-REV-023](reviews/2026-12-25-rm04-design-package.md) records a proposed, unreviewed design treatment and closing-evidence plan for all thirteen RM-04 findings and SR-03, SR-04, SR-05, SR-07, SR-15, with proposed [ADR 0015](adr/0015-governed-agent-execution-tool-model-access.md). No disposition changes; all thirteen remain open.

## RM-05 treatment evidence

[PM-REV-024](reviews/2026-12-25-rm05-design-package.md) records a proposed, unreviewed design treatment and closing-evidence plan for all ten RM-05 findings and SR-06, SR-10, SR-12, with proposed [ADR 0016](adr/0016-task-state-approval-effect-reconciliation.md). No disposition changes; all ten remain open. 2026-12-25, appended: PM-REV-024 revision 0.2 and ADR 0016 revision 0.2 apply, at author level and unreviewed, the four design corrections requested in bounded review comment 8069388467 (approval channel limited to synthetic qualification with challenge-bound confirmation, no direct runtime writes, separate retry authorization with fencing and provenance, unknown reservations kept charged with an exact canonical encoding and response compatibility rule). They are design corrections, not implementation acceptance; all ten findings and SR-06, SR-10, SR-12 remain open.

## RM-06 treatment evidence

[PM-REV-025](reviews/2026-12-25-rm06-design-package.md) records a proposed, unreviewed design treatment and closing-evidence plan for all sixteen RM-06 findings and SR-09, SR-11, with proposed [ADR 0017](adr/0017-knowledge-integrity-data-lifecycle.md). No disposition changes; all sixteen remain open.

## RM-07 treatment evidence

[PM-REV-026](reviews/2026-12-25-rm07-design-package.md) records a proposed, unreviewed design treatment and closing-evidence plan for all nineteen RM-07 findings and SR-08, with proposed [ADR 0018](adr/0018-secure-delivery-supply-chain.md). No disposition changes: PCI-12 keeps Design approved — verification open, LIC-01 keeps Design addressed — verification open, and the other seventeen remain open. BL-009 remains open.

## RM-09 treatment evidence

[PM-REV-027](reviews/2026-12-25-rm09-design-package.md) records a proposed, unreviewed design treatment and closing-evidence plan for all sixteen RM-09 findings and SR-14, SR-16, SR-17, SR-18, with proposed [ADR 0019](adr/0019-operational-security-backup-recovery.md). No disposition changes; all sixteen remain open.

## RM-10 treatment evidence

[PM-REV-028](reviews/2026-12-25-rm10-design-package.md) records a proposed, unreviewed design treatment and closing-evidence plan for all seven RM-10 findings (AI-01, AI-05, AI-07, AI-08, AI-11, PR-08, TA-05), with proposed [ADR 0020](adr/0020-ai-qualification-independent-review.md). No disposition changes; all seven remain open.

## RM-11 treatment evidence

[PM-REV-029](reviews/2026-12-25-rm11-design-package.md) records a proposed, unreviewed design treatment and closing-evidence plan for all seven RM-11 findings (SW-09, SW-10, SW-11, TA-01, TA-06, TA-07, TA-08), with proposed [ADR 0021](adr/0021-test-traceability-tiers-engineering-acceptance.md). No disposition changes; all seven remain open.

## RM-12 treatment evidence

[PM-REV-030](reviews/2026-12-25-rm12-design-package.md) records a proposed, unreviewed design treatment and closing-evidence plan for UI-01, with proposed [ADR 0022](adr/0022-terminal-interaction-contract-ui-gate.md). No disposition change; UI-01 remains open with status "Design addressed — verification open".

## Model role and enterprise provider additions

[PM-REV-031](reviews/2026-12-25-model-roles-bedrock-design-package.md) records proposed, unreviewed design additions requested in comment 8074962682, with [ADR 0023](adr/0023-model-roles-single-catalogue.md) and [ADR 0024](adr/0024-optional-enterprise-model-provider-bedrock.md). They relate to AI-01, AI-07, AI-11, PA-03, PA-08, SE-03, PCI-03, DP-03, DP-08 and PR-08, and to SR-05 and SR-07. No finding is added, re-assigned or closed, and no disposition changes.

Revision 0.2 of all three records applies the corrections in bounded review comment 8075244674 (withdrawal, retention and destinations, evidence stages). The review accepted no design; the corrections are unreviewed and all dispositions stay unchanged. The review role correction also touches AI-05, which stays open.

Revision 0.3 of ADR 0024 and PM-REV-031 adds the preventive retention guardrail and related limits requested in bounded review comment 8076363592. It relates to DP-03, DP-08, PCI-03 and SR-07. The additions are unreviewed and all dispositions stay unchanged.

## Known unfixed points in finished work

[PM-REV-032](reviews/2026-12-25-known-unfixed-points.md) lists, for comment 8077230620, five documentation points fixed at author level and eight not fixed, each with its reason. They are not numbered findings. All 140 findings keep their dispositions, and the [review and fix rule](REMEDIATION_PROCESS.md#review-and-fix-rule) closes none of them.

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
| 0.7 | 2026-12-20 | Mapped all 140 findings to 12 proposed shared treatments |
| 0.8 | 2026-12-20 | Linked RM-01 author-level evidence without changing dispositions |
| 0.9 | 2026-12-20 | Recorded full static documentation verification; dispositions unchanged |
| 0.10 | 2026-12-20 | Linked RM-08 control design evidence without closing findings |
| 0.11 | 2026-12-25 | Linked proposed RM-02 design package without changing dispositions |
| 0.12 | 2026-12-25 | Linked proposed RM-03 and RM-04 design packages without changing dispositions |
| 0.13 | 2026-12-25 | Linked proposed RM-05 design package without changing dispositions |
| 0.14 | 2026-12-25 | Linked proposed RM-06 design package without changing dispositions |
| 0.15 | 2026-12-25 | Recorded the proposed RM-05 design corrections from review comment 8069388467 without changing dispositions |
| 0.16 | 2026-12-25 | Linked proposed RM-07 design package without changing dispositions |
| 0.17 | 2026-12-25 | Linked proposed RM-09 design package without changing dispositions |
| 0.18 | 2026-12-25 | Linked proposed RM-10 design package without changing dispositions |
| 0.19 | 2026-12-25 | Linked proposed RM-11 design package without changing dispositions |
| 0.20 | 2026-12-25 | Linked proposed RM-12 design package without changing dispositions |
| 0.21 | 2026-12-25 | Linked the proposed model role and enterprise provider designs without changing dispositions |
| 0.22 | 2026-12-25 | Recorded the proposed corrections from review comment 8075244674 without changing dispositions |
| 0.23 | 2026-12-25 | Recorded the proposed additions from review comment 8076363592 without changing dispositions |
| 0.24 | 2026-12-25 | Linked the list of known unfixed points for comment 8077230620 without changing dispositions |
| 0.25 | 2026-12-25 | Recorded the owner approval of the RM-02 design (comment 8077708560) without changing dispositions |
