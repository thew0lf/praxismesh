# Compliance by Design

**GGCLTMGT · Revision 0.1 · 2026-12-20 · Architecture baseline; implementation pending**

Applicable PCI DSS, SOC 2 and ISO/IEC 27001 alignment across all modes and providers. Establish actual scope and framework versions; provider attestations do not establish application compliance. PCI applicability depends on cardholder data and security impact. No cardholder data by default.

| Control theme | Evidence |
| --- | --- |
| Access | MFA, scoped grants, reviews, denied-access tests |
| Data protection | Classification, encryption, retention, keys, transfer controls |
| Secure development | Reviews, automated tests, SBOM, signatures, remediation |
| Risk and incidents | Threat model, register, response and exercises |
| Availability | Monitoring, restore tests, change control |
| Suppliers/models | Provider scope, allowlists, terms and approvals |
| Audit | Attributable records, evidence provenance and retention |

Evidence records include framework/version, control ID, applicability, owner, implementation, test/evidence hash, timestamp, status and exceptions. OPA/Conftest and scanners supplement human operational evidence.

Acceptance: verified framework-specific crosswalk and independent review before compliance claims. No certification or attestation is claimed.
