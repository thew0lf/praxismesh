# Collaboration and Extensible Integrations

| Document control | Value |
| --- | --- |
| Identifier | PM-12 |
| Revision | 0.2 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Design baseline; implementation and independent acceptance pending |

## Purpose and scope

Define secure communication, team workflows and the plug-in boundary for external engineering systems.

## Communication by mode

| Mode | Intended features |
| --- | --- |
| Solo | Engineer-to-agent conversations, project threads, consultations |
| Team | Direct messages, project/team channels, shared agents, collaborative approvals |
| Enterprise | Cross-team channels, organizational announcements, delegated moderation and federation |

Native communication must support human-to-human, human-to-agent and agent-to-agent interactions as applicable. Optional external messaging must not be required for core use.

## Integration contract

Use versioned plugin interfaces, MCP, A2A, REST and webhooks as applicable. Matrix is a messaging candidate; NATS JetStream is a durable event candidate. An event must carry ID, origin, tenant/project, actor, schema version, timestamp and classification. Implement idempotency, retry, reconciliation, conflict handling and loop prevention. Document which system owns each synchronized field.

| Category | Adapter targets |
| --- | --- |
| Project management | Plane, Jira, Linear, OpenProject, Azure Boards |
| Source control | GitHub, GitLab, Bitbucket, Forgejo |
| Communication | Matrix, Mattermost, Microsoft Teams, Slack, Discord |
| Documentation | BookStack, Wiki.js, Confluence, Notion, SharePoint |
| Delivery | Jenkins, GitHub Actions, GitLab CI, Argo CD |
| Identity | Keycloak, Microsoft Entra ID, Okta, OIDC/SAML |
| Security | Wazuh, DefectDojo, Vanta, Drata |

Targets are not implemented connectors. Prefer open-source adapters while permitting commercial systems as optional integrations.

## Product boundary

Native collaboration supports engineering task context, decisions, evidence, approvals and related conversations. Integrate established communication platforms, including Slack and Microsoft Teams, rather than attempting to replace them. Stage collaboration extensions under [delivery scope governance](DELIVERY_SCOPE.md).

## Security and compliance considerations

Scope read and write grants separately. Verify signatures, membership, classification and outbound policies. Respect E2EE participation and personal knowledge boundaries; no implicit cross-team sharing.

## Acceptance criteria

- [ ] Install and remove a mock adapter and at least one real adapter.
- [ ] Test webhook replay, sync conflicts, scoped writes and disconnected operation.
- [ ] Verify cross-team/project access and deny unauthorized disclosure.
- [ ] Demonstrate native collaboration independent of external services.

## Related documentation

- [Organization](ORGANIZATION.md)
- [Security](SECURITY_ARCHITECTURE.md)
- [Dashboard](DASHBOARD.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Initial architecture baseline |
| 0.2 | 2026-12-20 | Technical writing review; clarified requirements, boundaries and verification criteria |
