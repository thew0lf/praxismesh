# Architecture Decision Records

These records document previously approved architectural direction. Implementation, technology verification and independent acceptance remain pending. Superseding decisions must reference the affected record and require approval.

| ADR | Decision |
| --- | --- |
| [0001](0001-solo-first-evolutionary-scalability.md) | Solo-first and evolutionary scalability |
| [0002](0002-hybrid-orchestration.md) | Independent orchestration and risk-based autonomy |
| [0003](0003-federated-knowledge.md) | Federated knowledge ownership and memberships |
| [0004](0004-open-source-cloud-portability.md) | Open-source core and cloud portability |
| [0005](0005-model-governance.md) | Configurable model governance |
| [0006](0006-security-compliance.md) | Security, privacy and compliance by design |
| [0007](0007-extensible-collaboration.md) | Extensible collaboration and unified interfaces |
| [0008](0008-polyglot-verification.md) | Disciplined polyglot engineering and verification |
| [0009](0009-ai-threat-prevention.md) | AI-assisted adversarial threat prevention by design |
| [0010](0010-progressive-delivery.md) | Progressive delivery, reuse and scope discipline |
| [0011](0011-design-system-licensing.md) | Design-system-driven UI and licensing governance |
| [0012](0012-minimal-single-host-topology.md) | Minimal single-host topology for the first version (Approved 2026-12-25; RM-02) |
| [0013](0013-deployment-portability-contract.md) | Deployment portability contract and staged provider support (Approved 2026-12-25; RM-02) |
| [0014](0014-identity-scope-ownership-isolation.md) | Identity, scope ownership and tenant data isolation for the first version (Proposed, unreviewed; RM-03) |
| [0015](0015-governed-agent-execution-tool-model-access.md) | Governed agent execution, tool mediation and model access for the first version (Proposed, unreviewed; RM-04) |
| [0016](0016-task-state-approval-effect-reconciliation.md) | Task state authority, action-bound approval and effect reconciliation for the first version (Proposed, unreviewed; RM-05) |
| [0017](0017-knowledge-integrity-data-lifecycle.md) | Knowledge integrity, data classification and lifecycle for the first version (Proposed, unreviewed; RM-06) |
| [0018](0018-secure-delivery-supply-chain.md) | Secure delivery, licensing and supply-chain integrity for the first version (Proposed, unreviewed; RM-07) |
| [0019](0019-operational-security-backup-recovery.md) | Operational security, backup and recovery for the first version (Proposed, unreviewed; RM-09) |
| [0020](0020-ai-qualification-independent-review.md) | AI qualification, requalification and independent review for the first version (Proposed, unreviewed; RM-10) |
| [0021](0021-test-traceability-tiers-engineering-acceptance.md) | Test traceability, test tiers and engineering acceptance for the first version (Proposed, unreviewed; RM-11) |
| [0022](0022-terminal-interaction-contract-ui-gate.md) | Terminal interaction contract for the first version and the browser UI gate (Proposed, unreviewed; RM-12) |
| [0023](0023-model-roles-single-catalogue.md) | Model roles and one catalogue, with no model version in design, configuration or prompts (Proposed, unreviewed; RM-02, RM-04, RM-10) |
| [0024](0024-optional-enterprise-model-provider-bedrock.md) | Optional enterprise model provider through a gateway adapter, starting with Amazon Bedrock (Proposed, unreviewed; off by default, after the first version) |

The owner approved records 0012 and 0013 on 2026-12-25; their independent review is pending. Records 0014 onward are proposed decisions awaiting owner decision and independent review; they are not approved direction.

## Mandatory decision criteria

Before final approval of affected ADRs, reconcile individual applicable security, privacy and compliance requirements against authoritative sources; map them to specific control designs, accountable owners, test IDs and planned evidence. Evaluate alternatives against those controls. Draft ADRs and bounded evaluations may precede final selection; unresolved mandatory requirements block approval. Finalize implementation tasks after selection. No applicable control may be deferred for cost, schedule or operating mode.

Use [ADR template](TEMPLATE.md). Record affected framework IDs, controls, scope, risks, licensing, evidence and owner. Re-review prior ADRs when a detailed requirement reveals a conflict.
