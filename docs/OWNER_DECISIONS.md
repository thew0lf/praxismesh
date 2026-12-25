# Owner Decisions

| Document control | Value |
| --- | --- |
| Identifier | PM-49 |
| Revision | 0.1 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Open decision list; no decision below has been answered |

## Purpose

One short list, for the whole project, of decisions that need the owner. Technical details are decided in the ADRs and design packages, not here. Until a decision is answered, work proceeds on the stated working assumption; an answer that differs from the assumption is recorded here and the affected design is revised. Answers are recorded with date and source; nothing here is an approval of an ADR.

## Decisions

| ID | Package | Question | Recommendation | Unblocks | Working assumption until answered | Status |
| --- | --- | --- | --- | --- | --- | --- |
| OD-01 | RM-02 | Should the first version run entirely on one Ubuntu computer you control, with cloud hosting (OCI) added only later when you ask for it? | Yes | [ADR 0012](adr/0012-minimal-single-host-topology.md), [ADR 0013](adr/0013-deployment-portability-contract.md); RM-02 build tasks B01 to B15 | Yes: one local host, no cloud account or cost | Open |
| OD-02 | RM-02 | In the first version, may code or project text be sent to an outside AI service, or should everything stay on your computer? | Keep everything on your computer for the first version; revisit after the first working version | Model gateway configuration (B08); scope of RM-04 and RM-06 work for the first version | Local only; the outside route exists in the design but is switched off | Open |
| OD-03 | RM-02 | Which computer will run the first version, and is it your everyday computer or a separate one? Please give its memory, free disk space and whether it has a graphics card. | Your everyday Ubuntu computer is acceptable, because each part runs under its own separate account; a separate computer is better if you have one | Install and measurement tasks B02 and B14; model size choice under RM-10 | The owner's existing Ubuntu computer, 64-bit Intel or AMD, specifications unknown until preflight runs | Open |
| OD-04 | RM-02 | After the first measurements, will you accept the measured limits (how many tasks run at once, how long a task may take, how much disk and memory PraxisMesh may use) as the first version's targets? | Accept the measured values with the safety margin shown in the report; revisit when the workload changes | Closure evidence for PR-05 and DO-11; any later scale-out (PM-C17-04, PM-C01-05) | One task at a time; no capacity or availability promise | Open; asked after build task B14 |

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Created; added RM-02 decisions OD-01 to OD-04 |
