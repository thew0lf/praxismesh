# AI-Assisted Adversarial Threat Prevention and Defense

| Document control | Value |
| --- | --- |
| Identifier | PM-22 |
| Revision | 0.2 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Architectural principle approved; control verification and independent acceptance pending |

## Purpose and scope

Provide first-class protection against attacks on PraxisMesh's AI-enabled workflows and AI-assisted attacks against its conventional application and infrastructure boundaries. Provide optional defensive analysis of authorized engineering projects. The core security controls apply equally to Solo, Team and Enterprise. No paid AI service is required. This design supplements the existing security architecture and does not select new mandatory products.

## Defense in depth

```mermaid
flowchart TB
 I["User / repository / document / message / integration"] --> P["Identity, scope and data classification"]
 P --> D["Input inspection and provenance"]
 D --> M["Policy-controlled model gateway"]
 M --> V["Output validation and action intent"]
 V --> B["Deterministic policy and approval broker"]
 B --> R["Isolated execution / authorized tools"]
 D -. "Security signals" .-> S["Detection, audit and incident response"]
 M -. "Security signals" .-> S
 B -. "Decisions" .-> S
 R -. "Events" .-> S
 S -. "Containment" .-> B
```

A model or classifier may flag suspicious content, but must never be the sole authorization boundary. Assume detectors can miss adversarial content. Enforce deterministic identity, scope, destination, tool, action and budget policies independently. A permitted request is not necessarily safe to execute without the applicable review or approval.

## Prevention, detection, response and recovery

| Capability | Required control objective |
| --- | --- |
| Inbound protection | API authentication, schema limits, request throttling, WAF where applicable, untrusted-context marking and provenance |
| Prompt and retrieval defense | Separate trusted instructions from data; detect suspicious content; restrict retrieval and publication by scope |
| Tool and model governance | Allowlisted endpoints, model versions, tools and destinations; typed action contracts; fail closed when mandatory policy unavailable |
| Execution isolation | Per-task scoped identity and filesystem, process, network and resource restrictions; no unrestricted host access |
| Data protection | Minimize context, detect secrets, enforce classification and approved destinations; prevent raw credentials reaching models |
| Supply-chain trust | Review dependencies, model artifacts, plugins and generated code; verify pinned artifacts and provenance |
| Detection | Protected security events, anomaly signals, model-policy denials, unusual tool activity, injection indicators and resource limits |
| Containment | Pause or cancel affected task, revoke scoped credentials, disable plugin/model routes and quarantine suspicious artifacts |
| Recovery | Reconcile external effects, restore verified state, rotate affected credentials and retain authorized evidence |

The operator may tune detection sensitivity and notification policies, but must not disable mandatory authorization or tenant isolation. Avoid claiming complete prevention; measure false positives and false negatives. A disabled detector must not disable deterministic controls.

## Defensive project assurance

Within explicitly authorized project scope, independent security agents may identify risky dependencies, insecure generated code, cloud and infrastructure misconfiguration and suspicious engineering changes. Findings are evidence for review; scanners and deterministic tests validate them where possible. Automated remediation requires scoped permissions, change review and applicable human approval. Do not run offensive tests against third-party systems without authorization.

## Deployment and technology candidates

Use existing OPA policy, identity and model-gateway candidates as the enforcement foundation. Evaluate open-source input/secret inspection, artifact scanning, workload isolation and telemetry adapters through ADRs. Examples for evaluation include Presidio for sensitive-data detection, LLM Guard for supplementary content inspection, Trivy for dependency and artifact scanning, and Falco or Wazuh for optional runtime/security monitoring. These serve different purposes; validate current licensing, maintenance, deployment cost and measured effectiveness before adopting. Solo uses a minimal built-in enforcement and event path; larger deployments may add centralized security monitoring and SIEM integrations. No classifier, external API or enterprise SIEM is mandatory for core policy enforcement.

## Threat intelligence and evaluation

Use MITRE ATLAS and OWASP GenAI guidance as inputs to the evolving risk register. Maintain versioned, synthetic defensive regression fixtures for injection, excessive agency, poisoned knowledge, unauthorized model access, unsafe outputs and data disclosure. Re-evaluate detectors and controls when models, prompts, tools or integrations change. Test both permitted and denied cases; report quality, latency and operational overhead. Isolate red-team tests in authorized environments.

## Security and compliance considerations

Security events must be scoped, attributable and privacy-conscious. Avoid storing raw prompts and secrets in audit logs by default. Provide configurable retention and access under mandatory organizational policy. Map validated evidence to applicable PCI DSS, SOC 2 and ISO/IEC 27001 requirements in their respective reviews.

## Acceptance criteria

- [x] Obtain owner approval of the AI threat prevention principle (2026-12-20).
- [ ] Assign operational control owners and approve implementation treatments.
- [ ] Demonstrate mandatory authorization works independently of model and detector output.
- [ ] Verify safe handling of synthetic injection, poisoned knowledge, secret exposure and disallowed provider cases.
- [ ] Verify sandbox isolation, policy outage behavior and protected-action approval.
- [ ] Measure detection effectiveness and false-positive impact using versioned fixtures.
- [ ] Exercise task containment, credential revocation and consistent recovery.
- [ ] Demonstrate minimal local defense without paid services.
- [ ] Review changes and residual risks independently before release.

## References

- [MITRE ATLAS](https://atlas.mitre.org/)
- [OWASP GenAI Security Project](https://genai.owasp.org/llm-top-10/)
- [NIST AI RMF and generative AI profile](https://www.nist.gov/itl/ai-risk-management-framework)
- [MCP security best practices](https://modelcontextprotocol.org/docs/2026-07-28/tutorials/security/security_best_practices)

## Related documentation

- [Security architecture](SECURITY_ARCHITECTURE.md)
- [Threat model](THREAT_MODEL.md)
- [Risk register](SECURITY_RISK_REGISTER.md)
- [Model governance](MODEL_GOVERNANCE.md)
- [Testing](TESTING.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Proposed first-class AI-assisted adversarial threat defense |
| 0.2 | 2026-12-20 | Recorded owner approval of the principle; retained verification and control ownership gates |
