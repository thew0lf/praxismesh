# Unified Engineering Experience

**GGCLTMGT · Revision 0.1 · 2026-12-20 · Architecture baseline; implementation pending**

First-class dashboard, CLI, Claude Code/OpenCode and REST/MCP/A2A use the same authorized services. CLI works independently.

Modules: workspace/projects, agent/model configuration, live tasks, advisory council, knowledge, communication, approvals, integrations, identity, infrastructure, assurance, telemetry/cost and administration.

Baseline: React/TypeScript, Vite, shadcn/ui/Radix, Tailwind, OpenAPI, WebSockets/SSE, Apache ECharts, Grafana and Playwright. Responsive, keyboard-accessible, modular UI. Never rely on client-side filtering for security.

Acceptance: wireframes before implementation; accessibility, realtime, scope switching, denied actions, disconnected state and mode growth tests.
