# Security Architecture and Secure Communication

| Document control | Value |
| --- | --- |
| Identifier | PM-10 |
| Revision | 0.6 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Define trust boundaries, required controls and secure human/agent communication for Solo, Team and Enterprise.

## Control baseline

| Area | Requirement / candidate |
| --- | --- |
| Human identity | Keycloak and OpenID Connect (OIDC); MFA with WebAuthn/FIDO2 or TOTP |
| Service identity | Short-lived scoped credentials; mutual TLS (mTLS) where required |
| Authorization | Role- and attribute-based access controls (RBAC/ABAC), OPA |
| Transport and storage | TLS 1.3 where supported, encrypted volumes and backups |
| Secrets | OpenBao; no credentials in prompts, code or logs |
| Execution | Isolated containers/worktrees, constrained filesystem and network access |
| Communications | Explicit channel membership, message validation, replay protection |
| External services | Scoped tokens, verified webhooks, authorized egress and classification |
| Audit | Attributable, protected records with retention and access policies |

For the first version, [ADR 0012](adr/0012-minimal-single-host-topology.md) (approved by the owner on 2026-12-25) and [ADR 0014](adr/0014-identity-scope-ownership-isolation.md) (proposed, unreviewed) use operating system accounts, one authorization module and encrypted host service credentials on a single host, without Keycloak, OPA as a service or OpenBao. Keycloak with OIDC and multi-factor authentication returns with Team mode or the first network listener. No required control is waived, and the candidates above are unchanged until both decisions are approved.

## Threat model

Treat prompts, repositories, retrieved documents, plugin payloads and tool results as untrusted. Address prompt injection, cross-tenant leakage, compromised dependencies, agent privilege escalation, malicious webhooks, unauthorized model use and AI-assisted adversarial threats. Enforce controls outside model instructions. Protected actions and sensitive external disclosures require explicit approval as applicable.

The [STRIDE threat model](THREAT_MODEL.md) and [security risk register](SECURITY_RISK_REGISTER.md) define proposed scenarios, treatments and verification. The [AI threat prevention and defense architecture](AI_THREAT_DEFENSE.md) defines layered controls for AI-specific threats and AI-assisted attacks on conventional interfaces. The AI threat prevention principle is owner-approved; detailed risk treatments and control verification remain subject to review.

## Encrypted collaboration

Matrix end-to-end encryption (E2EE) is a candidate for human messaging. An AI agent may access encrypted conversation content only as an explicitly authorized participant. Do not silently decrypt or index encrypted content to satisfy audit goals. Record permitted metadata and approved evidence; disclose retention and access behavior. Incident procedures must include detection, containment, remediation, recovery and notification where applicable.

## Security and compliance considerations

Core security controls are not restricted to enterprise deployments. Align with applicable PCI DSS, SOC 2 and ISO/IEC 27001 requirements; validate controls and their evidence independently.

## Acceptance criteria

- [ ] Test negative authorization, tenant and model policy bypasses.
- [ ] Test untrusted content, tool misuse, replay and credential exposure.
- [ ] Verify revocation, encrypted conversation participation and restore confidentiality.
- [ ] Record threat-model findings and remediation evidence.

## Related documentation

- [Compliance](COMPLIANCE.md)
- [Collaboration](COLLABORATION.md)
- [Testing](TESTING.md)
- [Reporting policy](../SECURITY.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
| 0.3 | 2026-12-20 | Added threat-model, risk-register and AI defense proposal references |
| 0.4 | 2026-12-20 | Incorporated approved AI threat prevention principle |
| 0.5 | 2026-12-25 | Linked proposed ADR 0012 and ADR 0014; existing text unchanged |
| 0.6 | 2026-12-25 | Recorded owner approval of ADR 0012 |
