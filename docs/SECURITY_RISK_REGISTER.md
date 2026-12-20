# Security Risk Register

| Document control | Value |
| --- | --- |
| Identifier | PM-21 |
| Revision | 0.1 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Proposed design; approval pending |

## Purpose and scope

Track inherent security risk, design treatment, implementation verification and residual risk. Ratings are preliminary engineering judgments for the target architecture, not observed vulnerabilities or measured incident probabilities.

## Scoring

Likelihood (L): 1 rare, 2 unlikely, 3 possible, 4 likely, 5 highly likely. Impact (I): 1 negligible, 2 minor, 3 moderate, 4 major, 5 severe. Inherent score = L × I. Critical 20–25; High 12–19; Medium 6–11; Low 1–5. Reassess by deployment and control evidence. All entries are open; owner roles and ratings are proposed. Critical and High risks require approved treatment before dependent implementation and verified controls before affected release acceptance. Exceptions need authorized approval, compensating controls, expiry and rationale. Do not waive legal or contractual requirements through risk acceptance.

## Risk inventory

| ID | STRIDE | Boundary | Scenario | L | I | Score | Priority | Proposed owner role |
| --- | --- | --- | --- | ---: | ---: | ---: | --- | --- |
| SR-01 | S/E | Identity | Credential impersonation or privilege escalation | 4 | 5 | 20 | Critical | Identity/platform |
| SR-02 | I/E/T | Knowledge | Cross-tenant or project access through API, retrieval, cache or workers | 4 | 5 | 20 | Critical | Knowledge/security |
| SR-03 | T/E/I | AI context | Direct or indirect prompt injection induces unauthorized actions or disclosure | 5 | 5 | 25 | Critical | AI/security |
| SR-04 | E/I/T | Execution | Compromised or overprivileged agent accesses host, workspace or credentials | 4 | 5 | 20 | Critical | Platform/security |
| SR-05 | I/E | Model gateway | Unauthorized model, provider, region, unmanaged host or fallback receives context | 4 | 5 | 20 | Critical | AI/platform |
| SR-06 | T/E/R | Actions | Stale approval, replay or mismatched parameters causes unintended protected action | 4 | 5 | 20 | Critical | Orchestration/security |
| SR-07 | I/E | Secrets | Sensitive credentials exposed in prompts, output, logs, artifacts or backups | 4 | 5 | 20 | Critical | Platform/security |
| SR-08 | T/E/I | Supply chain | Compromised dependencies, models, plugins, CI or images introduce malicious code | 4 | 5 | 20 | Critical | Release/security |
| SR-09 | T/I | Knowledge | Poisoned retrieval or unverified agent findings become trusted standards | 4 | 4 | 16 | High | Knowledge/AI |
| SR-10 | S/T/E | MCP/A2A/plugins | Forged integration or delegated authorization exceeds intended audience or scope | 4 | 4 | 16 | High | Integrations/security |
| SR-11 | I | Collaboration | Private or encrypted conversation content reaches unauthorized knowledge or model context | 3 | 5 | 15 | High | Collaboration/privacy |
| SR-12 | D | Resource limits | Automated requests, agents or indexing exhaust compute or budgets | 4 | 4 | 16 | High | Platform/AI |
| SR-13 | R/T | Audit | Missing or tampered evidence prevents attribution and investigation | 3 | 4 | 12 | High | Security/operations |
| SR-14 | I/T/D | Recovery | Inconsistent or stale restores expose data or revive revoked grants | 3 | 5 | 15 | High | Platform/knowledge |
| SR-15 | T/E/I | Output | Unsafe generated code or unvalidated model output changes systems or discloses information | 4 | 4 | 16 | High | Software/AI |
| SR-16 | D/T | Operations | Control outage or malicious configuration leads to unsafe fallback or delayed containment | 3 | 4 | 12 | High | Platform/security |
| SR-17 | S/T/D | External attack surface | AI-assisted adversaries accelerate probing, abusive requests and attempts against platform interfaces | 4 | 4 | 16 | High | Security/platform |
| SR-18 | T/I/E | Defense pipeline | Adversary evades classifier or manipulates detector findings to cause false trust or denial | 4 | 4 | 16 | High | AI/security |

