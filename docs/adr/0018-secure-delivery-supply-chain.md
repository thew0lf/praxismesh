# ADR 0018: Secure delivery, licensing and supply-chain integrity for the first version

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0018 |
| Revision | 0.1 |
| Date | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; unreviewed; not approved |
| Package | [RM-07](../REMEDIATION_PLAN.md#rm-07--secure-delivery-licensing-and-supply-chain-integrity) |
| Design package | [PM-REV-026](../reviews/2026-12-25-rm07-design-package.md) (controls, build plan, finding dispositions) |
| Builds on | [ADR 0012](0012-minimal-single-host-topology.md), [ADR 0015](0015-governed-agent-execution-tool-model-access.md), [ADR 0016](0016-task-state-approval-effect-reconciliation.md) and [ADR 0017](0017-knowledge-integrity-data-lifecycle.md) (all Proposed); [ADR 0006](0006-security-compliance.md), [ADR 0010](0010-progressive-delivery.md) and [ADR 0011](0011-design-system-licensing.md) (approved direction) |

Status: Proposed

## Context and requirements

[PM-25](../SECURE_CICD.md) sets the owner-approved layered publication controls (workspace, pre-commit, pre-push, managed publication, repository, pull request, CI/CD and monitoring). [PM-26](../ENVIRONMENT_BRANCH_GOVERNANCE.md) separates ref classification from runtime environment, requires synthetic fixtures and protected promotion of an immutable revision. [PM-33](../LICENSE_GOVERNANCE.md) keeps PraxisMesh Apache-2.0, requires exact-version licence review of dependencies, tools, images, assets and model checkpoints, and forbids a new licensing platform. [PM-36](../PLATFORM_ENGINEERING.md#infrastructure-and-release-integrity) requires host capabilities, protected refs, push protection, pinned actions and provenance to be verified before executable delivery. [PM-47](../TECHNOLOGY_AWARE_SECURITY.md) requires that failed, unavailable or incomplete mandatory scans never pass. Blocker BL-009 in [PM-46](../REMEDIATION_BLOCKERS.md) records that the public repository's main branch is unprotected and that no ruleset, managed publication path or independent check has been demonstrated.

Every earlier package makes "the RM-07 repository bootstrap safeguards" the pre-condition for its build tasks ([PM-REV-021](../reviews/2026-12-25-rm02-design-package.md) section 3) and reuses "the RM-07 secret scanner" at runtime: patch validation (ADR 0015 G05), knowledge intake (ADR 0017 K02) and discovery at rest (K10). ADR 0012 keeps product publication on a simulated local Git target until RM-07 qualifies the real host.

What this record decides: how the PraxisMesh repository is protected before executable code is added; which scanners and checks run where; how dependencies, tools, images, model checkpoints and assets are inventoried and licence-checked; how a version is marked as ready and how the owner's installation proves it came from that version; how the product checks an outgoing publication; and which delivery controls wait for later gates.

**Operating mode:** Solo, one owner, one Ubuntu host, synthetic data only ([PM-45 scope and activation contract](../CONTROL_IMPLEMENTATION_DESIGN.md#scope-and-activation-contract)). The source repository is public on its existing Git host; the product publishes only to the simulated local target; no cloud hosting (OD-01); no packaged distribution assumed (OD-13).

**Findings treated:** SE-05, PCI-06, PCI-12, SOC-05, ISO-04, LIC-01, LIC-02, LIC-03, LIC-04, LIC-05, LIC-06, LIC-07, LIC-08, LIC-09, SW-07, DO-02, DO-03, DO-04, TA-03. **Risk:** SR-08. **Blocker:** BL-009.

**Requirements this decision must meet:**

1. No credential, restricted marker or sensitive file type reaches the public repository or a publication target, including in intermediate commits, new branches and tags. Local checks give early feedback; an enforcement point the author cannot skip repeats them.
2. The main branch changes only through a pull request whose required checks passed on the exact head revision. No force-push, deletion or direct write, for anyone. An agent cannot approve or merge its own change, and the workflow token cannot approve pull requests.
3. Every direct and transitive dependency, delivery tool, container base image, model checkpoint and bundled asset has an inventory record with exact version, digest, source, SPDX licence expression, use and distribution. Unknown, disallowed or unreviewed reciprocal licences fail. Licence changes on upgrade and expired exceptions fail.
4. Checks are pinned and reproducible: locked dependencies with hashes, CI actions pinned by full commit identifier, scanners installed by checksum. A scan that fails, is unavailable, uses stale advisory data or does not cover a component type reports not passed, never clean.
5. A version that may be installed is identified by an immutable, signed reference; installation verifies it and records exactly what was installed; drift is detected; the previous version can be restored through the documented path.
6. Test fixtures are synthetic and allowlisted; test data, fixtures and test principals are absent from the installed product.
7. The product's publication path checks the full outgoing commit range, the target ref's classification and the destination's classification limit before approval and again before dispatch, and fails closed when a check cannot run.
8. No new CI platform, licence platform, SBOM service or paid dependency; reuse the existing Git host and established open-source scanners.

## Security, privacy, compliance and licensing impact

Applicable first-version subcontrols, their PM-V verification IDs and the controls that wait are listed in [PM-REV-026 section 2](../reviews/2026-12-25-rm07-design-package.md#2-controls-that-apply-to-this-decision). In summary this decision qualifies the first-version portions of PM-C09-01 to PM-C09-07, PM-C04-02, PM-C04-03 (delivery portion), PM-C04-05 and PM-C08-02 and PM-C08-06 (scanner coverage and fidelity for dependencies and the runner image), and supplies portions of PM-C05-05, PM-C01-04, PM-C07-03 and PM-C02-04. Release signing of distributed artifacts, protected infrastructure state, chargeable-resource safeguards, promotion across environments, real Git host publication, remediation deadlines and malware controls wait for named gates. Framework links per subcontrol are in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and are not repeated. This record claims no PCI DSS, SOC 2 or ISO/IEC 27001 compliance.

**Trust boundaries added to the ADR 0012 to ADR 0017 zones:**

| Boundary | Enforced by | What crosses it |
| --- | --- | --- |
| Author workstation to repository host | Local hooks (early feedback only); host push protection; repository rules | Commits and tags that passed the outgoing-range scan; pushes to protected refs refused |
| Pull request to main | Repository rules requiring the named checks on the head revision; owner approval for changes from the automated contributor identity | Reviewed revisions whose checks passed |
| Untrusted pull request code to CI | Hosted runners, read-only workflow token, no secrets, no `pull_request_target`, actions pinned by commit | Check results only |
| Upstream package, tool, image or model to the build | Lockfile hashes, tool checksums, image digests, model digests, inventory and licence policy | Exactly the reviewed artifacts |
| Release reference to the owner's host | Signed annotated tag verified against the allowed signer file; install manifest | The installed revision, wheel, image, model and configuration digests |
| Candidate to publication target (product) | Publication policy in the broker: range scan, ref classification, destination classification limit; ADR 0016 approval | Approved commits to `praxis/*` refs on a listed destination |

**Residual risks:**

- Local hooks can be skipped by the author. They are early feedback only; CI and host push protection repeat the check, and repository rules make CI mandatory.
- Host push protection recognizes provider token formats only; custom canaries and sensitive file types are enforced by the CI range scan before merge, not before the push reaches a feature branch on the public host. A secret pushed to a public feature branch is exposed at once; the PM-25 exposure response (revoke first) applies, and history rewriting cannot guarantee removal from forks and mirrors.
- In Solo mode the owner's own pull requests have no second human reviewer. The owner merges after all checks pass; this is recorded as a procedural limitation and every release record lists self-merged changes for the independent review required before release acceptance (BL-002).
- Hosted CI runners belong to the repository host. They receive only public source, no secrets and no non-public data; the responsibility record (D05) states this. A compromise of the host or of a pinned action could still alter check results; release checks are repeated on the owner's host before signing (D11).
- Scanners miss secrets in unusual formats and licence metadata may be wrong. Unknown licences fail; direct dependencies need a recorded human review of the actual licence text; scan coverage gaps are reported as gaps.
- The owner's signing key on the owner's computer is a single point of trust. Its loss or compromise is handled by revoking it in the allowed signer file through a reviewed change and re-signing; key custody beyond that is RM-09.

**Licensing:** delivery tools added, each with version and licence *to verify* in build task D01 under PM-33: Gitleaks (secret scanning; expected MIT), Trivy (inventory, SBOM, licence classification and vulnerability scanning; expected Apache-2.0), ruff and mypy (lint, security lint rules and type checks; expected MIT), and the Python `license-expression` library (SPDX expression evaluation; expected Apache-2.0). They are development and CI tools; Gitleaks is also installed on the owner's host as a separate program called by the product (G05, K02, K10), not linked or bundled, so its licence obligations are assessed for that use (LIC-09). The upstream binaries are used directly, not third-party wrapper actions whose terms may differ from the tool's licence (for example a wrapper that requires a licence key for organization accounts, *to verify*). GitHub Actions, secret scanning, push protection, rulesets and Dependabot are existing services of the current repository host; their availability and cost for a public repository are *to verify* in D05, and none is used for non-public data.

## Alternatives and qualification

Scored qualitatively against the [PM-14](../TECHNOLOGIES.md) selection criteria. No measurement exists, so no figure is claimed; performance entries are *to measure*.

### Secret and sensitive-file scanning across layers

| Criterion (PM-14 weight) | **S1 Gitleaks with one shared rule file at pre-commit, pre-push, CI range scan and in the product (G05, K02, K10), plus the repository host's push protection as a server-side layer (recommended)** | S2 Host push protection and secret scanning only | S3 TruffleHog in hooks, CI and product | S4 detect-secrets with the pre-commit framework |
| --- | --- | --- | --- | --- |
| Suitability (25%) | Scans staged content, commit ranges, full history, directories and standard input (modes to verify); custom rules for canaries and path-only rules for state files, keys and environment files; one policy for repository and product | Server-side, cannot be skipped by the author; provider token formats only; no custom canaries or file-type rules on a free public repository (to verify); unavailable to the product at runtime | Strong verification of live credentials; history and directory scanning | Baseline file model suited to staged changes; weaker history and range scanning |
| Security and reliability (20%) | Deterministic and testable with fixtures; enforcement by CI and host layers | Enforced by the host, opaque rules | Live verification contacts credential issuers, which the product's no-network runtime must not do | Deterministic |
| Licensing (20%) | Expected MIT (to verify); single binary called as a separate program | Host service | Expected AGPL-3.0 (to verify); reciprocal review needed before use in the product (LIC-03) | Expected Apache-2.0 (to verify) |
| Maintainability (15%) | One binary, one rule file | Nothing to maintain | One binary | Python package plus hook framework that fetches hook repositories |
| Performance (10%) | Fast on small ranges (to measure) | None locally | To measure | To measure |
| Portability (5%) | Any host, offline | One host provider only | Any | Any |
| Operating cost (5%) | None | None (to verify for public repositories) | None | None |

S1 includes the S2 layer; S2 alone cannot be the only control because it misses custom markers and cannot serve the product.

### Inventory, SBOM, licence and vulnerability checks

| Criterion (PM-14 weight) | **C1 Trivy for SBOM, licence classification and vulnerability scanning of the locked Python environment and the runner image, plus a small checked-in policy check that evaluates SPDX expressions against the PM-33 policy, the review records and exceptions (recommended)** | C2 Syft for SBOM plus Grype for vulnerabilities, with the same policy check | C3 Python-only tools: a CycloneDX exporter, pip-licenses and pip-audit | C4 ScanCode Toolkit or OSS Review Toolkit with Dependency-Track |
| --- | --- | --- | --- | --- |
| Suitability (25%) | One tool covers lockfile, installed environment and container image (uv lockfile support to verify); SPDX or CycloneDX output; offline database with timestamp for freshness checks | Same coverage with two tools from one source; SBOM feeds the vulnerability scan directly | No container image coverage; licence metadata often not SPDX | Thorough file-level licence detection; needs a server and a Java runtime (ORT) or long scans |
| Security and reliability (20%) | Deterministic; freshness and coverage reported (exact fields to verify) | Same | Advisory data from one source (to verify) | Strong; heavy operation |
| Licensing (20%) | Expected Apache-2.0 (to verify) | Expected Apache-2.0 for both (to verify) | Mixed (to verify) | Expected Apache-2.0 plus data licences (to verify) |
| Maintainability (15%) | One binary plus about 150 lines of policy check | Two binaries | Three packages, no image path | A service to operate, against PM-33 "no new licensing platform" |
| Performance (10%) | To measure | To measure | Fast | Slow (to measure) |
| Portability (5%) | Any | Any | Python only | Server |
| Operating cost (5%) | None | None | None | Server resources |

### Where enforcement runs

| Criterion (PM-14 weight) | **P1 The existing repository host: repository rules, push protection and hosted CI runners for public source, with release checks repeated on the owner's host before signing (recommended)** | P2 Checks only on the owner's host, recorded and signed by the owner | P3 Self-hosted CI runner on the owner's host | P4 A separate CI server (for example Forgejo with Woodpecker, or Jenkins) |
| --- | --- | --- | --- | --- |
| Suitability (25%) | Enforced on the path every change takes; required checks bound to the head revision | Not enforced: nothing stops a merge without the record | Enforced, but a public repository lets pull requests run code on the owner's machine | Enforced only if the repository moves there |
| Security and reliability (20%) | Untrusted code runs on disposable hosted runners with no secrets; host outage blocks merges, not work | Depends on discipline | Untrusted pull request code on the owner's host is a direct risk (PM-25 isolation) | Another internet-facing service to secure |
| Licensing (20%) | Host service, nothing distributed | Nothing new | Runner agent licence to verify | Server licences to verify |
| Maintainability (15%) | Workflow files in the repository | Scripts only | Runner upgrades and isolation | Full CI platform, against PM-27 |
| Performance (10%) | Queue time to measure | Local | Local | Local |
| Portability (5%) | Workflows are host-specific; checks are plain scripts callable anywhere | Any | Host-specific | Any |
| Operating cost (5%) | None for public repositories (to verify) | None | Owner's machine | Server |

### Release identity and installation provenance

| Criterion (PM-14 weight) | **R1 Signed annotated release tag (owner's SSH signing key, verified against a reviewed allowed-signer file), install from that tag with locked hashes, and an install manifest binding revision, wheel, image, model and configuration digests (recommended)** | R2 R1 plus build provenance attestations for a CI-built wheel and image | R3 Keyless Sigstore signing of wheels and images | R4 Trust the commit identifier without signing |
| --- | --- | --- | --- | --- |
| Suitability (25%) | Fits a first version installed only by the owner from source (OD-13); Git verifies SSH signatures natively (behaviour on the verified release to verify) | Needed when packages are distributed; nothing is distributed yet | Same as R2; adds a transparency log dependency | No proof of who marked the version ready |
| Security and reliability (20%) | Tag protected by a ruleset; signature checked at install; drift detected against the manifest | Stronger chain from source to artifact | Strong, network dependent | Weak |
| Licensing (20%) | Nothing new | Host service (to verify) | Tool licence to verify | Nothing |
| Maintainability (15%) | One key, one file | Workflow and verification steps | Tooling and identity setup | Trivial |
| Performance (10%) | Negligible | To measure | To measure | None |
| Portability (5%) | Any Git host | Host-specific attestation format | Any | Any |
| Operating cost (5%) | None | None (to verify) | None | None |

### Other choices

| Responsibility | Chosen | Alternatives compared | Reason |
| --- | --- | --- | --- |
| Local hook installation | Versioned scripts in `.githooks/`, enabled with `core.hooksPath` by a bootstrap script | pre-commit framework; lefthook | No added dependency; the framework fetches hook repositories, another supply-chain input |
| Which checks run on a pull request | Every required check on every pull request, no path filters; a change classifier only flags safeguard changes | Path-filtered check sets | Removes the misclassification risk PM-V09-06 tests for; the checks are small |
| Automated contributor identity | A separate host identity (machine account or app, whichever the host's terms allow) with write access, no administrator role and no bypass (OD-12) | Agents push with the owner's account | Lets the host enforce that the owner approves agent changes (PM-C05-05, PM-C09-07) |
| Security lint for PraxisMesh code | ruff with its security rule set enabled, plus mypy | Bandit; Semgrep; CodeQL | One Python language; ruff's rule set derives from Bandit (coverage to verify); Semgrep and CodeQL licence and edition terms need review (PM-47) and add little for one language now |
| Dependency updates | Host advisory alerts and automated update requests for pinned action commits; Python upgrades by the developer, re-reviewed through the inventory | Renovate; manual only | Reuses the host; keeps action pins current without new tooling |
| SBOM format | SPDX 2.3 JSON | CycloneDX | Matches the SPDX-based policy in PM-33; either can be produced (to verify) |
| Ref classification | `config/delivery/ref-policy.yaml` in the repository and `publication-policy.v1` in the product, both deny-by-default for unknown refs | Branch names only | PM-26: a branch name alone authorizes nothing; unknown refs never authorize promotion |
| Rule evaluation | Plain versioned YAML read by small checks | The PM-48 rules engine | RUL-01 has not selected an engine; rules move behind the same interfaces when it does |

## Decision and consequences

**Recommended:** S1 with C1, P1 and R1, a separate automated contributor identity, every check on every pull request, and a deny-by-default publication policy in the product.

**Repository bootstrap safeguards (pre-condition for executable code)**

- Delivery tools are installed by `tools/delivery/install-tools.sh` from `tools/delivery/tools.lock` (name, version, download address, SHA-256); a mismatch stops installation.
- One rule base, `config/scanner/base.toml`, holds the default credential rules, custom canary rules and path-only rules (state and plan files, private keys, keystores, environment files, credential exports). The repository file `.gitleaks.toml` extends it with an allowlist of synthetic fixtures by fingerprint; the product configuration extends it with the RM-06 patterns.
- Before any code is added, the complete history of all refs of the public repository is scanned once; a real hit triggers the PM-25 exposure response before anything else.
- Hooks: pre-commit scans staged content; pre-push scans every commit being pushed, including new branches and tags. Both are early feedback.
- Repository rules (OD-11): main requires a pull request and the named status checks on the head revision, blocks force-push and deletion, and has no bypass for status checks. A second rule set requires one approval and code owner review, with the owner allowed to merge their own pull request without approval (bypass for pull requests only; exact behaviour to verify). Release tags `v*` can be created only by the owner and cannot be moved or deleted. Push protection and secret scanning are on. The workflow token is read-only by default and cannot create or approve pull requests; only GitHub-owned actions and actions pinned by commit are allowed; first-time contributors' workflows wait for approval.

**CI**

- One workflow, `.github/workflows/ci.yml`, on pull requests and pushes to main, with `permissions: contents: read` and checkout without persisted credentials. Required jobs: `secrets` (range scan from the merge base to the head, every commit), `workflow-policy` (every `uses:` pinned to a 40-character commit, permissions declared, no `pull_request_target`, no self-hosted runner, no secrets referenced in pull request jobs), `docs` (structural crosswalk checker), and from the first dependency onward `supply-chain`, `vulnerabilities`, `quality` and `tests`. A weekly scheduled run repeats the full-history scan and the gate self-test.
- A job result is pass, fail or not run; host tests that need a fresh virtual machine are reported as not run in CI and are run on the owner's host before release.

**Inventory, licences and vulnerabilities**

- `supply-chain/policy.yaml` lists allowed SPDX identifiers (Apache-2.0, MIT, BSD-2-Clause, BSD-3-Clause and ISC, as in PM-33; any other permissive identifier is added only through a reviewed change to the policy), reciprocal identifiers that need a recorded integration and distribution review (MPL, LGPL, GPL, AGPL families) and denied categories (unknown, unlicensed, source-available, proprietary without an approved exception). An expression is allowed only when every alternative chosen is allowed.
- `supply-chain/reviews.yaml` records every direct dependency, delivery tool, base image, model checkpoint and bundled asset: name, ecosystem, exact version, digest, source address, SPDX expression, licence text reference, use (`runtime`, `development`, `tool`, `image`, `model`, `asset`, `copied_source`, `service`), distribution (`not_distributed`, `installed_separately`, `bundled`), integration (`imported`, `separate_program`, `network_service`), reviewer, date and next review. Transitive packages come from the SBOM and pass the licence policy automatically or fail.
- `supply-chain/exceptions.yaml` entries carry scope, rationale, obligations, approver, expiry; an expired exception fails.
- `tools/delivery/supply_chain.py` builds the SBOM from the locked environment and the runner image, merges lockfile hashes and image digests into exact coordinates (PM-C04-02), evaluates licences, compares licences with the previous main SBOM (a change fails until the review is updated), runs the vulnerability scan with the database timestamp checked and reports any unsupported manifest type as a coverage gap.
- Model checkpoints are inventoried like any other artifact; the model loader (B08) refuses a checkpoint whose digest has no `model` review record with the checkpoint, base model, tokenizer and adapter terms. RM-10 selects the checkpoint.

**Release and installation**

- A release is a signed annotated tag `vMAJOR.MINOR.PATCH` on a main commit whose required checks passed; the owner signs only after running the release check (`tools/delivery/release_check.py`) on their own host, which repeats the secret, supply-chain and test checks on that exact commit and writes a release record.
- `deploy/install.sh --ref <tag>` verifies the tag signature against `deploy/allowed_signers`, refuses lightweight tags, a dirty tree or any revision not equal to the tag, installs with `uv sync --frozen` from hashes, builds the wheel from that revision, records the runner image and model digests, and writes a root-owned `install-manifest.v1`. `praxis doctor` compares the running system with the manifest. Tests, fixtures and test principals are not installed.
- An upgrade keeps the previous manifest; rollback installs the previous tag and uses the migration recovery path of ADR 0014 I09.

**Product publication**

- `config/publication-policy.yaml` (`publication-policy.v1`) lists destinations with kind (`simulated` only in the first version), visibility, maximum classification, writable ref patterns (`praxis/*`) and protected ref patterns. `check_publication(candidate, destination)` scans every commit from the pinned base to the candidate, applies the path rules, denies unknown or protected target refs, denies a candidate label above the destination's limit (unknown label never reaches a public destination) and denies when the scanner is unavailable. Its result digest is part of the ADR 0016 approval subject and the check is repeated in `operation_dispatch`.

```mermaid
flowchart LR
  DEV["Author or agent identity"] --> H["Hooks: staged and outgoing scan (feedback)"]
  H --> HOST["Repository host: push protection, rules"]
  HOST --> PR["Pull request"]
  PR --> CI["CI: secrets, workflow policy, supply chain, quality, tests"]
  CI -- "all pass + owner approval for agent changes" --> MAIN["main"]
  MAIN --> RC["Release check on owner host"]
  RC --> TAG["Signed tag v*"]
  TAG --> INST["install.sh verifies tag, writes install manifest"]
  INST --> DOC["praxis doctor: drift check"]
```

**Consequences**

- No program code is merged until the bootstrap safeguards and the repository rules are in place (OD-11 working assumption); documentation work continues as today.
- The owner can no longer push directly to main; every change, including documentation, goes through a pull request with passing checks.
- Agent-written changes need the owner's approval on the host once the separate identity exists (OD-12); until then this is a procedural control recorded as such.
- Every new dependency costs a short review record; licence and SBOM evidence exist from the first dependency, not only at release.
- Release packages, published SBOMs, third-party notice bundles, build provenance attestations, artifact promotion across environments, infrastructure-as-code state protection, chargeable-resource safeguards and real Git host publication are not in the first version. Each has a trigger below and a gate in PM-REV-026 section 2; none is waived.
- ADR 0012 tasks B01, B02, B06, B08, B13 and B15, ADR 0015 task G05, ADR 0016 tasks W04 and W05 and ADR 0017 tasks K02 and K10 gain the details in PM-REV-026 section 3.

**What would change the recommendation**

| Evidence | Change |
| --- | --- |
| OD-13 answered: packages or images will be given to others | R2 build provenance attestations for CI-built artifacts, a published SBOM, a third-party notices bundle generated from the SBOM and a distribution review per component (LIC-09) move into the first version before that release |
| D06 shows Trivy cannot read the uv lockfile or the installed environment's licences reliably | C2 (Syft and Grype) behind the same `supply_chain.py` interface |
| D01 shows a Gitleaks mode the design relies on is missing (range, directory or standard input scanning) | Range scanning through `git log -p` streamed to the scanner, as RM-06 assumption 2 already allows |
| The host's rules cannot exempt the owner from approval for their own pull requests while still requiring checks | One rule set with checks only; owner approval of agent changes becomes a CI check that the approving review comes from the owner's identity |
| The host's free plan lacks push protection, rulesets or hosted runners for this repository | P2 for the missing part with the gap recorded against BL-009; release acceptance stays blocked until an enforced equivalent exists |
| A second contributor joins (OD-06) | Required approvals from a person other than the author for all changes; code owner review becomes binding for everyone |
| A hosting profile (OCI) is enabled | Infrastructure-as-code state protection, plan and apply approval, scoped workload identity through federation, chargeable-resource limits and promotion of the same artifact to that environment (DO-02, DO-04) before first use |
| Real Git host publication is enabled | Real host adapter with a repository-scoped short-lived credential, TLS validation, one-destination egress rule, push protection on the target, stronger approval confirmation (OD-08) and pull request reconciliation (ADR 0016) |
| RUL-01 selects a rules engine | Licence, ref and change classification rules move into it behind the same interfaces |

## Implementation and verification

Build tasks D01 to D13, their interfaces, dependencies, positive and negative tests and done conditions are in [PM-REV-026 section 3](../reviews/2026-12-25-rm07-design-package.md#3-build-plan). D01 to D05 are the repository bootstrap safeguards that every other package's build tasks depend on; D06 to D08 merge together with ADR 0012 task B01. Acceptance evidence maps to PM-V09-01 to PM-V09-07, PM-V04-02, PM-V04-05, PM-V08-02, PM-V08-06 and the first-version portions of the other PM-V IDs in section 2. No task has run; no test result or measurement exists.

Before approval: the owner's answers to OD-11, OD-12 and OD-13 in [PM-49](../OWNER_DECISIONS.md), approval of ADR 0012 or an equivalent topology decision, independent review of this record, and the RM-08 gates for affected ADR approval recorded in [PM-46](../REMEDIATION_BLOCKERS.md) (BL-004 to BL-008). BL-009 stays open until D05 evidence is independently reviewed and remains a gate for product launch and protected release acceptance.

## Related documentation

- [Secure CI/CD and repository data loss prevention](../SECURE_CICD.md)
- [Environment and branch governance](../ENVIRONMENT_BRANCH_GOVERNANCE.md)
- [Open-source licensing by design](../LICENSE_GOVERNANCE.md)
- [Technology-aware security](../TECHNOLOGY_AWARE_SECURITY.md)
- [Control implementation design](../CONTROL_IMPLEMENTATION_DESIGN.md)
- [ADR 0012](0012-minimal-single-host-topology.md), [ADR 0015](0015-governed-agent-execution-tool-model-access.md), [ADR 0016](0016-task-state-approval-effect-reconciliation.md), [ADR 0017](0017-knowledge-integrity-data-lifecycle.md)
- [Owner decisions](../OWNER_DECISIONS.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-07 secure delivery, licensing and supply-chain decision; unreviewed |
