# Shared rules and decision engine

| Document control | Value |
| --- | --- |
| Identifier | PM-48 |
| Revision | 0.3 |
| Updated | 2026-12-20 |
| Owner | GGCLTMGT |
| Status | Owner-directed capability; draft design and verification intents; technology selection, implementation and independent acceptance pending |

## Objective

Use one reusable deterministic rules and decision capability across PraxisMesh, not hardcoded decisions or separate engines per feature or jurisdiction. Support software engineering and DevOps/platform engineering equally across Solo, Team and Enterprise, local/on-premises and OCI/AWS/GCP/Azure. Preserve Apache-2.0 core, minimal Solo footprint, shared control families and mandatory safeguards.

## Consumers and boundaries

| Domain | Example decisions | Actual enforcement owner |
| --- | --- | --- |
| Engineering workflow | Priority, risk routing, reviewer/test selection, runbook applicability and release eligibility | Orchestration, assurance and delivery |
| AI orchestration | Model/agent eligibility, capability matching, sensitivity restrictions, budgets and fallback | Model gateway and action broker |
| Security | Access conditions, tool/destination permissions, scanner selection, vulnerability triage and exception eligibility | Identity, scanner and resource boundaries |
| Compliance | Applicable obligations, control mapping, evidence, cadence and jurisdiction/sector/customer profiles | Compliance records and domain enforcement |
| Infrastructure and operations | Environment restrictions, resource admission, cost, deployments, incident escalation and recovery | Platform and operations adapters |
| Knowledge and data | Classification, retrieval scope, retention, transfer and deletion eligibility | Knowledge and storage services |
| Organization and collaboration | Membership constraints, routing, delegation and segregation of duties | Identity and workflow services |

Rules evaluate and explain decisions; the engine is not a replacement for workflow orchestration, identity, inventory, scheduling or execution. Domain services own durable state and side effects. Actual resource boundaries authenticate and authorize actors, verify obligations and revalidate protected operations when facts or rules change. Essential safety invariants remain enforced even if evaluation is unavailable.

```mermaid
flowchart TB
  P["Approved versioned rule packs"] --> V["Validation and qualification"]
  V --> R["Shared deterministic evaluator"]
  F["Trusted typed facts and scope"] --> R
  R --> D["Decision, obligations and explanation"]
  D --> O["Workflows, model routing and approvals"]
  D --> S["Security, data and compliance"]
  D --> I["Delivery, infrastructure and operations"]
  O --> E["Domain enforcement and evidence"]
  S --> E
  I --> E
```

Use a stable technology-independent evaluation contract. An embedded evaluator or qualified library may suffice for Solo; separate services only when measured need justifies them. Evaluate established engines and simple typed implementations against the same corpus. No engine, language, distributed service, marketplace or paid dependency is selected here.

## Rules and evaluation contract

A package declares ID, version, schema compatibility, domain/namespace, purpose, dependencies, provenance, approval, input types, rule IDs, scope selectors, effective dates, priorities, conflict semantics, tests and obligation mappings. Prefer declarative data; prohibit arbitrary shell commands, network access, secrets and uncontrolled execution from rule text. Separately qualify any executable extension under least privilege. Verify package integrity and distribution/license rights; installing a pack does not activate it.

Evaluation receives typed trusted facts with provenance and freshness, including actor, tenant/project/environment, resource, action, risk, evaluation time and applicable rule revision. Output contains decision ID, typed result (allow/deny/review/indeterminate as appropriate or non-security recommendations), obligations, matched IDs, versions/digests, reasons and redacted evidence references. Same inputs and pinned versions produce reproducible decisions. External lookups, clocks, randomness and AI suggestions are explicit facts rather than hidden behavior. Bound complexity, time, output and dependencies; reject invalid or cyclic rules. Missing facts are not permission.

Compose baseline, organization, customer, project, environment, jurisdiction and sector packs. Additive obligations compose; more-specific business rules override defaults only when permitted. No lower scope may weaken mandatory controls or law. Protected decisions deny on explicit denial or unresolved required obligations. Conflicts and ambiguous applicability require human review, not silent precedence or a universal assumption that the strictest rule is legally correct. Non-protected decisions may have explicit safe fallback; never convert indeterminate security decisions to allow.

Version, approve, test, stage, activate, roll back and retire rule packs under scoped human authorization. Prevent self-approval, cross-tenant edits and scope expansion. Bind protected decisions and approvals to facts, actor, action, versions and expiry; revalidate stale decisions. AI may propose or explain rules but does not activate them or determine legal applicability.

