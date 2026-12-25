# RM-12 Design Package: Accessible UI and Design-System Boundary

| Document control | Value |
| --- | --- |
| Identifier | PM-REV-030 |
| Revision | 0.2 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; author-level; unreviewed; no acceptance, approval, selection or test result claimed |
| Package | [RM-12](../REMEDIATION_PLAN.md#rm-12--accessible-ui-and-design-system-boundary) |
| Decision | [ADR 0022](../adr/0022-terminal-interaction-contract-ui-gate.md) (Proposed) |
| Builds on | [PM-REV-021](2026-12-25-rm02-design-package.md) to [PM-REV-029](2026-12-25-rm11-design-package.md) with [ADR 0012](../adr/0012-minimal-single-host-topology.md) to [ADR 0021](../adr/0021-test-traceability-tiers-engineering-acceptance.md) (PM-REV-021, ADR 0012 and ADR 0013 approved by the owner on 2026-12-25; the others proposed, unreviewed); [PM-32](../UI_DESIGN_SYSTEM.md), [PM-13](../DASHBOARD.md), [PM-27](../DELIVERY_SCOPE.md), [ADR 0011](../adr/0011-design-system-licensing.md) and [PM-REV-010](2026-12-20-ui-licensing-directive.md) (owner-approved direction) |

## Purpose and scope

Give the owner what is needed to approve the RM-12 decision and give a developer what is needed to start building: the applicable controls, an ordered build plan and a disposition for the one RM-12 finding, UI-01. Scope is the user interfaces the first version actually has (the `praxis` command line, the approval helper, the desktop notification and the login banner), how PM-32's design-system and accessibility requirements apply to them, how untrusted text is displayed safely, and the gate a browser interface must pass before it is built. It builds on PM-32, PM-13 and [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and does not restate them. The command set, error codes, response schemas, approval helper and alerts designed in earlier packages are reused, not redesigned.

## 1. Recommendation

Keep the first version command-line only, as PM-27 already provides, and meet PM-32 in terminal form instead of building a dashboard. One small output module, using only the Python standard library, writes everything the command line, the approval helper, the notification and the login banner show: it turns control characters and bidirectional controls in untrusted text into visible escapes, uses colour only through five semantic roles mapped to the terminal's named colours (so the terminal's own light, dark or high-contrast theme applies), honours `NO_COLOR`, wraps to the terminal width instead of truncating, and never animates. One versioned, library-neutral vocabulary file holds the roles, task state labels, severity words, error messages with next actions and exit codes; a later browser interface must reuse it. Every scoped command shows its scope, every displayed item its classification, and model-derived content its derivation. Accessibility is checked by transcript rules on every pull request and by one manual review with a screen reader, a high-contrast theme and enlarged text before the first release. No browser interface, listener, component library, frontend toolchain or bundled UI asset is added; a browser interface waits for a UI gate that the owner opens (OD-19). Reasons and the comparison are in ADR 0022.

## 2. Controls that apply to this decision

Only first-version needs are listed. "Portion" means the part of the PM-V case that the first version can exercise; the rest waits for the gate in the next table. All verification cases are planned and unexecuted. Framework links per subcontrol are in PM-45 and are not repeated. Accessibility is an owner-approved design requirement (PM-32), not a PM-C subcontrol; its checks are listed with the build tasks and claim no conformance.

### Applicable to the first version

| Subcontrol | Verification | What the first version must show | Build task | Qualifying package |
| --- | --- | --- | --- | --- |
| PM-C15-04 Action-bound human approval | PM-V15-04 (display portion) | Untrusted text cannot move the cursor, erase or rewrite lines, change the title, create hidden links or reorder characters in any command or in the approval helper; approval and publication commands have no `--yes`, `--force` or `-y` | U01, U04 (with W04) | RM-05 / RM-12 |
| PM-C15-08 Model-derived content provenance and labelling | PM-V15-08 (presentation portion) | Derived content is shown labelled `derived` with model and version and `stale` when superseded; a response that carries model output without its label is shown as an invalid response, never as plain content | U03 | RM-04 / RM-06 |
| PM-C05-03 Scoped grants and effective authorization | PM-V05-03 (presentation portion) | An object in another tenant and a missing object give identical output apart from the correlation ID; scoped create and search commands need an explicit scope; the CLI never receives, then hides, out-of-scope data (CLI row of the I12 matrix) | U02, U03 (with I12) | RM-03 |
| PM-C06-03 Retrieval and derivatives | PM-V06-03 (presentation portion) | Classification is shown on every displayed knowledge item and task output in human and `--json` output; redaction does not remove the label | U03 | RM-06 |
| PM-C10-05 Evidence access and lifecycle | PM-V10-05 (CLI error portion) | An error shows only the closed code, the vocabulary message, the next action and the correlation ID; a server message, path, query or synthetic canary is never printed | U02 | RM-08 / RM-11 |
| PM-C09-03 Supply chain and licensing | PM-V09-03 (UI asset portion) | A font, icon set, image, stylesheet or script bundle added without a review record fails the D06 check; a second package ecosystem manifest (for example `package.json`) is refused before the UI gate | U05 (with D06) | RM-07 |
| PM-C12-02 Detection and escalation | PM-V12-02 (alert presentation portion) | Notification and login banner text start with a severity word and are understandable without colour or icon; detail text is sanitized | U05 (with O02) | RM-09 |

