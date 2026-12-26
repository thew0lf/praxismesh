# Changelog

## Unreleased

- Established the PraxisMesh architecture baseline, GGCLTMGT documentation and Apache-2.0 project identity.
- Defined configurable model governance, federated knowledge, many-to-many organization and evolutionary scalability.
- Established automated testing, independent review and compliance-alignment requirements.
- Completed an author-level technical writing pass: standardized technical pages, corrected target-state wording, expanded individual ADRs and added requirements traceability. Independent acceptance and rendering validation remain pending.

- Recorded principal architecture review findings and proposed implementation contracts, including minimum Solo profile, tenant isolation, governed execution and consistent recovery. Independent acceptance and validation remain pending.

- Documented security engineering findings, STRIDE threat model, security risk register and proposed AI-assisted adversarial threat prevention architecture.

- Added the shared secret scanning rules, a redacting scan command, the pinned tool installer and `tools/check`, which runs every automated check (build task D01).

- Added a scan of the complete history of a repository that writes a redacted record (build task D02). The public repository has not been scanned with it yet.

- Added local hooks that scan staged files before a commit and every outgoing commit and tag before a push, and a bootstrap script that enables them (build task D03).

- Added CI workflows that scan every commit of a pull request, check the workflows against a policy and check the control crosswalk, and a weekly scan of the complete history (build task D04). No repository rule requires the checks yet.

- Added the empty product packages, import contracts that limit which package may depend on which, locked development dependencies, and an inventory that checks their licences (build task B01). No licence has been verified by a person yet.

- Recorded the release checksums of the pinned Gitleaks 8.16.0 for Linux on x86_64 and 64-bit ARM, so the installer no longer refuses to run, and listed what to check before moving to a newer version (build task D01). A named person must review the record for a platform before the first installation there; that review and the installation from the real address are still open.

- Added a licence policy with dated exceptions, an SBOM of the locked packages, checks of licence changes and of the licence and origin of every file, the CI job `supply-chain`, and a pull request template (build task D06). The job fails until a release of Trivy and uv is chosen and recorded.

No runtime release has been published.
