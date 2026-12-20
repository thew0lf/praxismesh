# PraxisMesh — Technology-Aware Security by Design

**Document type:** Architecture requirements and engineering guidance  
**Status:** Proposed architecture; scanner selections subject to validation  
**Project:** PraxisMesh  
**Project license:** Apache-2.0


| Document control | Value |
| --- | --- |
| Identifier | PM-47 |
| Revision | 0.1 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Backlog; user-provided proposed architecture; selection and verification pending |
| Requirement | PM-R27 |
| Backlog issue | [#1](https://github.com/thew0lf/praxismesh/issues/1) |

## 1. Purpose

PraxisMesh shall provide a technology-aware security scanning architecture that automatically identifies the languages, frameworks, dependencies, infrastructure, and deployment technologies present in a project and applies appropriate security controls.

No single security scanner provides comprehensive coverage across every technology or security category. Semgrep is a candidate integration, not a mandatory or exclusive scanning engine. The platform shall support interchangeable and complementary scanners through a consistent integration contract.

This architecture complements the existing **Compliance by Design** and **Secure Communication by Design** principles. Core security controls shall be available across Solo, Team, and Enterprise operating modes, including supported local, on-premises, OCI, AWS, GCP, and Azure deployments.

## 2. Candidate security scanner matrix

The following tools are candidates, not approved dependencies or guarantees of current feature coverage. Validate supported languages, versions, rulesets, maintenance status, licensing, deployment requirements, and offline capabilities before adoption. Some listed tools are quality or configuration validators that supplement dedicated security scanners.

### 2.1 Application and language security

| Language / framework | Source code security and complementary static checks | Dependency security |
|---|---|---|
| Python | Semgrep, Bandit | pip-audit, OSV-Scanner |
| JavaScript | Semgrep, ESLint security plugin | npm audit, OSV-Scanner |
| TypeScript | Semgrep, CodeQL | npm audit, OSV-Scanner |
| React / Next.js | Semgrep framework-specific rules | npm audit |
| PHP / Symfony | Semgrep, Psalm taint analysis | Composer Audit |
| Go | Semgrep, gosec | govulncheck |
| Rust | Semgrep where supported, Clippy security-related checks | cargo-audit, cargo-deny |
| Java / Spring | Semgrep, SpotBugs with Find Security Bugs | OWASP Dependency-Check |
| C# / .NET | Semgrep, CodeQL, Security Code Scan (subject to maintenance review) | NuGet Audit |
| C / C++ | CodeQL, Flawfinder, Clang Static Analyzer | OSV-Scanner for supported ecosystems and manifests |
| Ruby / Rails | Brakeman, Semgrep | bundler-audit |
| Kotlin | Semgrep, Detekt security-related rules | OWASP Dependency-Check |
| Swift | Semgrep, CodeQL where supported | Supported package and vulnerability scanners |
| Bash / shell | ShellCheck, Semgrep | Not generally applicable; assess external tools and packages separately |
| PowerShell | PSScriptAnalyzer security rules | Module-specific checks |

### 2.2 DevOps and infrastructure security

| Technology | Candidate integrations |
|---|---|
| Terraform / OpenTofu | Checkov, Trivy, Terrascan (maintenance review required) |
| Dockerfiles | Hadolint, Checkov, Trivy |
| Container images | Trivy, Grype |
| Kubernetes | Kubescape, Checkov, Trivy |
| Helm | Checkov, Trivy, KubeLinter |
| AWS | Prowler, ScoutSuite |
| Azure | Prowler, ScoutSuite |
| Google Cloud | Prowler, ScoutSuite |
| OCI | ScoutSuite, subject to provider coverage validation |
| Ansible | ansible-lint, Checkov where applicable |
| GitHub Actions | zizmor, actionlint |
| Jenkins | Semgrep custom rules, configuration and plugin security checks |
| Linux servers | Lynis, OpenSCAP |
| APIs | OWASP ZAP, Schemathesis, Spectral |

### 2.3 Cross-technology security controls

| Security category | Candidate integrations |
|---|---|
| Secrets detection | Gitleaks, TruffleHog |
| Software composition and vulnerability analysis (SCA) | Trivy, OSV-Scanner |
| Software Bill of Materials (SBOM) | Syft, Trivy |
| License compliance | ScanCode Toolkit, OSS Review Toolkit (ORT) |
| Dynamic application security testing (DAST) | OWASP ZAP |
| Artifact signing and verification | Cosign |
| Supply chain integrity and provenance | in-toto, Sigstore |
| Policy as code | OPA, Conftest |
| Malware detection | ClamAV |
| AI/LLM security testing | Garak, PyRIT |

Cross-technology controls shall be evaluated for applicability to each project. For example, DAST requires a suitable running target and authorization, while container scanning requires a container artifact. License checks and SBOM generation depend on identifiable dependencies and artifacts.

## 3. Reference architecture

```mermaid
flowchart TD
    A[Repository and artifact discovery] --> B[Technology detection engine]
    B --> C[Security profile and policy selection]
    C --> D[Scanner orchestration]
    D --> E[Language and framework scanners]
    D --> F[Infrastructure and cloud scanners]
    D --> G[Cross-technology security scanners]
    E --> H[Unified security findings]
    F --> H
    G --> H
    H --> I[Deterministic policy evaluation]
    H --> J[AI-assisted review and remediation]
    I --> K[Security gates and audit evidence]
    J --> L[Advisory findings and proposed fixes]
    L --> M[Review and deterministic revalidation]
    M --> H
```

### 3.1 Repository and technology discovery

Detect technologies using evidence such as source extensions, manifests, lockfiles, framework configuration, build definitions, infrastructure files, container definitions, workflow files, and deployable artifacts.

Support polyglot repositories, monorepos, multiple versions of the same language, and independent application and infrastructure components. Permit explicit configuration to supplement detection. Report unidentified technologies and unsupported security coverage rather than silently skipping them.

### 3.2 Security profiles

Select scanner integrations and rulesets according to detected technologies, risk, artifact types, operating environment, and applicable organizational policy. Profiles shall distinguish required checks from supplemental checks and record why each integration was selected or skipped.

### 3.3 Scanner integration contract

Each integration shall expose a consistent contract for:

- Scanner identity, version, licensing, and capabilities.
- Supported technologies, input types, and output formats.
- Execution requirements, configuration, and permissions.
- Rule and vulnerability database versions where available.
- Scan status, errors, coverage limitations, and normalized results.
- Offline capability, network requirements, and data-handling behavior.

Run scanners with least privilege and appropriate isolation, resource limits, timeouts, and controlled network access. Treat repository content and scanner output as untrusted data. Do not expose credentials or sensitive findings to unauthorized parties or external services.

## 4. Mandatory engineering requirements

| ID | Requirement |
|---|---|
| SEC-001 | Automatically detect languages, frameworks, package ecosystems, infrastructure, and artifact types. |
| SEC-002 | Support pluggable, versioned, interchangeable scanner integrations without coupling the platform to one vendor. |
| SEC-003 | Select appropriate technology-specific security profiles and rulesets. |
| SEC-004 | Support polyglot repositories and monorepos with component-level coverage reporting. |
| SEC-005 | Execute deterministic security checks and evaluate enforcement policy independently of AI availability. |
| SEC-006 | Support optional AI-assisted findings explanation, remediation, and regression analysis without allowing AI to override security gates. |
| SEC-007 | Normalize findings using SARIF-compatible representations and CWE, CVE, CVSS, or other identifiers where applicable. |
| SEC-008 | Deduplicate findings while preserving scanner provenance, original severity, and supporting evidence. |
| SEC-009 | Provide configurable, centrally defined security gates with explicit handling of failures, missing coverage, and exceptions. |
| SEC-010 | Produce auditable scan records, policy decisions, exception approvals, and remediation evidence. |
| SEC-011 | Validate scanner, SDK, ruleset, database, dependency, and redistribution licensing before integration or distribution. |
| SEC-012 | Support local and offline scanning where technically feasible; report vulnerability database freshness and connectivity limitations. |
| SEC-013 | Make core security capabilities available across Solo, Team, and Enterprise modes. |
| SEC-014 | Support consistent security policies across local, on-premises, OCI, AWS, GCP, and Azure environments, with provider-specific coverage explicitly documented. |
| SEC-015 | Integrate with pre-commit checks, CI pipelines, pull requests, release gates, scheduled rescans, and deployment validation as applicable. |
| SEC-016 | Protect source code, secrets, scan artifacts, and security findings using least privilege, encryption, isolation, and configurable retention. |
| SEC-017 | Prevent failed, unavailable, or incomplete mandatory scans from being reported as passing. |
| SEC-018 | Track exceptions with scope, justification, approval, expiration, and compensating controls. |

## 5. Security gates and execution lifecycle

| Stage | Recommended security checks |
|---|---|
| Local development / pre-commit | Targeted secrets detection, fast static checks, relevant policy validation |
| Pull request | Technology-specific SAST, dependency analysis, secrets, IaC checks, changed-component coverage |
| Build | Artifact vulnerability scanning, SBOM generation, dependency and license checks |
| Release | Full applicable policy evaluation, evidence collection, artifact signing and provenance verification |
| Deployment | Environment-specific configuration checks, artifact verification, authorized dynamic testing where appropriate |
| Continuous operations | Scheduled vulnerability rescans, cloud posture assessment, exception expiry and remediation tracking |

Policy decisions must distinguish passed, failed, incomplete, unsupported, not applicable, and execution-error outcomes. Required checks that cannot be completed shall block the relevant protected gate unless an authorized, documented exception permits continuation. Policies should consider severity, exploitability, exposure, asset criticality, and applicable compliance requirements rather than scanner severity alone.

## 6. AI-assisted security review

AI may contextualize findings, explain risks, propose patches, correlate findings, identify potential regressions, and recommend additional testing. AI-generated findings and changes shall be identified as such and subject to review and deterministic validation. An AI model shall not suppress, waive, or override required security checks or independently approve exceptions.

The security engine shall remain functional without an AI model or external AI service. External model use must respect project data-handling policies and explicit authorization.

## 7. Compliance by Design

The platform shall support evidence collection and configurable control mappings for PCI DSS, SOC 2 Type II readiness, and ISO/IEC 27001. Security scanning is one component of these frameworks; scanner results alone do not establish compliance, certification, or successful audit outcomes.

Evidence should include scan scope, artifact or commit identifiers, scanner and ruleset versions, database freshness, timestamps, policy versions, results, authorized exceptions, remediation status, and approvals. Preserve evidence integrity, access controls, and configurable retention.

## 8. Apache-2.0 and third-party licensing

PraxisMesh is an Apache-2.0 project. Do not assume that a tool, its rulesets, its commercial features, or its vulnerability data share the same license. Evaluate each independently, including transitive dependencies, distribution rights, usage restrictions, and required attribution.

Prefer permissively licensed integrations where they satisfy engineering and security requirements. Where a tool is separately installed or invoked, assess the actual integration and distribution model; a separate executable or plugin boundary does not automatically resolve licensing obligations.

Commercial or restricted capabilities, including applicable CodeQL and Semgrep features, must not be treated as universally free, open-source, or redistributable. Maintain third-party notices and obtain appropriate licensing review before shipping integrations. Offer alternatives where restrictions prevent intended use.

## 9. Acceptance criteria

- A repository containing Python, TypeScript, and Terraform selects relevant profiles for all three technologies and reports their individual coverage.
- A newly introduced supported technology can be scanned through an integration without modifying the core orchestration engine.
- A required scanner failure results in an incomplete or failed protected gate, never a false pass.
- An unavailable AI service does not prevent deterministic security scanning or enforcement.
- Duplicate findings retain original tool provenance after normalization.
- Offline operation clearly reports stale or missing vulnerability data and applies the configured policy.
- An expired exception cannot silently permit a release.
- Core security controls are accessible in Solo, Team, and Enterprise deployments.
- Distributed scanner components and rulesets pass licensing and security review before release.

## 10. Architectural decision

Adopt **Technology-Aware Security by Design** as a core PraxisMesh architectural principle. Implement a vendor-neutral, deterministic security scanning engine with extensible technology-specific profiles, unified findings, policy enforcement, and audit evidence. Treat Semgrep and every other named tool as candidate integrations, not mandatory dependencies.

Before implementation, validate the candidate scanner matrix against current official documentation and licenses, select an initial supported technology set, and document scanner-specific limitations and approved integration decisions in architecture decision records.

## 11. Backlog and delivery traceability

The original proposal, all 18 SEC requirements, candidate matrix and acceptance criteria are retained above. This addition records planning, not implementation or technology approval. Apply the existing project responsibility boundary: only authorized repositories, project resources and integration surfaces; not enterprise-wide scanning or administration. Reuse existing CI and qualified scanners; no separate scanning platform is mandatory. No exception may waive an applicable mandatory control, even where section 5 permits an authorized exception. Required safeguards are not deferred; advanced adapters and expanded catalog coverage are incremental.

| Milestone | Scope | Requirement trace | Target |
| --- | --- | --- | --- |
| TAS-01 | Discovery, scanner contract, policy, control and license design | SEC-001–SEC-018 | Architecture; before affected ADR approval, RM-08/RM-04/RM-07 |
| TAS-02 | Minimum qualified existing tools for initial polyglot software and DevOps workflows; deterministic checks independent of AI | SEC-001–SEC-006, SEC-009, SEC-011–SEC-017 | Basic package phases 1–5 |
| TAS-03 | Normalized findings, provenance, audit, offline freshness, failure handling and exception enforcement | SEC-007–SEC-012, SEC-015–SEC-018 | Before affected release acceptance; RM-09/RM-11 |
| TAS-04 | Additional language/provider adapters and authorized cloud/dynamic scans | SEC-001–SEC-004, SEC-012–SEC-016 | Incremental after baseline qualification, unless required by applicable controls |

Map each requirement to controls, tests, accountable owners and evidence before affected ADR approval. Exact tools, versions, licenses and supported scope require validation. No delivery date or named implementation owner has been assigned. RM-08 and its open blockers remain active. Existing finding and risk IDs and dispositions are unchanged.

## Related documentation

[Requirements traceability](TRACEABILITY.md), [Delivery scope](DELIVERY_SCOPE.md), [Repository onboarding](REPOSITORY_ONBOARDING.md), [Secure CI/CD](SECURE_CICD.md), [Control register](CONTROL_REGISTER.md), [Control design](CONTROL_IMPLEMENTATION_DESIGN.md), [Licensing](LICENSE_GOVERNANCE.md), [Remediation plan](REMEDIATION_PLAN.md), [Roadmap](../ROADMAP.md).

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Preserved user-provided specification; added backlog traceability and scope guardrails |
