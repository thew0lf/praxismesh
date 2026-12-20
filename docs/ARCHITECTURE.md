# System Architecture

**GGCLTMGT · Revision 0.1 · 2026-12-20 · Architecture baseline; implementation pending**

## Components
Authenticated dashboard, CLI, coding hosts and API connect to a model-independent orchestration service. Software and platform workers execute tasks in scoped environments. Optional advisory council supplies independent recommendations. Assurance agents review changes. Shared Engineering Knowledge provides persistent, authorized context; plugins connect external engineering systems. Model gateway and runner enforce policy. Audit and telemetry span all boundaries.

```mermaid
flowchart TB
 U[Engineer / Team] --> I[Dashboard / CLI / coding host]
 I --> G[Identity and policy gateway]
 G --> O[Orchestration]
 O --> SW[Software agents]
 O --> DE[DevOps and platform agents]
 O --> C[Advisory council]
 O --> R[Independent assurance]
 O <--> K[Shared engineering knowledge]
 K --> DB[(PostgreSQL / pgvector)]
 G <--> P[Integration gateway]
 O --> Q[Testing and approval]
 Q --> U
```

## Deployment
One core schema and APIs. Solo minimal services; Team adds shared identities/channels; Enterprise adds departments, delegated policy and optional distributed infrastructure. Durable state is independent of agent compute. Local execution requires no paid model or cloud.

Acceptance: demonstrate replaceable adapters, authorization, recovery and in-place mode expansion. See [Organization](ORGANIZATION.md) and [Security](SECURITY_ARCHITECTURE.md).
