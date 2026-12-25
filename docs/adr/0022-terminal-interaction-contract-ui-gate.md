# ADR 0022: Terminal interaction contract for the first version and the browser UI gate

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0022 |
| Revision | 0.1 |
| Date | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; unreviewed; not approved |
| Package | [RM-12](../REMEDIATION_PLAN.md#rm-12--accessible-ui-and-design-system-boundary) |
| Design package | [PM-REV-030](../reviews/2026-12-25-rm12-design-package.md) (controls, build plan, finding disposition) |
| Builds on | [ADR 0012](0012-minimal-single-host-topology.md) to [ADR 0021](0021-test-traceability-tiers-engineering-acceptance.md) (all Proposed); [ADR 0010](0010-progressive-delivery.md) and [ADR 0011](0011-design-system-licensing.md) (approved direction); [PM-32](../UI_DESIGN_SYSTEM.md), [PM-13](../DASHBOARD.md) and [PM-27](../DELIVERY_SCOPE.md) (owner-approved design) |

Status: Proposed

## Context and requirements

[PM-32](../UI_DESIGN_SYSTEM.md) and [ADR 0011](0011-design-system-licensing.md) set the approved direction: a design system defined independently of any component library, WCAG 2.2 AA as the accessibility target, light, dark and system themes, one cohesive component foundation chosen by evaluated prototype, and verified licences for every dependency and bundled asset. [PM-27](../DELIVERY_SCOPE.md) keeps the basic package CLI-first: a dashboard may follow once the core workflow works, and the first package must not depend on it. UI-01 records that the candidate libraries were once written as preferences and that design-system acceptance is incomplete.

The earlier proposed decisions already fixed every interface the first version has, and this record does not redesign them:

- the `praxis` command line, talking to the control plane over the human Unix socket, with closed error codes and versioned JSON response schemas ([ADR 0012](0012-minimal-single-host-topology.md) B12; [ADR 0016](0016-task-state-approval-effect-reconciliation.md) W02, W07);
- the approval helper, run in a terminal through `praxis approve`, which shows only server fields with control characters made visible and reads a typed code ([ADR 0016](0016-task-state-approval-effect-reconciliation.md) W04);
- local alerts as a desktop notification and a login banner ([ADR 0019](0019-operational-security-backup-recovery.md) O02);
- the coding-host bridge, which returns schema-valid JSON to an outside coding assistant and offers no approval or publication ([ADR 0015](0015-governed-agent-execution-tool-model-access.md), B12).

No listener other than the Unix sockets is allowed on the host (ADR 0012). There is no browser interface in any earlier package, and the RM-11 browser test rows wait for the RM-12 UI gate ([ADR 0021](0021-test-traceability-tiers-engineering-acceptance.md)).

What is missing, and what this record decides: whether the first version has any graphical or browser interface; how PM-32's design-system requirements (tokens, navigation, feedback, responsive layout, themes, accessibility) apply to the interfaces that do exist; how untrusted text, including model output, is shown safely in a terminal; which presentation dependencies, if any, are used; and what must be true before a browser interface may be built.

**Operating mode:** Solo, one owner, one Ubuntu host, synthetic data only ([PM-45 scope and activation contract](../CONTROL_IMPLEMENTATION_DESIGN.md#scope-and-activation-contract)); no other users (OD-06 working assumption).

**Finding treated:** UI-01.

**Requirements this decision must meet:**

1. The first version has no mandatory UI library, framework or frontend toolchain, and selects none by preference (UI-01, ADR 0011).
2. Every first-version interface applies the PM-32 design-system requirements in a form suited to a terminal: consistent command structure and help (navigation), one vocabulary for states, severities and errors with a next action (feedback), output that adapts to terminal width without losing information (responsive), and colour that follows the terminal's own light or dark theme and is never the only carrier of meaning (themes).
3. Interfaces are usable with a screen reader, magnification and high-contrast terminal themes: plain line-oriented output, no animation, no colour-only meaning, adjustable or renewable time limits, confirmation before irreversible actions, and a structured `--json` form for every read command. The relevant WCAG 2.2 AA success criteria are applied to non-web software through the W3C guidance on applying WCAG to non-web technology (WCAG2ICT; current revision *to verify*); no conformance is claimed.
4. Text that comes from a model, a tool, a repository or another principal cannot move the cursor, rewrite earlier lines, change the terminal title, create hidden hyperlinks or reorder characters on screen; this holds for every command, not only the approval helper (PM-C15-04, PM-C15-08).
5. The interface shows the active scope and the classification and derivation of what it displays, and never filters or hides protected data on the client side; authorization stays on the server (PM-C05-03, PM-C06-03, [PM-13](../DASHBOARD.md) security considerations).
6. Error output contains only the closed code, a fixed message, a next action and the correlation ID; no stack trace, path, query or content (PM-C10-05).
7. No new dependency, listener, service or bundled UI asset (font, icon set, image, stylesheet or script bundle) in the first version; any later one passes the RM-07 licence and asset review (PM-C09-03).
8. The design-system vocabulary defined now (semantic roles, states, severities, messages) is the one a later browser interface must reuse, so consistency does not depend on a library.
9. A browser interface may start only after an explicit gate with its own decision record, prototype evaluation and controls.

## Security, privacy, compliance and licensing impact

Applicable first-version subcontrols, their PM-V verification IDs and the controls that wait are listed in [PM-REV-030 section 2](../reviews/2026-12-25-rm12-design-package.md#2-controls-that-apply-to-this-decision). In summary this decision supplies the presentation portions of PM-C15-04, PM-C15-08, PM-C05-03, PM-C06-03, PM-C10-05, PM-C09-03 and PM-C12-02. Browser authentication and sessions, a local web listener, browser-side data exposure, browser approval, web design tokens and component foundation selection, browser accessibility testing, assessment of accessibility law for distribution to others and independent accessibility review wait for named gates. Framework links per subcontrol are in [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and are not repeated. No PCI DSS, SOC 2, ISO/IEC 27001 or accessibility conformance is claimed.

**Trust boundaries this decision relies on or adds:**

| Boundary | Enforced by | What crosses it |
| --- | --- | --- |
| Untrusted text (model output, tool output, repository content, task instructions, knowledge records, other principals' fields) to the owner's terminal | One output module; every value passes `sanitize_text` before it is written; direct writes to standard output from the `cli` package fail an import and call check (U01) | Visible characters, newlines and visible escapes such as `\x1b` and `<U+202E>` |
| Control plane to CLI | Human Unix socket with peer credentials (ADR 0014); the CLI shows what the server returned and never receives, then hides, data outside the caller's scope | Schema-valid responses and closed error codes |
| CLI to scripts and the coding-host bridge | `--json` prints the server response body unchanged; human formatting never enters it | Versioned JSON (W07) |
| Repository to a frontend toolchain | D06 licence and asset check refuses a second package ecosystem manifest and UI asset files before the UI gate | Nothing before the gate |

**Residual risks:**

- Characters that look alike (for example Latin and Cyrillic letters in a branch name) are not made visible. The approval binding is the candidate hash and the server-built digest shown by the W04 helper, not the name; the helper's fixed field order and labels are the treatment.
- Terminal emulators differ. The contract relies only on standard control-sequence parsing and the 16 named colours; behaviour of a particular emulator or screen reader is checked in the manual review (U05), not assumed.
- Accessibility of the first version is checked by automated transcript rules and one manual review by the owner; there is no independent accessibility reviewer until OD-18 is answered.
- Until a browser interface exists, people who cannot or will not use a terminal cannot use PraxisMesh. This matches the OD-06 working assumption (only the owner) and is revisited through OD-19.

**Licensing:** No new runtime dependency. The command line uses the Python standard library (`argparse`, `shutil`, `unicodedata`, `json`). A screen reader, terminal emulator and their themes used in the manual review are test tools on the owner's host, recorded through D06 review records with use `test_tool` and distribution `not_distributed`; their versions and licences are *to verify* and none is asserted here.

## Alternatives and qualification

Scored qualitatively against the [PM-14](../TECHNOLOGIES.md) selection criteria. No measurement exists; performance entries are *to measure*. Versions, licences and prices are *to verify*.

### Interface of the first version

| Criterion (PM-14 weight) | **U1 Command line only, with a written terminal interaction contract and a browser UI gate (recommended)** | U2 Small local web dashboard rendered on the server by the existing Python process (HTML templates, little or no client script) | U3 Browser single-page application (for example React with TypeScript, Vite and one accessible component foundation such as React Aria, Base UI, Radix UI, Mantine or shadcn/ui) | U4 Full-screen terminal application framework (for example Textual or curses) |
| --- | --- | --- | --- | --- |
| Suitability (25%) | Covers every first-version workflow already designed (submit, status, show, approve, knowledge, alerts, doctor); matches PM-27 CLI-first | Adds a second way to see tasks and knowledge; no workflow needs it yet | Strongest long-term interface; nothing in the first version needs it | Richer layout in a terminal; the same workflows as U1 |
| Security and reliability (20%) | No new listener or session; one output path to sanitize; authorization unchanged | A browser cannot use Unix socket peer credentials, so it needs a TCP listener or a proxy, browser sign-in, session handling, CSRF and content security policy, contrary to ADR 0012's listener allowlist; approval in a browser cannot meet the W04 terminal confirmation | Everything in U2, plus a client bundle, client-side caching and a second package ecosystem with its own supply chain | Same boundary as U1; full-screen redraws make escape handling and transcript testing harder |
| Accessibility (within suitability) | Line output works with screen readers, magnifiers and terminal themes; checkable by transcript | Achievable, but needs browser accessibility tooling and manual testing (PM-16 Playwright rows) | Depends on the chosen foundation; needs the full PM-32 evaluation | Screen readers generally follow full-screen terminal applications poorly (to verify per framework) |
| Licensing (20%) | Nothing new | Template engine and any client script to review (to verify) | Many direct and transitive packages, fonts and icons to review (to verify) | One framework and its dependencies (to verify) |
| Maintainability (15%) | A few hundred lines of output code | A second interface to keep consistent with the CLI | A second language, build and test stack | A framework upgrade path |
| Performance (10%) | Command start time (to measure) | One more request path in the control plane (to measure) | Build and bundle size (to measure) | Start time and redraw cost (to measure) |
| Portability (5%) | Any terminal | Any browser | Any browser | Terminal capability differences |
| Operating cost (5%) | None | None | None | None |

### Command-line toolkit

| Option | Fit | Decision |
| --- | --- | --- |
| **C1 Python standard library: `argparse` for commands and help, a small project output module for rendering, wrapping and sanitizing (recommended)** | No dependency or licence review; plain help text; full control of every byte written | Adopt |
| C2 Click | Established and well documented (licence to verify); adds a dependency for features `argparse` covers here | Revisit if command count makes `argparse` unwieldy |
| C3 Typer with Rich | Pleasant output and tables, but brings Click, Rich and their dependencies (licences to verify), styled output by default and markup interpretation that must itself be kept away from untrusted text | Reject for the first version |

### Where the design-system vocabulary lives

| Option | Fit | Decision |
| --- | --- | --- |
| **V1 One versioned, library-neutral file (`contracts/ui/v1/vocabulary.json`) holding semantic roles, task state labels, severity words, error messages and next actions, and exit codes; read by the CLI now and by any later interface (recommended)** | Consistency independent of any library; testable now; small | Adopt |
| V2 Full design tokens now (colour values, typography, spacing, breakpoints, in a token format such as the Design Tokens Community Group format, status to verify) | No consumer in the first version; values cannot be checked against a real interface | Wait for the UI gate; V1 roles become the token names |
| V3 Strings inside the code | Drifts between commands and interfaces | Reject |

## Decision and consequences

**Recommended:** U1 with C1 and V1.

**Interaction contract (applies to `praxis`, the approval helper, the login banner and the desktop notification)**

| PM-32 requirement | Terminal form in the first version |
| --- | --- |
| Navigation | Commands follow `praxis <noun> <verb>`; the same flag names everywhere (`--scope`, `--json`, `--color`, `--confirm`); every command has help with one example; `praxis help <topic>`; unknown commands suggest the nearest valid one |
| Feedback | Every message starts with one severity word from the vocabulary (`OK`, `INFO`, `WARNING`, `BLOCKED`, `ERROR`); every error shows the closed code, a fixed message, the next action and the correlation ID; task states use the W01 state names with one fixed label each; long waits print a line on each state change, never a spinner or a rewritten line |
| Responsive | Output fits the terminal width reported by the system (80 columns when unknown); text wraps and never truncates; a table that does not fit becomes a `field: value` list; identifiers that cannot wrap go on their own line |
| Themes | Colour only through the five semantic roles (`success`, `info`, `warning`, `danger`, `muted`) mapped to the terminal's named colours and bold, so the terminal's light, dark or high-contrast theme applies; no faint, blinking, italic or 256-colour or true-colour styles; colour only when output is a terminal, `NO_COLOR` is unset or empty and `TERM` is not `dumb`, overridable with `--color=never|auto|always` |
| Accessibility | Removing colour from any output gives exactly the plain output, so colour adds no information; no animation or flashing; renewable time limits (an expired approval challenge can be requested again without losing work); irreversible commands (delete, restore, revoke, reopen) ask for the object identifier to be typed, or `--confirm <id>` when not interactive, and there is no `--yes` on approval or publication; `--json` on every read command |
| Safe display | Every untrusted value passes `sanitize_text`: C0 and C1 control characters (except newline; tab expanded to spaces), DEL, and bidirectional and line-separator controls (U+061C, U+200E, U+200F, U+2028, U+2029, U+202A to U+202E, U+2066 to U+2069) are written as visible escapes; the W04 helper uses the same function and test corpus |
| Scope and provenance | Every command that reads or changes scoped data first prints the active scope; knowledge results and task outputs show their classification; model- or tool-derived content is labelled `derived` with model and version and is never shown as an original observation (PM-C15-08); the CLI never filters protected data on the client |
| Errors and diagnostics | Exit codes: 0 success, 1 internal or unknown code, 2 usage or invalid request, 3 not found or denied (one code; the server already makes a missing and an out-of-scope object identical), 4 conflict, illegal transition or invalid approval, 5 temporarily unavailable or over a limit, 6 outcome uncertain; no stack trace, path, query or content on any output |

**UI gate (before any browser or graphical interface is built)**

A browser or graphical interface is not part of the first version. Work on one starts only when all of the following hold, and its own build tasks are planned then:

1. The owner has asked for it (OD-19) and the core workflow works (PM-27).
2. A new decision record compares at least two component foundations and a server-rendered option by a small prototype of the real task, knowledge and approval workflows against PM-32, and records exact versions, licences, transitive dependencies and distributed assets (to verify at that time).
3. Web design tokens are defined from the V1 roles with contrast checked for light, dark and system themes.
4. The listener, browser sign-in, session, CSRF, content security policy and browser-side data exposure controls are designed and tested (PM-C05-04, PM-C03-03, PM-C06-03), and approvals stay on the W04 terminal helper unless a stronger confirmation is chosen under OD-08.
5. The RM-11 browser test tier (PM-16 TypeScript and Playwright rows) and automated and manual WCAG 2.2 AA tests are planned.

**Consequences**

- The first version adds no dependency, listener, asset or toolchain for its interface. PM-32's requirements are met in terminal form and checked by tests.
- The approval helper, notifications and banner share the same vocabulary and sanitizer as the CLI.
- No component library, framework, styling tool or token format is selected. PM-32 candidates stay candidates.
- Not dependencies of the first version: a web server or listener, a template engine, a client framework or component library, a CSS or design-token tool, Node.js or another package ecosystem, fonts and icon sets, a full-screen terminal framework, Click, Typer and Rich, browser test tools and an accessibility scanning service. Each returns only with the evidence below.
- No applicable control is waived. Browser controls, independent accessibility review and the accessibility-law assessment wait for the gates in PM-REV-030 section 2 and block those gates until verified.
- Earlier build tasks B01, B12, W04, W07, O02, D06, I12 and T01 gain the details listed in PM-REV-030 section 3.

**What would change the recommendation**

| Evidence | Change |
| --- | --- |
| The owner asks for a browser screen (OD-19), or someone who does not use a terminal is to use PraxisMesh (OD-06) | Open the UI gate; prototype U2 and at least one U3 foundation; new decision record |
| Approval needs a richer diff review than a terminal gives | First `praxis task show --diff` through the owner's own pager or editor; a browser view only through the UI gate, with approval still in the W04 helper |
| The manual review shows the line output does not work with the owner's assistive technology | Fix the contract; reconsider U4 only if a framework is shown to work better with that technology |
| Command count or help consistency outgrows `argparse` (for example more than about 60 commands) | C2 Click, after licence review |
| Distribution to others (OD-13) or Team mode | Assess applicable accessibility law and obligations (PM-C01-03) and plan independent accessibility review before that release |
| A second consumer needs the vocabulary in another language | Message catalogue keyed by code is already in V1; add a translation file per language |

## Implementation and verification

Build tasks U01 to U06, their interfaces, dependencies, positive and negative tests and done conditions are in [PM-REV-030 section 3](../reviews/2026-12-25-rm12-design-package.md#3-build-plan), interleaved with the RM-02 to RM-11 tasks. Acceptance evidence maps to the PM-V portions in section 2. No task has run; no test result or measurement exists.

Before approval: owner answer to OD-19, or acceptance of its working assumption, in [PM-49](../OWNER_DECISIONS.md); approval of ADR 0012, ADR 0016 and ADR 0021 or equivalent decisions; independent review of this record; and the RM-08 gates for affected ADR approval recorded in [PM-46](../REMEDIATION_BLOCKERS.md) (BL-004 to BL-008). Build tasks may start only after the RM-07 repository bootstrap safeguards (D01 to D05) are in place for executable code.

## Related documentation

- [UI design system](../UI_DESIGN_SYSTEM.md)
- [Dashboard](../DASHBOARD.md)
- [Delivery scope](../DELIVERY_SCOPE.md)
- [License governance](../LICENSE_GOVERNANCE.md)
- [ADR 0011](0011-design-system-licensing.md), [ADR 0016](0016-task-state-approval-effect-reconciliation.md), [ADR 0021](0021-test-traceability-tiers-engineering-acceptance.md)
- [Owner decisions](../OWNER_DECISIONS.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-12 terminal interaction contract and browser UI gate decision; unreviewed |
