# Engineering Agents and Advisory Council

**GGCLTMGT · Revision 0.1 · 2026-12-20 · Architecture baseline; implementation pending**

| Agent | Initial profile / candidate | Responsibility |
| --- | --- | --- |
| Primary | Claude Code / Opus, optional; OpenCode local alternative | Daily planning and engineering |
| Forge | Mistral coding family | Multi-language design and implementation |
| Vector | Qwen coding family | Debugging, testing, refactoring |
| Titan | DeepSeek family | Infrastructure and platform engineering |
| Atlas | Qwen family | IaC, CI/CD, automation |
| Council | Configurable approved high-end models | Independent recommendations |
| Hawk | Approved engineering review model | Correctness, design, standards |
| Sentinel | Independent reasoning model; GPT-OSS candidate | Security, regression, risk |

These are role profiles and model families, not tested checkpoint rankings. Model selection is configurable; evaluate actual versions and licenses before recommending defaults.

Council members independently receive an authorized evidence packet, return alternatives, risks and trade-offs; compare after initial responses. Engineers decide. External providers are optional. Use isolated worktrees and scoped tools. Return diffs, tests, evidence and unresolved risks. Reviewers are independent of builders.

Acceptance: replace a model without changing role identity; demonstrate local-only engineering and independent review. See [Model governance](MODEL_GOVERNANCE.md).
