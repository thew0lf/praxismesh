# Engineering Agents and Advisory Council

| Document control | Value |
| --- | --- |
| Identifier | PM-03 |
| Revision | 0.5 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Define the proposed agent roles, configurable model profiles, independent consultation and engineering responsibilities across programming languages.

## Role catalog

| Role | Candidate profile | Responsibility |
| --- | --- | --- |
| Primary | Claude Code with Opus, optional; OpenCode with an approved local model | Daily engineering, planning, delegation and implementation |
| Forge | Evaluated Mistral coding-family model | Software design and implementation |
| Vector | Evaluated Qwen coding-family model | Debugging, testing, refactoring and repository analysis |
| Titan | Evaluated DeepSeek-family model | Infrastructure, platform engineering and reliability |
| Atlas | Evaluated Qwen-family model | Infrastructure as code (IaC), CI/CD and automation |
| Advisory council | Configurable high-capability models | Independent recommendations and trade-offs |
| Hawk | Approved engineering-review model | Architecture, code quality and standards |
| Sentinel | Independent reasoning model; GPT-OSS family candidate | Security, risk and regression analysis |

Model families are candidates, not proven rankings or fixed dependencies. Checkpoint selection requires reproducible evaluations, licensing and policy approval. Agent identity must survive model replacement.

Proposed 2026-12-25, unreviewed: each agent role uses a model role from the one catalogue and never names a model version ([ADR 0023](adr/0023-model-roles-single-catalogue.md)). The families above remain evaluation candidates.

## Initial package qualification

The [AI engineering qualification design](AI_ENGINEERING.md) requires one evaluated local backend, one approved coding-host adapter and configurable roles rather than separate mandatory models for each role. Preserve the full role catalog and stage additional models based on evidence and scope. Owner-approved; qualification and verification pending.

## Consultation workflow

Prepare an authorized evidence packet and ask each consultant to analyze it independently. Collect initial recommendations before exposing other opinions. Compare alternatives, assumptions, evidence, dissent and risks. The engineer decides the direction. If policy limits the council to fewer models, report that limitation rather than bypassing the policy.

## Engineering workflow

Provide task scope, permitted tools, acceptance criteria and stop conditions. Use isolated workspaces for concurrent modifications. Return changes, test results, evidence and unresolved risks. The implementing agent must not be the sole reviewer.

## Security and compliance considerations

External models are optional; share only authorized context. Review and consultation are not permissions to deploy or modify protected resources.

## Acceptance criteria

- [ ] Replace a model without changing its role identity.
- [ ] Demonstrate a local-only software and DevOps workflow.
- [ ] Record independent recommendations and human decisions.
- [ ] Demonstrate builder/reviewer separation.

## Related documentation

- [Model governance](MODEL_GOVERNANCE.md)
- [Orchestration](ORCHESTRATION.md)
- [Testing](TESTING.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
| 0.3 | 2026-12-20 | Linked proposed AI qualification and basic package role boundaries |
| 0.4 | 2026-12-20 | Recorded approved AI qualification boundary |
| 0.5 | 2026-12-25 | Linked proposed model roles (ADR 0023); role catalog unchanged |

Preserve multi-repository and monorepo support in all modes (PM-R25 / PM-43). Track modernization-enabling contracts (PM-R26 / PM-44) without introducing dedicated migration automation into the basic package. Reuse existing Git, task, evidence and knowledge capabilities. Never assume cross-repository authorization or infer migration parity from code translation. Maintain milestone IDs and evidence; no unapproved scope expansion.
