# Owner Decisions

| Document control | Value |
| --- | --- |
| Identifier | PM-49 |
| Revision | 0.5 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Open decision list; no decision below has been answered |

## Purpose

One short list, for the whole project, of decisions that need the owner. Technical details are decided in the ADRs and design packages, not here. Until a decision is answered, work proceeds on the stated working assumption; an answer that differs from the assumption is recorded here and the affected design is revised. Answers are recorded with date and source; nothing here is an approval of an ADR.

## Decisions

| ID | Package | Question | Recommendation | Unblocks | Working assumption until answered | Status |
| --- | --- | --- | --- | --- | --- | --- |
| OD-01 | RM-02 | Should the first version run entirely on one Ubuntu computer you control, with cloud hosting (OCI) added only later when you ask for it? | Yes | [ADR 0012](adr/0012-minimal-single-host-topology.md), [ADR 0013](adr/0013-deployment-portability-contract.md); RM-02 build tasks B01 to B15 | Yes: one local host, no cloud account or cost | Open |
| OD-02 | RM-02 | In the first version, may code or project text be sent to an outside AI service, or should everything stay on your computer? | Keep everything on your computer for the first version; revisit after the first working version | Model gateway configuration (B08); scope of RM-04 and RM-06 work for the first version. The answer also decides what an outside coding assistant that uses its own online AI service may receive from PraxisMesh ([ADR 0015](adr/0015-governed-agent-execution-tool-model-access.md), G07) | Local only; the outside route exists in the design but is switched off; an outside coding assistant can submit tasks and see their status, not project content | Open |
| OD-03 | RM-02 | Which computer will run the first version, and is it your everyday computer or a separate one? Please give its memory, free disk space and whether it has a graphics card. | Your everyday Ubuntu computer is acceptable, because each part runs under its own separate account; a separate computer is better if you have one | Install and measurement tasks B02 and B14; model size choice under RM-10 | The owner's existing Ubuntu computer, 64-bit Intel or AMD, specifications unknown until preflight runs | Open |
| OD-04 | RM-02 | After the first measurements, will you accept the measured limits (how many tasks run at once, how long a task may take, how much disk and memory PraxisMesh may use) as the first version's targets? | Accept the measured values with the safety margin shown in the report; revisit when the workload changes | Closure evidence for PR-05 and DO-11; any later scale-out (PM-C17-04, PM-C01-05) | One task at a time; no capacity or availability promise | Open; asked after build task B14 |
| OD-05 | RM-03 | Does the project work you do in PraxisMesh belong to a company or organization you run, or to you personally? Your private notes stay yours either way. | Record an organization (your company, or yourself as a sole trader) as owner of project work, and yourself as owner of private notes, so ownership does not need to change if others join later | Default owner of project, client and team spaces in [ADR 0014](adr/0014-identity-scope-ownership-isolation.md); install task I04; closure evidence for DP-01 | An organization record representing you owns project work; you personally own private notes | Open |
| OD-06 | RM-03 | Will anyone other than you need to use the first version, for example a colleague, a client or a second computer over the network? | No; add other people only after the first version works | Whether the first version needs a sign-in service, multi-factor sign-in and a network connection (PM-C05-04); Team mode gate | Only you, on the one computer; other people appear only in test data | Open |
| OD-07 | RM-04 | While PraxisMesh works on a task, its work area has no internet connection, so it can only use programming tools and libraries that were prepared in advance. Is that acceptable for the first version, or must tasks be able to download packages (for example from PyPI or npm) while they run? | Accept no internet during tasks for the first version; add a tightly limited download path later if real tasks need it | Runner network rules (B07, G01); runner image contents; whether network change, detection and transport controls (PM-C03-06, PM-C03-07, PM-C07-02) move into the first version ([ADR 0015](adr/0015-governed-agent-execution-tool-model-access.md)) | No internet during tasks; needed tools and libraries are built into the prepared work environment | Open |
| OD-08 | RM-05 | Before PraxisMesh publishes any change, you will approve it yourself. In the first version you would do this by typing your computer password (the one you use for administrator commands) every time you approve. Is that acceptable, or do you want to use a security key (a small USB device you touch) instead? | Use your password for the first version; add a security key later, and before anyone else uses PraxisMesh or it publishes to a real Git host | Approval build task W04 in [ADR 0016](adr/0016-task-state-approval-effect-reconciliation.md); whether a security key module is added to the install | Password for every approval, no security key | Open |
| OD-09 | RM-06 | In the first version, will PraxisMesh hold only your own work and made-up test data, or also real personal information about other people (for example clients or colleagues) or real confidential material from a client? Card payment details are never allowed either way. | Only your own work and test data for the first version; add other people's personal information or client material only after the extra privacy steps for it are built | Whether the privacy request process, lawful-basis and notice records and a privacy risk assessment must be built before the first version is used (PM-C16-02, PM-C16-04 in [ADR 0017](adr/0017-knowledge-integrity-data-lifecycle.md)); closure evidence for DP-10 | Only your own work and made-up test data |
| OD-10 | RM-06 | How long should PraxisMesh keep things before deleting them automatically? Proposed defaults: notes written by PraxisMesh's AI agent that you have not approved 90 days, files produced by tasks 90 days, logs 30 days, backup and export copies 35 days, approved knowledge until you delete it. Do any contracts or laws you work under require longer or shorter periods? | Accept the proposed defaults unless a contract or law you know of says otherwise | Retention settings in build task K07 of [ADR 0017](adr/0017-knowledge-integrity-data-lifecycle.md); closure evidence for DP-06 | The proposed defaults, with no longer legal or contractual period known |

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Created; added RM-02 decisions OD-01 to OD-04 |
| 0.2 | 2026-12-25 | Added RM-03 decisions OD-05 and OD-06 |
| 0.3 | 2026-12-25 | Added RM-04 decision OD-07; noted in OD-02 that its answer also governs what an outside coding assistant may receive (question, recommendation and status unchanged) |
| 0.4 | 2026-12-25 | Added RM-05 decision OD-08 |
| 0.5 | 2026-12-25 | Added RM-06 decisions OD-09 and OD-10 |
