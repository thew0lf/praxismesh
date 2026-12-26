# Open-Source Licensing by Design

| Document control | Value |
| --- | --- |
| Identifier | PM-33 |
| Revision | 0.6 |
| Updated | 2026-12-26 |
| Owner | GGCLTMGT |
| Status | Owner-approved policy and review treatments; dependency review and enforcement pending |

## Policy

PraxisMesh remains Apache-2.0. Prefer mature permissively licensed open-source dependencies. Apache-2.0, MIT, BSD-2-Clause, BSD-3-Clause and ISC are generally acceptable candidates only after exact version, obligations and distribution review. MPL, LGPL, GPL, AGPL and other reciprocal licenses require explicit compatibility and distribution review before adoption. Source-available, proprietary, commercially restricted, unknown or unlicensed components require explicitly approved policy exception and review before entering the core; unknown or unlicensed material requires a valid legal basis before distribution. Never describe source-available software as open source or make proprietary services mandatory for the core.

Review direct and transitive dependencies, copied component source, fonts, icons, themes, templates, bundled assets, container images and model checkpoints. Preserve applicable copyright, licenses, attribution, NOTICE, source-offer and other obligations. Do not relicense third-party material improperly. Evaluate actual integration and distribution boundaries rather than blanket compatibility claims.

## CI/CD and evidence

Reuse established inventory and SPDX-based policy tooling; evaluate candidates and exact versions before choosing them. Generate an SBOM for distributed releases, scan changes and lockfiles, record SPDX expressions and source evidence, block unknown/disallowed/unreviewed reciprocal or restricted dependencies, validate notices and obligations, and enforce review at release. Exceptions require explicit owner approval, scope, rationale, obligations, expiry/review and evidence; an exception does not override third-party rights. Apply to human and AI-generated changes. Keep evidence in existing assurance records; no new licensing platform.

## Approved qualification requirements

The [licensing review](reviews/2026-12-20-open-source-licensing.md) requires exact-version and edition qualification, intended integration/distribution review, model checkpoint terms, upgrade reassessment and reusable SPDX/SBOM gates. Owner approved the review treatments on 2026-12-20. Actual dependency decisions, distribution obligations and independent verification remain pending.

## Proposed first-version design

2026-12-25: proposed [ADR 0018](adr/0018-secure-delivery-supply-chain.md) and design package [PM-REV-026](reviews/2026-12-25-rm07-design-package.md) express this policy as a versioned licence policy, review records and a CI check over an SBOM, with distribution obligations waiting for the first distributed package. Both are unreviewed and unapproved. 2026-12-26: build task B01 added a first [licence check](../tools/delivery/README.md#list-the-dependencies-and-check-their-licences) of the locked Python packages against the list above. Build task D06 added the policy file [`policy.yaml`](../supply-chain/policy.yaml), dated exceptions, an SBOM, a check of licence changes and a check of the [licence and origin of every file](../tools/delivery/README.md#licence-and-origin-of-files). The SBOM needs Trivy, whose release is not chosen yet, so the CI job fails until it is. No person has reviewed a dependency or an image yet, so every licence is still to verify.

## Acceptance criteria

- [ ] Evaluate and approve exact dependency and asset licenses before adoption.
- [ ] Verify direct/transitive inventory, copied source and bundled asset coverage.
- [ ] Generate reproducible SBOM and verify policy denial and exception handling.
- [ ] Validate third-party notices and distribution obligations before release.

## References

- [SPDX License List](https://spdx.org/licenses/)
- [Open Source Initiative](https://opensource.org/licenses)
- [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [Technology selection](TECHNOLOGIES.md)
- [Secure CI/CD](SECURE_CICD.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Incorporated approved licensing directive |
| 0.2 | 2026-12-20 | Linked proposed licensing review recommendations |
| 0.3 | 2026-12-20 | Recorded licensing review approval |
| 0.4 | 2026-12-25 | Linked proposed RM-07 ADR 0018 and design package; policy unchanged |
| 0.5 | 2026-12-26 | Linked the first licence check of build task B01; policy unchanged |
| 0.6 | 2026-12-26 | Linked the policy file and the checks of build task D06; policy unchanged |
