# ADR 0013: Deployment portability contract and staged provider support

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0013 |
| Revision | 0.3 |
| Date | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Approved by the owner on 2026-12-25; implementation and independent review pending |
| Package | [RM-02](../REMEDIATION_PLAN.md#rm-02--minimal-governed-topology-and-portability) |
| Design package | [PM-REV-021](../reviews/2026-12-25-rm02-design-package.md) |

Status: Approved (owner, 2026-12-25)

## Context and requirements

[ADR 0004](0004-open-source-cloud-portability.md) keeps OCI, AWS, GCP, Azure and local deployment as targets. Portability has no executable interface or parity test plan yet (PA-08); parity must not be claimed before qualification (DO-09); scale-out and provider claims need measured evidence (PR-07). [PM-36](../PLATFORM_ENGINEERING.md#provider-interface-and-acceptance-sequencing) describes a provider capability contract and says local qualification precedes optional reference hosting. The owner direction of 2026-12-25 makes OCI optional and not part of the first version.

**Findings treated:** PA-08, DO-09, PR-07 (primary); DO-01 and PA-11 for installation inputs.

## Security, privacy, compliance and licensing impact

First version: the contract and the local profile only. Applicable now: PM-C04-05 (configuration provenance: a deployment manifest bound to source revision and exact artifacts), PM-C04-02 (inventory of what the profile installs), PM-C13-02 (portable export manifest) and PM-C13-03 (restore to a clean host). Waiting for the reference hosting gate: PM-C02-04 and PM-C02-05 (provider qualification and ongoing assurance), PM-C14-02 (provider physical evidence), PM-C03-06 (network change authorization for cloud networks), PM-C04-01 protected infrastructure state, and PM-C07-02 for any new network path. None is waived; each blocks activation of a cloud profile until verified. Licences of provisioning tools are *to verify* at that gate.

## Alternatives and qualification

| Criterion | P1 Contract plus local profile now; providers added one at a time after conformance (recommended) | P2 OpenTofu modules for OCI now, others later | P3 Modules for all five targets now |
| --- | --- | --- | --- |
| Suitability | Matches the first version, which is local only | Builds infrastructure the first version does not use | Builds four unused profiles |
| Security | Only local boundaries to verify | Adds cloud identity, state, network and supplier controls before they deliver value | Multiplies those controls by four |
| Cost | None | Free-tier eligibility and capacity unverified (PM-38) | Accounts and possible charges |
| Maintenance | One profile | Two | Five |
| Portability evidence | Export and restore on a second clean host prove the data is portable; provider parity is not claimed | One provider, unproven parity | Unproven parity across all |

## Decision and consequences

Recommended: P1.

1. **Capability contract.** A versioned, provider-neutral document `deploy/profiles/contract.yaml` declares the capabilities a profile must supply: host operating system and architecture, service accounts, runner isolation, network restriction, secret references, durable storage path, artifact storage, backup target, health, and cost controls. Each capability is mandatory or optional. A profile file declares what it supplies, its limitations, its responsibility split and its conformance status.
2. **Local profile only in the first version.** `deploy/profiles/local-ubuntu.yaml` is the only implemented profile. A missing mandatory capability makes `praxis doctor` refuse the install; a missing optional capability selects a documented fallback.
3. **Provider identifiers stay outside the core.** No cloud identifier, region or resource name appears in database records or application modules; the core reads only the resolved profile.
4. **Portability is proven by data, not by provider count.** `praxis export` and `praxis restore` (ADR 0012) move a complete project to a second clean host. Cross-architecture restore (AMD64 and ARM64) is tested when the second architecture is introduced.
5. **Next provider.** OCI stays the preferred first reference hosting profile (PM-38). It is added only after the owner asks for it (OD-01), with tenancy quotas and charges checked at that time, OpenTofu qualified for that profile, and the waiting controls above verified. Other providers follow one at a time after their own conformance run.

Consequences: no cloud account, credential or infrastructure state exists in the first version, so there is no cloud cost or provider control to operate. Portability claims are limited to verified export and restore until a second profile passes conformance.

**What would change the recommendation:** the owner needing the system reachable away from the host or running while the host is off (then T2 in ADR 0012 and an OCI profile move forward), or a client requirement for a specific provider.

## Implementation and verification

Build tasks B02 (profile file and preflight) and B13 (export and restore) in [PM-REV-021](../reviews/2026-12-25-rm02-design-package.md#3-build-plan). Evidence: PM-VTOP-08 (contract and local conformance), PM-VTOP-02 (repeatable install), PM-VTOP-07 portion (portable restore). PM-VTOP-09 and PM-VTOP-11 wait for the reference hosting gate. Nothing has run.

## Proposed amendments

Proposed 2026-12-25, unreviewed and not in force; the text above is unchanged. [ADR 0023](0023-model-roles-single-catalogue.md#proposed-amendments): execution evidence may hold provider, model and location identifiers as opaque text, a narrow exception to decision 3. [ADR 0024](0024-optional-enterprise-model-provider-bedrock.md#proposed-amendments): using Amazon Bedrock as a model provider does not make AWS a hosting profile.

## Related documentation

- [ADR 0004](0004-open-source-cloud-portability.md)
- [ADR 0012](0012-minimal-single-host-topology.md)
- [OCI Solo profile](../OCI_SOLO_PROFILE.md)
- [Infrastructure](../INFRASTRUCTURE.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-02 portability decision; unreviewed |
| 0.2 | 2026-12-25 | Added a pointer to amendments proposed in ADR 0023 and ADR 0024 (comment 8074962682); decision text unchanged |
| 0.3 | 2026-12-25 | Recorded owner approval (comment 8077708560); decision text unchanged |
