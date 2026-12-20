# ADR 0009: AI-assisted adversarial threat prevention by design

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0009 |
| Revision | 0.1 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Architectural principle approved by owner; implementation and independent review pending |

## Context

PraxisMesh must defend both AI-enabled workflows and conventional interfaces against AI-assisted adversarial threats in Solo, Team and Enterprise.

## Alternatives considered

Conventional application security alone omits AI-specific threats. Provider safeguards or AI-only classifiers cannot be the sole enforcement boundary. A layered architecture combines conventional and AI-specific defenses with independently enforced policy.

## Decision

Require prevention, detection, containment and recovery by design. Deterministic authorization, scope, tool, destination and budget enforcement remain authoritative. AI detectors supplement these controls. Core defense must not require paid services or enterprise-only products.

## Consequences

Maintain defensive regression fixtures, measure detector effectiveness and operational overhead, support scoped containment and recovery, and review risk treatments independently. Specific technologies require evaluation; no new mandatory dependency is selected.

## Security and compliance considerations

Apply controls across all operating modes and map verified evidence to applicable PCI DSS, SOC 2 and ISO/IEC 27001 requirements.

## Validation criteria

- [ ] Verify independent policy enforcement, isolation, protected actions and safe handling of untrusted context.
- [ ] Measure detection performance and exercise containment and recovery.
- [ ] Obtain independent security acceptance.

## Related documentation

- [AI threat defense](../AI_THREAT_DEFENSE.md)
- [Security risk register](../SECURITY_RISK_REGISTER.md)
- [Security engineering review](../reviews/2026-12-20-security-engineering.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Recorded approved architectural principle |
