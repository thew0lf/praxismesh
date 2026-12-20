# Open-Source Licensing Design Review

| Field | Value |
| --- | --- |
| Review ID | PM-REV-013 |
| Date | 2026-12-20 |
| Owner | GGCLTMGT |
| Reviewed revision | `328536999ad62d82193860d55aa97e116d1a966e` |
| Reviewer | AI-assisted documentation author |
| Status | Owner-approved design; dependency evaluation, implementation and independent verification pending |

## Scope

Review LICENSE, NOTICE, technology catalog and PM-33. Apache-2.0 remains the project license. Reciprocal licenses require explicit review, not automatic rejection. Exact component releases, editions, transitive dependencies and distribution methods have not been selected. Upstream license declarations must be verified at selection. The SPDX identifier alone does not establish compatibility.

## Findings and proposed corrective actions

| ID | Priority | Finding | Treatment | Verification |
| --- | --- | --- | --- | --- |
| LIC-02 | High | Exact release and distribution inventory | Record exact version, digest, source, SPDX expression, transitive inventory, intended use and distribution. | Approved inventory, lockfile and SBOM |
| LIC-03 | High | Reciprocal-license integration boundaries | Assess linking, modifications, distribution and applicable network-use obligations for actual components. | Reviewed integration and distribution decision |
| LIC-04 | High | Mixed-license edition boundaries | Verify selected artifacts; prove required capabilities do not depend on unauthorized commercial modules. | Edition inventory and feature tests |
| LIC-05 | High | Model and runtime license independence | Review exact checkpoint, base model, tokenizer, adapters, provenance and terms independently of runtime. | Checkpoint-level license evidence |
| LIC-06 | High | Automated license enforcement | Reuse SPDX-aware scanners and SBOM tooling; deny unknown/unapproved terms and verify notices. | Denial tests and actual release SBOM |
| LIC-07 | Medium | Copied source and bundled asset provenance | Review fonts, icons, templates, vendored source and AI-generated contributions. | Provenance and required notices |
| LIC-08 | Medium | License changes and exception lifecycle | Recheck upgrades, changed terms and exception expiry; assign accountable review. | Upgrade and exception tests |
| LIC-09 | Medium | Integration and packaging obligations | Distinguish separate services, bundled artifacts, SaaS and development tools; review actual distribution. | Packaging manifest and distribution review |

## Recommendation

Reuse an SPDX-aware inventory and SBOM tool; select it only after version-specific license and capability review. Prefer permissive dependencies, but assess reciprocal components in their actual integration and distribution context. Do not bundle commercial components by default. Preserve all attribution and distribution obligations. No new license-management service.

## Owner decision — approved 2026-12-20

Owner approved the recommended design direction and all eight proposed treatments. Actual technology selection, implementation, tests and independent acceptance remain outstanding. All findings are open. No new mandatory service, product feature or waiver of applicable security/compliance is introduced. Reconcile overlapping findings through [PM-35](../REMEDIATION_PROCESS.md).