## Treatment and verification

| Risk | Proposed treatment | Verification | Phase | Status |
| --- | --- | --- | --- | --- |
| SR-01 | Validate issuer, audience, expiry and signature; MFA, short-lived identities and revocation | Negative token, scope and revoked-session tests | 1 | Open |
| SR-02 | Verified tenant context, explicit grants, tenant-qualified constraints, RLS, scoped search and cache | Two-tenant positive/negative tests; pooled-session and revocation tests | 1–2 | Open |
| SR-03 | Separate instructions and data, independent authorization, typed tool broker, restricted egress | Synthetic injection fixtures; deny unsafe actions and preserve valid workflow | 1–3 | Open |
| SR-04 | Isolated runner, no privileged defaults or host socket, scoped mounts, short-lived credentials, resource limits | Harmless canary isolation and denied-access tests | 1–3 | Open |
| SR-05 | Enforced managed-host policy, model/endpoint allowlist, classification checks and fail-closed fallback | Local-only, denied fallback and restricted-data tests | 1–3 | Open |
| SR-06 | Action-bound expiring approval, durable operation identity and reconciliation | Replay, changed-input, cancellation and crash recovery tests | 1–3 | Open |
| SR-07 | Brokered short-lived credentials, secret references, redaction, scanning and revocation | Synthetic secret canaries and rotation exercise | 1–3 | Open |
| SR-08 | Pin artifacts, review provenance and licenses, verify signatures, SBOM, restrict CI permissions | Artifact rejection, scanning and provenance verification | 1–9 | Open |
| SR-09 | Provenance, lifecycle review, scoped publication and integrity checks | Poisoned synthetic fixture, publication and rollback tests | 2 | Open |
| SR-10 | Explicit registration, audience-scoped tokens, no token passthrough, signatures and per-action authorization | Wrong-audience, replay and revoked-adapter tests | 1–8 | Open |
| SR-11 | Explicit participation, authorized publication, no silent decryption or indexing | Private-channel tests and publication denial | 8 | Open |
| SR-12 | Rate and concurrency limits, deadlines, quotas, atomic budget reservation and backpressure | Parallel reservation, quota and load tests | 1–7 | Open |
| SR-13 | Protected attributable event records, separate approval and action records, integrity validation | Tamper detection, access and completeness tests | 1–6 | Open |
| SR-14 | Encrypted backups, separate keys, consistency manifests and authorization reconciliation | End-to-end restore, integrity and revoked-grant tests | 2–6 | Open |
| SR-15 | Typed schemas, safe rendering, scanners, isolated tests and brokered actions | Malformed-output rejection and safe target tests | 1–3 | Open |
| SR-16 | Fail closed, versioned policy, emergency stop, revocation and response runbooks | Policy failure, emergency stop and tabletop | 1–6 | Open |
| SR-17 | Conventional API/WAF controls where applicable, rate limits, authentication, anomaly detection and vulnerability management | Authorized synthetic traffic and security regression tests | 1–6 | Open |
| SR-18 | Treat detector signals as advisory; deterministic authorization always authoritative; version detectors and support review | Adversarial evaluation, false-positive and outage tests | 1–7 | Open |

## Evidence and reassessment

Record actual owner, affected asset, assumptions, implementation reference, milestone, test evidence, residual likelihood/impact and authorized disposition. Reopen on changes to deployment, AI model, dependency, data scope or threat intelligence and after relevant incidents. Separate public design records from sensitive operational findings.

## Security and compliance considerations

Map relevant risks to applicable PCI DSS, SOC 2 and ISO/IEC 27001 controls in the separate framework reviews. Maintain the register across every operating mode.

## Acceptance criteria

- [ ] Approve risk methodology, owners and treatments.
- [ ] Resolve blocking design risks before dependent implementation.
- [ ] Verify controls and record residual risk and authorized disposition.
- [ ] Review at phase boundaries and after significant changes.

## Related documentation

- [Threat model](THREAT_MODEL.md)
- [AI threat prevention and defense](AI_THREAT_DEFENSE.md)
- [Security engineering review](reviews/2026-12-20-security-engineering.md)
- [Roadmap](../ROADMAP.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial risk inventory and treatment plan |
