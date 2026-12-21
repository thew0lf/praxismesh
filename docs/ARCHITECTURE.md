# System Architecture

| Document control | Value |
| --- | --- |
| Identifier | PM-02 |
| Revision | 0.6 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Describe logical components, responsibility boundaries and the intended execution flow. Diagrams describe the target architecture, not deployed services.

## Logical architecture

```mermaid
flowchart TB
 U["Engineer / Team"] --> I["Dashboard / CLI / coding host"]
 I <--> G["Identity and policy gateway"]
 G <--> O["Orchestration"]
 O <--> SW["Software agents"]
 O <--> DE["DevOps and platform agents"]
 O -. "On demand" .-> C["Independent advisory council"]
 C -. "Recommendations" .-> U
 SW --> M["Policy-controlled model gateway"]
 DE --> M
 C --> M
 O <--> R["Independent assurance"]
 R --> M
 O <--> K["Shared engineering knowledge"]
 SW <--> K
 DE <--> K
 R <--> K
 K --> DB[("PostgreSQL / pgvector")]
 K --> V["Git / artifact storage"]
 G <--> P["Integration gateway"]
 O --> Q["Testing and approval"]
 Q --> U
 G --> A["Audit and telemetry"]
```

| Component | Responsibility |
| --- | --- |
| Interfaces | Native dashboard, CLI, coding hosts and API clients; no separate sources of authorization. |
| Orchestration | Task lifecycle, risk-based routing, budgets, approvals and result collection. |
| Execution | Scoped workspaces, authorized tool calls and verifiable engineering artifacts. |
| Model gateway | Model and endpoint selection, policy enforcement, usage records. |
| Advisory council | Independently generated recommendations; no approval authority. |
| Knowledge service | Scope-aware retrieval, publication, provenance and versioning. |
| Assurance | Independent review, tests and evidence before acceptance. |
| Integration gateway | Versioned plugin contracts and scoped external actions. |

## Shared decision capability

The [shared rules engine](RULES_ENGINE.md) evaluates versioned typed rules for engineering routing, security, compliance, model selection, data handling and operations. Logical consumers use the same decision contract; domain enforcement points retain authorization, state and external effects. Keep the Solo deployment minimal; choose embedded or service topology only after evaluation. Compliance packs extend the same engine rather than creating a parallel country-specific subsystem.

## Operating modes

Solo uses minimal services and one owner. Team enables shared workspaces and memberships. Enterprise adds organizational hierarchy, federation, delegated administration and optional distributed infrastructure. All modes use the same application contracts and identity model.

## Deployment boundary

Durable knowledge and execution compute must be independently deployable. Local and four cloud providers are targets. Commercial services remain optional. The preferred technology baseline must be validated through prototypes before being treated as a production dependency.

## Cross-cutting implementation contracts

The [proposed architecture contracts](ARCHITECTURE_CONTRACTS.md) refine tenant isolation, governed hosts, execution side effects, component ownership and cross-store recovery. They remain subject to independent acceptance and evidence. See [principal architecture review](reviews/2026-12-20-principal-architecture.md).

## Software architecture and quality

[PM-34](SOFTWARE_ENGINEERING.md) establishes the approved modular-core direction, explicit module ownership, transaction and lifecycle invariants, typed contracts and independently enforced execution boundaries. Evaluate the smallest governed deployment before selecting mandatory services. Owner-approved; topology qualification and implementation verification pending.

## Security and compliance considerations

Authorize each operation at its service boundary. Treat retrieved content and model output as untrusted. Audit and scope external disclosures; never rely on UI-only authorization.

## Acceptance criteria

- [ ] Demonstrate provider and model replacement through versioned adapters.
- [ ] Test unauthorized service and knowledge access.
- [ ] Demonstrate task recovery and mode expansion.
- [ ] Verify the documented diagrams against the implemented interfaces before release.

## Related documentation

- [Organization](ORGANIZATION.md)
- [Orchestration](ORCHESTRATION.md)
- [Security](SECURITY_ARCHITECTURE.md)
- [Technology selection](TECHNOLOGIES.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
| 0.3 | 2026-12-20 | Linked principal architecture review and proposed cross-cutting contracts |
| 0.4 | 2026-12-20 | Linked proposed senior software engineering refinements |
| 0.5 | 2026-12-20 | Recorded approved software engineering direction |
| 0.6 | 2026-12-20 | Linked shared cross-domain rules and decision architecture |