### Controls that wait, and their gate

Waiting never means waived; each blocks the named gate until verified.

| Control or requirement | Why it waits | Gate |
| --- | --- | --- |
| PM-32 web design tokens (colour values with contrast checks for light, dark and system themes, typography, spacing, breakpoints), component foundation comparison by prototype, PM-13 wireframes | No browser interface in the first version (OD-19 working assumption) | UI gate (ADR 0022) |
| PM-32 automated and manual WCAG 2.2 AA tests in a browser; PM-16 TypeScript and Playwright rows (the RM-11 browser tier) | Same | UI gate |
| PM-C05-04 browser sign-in and session enforcement; PM-C03-03 mediation of a local web listener; PM-C06-03 browser-side caching, realtime updates and export exposure | No listener other than the Unix sockets (ADR 0012) | UI gate |
| PM-C15-04 approval from a browser | Approval stays in the W04 terminal helper; a browser approval needs the stronger confirmation that OD-08 leaves to the owner | UI gate and the OD-08 stronger confirmation |
| PM-C09-03 frontend dependency, font and icon licence review, notices and SBOM entries for distributed UI assets | No UI asset or frontend dependency exists | UI gate; distribution to others (OD-13) |
| PM-C01-03 applicability of accessibility law and contractual accessibility obligations (assessed with the PM-48 jurisdiction profile, not an exhaustive country mapping) | Only the owner uses the first version (OD-06) and it is not given to others (OD-13) | Before distribution to others, Team mode, or any public-sector or client use |
| PM-C11-03 and PM-C01-06 independent accessibility and design review | No independent reviewer named (OD-18, BL-002) | Before UI-01 closure or any UI release acceptance |
| Requirement-level framework mapping of these controls | Source and mapping work under BL-004 to BL-008 | Before affected ADR approval |

## 3. Build plan

Same repository layout and test conventions as PM-REV-021 section 3 and PM-REV-029, plus `src/praxismesh/cli/render.py`, `src/praxismesh/cli/vocabulary.py`, `src/praxismesh/cli/confirm.py`, `contracts/ui/v1/`, `tools/ui/` (standard-library checkers) and `tests/ui/` (sanitizer corpus and golden transcripts). Test IDs are `U<task>-P<n>` (positive) and `U<task>-N<n>` (negative), registered in the T01 plan; the corpus and transcripts are registered in the T02 fixture manifest. All U tests run in the `pr` tier except where stated. No task has been started.

### Combined order with RM-02 to RM-11

D01 → D02 → D03 → D04 → D05 → B01 + D06 + D07 + D08 → T01 → T03 → T04 → T09 → T06 → B02 → B03 + T02 → **U01** → I01 → I02 → I09 → I03 → B04 + I04 → I05 → W01 → W02 → **U02** → K01 → B05 → W03 → I06 → B10 → K02 → B06 → B08 → D09 → B07 → G01 → G02 → G03 → B09 → I07 → K03 → K05 → G04 → B11 → G05 → K06 → G06 → K09 → D10 → W04 → W05 → W06 → K04 → B12 → **U03** → **U04** → I08 → G07 → W07 → T05 → G08 → Q01 → Q02 → Q03 → Q04 → Q05 → Q06 → Q07 → Q08 → O01 → O02 → **U05** → O07 → B13 → I10 → K07 → K08 → K10 → O03 → O04 → O05 → O10 → I11 → I12 → T08 → D11 → O08 → O09 → T07 → W08 → O06 → K11 → G09 → Q09 → K12 → D12 → O11 → Q10 → Q11 → B14 → I13 → G10 → W09 → K13 → D13 → O12 → O13 → Q12 → T10 → **U06** → B15.

