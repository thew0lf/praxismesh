# PCI DSS v4.0.1 Implementation Matrix

| Document control | Value |
| --- | --- |
| Identifier | PM-40 |
| Revision | 0.7 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Initial planning baseline; scope, authoritative verification and implementation pending |

## Source acquisition

A readable [PCI SSC v4.0.1 June 2024 copy](https://www.middlebury.edu/sites/default/files/2025-01/PCI-DSS-v4_0_1.pdf) hosted by Middlebury College was retrieved on 2026-12-20 (397 pages; cover verified). The direct publisher endpoint still fails. Cross-check the edition and changes with PCI SSC; individual requirement ID, condition and test procedure reconciliation remains active (BL-004/BL-008 in [PM-46](REMEDIATION_BLOCKERS.md)).

## Scope and validation

Initial row-level planning index for requirements 1–12, with proposed shared controls. The draft numbering is provisional and has not been reconciled to the authoritative standard; reconcile each ID, testing procedure, condition and cadence against [PCI SSC v4.0.1](https://www.pcisecuritystandards.org/document_library/) before approval. Include applicable appendices A1–A3 and any nested or omitted IDs in the authoritative reconciliation; this is not an exhaustive verified assessment. Assess actual CDE influence, segmentation, provider responsibility and applicability; no blanket exclusions for Solo or account-data avoidance. Complete per-row fields from [PM-39](CONTROL_REGISTER.md), including named owner, test ID, evidence, cadence and ADR. All rows are unverified.

| Subrequirement | Proposed control | Proposed implementation / next step | Applicability and status |
| --- | --- | --- | --- |
| 1.1.1 | PM-C01, PM-C03 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.1.2 | PM-C01, PM-C03 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.2.1 | PM-C03, PM-C04 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.2.2 | PM-C03, PM-C09 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.2.3 | PM-C01, PM-C03 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.2.4 | PM-C01, PM-C06 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.2.5 | PM-C03, PM-C04 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.2.6 | PM-C03, PM-C07 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.2.7 | PM-C03, PM-C04, PM-C10 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.2.8 | PM-C04, PM-C09 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.3.1 | PM-C03 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.3.2 | PM-C03, PM-C07 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.3.3 | PM-C03, PM-C14 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.4.1 | PM-C03 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.4.2 | PM-C03 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.4.3 | PM-C03 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.4.4 | PM-C03, PM-C06 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.4.5 | PM-C03, PM-C06, PM-C10 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 1.5.1 | PM-C03, PM-C04, PM-C08, PM-C14 | [Detailed design and test](#requirement-1-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 2.1.1 | PM-C01, PM-C04 | [Detailed design and test](#requirement-2-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 2.1.2 | PM-C01, PM-C04 | [Detailed design and test](#requirement-2-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 2.2.1 | PM-C04, PM-C08, PM-C09 | [Detailed design and test](#requirement-2-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 2.2.2 | PM-C04, PM-C05, PM-C07 | [Detailed design and test](#requirement-2-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 2.2.3 | PM-C03, PM-C04 | [Detailed design and test](#requirement-2-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 2.2.4 | PM-C03, PM-C04 | [Detailed design and test](#requirement-2-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 2.2.5 | PM-C04, PM-C07 | [Detailed design and test](#requirement-2-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 2.2.6 | PM-C04, PM-C05, PM-C08 | [Detailed design and test](#requirement-2-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 2.2.7 | PM-C05, PM-C07 | [Detailed design and test](#requirement-2-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 2.3.1 | PM-C04, PM-C07, PM-C14 | [Detailed design and test](#requirement-2-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 2.3.2 | PM-C05, PM-C07, PM-C12, PM-C14 | [Detailed design and test](#requirement-2-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.1.1 | PM-C01, PM-C06, PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.1.2 | PM-C01, PM-C06, PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.2.1 | PM-C06, PM-C10, PM-C12, PM-C13 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.3.1 | PM-C06, PM-C12 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.3.1.1 | PM-C06, PM-C12 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.3.1.2 | PM-C06, PM-C12 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.3.1.3 | PM-C06, PM-C12 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.3.2 | PM-C06, PM-C07, PM-C12 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.3.3 | PM-C01, PM-C06, PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.4.1 | PM-C05, PM-C06, PM-C10 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.4.2 | PM-C03, PM-C05, PM-C06 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.5.1 | PM-C06, PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.5.1.1 | PM-C06, PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.5.1.2 | PM-C06, PM-C07, PM-C13 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.5.1.3 | PM-C05, PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.6.1 | PM-C05, PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.6.1.1 | PM-C01, PM-C04, PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.6.1.2 | PM-C05, PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.6.1.3 | PM-C05, PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.6.1.4 | PM-C04, PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.7.1 | PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.7.2 | PM-C05, PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.7.3 | PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.7.4 | PM-C07, PM-C10 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.7.5 | PM-C07, PM-C12, PM-C13 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.7.6 | PM-C05, PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.7.7 | PM-C05, PM-C07, PM-C09 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.7.8 | PM-C01, PM-C05, PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 3.7.9 | PM-C02, PM-C07 | [Detailed design and test](#requirement-3-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 4.1.1 | PM-C01, PM-C06, PM-C07 | [Detailed design and test](#requirement-4-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 4.1.2 | PM-C01, PM-C07 | [Detailed design and test](#requirement-4-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 4.2.1 | PM-C03, PM-C06, PM-C07 | [Detailed design and test](#requirement-4-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 4.2.1.1 | PM-C04, PM-C07, PM-C10 | [Detailed design and test](#requirement-4-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 4.2.1.2 | PM-C03, PM-C07, PM-C14 | [Detailed design and test](#requirement-4-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 4.2.2 | PM-C06, PM-C07, PM-C16 | [Detailed design and test](#requirement-4-source-reconciliation) | Source reviewed; formal applicability pending; design proposed |
| 5.1.1 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 5.1.2 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 5.2.1 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 5.2.2 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 5.2.3 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 5.2.3.1 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 5.3.1 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 5.3.2 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 5.3.2.1 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 5.3.3 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 5.3.4 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 5.3.5 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 5.4.1 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 6.1.1 | PM-C09 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 6.1.2 | PM-C09 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 6.2.1 | PM-C09 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 6.2.2 | PM-C09 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 6.2.3 | PM-C09 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 6.2.3.1 | PM-C09 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 6.2.4 | PM-C09 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 6.3.1 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 6.3.2 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 6.3.3 | PM-C08 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 6.4.1 | PM-C09 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 6.4.2 | PM-C09 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 6.4.3 | PM-C09 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 6.5.1 | PM-C09 | Review change reason, security impact, approval, qualification and recovery before promotion. | Pending scope and source validation |
| 6.5.2 | PM-C01 | Reassess scope and affected controls after significant changes; update inventories and evidence. | Pending scope and source validation |
| 6.5.3 | PM-C03 | Separate actual production and preproduction identity, networks, secrets and data. | Pending scope and source validation |
| 6.5.4 | PM-C05 | Enforce role accountability and independent approved release; no agent self-approval. | Pending scope and source validation |
| 6.5.5 | PM-C06 | Reject real PAN in ordinary engineering; synthetic fixtures; verify scope separately. | Pending scope and source validation |
| 6.5.6 | PM-C09 | Verify production package and runtime contain no applicable test data or test accounts. | Pending scope and source validation |
| 7.1.1 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 7.1.2 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 7.2.1 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 7.2.2 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 7.2.3 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 7.2.4 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 7.2.5 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 7.2.5.1 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 7.2.6 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 7.3.1 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 7.3.2 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 7.3.3 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.1.1 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.1.2 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.2.1 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.2.2 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.2.3 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.2.4 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.2.5 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.2.6 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.2.7 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.2.8 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.3.1 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.3.2 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.3.3 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.3.4 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.3.5 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.3.6 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.3.7 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.3.8 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.3.9 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.3.10 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.3.10.1 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.3.11 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.4.1 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.4.2 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.4.3 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.5.1 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.6.1 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.6.2 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 8.6.3 | PM-C05 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.1.1 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.1.2 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.2.1 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.2.1.1 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.2.2 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.2.3 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.2.4 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.3.1 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.3.1.1 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.3.2 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.3.3 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.3.4 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.4.1 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.4.1.1 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.4.1.2 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.4.2 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.4.3 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.4.4 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.4.5 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.4.5.1 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.4.6 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.4.7 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.5.1 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.5.1.1 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.5.1.2 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.5.1.2.1 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 9.5.1.3 | PM-C14 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.1.1 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.1.2 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.2.1 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.2.1.1 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.2.1.2 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.2.1.3 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.2.1.4 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.2.1.5 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.2.1.6 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.2.1.7 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.2.2 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.3.1 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.3.2 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.3.3 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.3.4 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.4.1 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.4.1.1 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.4.2 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.4.2.1 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.4.3 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.5.1 | PM-C10 | Set scoped log retention and access per authoritative requirement; test availability. | Pending scope and source validation |
| 10.6.1 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.6.2 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.6.3 | PM-C10 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.7.1 | PM-C12 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.7.2 | PM-C12 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 10.7.3 | PM-C12 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.1.1 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.1.2 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.2.1 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.2.2 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.3.1 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.3.1.1 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.3.1.2 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.3.1.3 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.3.2 | PM-C11 | Use qualified ASV where required; retain passing scan and remediation evidence. | Pending scope and source validation |
| 11.3.2.1 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.4.1 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.4.2 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.4.3 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.4.4 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.4.5 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.4.6 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.4.7 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.5.1 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.5.1.1 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.5.2 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 11.6.1 | PM-C11 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.1.1 | PM-C01 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.1.2 | PM-C01 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.1.3 | PM-C01 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.1.4 | PM-C01 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.2.1 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.3.1 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.3.2 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.3.3 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.3.4 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.4.1 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.4.2 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.4.2.1 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.5.1 | PM-C01 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.5.2 | PM-C01 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.5.2.1 | PM-C01 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.5.3 | PM-C01 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.6.1 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.6.2 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.6.3 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.6.3.1 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.6.3.2 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.7.1 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.8.1 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.8.2 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.8.3 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.8.4 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.8.5 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.9.1 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.9.2 | PM-C02 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.10.1 | PM-C12 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.10.2 | PM-C12 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.10.3 | PM-C12 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.10.4 | PM-C12 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.10.4.1 | PM-C12 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.10.5 | PM-C12 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.10.6 | PM-C12 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 12.10.7 | PM-C12 | Quarantine accidental PAN exposure, restrict access, investigate and prevent recurrence. | Pending scope and source validation |

## Requirement 1 source reconciliation

Author-level review of the 19 individual IDs in Requirement 1 of PCI SSC v4.0.1 (June 2024), [source copy](https://www.middlebury.edu/sites/default/files/2025-01/PCI-DSS-v4_0_1.pdf), printed pages 40–60 (PDF pages 44–64, one-based). The source table and test-procedure columns were inspected via extracted text; cover and one representative table were visually checked. All 19 existing IDs matched; no additional ID found in the reviewed subsections 1.1–1.5. Publisher byte identity and independent completeness check remain pending. The table below is original PraxisMesh engineering design, not reproduced normative text or official assessment procedures. All formal applicability decisions are **pending** actual deployment/CDE influence. Baseline entries are proposed project requirements or explicit condition assessments; no scope exemption is approved. Roles are proposed and actual accountable individuals, ADRs, technologies and evidence remain pending. Verify the complete source testing procedures and applicable notes at independent assessment; these acceptance intents do not replace them. All tests not run.

| ID / printed page | Proposed control design | Formal applicability | Engineering baseline / rationale | Proposed responsible role (project-side; provider/shared evidence as needed) | Implementation and trigger | Stable verification intent and acceptance evidence |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1.1 / 40 | PM-C01-01, PM-C03-01 | Pending | Required: documented project network governance | Operator / platform | Maintain versioned network rules and operational runbook; review after changes and periodically; show current deployed settings and acknowledgement. | PM-VPCI-1-1-1: Review runbook history, execution record, operator acknowledgement and configuration match. |
| 1.1.2 / 41 | PM-C01-01, PM-C03-01 | Pending | Required: accountable network operations | Operator / platform | Assign network change, review and incident responsibilities; record named acceptance before deployment; update on role change. | PM-VPCI-1-1-2: Inspect assignment and interview/confirm responsible personnel understand duties. |
| 1.2.1 / 42 | PM-C03-01, PM-C04-01 | Pending | Required: controlled project network configurations | Platform / security | Version network policy and allowed flows; compare deployed settings to approved baseline at provision/change. | PM-VPCI-1-2-1: Compare policy and live configuration; synthetic unauthorized rule must trigger drift. |
| 1.2.2 / 43 | PM-C03-01, PM-C09-01 | Pending | Required: prevent unauthorized network change | Platform / release | Route network/IaC changes through reviewed plans and action-bound approvals; reconcile actual changes with approvals every change. | PM-VPCI-1-2-2: Submit unapproved network change and confirm denial; correlate actual rule change with authorized ticket/digest. |
| 1.2.3 / 44–45 | PM-C01-01, PM-C03-01 | Pending | Required: trust boundary inventory | Platform / security | Document project network boundary, wireless and external dependencies where present; update on topology change; CDE connections scoped explicitly. | PM-VPCI-1-2-3: Compare architecture topology with actual routes, security groups and connections; flag unknown path. |
| 1.2.4 / 45–46 | PM-C01-01, PM-C06-01 | Pending | Required: project data-flow visibility; account-data flow specifics conditional | Privacy / platform | Map project source, model, database, logs, artifacts, backup and external flows; account-data scope documented without ingesting real PAN; update on change. | PM-VPCI-1-2-4: Trace synthetic classified canary through allowed paths, compare to diagram and identify unauthorized destination. |
| 1.2.5 / 47 | PM-C03-01, PM-C04-01 | Pending | Required: minimal authorized service exposure | Platform / security | Keep approved project endpoint/port/protocol inventory with purpose and approval; verify deployed listeners/rules at change. | PM-VPCI-1-2-5: Compare exposed listeners and allow rules to inventory; unknown entries fail protected validation. |
| 1.2.6 / 48 | PM-C03-01, PM-C07-01 | Pending | Required risk evaluation; compensating protections conditional on insecure protocols | Platform / security | Prefer secure transport; reject insecure protocol by default; document unavoidable scoped exception and mitigation before use; review at change/expiry. | PM-VPCI-1-2-6: Attempt unapproved insecure connection; verify allowed exception's actual compensating protection and expiration. |
| 1.2.7 / 49 | PM-C03-01, PM-C04-01, PM-C10-01 | Pending | Required: periodic project rule review | Platform / security | Schedule network rule review at most six months apart, and after material changes as internal baseline; record purpose, owner, approval and removal of obsolete rules. | PM-VPCI-1-2-7: Inspect review history and changed rules; simulate overdue review and unjustified access escalation. |
| 1.2.8 / 50 | PM-C04-01, PM-C09-01 | Pending | Required: protect network configuration and prevent drift | Platform / release | Protect Git/IaC state/configuration with scoped access and approved writes; compare stored desired configuration to active version; review at change and scheduled drift checks. | PM-VPCI-1-2-8: Unauthorized config edit denied; unexpected active rule or stale configuration detected. |
| 1.3.1 / 51 | PM-C03-01 | Pending | Required project ingress restriction; CDE-specific application conditional | Platform / security | Deny project ingress unless explicit approved source/destination and service; CDE access requires separately authorized isolated engagement. | PM-VPCI-1-3-1: Test approved and disallowed inbound flows, including direct access to protected stores; compare active rules. |
| 1.3.2 / 52 | PM-C03-01, PM-C07-01 | Pending | Required project egress restriction; CDE-specific application conditional | Platform / security | Restrict runner and service egress to explicitly approved destinations; prevent unauthorized model/tool transfer; apply on task launch and rule change. | PM-VPCI-1-3-2: Approved route succeeds; unauthorized outbound destination and policy bypass fail with audit record. |
| 1.3.3 / 53 | PM-C03-01, PM-C14-01 | Pending | Required where project wireless-to-protected boundary exists; otherwise document absence | Platform / operator | Do not assume local Wi-Fi is trusted; inventory paths and enforce isolated access to protected resources; assess client CDE separately. | PM-VPCI-1-3-3: Verify wireless-to-protected reachability denied except explicit authorized path, or evidence absence of such a boundary. |
| 1.4.1 / 54 | PM-C03-01 | Pending | Required wherever project crosses a trust boundary | Platform / security | Install appropriate project-side network enforcement at trust boundaries; qualify host/cloud native controls before use. | PM-VPCI-1-4-1: Compare boundary map with actual enforcement; unauthorized cross-boundary connection fails. |
| 1.4.2 / 55 | PM-C03-01 | Pending | Required: restrict public ingress | Platform / security | Expose only approved public services; use state-aware return path handling or validated equivalent; deny other unsolicited inbound connections. | PM-VPCI-1-4-2: Authorized endpoint and established reply work; unsolicited connection to private component fails. |
| 1.4.3 / 56 | PM-C03-01 | Pending | Required where source-address trust boundary exists | Platform / security | Qualify provider/host anti-spoofing controls and do not treat client-supplied forwarding headers as trusted identity; document actual enforcement. | PM-VPCI-1-4-3: In isolated test or approved provider conformance check, forged network source is rejected; untrusted forwarded header cannot alter authorization. |
| 1.4.4 / 57 | PM-C03-01, PM-C06-01 | Pending | Required baseline for sensitive stores; CHD-storage condition assessed separately | Platform / privacy | Keep project database, artifact, knowledge and audit stores non-public; real account data excluded from ordinary workflow; assess any CDE-influencing path. | PM-VPCI-1-4-4: External direct connection denied; approved private service path succeeds; inventory confirms no authorized real CHD storage in basic scope. |
| 1.4.5 / 58 | PM-C03-01, PM-C06-01, PM-C10-01 | Pending | Required: protect sensitive topology disclosure | Platform / security | Restrict network diagrams, internal addressing and routing evidence to authorized project actors; redact public errors/artifacts. | PM-VPCI-1-4-5: Unauthorized export/view denied; synthetic internal address in public diagnostic output blocked/redacted. |
| 1.5.1 / 59–60 | PM-C03-01, PM-C04-01, PM-C08-01, PM-C14-01 | Pending | Required device risk controls; dual-connected CDE condition assessed separately | Operator / security | Require appropriate hardened and actively enforced device controls for authorized sensitive access; prevent unapproved modification; documented time-bound approved exceptions only. | PM-VPCI-1-5-1: Check device posture and active controls; reject unapproved device/disabled safeguard; verify expiry and approval records. |

For each verification record retain configuration/policy revision, scope, actor, actual result, redacted evidence, date, exceptions and independent reviewer under PM-45. Project-side verification of external network, endpoint and identity services is required; no provider-wide administration or assumed provider assurance. No affected ADR approval or release on unverified mandatory gaps.

## Requirement 2 source reconciliation

Author-level review of 11 individual IDs in PCI SSC v4.0.1 Requirement 2, printed pages 62–73 (PDF pages 66–77, one-based), using the linked source copy. Existing IDs matched the reviewed subsections 2.1–2.3. Source text and test procedures inspected, with page 64 visually checked. Proposed project controls and verification intents below are original design, not normative text or a substitute for the official procedures. Formal applicability pending actual scope for every row; baseline relevance separately identified. Roles proposed; named owners, actual technology, ADR references, evidence and independent verification pending. No tests run. The stricter project hardening gate before production connectivity is a proposed internal standard, not a claim that PCI wording requires exactly that timing.

| ID / printed page | Proposed control design | Formal applicability | Engineering baseline / rationale | Proposed responsible role (project-side; provider/shared evidence as needed) | Implementation and trigger | Stable verification intent and acceptance evidence |
| --- | --- | --- | --- | --- | --- | --- |
| 2.1.1 / 62 | PM-C01-01, PM-C04-01 | Pending | Required: maintained project hardening policy | Operator / platform | Version hardening standards and configuration procedures; review at changes and on a scheduled basis, communicate to affected contributors. | PM-VPCI-2-1-1: Inspect current standards, revision history, acknowledgement and actual application to a representative system. |
| 2.1.2 / 63 | PM-C01-01, PM-C04-01 | Pending | Required: accountable configuration management | Operator / platform | Assign named project hardening, drift response and review owners before enabling deployment; update when responsibilities change. | PM-VPCI-2-1-2: Verify named assignment and acknowledgement; unowned mandatory baseline escalates and blocks activation. |
| 2.2.1 / 64 | PM-C04-01, PM-C08-01, PM-C09-01 | Pending | Required: consistent secure configuration and vulnerability response | Platform / release | Maintain component-specific industry/vendor-derived hardening profiles for all selected project components and artifacts; track newly discovered weaknesses; validate new deployments before production connectivity as project baseline. Use PM-47 qualified checks. | PM-VPCI-2-2-1: Compare inventory to profiles; introduce synthetic drift and a relevant vulnerability advisory; verify updated baseline, pre-production gate and actual deployed settings. |
| 2.2.2 / 65 | PM-C04-01, PM-C05-01, PM-C07-01 | Pending | Required: eliminate insecure vendor defaults | Identity / platform | Inventory bootstrap/default users and credentials, including project SaaS configuration; disable unused accounts and replace credentials of required accounts under approved authentication policy. Do not expose actual secrets. | PM-VPCI-2-2-2: On isolated fixture, default login fails; disabled accounts cannot authenticate; used accounts demonstrate approved authentication without revealing credential values. Trace 8.3.6 during later reconciliation. |
| 2.2.3 / 66–67 | PM-C03-01, PM-C04-01 | Pending | Required: isolation of differing trust levels | Principal architecture / platform | Classify component functions by trust and impact; co-locate only with independently verified isolation or equivalent higher security baseline. Apply to Solo minimal topology, especially runner versus control plane and durable stores. | PM-VPCI-2-2-3: Inspect topology, privileges and virtualization configuration; demonstrate lower-trust runner cannot modify or read protected control-plane data. Record justified co-location or separation. |
| 2.2.4 / 68 | PM-C03-01, PM-C04-01 | Pending | Required: minimal attack surface | Platform / release | Build minimal runtime images and host profiles from justified component/service inventory; disable unnecessary listeners, packages, features and administrative interfaces; reassess each build/change. | PM-VPCI-2-2-4: Compare image and deployed process/listener inventory to approved profile; unapproved daemon or capability causes gate failure. |
| 2.2.5 / 69 | PM-C04-01, PM-C07-01 | Pending | Required insecure-service assessment; specific mitigations conditional | Platform / security | Reject insecure functions by default. Where an authorized project integration genuinely requires legacy functionality, record necessity, bounded scope, risk and enforced compensating protection before use; never waive applicable mandatory obligations. | PM-VPCI-2-2-5: Verify inventory absence or inspect authorized exception and actual protection; introduce unapproved insecure service in isolated fixture and confirm denial. |
| 2.2.6 / 70 | PM-C04-01, PM-C05-01, PM-C08-01 | Pending | Required: misuse-resistant configuration | Platform / security | Apply component-specific security parameters for OS, database, runtime, cloud configuration and application; maintain qualified knowledge and review at changes and drift intervals. | PM-VPCI-2-2-6: Review representative settings against documented profile and verify responsible personnel understand them; misconfiguration fixture triggers blocking response. |
| 2.2.7 / 71 | PM-C05-01, PM-C07-01 | Pending | Required: secure administrative transport | Platform / identity | Require encrypted authenticated remote administration, including browser, API and CLI; prohibit insecure login paths and downgrade, validate trust and certificate lifecycle; verify selected service guidance. | PM-VPCI-2-2-7: Observe authorized administration in isolated qualification, validate negotiated encryption/certificate and deny insecure endpoint or invalid certificate; record provider configuration evidence. |
| 2.3.1 / 72 | PM-C04-01, PM-C07-01, PM-C14-01 | Pending | Required where project-controlled wireless used; CDE/account-data condition assessed independently | Operator / platform | Assess wireless boundary and device responsibility. For authorized project-managed wireless, validate secure bootstrap settings, change insecure defaults and protect management/key access; for external networks use approved secure access boundary. | PM-VPCI-2-3-1: Verify project-controlled configuration or qualified dependency evidence without logging key material; record absence of project-managed wireless where justified. No blanket CDE exclusion. |
| 2.3.2 / 73 | PM-C05-01, PM-C07-01, PM-C12-01, PM-C14-01 | Pending | Required where relevant shared wireless key exists; formal CDE condition pending | Operator / security | Prefer individually revocable access; rotate any relevant shared wireless keys on departure/role loss of key holder or suspected compromise, using incident and offboarding records. | PM-VPCI-2-3-2: Simulate key-holder departure and compromise on authorized fixture; old key rejected, authorized access restored, rotation and evidence recorded. |

Project qualification shall reuse existing host, IaC and scanner capabilities where suitable, with PM-47 technology-aware coverage and evidence. Do not install a separate scanning service merely for this mapping. Verify provider configuration and responsibilities only within project scope. Require actual evidence and independent validation of all applicable source conditions before affected ADR acceptance.

## Requirement 3 source reconciliation

Reviewed 29 individual IDs and relevant source excerpts in the linked PCI SSC v4.0.1 June 2024 copy, printed pages 75–109; representative page 75 visually checked. Draft IDs match the examined source/index. These original PraxisMesh design and test intents are not official assessment procedures. Full page-by-page applicability notes and test-procedure reconciliation and independent completeness review remain pending. Each formal applicability decision is pending actual deployment and CDE influence. Baseline relevance is separate; conditional payment features are excluded from the basic scope, not approved formal exemptions. Roles are proposed, not named assignments. Test execution, actual technology and ADR selection, evidence and independent acceptance remain pending.

| ID / printed page | Proposed control design | Formal applicability | Engineering baseline / rationale | Proposed responsible role | Implementation and trigger | Stable verification intent and acceptance evidence |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1.1 / 75 | PM-C01-01, PM-C06-01, PM-C07-01 | Pending | Required governance | Operator / privacy | Version the no-account-data policy, retention, incident and cryptographic runbooks; communicate on change. | PM-VPCI-3-1-1: Review current policy, acknowledgement and deployed control references. |
| 3.1.2 / 76 | PM-C01-01, PM-C06-01, PM-C07-01 | Pending | Required accountability | Operator / security | Identify named data, incident and key custodians before activation; record provider duties and role changes. | PM-VPCI-3-1-2: Check role acceptance and scope; reject unassigned mandatory responsibility. |
| 3.2.1 / 77–78 | PM-C06-01, PM-C10-01, PM-C12-01, PM-C13-01 | Pending | Required minimization and retention; payment-specific retention assessed separately | Privacy / platform | Inventory source, cache, queues, model context, Git, embeddings, artifacts, backups and telemetry. Block real account data at ingestion, contain accidental exposure, assign retention by purpose and legal hold, verify deletion at least quarterly as project baseline. | PM-VPCI-3-2-1: Inject synthetic restricted canaries; verify deletion across active stores and restore reconciliation; review quarterly disposal evidence; do not store real PAN for testing. |
| 3.3.1 / 79 | PM-C06-01, PM-C12-01 | Pending | Required prohibited-data exclusion; payment authorization workflow outside basic scope | Privacy / security | Never deliberately ingest or persist real SAD, encrypted or otherwise. Quarantine affected access on accidental exposure and remove unauthorized data through incident response; retain only redacted evidence. | PM-VPCI-3-3-1: Test rejection before durable writes; inspect isolated fixture stores, caches, dumps and logs for absence; exercise cleanup and restore. |
| 3.3.1.1 / 80 | PM-C06-01, PM-C12-01 | Pending | Required exclusion of track data | Privacy / software | Recognize synthetic track-data markers at repo, upload and tool boundaries; block before logging or forwarding, including encoded forms within qualified detection coverage. | PM-VPCI-3-3-1-1: Submit synthetic track-shaped fixture; verify blocked writes and no canary in derived stores or telemetry. |
| 3.3.1.2 / 81 | PM-C06-01, PM-C12-01 | Pending | Required exclusion of verification-code data | Privacy / software | Use contextual field and classification checks rather than treating arbitrary three-digit values as payment codes; deny real CVV/CVC fixtures and redact diagnostic context. | PM-VPCI-3-3-1-2: Use synthetic field-context and negative ordinary-numeric fixtures; test deny and absence of sensitive value in logs. |
| 3.3.1.3 / 82 | PM-C06-01, PM-C12-01 | Pending | Required exclusion of payment PIN material | Privacy / software | Block classified PIN/PIN-block inputs, even encrypted; never infer that encryption permits storage; separate ordinary authentication credentials from payment data. | PM-VPCI-3-3-1-3: Synthetic PIN-field and PIN-block markers denied before persistence; inspect crash and retry paths. |
| 3.3.2 / 83–84 | PM-C06-01, PM-C07-01, PM-C12-01 | Pending | Conditional pre-authorization storage not enabled; baseline exclusion mandatory | Security / platform | Do not implement payment authorization or pre-authorization SAD storage in basic package. Any proposed issuing/payment feature requires separate approved scope, obligations and encryption review. | PM-VPCI-3-3-2: Inspect API/schema and fixture rejection; confirm there is no enabled pre-authorization store; a scope expansion blocks acceptance until assessed. |
| 3.3.3 / 85–86 | PM-C01-01, PM-C06-01, PM-C07-01 | Pending | Issuer-only condition; basic package excludes issuing and SAD storage | Operator / security | Record whether any engagement supports issuing; do not assume that CDE-influencing engineering creates authority to retain SAD. Reject proposed issuing storage until separately scoped and approved. | PM-VPCI-3-3-3: Review project contracts, workflows and data inventory; verify rejected synthetic issuer-data ingestion; formal condition remains pending. |
| 3.4.1 / 87–88 | PM-C05-01, PM-C06-01, PM-C10-01 | Pending | Required least disclosure; PAN display condition separate | Privacy / software | Do not display real PAN in ordinary interfaces, model output or diagnostics. Apply classification/redaction at UI, API, exports and review outputs; no unmasking feature in basic scope. | PM-VPCI-3-4-1: Synthetic PAN-shaped test value cannot appear unredacted in UI/API/export/logs; authorized non-sensitive fields remain usable. |
| 3.4.2 / 89 | PM-C03-01, PM-C05-01, PM-C06-01 | Pending | Required controlled remote transfer; PAN-specific condition separate | Platform / privacy | Restrict project remote-access sessions, clipboard/file transfer and exports by sensitivity and approved destination. No real PAN copying through managed workflows; qualify existing remote access tools. | PM-VPCI-3-4-2: Verify synthetic restricted file copy/export denied, authorized harmless transfer works, and action audit does not expose payload. |
| 3.5.1 / 90 | PM-C06-01, PM-C07-01 | Pending | Required sensitive-store protection; PAN storage excluded | Privacy / security | Minimize sensitive data and use approved encryption and access controls for necessary project records. Do not use masking, tokenization, truncation or hashing as permission to retain real account data. | PM-VPCI-3-5-1: Inspect store inventory and encryption config; reject synthetic PAN; verify no recoverable account-data fixture in DB, Git, index, backups or logs. |
| 3.5.1.1 / 91–92 | PM-C06-01, PM-C07-01 | Pending | Conditional PAN hashing not enabled; secure digest design relevant | Security / software | Do not hash real PAN for knowledge/index identifiers. Use non-sensitive stable IDs; protect keyed pseudonymization keys for authorized other data, and assess reidentification risk. If payment hashing scope is proposed, independently review source conditions. | PM-VPCI-3-5-1-1: Verify no account-data hash ingestion path; synthetic authorized keyed digest test uses isolated managed key and no raw input persistence. |
| 3.5.1.2 / 93–94 | PM-C06-01, PM-C07-01, PM-C13-01 | Pending | Required layered sensitive-data protection; specific PAN disk-encryption condition separate | Platform / security | Encrypt project storage and backups with scoped identities; do not treat volume encryption as sufficient for a new payment storage design. Qualify data-level protection and key separation if risk requires. | PM-VPCI-3-5-1-2: Verify copied backup/disk cannot be read without authorized key; unauthorized application access denied; inspect proposed storage layers and actual scope. |
| 3.5.1.3 / 95 | PM-C05-01, PM-C07-01 | Pending | Conditional PAN disk encryption not enabled; independent access protection relevant | Platform / identity | Separate protected decryption authorization from ordinary host login where needed; prevent broad OS account from obtaining raw key material; protect authentication factors. | PM-VPCI-3-5-1-3: In isolated fixture, ordinary shell user cannot decrypt protected artifact or retrieve key; authorized restore works with separate approved identity. |
| 3.6.1 / 96 | PM-C05-01, PM-C07-01 | Pending | Required key governance | Security / platform | Use managed key references, restrict custodians, minimize key copies and separate wrapping keys from protected data keys. Qualify actual cryptographic strength and access boundaries. | PM-VPCI-3-6-1: Inspect metadata, permissions, key storage architecture and unauthorized-use denial; no key values in evidence. |
| 3.6.1.1 / 97–98 | PM-C01-01, PM-C04-01, PM-C07-01 | Pending | Required crypto inventory; payment service-provider condition pending | Platform / security | Inventory project algorithms, purposes, key IDs, expiry/rotation, trust stores and provider KMS boundaries; distinct production/test keys and credentials; update on change. | PM-VPCI-3-6-1-1: Compare deployed config to inventory; cross-environment decrypt/use denied; evidence records identifiers not raw keys. |
| 3.6.1.2 / 99 | PM-C05-01, PM-C07-01 | Pending | Required protected key storage | Platform / security | Use qualified non-exportable managed keys or separately protected wrapped keys with approved strength; no plaintext private keys in repo, database records, prompts or shared files. | PM-VPCI-3-6-1-2: Attempt unauthorized key export and decrypt; inspect storage metadata and scan synthetic key fixture; review wrapping-key separation. |
| 3.6.1.3 / 100 | PM-C05-01, PM-C07-01 | Pending | Required least-privilege custody; cleartext operations avoided | Security / identity | Prefer non-exportable keys and scoped cryptographic operations; restrict any required custodial access to approved named personnel; review on role change and periodic access review. | PM-VPCI-3-6-1-3: Compare grants with approved custodians; unauthorized key use/export and revoked custodian access denied. |
| 3.6.1.4 / 101 | PM-C04-01, PM-C07-01 | Pending | Required minimize key locations | Platform / security | Record necessary key locations and backup recovery method; forbid key replication into Git, logs, caches and model context; reconcile inventory on change. | PM-VPCI-3-6-1-4: Inspect scoped stores and synthetic secret-scan tests; unapproved key copy detected and escalated. |
| 3.7.1 / 102 | PM-C07-01 | Pending | Required trustworthy key generation | Platform / security | Use qualified cryptographic library or managed provider key generation; approve algorithm and parameters; reject user-selected weak keys. | PM-VPCI-3-7-1: Inspect provider/library config and generation evidence; weak configuration fails validation. |
| 3.7.2 / 102 | PM-C05-01, PM-C07-01 | Pending | Required secure distribution | Platform / security | Distribute scoped handles or wrapped keys through authenticated approved channels; never send raw key material through chat, email, Git or agents. | PM-VPCI-3-7-2: Unauthorized recipient and insecure route fail; approved service can use scoped key without exposing material. |
| 3.7.3 / 103 | PM-C07-01 | Pending | Required secure key retention | Platform / security | Store keys in qualified protected service or secure local key store; separate backup key authority and encrypt permitted recovery material. | PM-VPCI-3-7-3: Verify storage access, protected backup and restoration with authorized identity; check no raw key in artifacts. |
| 3.7.4 / 104 | PM-C07-01, PM-C10-01 | Pending | Required risk- and vendor-based cryptoperiods | Platform / security | Document purpose-specific rotation intervals and expiration triggers; monitor and rotate within selected policy, without hardcoding universal key age. | PM-VPCI-3-7-4: Use short-lived test key; verify expiry alert, rotation and new encryption uses current key; record event. |
| 3.7.5 / 105 | PM-C07-01, PM-C12-01, PM-C13-01 | Pending | Required retirement and compromise response | Security / operations | Revoke/replace on expiry, suspected compromise or relevant custodian loss; retired keys cannot encrypt new data; securely retain decrypt-only recovery keys only where justified. | PM-VPCI-3-7-5: Simulate compromise and custody change; old key denied for new encryption; permitted historical restore and eventual destruction verified. |
| 3.7.6 / 106–107 | PM-C05-01, PM-C07-01 | Pending | Conditional manual cleartext operations; do not enable in basic scope | Security / operator | Prefer automated non-exportable key service; if manual cleartext ceremony is required, block activation until qualified independent dual-control and split-knowledge design and personnel are available. | PM-VPCI-3-7-6: Inspect selected key service and verify no cleartext export/manual ceremony; if enabled later, test independent threshold authorization and no single custodian reconstruction. |
| 3.7.7 / 107 | PM-C05-01, PM-C07-01, PM-C09-01 | Pending | Required prevent unauthorized key replacement | Platform / security | Bind allowed key IDs and version changes to approved policy/config revision; verify provider identity and action-bound authorization for rotation or substitution. | PM-VPCI-3-7-7: Attempt unapproved alias/key replacement; deny and audit; approved rotation resolves expected key version. |
| 3.7.8 / 108 | PM-C01-01, PM-C05-01, PM-C07-01 | Pending | Required custodian acknowledgement | Operator / security | Record duties and signed or attributable acknowledgement before granting custodial role; update on role change and offboarding. | PM-VPCI-3-7-8: Verify actual acknowledgement and matching grant; missing acknowledgement blocks privileged custody. |
| 3.7.9 / 109 | PM-C02-01, PM-C07-01 | Pending | Conditional payment-service shared-key distribution; secure integration guidance relevant | Operator / security | Default to provider-managed or individually scoped credentials, no shared payment keys. Document customer key-handling guidance for any enabled shared-key integration and verify distribution. | PM-VPCI-3-7-9: Inspect integration inventory and approved documentation; verify no shared key in basic scope; if later enabled, review customer acknowledgement and lifecycle controls. |

Use only synthetic non-payment test fixtures; actual account data, sensitive authentication material or production client data must not be inserted into prompts, logs, source, evidence or scanner fixtures. Evaluate PM-47 coverage limits, missing checks, false negatives, and encoded/derived inputs; no scanner or encryption mechanism alone proves exclusion. If accidental exposure is detected, stop processing, restrict access and follow scoped incident, secure disposal and restore-reconciliation procedures; do not retain raw material as evidence. External services require project-side validation and applicable shared-responsibility evidence. No affected ADR approval until mandatory mappings and feasibility evidence are resolved.

## Requirement 4 source reconciliation

Reviewed 6 individual IDs and relevant source excerpts in the linked PCI SSC v4.0.1 June 2024 copy, printed pages 111–118; representative page 112 visually checked. Draft IDs match the examined source/index. These original PraxisMesh design and test intents are not official assessment procedures. Full page-by-page applicability notes and test-procedure reconciliation and independent completeness review remain pending. Each formal applicability decision is pending actual deployment and CDE influence. Baseline relevance is separate; conditional payment features are excluded from the basic scope, not approved formal exemptions. Roles are proposed, not named assignments. Test execution, actual technology and ADR selection, evidence and independent acceptance remain pending.

| ID / printed page | Proposed control design | Formal applicability | Engineering baseline / rationale | Proposed responsible role | Implementation and trigger | Stable verification intent and acceptance evidence |
| --- | --- | --- | --- | --- | --- | --- |
| 4.1.1 / 111 | PM-C01-01, PM-C06-01, PM-C07-01 | Pending | Required transport policy | Operator / security | Maintain project secure transport, data-transfer and messaging policies; communicate changes; inventory governed routes. | PM-VPCI-4-1-1: Review policy, acknowledgement and deployed settings; unmanaged route is investigated. |
| 4.1.2 / 112 | PM-C01-01, PM-C07-01 | Pending | Required transport responsibility | Operator / platform | Assign named owners for certificates, trust policy, outbound transfer and integration configuration before activation. | PM-VPCI-4-1-2: Inspect assignment, acknowledgement and operational responsibility; missing owner blocks activation. |
| 4.2.1 / 113–115 | PM-C03-01, PM-C06-01, PM-C07-01 | Pending | Required authenticated transport; PAN transmission excluded in ordinary workflow | Platform / security | Qualify encrypted connections for clients, repositories, models, stores and providers; reject untrusted, expired or revoked credentials and insecure downgrade using supported validation mechanisms. Deny real account-data transfers. | PM-VPCI-4-2-1: Test invalid trust chain, expiry, revocation handling and downgrade; inspect synthetic traffic and prove classified canary blocked before outbound transfer. |
| 4.2.1.1 / 116 | PM-C04-01, PM-C07-01, PM-C10-01 | Pending | Required inventory of project trust material | Platform / security | Maintain endpoint, certificate/key identifier, issuer, purpose, expiry and owner inventory; monitor changes and renewal; no raw private keys in inventory. | PM-VPCI-4-2-1-1: Compare inventory to deployed endpoints and trust configuration; missing/expired certificate raises actionable alert. |
| 4.2.1.2 / 117 | PM-C03-01, PM-C07-01, PM-C14-01 | Pending | Required secure access over untrusted wireless; payment/CDE wireless condition separately assessed | Platform / operator | Do not rely on Wi-Fi trust; enforce authenticated encrypted project connections and qualified wireless controls for project-controlled networks; document dependency boundaries. | PM-VPCI-4-2-1-2: Inspect project-controlled settings where applicable and test unauthorized or insecure connection on isolated fixture; approved encrypted access works. |
| 4.2.2 / 118 | PM-C06-01, PM-C07-01, PM-C16-01 | Pending | Required no real account data in communications | Privacy / security | Block real payment account data in project chat, email adapters, notifications, prompts and tool output. Do not inspect or decrypt unrelated private communications; encryption does not authorize transmission. | PM-VPCI-4-2-2: Synthetic restricted marker blocked at authorized messaging boundary; no disclosure in delivery logs; ordinary authorized communication works. |

Use only synthetic non-payment test fixtures; actual account data, sensitive authentication material or production client data must not be inserted into prompts, logs, source, evidence or scanner fixtures. Evaluate PM-47 coverage limits, missing checks, false negatives, and encoded/derived inputs; no scanner or encryption mechanism alone proves exclusion. If accidental exposure is detected, stop processing, restrict access and follow scoped incident, secure disposal and restore-reconciliation procedures; do not retain raw material as evidence. External services require project-side validation and applicable shared-responsibility evidence. No affected ADR approval until mandatory mappings and feasibility evidence are resolved.

## Additional requirements

Review appendices A1 (multi-tenant service providers), A2 (applicable legacy SSL/early TLS POS POI scenarios), A3 (designated entities), and every applicable nested requirement from the official standard. Record individual applicability and tests before affected ADRs. Do not infer applicability from absence of a payment workflow alone.

No normative text reproduced. Validate all IDs against PCI SSC source; no secondary numbering source is relied upon.

## Initial control design and assessment status

Use [PM-45](CONTROL_IMPLEMENTATION_DESIGN.md) to refine each proposed family link into specific controls, verification IDs, scope and evidence. The family links are provisional and not exact equivalences. For each individual row record formal applicability and baseline relevance separately, risk/scope rationale, shared responsibility, accountable named owner, specific control design, cadence, test, implementation reference and evidence. Both applicability decisions remain pending until individual assessment. No row is approved, implemented or verified by the catalog. Authoritative text access and completeness reconciliation remain blocking.

## Acceptance criteria

- [ ] Reconcile every individual reference and applicable testing procedure with authoritative source material.
- [ ] Record formal applicability and engineering-baseline relevance separately, with risk and scope rationale.
- [ ] Assign project-side/shared responsibility, named owner, specific control design, test ID, cadence, ADR and evidence plan before affected ADR approval.
- [ ] Obtain independent verification before claiming implementation or formal assurance.

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial planning specification |
| 0.2 | 2026-12-20 | Clarified acceptance obligations and completed document history |
| 0.3 | 2026-12-20 | Linked proposed control implementation contracts; individual mapping remains blocked |
| 0.4 | 2026-12-20 | Recorded accessible source for active reconciliation |
| 0.5 | 2026-12-20 | Reconciled 19 Requirement 1 IDs and added project-specific control and verification designs |
| 0.6 | 2026-12-20 | Reconciled 11 Requirement 2 IDs; 30 total source-reviewed IDs and proposed verification intents |
| 0.7 | 2026-12-20 | Added 29 Requirement 3 and 6 Requirement 4 source-linked designs and verification intents; 65 cumulative |