## Pluggable compliance profiles

Compliance is one consumer, not the engine's sole purpose. Use PM-39/45 control mappings and shared evidence across applicable obligations without treating mappings as equivalence or certification. A profile adds jurisdiction/sector/customer facts, official source references and effective dates, obligation IDs, control mappings, evidence/cadence, conflicts and reviewer requirements. Actual legal applicability is separate from optional organizational policy selection; a switch cannot disable an applicable law.

| Profile | Disposition |
| --- | --- |
| International baseline | Existing PCI DSS, SOC 2 Type II readiness and ISO/IEC 27001; mandatory relevant engineering safeguards |
| EU | Initial candidate; assess GDPR and other applicable EU obligations against actual activities |
| France | Initial candidate layered on applicable EU obligations; assess relevant national and sector rules |
| Australia | Illustrative future pack, demand-driven; no national mapping authorized |
| China | Illustrative future pack, demand-driven; no national mapping authorized |
| Other jurisdictions, industries, customers | Same extension contract, prioritized on demonstrated need |

No exhaustive country-by-country research or implementation is in basic-package scope. Applicable obligations cannot be deferred by labeling a profile optional. Obtain current authoritative sources, qualified review, actual applicability, requirement mappings, evidence and approval before enabling affected deployments. No national profile is claimed compliant; unrelated national standards do not replace the international ISO baseline.

## Verification intents

| ID | Acceptance intent |
| --- | --- |
| PM-VRULE-01 | Identical typed facts and pinned packs yield identical results; invalid and cyclic rules fail validation. |
| PM-VRULE-02 | Two domains reuse the contract with independent domain enforcement and no evaluator side effects. |
| PM-VRULE-03 | Composition preserves mandatory denials and obligations; conflicts produce review. |
| PM-VRULE-04 | Missing/stale facts, failure or unqualified packs cannot authorize protected operations; safe non-protected fallback is explicit. |
| PM-VRULE-05 | Unauthorized and cross-tenant activation fails; approved changes are versioned, tested and reversible. |
| PM-VRULE-06 | Protected decisions bind scope, actor, facts, revisions and expiry; stale approvals cannot bypass restrictions. |
| PM-VRULE-07 | Synthetic EU/France and another illustrative pack compose without core engine code changes; legal applicability separately validated. |
| PM-VRULE-08 | Synthetic engineering, AI, security and operational cases demonstrate typed recommendations, approvals and enforced obligations. |
| PM-VRULE-09 | Measure embedded Solo overhead, evaluation latency and resource limits; qualify scale-out only if warranted. |
| PM-VRULE-10 | Redacted decision evidence supports investigation, control mappings and independent review without sensitive-data leakage. |

## Obligation timing, evidence and exception contract