U01 can start as written once B01, T01 and T02 are merged; U02 once W01 and W02 are merged. U01 comes before W04 so the approval helper uses the shared sanitizer from the start. Commands added after U04 must pass the U01 output check and the U04 lint when they land.

### Changes to earlier tasks

| Task | Change | Reason |
| --- | --- | --- |
| B01 | No command-line framework dependency (`argparse` only); import contract: inside `cli`, only `render.py` writes to standard output or standard error | One output path to sanitize (ADR 0022 C1) |
| B12 | Task commands are built on the U01 output module; `praxis task wait` prints one line per state change and a heartbeat line at most every 60 seconds (placeholder), never a spinner | PM-32 feedback; screen readers |
| W04 | The helper displays fields through U01 `sanitize_text` with the shared corpus, uses vocabulary labels and severity words, and its expiry message says how to request a new challenge; the output module is part of the helper's pinned file set and digest | One sanitizer; renewable time limit; helper integrity unchanged |
| W07 | The snapshot test covers `contracts/ui/v1/`; a conformance test per read command checks that `--json` output is the response body, schema-valid, with no human text | Vocabulary versioned like other contracts |
| O02 | Notification and banner text are built from the vocabulary with the severity word first and sanitized detail; covered by U05 transcripts | PM-C12-02 presentation portion |
| D06 | The licence and asset check treats fonts, icon sets, images, stylesheets and script bundles as reviewed assets, and refuses a second package ecosystem manifest or lockfile until the UI gate is recorded as open | PM-C09-03 UI asset portion; scope control |
| I12 | The CLI row of the isolation matrix also asserts that no other-tenant canary appears in human or `--json` output | PM-V05-03 presentation portion |
| T01 | Plan holds U01 to U06 and their tests | Traceability |

### U01 — Output module and terminal-safe display

- **Creates:** `src/praxismesh/cli/render.py`; `tests/ui/corpus/` (sanitizer cases: ECMA-48 control sequences, OSC title and hyperlink sequences, BEL, C1 controls, carriage return, backspace, bidirectional and line-separator controls, non-Latin text, emoji); `tests/ui/test_render.py`; `tools/ui/output_check.py` (standard library `ast` walk of `src/praxismesh/cli/`).
- **Interfaces:** `sanitize_text(value: str) -> str`: keeps printable characters and newline, expands tab to spaces, writes C0 and C1 controls and DEL as `\xNN`, and U+061C, U+200E, U+200F, U+2028, U+2029, U+202A to U+202E and U+2066 to U+2069 as `<U+NNNN>`. `color_enabled(stream, env, flag) -> bool`: false unless the stream is a terminal, `NO_COLOR` is unset or empty and `TERM` is not `dumb`; `--color=never|auto|always` overrides. `Output(stream, color, width)` with `message(severity, text)`, `field(label, value)`, `table(columns, rows)` and `heading(text)`; values passed to `field` and `table` are always sanitized; only vocabulary labels are trusted. Roles `success`, `info`, `warning`, `danger`, `muted` map to named foreground colours and bold only. Width from `shutil.get_terminal_size` (80 when unknown); wrapping by words; a table wider than the terminal is written as `label: value` lines; an identifier longer than the width goes on its own line unbroken. `output_check.py` fails on `print`, `sys.stdout.write`, `sys.stderr.write` or `os.write` inside `cli` outside `render.py`.
- **Depends on:** B01, T01, T02.
- **Tests:** U01-P1 printable ASCII, accented Latin, non-Latin scripts and emoji pass unchanged. U01-N1 a synthetic model output with cursor movement, erase line and clear screen sequences is shown with visible escapes, and byte 0x1B never reaches the stream (PM-V15-04 display portion). U01-N2 OSC window title, OSC 8 hyperlink and BEL are shown visible. U01-N3 a right-to-left override that would reorder a file name is shown as `<U+202E>`. U01-N4 the single-byte C1 control U+009B is shown as `\x9b`. U01-N5 a carriage return or backspace inside a value cannot overwrite earlier characters. U01-N6 with `NO_COLOR=1` on a terminal, with output to a pipe and with `TERM=dumb`, no escape byte is written; `--color=always` into a pipe writes colour. U01-N7 a `print` added to a `cli` module fails `output_check.py`. U01-N8 requesting a style outside the five roles (faint, blink, italic, 256-colour or true colour) raises. U01-N9 at width 40 a three-column table becomes `label: value` lines and every value of the fixture is present in full.
- **Done when:** all tests pass in CI; the corpus is registered in the T02 manifest; `output_check.py` runs in the `pr` job.

