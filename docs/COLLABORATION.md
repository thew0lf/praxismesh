# Collaboration and Extensible Integrations

**GGCLTMGT · Revision 0.1 · 2026-12-20 · Architecture baseline; implementation pending**

Solo: engineer/agents and project threads. Team: direct messages, project/team channels, shared consultations and approvals. Enterprise: cross-team channels, delegated moderation and announcements. Personal conversations remain private by default.

Versioned plugin SDK, MCP/A2A/REST/webhooks, Matrix candidate for human messaging, NATS JetStream candidate for events. Event envelope: ID, origin, tenant/project, actor, schema version, timestamp, classification. Scope writes, verify signatures, deduplicate, retry, reconcile and prevent synchronization loops.

| Category | Adapter targets |
| --- | --- |
| Project management | Plane, Jira, Linear, OpenProject, Azure Boards |
| Source control | GitHub, GitLab, Bitbucket, Forgejo |
| Communication | Matrix, Mattermost, Teams, Slack, Discord |
| Docs | BookStack, Wiki.js, Confluence, Notion, SharePoint |
| CI/CD | Jenkins, GitHub Actions, GitLab CI, Argo CD |
| Identity | Keycloak, Entra ID, Okta, OIDC/SAML |
| Security | Wazuh, DefectDojo, Vanta, Drata |

Acceptance: mock and real adapter install/remove, permissions, replay, tenant isolation and offline core operation. Integrations are targets only.