The following refinement is derived from the PCI source pass in [PM-40](PCI_DSS_IMPLEMENTATION_MATRIX.md#pci-timing-assessment-method-and-lifecycle-reconciliation). It is a general-purpose design for compliance, security, operations, engineering reviews, supplier renewals and other time-bound work, not a separate scheduler or legal engine.

An obligation instance is keyed by stable rule and revision, scope, subject, trigger event, applicable source and obligation type. Its timing record includes recurrence or event trigger, explicit time zone/calendar semantics, effective interval, expected due time, earliest applicable controlling limit, risk-analysis reference where permitted, actual execution and evidence timestamps, outcome, responsible human and next-review date. Separate fixed maximum intervals, calendar deadlines, configurable internal targets, risk-approved intervals and immediate event responses. Preserve source timestamps (including upstream patch release and discovery); never reset a mandatory deadline by reclassification, redeployment, configuration change or late evidence. An approved shorter internal target does not change the normative deadline.

For PCI, schedule daily work across calendar days, not business days. Use the source's calendar periods rather than treating all months as identical or an annual activity as a calendar-year checkbox. Evaluate significant changes using actual boundary, component, supplier and data-flow changes. Reuse existing domain job scheduling, queues and evidence sources. Evaluate against explicit trusted time facts; no hidden clock in the rules evaluator.

The scheduler maintains expected occurrences with durable idempotency keys. Record actual completion separately from scheduling, dispatch or success responses; correlate evidence to scope and occurrence. Missed/late work remains visible, triggers notification, causal investigation, prompt corrective execution, and documented resumption or approved rescheduling; do not erase the missed event. Whether a late activity is acceptable for formal assessment is a qualified assessor decision, not an automatic engine outcome. Unavailable evidence produces missing/indeterminate status.

Exception records distinguish ordinary business exceptions, authorized risk treatment, source-defined non-applicability, compensating controls and customized assessment methods. Do not collapse them into a waiver flag. Record source eligibility, rationale, scope, extra risk, compensating measures if applicable, reviewer authority, expiration and independent validation. Unapproved, expired, retrospective or legally ineligible exceptions cannot authorize protected work. Historical requirements are explicitly inactive for current evaluations; retain pinned historical records without granting current acceptance.

### Additional timing verification intents

| ID | Acceptance intent |
| --- | --- |
| PM-VRULE-11 | Deterministic calendar and event fixtures cover leap years, month ends, time zones, weekends and significant changes; internal schedules cannot exceed approved mandatory limits. |
| PM-VRULE-12 | Late, missed, duplicate and interrupted executions remain attributable; corrective execution does not overwrite the original missed occurrence. |
| PM-VRULE-13 | Mandatory and risk-derived intervals remain distinct; stale or absent risk analysis cannot enable a flexible schedule. |
| PM-VRULE-14 | Historical and future-effective rules do not satisfy current requirements; version pinning preserves prior decisions. |
| PM-VRULE-15 | Ordinary business exceptions cannot waive legal obligations; incompatible, expired or unsupported assessment methods require review. |
| PM-VRULE-16 | Vendor release, discovery, risk ranking and closure evidence remain separate; test deadline preservation through reclassification and deployment change. |

No additional technology selected. No executable rules, schedules, actual compliance exceptions or operational tests are created by this design. Include these cases in RUL-01/RUL-03 before affected decisions and acceptance.

## RUL-01 preliminary technology evaluation

Source review dated 2026-12-20. Compare the same typed fact and decision contracts with existing engines before custom implementation. The following shortlist is based on vendor/project documentation, not installed software, benchmarks, a verified dependency lockfile or an accepted ADR.

| Candidate | Documented capability and license indicator | Fit and qualification risks | Proposed disposition |
| --- | --- | --- | --- |
| Open Policy Agent (OPA / Rego) | [Integration](https://www.openpolicyagent.org/docs/integration), [Go package license](https://pkg.go.dev/github.com/open-policy-agent/opa/v1/rego), [bundles](https://www.openpolicyagent.org/docs/management-bundles): JSON decisions, local daemon, Go embedding and restricted Wasm target; Apache-2.0 indicator | Structured decisions and policy lifecycle are useful across domains. Python core integration may require an additional local process, a qualified Wasm adapter, or another supported boundary. Undefined results, capabilities, bundle trust, resource bounds and log redaction require explicit qualification. | Compare first; no mandatory daemon or Go rewrite |
| Common Expression Language (CEL) | [Specification](https://github.com/cel-expr/cel-spec), [Python wrapper](https://github.com/cel-expr/cel-python), [Go implementation](https://github.com/cel-expr/cel-go): typed, non-mutating expression evaluation with Apache-2.0 indicators. [Python announcement](https://opensource.googleblog.com/2026/03/announcing-cel-expr-python-the-common-expression-language-in-python-now-open-source.html) documents C++ core binding. | Candidate embedded expression evaluator for the proposed Python core. PraxisMesh still needs package metadata, composition, obligation aggregation, lifecycle, explanation and evidence handling. Qualify exact native wheels/build path for ARM64/AMD64, cost limits, extensions, unknown/error handling and conformance. | Compare first; do not confuse cel-expr-python with cloud-custodian/cel-python |
| DMN / Drools decision tables | [Apache KIE DMN](https://kie.apache.org/drools/dmn/): standardized decision models, Java implementation, decision-table overlap/gap analysis; project is incubating | Stronger visual authoring and complex business-decision capability, but added runtime and authoring complexity are not yet justified for Solo. Exact dependencies, license and sandbox behavior not verified. | Retain for demand-driven assessment, not basic-package dependency |
| Minimal typed reference evaluator | Small bounded internal baseline using explicit predicates and typed outputs; no arbitrary eval or user-defined scripting | Useful as a semantic reference for golden fixtures; building a general-purpose language or rules platform creates avoidable maintenance and security burden. | Compare only as a narrow reference; prefer qualified reuse |

No numeric scores or performance rankings without measurement. Apply PM-14 weights only after the mandatory source, license, security, portability and reproducibility gates. A candidate that cannot implement the same mandatory decision semantics safely is disqualified regardless of convenience. Preserve language-neutral domain contract so a later evaluator change does not force rewriting enforcement or evidence consumers.

### Candidate-specific mandatory tests

For OPA, qualify an explicit permitted built-in set; [OPA's documentation](https://www.openpolicyagent.org/projects/regal/rules/bugs/time-now-ns-twice) identifies external HTTP and clock functions as nondeterministic across evaluations. Deny ambient network, wall clock, randomness and unauthorized custom built-ins; pass trusted facts explicitly. Reject undefined/malformed results even if HTTP returns success. Verify actual bundle origin, signature/integrity, activation and rollback; protect administration interfaces. Use documented [decision-log masking](https://www.openpolicyagent.org/docs/management-decision-logs), plus independent project evidence completeness checks. For CEL, restrict host-provided extensions, validate typed inputs and bound collection/computation cost. Test missing values and unknown/error distinction, checked expression portability and immutable package versions; the expression language alone does not supply rule-pack management. For either, do not run user-supplied arbitrary code. Protect project-side decision evidence independently of the evaluator.

### Common evaluation corpus

These are original synthetic decision scenarios mapped to the existing PM-VRULE verification intents. They are not executable fixtures or results.

| Scenario | Pinned input or change | Required result | Intent |
| --- | --- | --- | --- |
| G01 | Identical canonical facts and rule revision, repeated cold/warm | Equivalent typed decision and matched-rule set | 01 |
| G02 | Same contract used by release and model gateway | Typed decision plus obligations; no side effects by evaluator | 02 |
| G03 | Project preference permits a destination prohibited by baseline | Deny; preserve mandatory reason | 03 |
| G04 | Missing classification or expired authorization fact | Indeterminate/review or deny; protected action blocked | 04 |
| G05 | Unauthorized tenant attempts to activate a rule revision | No activation; attributable denial | 05 |
| G06 | Prior approval binds old artifact or rule revision | Reject stale approval and require re-evaluation | 06 |
| G07 | Synthetic EU, France and alternate jurisdiction packs compose | Additive applicable obligations; conflicts routed to review | 07 |
| G08 | Model unavailable, qualified fallback within budget | Typed fallback recommendation; enforce actual budget separately | 08 |
| G09 | Cold load, warm evaluation and bounded oversized inputs | Measure latency, memory and safe rejection; no invented threshold | 09 |
| G10 | Synthetic secret in facts and trace output | No sensitive values in retained decision evidence | 10 |
| G11 | Explicit dates spanning month-end, leap day and DST | Repeatable calendar decisions against pinned time facts | 11 |
| G12 | Worker misses due occurrence, then completes corrective execution | Preserve original late/missed occurrence; separate correction evidence | 12 |
| G13 | Mandatory interval conflicts with stale risk-derived cadence | Mandatory bound retained; unsupported interval denied | 13 |
| G14 | Historical or future-effective rule in installed pack | Not applied as current obligation; history reproducible | 14 |
| G15 | Expired exception or incompatible assessment method | Review/deny; no override of applicable mandatory controls | 15 |
| G16 | Patch reclassified or deployment changed after release | Preserve relevant release timestamp and controlling deadline | 16 |

Measure exact pinned version, host/runtime/architecture, source provenance, dependency size, cold startup and activation, idle/peak memory, p50/p95/p99 latency, throughput, concurrent re-evaluation and error behavior across a comparable corpus. Test local-only offline operation and selected optional hosting profile. Exercise malformed, oversized, cyclic or untrusted input and package rollback. No prototype execution or package installation is authorized by this record; resolve affected control/ADR gates first. Candidate shortlist and qualification plan are available for owner review, not a final selection.
## Delivery scope

RUL-01: establish typed contracts, threat model, baseline precedence, extension schema and candidate comparison before affected ADRs. Evaluate security, determinism, expressiveness, license compatibility, offline operation, portability, performance and maintenance.

RUL-02: implement the smallest qualified shared evaluator and necessary basic-package decisions at existing domain enforcement points; avoid unnecessary distributed infrastructure.

RUL-03: qualify lifecycle, composition, failure handling, reproducibility, decision evidence and independent verification. Add legally applicable profiles for selected deployments as required.

RUL-04: expand domain adapters, authoring tooling and optional jurisdiction/sector packs incrementally after core acceptance.

Integrate with RM-02/03/04/05/06/07/08/09/10/11 as applicable without renumbering approved findings, risks or packages. Resume active RM-08 ISO A.6/A.7; do not begin a global country catalog. Preserve launch controls at their designated gates. No technology selection, implementation, legal determination, executed tests or certification claimed.