### U02 — Vocabulary, error rendering, exit codes and `--json`

- **Creates:** `contracts/ui/v1/vocabulary.json` and `contracts/ui/v1/vocabulary.schema.json`; `src/praxismesh/cli/vocabulary.py`; `src/praxismesh/cli/errors.py`; the shared parent parser with `--json`, `--color` and `--scope`; `tests/ui/test_vocabulary.py`.
- **Interfaces:** vocabulary entries: `roles` (five); `severities` (`OK`, `INFO`, `WARNING`, `BLOCKED`, `ERROR`, each with a role); `task_states` (every W01 state with label, role and a one-sentence meaning); `errors` (every W02 closed code with message, next action and exit code); `exit_codes` (0 success; 1 `internal` and unknown codes; 2 usage, `invalid_request`, `payload_too_large`, `unsupported_version`; 3 `not_found`, `denied`; 4 `conflict`, `illegal_transition`, `approval_invalid`; 5 `rate_limited`, `queue_full`, `budget_exhausted`, `dependency_unavailable`; 6 `outcome_uncertain`). `render_error(envelope) -> (lines, exit_code)` prints the severity word, vocabulary message, code, next action and correlation ID; the server `message` field is not printed. With `--json`, standard output carries only the response body or error envelope as received, and the exit code is the same; nothing else is written to standard output. Unknown keys in the vocabulary fail loading.
- **Depends on:** U01, W01, W02.
- **Tests:** U02-P1 every W01 state and W02 code has exactly one entry. U02-N1 a state or code added to the code lists without a vocabulary entry fails. U02-N2 an unknown code from a fixture server renders as `internal`, exit 1, with the correlation ID. U02-N3 an envelope whose server message contains a synthetic canary and a file path produces output containing neither (PM-V10-05 CLI error portion). U02-N4 `show` of an object in another tenant and of a missing object give identical output apart from the correlation ID, both exit 3 (PM-V05-03 presentation portion). U02-N5 `--json` with `--color=always` on a terminal writes the body only, with no escape byte or human text. U02-N6 a vocabulary file with an unknown key, a missing role or an exit code outside the table fails loading.
- **Done when:** all tests pass; every command existing at that time uses `render_error`.

### U03 — Scope, classification and derivation display

- **Creates:** scope header and item labels in `src/praxismesh/cli/` for `task show | status | wait`, `knowledge search | show` and artifact listing; `tests/ui/test_scope_provenance.py` against a fixture server.
- **Interfaces:** commands that create or search scoped data require `--scope <id>`; there is no stored "current scope" in the first version. Commands on an existing object print the scope the server returns for it. Each displayed item shows `classification: <label>`; derived items show `derived: <model>@<version>`, and `stale` when K06 has marked them superseded. A response field that the schema marks as model- or tool-derived but which arrives without a derivation label is shown as `ERROR invalid_response` and its content is not displayed.
- **Depends on:** U02, B12, K05, K06, I04.
- **Tests:** U03-P1 `task show` of a validated candidate prints scope, state label, classification and derivation. U03-N1 `task submit` or `knowledge search` without `--scope` exits 2 and sends no request. U03-N2 a fixture response with model output lacking its derivation label is refused as invalid, and its text does not appear (PM-V15-08 presentation portion). U03-N3 a restricted item shows its classification in human and `--json` output, also after redaction of its text (PM-V06-03 presentation portion). U03-N4 a superseded derived item is shown `stale`.
- **Done when:** all tests pass; the I12 CLI row asserts the canary condition.

### U04 — Command grammar, help and confirmation of irreversible commands

