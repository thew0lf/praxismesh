# Security Threat Model

| Document control | Value |
| --- | --- |
| Identifier | PM-20 |
| Revision | 0.1 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Proposed design; approval pending |

## Purpose and scope

Model threats across Solo, Team and Enterprise, and local, OCI, AWS, Google Cloud and Azure deployments. Cover human and agent interfaces, identities, orchestration, model access, execution, knowledge, integrations, communication, audit and recovery. External providers, unmanaged coding hosts and infrastructure operators are separate trust assumptions.

## Method

Use STRIDE: spoofing (S), tampering (T), repudiation (R), information disclosure (I), denial of service (D) and elevation of privilege (E). Extend conventional threat modeling with AI-assisted adversarial activity, prompt injection, excessive agency, knowledge poisoning, sensitive data disclosure and unsafe output handling. Review the model when trust boundaries, dependencies, providers, data or capabilities change.

## Protected assets

| Asset | Protection requirements |
| --- | --- |
| Credentials, keys and identities | Confidentiality, integrity, revocation |
| Source code, client/project/team/personal knowledge | Scope isolation, provenance and authorized modification |
| Model inputs, outputs and embeddings | Authorized processing, minimization and location controls |
| Task state, approval, policy and audit | Authenticity, integrity and accountability |
| Communication | Explicit participation and retention |
| Backups and artifacts | Integrity, confidentiality and recoverability |

Proposed classification: Public, Internal, Confidential and Restricted. Unknown classification cannot authorize external transfer. Privacy and data protection review will refine the classification rules.

## Logical trust boundaries and flows

```mermaid
flowchart TB
 subgraph B1["B1: Client boundary"]
 H["Engineer / coding host"]
 end
 subgraph B2["B2: Control plane"]
 G["Authenticated API / policy"]
 I["Identity"]
 O["Orchestration / approvals"]
 end
 subgraph B3["B3: Execution"]
 R["Isolated runner"]
 T["Tool / action broker"]
 end
 subgraph B4["B4: Model access"]
 M["Governed model gateway"]
 L["Local inference"]
 E["External inference"]
 end
 subgraph B5["B5: Durable knowledge"]
 K["Knowledge API"]
 D[("Scoped database / index")]
 V["Git / artifact store"]
 end
 subgraph B6["B6: Integrations"]
 P["Plugin / message gateway"]
 X["External systems"]
 end
 subgraph B7["B7: Operations"]
 A["Protected audit"]
 S["Secrets broker"]
 Z["Encrypted backup"]
 end
 H --> G
 G <--> I
 G --> O
 O --> R
 R --> T
 R --> M
 M --> L
 M --> E
 R --> K
 K --> D
 K --> V
 G --> P
 T --> P
 P <--> X
 O --> A
 T --> A
 M --> A
 S --> T
 D --> Z
 V --> Z
 A --> Z
```

Logical boundaries need not be separate services. Unmanaged hosts are not presumed governed. Credentials are brokered to authorized actions, not passed into model context. External inference and integrations are optional.

## STRIDE mapping

| Boundary | Threats | Risks |
| --- | --- | --- |
| B1 Client | S/E: impersonation and unauthorized access; D: abusive traffic | SR-01, SR-05, SR-17 |
| B2 Control plane | T/R: altered approvals and missing attribution; D/E: control failure and privilege abuse | SR-01, SR-06, SR-12, SR-13, SR-16 |
| B3 Execution | T/E/I: unsafe outputs, agent compromise and credential exposure; D: unbounded execution | SR-03, SR-04, SR-06, SR-07, SR-12, SR-15 |
| B4 Models | I/E: unauthorized disclosure and fallback; T: adversarial inputs; D: excessive calls | SR-03, SR-05, SR-07, SR-12, SR-15, SR-18 |
| B5 Knowledge | I/E: scope leakage; T: poisoning; D: unavailable recovery | SR-02, SR-09, SR-14 |
| B6 Integrations | S/T/E: forged or replayed actions; I: private message leakage | SR-10, SR-11, SR-15 |
| B7 Operations | R/T: evidence tampering and supply chain; I/D: backup compromise and failure | SR-07, SR-08, SR-13, SR-14, SR-16 |

Supply-chain risks apply across boundaries. Model outputs do not establish authority to perform actions.

## Security and compliance considerations

Apply controls in all modes, independently validate applicable PCI DSS, SOC 2 and ISO/IEC 27001 controls, and protect sensitive incident information. The AI threat defense proposal supplements rather than replaces conventional security.

## Acceptance criteria

- [ ] Validate concrete data flows and trust boundaries when the deployment profile is selected.
- [ ] Assign risk owners and approve treatment plans.
- [ ] Verify scope isolation, authorization, model governance, sandboxing and injection defenses.
- [ ] Exercise containment, recovery and security monitoring.

## Methodology references

- [OWASP GenAI Security Project](https://genai.owasp.org/llm-top-10/)
- [OWASP prompt injection guidance (2026)](https://genai.owasp.org/llm2026/llm012026-prompt-injection/)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [NIST AI Risk Management Framework and generative AI profile](https://www.nist.gov/itl/ai-risk-management-framework)
- [MCP security best practices, 2026-07-28 reference revision](https://modelcontextprotocol.org/docs/2026-07-28/tutorials/security/security_best_practices)

The references inform defensive design; protocol and technology versions remain subject to selection.

## Related documentation

- [Security architecture](SECURITY_ARCHITECTURE.md)
- [Architecture contracts](ARCHITECTURE_CONTRACTS.md)
- [Risk register](SECURITY_RISK_REGISTER.md)
- [AI threat prevention and defense](AI_THREAT_DEFENSE.md)
- [Security engineering review](reviews/2026-12-20-security-engineering.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial STRIDE and AI threat model |
