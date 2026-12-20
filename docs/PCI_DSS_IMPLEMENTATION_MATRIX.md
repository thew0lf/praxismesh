# PCI DSS v4.0.1 Implementation Matrix

| Document control | Value |
| --- | --- |
| Identifier | PM-40 |
| Revision | 0.5 |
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
| 2.1.1 | PM-C04 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 2.1.2 | PM-C04 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 2.2.1 | PM-C04 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 2.2.2 | PM-C04 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 2.2.3 | PM-C04 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 2.2.4 | PM-C04 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 2.2.5 | PM-C04 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 2.2.6 | PM-C04 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 2.2.7 | PM-C04 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 2.3.1 | PM-C04 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 2.3.2 | PM-C04 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.1.1 | PM-C06 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.1.2 | PM-C06 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.2.1 | PM-C06 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.3.1 | PM-C06 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.3.1.1 | PM-C06 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.3.1.2 | PM-C06 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.3.1.3 | PM-C06 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.3.2 | PM-C06 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.3.3 | PM-C06 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.4.1 | PM-C06 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.4.2 | PM-C06 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.5.1 | PM-C06 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.5.1.1 | PM-C06 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.5.1.2 | PM-C06 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.5.1.3 | PM-C06 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.6.1 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.6.1.1 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.6.1.2 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.6.1.3 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.6.1.4 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.7.1 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.7.2 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.7.3 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.7.4 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.7.5 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.7.6 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.7.7 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.7.8 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 3.7.9 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 4.1.1 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 4.1.2 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 4.2.1 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 4.2.1.1 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 4.2.1.2 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
| 4.2.2 | PM-C07 | Refine individual implementation, cadence and test against authoritative text. | Pending scope and source validation |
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