- **Creates:** `tools/ui/cli_lint.py` (walks the `argparse` tree built by the CLI); `src/praxismesh/cli/confirm.py`; help topics `scopes`, `approvals`, `exit-codes` and `accessibility` (how to turn colour off, use `--json`, and what the output looks like at narrow widths); command tags `read`, `change`, `irreversible`, `approval`, `publication`.
- **Interfaces:** lint rules: command paths are `<noun> <verb>`; every command has a help line, a tag and at least one example; shared concepts use only the shared parent options; no `--yes`, `--force` or `-y` on commands tagged `irreversible`, `approval` or `publication`; every `read` command accepts `--json`; every `irreversible` handler is wrapped by `confirm.require`. `confirm.require(object_id)`: when standard input is a terminal, asks for the identifier to be typed and aborts with exit 2 on a mismatch; otherwise requires `--confirm <id>` equal to the target. Unknown commands get the nearest valid command from `difflib` and exit 2.
- **Depends on:** U02, B12.
- **Tests:** U04-P1 the current command tree passes lint. U04-N1 a command without help, tag or example fails. U04-N2 adding `--yes` to `approve` or to a publication command fails lint (PM-V15-04 display portion). U04-N3 an irreversible command run without a terminal and without `--confirm` exits 2 and sends nothing. U04-N4 `--confirm` with a different identifier exits 2 and sends nothing. U04-N5 an identifier piped on standard input is not accepted as confirmation. U04-N6 an `irreversible` handler not wrapped by `confirm.require` fails lint. U04-N7 a `read` command without `--json` fails lint.
- **Done when:** all tests pass; `cli_lint.py` runs in the `pr` job.

### U05 — Accessibility transcripts, alert text and asset rule

- **Creates:** `tests/ui/transcripts/` golden transcripts, each recorded in plain mode, in colour mode and at widths 80 and 40, for: task submit, status, wait and show with derived output; knowledge search; the W04 helper display with a fixture challenge and its expiry message; alert list; notification text; login banner; `praxis doctor`; one error per exit code. `tools/ui/transcript_rules.py`; `tests/ui/test_transcripts.py`; D06 fixture cases for UI assets; manual review template `docs/reviews/ui-manual-review-template.md`.
- **Interfaces:** rules: plain transcripts contain no byte 0x1B or 0x9B, no carriage return and no backspace; removing the colour sequences from a colour transcript gives the plain transcript byte for byte; every coloured span sits on a line whose severity word or state label has the same role, so colour is never the only carrier of meaning; only the role sequences appear (no faint, blink, italic, 256-colour or true colour); at width 80 no line is longer than 80 columns except a lone identifier; at width 40 every value of the fixture is present without an ellipsis; every message line starts with a severity word, or is a `label: value` line or a table row; notification and banner text start with a severity word. Manual review, before the first release and after any change to the vocabulary or `render.py`: the owner runs the transcript flows in the default Ubuntu terminal with the Orca screen reader, with a high-contrast theme, with a light and a dark theme, and at 200 percent text size, and records for each flow whether it was understood, any problem and the issue opened. The record is evidence for review, not a conformance claim.
- **Depends on:** U01 to U04, W04, O02, D06.
- **Tests:** U05-P1 all transcripts pass the rules. U05-N1 a fixture line where two states differ only by colour fails. U05-N2 a carriage-return progress update fails. U05-N3 a line wider than 80 columns at width 80 fails; a value cut with an ellipsis at width 40 fails. U05-N4 a faint or blinking sequence fails. U05-N5 a security alert notification whose text lacks a severity word fails (PM-V12-02 alert presentation portion). U05-N6 a font file or icon set added without a review record fails the D06 check, and a `package.json` fails while the UI gate is closed (PM-V09-03 UI asset portion). U05-N7 an expired approval challenge leaves the task `awaiting_approval` and the message tells the owner how to request a new challenge.
- **Done when:** all tests pass in CI; the manual review has been carried out once and recorded, with any problem filed as an issue.

### U06 — UI and accessibility evidence record

- **Creates:** an evidence record under `docs/reviews/`: vocabulary file digest, sanitizer corpus and transcript digests from the T02 manifest, U01 to U05 results from a T08 bundle, `cli_lint.py` and `output_check.py` output, the D06 asset rule result, the manual review record, and the waiting controls with their gates, including the UI gate criteria from ADR 0022.
- **Depends on:** U01 to U05, T08, T10.
- **Done when:** submitted for independent review. Submission does not close UI-01.

## 4. Finding disposition

The finding stays open. Register status ("Design addressed — verification open") is unchanged.

| Finding | Design treatment | Evidence that would close it |
| --- | --- | --- |
| UI-01 candidate/preference ambiguity and incomplete design-system acceptance | No library, framework, toolchain or token format is selected or preferred; PM-32 candidates stay candidates and are compared only at the UI gate by prototype. The design system is defined now as a library-neutral vocabulary (roles, states, severities, messages, exit codes) and a terminal interaction contract covering navigation, feedback, width adaptation, themes, accessibility, safe display, scope and provenance; a later interface must reuse the vocabulary. The UI gate lists what a browser interface needs before it is built | Approved ADR 0022; U01 to U05 results in a T08 bundle; the manual review record; the U06 record reviewed by an independent reviewer (OD-18). For the browser parts of PM-32 (prototype comparison, web tokens, browser WCAG 2.2 AA tests, browser authorization and scope switching, asset licences), evidence from the UI gate tasks once OD-19 opens it |

## 5. Owner decisions

OD-19 (whether the terminal is enough for the first version, and when a browser screen should be built) is added to [PM-49](../OWNER_DECISIONS.md). OD-06 (other users), OD-08 (stronger approval confirmation), OD-13 (distribution to others) and OD-18 (independent reviewer) already cover the other owner choices this package depends on. The output module, vocabulary, exit codes, colour rules, width rules, confirmation rules and the UI gate criteria are technical and decided in ADR 0022.

## 6. Scope challenge

Not in the first version, and why: a web dashboard (no first-version workflow needs it; it would add a TCP listener or proxy, browser sign-in, sessions, CSRF and content security policy to a host that today exposes only Unix sockets, and a browser cannot carry the W04 approval confirmation); a single-page application stack and component library (a second language, build and package ecosystem with its own licence and supply-chain review, for no current user); design tokens with colour values, typography and breakpoints (no interface to check them against; the five roles become the token names later); a full-screen terminal application framework (screen readers generally follow line output better, and transcripts are easier to test; to verify per framework if reconsidered); Click, Typer and Rich (the standard library covers the command set, and markup-interpreting output would need its own protection from untrusted text); fonts, icon sets and themes shipped by PraxisMesh (the terminal provides them); an accessibility scanning service or browser test tools (no browser output); translations (English only, with messages keyed by code so a translation file can be added). None of these removes a control.

Recorded push-back on the RM-12 text: "Define accessible tokens, navigation, feedback, responsive patterns and light/dark/system themes" is met in terminal form now; colour values, typography and breakpoints wait for an interface that uses them. "Evaluate one cohesive foundation" and "Evaluate prototype against WCAG 2.2 AA" move to the UI gate, because evaluating a foundation for an interface that is not being built would be decided again when it is. "Verify authorization, licensing and bundled assets before UI release" is kept: authorization is tested through the I12 CLI row, the first version bundles no UI asset, and the D06 rule keeps it that way until the gate. Whether UI-01 can close on first-version evidence, with the browser parts of PM-32 tracked as UI gate obligations, or must stay open until a browser interface ships, is left to the independent reviewer.

## 7. Assumptions

1. ADR 0012 and ADR 0014 to ADR 0021 hold, including B01, B12, W01, W02, W04, W07, K05, K06, I04, I12, O02, D06, T01, T02, T08 and T10.
2. The owner's terminal emulator follows standard control-sequence handling and named colours, and the Orca screen reader is available from the Ubuntu archive for the supported release; to verify in U05.
3. `argparse`, `shutil`, `difflib`, `unicodedata` and `json` in the supported Python release cover the interfaces above without third-party packages; to verify in U01 and U04.
4. The WCAG2ICT guidance revision that applies WCAG 2.2 to non-web software is *to verify*; the success criteria named in ADR 0022 are applied as design rules, not as a conformance statement.
5. English is the only language of the first version.
6. Placeholders (60-second wait heartbeat, widths 80 and 40, about 60 commands before reconsidering Click) are replaced by reviewed values after the first months of use.
7. Until OD-19 is answered: terminal only; no browser or graphical interface is planned or built; the UI gate stays closed.
8. Named control owners are still pending (BL-007); roles are proposed.

## Related documentation

- [Remediation plan](../REMEDIATION_PLAN.md)
- [Findings register](../FINDINGS_REGISTER.md)
- [UI design system](../UI_DESIGN_SYSTEM.md)
- [Blocker register](../REMEDIATION_BLOCKERS.md)
- [Session continuity](../SESSION_CONTINUITY.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-12 design package; author-level, unreviewed |
| 0.2 | 2026-12-25 | Recorded the owner approval of RM-02 (comment 8077708560) under Builds on; plan unchanged |
