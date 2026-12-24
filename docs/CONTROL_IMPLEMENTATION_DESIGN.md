# Shared Control Implementation and Verification Design

| Document control | Value |
| --- | --- |
| Identifier | PM-45 |
| Revision | 0.34 |
| Updated | 2026-12-24 |
| Owner | GGCLTMGT |
| Status | Proposed project control designs under approved RM-08; normative mapping, owners, qualification and verification pending |

## Scope and responsibility

Apply to PraxisMesh and its authorized project resources, not enterprise-wide administration. All seventeen control families are engineering-baseline relevant at the project level; individual framework requirements and particular deployment mechanisms still require separate scope and risk determinations. For Solo, the project maintainer/operator may perform multiple roles, but protected self-approval and required independent review remain prohibited. GGCLTMGT is project decision authority; roles below are proposed, not assigned individuals. Reuse Entra, Git providers, backup, CI, monitoring and security services where qualified. An external dependency is not automatic exclusion. No additional GRC service.

## Control implementation contracts

The following are initial independently testable control bundles, not a complete decomposition of normative requirements. Split bundles into narrower controls and verification cases when required. The stated cadences are proposed internal engineering baselines, not universal framework frequencies. Apply any stricter applicable obligation, including requirement-specific risk analyses. Stable PM-V identifiers define verification intent, not executed tests. Map each exact normative row to the appropriate specific controls and narrower tests before affected ADR approval.

| Control design | Treatment | Proposed responsible role | Implementation | Proposed trigger/cadence | Verification ID and pass condition | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| PM-C01-01 | RM-08 | Maintainer / operator | Scope inventory of deployments, components, data flows, project integrations, commitments, CDE influence and responsibility. Require reviewed versioned scope record before activation; no unknown external dependency accepted. | At onboarding and scope/commitment change; review annually as internal baseline. | PM-V01-01: Missing scope or unassigned responsibility denies activation; changed repo, model endpoint or data destination reopens assessment. | Versioned scope record, inventory, decision and dependency map |
| PM-C02-01 | RM-08 | Security / operator | Maintain risk register, treatment decisions, competence and supplier inventory. Review exact provider terms, region, subcontractors, assurance scope, exit and failure plans. Owner approval for residual risk; no waiver of mandatory controls. | Before supplier adoption/change; quarterly risk review; annual competence and supplier review as baseline. | PM-V02-01: Unapproved supplier/version denied; expired review triggers escalation; mandatory gap cannot be risk-accepted. | Risk decision, supplier responsibility matrix, training and review record |
| PM-C03-01 | RM-04 | Platform / security | Default-deny network routes and runner egress; explicit destinations, scoped mounts, no shared host socket or broad credentials; isolate task execution and verify actual segmentation. Reuse qualified existing network controls. | Every runner creation and network/policy change; negative tests at affected release. | PM-V03-01: Unauthorized runner cannot reach host, another tenant or protected network; allowed destination works; deny on policy loss. | Runner config, network rules, positive/negative connectivity results |
| PM-C04-01 | RM-07 | Platform / release | Versioned desired configuration and component inventory, hardened minimal image, pinned artifacts, protected IaC state; detect drift and unauthorized public access. | At build/provision/change; daily drift check where deployed. | PM-V04-01: Unapproved public port, privileged image or config drift detected; release blocked on mandatory deviation. | Inventory, config digest, drift and remediation records |
| PM-C05-01 | RM-03 | Identity / security | Unique human and workload identities, verified tenant/project/repository grants, MFA for privileged and relevant access, short-lived scoped credentials, revocation, separation of duties. Integrate Entra or existing IdP when qualified. | Every request and protected action; on onboarding/offboarding; quarterly access review baseline. | PM-V05-01: Cross-tenant/repo access denied, revoked session cannot perform protected action, service identity cannot self-approve, MFA enforced where required. | Access decisions, identity integration tests, grant/revocation and review evidence |
| PM-C06-01 | RM-06 | Privacy / knowledge | Classify before storage, indexing or transfer; no real payment account data in ordinary engineering. Restrict derivatives, retention, deletion, legal holds, restore tombstones and accidental exposure handling. | Every ingest/retrieval/transfer; scheduled retention enforcement; restore reconciliation. | PM-V06-01: Synthetic restricted canary blocked from unauthorized logs, prompts and export; erased record not resurrected; hold respected. | Classification decisions, deletion/hold and negative disclosure tests |
| PM-C07-01 | RM-04 | Platform / security | Approved encrypted transport/storage, managed secret references, short-lived credentials, separate backup keys, certificate/key rotation and revocation. No raw credentials in prompts, Git or telemetry. | At connection, credential issuance and rotation; expiry monitoring; after compromise. | PM-V07-01: Invalid certificate, expired credential and unauthorized secret lookup denied; rotated secret unusable; synthetic leaks blocked. | TLS validation, key/secret lifecycle, scan and denial results |
| PM-C08-01 | RM-09 | Security / operations | Maintain vulnerability and malware inventory, scan supported dependencies/images and applicable endpoints, classify findings and patch per risk/obligation; quarantine unsafe artifacts and verify remediation. | On build/dependency change, scheduled scan, threat advisory; remediation SLA set by risk and applicable framework. | PM-V08-01: Known vulnerable/unauthorized test artifact blocked; critical finding escalated; remediation requires retest. | Scanner result, issue, approved exception where permitted, retest evidence |
| PM-C09-01 | RM-07 | Software / release | Protected refs and independent approval, native tests, outgoing-history DLP, exact-license review, SBOM, immutable provenance and controlled promotion. Independent environment identities, synthetic fixtures and no test accounts in production. | Each PR, build, publication and deployment; review rule changes. | PM-V09-01: Intermediate secret commit, unapproved license, missing review, wrong artifact digest or test-account production package denied. | PR checks, scan/SBOM, signed provenance, approval and deployment record |
| PM-C10-01 | RM-08 | Security / assurance | Record actor, scope, action intent, decision, operation ID, policy and artifact revision, timestamp, result and evidence reference; capture denied/failed executions. Append-only logical events, restricted writer/read roles, independent integrity anchors, expected-event reconciliation and protected backups. Redact sensitive values. | Every governed action; daily completeness and integrity review baseline; retention determined by obligation and purpose. | PM-V10-01: Missing/duplicate event, modified evidence or failed logging detected; protected publication fails closed if required decision evidence cannot be recorded; authorized read only. | Sequence reconciliation, integrity checks, access tests, redacted audit samples |
| PM-C11-01 | RM-11 | Security / assurance | Risk-based integration, adversarial, penetration and segmentation validation as applicable, independent qualified review, remediate and retest; no model self-review as sole evidence. | Affected change/release; periodic assessment based on risk and formal obligations. | PM-V11-01: Actual enforcement tested including bypass; finding cannot close without linked passing evidence and reviewer. | Test suite, authorized assessment scope, results, retest and acceptance |
| PM-C12-01 | RM-09 | Security / operations | Detect incident, contain affected scope, suspend protected actions, revoke credentials, quarantine data, preserve redacted evidence, investigate and notify per obligation; restore and correct controls. | On incident or control failure; exercise annually at minimum baseline and after material change. | PM-V12-01: Synthetic secret/data exposure triggers containment, alert and evidence; recovery verified; incident cannot close without corrective disposition. | Incident record, exercise and corrective action evidence |
| PM-C13-01 | RM-09 | Platform / operations | Encrypted consistent database/Git/artifact/evidence backups with separate keys and recoverable manifest; restore tombstones and revoked grants, reconcile uncertain actions; independent copy or enterprise backup reuse. | Backup frequency set by approved RPO; monthly restore exercise baseline; after major change. | PM-V13-01: Complete restore verifies integrity, authorization, deleted-data non-resurrection and measured RPO/RTO; dependency outage handled. | Backup manifest, restore test, measured recovery and deviations |
| PM-C14-01 | RM-08 | Operator / provider | Document physical hosting and media disposal boundary, authorized local device access, onboarding/offboarding and confidentiality; obtain provider assurance where necessary. No administration of provider-wide physical infrastructure. | On onboarding, device/provider change, disposal/offboarding; annual review baseline. | PM-V14-01: Unauthorized physical/administrative access denied; device disposal and offboarding recorded; unavailable necessary provider evidence blocks affected activation. | Device/hosting inventory, access/disposal records, provider evidence |
| PM-C15-01 | RM-05 | Software / AI | Typed contracts, pinned input revisions, state authority, operation intent, action-bound approvals, idempotency/reconciliation, validation and human protected-action approval. Independent review and scoped model policy. | Each task, tool invocation and protected effect; requalify changes. | PM-V15-01: Malformed input, replay, stale approval, changed artifact and unauthorized action rejected; uncertain outcome reconciled without blind retry. | Task transition, action/approval, validation and reconciliation records |
| PM-C16-01 | RM-06 | Privacy / operator | Document authorized purpose, processing basis where applicable, disclosure/transfer restrictions, data subject request and provider deletion procedures. Retain only necessary evidence. | Before processing/transfer; on rights request or provider/terms change; periodic review. | PM-V16-01: Unauthorized transfer and disclosure blocked; verified request completed or justified exception recorded; no raw private evidence in public repository. | Processing record, transfer decisions, rights and deletion evidence |
| PM-C17-01 | RM-02 | Platform / AI | Bound queue admission, CPU/RAM/disk, tokens, deadlines and concurrency; reserve budget atomically and enforce backpressure. Set measured project-specific objectives; use existing telemetry where qualified. | Each admission/reservation; continuous resource checks; benchmark at affected release. | PM-V17-01: Overload is rejected or queued safely, no budget overshoot from concurrent reservations, no cross-scope starvation, audit retained. | Load/budget tests, resource measurement, alert and capacity decision |

## RM-08 independently testable subcontrols

The four primary RM-08 bundles remain the compatibility parent controls. The following twenty narrower proposed designs supplement them; existing 464 framework verification IDs and original parent links remain unchanged. The linked framework verification intents are initial, representative mappings checked against their existing parent control links, not a claim of complete per-requirement decomposition or equivalence. Complete remaining detailed mapping under BL-008. All roles are proposed and all test cases are unexecuted.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C01-02 — Scope and impact inventory | Maintainer / architecture | Every profile, integration, resource or material boundary change | Record versioned scope, assets, authorized activities, data classes, flows, upstream/downstream security influence, dependency and responsibility boundaries. Reopen affected determinations when material facts change. | PM-V01-02: Synthetic repo with no payment data but a deployment grant to a payment-system fixture triggers scope review; missing inventory or unknown influence does not establish exclusion. | Scope revision, asset/flow inventory, impact assessment and approval decision |
| PM-C01-03 — Obligation and applicability decision | Compliance / scope owner | Before affected activation and on source, obligation or scope change | Pin source edition, requirement, effective date and locator; record formal applicability separately from baseline relevance and risk linkage. Unknown and historical records remain distinct. A deployment configuration cannot waive applicable obligations. | PM-V01-03: Exercise unknown, mandatory, historical and legitimately non-applicable synthetic cases; only a qualified approved disposition can authorize reliance on the exclusion. | Source register, applicability decision, risk rationale, revision and reviewer |
| PM-C01-04 — Accountable authority and delegation | Project owner | At assignment, revocation and material responsibility change | Assign accountable human and delegated scope for each control and protected decision; agents are executors, not risk owners. Maintain explicit independence and conflicts; reuse authorized organizational assignments. | PM-V01-04: Reject self-approval, revoked delegation and missing accountable owner for protected action; preserve prior responsibility history. | Responsibility register, grant/delegation history and conflict decision |
| PM-C01-05 — Governed policy and management review | Maintainer / governance | On policy or objective change and risk-based review | Version policy, objectives, review inputs, resource decisions and corrective actions; record approvals and communication. Owner acknowledgment does not constitute independent audit. | PM-V01-05: Exercise expired policy, missing management input and open corrective action; ensure review completion is not claimed from mere acknowledgement. | Policy revision, approval, review packet, decisions and action disposition |
| PM-C01-06 — Independent assessment and correction tracking | Independent assurance / owner | At applicable review gate, audit or nonconformity | Record actual reviewer competence and independence, criteria, population, observations, corrective disposition and retest; separate audit programme from execution and author review. | PM-V01-06: A synthetic author-only report cannot close an independent review; failure remains open until qualified review and passing retest. | Review assignment, report, corrective action, retest and acceptance |
| PM-C02-02 — Risk identification and treatment | Risk / security owner | At scope change, significant change and planned review | Use versioned asset, threat, impact, likelihood and acceptance criteria. Record treatment, accountable risk owner, residual risk and mandatory obligation status. Never equate a score with approval. | PM-V02-02: Identical synthetic facts produce consistent ranking; unresolved mandatory obligation remains blocked regardless of residual risk score. | Risk assessment, treatment, owner decision, reevaluation trigger |
| PM-C02-03 — Targeted risk-derived cadence | Risk / control owner | Before flexible scheduling and at analysis expiry or material change | Distinguish source-defined limits, justified flexible intervals and internal targets. Store scoped rationale and validity window; evaluate explicit time facts with PM-48. | PM-V02-03: Reject a stale or absent analysis and a flexible interval exceeding an applicable limit; preserve original missed occurrence. | Targeted analysis, rule decision, schedule and evidence reconciliation |
| PM-C02-04 — Supplier qualification and responsibility | Supplier / security owner | Before actual integration and on material service change | Qualify selected service, geography, subprocessors, security boundary, terms, incident/exit obligations and project-side controls. Allocate each applicable obligation explicitly and identify gaps. | PM-V02-04: Reject a synthetic unqualified model endpoint or missing required shared responsibility; do not infer coverage from provider-wide certification. | Supplier scope, agreement references, assurance metadata, responsibility allocation |
| PM-C02-05 — Supplier ongoing assurance | Supplier / operations owner | Risk-based review, provider change, evidence expiry or incident | Track required evidence freshness, material changes, agreed actions, alternate service and exit readiness. Route gaps to accountable owner and restrict affected use as required. | PM-V02-05: Simulated expired assurance or changed region reopens qualification; prior approval cannot grant newly expanded scope. | Review history, changed facts, decision, remediation/exit record |
| PM-C02-06 — Human competence and awareness | Owner / authorized personnel authority | Before applicable access, on role change and planned refresh | Define proportionate role-based competence and awareness including secure coding, operations, privacy and AI-assisted threats. Store minimal evidence and reuse qualified organizational processes. No automated employment decisions. | PM-V02-06: Synthetic required training absent denies affected assignment when mandated; protected personnel data never enters public evidence. | Role requirements, eligibility assertion, training acknowledgement and review |
| PM-C10-02 — Event contract and attribution | Security / engineering | Each governed event | Define source/producer, actor and workload identity, tenant/project scope, event and operation IDs, intent, separate decision/action IDs, source time, received time, result and version references. Record denial, failure and uncertain outcomes. | PM-V10-02: Synthetic allowed, denied and failed actions produce correctly scoped correlated records; missing required attributes is invalid, not successful evidence. | Event contract revision, producer fixture and correlated sample |
| PM-C10-03 — Expected population and completeness | Security / assurance | For each governed occurrence and risk-based reconciliation | Derive expected population independently from authoritative task, approval, release and obligation records. Reconcile receipt, missing, duplicate, out-of-order and uncertain events with explicit watermarks; no inference from absence. | PM-V10-03: Inject missing approval/action event, duplicate receipt and producer outage; detect gap, preserve history and suspend affected protected operation when required. | Expected population, receipt/checkpoint reconciliation, gap and corrective record |
| PM-C10-04 — Integrity and custody | Security / assurance | At evidence creation, transfer and periodic integrity verification | Use restricted writers/readers, immutable reference and protected independently verifiable digest/checkpoint; maintain custody, detect alteration and reconcile restore. Hash alone does not prove origin or completeness. | PM-V10-04: Alter, reorder or replace a synthetic evidence object and checkpoint; detect tampering and verify independent custody. | Artifact digest, checkpoint, custody, integrity check and failure evidence |
| PM-C10-05 — Evidence access and lifecycle | Data / assurance | At access, ingestion, export, retention expiry or hold | Classify and redact at collection; limit access/export by scope, preserve required records and holds; delete according to authorized retention. Store restricted evidence outside public Git. Avoid recording prompts, credentials and personal details unnecessarily. | PM-V10-05: Cross-scope read denied; synthetic secret redacted; hold blocks deletion; retention and restored-state disposition verified. | Access decisions, redaction result, retention/hold and disposition records |
| PM-C10-06 — Review, detection and escalation | Security / operations | Required calendar/event schedule and relevant alert | Partition sources by applicable review obligations; qualify automated detection and accountable human triage, escalate missed review and control-health failure. Use PM-48 occurrence records; AI recommendations cannot suppress required events. | PM-V10-06: Seed benign anomaly and missed review; show complete source coverage, timely escalation, corrective follow-up and separate late completion. | Source classification, scheduled and actual reviews, alerts and triage evidence |
| PM-C10-07 — Evidence availability and trustworthy time | Platform / assurance | On evidence dependency failure, restore and clock-drift alert | Protect availability of required audit path; detect time drift, missing delivery and restoration inconsistencies. Reserve/record required approval and operation intent before protected external effects; reconcile uncertain outcomes without blind retry. Emergency handling remains separately authorized. | PM-V10-07: Simulate audit-store failure, skew and crash after effect; deny new affected protected effects when evidence is required, reconcile existing operation and preserve incident record. | Health, clock state, operation intent/result, recovery and reconciliation |
| PM-C10-08 — Evidence procedure and accountable review governance | Security / assurance | At policy, accountability or review change and required review occurrence | Maintain versioned audit procedures, producer/reviewer assignments and scope-limited management review records; explicitly distinguish author review, operational review and independent assessment. Link communications, acknowledgments, review decisions and corrective follow-up to actual scope. | PM-V10-08: Synthetic missing owner, obsolete procedure, missing acknowledgment or unrecorded management review cannot satisfy applicable evidence obligations. | Procedure revision, responsibility assignment, review inputs, decisions and corrective actions |
| PM-C14-02 — Physical boundary and provider evidence | Asset / facility owner | At hosting or asset change and planned review | Identify actual project-controlled locations, physical access and environmental responsibilities; obtain scoped hosting evidence where required. Do not administer unrelated premises or provider-wide facilities. | PM-V14-02: Unknown required provider coverage does not authorize affected use; compare local and hosted synthetic scope records. | Location/asset boundary, responsibility, qualified provider evidence |
| PM-C14-03 — Device custody and remote work | Endpoint / asset owner | At assignment, remote admission, role change or loss | Track approved project devices, custody and proportionate physical safeguards; link encryption, access and revocation controls. Reuse qualified endpoint services and distinguish device possession from authorization. | PM-V14-03: Synthetic lost device triggers revocation and custody reconciliation; unauthorized remote use is denied at actual identity boundary. | Asset assignment, endpoint posture reference, loss/return and revocation evidence |
| PM-C14-04 — Media storage, transfer and retirement | Asset / data owner | At custody change, transfer, reuse or disposal | Classify media; require authorized custody, secure transfer, applicable hold and verified disposition; reconcile inventory and sanitization evidence. No destructive action on live assets in qualification. | PM-V14-04: Synthetic media cannot be transferred outside scope or destroyed under hold; disposable fixture yields disposition evidence. | Inventory, custody, approval, sanitization/disposal and reconciliation |
| PM-C14-05 — Facilities maintenance and resilience | Platform / asset owner | At installation, physical change, maintenance and risk review | Assess utility, environmental and service risks for managed assets; qualify maintenance authorization, safeguards and recovery with provider responsibility. Local profile uses proportionate existing facilities. | PM-V14-05: Synthetic utility loss and maintenance exercise verifies authorized access and recovery; no invented availability promise. | Site risk, maintenance record, provider allocation and recovery evidence |

### Initial requirement-to-subcontrol crosswalk

Each linked requirement already references the parent bundle in PM-40, PM-41 or PM-42. This is a proposed refinement of its engineering treatment, not an approved formal scope decision.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C01-02 | PM-VPCI-12-5-1, PM-VPCI-12-5-2, PM-VPCI-12-5-2-1, PM-VISO-4-3, PM-VISO-4-1, PM-VPCI-1-2-4, PM-VPCI-3-3-3, PM-VPCI-12-5-3, PM-VPCI-A3-2-1, PM-VPCI-A3-2-3 |
| PM-C01-03 | PM-VISO-4-2, PM-VISO-6-1-3, PM-VISO-A-5-31, PM-VSOC-CC3-1, PM-VPCI-12-9-1, PM-VPCI-12-9-2 |
| PM-C01-04 | PM-VISO-5-3, PM-VISO-A-5-2, PM-VSOC-CC1-3, PM-VSOC-CC1-5, PM-VISO-A-6-2, PM-VISO-A-6-4, PM-VPCI-1-1-2, PM-VPCI-2-1-2, PM-VPCI-3-1-2, PM-VPCI-4-1-2, PM-VPCI-5-1-2, PM-VPCI-6-1-2, PM-VPCI-7-1-2, PM-VPCI-8-1-2, PM-VPCI-9-1-2, PM-VPCI-10-1-2, PM-VPCI-11-1-2, PM-VPCI-12-1-3, PM-VPCI-12-1-4, PM-VPCI-A3-1-3 |
| PM-C01-05 | PM-VISO-5-1, PM-VISO-5-2, PM-VISO-9-3-1, PM-VISO-9-3-2, PM-VISO-9-3-3, PM-VSOC-CC1-2, PM-VSOC-CC1-1, PM-VSOC-CC2-2, PM-VSOC-CC5-3, PM-VISO-4-4, PM-VISO-7-5-1, PM-VISO-7-5-2, PM-VISO-A-5-1, PM-VISO-A-5-4, PM-VISO-A-5-10, PM-VPCI-1-1-1, PM-VPCI-2-1-1, PM-VPCI-3-1-1, PM-VPCI-4-1-1, PM-VPCI-5-1-1, PM-VPCI-6-1-1, PM-VPCI-7-1-1, PM-VPCI-8-1-1, PM-VPCI-9-1-1, PM-VPCI-10-1-1, PM-VPCI-11-1-1, PM-VPCI-12-1-1, PM-VPCI-12-1-2, PM-VPCI-12-4-1, PM-VPCI-A3-1-1 |
| PM-C01-06 | PM-VISO-9-2-1, PM-VISO-9-2-2, PM-VISO-A-5-35, PM-VISO-10-2, PM-VSOC-CC4-2, PM-VISO-10-1, PM-VPCI-12-4-2, PM-VPCI-12-4-2-1, PM-VPCI-A3-3-3 |
| PM-C02-02 | PM-VISO-6-1-2, PM-VISO-6-1-3, PM-VSOC-CC3-2, PM-VSOC-CC3-3, PM-VSOC-CC3-4, PM-VSOC-CC5-1, PM-VISO-6-1-1, PM-VISO-8-2, PM-VISO-8-3, PM-VISO-A-5-8, PM-VPCI-12-3-2, PM-VPCI-A2-1-2 |
| PM-C02-03 | PM-VPCI-12-3-1, PM-VPCI-10-4-2-1, PM-VISO-6-1-2, PM-VPCI-5-2-3-1, PM-VPCI-5-3-2-1, PM-VPCI-7-2-5-1, PM-VPCI-9-5-1-2-1 |
| PM-C02-04 | PM-VPCI-12-8-1, PM-VPCI-12-8-2, PM-VPCI-12-8-3, PM-VPCI-12-8-5, PM-VSOC-CC9-2, PM-VISO-A-5-19, PM-VISO-A-5-20, PM-VISO-A-5-23, PM-VISO-A-8-21, PM-VISO-A-8-30, PM-VISO-A-6-6, PM-VPCI-3-7-9 |
| PM-C02-05 | PM-VPCI-12-8-4, PM-VSOC-CC9-2, PM-VISO-A-5-21, PM-VISO-A-5-22, PM-VPCI-9-4-1-2 |
| PM-C02-06 | PM-VPCI-12-6-1, PM-VPCI-12-6-2, PM-VPCI-12-6-3, PM-VISO-7-2, PM-VISO-7-3, PM-VISO-A-6-3, PM-VSOC-CC1-4, PM-VISO-A-6-1, PM-VISO-A-6-2, PM-VPCI-6-2-2, PM-VPCI-8-3-8, PM-VPCI-8-3-10, PM-VPCI-9-5-1-3, PM-VPCI-12-6-3-1, PM-VPCI-12-6-3-2, PM-VPCI-A3-1-4 |
| PM-C10-02 | PM-VPCI-10-2-1, PM-VPCI-10-2-2, PM-VSOC-CC2-1, PM-VISO-A-8-15, PM-VPCI-10-2-1-1, PM-VPCI-10-2-1-2, PM-VPCI-10-2-1-3, PM-VPCI-10-2-1-4, PM-VPCI-10-2-1-5, PM-VPCI-10-2-1-7, PM-VSOC-P6-2, PM-VPCI-5-3-4, PM-VPCI-9-3-4, PM-VPCI-6-2-3-1, PM-VPCI-6-5-1, PM-VPCI-7-2-2, PM-VPCI-7-2-3, PM-VPCI-7-2-6, PM-VPCI-8-2-1, PM-VPCI-8-2-2, PM-VPCI-8-2-4, PM-VPCI-8-3-3, PM-VPCI-8-5-1, PM-VPCI-8-6-1, PM-VPCI-9-3-1-1, PM-VPCI-9-4-4, PM-VPCI-A1-1-1, PM-VSOC-CC6-2, PM-VSOC-CC6-3, PM-VSOC-CC8-1, PM-VSOC-PI1-3, PM-VSOC-PI1-4, PM-VISO-A-5-16, PM-VISO-A-5-18, PM-VISO-A-7-2, PM-VISO-A-8-2, PM-VISO-A-8-4, PM-VISO-A-8-5, PM-VISO-A-8-18, PM-VISO-A-8-32 |
| PM-C10-03 | PM-VPCI-10-2-1, PM-VPCI-10-4-1, PM-VSOC-CC4-1, PM-VISO-9-1, PM-VISO-A-8-15, PM-VPCI-10-2-1-6, PM-VPCI-10-2-1-7, PM-VSOC-P6-2, PM-VISO-7-5-1, PM-VPCI-1-2-7, PM-VPCI-3-2-1, PM-VPCI-3-7-4, PM-VPCI-4-2-1-1, PM-VPCI-6-5-2, PM-VPCI-7-2-4, PM-VPCI-7-2-5-1, PM-VPCI-8-2-6, PM-VPCI-9-4-5-1, PM-VPCI-9-5-1-2-1, PM-VPCI-12-4-2, PM-VPCI-12-4-2-1, PM-VPCI-12-10-2, PM-VPCI-12-10-4, PM-VPCI-12-10-4-1, PM-VPCI-A3-3-3, PM-VPCI-A3-4-1, PM-VSOC-CC5-3, PM-VSOC-A1-2, PM-VSOC-PI1-5, PM-VISO-8-1, PM-VISO-8-3, PM-VISO-9-2-2, PM-VISO-A-5-36, PM-VISO-A-5-37, PM-VISO-A-8-9 |
| PM-C10-04 | PM-VPCI-10-3-2, PM-VPCI-10-3-3, PM-VPCI-10-3-4, PM-VISO-A-5-28, PM-VISO-A-5-33, PM-VPCI-A1-2-2, PM-VPCI-9-4-3, PM-VPCI-11-5-2, PM-VISO-7-5-2, PM-VISO-A-8-34 |
| PM-C10-05 | PM-VPCI-10-3-1, PM-VPCI-10-5-1, PM-VISO-7-5-3, PM-VISO-A-5-33, PM-VPCI-10-2-1-3, PM-VSOC-P6-7, PM-VISO-A-7-4, PM-VPCI-A1-2-1, PM-VPCI-1-4-5, PM-VPCI-3-4-1, PM-VPCI-9-2-1-1, PM-VPCI-12-10-7, PM-VPCI-A3-2-6, PM-VSOC-CC6-7, PM-VSOC-P5-1, PM-VSOC-P5-2, PM-VSOC-P6-3, PM-VSOC-P6-6, PM-VISO-A-5-13 |
| PM-C10-06 | PM-VPCI-10-4-1, PM-VPCI-10-4-1-1, PM-VPCI-10-4-2, PM-VPCI-10-4-3, PM-VSOC-CC7-2, PM-VISO-A-8-16, PM-VPCI-10-2-1-6, PM-VISO-A-5-7, PM-VISO-A-7-4, PM-VPCI-11-5-1, PM-VPCI-11-5-1-1, PM-VPCI-A3-5-1, PM-VPCI-5-3-1, PM-VPCI-5-3-2, PM-VPCI-5-3-2-1, PM-VPCI-5-3-5, PM-VPCI-6-3-1, PM-VPCI-6-4-2, PM-VPCI-8-2-7, PM-VPCI-8-3-4, PM-VPCI-8-3-9, PM-VPCI-8-3-10-1, PM-VPCI-10-4-2-1, PM-VPCI-11-6-1, PM-VPCI-12-10-5, PM-VPCI-A1-2-3, PM-VPCI-A3-2-6-1, PM-VSOC-CC3-3, PM-VSOC-CC4-2, PM-VSOC-CC6-6, PM-VSOC-CC6-8, PM-VSOC-CC7-3, PM-VSOC-CC7-4, PM-VSOC-P6-5, PM-VSOC-P8-1, PM-VISO-6-2, PM-VISO-10-2, PM-VISO-A-5-22, PM-VISO-A-5-25, PM-VISO-A-5-26, PM-VISO-A-6-8, PM-VISO-A-8-6, PM-VISO-A-8-20 |
| PM-C10-07 | PM-VPCI-10-5-1, PM-VSOC-CC7-1, PM-VISO-A-8-17, PM-VISO-A-8-15, PM-VPCI-10-6-2, PM-VPCI-10-6-3, PM-VPCI-10-6-1, PM-VPCI-10-7-1, PM-VPCI-10-7-2, PM-VPCI-10-7-3, PM-VPCI-12-10-3, PM-VPCI-A3-3-1, PM-VPCI-A3-3-1-1, PM-VSOC-A1-1 |
| PM-C10-08 | PM-VPCI-6-5-4, PM-VPCI-7-1-2, PM-VPCI-8-1-2, PM-VPCI-10-1-1, PM-VPCI-10-1-2, PM-VPCI-12-4-1, PM-VPCI-12-10-1, PM-VPCI-12-10-6, PM-VSOC-CC1-5, PM-VSOC-CC2-2, PM-VISO-4-4, PM-VISO-5-3, PM-VISO-7-4, PM-VISO-9-3-1, PM-VISO-9-3-2, PM-VISO-9-3-3, PM-VISO-A-5-4, PM-VISO-A-5-24 |
| PM-C14-02 | PM-VPCI-9-2-1, PM-VSOC-CC6-4, PM-VISO-A-7-1, PM-VISO-A-7-2, PM-VISO-A-7-5, PM-VISO-A-7-3, PM-VISO-A-7-4, PM-VISO-A-7-6, PM-VPCI-9-2-1-1, PM-VPCI-9-2-3 |
| PM-C14-03 | PM-VISO-A-6-5, PM-VISO-A-6-7, PM-VISO-A-7-7, PM-VISO-A-7-9 |
| PM-C14-04 | PM-VPCI-9-4-1, PM-VPCI-9-4-3, PM-VPCI-9-4-6, PM-VSOC-CC6-5, PM-VISO-A-7-10, PM-VISO-A-7-14, PM-VPCI-9-4-2 |
| PM-C14-05 | PM-VISO-A-7-5, PM-VISO-A-7-8, PM-VISO-A-7-11, PM-VISO-A-7-12, PM-VISO-A-7-13 |

The initial crosswalk contains 98 subcontrol-to-framework links across the four primary RM-08 bundles. Parent counts and existing framework verification IDs are unchanged. Remaining per-row decomposition, exact source conditions and required assessment evidence remain open.

### Scope and activation contract

Use the proposed synthetic-only local qualification profile as a design scenario, not an approved actual assessment boundary. No real client data, payment account data, production changes or paid cloud resources. Record local device and identity, repositories and components, inference and data destinations, durable state, runner permissions, dependencies, and planned effects. Optional OCI, remote providers, and any customer or CDE-influencing tasks require separately scoped qualification. Absence of payment data in PraxisMesh does not remove potential PCI relevance of deployment or security-impacting capabilities. In the college-hosted June 2024 PCI DSS v4.0.1 copy, the cover and printed pages 9–10 (PDF zero-based indices 0, 12, 13) were visually rechecked on 2026-12-21: section 4 explicitly addresses security impact and configuration/deployment tooling as well as account-data handling. The publisher copy remains inaccessible through the research tool; the college copy has not been compared byte-for-byte. This is a limited source observation, not a complete normative reconciliation.

A scope record transitions from draft to reviewed to authorized for explicitly defined activities; a material change invalidates affected approvals pending reevaluation. Each obligation record holds separate formal applicability and baseline relevance, exact source version and locator, risk and rationale, actual owner, implementation and verification references, cadence and evidence expectations. Unknown or unresolved facts cannot establish an exclusion or approve affected protected actions. No actual activation or certification is implied by documentation.

### Evidence completeness and shared rules

Keep authoritative operation/approval and required-occurrence records separate from the resulting event stream. Bind each expected event or obligation occurrence to a stable scope and identity, revision, outcome and evidence record. Reconcile the independently expected population, not just the events present. Use a durable intent before protected external effects where required, attributable reconciliation of uncertain results and explicit missing/late/fail states; do not assert global exactly-once delivery. Detect gaps even when an event producer is silent. Protect evidence independently of evaluation and execution, and retain scope-limited redacted evidence only. Separate logical service ownership from deployment topology. No separate GRC, scheduling or audit platform is mandated; qualify reuse within the minimal deployment. PM-48 evaluates versioned applicability and timing decisions, while the domain services enforce and preserve evidence. The subcontrols particularly refine SR-13 and must be reconciled with RM-03/04/05/06/07/09/11.

## Execution, identity and deployment subcontrols

Owner approved the preceding RM-08 design direction on 2026-12-21 and authorized continuation. The following 22 narrower proposed designs refine the existing PM-C03, PM-C05, PM-C07, PM-C15 and PM-C17 parent bundles. They support bounded RM-02 topology, RM-03 identity, RM-04 governed execution and RM-05 workflow preparation without accepting affected ADRs. No technology, provider, account access, real-data processing or operational action approved by this design. Parent bundles and framework IDs remain stable.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C03-02 — Network and trust boundary inventory | Platform / security | Before network admission and material change | Identify control plane, execution, state, user, provider and external destination trust zones; record actual routes and authorized connectivity separately from intended topology. Revalidate boundaries after changes. | PM-V03-02: Compare synthetic desired/actual route sets and deny a newly exposed path; unknown required boundary state cannot authorize affected execution. | Versioned topology, effective routes and scoped connectivity results |
| PM-C03-03 — Ingress and egress mediation | Platform / security | Every governed connection or route change | Default deny; authorize destination, service, direction, scope and protocol. Revalidate resolved endpoints and redirects against policy, including IPv6 and alternate paths as supported; isolate broker traffic from untrusted runner traffic. | PM-V03-03: Isolated fixtures verify allowed endpoint and denied unauthorized redirect, alternate path and origin bypass; inspect effective enforcement rather than configuration alone. | Effective policy, connection decisions, negative test and rule revision |
| PM-C03-04 — Execution environment isolation | Platform / AI | Each runner creation, task transition and boundary change | Give untrusted tasks only required filesystem, process, network and resource capabilities. No shared privileged socket, broad host mount or direct control-state access. Select sandbox technology only after boundary evaluation; worktree alone is not sufficient. | PM-V03-04: Use benign synthetic tasks to attempt out-of-scope read, control-plane connection and cross-workspace access; require denial and authorized work to succeed. | Runner manifest, capability inventory, boundary test and cleanup evidence |
| PM-C03-05 — Segmentation assurance and change response | Independent assurance / platform | Before affected acceptance, after significant boundary change and required periodic review | Define authorized test scope and expected allowed/denied paths; verify effective segmentation, including dependency and environment paths. Stop when required protections cannot be demonstrated. | PM-V03-05: In isolated fixtures introduce an unintended route; detect it, restrict affected access, record corrective retest and preserve original failure. | Approved test scope, route matrix, measured results, finding and retest |
| PM-C05-02 — Principal and credential lifecycle | Identity / security | On enrollment, role change, expiry or revocation | Assign stable distinct human and workload identities; bind authentication to verified issuer, audience and current account state. Separate credential issuance from identity ownership and retain attribution after revocation. | PM-V05-02: Reject expired, revoked, wrong-audience and improperly assigned synthetic identity, including a credential issued for one customer environment presented at another; an enabled vendor-default or bootstrap account absent from the approved principal registry cannot authenticate; confirm existing audit attribution survives offboarding. | Principal registry, credential lifecycle and authentication decision |
| PM-C05-03 — Scoped grants and effective authorization | Identity / software | Every protected request, grant update and resource lookup | Resolve actor membership, tenant/project/repository context, action and resource on the server. Deny by default; enforce at application and data boundaries with tenant-qualified references and scoped pooled sessions. Resource ID or rule recommendation is not a grant. | PM-V05-03: Two-tenant synthetic cases deny cross-scope direct IDs, joins, search, exports, background tasks and stale pooled context; within one scope, a principal lacking an explicit export or transfer grant is denied copy or export, including from a remote session, and an ordinary principal is denied direct data-store queries outside the authorized service methods; valid access succeeds. | Grant records, scope-bound decisions and data/resource boundary results |
| PM-C05-04 — Authentication and session enforcement | Identity / security | At authentication, session renewal and protected entry | Use qualified authentication, MFA where applicable, protected recovery and session expiry; enforce each applicable entry point rather than assuming an upstream factor covers every boundary. Distinguish workload credentials from human MFA. | PM-V05-04: Exercise invalid factors, bypass route, expired session, revoked access and unauthorized recovery; record actual effective authentication checks. | Authentication configuration, entry-path map and negative test evidence |
| PM-C05-05 — Elevation and segregation of duties | Identity / assurance | At privileged grant, protected approval and emergency access | Separate ordinary, administrative, migration, backup and runner permissions as applicable. Scope and expire elevation; prohibit self-approval where independent review is required; emergency access remains attributable and separately reviewed. | PM-V05-05: Synthetic runtime identity cannot migrate protected tables or approve its own protected change; an ordinary host or service login cannot exercise a decryption or backup-key permission held by a separate approved identity; an ordinary user or agent cannot disable or alter a protected safeguard without scoped maintenance elevation; expired elevation and unauthorized emergency use denied. | Grant/elevation record, approval roles, effective privilege and review |
| PM-C05-06 — Revocation and entitlement reconciliation | Identity / operations | On offboarding, policy change and approved review cadence | Reconcile actual grants against approved scope; revoke credentials, sessions, delegated tokens and cached authorization when required. Restore processes must not resurrect revoked access. | PM-V05-06: Revoke a synthetic actor during queued work and restore an older state; verify protected action denied and no stale grant restored. A synthetic grant exceeding approved scope, including a workload or custodial grant absent from the approved list, is detected, corrected and recorded; an overdue entitlement review is flagged; offboarding a holder of a shared credential raises a required rotation, and that credential is not treated as revoked until rotation is confirmed. | Grant population, revocation propagation, review and restore tests |
| PM-C07-02 — Secure channel and endpoint validation | Platform / security | Each applicable connection and protocol change | Use approved cryptographic transport with endpoint identity verification; reject expired/untrusted credentials and prohibited protocol configuration. No silent downgrade or disabled verification for local, cloud or model traffic. | PM-V07-02: Benign TLS fixtures verify trusted endpoint success and wrong-name, expired or untrusted certificate denial; inspect actual transport configuration. | Endpoint/protocol inventory, certificate lifecycle and connection test |
| PM-C07-03 — Secret reference and scoped issuance | Platform / identity | At credential acquisition, delegation and protected operation | Resolve opaque secret references through qualified custody and least-privilege issuance. Keep credentials out of model context, source, command diagnostics and telemetry; no broad shared credentials in runner. Revalidate audience and scope. | PM-V07-03: Synthetic secret may be used only by approved broker action; deny unauthorized lookup, wrong audience and disclosure to model or Git. | Secret access decision, redacted operation trace and negative leakage tests |
| PM-C07-04 — At-rest encryption and key separation | Platform / data | At storage provisioning, backup and key-policy change | Apply qualified cryptographic protection according to classification and actual obligations. Separate data and key custody, backup key access and administrative responsibilities; document where plaintext legitimately exists in process memory. | PM-V07-04: Inspect effective encryption and key grants; synthetic unauthorized principal cannot decrypt protected record or backup; approved restore works. | Storage/key scope, configuration and access/restore evidence |
| PM-C07-05 — Credential/key rotation and compromise response | Security / platform | At expiry, compromise, algorithm change and approved review | Track cryptographic inventory, purpose, validity and rotation; qualify controlled replacement, revocation and recoverability. Separate new write authority from authorized historical decryption; do not destroy required recovery keys without disposition review. | PM-V07-05: Rotate synthetic credential and key; old credential cannot authorize new action, authorized historical recovery succeeds, compromised identity is restricted. | Key inventory, rotation/revocation record and recovery test |
| PM-C15-02 — Typed task and revision contract | Software / AI | At submission, input change and each transition | Validate task intent, scope, requested effect, authorized tools, acceptance criteria, relevant source and rule revisions. Treat retrieved content as untrusted data; reject malformed and unexpected fields and stale material input. | PM-V15-02: Synthetic malformed task, changed input digest and injected instruction cannot expand scope or authorize effects; valid typed task retained. | Input schema, pinned task revision and validation result |
| PM-C15-03 — Governed model and tool invocation | AI / security | Each invocation and material endpoint or policy change | Evaluate actual endpoint, model, region, allowed capability, data classification and budget; enforce through scoped gateway/broker. Validate tool responses and treat model output as untrusted proposal. No AI-only authorization. | PM-V15-03: Synthetic disallowed model destination, untrusted tool response and restricted data are denied or quarantined; approved invocation succeeds. | Model/tool decision, data scope, version and redacted execution evidence |
| PM-C15-04 — Action-bound human approval | Workflow / assurance | Before protected side effect and on material change | Bind approval to actor, scope, action, target, parameters/digest, relevant source and rule revisions, validity and required independent review. Revalidate at actual effect boundary; no approval by the executing agent. | PM-V15-04: Synthetic approval replay, changed target, expired approval and prohibited self-approval cannot authorize effect. | Approval intent, independent review and actual pre-effect decision |
| PM-C15-05 — Durable state and uncertain effects | Software / operations | Each state transition, retry, cancellation and external effect | Choose one authoritative task state; persist operation identity and intent before effect where required. Use target-supported idempotency and reconcile uncertain outcomes before retry. Cancellation does not assert reversal; preserve compensation limitations. | PM-V15-05: Simulate duplicate delivery and crash after effect with ambiguous acknowledgment; no blind replay; reconcile state with target fixture and preserve audit. | Transition and operation record, target result and reconciliation |
| PM-C15-06 — Outcome validation and independent release | Software / AI assurance | Before accepting task outcome or protected publication | Check actual artifact, native verification, scoped security checks, requirements and independent review; compare accepted revision to published revision. Quarantine unvalidated model/tool output and record incomplete or failed outcomes. | PM-V15-06: Synthetic successful model message with failing test or changed artifact cannot mark work accepted; valid reviewed artifact meets designated gate. | Artifact revision, test/evidence references, review and final decision |
| PM-C17-02 — Resource budget and admission control | Platform / AI | At task admission, reservation and resource-policy change | Define scope-bound budgets for compute, memory, disk, concurrency, inference and external usage. Reserve atomically before work; deny or queue when unavailable. Do not equate cost alert with enforcement. | PM-V17-02: Parallel synthetic reservations cannot oversubscribe approved limit; unknown cost-bearing action is denied and valid work admitted. | Resource limits, admission decisions and reservation reconciliation |
| PM-C17-03 — Backpressure and bounded execution | Platform / software | At saturation, timeout, cancellation and workload change | Enforce bounded queues, deadlines and execution limits; isolate per-scope quotas, release abandoned reservations after reconciliation and preserve protected event recording. No unbounded retries or starvation assumptions. | PM-V17-03: Saturate an isolated fixture, cancel work and simulate worker loss; observe bounded queue, safe rejection and no cross-scope starvation. | Load trace, queue and cancellation outcomes, resource accounting |
| PM-C17-04 — Measured capacity and scale-out decision | Platform / assurance | At candidate qualification, material workload change and risk review | Measure idle and peak footprint, workload latency, error rate, capacity headroom and recovery. Establish owner-reviewed thresholds from PM-36 cases before adding distributed components; retain local fallback. | PM-V17-04: Comparable software/DevOps workload measurements include resource and failure limits; missing data cannot justify a claimed capacity or automatic scale-out. | Versioned benchmark environment, measurements, threshold and decision |
| PM-C17-05 — Resource health and dependency limits | Platform / operations | During operation and on quota, dependency or capacity alarm | Observe actual resource pressure, quotas, model availability and evidence-store health; distinguish provider status from project capability. Route degradation to appropriate domain recovery; keep decisions attributable. | PM-V17-05: Simulate exhausted disk, unavailable inference and quota exhaustion; approved fallback or safe stop occurs without bypassing controls. | Health population, alerts, fallback/stop decision and recovery results |

### Execution and deployment crosswalk

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C03-02 | PM-VPCI-1-2-3, PM-VPCI-1-2-5, PM-VPCI-12-5-2, PM-VSOC-CC6-6, PM-VISO-A-8-20, PM-VISO-A-8-22, PM-VSOC-CC5-2, PM-VPCI-1-2-7, PM-VPCI-11-2-1 |
| PM-C03-03 | PM-VPCI-1-3-1, PM-VPCI-1-3-2, PM-VPCI-1-4-2, PM-VSOC-CC6-6, PM-VSOC-CC6-7, PM-VISO-A-8-20, PM-VISO-A-8-23, PM-VPCI-1-2-6, PM-VPCI-1-3-3, PM-VPCI-1-4-1, PM-VPCI-1-4-3, PM-VPCI-1-4-4, PM-VPCI-4-2-1-2, PM-VPCI-6-4-2, PM-VPCI-9-2-2, PM-VPCI-A3-2-6 |
| PM-C03-04 | PM-VPCI-A1-1-1, PM-VPCI-A1-1-2, PM-VPCI-A1-1-3, PM-VSOC-CC6-3, PM-VISO-A-8-3, PM-VISO-A-8-27, PM-VPCI-2-2-3, PM-VPCI-5-3-3 |
| PM-C03-05 | PM-VPCI-11-4-5, PM-VPCI-11-4-6, PM-VPCI-11-4-7, PM-VISO-A-8-22, PM-VISO-A-8-34, PM-VPCI-A1-1-4, PM-VPCI-A3-2-4 |
| PM-C05-02 | PM-VPCI-8-2-1, PM-VPCI-8-2-4, PM-VPCI-8-2-5, PM-VPCI-8-6-1, PM-VSOC-CC6-2, PM-VISO-A-5-16, PM-VISO-A-5-18, PM-VPCI-10-2-1-5, PM-VPCI-8-3-11, PM-VPCI-9-3-2 |
| PM-C05-03 | PM-VPCI-7-2-1, PM-VPCI-7-2-2, PM-VPCI-7-3-1, PM-VPCI-7-3-2, PM-VSOC-CC6-1, PM-VSOC-CC6-3, PM-VISO-A-5-15, PM-VISO-A-8-3, PM-VISO-A-7-6, PM-VISO-A-8-4, PM-VISO-A-8-33, PM-VPCI-7-3-3, PM-VPCI-9-3-1, PM-VPCI-9-4-4 |
| PM-C05-04 | PM-VPCI-8-3-1, PM-VPCI-8-3-5, PM-VPCI-8-4-1, PM-VPCI-8-4-2, PM-VPCI-8-4-3, PM-VPCI-8-5-1, PM-VISO-A-8-5, PM-VPCI-10-2-1-4, PM-VPCI-8-2-8, PM-VPCI-8-3-3, PM-VPCI-8-3-4, PM-VPCI-8-3-6, PM-VPCI-8-3-7, PM-VPCI-8-3-9, PM-VPCI-8-3-10-1, PM-VPCI-9-2-4 |
| PM-C05-05 | PM-VPCI-7-2-3, PM-VPCI-7-2-5, PM-VPCI-6-5-4, PM-VSOC-CC6-3, PM-VSOC-CC8-1, PM-VISO-A-5-3, PM-VISO-A-8-2, PM-VPCI-10-2-1-2, PM-VSOC-CC5-1, PM-VPCI-8-2-2 |
| PM-C05-06 | PM-VPCI-7-2-4, PM-VPCI-8-2-5, PM-VPCI-8-2-6, PM-VSOC-CC6-2, PM-VISO-A-5-11, PM-VISO-A-5-18, PM-VISO-A-6-5, PM-VPCI-8-2-7, PM-VPCI-9-3-1-1, PM-VPCI-9-3-3, PM-VPCI-A3-4-1 |
| PM-C07-02 | PM-VPCI-2-2-7, PM-VPCI-4-2-1, PM-VPCI-4-2-1-1, PM-VSOC-CC6-7, PM-VISO-A-5-14, PM-VISO-A-8-20, PM-VISO-A-8-24, PM-VSOC-CC5-2, PM-VPCI-A2-1-1, PM-VPCI-A2-1-3 |
| PM-C07-03 | PM-VPCI-3-6-1-2, PM-VPCI-8-3-2, PM-VPCI-8-6-2, PM-VPCI-8-6-3, PM-VSOC-CC6-1, PM-VSOC-CC6-2, PM-VISO-A-5-17, PM-VPCI-3-7-2, PM-VPCI-3-7-6, PM-VPCI-8-2-3 |
| PM-C07-04 | PM-VPCI-3-5-1, PM-VPCI-3-6-1, PM-VPCI-3-7-3, PM-VSOC-C1-1, PM-VSOC-C1-2, PM-VISO-A-8-13, PM-VISO-A-8-24, PM-VPCI-3-5-1-2, PM-VPCI-3-5-1-3, PM-VPCI-3-6-1-3, PM-VPCI-9-4-1-1 |
| PM-C07-05 | PM-VPCI-3-7-1, PM-VPCI-3-7-4, PM-VPCI-3-7-5, PM-VPCI-3-7-8, PM-VISO-A-8-24, PM-VPCI-2-3-2, PM-VPCI-3-7-7, PM-VPCI-12-3-3 |
| PM-C15-02 | PM-VPCI-6-2-4, PM-VSOC-PI1-1, PM-VSOC-PI1-2, PM-VISO-A-8-26, PM-VISO-A-8-28, PM-VSOC-CC5-2 |
| PM-C15-03 | PM-VPCI-7-2-5, PM-VSOC-CC6-7, PM-VSOC-C1-1, PM-VISO-A-5-14, PM-VISO-A-8-12, PM-VISO-A-8-23, PM-VSOC-P4-1, PM-VISO-A-5-10 |
| PM-C15-04 | PM-VPCI-6-5-1, PM-VPCI-6-5-4, PM-VSOC-CC8-1, PM-VSOC-PI1-4, PM-VISO-A-8-18, PM-VISO-A-8-27 |
| PM-C15-05 | PM-VPCI-10-2-1, PM-VPCI-10-2-2, PM-VSOC-PI1-3, PM-VSOC-PI1-4, PM-VSOC-PI1-5 |
| PM-C15-06 | PM-VPCI-6-2-4, PM-VPCI-6-5-1, PM-VSOC-CC8-1, PM-VSOC-PI1-3, PM-VSOC-PI1-5, PM-VISO-A-8-28 |
| PM-C17-02 | PM-VPCI-A1-1-3, PM-VSOC-A1-1, PM-VISO-A-8-6 |
| PM-C17-03 | PM-VSOC-A1-1, PM-VISO-A-8-6, PM-VISO-A-8-14 |
| PM-C17-04 | PM-VSOC-CC3-1, PM-VSOC-CC9-1, PM-VSOC-A1-1, PM-VISO-6-2, PM-VISO-7-1, PM-VISO-9-1, PM-VISO-A-8-6 |
| PM-C17-05 | PM-VSOC-CC7-2, PM-VSOC-A1-1, PM-VISO-A-5-30, PM-VISO-A-7-11, PM-VISO-A-8-16 |

All 132 representative crosswalk links were checked against the existing framework design rows and their parent control references; this is structural traceability, not normative equivalence or complete requirement-level decomposition. All tests remain planned. Separate immutable task/approval intent, rule evaluation and domain enforcement; a successful evaluator decision or AI output never substitutes for actual authorization and verification. Reuse PM-48 rules, PM-47 scanner and PM-36 topology qualification; measure minimum implementation and avoid an additional mandatory service unless justified. Local and optional cloud profiles retain equal mandatory safeguards. No change to the RM-08 source, scope, ownership and independent acceptance gates.

## Remaining engineering and operational subcontrols

Owner approved continuation and requested all feasible checks on 2026-12-21. The following 32 proposed designs complete initial decomposition of all 17 shared families (74 narrower designs total). Parent bundles remain stable. All tests below are intents, not executed operational tests. Role assignments, actual scope and full normative reconciliation remain pending.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C04-02 — Inventory | Platform / release | On discovery and change | Record actual component, version, owner, dependency, configuration and artifact identities including model/tool versions; reconcile desired and observed state without collecting secrets. | PM-V04-02: Unregistered component and stale version generate a discrepancy; known component resolves to actual artifact. | Inventory and reconciliation |
| PM-C04-03 — Hardening | Platform / security | At build, provision and change | Version risk-appropriate baselines; remove unnecessary privileges, services and defaults; protect IaC state and validate effective settings. | PM-V04-03: Privileged image, default credential and unintended exposed service fail isolated qualification. | Baseline, effective settings and negative tests |
| PM-C04-04 — Drift correction | Platform / operations | On change and planned checks | Compare effective settings with approved revision; preserve original observation, corrective approval and retest; do not blindly revert external state. | PM-V04-04: Benign drift detected and corrected without overwriting an unrelated authorized change. | Desired/actual digest, disposition and retest |
| PM-C04-05 — Configuration provenance | Platform / release | On state or artifact revision | Bind desired settings to approved source, environment and exact artifact; restrict state access; validate compatibility and recovery metadata. | PM-V04-05: Tampered manifest, wrong environment and unauthorized state access rejected. | Manifest, access and compatibility evidence |
| PM-C06-02 — Classified intake | Knowledge / data | Before intake or indexing | Resolve ownership, purpose, classification and authorized scope before processing; quarantine unknown classification; exclude real payment account data in ordinary engineering. | PM-V06-02: Restricted synthetic marker denied before indexing or model invocation; authorized minimal fixture proceeds. | Intake decision and lineage |
| PM-C06-03 — Retrieval and derivatives | Knowledge / security | On retrieval, export and derivation | Carry scope, classification and provenance into indexes, caches, embeddings, logs and exports; authorize at each boundary; masking is not declassification. | PM-V06-03: Cross-scope retrieval and prohibited exports fail for both original and derived records; diagnostics redact synthetic restricted values. | Lineage, access and transfer tests |
| PM-C06-04 — Retention and disposal | Data / privacy | At expiry, hold and deletion | Apply purpose-specific retention, honor holds and authorize disposal across stores; record provider deletion and unresolved residual copies. | PM-V06-04: Hold blocks synthetic disposal; authorized removal eliminates active access without claiming premature erasure of backups. | Retention, hold and disposal manifest |
| PM-C06-05 — Restore-aware lifecycle | Knowledge / recovery | On backup, restore and reindex | Retain deletion tombstones, classification and versions; reconcile recovered state before reopening; rebuild indexes from authorized sources. | PM-V06-05: Restore older fixture after deletion and revocation; prohibited content remains unavailable. | Manifest, tombstone/grant reconciliation and index evidence |
| PM-C08-02 — Exposure coverage | Security / engineering | On onboarding, change and advisory | Discover supported languages, dependencies, images, models and deployed assets; map qualified scanners and advisory sources; report unsupported coverage. | PM-V08-02: Unsupported component or stale feed yields coverage gap, not clean status. | Inventory, scanner/version and coverage |
| PM-C08-03 — Malware and unsafe content | Security / operations | At acquisition, build and detection | Use suitable artifact and endpoint protections, quarantine suspect content and route response; distinguish runtime malware and phishing defenses from code scanning. | PM-V08-03: Harmless recognized test fixture detected; missing required detector not treated as clean. | Detector settings, alert and quarantine |
| PM-C08-04 — Remediation deadlines | Security / platform | At advisory, finding and deadline | Separate upstream release, discovery, severity, applicability and controlling deadline; only use risk schedules where permitted; no reset by reclassification. | PM-V08-04: Overdue critical applicable patch escalates; ordinary exception cannot extend mandatory limit. | Finding, timestamps, risk and correction |
| PM-C08-05 — Scan closure | Security / assurance | At scans, significant change and retest | Qualify applicable authenticated, external and independent scanning conditions; distinguish CI scans from formal vendor evidence; remediate and retest. | PM-V08-05: Failed credentialed scan cannot establish coverage; corrected fixture requires passing retest. | Scope, credential coverage and retest |
| PM-C09-02 — Secure change | Software / release | Each governed change | Bind requirements, risk, diff, source revision, independent review and native verification; protect designated refs at applicable lifecycle gates; same safeguards for humans and AI. Qualify review effectiveness with seeded defects in isolated fixtures, including design and business-logic defects outside automated scan coverage; approval of a change carrying a seeded defect is a failed review qualification and keeps release denied until the corrected revision is re-reviewed. Reviewer qualification and independent checking of review evidence remain PM-C11. | PM-V09-02: Changed revision, self-approval and missing test fail protected acceptance; review of an isolated fixture change carrying a seeded business-logic defect outside automated scan coverage must detect it, an approval that misses it records a failed review qualification, and release stays denied until the corrected revision is re-reviewed with evidence bound to that revision; ordinary authorized documentation can proceed. | Change intent, diff, review, seeded-defect review results and tests |
| PM-C09-03 — Supply chain and licensing | Software / release | At dependency, build and distribution change | Pin qualified inputs; assess direct/transitive licensing, notices, provenance, SBOM and vulnerabilities; verify distributed artifact matches approved source/build. | PM-V09-03: Unapproved license, tampered dependency and missing provenance fail affected acceptance. | Lock, SBOM, license and provenance |
| PM-C09-04 — Publication and promotion | Release / security | Before protected publication or promotion | Scan outgoing content including intermediate history and artifacts; separate environment authority; verify approved immutable artifact identity; no autonomous production changes. | PM-V09-04: Synthetic secret in intermediate history and wrong artifact digest rejected. | History scan, authorization, provenance and promotion |
| PM-C09-05 — Reproducible release and recovery | Release / operations | At build, upgrade and correction | Qualify build, migration, preflight and rollback/forward recovery; verify compatible state and actual outcome; separate release evidence from task success. | PM-V09-05: Interrupted migration and incompatible artifact recover through approved path; original failure retained. | Build manifest, migration and recovery result |
| PM-C11-02 — Verification scope | Assurance / engineering | Before acceptance and significant change | Map applicable obligations and threats to assertions, authorized scope, fixture, expected result and reviewer; distinguish test method from applicability. | PM-V11-02: Missing negative case or authorized boundary causes incomplete qualification. | Plan, scope and traceability |
| PM-C11-03 — Reviewer qualification | Independent assurance / owner | At assignment and acceptance | Record competence, independence, scope, conflicts and evidence; AI review is advisory within human-led process; no protected self-acceptance. | PM-V11-03: Conflicting reviewer or unsupported assertion cannot close finding. | Assignment, competence and review decision |
| PM-C11-04 — Executed test fidelity | Assurance / engineering | At authorized test execution | Pin environment, source, tools, fixtures and criteria; record observed pass/fail/not-run separately; use isolated benign fixtures, no unapproved live scans. | PM-V11-04: Injected failure and skipped case stay distinct; changed artifact invalidates affected evidence. | Execution log, environment and limitations |
| PM-C11-05 — Correction and retest | Independent assurance / engineering | On finding and closure request | Preserve original evidence; link correction, regression retest, residual limitations and authorized disposition; no author-only closure. | PM-V11-05: Failed retest and missing reviewer prevent closure. | Finding history, correction, retest and acceptance |
| PM-C12-02 — Detection and escalation | Security / operations | At event or control failure | Collect scoped signals, classify actual impact, route accountable response; distinguish event, incident and false positive; protect sensitive reports. | PM-V12-02: Benign alert and silent control failure route to triage; unknown impact escalates. | Alert population, triage and escalation |
| PM-C12-03 — Containment and custody | Security / incident owner | At authorized incident response | Suspend affected actions, revoke scoped grants, quarantine affected data and preserve attributable evidence; restrict response to approved boundary. | PM-V12-03: Compromised synthetic credential revoked without unrelated tenant outage; original custody preserved. | Containment decision, action and custody |
| PM-C12-04 — Notification and coordination | Incident / authorized privacy owner | At applicable notice trigger | Maintain scoped contacts, actual contractual/legal decision and deadlines; authorize external notices and minimize disclosure; not all alerts are reportable. | PM-V12-04: Synthetic event routed correctly; unknown duty requires review, no automatic external disclosure. | Timeline, decision and authorized notice |
| PM-C12-05 — Incident recovery and learning | Operations / assurance | At recovery, incident review and exercise | Verify restored security before reopening; record root cause, corrective work, lessons, runbook change and retest; preserve original impact. | PM-V12-05: Incident stays open with missing affected-control or corrective evidence. | Recovery, exercise and corrective retest |
| PM-C13-02 — Compatible protected backups | Platform / recovery | At approved schedule and state change | Capture compatible state, Git, artifact and audit references in recoverable manifest; protect independent copy and key custody; record incomplete backups. | PM-V13-02: Missing required object or key access prevents completion; compatible manifest validates. | Backup manifest, integrity and custody |
| PM-C13-03 — Isolated restoration | Platform / recovery | At restore exercise and major change | Restore to approved isolated target; verify compatibility, rebuild derivatives and reconcile deletions, revoked access and uncertain actions before reopening. | PM-V13-03: Old-state fixture cannot resurrect revoked access or deleted data; measure usable recovery. | Restore, reconciliation and measured RPO/RTO |
| PM-C13-04 — Dependency continuity | Platform / operations | At qualification, failure and exercise | Assess actual compute, storage, network, utility and provider failure modes; safe stop or qualified fallback, compatible recovery and scoped objectives; no unverified HA. | PM-V13-04: Simulated provider/network/inference failure preserves safeguards and authorized recovery. | Dependency model, failure and fallback results |
| PM-C13-05 — Controlled reopening | Operations / assurance | At recovery and continuity review | Require verified security, identity, data and evidence integrity before reopening; compare recovery to objectives and retain deviations and corrective work. | PM-V13-05: Restored but stale authorization or missing required evidence blocks reopening. | Readiness, approval and measurements |
| PM-C16-02 — Purpose and processing roles | Privacy / owner | Before new processing or changed purpose | Record actual purpose, categories, parties, role, lawful basis if applicable, obligations and authorized destinations; unknown applicability requires review. | PM-V16-02: New synthetic use outside purpose denied or reviewed; no fabricated consent. | Processing and applicability record |
| PM-C16-03 — Disclosure and transfer | Privacy / supplier owner | Before transfer and endpoint/region change | Assess recipients, roles, terms, geography and transfer conditions; enforce approved destination and purpose at broker; rule configuration cannot authorize unlawful processing. | PM-V16-03: Restricted transfer or unqualified provider blocked; authorized transfer attributable. | Transfer assessment and disclosure record |
| PM-C16-04 — Rights requests | Privacy / data owner | At applicable request and disposition | Verify requester authority proportionately; locate scoped primary/derived data, assess lawful restrictions and track correction, deletion, response or justified refusal; protect third parties. | PM-V16-04: Wrong-scope request denied; valid correction reaches derivatives; legal hold respected. | Request, verification and disposition |
| PM-C16-05 — Privacy incidents and accountability | Privacy / incident owner | At complaint or suspected disclosure | Provide confidential reporting, assess actual scope and applicable notice duties, route authorized response, correct processing and record limitations; no private evidence in public Git. | PM-V16-05: Synthetic disclosure triggers scoped assessment; complaint stays open until documented disposition. | Case, impact, notification and correction |

### Remaining engineering and operational crosswalk

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C04-02 | PM-VPCI-6-3-2, PM-VPCI-12-5-1, PM-VSOC-CC2-1, PM-VISO-A-5-9, PM-VPCI-3-6-1-1, PM-VPCI-3-6-1-4, PM-VPCI-9-4-5, PM-VPCI-9-5-1, PM-VPCI-9-5-1-1, PM-VPCI-11-2-2, PM-VPCI-12-2-1 |
| PM-C04-03 | PM-VPCI-2-2-1, PM-VPCI-2-2-2, PM-VPCI-2-2-4, PM-VSOC-CC6-8, PM-VISO-A-8-9, PM-VISO-A-8-19, PM-VISO-A-8-1, PM-VPCI-1-5-1, PM-VPCI-2-2-5, PM-VPCI-2-2-6, PM-VPCI-2-3-1, PM-VPCI-10-6-1 |
| PM-C04-04 | PM-VPCI-1-2-1, PM-VPCI-11-5-2, PM-VSOC-CC7-1, PM-VISO-A-8-9, PM-VPCI-9-4-5-1, PM-VPCI-9-5-1-2, PM-VPCI-A3-3-2 |
| PM-C04-05 | PM-VPCI-1-2-8, PM-VPCI-6-5-2, PM-VPCI-6-5-3, PM-VISO-A-8-9, PM-VSOC-CC5-2, PM-VPCI-10-2-1-7, PM-VPCI-A3-2-2-1 |
| PM-C06-02 | PM-VPCI-3-2-1, PM-VPCI-3-3-1, PM-VSOC-P3-1, PM-VISO-A-5-12, PM-VISO-A-5-13, PM-VSOC-P3-2, PM-VISO-A-8-33, PM-VPCI-3-3-1-1, PM-VPCI-3-3-1-2, PM-VPCI-3-3-1-3, PM-VPCI-3-3-2, PM-VPCI-A3-2-5 |
| PM-C06-03 | PM-VPCI-3-4-1, PM-VPCI-4-2-2, PM-VSOC-C1-1, PM-VSOC-CC6-7, PM-VISO-A-8-11, PM-VISO-A-8-12, PM-VSOC-P4-1, PM-VSOC-P7-1, PM-VISO-A-5-10, PM-VPCI-1-4-5, PM-VPCI-3-4-2, PM-VPCI-3-5-1-1, PM-VPCI-7-2-6, PM-VPCI-A3-2-6 |
| PM-C06-04 | PM-VPCI-3-2-1, PM-VPCI-9-4-7, PM-VSOC-C1-2, PM-VSOC-P4-2, PM-VSOC-P4-3, PM-VISO-A-8-10, PM-VSOC-P6-7 |
| PM-C06-05 | PM-VPCI-3-2-1, PM-VSOC-P4-3, PM-VISO-A-8-10, PM-VISO-A-8-13 |
| PM-C08-02 | PM-VPCI-6-3-1, PM-VPCI-6-3-2, PM-VPCI-11-3-1, PM-VSOC-CC7-1, PM-VISO-A-8-8, PM-VISO-A-5-6, PM-VISO-A-5-7, PM-VSOC-CC5-2, PM-VPCI-5-2-3, PM-VPCI-12-3-4, PM-VPCI-A3-3-1 |
| PM-C08-03 | PM-VPCI-5-2-1, PM-VPCI-5-3-1, PM-VPCI-5-3-5, PM-VPCI-5-4-1, PM-VSOC-CC6-8, PM-VISO-A-8-7, PM-VPCI-5-2-2, PM-VPCI-5-3-2 |
| PM-C08-04 | PM-VPCI-6-3-1, PM-VPCI-6-3-3, PM-VPCI-11-3-1-1, PM-VPCI-12-3-1, PM-VISO-A-8-8 |
| PM-C08-05 | PM-VPCI-11-3-1, PM-VPCI-11-3-1-2, PM-VPCI-11-3-1-3, PM-VPCI-11-3-2, PM-VPCI-11-3-2-1, PM-VISO-A-8-29 |
| PM-C09-02 | PM-VPCI-6-2-3, PM-VPCI-6-5-1, PM-VSOC-CC8-1, PM-VISO-A-8-25, PM-VISO-A-8-32, PM-VISO-6-3, PM-VISO-8-1, PM-VISO-8-3, PM-VISO-A-5-8, PM-VISO-A-8-30, PM-VPCI-1-2-2, PM-VPCI-6-2-1, PM-VPCI-A3-2-2 |
| PM-C09-03 | PM-VPCI-6-3-2, PM-VPCI-6-2-4, PM-VSOC-CC6-8, PM-VISO-A-5-21, PM-VISO-A-5-32, PM-VPCI-6-4-3 |
| PM-C09-04 | PM-VPCI-6-5-1, PM-VPCI-6-5-3, PM-VPCI-6-5-5, PM-VISO-A-8-12, PM-VISO-A-8-31, PM-VISO-A-8-4, PM-VPCI-6-5-6 |
| PM-C09-05 | PM-VPCI-6-5-1, PM-VPCI-6-5-2, PM-VSOC-CC7-5, PM-VISO-A-8-32 |
| PM-C11-02 | PM-VPCI-11-4-1, PM-VSOC-CC4-1, PM-VISO-9-2-2, PM-VISO-A-8-29, PM-VISO-A-5-8, PM-VISO-A-8-30, PM-VPCI-A3-1-2 |
| PM-C11-03 | PM-VPCI-6-2-3-1, PM-VSOC-CC1-2, PM-VISO-9-2-1, PM-VISO-A-5-35 |
| PM-C11-04 | PM-VPCI-11-4-2, PM-VPCI-11-4-3, PM-VSOC-PI1-3, PM-VISO-A-8-22, PM-VISO-A-8-34, PM-VISO-A-8-33, PM-VPCI-6-4-1, PM-VPCI-11-6-1, PM-VPCI-A3-2-5-1 |
| PM-C11-05 | PM-VPCI-11-4-4, PM-VSOC-CC4-2, PM-VISO-10-2, PM-VISO-A-5-36 |
| PM-C12-02 | PM-VPCI-10-7-2, PM-VPCI-12-10-5, PM-VSOC-CC7-2, PM-VSOC-CC7-3, PM-VISO-A-5-25, PM-VISO-A-6-8, PM-VISO-A-5-24, PM-VPCI-12-10-3, PM-VPCI-12-10-4-1, PM-VPCI-A1-2-3 |
| PM-C12-03 | PM-VPCI-12-10-1, PM-VSOC-CC7-4, PM-VISO-A-5-26, PM-VISO-A-5-28, PM-VPCI-12-10-7, PM-VPCI-A3-2-5-2, PM-VPCI-A3-2-6-1 |
| PM-C12-04 | PM-VPCI-12-10-1, PM-VPCI-12-10-4, PM-VSOC-CC2-3, PM-VSOC-P6-6, PM-VISO-A-5-5, PM-VISO-7-4 |
| PM-C12-05 | PM-VPCI-12-10-2, PM-VPCI-12-10-6, PM-VSOC-CC7-5, PM-VISO-A-5-27, PM-VISO-10-2, PM-VPCI-10-7-1, PM-VPCI-10-7-3, PM-VPCI-A3-3-1-1 |
| PM-C13-02 | PM-VPCI-10-3-3, PM-VPCI-10-5-1, PM-VSOC-A1-2, PM-VISO-A-8-13, PM-VSOC-CC5-2 |
| PM-C13-03 | PM-VSOC-A1-3, PM-VSOC-PI1-5, PM-VISO-A-8-10, PM-VISO-A-8-13 |
| PM-C13-04 | PM-VSOC-CC9-1, PM-VSOC-CC9-2, PM-VISO-A-5-29, PM-VISO-A-5-30, PM-VISO-A-8-14, PM-VISO-4-1, PM-VISO-A-8-21 |
| PM-C13-05 | PM-VPCI-12-10-1, PM-VSOC-CC7-5, PM-VSOC-A1-3, PM-VISO-A-5-30, PM-VISO-A-5-37 |
| PM-C16-02 | PM-VSOC-P1-1, PM-VSOC-P2-1, PM-VSOC-P3-1, PM-VISO-4-2, PM-VISO-A-5-34, PM-VSOC-P3-2, PM-VSOC-P4-1, PM-VISO-A-6-1, PM-VPCI-12-7-1 |
| PM-C16-03 | PM-VPCI-4-2-2, PM-VSOC-P6-1, PM-VSOC-P6-4, PM-VSOC-CC9-2, PM-VISO-A-5-14, PM-VISO-A-5-19, PM-VSOC-P6-2, PM-VISO-A-6-6 |
| PM-C16-04 | PM-VSOC-P5-1, PM-VSOC-P5-2, PM-VSOC-P4-3, PM-VISO-A-5-34, PM-VISO-A-8-10, PM-VSOC-P6-7, PM-VSOC-P7-1 |
| PM-C16-05 | PM-VSOC-P6-3, PM-VSOC-P6-5, PM-VSOC-P6-6, PM-VSOC-P8-1, PM-VISO-A-5-25, PM-VISO-A-6-8 |

All 158 new links were checked against the corresponding parent links in the 464 existing framework designs. They supplement the previous 230 links. Coverage of all 17 families does not imply every framework row has complete subcontrol coverage, normative verification or implemented controls. Preserve actual applicability, independently verified evidence, ownership, launch-gate distinction and independent acceptance. No software dependency, resource provisioning or external provider access approved. Reuse PM-47 technology-aware scans and PM-48 rules with domain enforcement.

## Identity family semantic reconciliation

2026-12-22, proposed and unreviewed. Reconciled each of the 97 PM-C05 parent pairs that lacked a narrower link at baseline `8b78e88` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C05 subcontrol. Three narrower designs address gaps that no existing PM-C05 subcontrol tests: identity procedure accountability, grant prerequisites at the identity boundary, and environment-bound identities. Pairs without a genuine fit remain unresolved with a stated reason. A link records draft engineering traceability only; it does not activate a conditional or historical requirement, decide applicability or claim normative equivalence. All tests are unexecuted. Existing rows, identifiers and earlier crosswalk rows are unchanged.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C05-07 — Identity procedure and accountable administration | Identity / governance | At procedure, access-channel or administrator assignment change | Version identity, access and authentication procedures for each supported access channel and link them to the enforcing configuration. Bind grant, approval, revocation, recovery and access-review operations to currently assigned accountable human administrators; agents may execute bounded tasks but cannot hold or appoint approver roles. Record communication of material procedure changes to affected administrators. | PM-V05-07: A synthetic identity-administration action by an unassigned principal or agent, under an obsolete procedure revision, or through an access channel absent from the current procedure is denied or flagged; a material procedure change without recorded communication to affected administrators is flagged; accountable assignments reconcile to effective administration permissions. | Procedure revision and channel inventory, administrator assignments, permission reconciliation and denial evidence |
| PM-C05-08 — Access grant prerequisites | Identity / personnel authority | Before protected or custodial grant and on prerequisite expiry | Where an applicable obligation or approved role criterion requires it, gate protected and custodial grants on a recorded eligibility decision and duty acknowledgement. Store only a minimal prerequisite assertion and reference; screening and personnel records remain in authorized organizational systems. The eligibility decision remains with PM-C02-06; this control enforces it at the grant boundary. No automated employment or eligibility decision. | PM-V05-08: A synthetic protected or custodial grant lacking a required acknowledgement or eligibility assertion is denied; satisfied prerequisites permit the grant; an expired prerequisite triggers review; no personnel data appears in evidence. | Role criteria, minimal prerequisite assertion, grant decision and review record |
| PM-C05-09 — Environment-bound identities | Identity / platform | At environment provisioning, promotion and identity change | Bind each human and workload principal and credential to an explicit environment scope; pre-production identities hold no grant to production data or deployment authority. Maintain a runtime identity inventory per environment and exclude test accounts and test credentials from production before promotion. | PM-V05-09: A synthetic pre-production identity cannot read production fixture data or deploy; a test-account marker in a production identity inventory or build blocks promotion; the approved promotion identity succeeds. | Environment identity inventory, scoped grants, promotion gate and denial results |

### Identity reconciliation crosswalk

These rows supplement the earlier PM-C05 crosswalk rows; earlier links are retained.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C05-02 | PM-VPCI-2-2-2, PM-VPCI-8-2-3, PM-VPCI-8-6-3, PM-VPCI-10-2-2 |
| PM-C05-03 | PM-VPCI-3-4-2, PM-VPCI-6-2-4, PM-VPCI-7-2-6, PM-VPCI-10-3-1, PM-VPCI-A1-1-1, PM-VPCI-A1-1-2, PM-VPCI-A1-1-3, PM-VPCI-A1-2-1, PM-VSOC-CC6-7, PM-VSOC-PI1-2, PM-VSOC-PI1-4, PM-VSOC-C1-1, PM-VSOC-P5-1, PM-VISO-7-5-3, PM-VISO-A-5-14, PM-VISO-A-8-22, PM-VISO-A-8-27 |
| PM-C05-04 | PM-VPCI-2-2-7, PM-VSOC-CC6-6, PM-VISO-A-5-17, PM-VISO-A-6-7, PM-VISO-A-7-7 |
| PM-C05-05 | PM-VPCI-3-5-1-3, PM-VPCI-3-6-1, PM-VPCI-5-3-5, PM-VPCI-6-1-2, PM-VPCI-6-2-3-1, PM-VPCI-10-3-2, PM-VPCI-10-6-3, PM-VPCI-11-3-1-2, PM-VPCI-A1-1-1, PM-VSOC-CC3-3, PM-VSOC-CC6-8, PM-VISO-A-8-18, PM-VISO-A-8-34 |
| PM-C05-06 | PM-VPCI-2-3-2, PM-VPCI-3-6-1-3, PM-VPCI-7-2-5-1, PM-VSOC-CC7-4, PM-VISO-A-5-26, PM-VISO-A-5-29, PM-VISO-A-6-4, PM-VISO-A-7-9 |
| PM-C05-07 | PM-VPCI-7-1-1, PM-VPCI-7-1-2, PM-VPCI-8-1-1, PM-VPCI-8-1-2, PM-VPCI-A3-1-3, PM-VSOC-CC1-3, PM-VISO-5-3, PM-VISO-A-5-2 |
| PM-C05-08 | PM-VPCI-3-7-8, PM-VISO-A-6-1, PM-VISO-A-6-2 |
| PM-C05-09 | PM-VPCI-6-5-3, PM-VPCI-6-5-6, PM-VISO-A-8-31 |

### Identity pair dispositions

Each row records the disposition of one previously uncovered PM-C05 parent pair. Conditional and historical source conditions in PM-40, PM-41 and PM-42 are unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VPCI-2-2-2 | Linked | PM-C05-02 | Bootstrap and default accounts are principals; PM-V05-02 now denies an enabled default or bootstrap account absent from the approved registry (corrected 2026-12-24); default credential replacement remains PM-C04 |
| PM-VPCI-2-2-6 | Unresolved | — | Generic component security parameters; row states no identity-specific setting to test |
| PM-VPCI-2-2-7 | Linked | PM-C05-04 | Authenticated administrative entry points; per-entry-point bypass test fits; transport remains PM-C07-02 |
| PM-VPCI-2-3-2 | Linked | PM-C05-06 | Shared-credential holder offboarding raises a required rotation, and the credential is not treated as revoked until rotation is confirmed (PM-V05-06 corrected 2026-12-24); rotation itself remains PM-C07-05; condition (relevant shared wireless key) retained |
| PM-VPCI-3-4-1 | Unresolved | — | Role-based display is out of basic scope; no unmasking authorization design to test |
| PM-VPCI-3-4-2 | Linked | PM-C05-03 | In-scope principal without an explicit export or transfer grant is denied copy or export from a remote session (PM-V05-03 corrected 2026-12-24); destination and classification remain PM-C06-03; PAN-specific condition retained |
| PM-VPCI-3-5-1-3 | Linked | PM-C05-05 | Ordinary host or service login cannot exercise a decryption or backup-key permission held by a separate identity (PM-V05-05 corrected 2026-12-24); key custody remains PM-C07-04; condition retained |
| PM-VPCI-3-6-1 | Linked | PM-C05-05 | Custodian access is a separated privileged permission; unauthorized-use denial matches |
| PM-VPCI-3-6-1-2 | Unresolved | — | Protected key storage form is cryptographic custody under PM-C07; no PM-C05 assertion tests storage |
| PM-VPCI-3-6-1-3 | Linked | PM-C05-06 | Custodial grant absent from the approved list is detected and corrected, and revoked custodian denied (PM-V05-06 corrected 2026-12-24); unauthorized key use and export remain PM-C07 |
| PM-VPCI-3-7-2 | Unresolved | — | Recipient authorization is tested by PM-C07-03 audience checks; PM-C05-03 test does not exercise key distribution |
| PM-VPCI-3-7-6 | Unresolved | — | Manual cleartext operations not enabled; PM-C05-05 does not test dual control or split knowledge, and neither is inferred from ordinary privileged access. Remains unresolved until a dual-control and split-knowledge assertion and negative fixture exist (confirmed 2026-12-24) |
| PM-VPCI-3-7-7 | Unresolved | — | Key substitution authorization is action-bound approval and key lifecycle; no PM-C05 test covers it |
| PM-VPCI-3-7-8 | New subcontrol | PM-C05-08 | Custodial grant must be gated on recorded duty acknowledgement; no existing PM-C05 test |
| PM-VPCI-5-3-5 | Linked | PM-C05-05 | Disable or alteration without scoped maintenance elevation denied and expired elevation denied (PM-V05-05 corrected 2026-12-24); verified reactivation remains PM-C08 |
| PM-VPCI-6-1-2 | Linked | PM-C05-05 | Agent delegation separated from approval authority; self-approval prohibition fits |
| PM-VPCI-6-2-3-1 | Linked (partial) | PM-C05-05 | Non-author review and no self-approval only; management approval, reviewer qualification and revision binding are not PM-C05 tests and remain with PM-C09 and PM-C15-04; manual-review condition retained |
| PM-VPCI-6-2-4 | Linked | PM-C05-03 | Server-side authorization and access-bypass negative cases match scoped authorization tests |
| PM-VPCI-6-5-1 | Unresolved | — | Change approval binding is PM-C09-02 and PM-C15-04; separation is already traced through 6.5.4 |
| PM-VPCI-6-5-3 | New subcontrol | PM-C05-09 | Environment-scoped identities not asserted by existing grants or elevation tests |
| PM-VPCI-6-5-6 | New subcontrol | PM-C05-09 | Production identity inventory excluding test accounts needs an environment identity test |
| PM-VPCI-7-1-1 | New subcontrol | PM-C05-07 | Versioned access procedures linked to enforcing configuration; uncommunicated material change flagged (PM-V05-07 corrected 2026-12-24) |
| PM-VPCI-7-1-2 | New subcontrol | PM-C05-07 | Named accountability for grant, revocation and review reconciled to actual permissions |
| PM-VPCI-7-2-5-1 | Linked | PM-C05-06 | Excess workload grant detected, corrected and recorded, and overdue review flagged (PM-V05-06 corrected 2026-12-24); risk-based interval remains PM-C02-03 |
| PM-VPCI-7-2-6 | Linked | PM-C05-03 | Ordinary principal denied direct data-store queries outside authorized service methods (PM-V05-03 corrected 2026-12-24); restricted administrator audit remains PM-C10; condition retained |
| PM-VPCI-8-1-1 | New subcontrol | PM-C05-07 | Authentication procedures for every supported access channel; uncovered channel and uncommunicated change tests |
| PM-VPCI-8-1-2 | New subcontrol | PM-C05-07 | Accountable identity administration and recovery roles; agents cannot hold approver roles |
| PM-VPCI-8-2-3 | Linked | PM-C05-02 | Distinct per-customer credentials; credential for one customer environment rejected at another (PM-V05-02 corrected 2026-12-24); service-provider condition retained |
| PM-VPCI-8-3-2 | Unresolved | — | Factor storage and transport protection is cryptographic; no PM-C05 test inspects factor storage |
| PM-VPCI-8-3-8 | Unresolved | — | User guidance on factor protection; no identity enforcement assertion |
| PM-VPCI-8-3-10 | Unresolved | — | Historical row; a current control link would misrepresent its status |
| PM-VPCI-8-6-2 | Unresolved | — | Hardcoded credential prevention is secret handling; no PM-C05 test scans for embedded credentials |
| PM-VPCI-8-6-3 | Linked | PM-C05-02 | Workload credential expiry and revoked credential denial; workload password condition retained |
| PM-VPCI-10-2-1-1 | Unresolved | — | Event recording of sensitive access is PM-C10-02; no PM-C05 assertion; account-data condition separate |
| PM-VPCI-10-2-1-3 | Unresolved | — | Requirement is auditing audit access; scoped denial already traced through 10.3.1 |
| PM-VPCI-10-2-2 | Linked | PM-C05-02 | Stable actor identifiers; attribution surviving offboarding matches |
| PM-VPCI-10-3-1 | Linked | PM-C05-03 | Cross-scope audit read and export denied; audit records treated as scoped resources |
| PM-VPCI-10-3-2 | Linked | PM-C05-05 | Separately scoped writers and restricted administration; unauthorized mutation denied |
| PM-VPCI-10-6-3 | Linked | PM-C05-05 | Time settings restricted to separately permitted operators; unauthorized change denied |
| PM-VPCI-10-7-2 | Unresolved | — | Control-health liveness monitoring; no PM-C05 test of access-control health failure |
| PM-VPCI-11-3-1-2 | Linked | PM-C05-05 | Interactive scanner accounts managed as exceptional privileged access, consistent with 8.2.2 |
| PM-VPCI-12-2-1 | Unresolved | — | Approval to enable end-user technology; no identity enforcement assertion |
| PM-VPCI-12-6-1 | Unresolved | — | Awareness programme; no identity enforcement assertion |
| PM-VPCI-12-6-2 | Unresolved | — | Awareness programme review; no identity enforcement assertion |
| PM-VPCI-12-6-3 | Unresolved | — | Training and acknowledgement not stated as an access prerequisite; candidate for PM-C05-08 only if decided |
| PM-VPCI-12-6-3-1 | Unresolved | — | Awareness content; no identity enforcement assertion |
| PM-VPCI-12-6-3-2 | Unresolved | — | Awareness content; no identity enforcement assertion |
| PM-VPCI-A1-1-1 | Linked | PM-C05-03, PM-C05-05 | Bidirectional tenant denial and scoped, expiring provider support access; multi-tenant condition retained |
| PM-VPCI-A1-1-2 | Linked | PM-C05-03 | Two-tenant retrieval, search and export denial matches directly |
| PM-VPCI-A1-1-3 | Linked | PM-C05-03 | Tenant-scoped background resources and credentials; cross-tenant allocation denied |
| PM-VPCI-A1-2-1 | Linked | PM-C05-03 | Tenant-scoped audit retrieval; other tenant records denied |
| PM-VPCI-A3-1-3 | New subcontrol | PM-C05-07 | Human approvers distinguished from agents in assigned roles; designated-entity condition retained |
| PM-VSOC-CC1-3 | New subcontrol | PM-C05-07 | Approved role assignments traced to actual permissions |
| PM-VSOC-CC2-2 | Unresolved | — | General internal communication; identity procedure communication is within PM-C05-07 only for identity scope |
| PM-VSOC-CC3-3 | Linked | PM-C05-05 | Privilege abuse and self-approval scenarios match |
| PM-VSOC-CC5-2 | Unresolved | — | Broad technology control selection; one narrower link would overstate identity coverage |
| PM-VSOC-CC6-4 | Unresolved | — | Physical access and asset return; PM-C05-06 test does not cover physical credentials (see open question) |
| PM-VSOC-CC6-6 | Linked | PM-C05-04 | Remote authentication at each external entry point; bypass test fits |
| PM-VSOC-CC6-7 | Linked | PM-C05-03 | Unauthorized export denial by scope; destination enforcement remains PM-C03-03 and PM-C06-03 |
| PM-VSOC-CC6-8 | Linked | PM-C05-05 | Restricted installation permissions separated from ordinary permissions |
| PM-VSOC-CC7-4 | Linked | PM-C05-06 | Scoped credential revocation during incident response |
| PM-VSOC-PI1-2 | Linked | PM-C05-03 | Cross-project input rejection by resolved scope |
| PM-VSOC-PI1-4 | Linked | PM-C05-03 | Wrong-recipient delivery denied by scoped authorization |
| PM-VSOC-C1-1 | Linked | PM-C05-03 | Scoped access to confidential content across retrieval and storage |
| PM-VSOC-P2-1 | Unresolved | — | Consent and choice; no identity enforcement assertion |
| PM-VSOC-P3-2 | Unresolved | — | Explicit consent at collection; no identity enforcement assertion |
| PM-VSOC-P4-1 | Unresolved | — | Purpose limitation is PM-C15-03 and PM-C16; PM-C05-03 resolves scope, not purpose |
| PM-VSOC-P5-1 | Linked | PM-C05-03 | Cross-tenant request denial; data-subject identity verification remains PM-C16-04 |
| PM-VSOC-P6-1 | Unresolved | — | Disclosure gating on purpose and consent; no identity enforcement assertion |
| PM-VISO-5-3 | New subcontrol | PM-C05-07 | Assigned authority reflected in permissions; prohibited self-approval |
| PM-VISO-7-5-3 | Linked | PM-C05-03 | Unauthorized document edit and protected retrieval denied by scoped grants |
| PM-VISO-A-5-2 | New subcontrol | PM-C05-07 | Responsibility records compared with actual grants and decisions |
| PM-VISO-A-5-10 | Unresolved | — | Acceptable-use policy; execution scope enforcement is PM-C15-03 |
| PM-VISO-A-5-14 | Linked | PM-C05-03 | Transfer authorization by scope; channel and destination remain PM-C06/PM-C07 |
| PM-VISO-A-5-17 | Linked | PM-C05-04 | Recovery authorization and revoked factor denial |
| PM-VISO-A-5-26 | Linked | PM-C05-06 | Containment through scoped revocation of agent and human grants |
| PM-VISO-A-5-29 | Linked | PM-C05-06 | Recovery must not resurrect revoked access |
| PM-VISO-A-5-34 | Unresolved | — | Row test exercises privacy lifecycle, not scoped access; fit depends on adding an access case |
| PM-VISO-A-6-1 | New subcontrol | PM-C05-08 | Grant denied when required eligibility assertion absent; decision stays with PM-C02-06 |
| PM-VISO-A-6-2 | New subcontrol | PM-C05-08 | Protected access withheld until acknowledgement recorded |
| PM-VISO-A-6-4 | Linked | PM-C05-06 | Access-risk response is authorized revocation; no automated disciplinary decision |
| PM-VISO-A-6-7 | Linked | PM-C05-04 | Remote access authentication and expired identity denial |
| PM-VISO-A-7-2 | Unresolved | — | Physical entry credentials; PM-C05 tests are logical (see open question) |
| PM-VISO-A-7-7 | Linked | PM-C05-04 | Session lock and reauthentication, consistent with PCI 9.2.4 |
| PM-VISO-A-7-9 | Linked | PM-C05-06 | Credential revocation after suspected device loss |
| PM-VISO-A-8-1 | Unresolved | — | Device-posture conditioned authentication not asserted in PM-C05-04 |
| PM-VISO-A-8-12 | Unresolved | — | Content inspection and egress prevention; no distinct identity assertion |
| PM-VISO-A-8-15 | Unresolved | — | Event collection and integrity; identity-event capture already traced through PCI 10.2.1.4 |
| PM-VISO-A-8-18 | Linked | PM-C05-05 | Scoped explicit authorization for privileged utilities; no general elevation |
| PM-VISO-A-8-20 | Unresolved | — | Network path control; endpoint authentication is PM-C07-02 |
| PM-VISO-A-8-22 | Linked | PM-C05-03 | Cross-tenant denial portion of isolation boundaries |
| PM-VISO-A-8-23 | Unresolved | — | Destination filtering; no identity enforcement assertion |
| PM-VISO-A-8-24 | Unresolved | — | Cryptographic policy; key access separation traced only where explicit (PCI 3.5.1.3) |
| PM-VISO-A-8-26 | Unresolved | — | Requirements derivation; no enforcement assertion to test |
| PM-VISO-A-8-27 | Linked | PM-C05-03 | Least privilege and unauthorized resource access test |
| PM-VISO-A-8-31 | New subcontrol | PM-C05-09 | Environment-isolated credentials and deployment authority |
| PM-VISO-A-8-34 | Linked | PM-C05-05 | Assessor access scoped, authorized and time-limited; excessive scope denied |

### Identity correction pass

2026-12-24, proposed and unreviewed, baseline `41d5370`. Applies the review corrections recorded for PM-C05 on the RM-08 coordination issue. Where two comments conflict, the later comment governs. Remarks that only mention PM-C05 while correcting another family are not applied here. No link was added or removed and no subcontrol or verification identifier changed; five PM-C05 verification pass conditions were tightened so that existing links fit the linked row's planned verification. "Linked (partial)" means the link covers only the stated portion of the row; the remainder stays with the named controls. Structural counts are unchanged: 103 subcontrols, 1081 links, 1008/1509 parent pairs, 501 remaining, of which 37 are PM-C05. All tests remain unexecuted.

| Review comment | Requested correction | Disposition | Change |
| --- | --- | --- | --- |
| 7960758475 | Reconcile the 97 uncovered PM-C05 pairs, preserving source, condition and verification fit; record unjustified links as unresolved | Already satisfied | First pass at `80f211b` dispositioned all 97 pairs with reasons |
| 7961222607 | Check fit of PM-C05-02 candidates PCI 2.2.2 and 8.2.3 | Applied | PM-V05-02 adds an unregistered default or bootstrap account case and a cross-customer credential case |
| 7961222607 | PM-C05-02 candidate PCI 6.5.6 | Already satisfied | Linked to PM-C05-09, whose test inspects production identity inventory; a second PM-C05-02 link would duplicate it |
| 7961222607 | Check fit of PM-C05-03 candidates PCI 3.4.2 and 7.2.6 | Applied | PM-V05-03 adds in-scope export without an explicit grant and ordinary direct data-store query cases |
| 7961222607 | PM-C05-03 candidate PCI 3.6.1.3 | Applied | Linked to PM-C05-06, not PM-C05-03, because the row tests grant-to-custodian reconciliation; PM-V05-06 adds an unapproved custodial grant case |
| 7961222607 | Check fit of PM-C05-05 candidates PCI 3.5.1.3 and 5.3.5 | Applied | PM-V05-05 adds separate decryption authority and safeguard-disable cases |
| 7961222607 | PM-C05-05 candidate PCI 6.2.3.1 | Applied | Disposition marked partial: PM-C05-05 tests only non-author review and self-approval |
| 7961222607 | PM-C05-05 candidate PCI 6.5.3 | Already satisfied | Linked to PM-C05-09, whose test matches the row's environment identity case |
| 7961222607, superseded by 7963818400 | PM-C05-05 conditional candidate PCI 3.7.6 | Already satisfied (later comment) | Kept unresolved; rationale records that dual control is not inferred from ordinary privileged access |
| 7961222607 | Check fit of PM-C05-06 candidates PCI 2.3.2 and 7.2.5.1 | Applied | PM-V05-06 adds excess grant correction, overdue review and shared-credential rotation cases |
| 7961222607 | Decide whether PCI 7.1.1, 7.1.2, 8.1.1 and 8.1.2 need a narrow identity-governance assertion | Already satisfied; test tightened | PM-C05-07 was added in the first pass; PM-V05-07 now flags an uncommunicated material procedure change |

## Network and execution boundary family semantic reconciliation

2026-12-22, proposed and unreviewed. Reconciled each of the 55 PM-C03 parent pairs that lacked a narrower link at baseline `80f211b` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C03 subcontrol. Two narrower designs address gaps that no existing PM-C03 subcontrol tests: authorization and accountability of network changes, and health of network enforcement and detection. Pairs without a genuine fit remain unresolved with a stated reason. A link records draft engineering traceability only; it does not activate a conditional or historical requirement, decide applicability or claim normative equivalence. All tests are unexecuted. Existing rows, identifiers and earlier crosswalk rows are unchanged.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C03-06 — Network change authorization and accountable operation | Platform / governance | At network, route or policy change and at procedure or operator assignment change | Version network policy, rule sets and operating procedures and link them to the enforcing configuration. Bind each network, route and boundary-policy change to a reviewed plan, a recorded control-impact assessment and an action-bound approval by a currently assigned accountable human; agents may prepare changes but cannot approve them. Reconcile effective rule changes with approved change records after each change. | PM-V03-06: A synthetic network change without approval, without an impact assessment, approved by an unassigned principal or agent, or applied under an obsolete procedure revision is denied; an effective rule change with no matching approved record is flagged; an approved change succeeds and reconciles. | Policy and procedure revision, operator assignments, change plan, impact assessment, approval and effective-change reconciliation |
| PM-C03-07 — Network enforcement health and traffic detection | Security / platform | During operation, on detection content update and on enforcement, sensor, content or policy-delivery failure | Monitor liveness and effective state of egress mediation, segmentation rules and qualified network detection for anomalous inbound and outbound traffic, including covert outbound channels carried over permitted routes. Own the currency of network detection content (signatures, rules and baselines) against an approved currency limit; PM-C08 supplies qualified threat inputs but does not own detection content currency. Route alerts to accountable triage. When required network enforcement cannot be confirmed, fail closed for affected execution and connections; a silent sensor, an empty rule set or detection content that is stale or cannot be verified current is not healthy. Reuse qualified existing monitoring. | PM-V03-07: In isolated fixtures remove the egress policy, stop the detection sensor and emit a benign anomalous outbound attempt; affected runner traffic is denied, each condition raises an alert to the assigned triage role and detector loss is not reported as healthy; restored enforcement reopens only after verification. Load detection content older than its approved currency limit, and separately make the threat input or content update unavailable or fail; each case is reported unhealthy and alerted, never healthy. Send a benign synthetic covert outbound pattern (periodic beaconing or encoded data in name-resolution queries) over a route the egress policy permits; it is detected and alerted even though the connection is allowed. | Enforcement, sensor and detection content health population with content revision and age, alert and triage records, fail-closed decision and restoration evidence |

### Network and execution boundary reconciliation crosswalk

These rows supplement the earlier PM-C03 crosswalk rows; earlier links are retained.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C03-02 | PM-VPCI-1-2-1, PM-VPCI-A3-2-1 |
| PM-C03-03 | PM-VPCI-7-3-1, PM-VPCI-8-4-1, PM-VPCI-8-4-2, PM-VISO-A-5-14, PM-VISO-A-8-12 |
| PM-C03-04 | PM-VPCI-7-2-5, PM-VSOC-CC6-1 |
| PM-C03-05 | PM-VPCI-6-5-3, PM-VPCI-11-4-1, PM-VISO-A-8-31 |
| PM-C03-06 | PM-VPCI-1-1-1, PM-VPCI-1-1-2, PM-VPCI-1-2-2, PM-VPCI-A3-2-2 |
| PM-C03-07 | PM-VPCI-10-7-2, PM-VPCI-11-5-1, PM-VPCI-11-5-1-1, PM-VISO-A-5-29 |

### Network and execution boundary pair dispositions

Each row records the disposition of one previously uncovered PM-C03 parent pair. Conditional and historical source conditions in PM-40, PM-41 and PM-42 are unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VPCI-1-1-1 | New subcontrol | PM-C03-06 | Versioned network rules and procedures matched to deployed configuration; no existing PM-C03 test |
| PM-VPCI-1-1-2 | New subcontrol | PM-C03-06 | Assigned accountable network change and review roles; general delegation remains PM-C01-04 |
| PM-VPCI-1-2-1 | Linked | PM-C03-02 | Approved route baseline compared with effective routes; unauthorized path detected |
| PM-VPCI-1-2-2 | New subcontrol | PM-C03-06 | Unapproved network change denial and change-to-approval reconciliation not tested by PM-C03-02 to PM-C03-05 |
| PM-VPCI-1-4-5 | Unresolved | — | Disclosure of topology information; no PM-C03 test covers access to or redaction of network details |
| PM-VPCI-1-5-1 | Unresolved | — | Device posture and dual-connection condition; no PM-C03 assertion on endpoint controls |
| PM-VPCI-2-2-4 | Unresolved | — | Listener and service minimization is hardening under PM-C04-03; PM-C03 tests routes and task capabilities |
| PM-VPCI-3-4-2 | Unresolved | — | Sensitivity-based copy and clipboard restriction in remote sessions; PM-C03-03 tests destinations, not session channels |
| PM-VPCI-4-2-1 | Unresolved | — | Transport trust validation is PM-C07-02; canary blocking is classification, not a route decision |
| PM-VPCI-6-2-4 | Unresolved | — | Application defect categories; PM-C03 tests network and runner boundaries, not input handling (confirmed 2026-12-24) |
| PM-VPCI-6-5-3 | Linked | PM-C03-05 | Environment route separation verified as part of segmentation; identities remain PM-C05-09; condition retained |
| PM-VPCI-6-5-5 | Unresolved | — | Real payment data exclusion is classification and intake; no PM-C03 assertion |
| PM-VPCI-7-2-1 | Unresolved | — | Role and resource authorization matrix is PM-C05-03; no distinct network or runner assertion (confirmed 2026-12-24) |
| PM-VPCI-7-2-5 | Linked | PM-C03-04 | Runner capability limits deny unrelated process, workspace and control-plane operations |
| PM-VPCI-7-3-1 | Linked | PM-C03-03 | Direct-route and alternate-path bypass of enforcement points denied; authorization logic remains PM-C05-03 |
| PM-VPCI-7-3-3 | Unresolved | — | Grant-level default deny and authorization policy outage; no PM-C03 subcontrol tests authorization policy (confirmed 2026-12-24) |
| PM-VPCI-8-2-3 | Unresolved | — | Per-customer credential separation; no network or execution assertion; service-provider condition separate |
| PM-VPCI-8-4-1 | Linked | PM-C03-03 | Direct-route denial to administrative entry points; factor enforcement remains PM-C05-04; condition retained |
| PM-VPCI-8-4-2 | Linked | PM-C03-03 | Alternate entry routes cannot bypass the authenticated boundary; factors remain PM-C05-04; condition retained |
| PM-VPCI-8-4-3 | Unresolved | — | Remote-access factor enforcement only; no route assertion beyond PM-C05-04 |
| PM-VPCI-9-2-1 | Unresolved | — | Physical facility entry; PM-C03 tests are logical |
| PM-VPCI-9-2-3 | Unresolved | — | Physical protection of network equipment; PM-C03 tests are logical |
| PM-VPCI-10-3-2 | Unresolved | — | Audit store writer separation is identity and evidence integrity; no network assertion |
| PM-VPCI-10-3-3 | Unresolved | — | Log delivery resilience is evidence availability under PM-C10-07; no route assertion |
| PM-VPCI-10-6-2 | Unresolved | — | Time-source configuration control; PM-C03-03 destination test does not cover configuration change (see open question; confirmed 2026-12-24) |
| PM-VPCI-10-7-2 | New subcontrol | PM-C03-07 | Network protection and segmentation liveness with fail-closed response; no existing PM-C03 test |
| PM-VPCI-11-4-1 | Linked | PM-C03-05 | Segmentation scope and expected path matrix portion of methodology; tester and retention remain PM-C11 |
| PM-VPCI-11-4-2 | Unresolved | — | Internal penetration testing is broader than the PM-C03-05 route matrix |
| PM-VPCI-11-4-3 | Unresolved | — | External penetration testing is broader than the PM-C03-05 route matrix |
| PM-VPCI-11-5-1 | New subcontrol | PM-C03-07 | Network intrusion detection coverage, benign alert fixture and detection content update state; stale content or an unavailable update is reported unhealthy and alerted (PM-V03-07 corrected 2026-12-24); response remains PM-C12-02; no existing PM-C03 test |
| PM-VPCI-11-5-1-1 | New subcontrol | PM-C03-07 | Detection of anomalous outbound traffic, including a benign covert outbound pattern over a permitted route (PM-V03-07 corrected 2026-12-24); PM-C03-03 denies but does not alert; response remains PM-C12-02; service-provider condition retained |
| PM-VPCI-12-5-1 | Unresolved | — | Component inventory is PM-C04-02; PM-C03-02 records trust zones and routes, not components |
| PM-VPCI-12-5-2-1 | Unresolved | — | Service-provider cadence condition; PM-C03-02 trigger is change-based |
| PM-VPCI-12-5-3 | Unresolved | — | Organizational restructuring review; no network assertion |
| PM-VPCI-A1-2-1 | Unresolved | — | Tenant audit retrieval; no network or execution assertion |
| PM-VPCI-A3-2-1 | Linked | PM-C03-02 | Topology and route revalidation on scope change; designated-entity condition retained |
| PM-VPCI-A3-2-2 | New subcontrol | PM-C03-06 | Network change denied without control-impact assessment and accountable sign-off; designated-entity condition retained |
| PM-VSOC-CC1-3 | Unresolved | — | Organizational structure and reporting lines; network operator accountability alone would overstate coverage |
| PM-VSOC-CC3-2 | Unresolved | — | Risk assessment process is PM-C02-02; no network enforcement assertion |
| PM-VSOC-CC6-1 | Linked | PM-C03-04 | Execution-boundary portion: out-of-scope and cross-workspace access denied; identity portions remain PM-C05 |
| PM-VSOC-CC9-2 | Unresolved | — | Supplier assessment; no network enforcement assertion |
| PM-VISO-4-3 | Unresolved | — | ISMS scope determination; trust zones inform but do not test it |
| PM-VISO-6-1-2 | Unresolved | — | Risk assessment process is PM-C02-02; no network enforcement assertion |
| PM-VISO-A-5-14 | Linked | PM-C03-03 | Destination and channel authorization for transfers; classification and purpose remain PM-C06-03 and PM-C16-03 |
| PM-VISO-A-5-15 | Unresolved | — | Access control policy; row test does not exercise network paths |
| PM-VISO-A-5-23 | Unresolved | — | Cloud service governance and exit; no network enforcement assertion |
| PM-VISO-A-5-29 | New subcontrol | PM-C03-07 | Degraded network enforcement fails closed; broader recovery remains PM-C13 |
| PM-VISO-A-6-7 | Unresolved | — | Remote working endpoint and identity controls; no PM-C03 assertion |
| PM-VISO-A-7-1 | Unresolved | — | Physical facility boundaries; PM-C03 tests are logical |
| PM-VISO-A-7-12 | Unresolved | — | Physical cabling and network admission of connected devices; no PM-C03 admission test (see open question) |
| PM-VISO-A-8-12 | Linked | PM-C03-03 | Network egress destination enforcement; content inspection remains PM-C06-03 |
| PM-VISO-A-8-14 | Unresolved | — | Redundancy and failure domains are continuity under PM-C13 and PM-C17 |
| PM-VISO-A-8-21 | Unresolved | — | Network service provider agreements and failure behavior; supplier and continuity scope |
| PM-VISO-A-8-26 | Unresolved | — | Requirements derivation; no enforcement assertion to test |
| PM-VISO-A-8-31 | Linked | PM-C03-05 | Cross-environment path denial verified by segmentation; credentials remain PM-C05-09 |

### Network and execution boundary correction pass

2026-12-24, proposed and unreviewed, baseline `f7aeb86`. Applies the review corrections recorded for PM-C03 on the RM-08 coordination issue. Where two comments conflict, the later comment governs; no conflict was found. Remarks that only mention PM-C03 while correcting another family are not applied here: 7993584556 (PM-C14-07 consumes PM-C03 network enforcement) and 7995458715 (PM-C04 keeps trust separation with PM-C03-04) ask nothing of PM-C03, and both are consistent with the current PM-C03-03 and PM-C03-04 contracts. No link was added or removed and no subcontrol or verification identifier changed. The PM-C03-07 contract and the PM-V03-07 pass condition were tightened so the existing PCI 11.5.1 and 11.5.1.1 links fit those rows' planned verification of update state and suspicious outbound communication. Structural counts are unchanged: 103 subcontrols, 1081 links, 1008/1509 parent pairs, 501 remaining, of which 35 are PM-C03. All tests remain unexecuted.

| Review comment | Requested correction | Disposition | Change |
| --- | --- | --- | --- |
| 7960758475 | Reconcile the 55 uncovered PM-C03 pairs, preserving source, condition and verification fit; record unjustified links as unresolved | Already satisfied | First pass at `80f211b` dispositioned all 55 pairs with reasons; 35 remain unresolved |
| 7963818400 | Retain the impact, approval and effective-change reconciliation contract and the enforcement-health negative fixtures of the selected candidate | Already satisfied | PM-C03-06 and PM-V03-06, and PM-C03-07 and PM-V03-07, are present; PM-V03-07 is extended below, not weakened |
| 7963818400 | Do not link application defect classes, role matrices, authorization outage or time-source settings without matching assertions | Already satisfied | PCI 6.2.4, 7.2.1, 7.3.3 and 10.6.2 remain unresolved for PM-C03; rationale rows note the confirmation |
| 8001359853 | PM-C03-07 owns network intrusion detection content currency, with PM-C08 threat inputs; add an explicit stale-content fixture if absent | Applied | Fixture was absent. PM-C03-07 contract assigns content currency against an approved limit; PM-V03-07 adds stale content and unavailable or failed update cases; PCI 11.5.1 rationale updated |
| 8001359853 | PM-C03-07 owns covert-channel detection | Applied | PM-C03-07 contract covers covert outbound channels over permitted routes; PM-V03-07 adds a benign covert outbound pattern case; PCI 11.5.1.1 rationale updated |

## Governed workflow family semantic reconciliation

2026-12-22, proposed and unreviewed. Reconciled each of the 33 PM-C15 parent pairs that lacked a narrower link at baseline `25d6959` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C15 subcontrol. Two narrower designs address gaps that no existing PM-C15 subcontrol tests: anomaly signals from agent, model and tool activity, and provenance and labelling of model-derived content. Pairs without a genuine fit remain unresolved with a stated reason. A link records draft engineering traceability only; it does not activate a conditional or historical requirement, decide applicability or claim normative equivalence. All tests are unexecuted. Existing rows, identifiers and earlier crosswalk rows are unchanged.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C15-07 — Agent activity anomaly signals | Security / AI | During task execution and on signal producer, detection rule or policy change | Emit structured signals for denied or quarantined model and tool invocations, attempted scope expansion, injected-instruction detections, unexpected destinations and repeated failed effects; correlate them with task, actor and scope and route them to the accountable triage role through qualified existing detection. Deterministic rules decide alerting; model-assisted triage may annotate but cannot suppress, downgrade or close a required signal. A silent signal producer is not healthy. | PM-V15-07: In an isolated fixture, a burst of denied tool calls and an out-of-scope destination attempt raise a correlated alert to the assigned triage role; a model-generated recommendation to dismiss a seeded required signal leaves it open; stopping the signal producer raises a health alert. | Signal contract, detection rule revision, alert and triage records, producer health evidence |
| PM-C15-08 — Model-derived content provenance and labelling | Software / AI | Each persisted model or tool output and on input revision or classification change | Label each persisted model- or tool-derived artifact as derived, with model and version, input revisions and the most restrictive input classification. Derived content cannot be stored or presented as an original observation, verified personal fact or control evidence unless separately validated; inferred values carry an explicit inferred marker. Mark derived content stale when a material input revision is superseded. | PM-V15-08: A synthetic summary stored without a derivation label is rejected; a derived summary offered as control evidence is refused; output from a restricted-labelled input carries that label through export; an inferred attribute is marked inferred; superseding an input marks dependent derived content stale. | Derivation label schema, label propagation results, evidence refusal and staleness records |

### Governed workflow reconciliation crosswalk

These rows supplement the earlier PM-C15 crosswalk rows; earlier links are retained.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C15-03 | PM-VSOC-CC6-1, PM-VISO-A-5-34 |
| PM-C15-04 | PM-VPCI-7-2-3, PM-VPCI-8-2-4, PM-VPCI-10-2-1-2, PM-VSOC-CC3-3, PM-VSOC-CC6-3 |
| PM-C15-05 | PM-VPCI-10-2-1-2 |
| PM-C15-06 | PM-VPCI-6-2-1, PM-VSOC-CC3-3 |
| PM-C15-07 | PM-VPCI-10-4-1-1, PM-VSOC-CC7-2, PM-VISO-A-8-16 |
| PM-C15-08 | PM-VSOC-CC2-1, PM-VSOC-P7-1, PM-VISO-A-5-13 |

### Governed workflow pair dispositions

Each row records the disposition of one previously uncovered PM-C15 parent pair. Conditional and historical source conditions in PM-40, PM-41 and PM-42 are unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VPCI-6-2-1 | Linked | PM-C15-06 | Agent-produced change accepted only with passing tests, requirements check and independent review; threat review remains PM-C09 and PM-C01 |
| PM-VPCI-7-2-1 | Unresolved | — | Role and resource matrix comparison is PM-C05-03; PM-C15-03 enforces invocation capability but tests no matrix |
| PM-VPCI-7-2-3 | Linked | PM-C15-04 | Access grant as protected effect: approval bound to target and validity; expired and self-approval rejected |
| PM-VPCI-7-3-2 | Unresolved | — | Role-to-permission and workload identity enforcement is PM-C05-03; no PM-C15 test of role assignments |
| PM-VPCI-7-3-3 | Unresolved | — | Grant-level default deny and policy outage; no PM-C15 test exercises authorization policy unavailability (see open question) |
| PM-VPCI-8-2-4 | Linked | PM-C15-04 | Identity lifecycle change as protected effect; approval binding to exact target and parameters rejects mismatched change |
| PM-VPCI-8-2-8 | Unresolved | — | Interactive session timeout is PM-C05-04; workload identity separation is PM-C05-02 |
| PM-VPCI-8-6-1 | Unresolved | — | Interactive service login and emergency access are PM-C05-02 and PM-C05-05; no PM-C15 assertion |
| PM-VPCI-10-2-1-2 | Linked | PM-C15-04, PM-C15-05 | Approval, operation intent and effect reconciled for privileged actions; event recording remains PM-C10-02 |
| PM-VPCI-10-4-1-1 | New subcontrol | PM-C15-07 | Deterministic alerting on agent activity anomalies; model-assisted triage cannot suppress required signals |
| PM-VPCI-10-4-3 | Unresolved | — | Exception disposition, corrective action and closure are PM-C12; PM-C15-07 tests detection and routing only |
| PM-VPCI-A1-1-2 | Unresolved | — | Cross-tenant data non-return for retrieval and tools is tested by PM-C05-03 and PM-C03-04; PM-C15-02 scope test does not verify it |
| PM-VSOC-CC1-3 | Unresolved | — | Responsibility and delegation structure is PM-C01-04; no PM-C15 test of reporting lines |
| PM-VSOC-CC2-1 | New subcontrol | PM-C15-08 | Model-derived summaries distinguished from original observations and marked stale on superseded input; population reconciliation remains PM-C10-03 |
| PM-VSOC-CC3-2 | Unresolved | — | Risk assessment process is PM-C02-02; model and tool trust boundaries inform but do not test it |
| PM-VSOC-CC3-3 | Linked | PM-C15-04, PM-C15-06 | Agent self-approval rejected and model success claim with failing test refused; fraud risk assessment remains PM-C02 |
| PM-VSOC-CC3-4 | Unresolved | — | Change risk assessment is PM-C02-02; PM-C15-03 denies an unqualified endpoint but does not test assessment linkage (see open question) |
| PM-VSOC-CC6-1 | Linked | PM-C15-03 | Model and tool invocation boundary portion: disallowed destination and restricted data denied; identity portions remain PM-C05 |
| PM-VSOC-CC6-3 | Linked | PM-C15-04 | Executing agent cannot approve its own protected action; grant review remains PM-C05 |
| PM-VSOC-CC7-2 | New subcontrol | PM-C15-07 | Agent and tool anomalies correlated with task scope; signal producer outage detected |
| PM-VSOC-P3-1 | Unresolved | — | Purpose and field allowlists at collection are PM-C16 and PM-C06; no PM-C15 test of AI enrichment minimization |
| PM-VSOC-P5-2 | Unresolved | — | Correction propagation to indexes, caches and recipients is PM-C06 and PM-C16 lifecycle; no PM-C15 test |
| PM-VSOC-P7-1 | New subcontrol | PM-C15-08 | Inferred values labelled and provenance retained; stale and conflicting source detection remains PM-C06 |
| PM-VISO-6-1-2 | Unresolved | — | Risk assessment process is PM-C02-02; no PM-C15 enforcement assertion |
| PM-VISO-8-2 | Unresolved | — | Risk reassessment on change is PM-C02-02; no PM-C15 test links model change to reassessment |
| PM-VISO-A-5-7 | Unresolved | — | Threat advisory intake and analysis are PM-C08 and PM-C02; no PM-C15 test consumes advisories |
| PM-VISO-A-5-9 | Unresolved | — | Asset and owner inventory including models and tools is PM-C04-02; PM-C15-03 records versions per invocation only |
| PM-VISO-A-5-13 | New subcontrol | PM-C15-08 | Classification label propagated from inputs to model-derived artifacts and through export |
| PM-VISO-A-5-34 | Linked | PM-C15-03 | Prohibited transfer of restricted data to a model endpoint denied; privacy roles and rights handling remain PM-C16 |
| PM-VISO-A-6-3 | Unresolved | — | Human competence is PM-C02-06; no PM-C15 assertion on human training |
| PM-VISO-A-8-3 | Unresolved | — | Server-side tenant and resource authorization tested by PM-C05-03; PM-C15-03 test does not exercise cross-tenant access |
| PM-VISO-A-8-11 | Unresolved | — | Masking and unmasking authorization are data treatment under PM-C06; PM-C15-03 denies rather than masks |
| PM-VISO-A-8-16 | New subcontrol | PM-C15-07 | Model and tool activity monitored, alerts routed to accountable triage and silent producer detected |

### Governed workflow correction pass

2026-12-24, proposed and unreviewed, baseline `1aeb682`. Reviews the corrections recorded for PM-C15 on the RM-08 coordination issue. Where two comments conflict, the later comment governs; no conflict was found. No recorded comment asks for a change to a PM-C15 subcontrol, link, assertion or test. Remarks that only mention PM-C15 while correcting another family are not applied here: 8001359853 asks PM-C08 to leave general monitoring rows with PM-C10, PM-C12 and PM-C15, which is consistent with the current PM-C15-07 links to PCI 10.4.1.1, SOC 2 CC7.2 and ISO A.8.16; 7966377223 records PM-C15 commit ancestry only. No link was added or removed and no subcontrol, verification identifier or pass condition changed. Structural counts are unchanged: 103 subcontrols, 1081 links, 1008/1509 parent pairs, 501 remaining, of which 19 are PM-C15. All tests remain unexecuted.

| Review comment | Requested correction | Disposition | Change |
| --- | --- | --- | --- |
| 7960758475 | Reconcile the 33 uncovered PM-C15 pairs, preserving source, condition and verification fit; record unjustified links as unresolved | Already satisfied | First pass at `25d6959` dispositioned all 33 pairs with reasons; 19 remain unresolved |
| 7963818400 | Use `25d6959` as the serialized base for PM-C15 | Already satisfied | First pass recorded on baseline `25d6959`; no change |

## Data protection and lifecycle family semantic reconciliation

2026-12-22, proposed and unreviewed. Reconciled each of the 80 PM-C06 parent pairs that lacked a narrower link at baseline `9063950` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C06 subcontrol. Three narrower designs address gaps that no existing PM-C06 subcontrol tests: an inventory of classified data locations and flows reconciled against observed state, discovery of restricted data already at rest, and propagation of source corrections and restrictions to derivatives. Pairs without a genuine fit remain unresolved with a stated reason. A link records draft engineering traceability only; it does not activate a conditional or historical requirement, decide applicability or claim normative equivalence. All tests are unexecuted. Existing rows, identifiers and earlier crosswalk rows are unchanged.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C06-06 — Data location and flow inventory | Privacy / knowledge | At store, integration, destination or classification change and at scope review | Maintain a versioned inventory of each store and derivative holding classified project data, including sources, databases, indexes, embeddings, caches, logs, artifacts, backups and provider copies, and of each authorized flow and destination, with classification, accountable owner and purpose reference. Reconcile observed stores, flows and destinations against the inventory; an unknown location or destination is a discrepancy, not an exclusion. Record that no real payment account data store is authorized in the basic scope. Component inventory remains PM-C04-02 and scope decisions remain PM-C01-02. | PM-V06-06: Trace a synthetic classified canary through authorized paths and compare the result with the inventory; an uninventoried store, derivative or destination is flagged and opens review; a store classified for real payment account data in the basic scope is flagged; a complete matching trace passes. | Versioned data inventory and flow map, canary trace, discrepancy and review records |
| PM-C06-07 — Restricted-data discovery at rest | Privacy / security | At the approved cadence, after significant change and on detector change | Scan authorized project stores and derivatives, including repositories and their history, indexes, logs, artifacts and backups, for restricted-data markers using qualified existing scanners. Qualify detector coverage for each supported store and file type; report unsupported coverage as a gap, not a clean result. Route an unexpected finding to quarantine and accountable investigation; containment and incident handling remain PM-C12-03 and cadence remains PM-C02-03. No scanning of live production or client data without separate authorization. | PM-V06-07: Seed approved synthetic restricted markers across each supported store and file type in an isolated fixture; each marker is detected and quarantined with an open case; an unsupported format is reported as a coverage gap; a clean fixture produces no finding. | Scanner and detector versions, coverage matrix, findings, quarantine and case references |
| PM-C06-08 — Derivative propagation of source changes | Knowledge / privacy | On source correction, reclassification, restriction or withdrawn processing authority | Propagate source corrections, classification or restriction changes and withdrawn processing authority to dependent indexes, embeddings, caches, summaries and pending exports before their next use; block or rebuild a derivative that cannot be updated. Record propagation status and any recipient that may require notice; notice decisions remain PM-C16-04 and deletion remains PM-C06-04. | PM-V06-08: Correct and then restrict a synthetic source record; subsequent retrieval, search and export return only the corrected and restricted state from every derivative; an unrefreshable cache entry is blocked rather than served stale; propagation status is recorded. | Change event, derivative dependency map, propagation and block results |

### Data protection reconciliation crosswalk

These rows supplement the earlier PM-C06 crosswalk rows; earlier links are retained.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C06-02 | PM-VPCI-3-3-3, PM-VPCI-3-5-1, PM-VPCI-6-5-5, PM-VISO-A-5-34 |
| PM-C06-03 | PM-VPCI-4-2-1, PM-VPCI-10-2-1-1, PM-VPCI-10-3-1, PM-VPCI-A1-1-2, PM-VSOC-CC6-1, PM-VISO-A-5-14, PM-VISO-A-6-6, PM-VISO-A-8-3, PM-VISO-A-8-4, PM-VISO-A-8-15 |
| PM-C06-04 | PM-VPCI-10-5-1, PM-VSOC-CC6-5, PM-VISO-A-5-33, PM-VISO-A-5-34, PM-VISO-A-7-14 |
| PM-C06-05 | PM-VSOC-PI1-5 |
| PM-C06-06 | PM-VPCI-1-2-4, PM-VPCI-1-4-4, PM-VPCI-12-5-2, PM-VPCI-A3-2-1, PM-VSOC-CC2-1, PM-VSOC-CC6-1, PM-VISO-A-5-9 |
| PM-C06-07 | PM-VPCI-3-5-1, PM-VPCI-12-5-2, PM-VPCI-A3-2-1, PM-VPCI-A3-2-5-1, PM-VPCI-A3-2-5-2 |
| PM-C06-08 | PM-VSOC-P2-1, PM-VSOC-P5-2, PM-VISO-A-5-34 |

### Data protection pair dispositions

Each row records the disposition of one previously uncovered PM-C06 parent pair. A pair is recorded as a new subcontrol disposition when any of its links is to PM-C06-06, PM-C06-07 or PM-C06-08. Conditional and historical source conditions in PM-40, PM-41 and PM-42 are unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VPCI-1-2-4 | New subcontrol | PM-C06-06 | Classified canary traced against the documented flow map; no existing PM-C06 test compares flows to an inventory; account-data condition retained |
| PM-VPCI-1-4-4 | New subcontrol | PM-C06-06 | Inventory confirms no authorized real payment-data store in basic scope; non-public store path remains PM-C03-03 |
| PM-VPCI-3-1-1 | Unresolved | — | Policy revision and acknowledgement; no PM-C06 test of data-policy governance beyond PM-C01-05 |
| PM-VPCI-3-1-2 | Unresolved | — | Custodian assignment and acceptance is PM-C01-04; PM-C06-02 resolves data ownership at intake, not role acceptance |
| PM-VPCI-3-3-3 | Linked | PM-C06-02 | Synthetic issuer-data ingestion rejected before indexing; issuer-only condition and pending formal applicability retained |
| PM-VPCI-3-5-1 | New subcontrol | PM-C06-02, PM-C06-07 | Synthetic PAN rejected at intake; absence of recoverable fixtures across database, Git, index, backups and logs needs an at-rest discovery test; encryption remains PM-C07-04 |
| PM-VPCI-3-5-1-2 | Unresolved | — | Disk and backup encryption with key separation is PM-C07-04; no PM-C06 test exercises storage-layer protection |
| PM-VPCI-4-1-1 | Unresolved | — | Transport policy and governed route inventory; network route reconciliation is not a PM-C06-06 data-flow test (see open question) |
| PM-VPCI-4-2-1 | Linked | PM-C06-03 | Classified canary blocked before outbound transfer matches prohibited export denial; transport validation remains PM-C07-02 |
| PM-VPCI-6-4-3 | Unresolved | — | Browser script inventory and integrity; no PM-C06 assertion; payment-page condition not enabled |
| PM-VPCI-6-5-5 | Linked | PM-C06-02 | Inert markers denied at ingress and synthetic dataset lineage match intake classification; incident evidence remains PM-C12 |
| PM-VPCI-6-5-6 | Unresolved | — | Test-dataset exclusion is a promotion gate under PM-C09 and PM-C05-09; no PM-C06 test inspects build artifacts |
| PM-VPCI-7-2-1 | Unresolved | — | Role and resource authorization matrix is PM-C05-03; PM-C06-03 tests data boundaries, not a role matrix |
| PM-VPCI-9-4-1 | Unresolved | — | Physical media custody and encryption are PM-C14-04 and PM-C07-04; no PM-C06 media test |
| PM-VPCI-9-4-2 | Unresolved | — | Media classification is asserted by PM-C14-04; PM-C06-02 classifies records at intake, not media |
| PM-VPCI-9-4-3 | Unresolved | — | Offsite media transfer custody is PM-C14-04; no PM-C06 assertion |
| PM-VPCI-9-4-5 | Unresolved | — | Media inventory is PM-C04-02 and PM-C14-04; PM-C06-06 inventories data stores and flows, not media objects |
| PM-VPCI-9-4-6 | Unresolved | — | Hard-copy staging and destruction are physical custody under PM-C14-04 |
| PM-VPCI-10-2-1-1 | Linked | PM-C06-03 | Access events carry scope without restricted contents; redaction test matches; event recording remains PM-C10-02; account-data condition retained |
| PM-VPCI-10-3-1 | Linked | PM-C06-03 | Audit logs are a scoped derived store; cross-scope read and export denial matches; reviewer roles remain PM-C05 |
| PM-VPCI-10-5-1 | Linked | PM-C06-04 | Controlled expiry and holds for audit records; retention duration and archive restore remain PM-C10-05 and PM-C13 |
| PM-VPCI-12-5-1 | Unresolved | — | System-component inventory is PM-C04-02; PM-C06-06 records data locations, not components |
| PM-VPCI-12-5-2 | New subcontrol | PM-C06-06, PM-C06-07 | Data flows, storage locations including backups and discovery evidence feed scope confirmation; scope decision remains PM-C01-02 |
| PM-VPCI-12-5-2-1 | Unresolved | — | Service-provider cadence condition only; cadence is PM-C02-03 and scope review PM-C01-02 |
| PM-VPCI-12-5-3 | Unresolved | — | Organizational restructuring review; no data protection assertion |
| PM-VPCI-12-8-1 | Unresolved | — | Service provider inventory is PM-C02-04; row test compares the service list, not data flows |
| PM-VPCI-12-8-2 | Unresolved | — | Written provider agreements; no PM-C06 assertion |
| PM-VPCI-12-8-3 | Unresolved | — | Supplier due diligence is PM-C02-04; no PM-C06 test |
| PM-VPCI-12-8-4 | Unresolved | — | Provider compliance status monitoring is PM-C02-05; no PM-C06 test |
| PM-VPCI-12-8-5 | Unresolved | — | Responsibility allocation is PM-C02-04; no PM-C06 test |
| PM-VPCI-A1-1-2 | Linked | PM-C06-03 | Two-tenant retrieval, vector search, cache and export denial for original and derived records; multi-tenant condition retained |
| PM-VPCI-A1-2-2 | Unresolved | — | Forensic evidence collection and custody are PM-C12-03 and PM-C10-04; no PM-C06 test |
| PM-VPCI-A3-2-1 | New subcontrol | PM-C06-06, PM-C06-07 | Data flows, stores and discovered restricted data reconciled at scope revalidation; designated-entity condition retained |
| PM-VPCI-A3-2-5-1 | New subcontrol | PM-C06-07 | Detector qualified per supported store and file type; designated-entity condition retained |
| PM-VPCI-A3-2-5-2 | New subcontrol | PM-C06-07 | Unexpected finding quarantined and routed to investigation; containment remains PM-C12-03; designated-entity condition retained |
| PM-VPCI-A3-2-6-1 | Unresolved | — | Investigation of an attempted transfer is PM-C12; PM-C06-03 tests the denial, not the response |
| PM-VSOC-CC2-1 | New subcontrol | PM-C06-06 | Classified data and flow inventory reconciled against observed locations; derived-summary labelling remains PM-C15-08 |
| PM-VSOC-CC2-3 | Unresolved | — | External communication of boundaries and commitments; no PM-C06 assertion |
| PM-VSOC-CC3-2 | Unresolved | — | Risk assessment process is PM-C02-02; no PM-C06 enforcement assertion |
| PM-VSOC-CC6-1 | New subcontrol | PM-C06-03, PM-C06-06 | Classified asset inventory and retrieval and storage boundary portions; identity portions remain PM-C05 |
| PM-VSOC-CC6-5 | Linked | PM-C06-04 | Hold protection, authorized disposal and provider disposal evidence; media sanitization remains PM-C14-04 |
| PM-VSOC-CC7-3 | Unresolved | — | Event triage is PM-C12-02; no PM-C06 test supplies affected classification to triage (see open question) |
| PM-VSOC-CC9-2 | Unresolved | — | Supplier assessment; no PM-C06 assertion |
| PM-VSOC-PI1-2 | Unresolved | — | Schema, replay and completeness validation are PM-C15-02; PM-C06-02 tests classification, not input validity |
| PM-VSOC-PI1-4 | Unresolved | — | Output validation is PM-C15-06 and recipient scope PM-C05-03; row test does not vary classification |
| PM-VSOC-PI1-5 | Linked | PM-C06-05 | Restore without reviving deleted content matches; write reconciliation remains PM-C15-05 |
| PM-VSOC-P1-1 | Unresolved | — | Privacy notice content is PM-C16-02; no PM-C06 test |
| PM-VSOC-P2-1 | New subcontrol | PM-C06-08 | Withdrawn choice propagated as a restriction to derivatives; consent capture remains PM-C16-02 |
| PM-VSOC-P5-1 | Unresolved | — | Requester verification and response are PM-C16-04; no PM-C06 assertion |
| PM-VSOC-P5-2 | New subcontrol | PM-C06-08 | Correction propagation to indexes and caches; no existing PM-C06 test; recipient notice remains PM-C16-04 |
| PM-VSOC-P6-1 | Unresolved | — | Purpose, consent and recipient gating is PM-C16-03; row test varies destination, not classification |
| PM-VSOC-P6-2 | Unresolved | — | Disclosure register is PM-C10-02 and PM-C16-03; no PM-C06 test |
| PM-VSOC-P6-3 | Unresolved | — | Unauthorized disclosure case handling is PM-C12 and PM-C16-05 |
| PM-VSOC-P6-4 | Unresolved | — | Third-party privacy commitments are PM-C02 and PM-C16-03 |
| PM-VISO-4-3 | Unresolved | — | ISMS scope determination is PM-C01-02; data inventory informs but does not test it |
| PM-VISO-6-1-2 | Unresolved | — | Risk assessment process is PM-C02-02; no PM-C06 enforcement assertion |
| PM-VISO-7-5-3 | Unresolved | — | Document access and revision are PM-C05-03 and PM-C10-05; row test reviews retention rather than exercising holds or disposal |
| PM-VISO-A-5-9 | New subcontrol | PM-C06-06 | Data and knowledge inventory with owners compared with actual stores; components remain PM-C04-02 |
| PM-VISO-A-5-11 | Unresolved | — | Asset and access return are PM-C05-06 and PM-C14; no PM-C06 test of information return |
| PM-VISO-A-5-14 | Linked | PM-C06-03 | Restricted material denied to public Git and unauthorized models with redacted audit; channel remains PM-C07-02 |
| PM-VISO-A-5-19 | Unresolved | — | Supplier risk assessment is PM-C02-04; no PM-C06 test |
| PM-VISO-A-5-20 | Unresolved | — | Supplier agreement terms are PM-C02-04; no PM-C06 test |
| PM-VISO-A-5-23 | Unresolved | — | Cloud exit and portability; PM-C06-04 records provider deletion but the row test does not exercise disposal |
| PM-VISO-A-5-28 | Unresolved | — | Evidence custody is PM-C10-04 and PM-C12-03; no PM-C06 test |
| PM-VISO-A-5-32 | Unresolved | — | Dataset and asset rights are licensing under PM-C09-03; no PM-C06 test |
| PM-VISO-A-5-33 | Linked | PM-C06-04 | Purpose-specific retention and authorized disposal; integrity and recovery remain PM-C10-04 and PM-C13 |
| PM-VISO-A-5-34 | New subcontrol | PM-C06-02, PM-C06-04, PM-C06-08 | Personal-data intake, deletion and correction propagation portions; prohibited transfer remains PM-C15-03 and privacy roles PM-C16 |
| PM-VISO-A-6-5 | Unresolved | — | Offboarding revocation and asset return are PM-C05-06 and PM-C14-03 |
| PM-VISO-A-6-6 | Linked | PM-C06-03 | Restricted sharing denied without authorization; agreement assessment remains PM-C02-04 and PM-C16-03 |
| PM-VISO-A-7-6 | Unresolved | — | Secure-area procedures are physical under PM-C14-02 |
| PM-VISO-A-7-7 | Unresolved | — | Screen lock and physical handling are PM-C05-04 and PM-C14 |
| PM-VISO-A-7-10 | Unresolved | — | Media custody, transfer and disposition are PM-C14-04; no PM-C06 media test |
| PM-VISO-A-7-14 | Linked | PM-C06-04 | Hold protection and disposal reconciliation; media sanitization remains PM-C14-04 |
| PM-VISO-A-8-3 | Linked | PM-C06-03 | Cross-tenant retrieval and vector search denial for original and derived records |
| PM-VISO-A-8-4 | Linked | PM-C06-03 | Restricted-data publication denial portion; repository grants and protected promotion remain PM-C05 and PM-C09 |
| PM-VISO-A-8-15 | Linked | PM-C06-03 | Redaction of restricted values in event records; collection and integrity remain PM-C10 |
| PM-VISO-A-8-24 | Unresolved | — | Cryptographic policy and key lifecycle are PM-C07 |
| PM-VISO-A-8-26 | Unresolved | — | Requirements derivation; no enforcement assertion to test |
| PM-VISO-A-8-30 | Unresolved | — | Contracted development governance is PM-C02-04 and PM-C09-02; no PM-C06 test of client material handling |
| PM-VISO-A-8-31 | Unresolved | — | No PM-C06 assertion excludes production data classes from non-production stores (see open question) |

### Data protection correction pass

2026-12-24, proposed and unreviewed, baseline `9c56ffc`. Reviews the corrections recorded for PM-C06 on the RM-08 coordination issue. Where two comments conflict, the later comment governs; no conflict was found. No recorded comment asks for a change to a PM-C06 subcontrol, link, assertion or test. Remarks that only mention PM-C06 are not applied as corrections: 7965745015 and 7966377223 record PM-C06 commit ancestry only. Comment 7971090767 corrects PM-C13 and states that PM-C06 owns retention and hold policy while PM-C13 enforces it for backup copies; that boundary is checked below and needs no PM-C06 change. No link was added or removed and no subcontrol, verification identifier or pass condition changed. Structural counts are unchanged: 103 subcontrols, 1081 links, 1008/1509 parent pairs, 501 remaining, of which 51 are PM-C06. All tests remain unexecuted.

| Review comment | Requested correction | Disposition | Change |
| --- | --- | --- | --- |
| 7960758475 | Reconcile the 80 uncovered PM-C06 pairs, preserving source, condition and verification fit; record unjustified links as unresolved | Already satisfied | First pass at `01e591d` dispositioned all 80 pairs with reasons; 51 remain unresolved |
| 7971090767 | PM-C06 owns retention and hold policy; PM-C13 enforces it for backup copies | Already satisfied | PM-C06-04 already owns purpose-specific retention, holds and disposal across stores, and PM-V06-04 tests hold denial; PM-C13-06 already defers record retention rules to PM-C06-04; the backup-copy treatments in that comment belong to the PM-C13 correction pass |

## Software change and release family semantic reconciliation

2026-12-22, proposed and unreviewed. Reconciled each of the 49 PM-C09 parent pairs that lacked a narrower link at baseline `01e591d` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C09 subcontrol. Two narrower designs address gaps that no existing PM-C09 subcontrol tests: a security verification gate whose required checks are derived from the significance of each change, and versioned secure development procedures with accountable roles reconciled to actual change records. Pairs without a genuine fit remain unresolved with a stated reason. A link records draft engineering traceability only; it does not activate a conditional or historical requirement, decide applicability or claim normative equivalence. All tests are unexecuted. Existing rows, identifiers and earlier crosswalk rows are unchanged.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C09-06 — Change-triggered security verification gate | Release / assurance | Each governed change before protected acceptance or promotion and on trigger rule change | Classify the significance of each change from its changed components, boundaries, dependencies and configuration using versioned deterministic trigger rules evaluated through PM-48. Derive the required verification set for the exact revision, which may include configuration validation against the approved baseline, vulnerability scans, control retests on affected resources, an impact assessment record and penetration test referral. Block protected acceptance or promotion until each required result is bound to the exact revision and passes, or carries an authorized disposition where the applicable obligation permits one. A missing, stale, timed-out or empty result counts as not passed and raises a control-health signal, and so does a result that declares incomplete scan coverage, an unsupported ecosystem or component type, or advisory data that is unavailable or older than the approved currency limit; result qualification and advisory currency remain PM-C08-06. A change the trigger rules cannot classify, or that touches a component or path absent from the classified inventory, is treated as significant and requires the full verification set; it never defaults to the documentation-only set. A change that removes, disables, bypasses or weakens a safeguard, including a pipeline check, blocking threshold, gate rule, trigger rule or hardening setting, is classified by its effect on the checks that actually run for the revision rather than by file type, is significant and requires independent approval under PM-C09-02. A configuration validation result that reports a deviation from the approved hardening profile blocks promotion of a new deployment; profiles and deployed settings remain PM-C04-03. A candidate that retains a component whose applicable patch is overdue on the PM-C08-04 deadline record is blocked; deadline computation, the upstream release clock, no reset and escalation remain PM-C08-04. Record triggered obligations even when another family performs them; scan conduct, test execution and assessment content remain PM-C08, PM-C11 and PM-C02. | PM-V09-06: In an isolated fixture, a synthetic change that adds an exposed component triggers configuration validation, scans and control retests; promotion stays blocked while a required result is missing, refers to the prior revision, reports an unresolved finding above the applicable threshold or comes from a scanner that exited without output, and the empty result raises a health signal; a scan result that reports incomplete coverage or an unsupported ecosystem, or that relies on unavailable or stale advisory data, counts as not passed; a change the trigger rules cannot classify stays blocked until the full verification set passes; a change that removes a required scan step, lowers a blocking threshold or narrows a trigger rule is classified by the reduced set of checks that would run, stays blocked and is referred for independent approval; a configuration validation result reporting a deviation from the approved hardening profile blocks promotion of a new deployment; a candidate retaining a component whose critical patch is overdue on the PM-C08-04 deadline record is blocked; a documentation-only change triggers only its defined checks; complete passing results for the exact revision allow promotion and the trigger decision is recorded. | Trigger rule revision, change classification including unclassified and safeguard-loss decisions, required verification set, revision-bound results with coverage and advisory currency qualifiers, gate decisions and health signals |
| PM-C09-07 — Secure development procedure and accountable roles | Software / governance | At procedure, pipeline or role assignment change | Version secure development, build, release and deployment procedures and link each to the enforcing pipeline configuration and the applicable control obligations. Assign accountable humans for design, review, vulnerability triage, build and release; agents may execute bounded steps but cannot hold or appoint approval roles. Record the procedure revision, executing role and approver on each change and release record, and record communication of material procedure changes to the assigned roles. Policy governance remains PM-C01-05 and evidence procedure governance remains PM-C10-08. | PM-V09-07: A synthetic change or release executed under a superseded procedure revision, through a pipeline step absent from the current procedure, or with an unassigned or agent-held approver role is denied or flagged; sampled change records reconcile to current role assignments and procedure revisions; communication of a material procedure change is recorded for each assigned role. | Procedure revisions, pipeline-to-procedure mapping, role assignments, change record reconciliation and communication records |

### Software change and release reconciliation crosswalk

These rows supplement the earlier PM-C09 crosswalk rows; earlier links are retained.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C09-02 | PM-VPCI-1-2-8, PM-VPCI-6-2-3-1, PM-VPCI-6-5-4, PM-VSOC-CC3-3, PM-VSOC-CC5-1, PM-VISO-A-5-3, PM-VISO-A-8-26, PM-VISO-A-8-28 |
| PM-C09-03 | PM-VISO-A-8-19 |
| PM-C09-04 | PM-VPCI-8-6-2 |
| PM-C09-05 | PM-VISO-A-8-19 |
| PM-C09-06 | PM-VPCI-2-2-1, PM-VPCI-6-3-3, PM-VPCI-10-7-2, PM-VPCI-11-3-1-3, PM-VPCI-11-3-2-1, PM-VPCI-A3-2-2-1, PM-VPCI-A3-3-1, PM-VSOC-CC3-4, PM-VISO-A-8-8, PM-VISO-A-8-29 |
| PM-C09-07 | PM-VPCI-6-1-1, PM-VPCI-6-1-2, PM-VSOC-CC5-3, PM-VISO-A-5-37 |

### Software change and release pair dispositions

Each row records the disposition of one previously uncovered PM-C09 parent pair. A pair is recorded as a new subcontrol disposition when any of its links is to PM-C09-06 or PM-C09-07. Conditional and historical source conditions in PM-40, PM-41 and PM-42 are unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VPCI-1-2-8 | Linked | PM-C09-02 | Unapproved edit to protected configuration source fails protected acceptance; drift detection remains PM-C04-04 and PM-C04-05 |
| PM-VPCI-2-2-1 | New subcontrol (partial) | PM-C09-06 | Pre-production gate portion only: a missing configuration validation result, or one reporting a deviation from the approved hardening profile, blocks promotion of a new deployment (pass condition tightened in the correction pass); hardening profiles and actual deployed settings remain PM-C04-03 and newly discovered weaknesses PM-C08-06 |
| PM-VPCI-3-7-7 | Unresolved | — | Key substitution is a runtime key lifecycle operation under PM-C07; PM-C09-02 governs source changes, not provider key actions |
| PM-VPCI-6-1-1 | New subcontrol | PM-C09-07 | Versioned development and release procedures linked to pipeline and change records; no existing PM-C09 test |
| PM-VPCI-6-1-2 | New subcontrol | PM-C09-07 | Accountable design, review, triage, build and release roles reconciled to sampled actions; delegation separation also PM-C05-05 |
| PM-VPCI-6-2-2 | Unresolved | — | Developer competence and training are PM-C02-06; no PM-C09 assertion |
| PM-VPCI-6-2-3-1 | Linked | PM-C09-02 | Self-review and approval of a different revision fail protected acceptance; reviewer qualification remains PM-C11-03; manual-review condition retained |
| PM-VPCI-6-3-3 | New subcontrol (partial) | PM-C09-06 | Blocked acceptance portion only: a candidate retaining a component whose critical patch is overdue on the PM-C08-04 deadline record is blocked (pass condition tightened in the correction pass); deadline computation, upstream release clock, no reset, escalation and deployed-version reconciliation remain PM-C08-04 |
| PM-VPCI-6-4-1 | Unresolved | — | Historical superseded row; current web protection is 6.4.2 and retest is PM-C11-05; no link to a retired alternative |
| PM-VPCI-6-5-4 | Linked | PM-C09-02 | Self-approved promotion fails protected acceptance; wrong-environment promotion is asserted by PM-C09-04 but not exercised by its test (see open question) |
| PM-VPCI-7-1-1 | Unresolved | — | Access procedures are PM-C05-07; no PM-C09 assertion |
| PM-VPCI-8-6-2 | Linked | PM-C09-04 | Synthetic credential in source and intermediate history rejected; runtime secret retrieval remains PM-C07; workload password condition retained |
| PM-VPCI-10-2-1-7 | Unresolved | — | System object event capture is PM-C10 and object inventory PM-C04; no PM-C09 test |
| PM-VPCI-10-7-2 | New subcontrol | PM-C09-06 | Silent failure of a release pipeline security check blocks promotion and raises a health signal; alerting and response remain PM-C10-06 and PM-C12-02 |
| PM-VPCI-11-3-1-3 | New subcontrol | PM-C09-06 | Significant change triggers required internal scan and blocks until passing rescan; scan conduct and tester independence remain PM-C08-05 and PM-C11 |
| PM-VPCI-11-3-2-1 | New subcontrol | PM-C09-06 | Significant change triggers required external scan and blocks until findings at the source threshold are resolved; scan conduct remains PM-C08-05 |
| PM-VPCI-11-4-1 | Unresolved | — | Penetration test methodology is PM-C11; no PM-C09 assertion |
| PM-VPCI-11-4-2 | Unresolved | — | PM-C09-06 refers significant changes for testing, but the row test reviews scope, results and independence under PM-C11; confirmed unresolved in the correction pass |
| PM-VPCI-11-4-3 | Unresolved | — | PM-C09-06 refers significant changes for testing, but the row test reviews reports and tester qualification under PM-C11; confirmed unresolved in the correction pass |
| PM-VPCI-11-5-2 | Unresolved | — | Deployed file integrity comparison is not tested by PM-C09-04, which verifies artifact digest only at promotion |
| PM-VPCI-11-6-1 | Unresolved | — | Payment-page script monitoring; condition not enabled and no PM-C09 assertion |
| PM-VPCI-A2-1-2 | Unresolved | — | Legacy POI condition not enabled; no PM-C09 test of legacy change restrictions |
| PM-VPCI-A3-2-2-1 | New subcontrol | PM-C09-06 | Control retests on affected resources required at change completion; inventory update remains PM-C04; designated-entity condition retained |
| PM-VPCI-A3-3-1 | New subcontrol | PM-C09-06 | Automated code review and scanner health portion; other control classes remain with their families; designated-entity condition retained |
| PM-VSOC-CC3-3 | Linked | PM-C09-02 | Change self-approval scenario fails protected acceptance; fraud risk assessment remains PM-C02 |
| PM-VSOC-CC3-4 | New subcontrol | PM-C09-06 | Change gate rejects a significant change without the required impact assessment record; assessment content remains PM-C02-02 |
| PM-VSOC-CC5-1 | Linked | PM-C09-02 | Incompatible change approval roles rejected; control derivation from risk remains PM-C02-02 |
| PM-VSOC-CC5-2 | Unresolved | — | Broad technology control selection; one narrower link would overstate software delivery coverage; confirmed unresolved in the correction pass |
| PM-VSOC-CC5-3 | New subcontrol | PM-C09-07 | Stale development procedure revision detected on change records; execution population remains PM-C10-08 |
| PM-VSOC-CC7-1 | Unresolved | — | Drift and advisory monitoring are PM-C04-04 and PM-C08; row test has no change or release gate |
| PM-VSOC-PI1-1 | Unresolved | — | Quality criteria and schemas are PM-C15-02 and PM-C15-06; PM-C09-02 binds requirements but tests no rejection of undefined criteria |
| PM-VSOC-PI1-2 | Unresolved | — | Input validation and replay handling are PM-C15-02; no PM-C09 assertion |
| PM-VSOC-PI1-3 | Unresolved | — | Processing state, idempotency and reconciliation are PM-C15; no PM-C09 assertion |
| PM-VISO-4-4 | Unresolved | — | Process interface mapping; no PM-C09 enforcement assertion |
| PM-VISO-7-5-2 | Unresolved | — | Document identity and accepted status metadata; PM-C09-02 explicitly lets ordinary documentation proceed and tests no metadata |
| PM-VISO-7-5-3 | Unresolved | — | Unauthorized edit is PM-C05-03; no PM-C09 test exercises obsolete document revision use |
| PM-VISO-10-1 | Unresolved | — | Improvement backlog and outcome review are PM-C01-05 and PM-C11-05; no PM-C09 test |
| PM-VISO-A-5-3 | Linked | PM-C09-02 | Change author cannot accept own protected work; escalation remains PM-C01-04 |
| PM-VISO-A-5-27 | Unresolved | — | Lessons to corrective work are PM-C12-05 and PM-C11-05; no PM-C09 test links a change to an incident lesson |
| PM-VISO-A-5-37 | New subcontrol | PM-C09-07 | Build and deployment procedure revisions linked to execution records; other runbooks remain PM-C12 and PM-C13 |
| PM-VISO-A-8-7 | Unresolved | — | Malicious content detection and quarantine are PM-C08-03; PM-C09-03 integrity checks do not detect malware |
| PM-VISO-A-8-8 | New subcontrol | PM-C09-06 | Gate portion: scanner failure or unresolved finding blocks acceptance; ownership and deadlines remain PM-C08 |
| PM-VISO-A-8-9 | Unresolved | — | Row test exercises drift detection under PM-C04-04; approved-change portion is not tested by the row |
| PM-VISO-A-8-18 | Unresolved | — | Privileged utility authorization is PM-C05-05; no PM-C09 test of utility execution |
| PM-VISO-A-8-19 | Linked | PM-C09-03, PM-C09-05 | Unapproved package rejected by pinned qualified inputs and provenance; verified rollback through approved recovery path |
| PM-VISO-A-8-26 | Linked | PM-C09-02 | Change bound to requirements fails acceptance when a linked test is missing; criteria and threat derivation remain PM-C02 and PM-C11-02 (see open question) |
| PM-VISO-A-8-27 | Unresolved | — | Architecture and failure semantics are PM-C01, PM-C03 and PM-C15-04; PM-C09-02 does not test ADR or threat model inspection |
| PM-VISO-A-8-28 | Linked | PM-C09-02 | Identical review and test gate for human and AI changes; scanner detection of vulnerable fixtures remains PM-C08-02 |
| PM-VISO-A-8-29 | New subcontrol | PM-C09-06 | Acceptance blocked until the triggered security test set passes for the exact revision; test planning remains PM-C11-02 |

### Software change and release correction pass

2026-12-24, proposed and unreviewed, baseline `82d6537`. Applies the review corrections recorded for PM-C09 on the RM-08 coordination issue. Where two comments conflict, the later comment governs; no conflict was found. Comment 8001359853 states for PM-C08 that PCI 6.3.3 also requires PM-C08-04 deadline evidence, which agrees with the partial PM-C09-06 treatment below. Remarks that only mention PM-C09 while correcting another family are not applied here: 7971090767 (failed-change rollback stays PM-C09) agrees with PM-C09-05 and with the unresolved PM-C13 rationale for PCI 6.5.1, and 7997410961 (cryptographic code misuse stays PM-C11 and PM-C09 with PM-C07 policy inputs) asks nothing of PM-C09; the existing PM-C09-03 link to PCI 6.2.4 is unchanged. The alternate first-pass proposal named in 7965745015 is not in this repository, so its unknown-change and safeguard-loss cases are written from the comment's description, not copied. No link was added or removed and no subcontrol or verification identifier changed. The PM-C09-02 and PM-C09-06 contracts and the PM-V09-02 and PM-V09-06 pass conditions were tightened; PCI 2.2.1 and 6.3.3 are marked as partial links to PM-C09-06. The PM-C09-02 link to PCI 6.2.3, which predates RM-08, is retained as a partial link: the review gate and seeded-defect detection portion is now tested, while automated checks remain PM-C08 and corrective retests PM-C11-05. Structural counts are unchanged: 103 subcontrols, 1081 links, 1008/1509 parent pairs, 501 remaining, of which 25 are PM-C09. All tests remain unexecuted.

| Review comment | Requested correction | Disposition | Change |
| --- | --- | --- | --- |
| 7960758475 | Reconcile the 49 uncovered PM-C09 pairs, preserving source, condition and verification fit; record unjustified links as unresolved | Already satisfied | First pass at `d5de608` dispositioned all 49 pairs with reasons; 25 remain unresolved |
| 7965745015 | Retain explicit unknown-change classification | Applied | PM-C09-06 contract: a change the trigger rules cannot classify, or that touches a path absent from the classified inventory, is significant and never defaults to the documentation-only set; PM-V09-06 adds the unclassifiable change case |
| 7965745015 | Retain effective safeguard-loss fixtures | Applied | PM-C09-06 contract classifies a change by its effect on the checks that actually run and requires independent approval under PM-C09-02; PM-V09-06 adds removed scan step, lowered blocking threshold and narrowed trigger rule cases |
| 7965745015 | Leave PCI 2.2.1 and 6.3.3 unresolved unless the exact assertion and test support the link | Applied | Neither PM-V09-06 case exercised the row's gate element. PM-C09-06 and PM-V09-06 add a configuration deviation block for a new deployment (PCI 2.2.1) and an overdue critical patch block that consumes the PM-C08-04 deadline record (PCI 6.3.3); both links are retained and marked partial, with the remaining elements assigned to PM-C04-03, PM-C08-04 and PM-C08-06 |
| 7965745015 | Leave PCI 11.4.2, 11.4.3 and SOC CC5.2 unresolved unless the exact assertion and test support the link | Already satisfied | All three remain unresolved for PM-C09; rationale rows note the confirmation |
| 7966377223 | Put seeded manual code-review defect detection under PM-C09-02 (review effectiveness), with PM-C11 independently checking evidence and qualification | Applied | PM-C09-02 contract adds review effectiveness qualification with seeded design and business-logic defects; PM-V09-02 adds a missed seeded defect case that records a failed review qualification and keeps release denied; reviewer qualification and evidence checking remain PM-C11 |
| 7966377223 | Retain PCI 6.2.3 unresolved until the assertion and fixture are defined | Already satisfied | The PM-C11 pair for PCI 6.2.3 remains unresolved and is not changed here. The PM-C09-02 link predates RM-08; with the assertion and fixture now defined it is retained as partial |
| 8001359853 | Fail-closed PM-C09-06 integration for stale or unavailable advisory feeds, unsupported ecosystems and incomplete scans | Applied | PM-C09-06 contract and PM-V09-06 treat a result declaring incomplete coverage, an unsupported ecosystem, or unavailable or stale advisory data as not passed; the producing fixtures and result qualification belong to the PM-C08-06 correction pass. Consistency with the coordination issue's TAS-01 and TAS-03 was not checked because that text is not in this repository |

## Risk, supplier and competence family semantic reconciliation

2026-12-22, proposed and unreviewed. Reconciled each of the 67 PM-C02 parent pairs that lacked a narrower link at baseline `d5de608` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C02 subcontrol. One narrower design addresses a gap that no existing PM-C02 subcontrol tests: dated review of technology support, cryptographic deprecation and the threat basis of risk-based technology decisions, with migration plans. Many uncovered PM-C02 pairs are policy, leadership, management review and accountability rows whose assertions match PM-C01 subcontrols rather than risk, supplier or competence controls; these remain unresolved rather than linked to an ill-fitting test. A link records draft engineering traceability only; it does not activate a conditional or historical requirement, decide applicability or claim normative equivalence. All tests are unexecuted. Existing rows, identifiers and earlier crosswalk rows are unchanged.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C02-07 — Technology lifecycle and threat-basis reevaluation | Risk / platform owner | At planned technology review, vendor support or deprecation notice, advisory affecting a risk-based technology decision and material change | For each inventoried technology class, including cryptographic suites and protocols, record vendor support status and end date, deprecation or weakness notices and the threat basis of any risk-based technology decision, such as treating a system type as not requiring malware protection. Require a dated review, an approved migration or replacement plan for unsupported or deprecated items and reevaluation of a risk-based decision when its threat basis changes. Unsupported or deprecated items without an approved plan or authorized treatment are flagged and block affected acceptance where an obligation requires it; a mandatory requirement cannot be risk-accepted. Inventory remains PM-C04-02, key lifecycle PM-C07-05, vulnerability remediation PM-C08 and targeted review cadence PM-C02-03. | PM-V02-07: A synthetic component past its vendor support date and a deprecated cryptographic suite, each without an approved migration plan, are flagged and block affected acceptance; a malware protection exclusion whose recorded threat basis is contradicted by a new synthetic advisory, or whose review has expired, is reopened and cannot pass; a currently reviewed item with an approved plan passes. | Technology and cryptographic review record, support and deprecation sources, migration plans, reevaluated exclusion decisions and gate results |

### Risk, supplier and competence reconciliation crosswalk

These rows supplement the earlier PM-C02 crosswalk rows; earlier links are retained.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C02-03 | PM-VPCI-8-6-3, PM-VPCI-11-3-1-1 |
| PM-C02-04 | PM-VSOC-CC6-4, PM-VSOC-P6-4, PM-VSOC-P6-5 |
| PM-C02-05 | PM-VSOC-P6-4, PM-VISO-8-1 |
| PM-C02-07 | PM-VPCI-5-2-3, PM-VPCI-12-3-3, PM-VPCI-12-3-4, PM-VPCI-A3-3-2 |

### Risk, supplier and competence pair dispositions

Each row records the disposition of one previously uncovered PM-C02 parent pair. A pair is recorded as a new subcontrol disposition when any of its links is to PM-C02-07. Conditional and historical source conditions in PM-40, PM-41 and PM-42 are unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VPCI-5-2-3 | New subcontrol | PM-C02-07 | Exclusion from malware protection reopened when its threat basis changes or review expires; review frequency remains 5.2.3.1 under PM-C02-03 |
| PM-VPCI-5-4-1 | Unresolved | — | Technical anti-phishing detection is PM-C08-03; row excludes training, and no PM-C02 test exercises it |
| PM-VPCI-6-3-1 | Unresolved | — | Vulnerability risk ranking is PM-C08-02 and PM-C08-04; PM-C02-02 tests risk register ranking, not advisory triage |
| PM-VPCI-6-3-3 | Unresolved | — | Patch deadline enforcement is PM-C08-04 and PM-C09-06; no PM-C02 assertion |
| PM-VPCI-8-6-3 | Linked | PM-C02-03 | Rotation frequency taken from a targeted analysis; stale or absent analysis rejected; rotation mechanics remain PM-C07; workload password condition retained |
| PM-VPCI-9-1-2 | Unresolved | — | Physical security role assignment is PM-C01-04 and PM-C14; no PM-C02 assertion |
| PM-VPCI-10-4-2 | Unresolved | — | Log review execution is PM-C10-06; its targeted analysis cadence is 10.4.2.1, already linked to PM-C02-03 |
| PM-VPCI-11-3-1-1 | Linked | PM-C02-03 | Remediation interval taken from a targeted analysis; stale analysis or interval beyond limit rejected; escalation and retest remain PM-C08 |
| PM-VPCI-11-3-2 | Unresolved | — | External approved-vendor scan conduct is PM-C08-05; PM-C02-04 does not test scanning vendor qualification |
| PM-VPCI-11-4-1 | Unresolved | — | Penetration test methodology is PM-C11; no PM-C02 assertion |
| PM-VPCI-11-4-7 | Unresolved | — | Multi-tenant service-provider condition not enabled; no PM-C02 test of customer testing support |
| PM-VPCI-12-1-1 | Unresolved | — | Policy distribution and acknowledgement are PM-C01-05; no PM-C02 assertion |
| PM-VPCI-12-1-2 | Unresolved | — | Policy review is PM-C01-05; no PM-C02 assertion |
| PM-VPCI-12-1-3 | Unresolved | — | Role responsibility acknowledgement is PM-C01-04; PM-C02-06 tests training prerequisites, not responsibility acknowledgement |
| PM-VPCI-12-1-4 | Unresolved | — | Executive accountability is PM-C01-04; no PM-C02 assertion |
| PM-VPCI-12-3-3 | New subcontrol | PM-C02-07 | Dated cryptographic suite review with deprecation monitoring and migration plan; inventory and rotation remain PM-C07-05 |
| PM-VPCI-12-3-4 | New subcontrol | PM-C02-07 | Vendor support review and replacement plan for unsupported technology; component inventory remains PM-C04-02 and scanner coverage PM-C08-02 |
| PM-VPCI-12-4-1 | Unresolved | — | Service-provider executive responsibility is PM-C01-05 and PM-C10-08; condition not enabled |
| PM-VPCI-12-4-2 | Unresolved | — | Independent quarterly operational checks are PM-C01-06 and PM-C10-03; service-provider condition retained |
| PM-VPCI-12-4-2-1 | Unresolved | — | Review findings and sign-off are PM-C01-06 and PM-C10-03; service-provider condition retained |
| PM-VPCI-12-7-1 | Unresolved | — | PM-C02-06 test exercises training prerequisites, not screening completion; grant enforcement is PM-C05-08 (see open question) |
| PM-VPCI-12-9-1 | Unresolved | — | Responsibility acknowledgement to the project's own customers; PM-C02-04 allocates responsibility with suppliers, not customers |
| PM-VPCI-12-9-2 | Unresolved | — | Customer evidence requests are PM-C01-03; PM-C02-04 does not test outbound disclosure of responsibility |
| PM-VPCI-A2-1-1 | Unresolved | — | Legacy POI condition not enabled; endpoint protocol policy is PM-C07-02 |
| PM-VPCI-A3-1-1 | Unresolved | — | Executive accountability and charter are PM-C01-05; designated-entity condition retained |
| PM-VPCI-A3-1-2 | Unresolved | — | Compliance calendar and strategic change workflow are traced under PM-C11-02; PM-C02-02 does not test the strategic decision trace |
| PM-VPCI-A3-2-3 | Unresolved | — | Organizational change review is PM-C01-02; no PM-C02 test |
| PM-VPCI-A3-3-2 | New subcontrol | PM-C02-07 | Annual technology suitability review with tracked replacement; designated-entity condition retained |
| PM-VSOC-CC1-1 | Unresolved | — | Conduct acknowledgement and concern handling; PM-C02-06 tests training prerequisites only |
| PM-VSOC-CC1-5 | Unresolved | — | Accountability and pressure-to-bypass denial are PM-C01-04 and PM-C10-08; no PM-C02 assertion |
| PM-VSOC-CC2-3 | Unresolved | — | External communication of commitments is PM-C12-04; PM-C02-04 does not test customer-facing exchanges |
| PM-VSOC-CC3-1 | Unresolved | — | Objectives and risk tolerance are PM-C01-03 and PM-C17-04; PM-C02-02 test does not trace objectives |
| PM-VSOC-CC6-4 | Linked | PM-C02-04 | Missing hosting-provider physical responsibility allocation rejected; local custody remains PM-C14-02 (see open question) |
| PM-VSOC-CC9-1 | Unresolved | — | Disruption scenario and fallback are PM-C13-04 and PM-C17-04; PM-C02-02 tests ranking consistency, not continuity treatment |
| PM-VSOC-A1-2 | Unresolved | — | Environmental and backup dependencies are PM-C13 and PM-C14; no PM-C02 test |
| PM-VSOC-P3-1 | Unresolved | — | Collection minimization and source reliability are PM-C06-02 and PM-C16-02; no PM-C02 test |
| PM-VSOC-P6-1 | Unresolved | — | Per-disclosure purpose and consent gate is PM-C16-03; PM-C02-04 qualifies suppliers but does not test individual disclosures |
| PM-VSOC-P6-4 | Linked | PM-C02-04, PM-C02-05 | Third-party privacy terms and subprocessors qualified before use; expired evidence reopens qualification |
| PM-VSOC-P6-5 | Linked | PM-C02-04 | Supplier incident notification obligation required at qualification; receipt and routing remain PM-C16-05 and PM-C12 |
| PM-VISO-4-1 | Unresolved | — | Context register is PM-C01-02; no PM-C02 test |
| PM-VISO-4-2 | Unresolved | — | Interested-party requirements are PM-C01-03 and PM-C16-02; no PM-C02 test |
| PM-VISO-4-4 | Unresolved | — | Process interface mapping; no PM-C02 assertion |
| PM-VISO-5-1 | Unresolved | — | Leadership and resource decisions are PM-C01-05; no PM-C02 assertion |
| PM-VISO-5-2 | Unresolved | — | Policy approval and communication are PM-C01-05; no PM-C02 assertion |
| PM-VISO-6-2 | Unresolved | — | Objectives register is PM-C17-04 and PM-C10-06; no PM-C02 test |
| PM-VISO-6-3 | Unresolved | — | Planned ISMS change is PM-C09-02; PM-C02-02 does not test change planning |
| PM-VISO-7-1 | Unresolved | — | Resource allocation is PM-C17-04; no PM-C02 test |
| PM-VISO-7-4 | Unresolved | — | Communication planning is PM-C12-04 and PM-C10-08; no PM-C02 assertion |
| PM-VISO-8-1 | Linked | PM-C02-05 | Unexpected change to an externally provided service reopens qualification; internal change control remains PM-C09-02 |
| PM-VISO-9-2-2 | Unresolved | — | Audit programme is PM-C01-06 and PM-C11-02; no PM-C02 test |
| PM-VISO-9-3-1 | Unresolved | — | Management review scheduling is PM-C01-05; no PM-C02 assertion |
| PM-VISO-9-3-2 | Unresolved | — | Risk treatment status is one review input; PM-C02-02 does not test review packet completeness |
| PM-VISO-9-3-3 | Unresolved | — | Management review decisions are PM-C01-05; no PM-C02 assertion |
| PM-VISO-10-2 | Unresolved | — | Corrective action is PM-C01-06 and PM-C11-05; no PM-C02 test |
| PM-VISO-A-5-1 | Unresolved | — | Policy approval and acknowledgement are PM-C01-05; no PM-C02 assertion |
| PM-VISO-A-5-4 | Unresolved | — | Management enforcement is PM-C01-05; no PM-C02 assertion |
| PM-VISO-A-5-5 | Unresolved | — | Authority contacts are PM-C12-04; no PM-C02 test |
| PM-VISO-A-5-6 | Unresolved | — | Advisory source inventory is PM-C08; no PM-C02 test |
| PM-VISO-A-5-7 | Unresolved | — | Advisory relevance analysis is PM-C08-02 and PM-C10-06; PM-C02-07 reopens only recorded technology decisions, not general intelligence analysis |
| PM-VISO-A-5-31 | Unresolved | — | Obligation register is PM-C01-03; no PM-C02 test |
| PM-VISO-A-5-32 | Unresolved | — | Licensing and notices are PM-C09-03; supplier qualification does not test rights |
| PM-VISO-A-6-4 | Unresolved | — | Personnel referral stays with authorized humans and access-risk response is PM-C05-06; PM-C02-06 makes no disciplinary assertion |
| PM-VISO-A-7-5 | Unresolved | — | Site hazard assessment is PM-C14-05; PM-C02-02 does not test site risk |
| PM-VISO-A-7-11 | Unresolved | — | Utility dependency is PM-C14-05 and PM-C17-05; no PM-C02 test |
| PM-VISO-A-8-25 | Unresolved | — | Secure delivery lifecycle is PM-C09-02; PM-C02-02 does not test change-level threat assessment |
| PM-VISO-A-8-26 | Unresolved | — | No PM-C02 test of security requirement derivation; existing open question on PM-C09-02 remains |
| PM-VISO-A-8-27 | Unresolved | — | Architecture and failure semantics are PM-C01, PM-C03 and PM-C15-04; no PM-C02 test |

Open questions for independent review: (1) PM-C02-06 is already linked to ISO A.6.1 screening and PM-C05-08 states that eligibility decisions remain with PM-C02-06, yet the PM-V02-06 test exercises only training prerequisites; decide whether to extend that test or revise those references before linking PCI 12.7.1. (2) SOC 2 CC6.4 is linked to PM-C02-04 for hosting-provider responsibility allocation while ISO A.7.5 and A.7.11 remain unresolved as site and utility risk; confirm this distinction. (3) Many unresolved pairs carry a PM-C02-01 parent reference on rows whose assertions are policy, leadership or accountability; decide whether those parent references are erroneous rather than design gaps. Any parent correction requires a recorded matrix change with history.

## Assurance and testing family semantic reconciliation

2026-12-22, proposed and unreviewed. Reconciled each of the 55 PM-C11 parent pairs that lacked a narrower link at baseline `f5b3e19` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C11 subcontrol. One narrower design addresses a gap that no existing PM-C11 subcontrol tests: a versioned testing procedure and assessment calendar whose expected occurrences, scope population and tester independence are reconciled against actual dated results. Existing PM-C11 tests cover planning, reviewer conflicts, execution fidelity and retest, but none detects a missed, overdue or partially scoped periodic assessment. Many uncovered PM-C11 pairs are governance, competence, recovery, privacy and identity rows whose assertions match other families; these remain unresolved rather than linked to an ill-fitting test. A link records draft engineering traceability only; it does not activate a conditional or historical requirement, decide applicability or claim normative equivalence. All tests are unexecuted. Existing rows, identifiers and earlier crosswalk rows are unchanged.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C11-06 — Assessment programme schedule and population | Independent assurance / security | At testing procedure or scope change, each scheduled or change-triggered assessment due date and planned assurance review | Version testing procedures and an assessment calendar for each applicable recurring and event-triggered security assessment, such as internal and external vulnerability scans, penetration and segmentation tests, wireless discovery and recurring control-completion reviews. For each, record the source-defined or approved interval, triggering event, required scope population including assets, boundaries and each segmentation method, current procedure revision and the assigned tester whose qualification and independence are recorded under PM-C11-03. Reconcile actual dated results against expected occurrences and scope. A missed, overdue or partially scoped occurrence, a result produced under a superseded procedure revision, or a result from a tester without recorded qualification or independence does not count as performed; it remains open and escalates to the accountable owner. Late completion is recorded separately and does not replace the missed occurrence. Conditional source conditions remain unchanged until applicability is decided, and a schedule never authorizes live testing without separate authorization. Flexible intervals remain PM-C02-03, change significance PM-C09-06, segmentation route testing PM-C03-05 and scan conduct PM-C08-05. | PM-V11-06: A synthetic calendar containing an overdue six-month segmentation test, a segmentation method absent from executed scope, a quarterly scan executed under a superseded procedure revision, a result from a tester without recorded independence and a missing quarterly recurring control review flags each occurrence as not performed and escalates it; a complete, on-time population under the current procedure by a qualified independent tester passes; late completion is recorded without replacing the missed occurrence. | Testing procedure revision, assessment calendar, expected and actual occurrence population, scope coverage, tester assignment and escalation records |

### Assurance and testing reconciliation crosswalk

These rows supplement the earlier PM-C11 crosswalk rows; earlier links are retained.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C11-02 | PM-VPCI-6-2-1, PM-VPCI-6-2-4, PM-VPCI-6-5-2, PM-VPCI-A3-2-2-1, PM-VSOC-CC5-1, PM-VISO-A-8-25 |
| PM-C11-03 | PM-VPCI-11-1-2, PM-VPCI-11-3-1-3, PM-VISO-A-5-3 |
| PM-C11-04 | PM-VPCI-6-5-1, PM-VSOC-CC8-1, PM-VISO-8-3, PM-VISO-A-8-28 |
| PM-C11-05 | PM-VPCI-11-3-1-1, PM-VPCI-11-3-1-3, PM-VPCI-11-3-2, PM-VPCI-11-3-2-1, PM-VPCI-A1-1-4, PM-VPCI-A3-2-4, PM-VSOC-CC7-1, PM-VISO-A-5-27, PM-VISO-A-8-8 |
| PM-C11-06 | PM-VPCI-11-1-1, PM-VPCI-11-2-1, PM-VPCI-11-3-1, PM-VPCI-11-3-2, PM-VPCI-11-4-5, PM-VPCI-11-4-6, PM-VPCI-A1-1-4, PM-VPCI-A3-2-4, PM-VPCI-A3-3-3, PM-VSOC-CC5-3 |

### Assurance and testing pair dispositions

Each row records the disposition of one previously uncovered PM-C11 parent pair. A pair is recorded as a new subcontrol disposition when any of its links is to PM-C11-06. Conditional and historical source conditions in PM-40, PM-41 and PM-42 are unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VPCI-6-2-1 | Linked | PM-C11-02 | Threat review to test derivation portion: an identified threat without a negative case leaves qualification incomplete; lifecycle trace remains PM-C09-02 |
| PM-VPCI-6-2-3 | Unresolved | — | Review gate is PM-C09-02; no PM-C11 test exercises review detection of a seeded defect, and revision binding alone is too narrow (see open question) |
| PM-VPCI-6-2-4 | Linked | PM-C11-02 | Missing negative fixture for an applicable attack category leaves qualification incomplete; typed input contracts and release validation remain PM-C15-02 and PM-C15-06 |
| PM-VPCI-6-4-3 | Unresolved | — | Payment-page script condition not enabled; no PM-C11 test of script inventory or integrity |
| PM-VPCI-6-5-1 | Linked | PM-C11-04 | Security test evidence bound to the exact tested artifact; a changed deployed artifact invalidates it; approval and recovery remain PM-C09 and PM-C15 |
| PM-VPCI-6-5-2 | Linked | PM-C11-02 | Significant change triggers mapping of applicable controls to scoped validation; missing boundary leaves qualification incomplete; diagrams remain PM-C01-02 |
| PM-VPCI-11-1-1 | New subcontrol | PM-C11-06 | Testing procedure revision bound to sampled executions; superseded revision does not count as performed; communication record is part of PM-C11-06 evidence |
| PM-VPCI-11-1-2 | Linked | PM-C11-03 | Testing and review role assignment with recorded competence and independence; conflicted reviewer cannot close; accountable owner assignment remains PM-C01-04 (see open question) |
| PM-VPCI-11-2-1 | New subcontrol | PM-C11-06 | Quarterly wireless discovery occurrence and managed-boundary scope reconciled; detection alerting remains PM-C03-02; physical-network condition retained |
| PM-VPCI-11-2-2 | Unresolved | — | Authorized access point inventory is PM-C04-02; no PM-C11 test |
| PM-VPCI-11-3-1 | New subcontrol | PM-C11-06 | Rolling three-month interval, full asset scope and qualified independent personnel reconciled per occurrence; scan conduct and rescans remain PM-C08-05 |
| PM-VPCI-11-3-1-1 | Linked | PM-C11-05 | Retest portion: failed retest prevents closure; risk-derived deadlines remain PM-C02-03 and PM-C08-04 |
| PM-VPCI-11-3-1-2 | Unresolved | — | Effective credentialed coverage is tested by PM-C08-05; the generic skipped-case distinction in PM-C11-04 would duplicate it |
| PM-VPCI-11-3-1-3 | Linked | PM-C11-03, PM-C11-05 | Tester independence and high or critical closure only after passing rescan; change trigger remains PM-C09-06 |
| PM-VPCI-11-3-2 | New subcontrol | PM-C11-05, PM-C11-06 | Quarterly external scan cadence and scope reconciled; corrective rescan before closure; approved scanning vendor qualification remains PM-C08-05 |
| PM-VPCI-11-3-2-1 | Linked | PM-C11-05 | Findings at the source threshold close only after passing retest; change trigger remains PM-C09-06 |
| PM-VPCI-11-4-5 | New subcontrol | PM-C11-06 | Annual and change-triggered coverage of each segmentation method by an independent tester; route testing remains PM-C03-05; segmentation condition retained |
| PM-VPCI-11-4-6 | New subcontrol | PM-C11-06 | Six-month and change-triggered segmentation occurrences with tester independence; service-provider condition retained |
| PM-VPCI-11-4-7 | Unresolved | — | Multi-tenant service-provider condition not enabled; no PM-C11 test of customer testing support |
| PM-VPCI-A1-1-4 | New subcontrol | PM-C11-05, PM-C11-06 | Six-month independent tenant separation test with boundary coverage; remediation closes only after retest; multi-tenant condition retained |
| PM-VPCI-A2-1-3 | Unresolved | — | POI condition not enabled; secure protocol path is PM-C07-02; no PM-C11 test |
| PM-VPCI-A3-1-3 | Unresolved | — | Role matrix and accountable approvers are PM-C01-04; PM-C11-03 tests reviewer conflicts, not the compliance role matrix |
| PM-VPCI-A3-2-2-1 | Linked | PM-C11-02 | Change completion maps affected resources to required control checks; missing boundary leaves qualification incomplete; retest gate remains PM-C09-06; designated-entity condition retained |
| PM-VPCI-A3-2-4 | New subcontrol | PM-C11-05, PM-C11-06 | Six-month and post-modification boundary tests with coverage and retest; route testing remains PM-C03-05; designated-entity condition retained |
| PM-VPCI-A3-2-5 | Unresolved | — | Discovery marker coverage is PM-C06-02 and detector qualification is 3.2.5.1 under PM-C11-04; no PM-C11 test of discovery scope |
| PM-VPCI-A3-3-3 | New subcontrol | PM-C11-06 | Quarterly recurring control-completion review population and sign-off reconciled; missing review stays open; designated-entity condition retained |
| PM-VSOC-CC1-4 | Unresolved | — | Role competence and coverage gaps are PM-C02-06; PM-C11-03 qualifies reviewers, but the row test exercises training and reassignment |
| PM-VSOC-CC5-1 | Linked | PM-C11-02 | Selected risk without a planned negative verification leaves qualification incomplete; control selection remains PM-C02-02 and role segregation PM-C05-05 |
| PM-VSOC-CC5-3 | New subcontrol | PM-C11-06 | Stale testing procedure and missed assessment detected; development procedures remain PM-C09-07 and evidence procedures PM-C10-08 |
| PM-VSOC-CC7-1 | Linked | PM-C11-05 | Retest portion: drift and advisory findings close only after passing retest; detection remains PM-C04-04 and PM-C08-02 |
| PM-VSOC-CC7-5 | Unresolved | — | Recovery measurement and corrective actions are PM-C12-05 and PM-C13-05; no PM-C11 recovery assertion |
| PM-VSOC-CC8-1 | Linked | PM-C11-04 | Change test evidence bound to the exact artifact; changed artifact invalidates it; approval and rollback remain PM-C09 and PM-C15 |
| PM-VSOC-A1-3 | Unresolved | — | Restore exercise and deficiency retest are PM-C13-03 and PM-C13-05; generic PM-C11-05 retest adds no recovery assertion |
| PM-VSOC-PI1-4 | Unresolved | — | Output validation and delivery are PM-C15-04 and PM-C15-05; no PM-C11 test |
| PM-VSOC-P7-1 | Unresolved | — | Data quality and correction are PM-C06-03 and PM-C16-04; no PM-C11 test |
| PM-VSOC-P8-1 | Unresolved | — | Complaint handling is PM-C16-05; row test exercises no retest |
| PM-VISO-4-4 | Unresolved | — | Process interface mapping; no PM-C11 assertion |
| PM-VISO-5-1 | Unresolved | — | Leadership and resource decisions are PM-C01-05; no PM-C11 assertion |
| PM-VISO-6-1-1 | Unresolved | — | Risk and opportunity planning is PM-C01 and PM-C02-02; no PM-C11 test |
| PM-VISO-6-1-3 | Unresolved | — | Statement of applicability and treatment approval are PM-C01-03 and PM-C02-02; PM-C11-02 does not test Annex A comparison |
| PM-VISO-7-2 | Unresolved | — | Role competence is PM-C02-06; PM-C11-03 test covers reviewer conflicts, not competence gaps |
| PM-VISO-8-1 | Unresolved | — | Operational change and supplier action are PM-C09-02 and PM-C02-05; no PM-C11 test |
| PM-VISO-8-3 | Linked | PM-C11-04 | Treatment verification recorded as executed pass, fail or not run; design publication alone is not a passing result; residual-risk disposition remains PM-C02-02 |
| PM-VISO-9-1 | Unresolved | — | Performance measures are PM-C17-04 and PM-C10-06; PM-C11-06 covers assessment occurrences, not ISMS measurement |
| PM-VISO-9-3-2 | Unresolved | — | Management review inputs are PM-C01-05; no PM-C11 test of review packet completeness |
| PM-VISO-10-1 | Unresolved | — | Improvement backlog and outcome review are PM-C01-05; PM-C11-05 tests finding closure, not improvement assessment |
| PM-VISO-A-5-3 | Linked | PM-C11-03 | Conflicted reviewer cannot accept or close own work; change self-approval remains PM-C09-02 and escalation PM-C01-04 |
| PM-VISO-A-5-18 | Unresolved | — | Entitlement review is PM-C05-06; no PM-C11 test |
| PM-VISO-A-5-27 | Linked | PM-C11-05 | Corrective work from incident lessons closes only after passing retest; lesson capture remains PM-C12-05 |
| PM-VISO-A-5-30 | Unresolved | — | Recovery objectives and restore measurement are PM-C13; no PM-C11 test |
| PM-VISO-A-8-2 | Unresolved | — | Elevation and emergency access are PM-C05-05; no PM-C11 test |
| PM-VISO-A-8-8 | Linked | PM-C11-05 | Correction closes only after passing retest; ownership, deadlines and gate remain PM-C08 and PM-C09-06 |
| PM-VISO-A-8-25 | Linked | PM-C11-02 | Threat assessment to required test derivation; missing negative case leaves qualification incomplete; delivery gate remains PM-C09-02 |
| PM-VISO-A-8-28 | Linked | PM-C11-04 | Seeded vulnerable fixture must record a failure distinct from a skipped case; scanner detection remains PM-C08-02 and review PM-C09-02 |
| PM-VISO-A-8-32 | Unresolved | — | Row test exercises approval, rule revision, rollback and emergency reconciliation under PM-C09; no test evidence binding exercised |

Open questions for independent review: (1) Confirm the PM-C11-06 boundary against PM-C02-03 cadence derivation, PM-C09-06 change triggers, PM-C10-06 log review schedules, PM-C03-05 segmentation route testing and PM-C08-05 scan conduct. (2) PM-V11-03 tests only that a conflicted reviewer cannot close a finding; decide whether to extend it to assignment-time qualification before relying on the PCI 11.1.2 link. (3) No subcontrol tests that manual code review detects a seeded defect (PCI 6.2.3); decide whether PM-C09-02 or PM-C11 should own that assertion. (4) Generic retest links to PM-C11-05 (PCI 11.3.1.1, SOC 2 CC7.1, ISO A.5.27 and A.8.8) are limited to security finding closure, while recovery deficiency retest (SOC 2 A1.3) is left with PM-C13; confirm this distinction. (5) Several unresolved pairs carry a PM-C11-01 parent reference on governance, privacy, identity and recovery rows; decide whether those parent references are erroneous rather than design gaps. Any parent correction requires a recorded matrix change with history.

## Privacy and personal data family semantic reconciliation

2026-12-22, proposed and unreviewed. Reconciled each of the 22 PM-C16 parent pairs that lacked a narrower link at baseline `bebe13f` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C16 subcontrol. One narrower design addresses a gap that no existing PM-C16 subcontrol tests: personal data captured by security and facility records, such as visitor records and entrance or intrusion monitoring, needs a purpose-bound field allowlist, a declared monitoring scope and a retention decision that reconciles any source-required minimum with any legal restriction. PM-C16-02 records purpose, but its test exercises out-of-purpose use, not field minimization or a retention conflict; PM-C10-05 redacts and retains evidence but does not decide privacy limits on these records. Most uncovered PM-C16 pairs are risk, communication, supplier, personnel, classification, masking and anti-phishing rows whose assertions match other families; these remain unresolved rather than linked to an ill-fitting test. A link records draft engineering traceability only; it does not activate a conditional requirement, decide applicability or lawful basis, or claim normative equivalence. All tests are unexecuted. Existing rows, identifiers and earlier crosswalk rows are unchanged.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C16-06 — Personal data in security and facility records | Privacy / facility owner | Before introducing or changing a security or facility record type that captures personal data, at retention expiry and on jurisdiction or monitoring-scope change | For each security or facility record type that captures personal data, such as visitor records, entrance and intrusion monitoring and physical access events, record the security purpose, the field allowlist needed for that purpose, the monitored area or population, authorized readers, any source-required minimum retention and any legal maximum or restriction from the applicable PM-C16-02 record. Reject or strip fields outside the allowlist at capture; deny monitoring outside the declared area and reuse for an unrelated purpose, such as personnel performance or household monitoring. A conflict between a source-required minimum retention and a legal restriction, or an unknown jurisdiction, escalates to the privacy owner for an authorized decision and is never resolved silently by deletion or extended retention. Facility monitoring and provider evidence remain PM-C14-02, evidence redaction and access PM-C10-05, and general retention enforcement PM-C06-04. | PM-V16-06: A synthetic visitor record carrying an extraneous identity document number is rejected or stripped at capture; a monitoring fixture whose coverage extends beyond the declared area is flagged; an unauthorized reader and reuse for an unrelated purpose are denied; a record type whose legal restriction is shorter than the source-required minimum escalates for decision without automatic deletion or extension; a compliant record passes and is disposed of on the approved date. | Record type register, field allowlist, monitoring scope, retention decision and escalation, access and disposal records |

### Privacy and personal data reconciliation crosswalk

These rows supplement the earlier PM-C16 crosswalk rows; earlier links are retained.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C16-03 | PM-VISO-A-5-20, PM-VISO-A-8-12 |
| PM-C16-05 | PM-VSOC-CC2-3, PM-VSOC-CC7-3 |
| PM-C16-06 | PM-VPCI-9-2-1-1, PM-VPCI-9-3-4, PM-VISO-A-7-4 |

### Privacy and personal data pair dispositions

Each row records the disposition of one previously uncovered PM-C16 parent pair. A pair is recorded as a new subcontrol disposition when any of its links is to PM-C16-06. Conditional and historical source conditions in PM-40, PM-41 and PM-42 are unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VPCI-5-4-1 | Unresolved | — | Technical anti-phishing detection is PM-C08-03; the row excludes training and no PM-C16 test exercises it |
| PM-VPCI-9-2-1-1 | New subcontrol | PM-C16-06 | Entrance monitoring scope, purpose limit and retention subject to law; facility controls and provider evidence remain PM-C14-02; sensitive-area condition retained |
| PM-VPCI-9-3-4 | New subcontrol | PM-C16-06 | Visitor record field minimization, restricted readers and retention subject to law; event fields remain PM-C10-02 |
| PM-VPCI-9-4-4 | Unresolved | — | Offsite media authorization bound to recipient is PM-C14-04 and PM-C10-02; PM-V16-03 tests network and provider transfers, not physical media custody (see open question) |
| PM-VPCI-11-4-7 | Unresolved | — | Multi-tenant service-provider condition not enabled; no PM-C16 test of customer testing support |
| PM-VSOC-CC2-3 | Linked | PM-C16-05 | Inbound concern intake through a confidential channel stays open until documented disposition; communication of commitments and incident disclosures remains PM-C12-04 |
| PM-VSOC-CC3-2 | Unresolved | — | Risk assessment process is PM-C02-02; no PM-C16 test |
| PM-VSOC-CC7-3 | Linked | PM-C16-05 | Privacy impact portion of triage: synthetic disclosure triggers scoped assessment; general triage and escalation remain PM-C12-02 |
| PM-VSOC-CC7-4 | Unresolved | — | Containment and notification decision are PM-C12-03 and PM-C12-04; PM-V16-05 does not exercise a notice-duty decision (see open question) |
| PM-VSOC-P4-2 | Unresolved | — | Purpose-based retention, expiry and holds are PM-C06-04; no PM-C16 test derives a retention period from purpose |
| PM-VISO-6-1-2 | Unresolved | — | Risk assessment process is PM-C02-02; no PM-C16 test |
| PM-VISO-7-4 | Unresolved | — | Communication planning is PM-C12-04 and PM-C10-08; no PM-C16 assertion |
| PM-VISO-A-5-5 | Unresolved | — | Authority contact register is PM-C12-04; no PM-C16 test of regulator contacts |
| PM-VISO-A-5-12 | Unresolved | — | Classification and derivative inheritance are PM-C06-02 and PM-C06-03; no PM-C16 test |
| PM-VISO-A-5-20 | Linked | PM-C16-03 | Privacy and transfer terms portion: provider without qualified terms is blocked before transfer; general agreement coverage remains PM-C02-04 |
| PM-VISO-A-5-31 | Unresolved | — | Obligation register is PM-C01-03; PM-V16-02 tests out-of-purpose use, not obligation traceability (see open question) |
| PM-VISO-A-6-2 | Unresolved | — | Engagement acknowledgment before protected access is PM-C05-08; no PM-C16 assertion |
| PM-VISO-A-6-4 | Unresolved | — | Personnel referral stays with authorized humans and access-risk response is PM-C05-06; PM-V16-05 tests privacy complaints, not violation handling |
| PM-VISO-A-7-4 | New subcontrol | PM-C16-06 | Intrusion monitoring limited to declared area and necessary personal data; detection and provider monitoring remain PM-C14-02 |
| PM-VISO-A-8-11 | Unresolved | — | Masking and unmasking authorization are PM-C06-03; no PM-C16 test of re-identification risk (see open question) |
| PM-VISO-A-8-12 | Linked | PM-C16-03 | Purpose-bound destination enforcement at the broker; content inspection remains PM-C06-03 and network egress PM-C03-03 |
| PM-VISO-A-8-33 | Unresolved | — | Fixture marker detection and disposal are PM-C06-02 and PM-C11-04; PM-V16-02 does not exercise authorization of exceptional real test data (see open question) |

Open questions for independent review: (1) PM-V16-05 does not exercise a notification-duty decision; decide whether to extend it before linking SOC 2 CC7.4, or leave privacy notification wholly under PM-C12-04. (2) PM-V16-02 tests out-of-purpose use but not obligation traceability or authorization of exceptional real test data; decide whether to extend it before linking ISO A.5.31 and A.8.33, or keep those with PM-C01-03 and PM-C06-02. (3) No subcontrol tests re-identification risk of masked or pseudonymized outputs (ISO A.8.11); decide whether PM-C06-03 or PM-C16 should own that assertion. (4) Confirm the PM-C16-06 boundary against PM-C14-02, PM-C10-05 and PM-C06-04, and decide whether offsite media containing personal data (PCI 9.4.4) should also require a PM-C16-03 transfer assessment with a media-specific test. (5) Several unresolved pairs carry a PM-C16-01 parent reference on rows whose assertions and tests contain no privacy element (PCI 5.4.1 and 11.4.7, SOC 2 CC3.2, ISO 6.1.2); decide whether those parent references are erroneous rather than design gaps. Any parent correction requires a recorded matrix change with history.

## Scope, governance and accountability family semantic reconciliation

2026-12-22, proposed and unreviewed. Reconciled each of the 34 PM-C01 parent pairs that lacked a narrower link at baseline `7913308` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C01 subcontrol. One narrower design addresses a gap that no existing PM-C01 subcontrol tests: security objectives, planning actions, resource needs and planned management system changes need an owner, measure, due date and outcome evaluation that can be reconciled. PM-C01-05 records objectives, resource decisions and corrective actions, but its test exercises an expired policy, missing management input and open corrective action, not an unmeasured objective, an unresourced action or a planned change closed without verification. PM-C17-04 measures technical capacity, not human or financial resources for management system duties. Most uncovered PM-C01 pairs are cryptography, anti-malware, secure development, change, supplier, privacy, competence, incident, procedure and architecture rows whose assertions match other families; these remain unresolved rather than linked to an ill-fitting test. A link records draft engineering traceability only; it does not activate a conditional requirement, decide applicability or claim normative equivalence. All tests are unexecuted. Existing rows, identifiers and earlier crosswalk rows are unchanged.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C01-07 — Security objectives, planning actions and resources | Owner / governance | At objective, plan or management system change, each planning item due date and planned management review | For each planning item, namely a security objective, an action arising from context, risk or opportunity planning, and a planned change to management system policy, scope or processes, record the source context or risk reference, a measure where practicable, accountable owner, required human, technical and financial resources, due date, affected documents and evaluation method. Reconcile resource needs against assigned capacity and applicable obligations; an unassigned or unavailable resource escalates to the accountable owner and is never assumed, including staffing or paid services. At the due date, evaluate the outcome; an unmet objective or ineffective action requires a recorded corrective decision. A planned change cannot be marked complete until its impact review, affected document revisions and verification are recorded. Risk treatment remains PM-C02-02, management review PM-C01-05, scope reopening PM-C01-02, performance measures PM-C10-06 and technical capacity PM-C17-04. | PM-V01-07: A synthetic objective without measure or owner is flagged; a context item without a traceable decision or action is flagged; an action whose required resource has no assigned capacity escalates without assumed staffing; an objective unmet at its due date without a corrective decision stays open; a scope change marked complete without impact review, updated documents or verification is rejected; a complete, evaluated plan passes. | Planning register, objective measures, resource reconciliation and escalation, outcome evaluation, change plan and verification records |

### Scope, governance and accountability reconciliation crosswalk

These rows supplement the earlier PM-C01 crosswalk rows; earlier links are retained.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C01-02 | PM-VPCI-1-2-3, PM-VPCI-6-5-2, PM-VPCI-A3-2-2 |
| PM-C01-04 | PM-VSOC-CC5-1, PM-VISO-A-5-3 |
| PM-C01-05 | PM-VPCI-12-2-1 |
| PM-C01-06 | PM-VISO-A-5-36 |
| PM-C01-07 | PM-VISO-6-1-1, PM-VISO-6-2, PM-VISO-6-3, PM-VISO-7-1 |

### Scope, governance and accountability pair dispositions

Each row records the disposition of one previously uncovered PM-C01 parent pair. A pair is recorded as a new subcontrol disposition when any of its links is to PM-C01-07. Conditional and historical source conditions in PM-40, PM-41 and PM-42 are unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VPCI-1-2-3 | Linked | PM-C01-02 | Scope boundary portion: flows, external dependencies and unknown influence cannot establish exclusion; comparison with actual routes remains PM-C03 |
| PM-VPCI-3-6-1-1 | Unresolved | — | Cryptographic inventory and environment key separation are PM-C07; no PM-C01 test; service-provider condition retained |
| PM-VPCI-3-7-8 | Unresolved | — | Acknowledgement-gated custodial grant is PM-C05-08; PM-V01-04 does not exercise duty acknowledgement (see open question) |
| PM-VPCI-5-2-1 | Unresolved | — | Protection coverage reconciliation is PM-C04 and PM-C08; no PM-C01 test of the 5.2.3 evaluation |
| PM-VPCI-6-2-1 | Unresolved | — | Lifecycle trace and threat review are PM-C09, PM-C11-02 and PM-C15-06; no PM-C01 test |
| PM-VPCI-6-5-2 | Linked | PM-C01-02 | Significant change reopens scope and affected determinations before acceptance; control checks and scoped validation remain PM-C11-02 |
| PM-VPCI-9-5-1 | Unresolved | — | Card-present POI condition not enabled; no PM-C01 test beyond the general applicability decision |
| PM-VPCI-12-2-1 | Linked | PM-C01-05 | Acceptable use policy approval and revision portion; approved technology inventory and denial of unauthorized additions remain PM-C04 |
| PM-VPCI-A3-1-2 | Unresolved | — | Recurring verification calendar is PM-C11-06; PM-V01-02 and PM-V01-05 do not exercise impact analysis of a strategic decision; designated-entity condition retained |
| PM-VPCI-A3-2-2 | Linked | PM-C01-02 | Scope impact determination for system and network changes; missing assessment does not establish exclusion; network change sign-off remains PM-C03-06; designated-entity condition retained |
| PM-VSOC-CC1-4 | Unresolved | — | Role competence and coverage gaps are PM-C02-06; no PM-C01 test |
| PM-VSOC-CC2-3 | Unresolved | — | External communication is PM-C12-04 and concern intake PM-C16-05; PM-V01-02 and PM-V01-03 do not exercise communication of boundaries or commitments |
| PM-VSOC-CC5-1 | Linked | PM-C01-04 | Documented responsibility allocation and rejection of self-approval for incompatible roles; control derivation remains PM-C02-02 and change roles PM-C09-02 |
| PM-VSOC-CC8-1 | Unresolved | — | Change trace, test binding and rollback are PM-C09, PM-C11-04 and PM-C15; no PM-C01 test |
| PM-VSOC-CC9-2 | Unresolved | — | Supplier assessment and exit are PM-C02-04 and PM-C02-05; no PM-C01 test |
| PM-VSOC-PI1-1 | Unresolved | — | Processing requirements and schemas are PM-C15; no PM-C01 test |
| PM-VSOC-P1-1 | Unresolved | — | Privacy notice versions are PM-C16; no PM-C01 test |
| PM-VSOC-P8-1 | Unresolved | — | Complaint handling is PM-C16-05; PM-V01-06 tests closure of independent review, not complaint population or overdue cases |
| PM-VISO-6-1-1 | New subcontrol | PM-C01-07 | Context items traced to planned actions with owner, resources and outcome evaluation; risk treatment remains PM-C02-02 |
| PM-VISO-6-2 | New subcontrol | PM-C01-07 | Objective measure, owner, due date and corrective decision on an unmet objective; technical capacity measures remain PM-C17-04 |
| PM-VISO-6-3 | New subcontrol | PM-C01-07 | Planned policy or scope change closed only after impact review, document revisions and verification; scope reopening remains PM-C01-02 |
| PM-VISO-7-1 | New subcontrol | PM-C01-07 | Resource needs reconciled against capacity and obligations; gaps escalate without assumed staffing or paid services |
| PM-VISO-7-4 | Unresolved | — | Communication planning is PM-C12-04 and PM-C10-08; PM-V01-05 does not exercise audience, timing or authorized communicator |
| PM-VISO-A-5-3 | Linked | PM-C01-04 | Self-approval rejected and missing accountable owner escalated; change and reviewer conflicts remain PM-C09-02 and PM-C11-03 |
| PM-VISO-A-5-5 | Unresolved | — | Authority contact register is PM-C12-04; no PM-C01 test |
| PM-VISO-A-5-8 | Unresolved | — | Requirement-to-gate trace is PM-C02-02, PM-C09 and PM-C11-02; no PM-C01 test |
| PM-VISO-A-5-20 | Unresolved | — | Agreement coverage is PM-C02-04 and PM-C16-03; no PM-C01 test |
| PM-VISO-A-5-24 | Unresolved | — | Incident roles and exercise are PM-C12 and PM-C10-08; PM-V01-04 does not exercise incident coverage |
| PM-VISO-A-5-36 | Linked | PM-C01-06 | Nonconformity remains open until corrective disposition and passing retest; sampling of policy adherence is not separately tested (see open question) |
| PM-VISO-A-5-37 | Unresolved | — | Versioned operating procedures are PM-C09-07 and PM-C10-08; PM-C01-05 versions policy, not runbooks |
| PM-VISO-A-6-6 | Unresolved | — | Confidentiality terms are PM-C02-04; no PM-C01 test |
| PM-VISO-A-8-25 | Unresolved | — | Delivery lifecycle is PM-C09 and PM-C11-02; no PM-C01 test |
| PM-VISO-A-8-27 | Unresolved | — | No PM-C01 test inspects ADR or threat model, although earlier dispositions refer this row to PM-C01 (see open question) |
| PM-VISO-A-8-32 | Unresolved | — | Change approval, rollback and emergency reconciliation are PM-C09; no PM-C01 test |

Open questions for independent review: (1) PM-C01-04 is linked to PCI 12.1.3 role acknowledgement in the initial crosswalk, but PM-V01-04 does not exercise acknowledgement; decide whether to extend that test or rely on PM-C05-08, before linking PCI 3.7.8. (2) Earlier dispositions refer ISO A.8.27 secure architecture to PM-C01, yet no PM-C01 subcontrol tests ADR or threat model inspection; decide whether a PM-C01 or PM-C15 assertion should own it. (3) The ISO A.5.36 link relies on PM-C01-06 corrective tracking; decide whether policy adherence sampling by managers needs its own fixture, since PM-C01-06 targets independent review. (4) Confirm the PM-C01-07 boundary against PM-C01-05, PM-C02-02, PM-C10-06 and PM-C17-04, and whether ISO 7.4 communication planning should be added to it. (5) Many unresolved pairs carry a PM-C01-01 parent reference on rows whose assertions and tests contain no scope, applicability, accountability or governance element (for example PCI 3.6.1.1 and 5.2.1, SOC 2 PI1.1 and P1.1, ISO A.8.25 and A.8.32); decide whether those parent references are erroneous rather than design gaps. Any parent correction requires a recorded matrix change with history.

## Backup and recovery family semantic reconciliation

2026-12-22, proposed and unreviewed. Reconciled each of the 27 PM-C13 parent pairs that lacked a narrower link at baseline `ec85b77` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C13 subcontrol. One narrower design addresses a gap that no existing PM-C13 subcontrol tests: individual backup copies need recorded custody, authorized retrieval, a failure domain separate from primary state, periodic storage location review, a key dependency that blocks premature key destruction and a retention end with hold handling. PM-C13-02 states that the independent copy and key custody are protected, but its test exercises only backup completion and manifest validity; PM-C13-03 exercises restore, not access to stored copies or their expiry. Most uncovered PM-C13 pairs are incident plan, responder, alert routing, competence, documentation and equipment rows whose assertions match other families; these remain unresolved rather than linked to an ill-fitting test. A link records draft engineering traceability only; it does not activate a conditional requirement, decide applicability or claim normative equivalence. All tests are unexecuted. Existing rows, identifiers and earlier crosswalk rows are unchanged.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C13-06 — Backup copy custody, retention and storage review | Platform / recovery | At backup copy creation and retrieval, storage location or key change, retention expiry or hold, and planned storage location review | For each backup copy, including offline or removable copies, record storage location and failure domain, custodian, authorized retrievers, encryption key version, retention end and any hold. Keep at least one recoverable copy outside the failure domain of the primary state where approved recovery objectives require it. Authorize and record every retrieval and deny retrieval by an unassigned principal. Review the security of each backup storage location at the approved interval and on location or provider change; an overdue or failed review escalates to the accountable owner, and the location receives no new copies until disposition. Do not retire or destroy a key version while a retained copy depends on it unless an authorized disposition of that copy is recorded. Dispose of an expired copy at its retention end unless an authorized hold applies; a conflict between a hold, data retention and a recovery need escalates for decision and is never resolved automatically. Encryption and key rotation remain PM-C07-04 and PM-C07-05, general media custody PM-C14-04, data retention and deletion PM-C06-04, and interval derivation PM-C02-03. | PM-V13-06: Retrieval of a synthetic backup copy by an unassigned principal is denied and an authorized retrieval is recorded; a copy set with no copy outside the primary failure domain is flagged; an overdue storage location review escalates and blocks new copies to that location; destruction of a key version still referenced by a retained copy is blocked; an expired copy is disposed of while a held copy is retained; a hold that conflicts with a retention end escalates without automatic deletion or extension. | Backup copy register, custody and retrieval records, location review and escalation, key dependency and copy disposition records |

### Backup and recovery reconciliation crosswalk

These rows supplement the earlier PM-C13 crosswalk rows; earlier links are retained.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C13-03 | PM-VPCI-3-2-1, PM-VISO-A-5-23, PM-VISO-A-5-33 |
| PM-C13-04 | PM-VISO-A-7-5, PM-VISO-A-7-11 |
| PM-C13-05 | PM-VPCI-10-7-3, PM-VPCI-A3-3-1-1, PM-VSOC-CC7-4, PM-VISO-A-5-26 |
| PM-C13-06 | PM-VPCI-3-7-5, PM-VPCI-9-4-1-1, PM-VPCI-9-4-1-2, PM-VSOC-P4-2, PM-VISO-A-7-5 |

### Backup and recovery pair dispositions

Each row records the disposition of one previously uncovered PM-C13 parent pair. A pair is recorded as a new subcontrol disposition when any of its links is to PM-C13-06. Conditional and historical source conditions in PM-40, PM-41 and PM-42 are unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VPCI-3-2-1 | Linked | PM-C13-03 | Restore reconciliation portion: an older backup cannot resurrect deleted synthetic restricted data; store inventory and quarterly disposal remain PM-C06-04 and PM-C10-05 |
| PM-VPCI-3-5-1-2 | Unresolved | — | Unreadability of a copied backup without an authorized key is PM-C07-04; PM-V13-02 tests backup completion, not unauthorized decryption (see open question) |
| PM-VPCI-3-7-5 | New subcontrol | PM-C13-06 | Retired decrypt-only key retained only while a retained backup depends on it, then destroyed after copy disposition; rotation and compromise response remain PM-C07-05 |
| PM-VPCI-6-5-1 | Unresolved | — | Secure recovery from a failed production change is PM-C09-05; no PM-C13 test exercises change rollback (see open question) |
| PM-VPCI-9-4-1-1 | New subcontrol | PM-C13-06 | Offline backup copy custody, authorized retrieval and key version; encryption remains PM-C07-04 and media custody PM-C14-04; offline backup media condition retained |
| PM-VPCI-9-4-1-2 | New subcontrol | PM-C13-06 | Dated backup storage location review; overdue review escalates and blocks new copies; offline backup facilities condition retained |
| PM-VPCI-10-7-3 | Linked | PM-C13-05 | Protected operations stay closed until restored security function and resumed monitoring evidence are verified; outage timeline and cause remain PM-C10-07 and PM-C12-05 |
| PM-VPCI-12-10-2 | Unresolved | — | Incident plan review, exercise and revision are PM-C12-05 and PM-C10-03; no PM-C13 test of plan revision |
| PM-VPCI-12-10-3 | Unresolved | — | Response availability and out-of-hours escalation are PM-C12-02 and PM-C10-07; no PM-C13 test |
| PM-VPCI-12-10-4 | Unresolved | — | Responder training is PM-C02-06 and PM-C12-04; no PM-C13 test |
| PM-VPCI-12-10-4-1 | Unresolved | — | Refresher interval analysis is PM-C02-03 and PM-C10-03; no PM-C13 test |
| PM-VPCI-12-10-5 | Unresolved | — | Alert source routing is PM-C10-06 and PM-C12-02; no PM-C13 test |
| PM-VPCI-12-10-6 | Unresolved | — | Plan update from lessons learned is PM-C12-05 and PM-C10-08; PM-V13-05 tests reopening, not procedure revision |
| PM-VPCI-12-10-7 | Unresolved | — | Quarantine, source investigation and removal are PM-C12-03 and PM-C10-05; residual backup copies are recorded by PM-C06-04; no PM-C13 test |
| PM-VPCI-A3-3-1-1 | Linked | PM-C13-05 | Restoration verified before reopening; outage timeline and resumed monitoring remain PM-C10-07 and PM-C12-05; designated-entity condition retained |
| PM-VSOC-CC1-4 | Unresolved | — | Role continuity coverage and reassignment are personnel competence under PM-C02-06; PM-C13 tests address technical recovery, not succession |
| PM-VSOC-CC7-4 | Linked | PM-C13-05 | Recovery coordination portion: restored state with stale authorization cannot reopen after credential revocation; containment and notification decisions remain PM-C12-03 and PM-C12-04 (see open question) |
| PM-VSOC-P4-2 | New subcontrol | PM-C13-06 | Backup copy expiry and hold handling aligned with purpose-based retention; record retention rules remain PM-C06-04; category selection condition retained |
| PM-VISO-7-5-3 | Unresolved | — | Document access, revision and retention are PM-C10-05 and PM-C10-08; the row test exercises unauthorized edits and obsolete revisions, not document recovery |
| PM-VISO-A-5-23 | Linked | PM-C13-03 | Backup portability portion: restore into an approved isolated target with compatibility verification; provider exit and revocation remain PM-C02-04 and PM-C02-05 (see open question) |
| PM-VISO-A-5-24 | Unresolved | — | Incident roles, contacts and coverage exercise are PM-C12 and PM-C10-08; no PM-C13 test |
| PM-VISO-A-5-26 | Linked | PM-C13-05 | Recovery verification portion: reopening requires verified security, identity and evidence integrity; containment and investigation remain PM-C12-03 |
| PM-VISO-A-5-33 | Linked | PM-C13-03 | Record recovery portion: required records restored from protected backup while disposed records are not resurrected; integrity remains PM-C10-04 and disposal PM-C06-04 |
| PM-VISO-A-7-5 | New subcontrol | PM-C13-04, PM-C13-06 | Simulated site loss recovers through qualified fallback, and a copy outside the primary failure domain is required; site risk record and provider responsibility remain PM-C14-05 |
| PM-VISO-A-7-8 | Unresolved | — | Equipment placement and environmental limits are PM-C14-05 and PM-C04; no PM-C13 test |
| PM-VISO-A-7-11 | Linked | PM-C13-04 | Simulated utility or connectivity loss preserves safeguards and authorized recovery; site utility assessment remains PM-C14-05 and resource health PM-C17-05 |
| PM-VISO-A-7-13 | Unresolved | — | Maintenance authorization, custody and post-maintenance verification are PM-C14-05 and PM-C04-04; no PM-C13 test |

Open questions for independent review: (1) Confirm the PM-C13-06 boundary against PM-C07-04 and PM-C07-05 for key retention, PM-C14-04 for media custody and PM-C06-04 for retention and holds, and decide whether backup copy expiry belongs in PM-C13 or PM-C06. (2) PM-V13-03 restores into an approved isolated target but does not require that target to sit outside the source provider; decide whether ISO A.5.23 portability needs a provider-independent restore fixture before the link is relied on. (3) The SOC 2 CC7.4 link to PM-C13-05 is limited to recovery after credential revocation; the row stays disputed for its notification-duty element under PM-C12-04 and PM-C16; confirm that the recovery portion may be relied on separately. (4) PCI 3.5.1.2 and 6.5.1 are left with PM-C07-04 and PM-C09-05; decide whether PM-V13-02 should also test that a copied backup is unreadable without an authorized key, and whether a failed-change recovery belongs in PM-C13. (5) Several unresolved pairs carry a PM-C13-01 parent reference on rows whose assertions and tests contain no backup or recovery element (PCI 12.10.2 to 12.10.7, SOC 2 CC1.4, ISO 7.5.3, A.5.24, A.7.8 and A.7.13); decide whether those parent references are erroneous rather than design gaps. Any parent correction requires a recorded matrix change with history.

## Physical, device and media family semantic reconciliation

2026-12-23, proposed and unreviewed. Reconciled each of the 31 PM-C14 parent pairs that lacked a narrower link at baseline `5914743` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C14 subcontrol. Two narrower designs address gaps that no existing subcontrol in any family tests. First, physical access grants, revocation and visitor handling for project-controlled areas: PM-C14-02 identifies physical access responsibilities and provider evidence, but its test exercises only unknown provider coverage, not a grant, a terminated holder's credential or a visit; PM-C05 subcontrols test logical identities only. Second, device admission based on endpoint posture and time-limited exceptions: PM-C14-03 tests a lost device and unauthorized remote use, PM-C04-03 tests image hardening, and the identity reconciliation recorded that PM-C05-04 does not assert posture-conditioned access; no test denies a device with a disabled safeguard or an expired exception. Physical custody of media remains PM-C14-04, consistent with backup copy enforcement in PM-C13-06, retention and hold policy in PM-C06-04 and key lifecycle in PM-C07. Most uncovered PM-C14 pairs are wireless, conditional point-of-interaction, procedure, console lock, media inventory and control health rows whose assertions match other families or whose conditions are not enabled; these remain unresolved rather than linked to an ill-fitting test. A link records draft engineering traceability only; it does not activate a conditional requirement, decide applicability or claim normative equivalence. All tests are unexecuted. Existing rows, identifiers and earlier crosswalk rows are unchanged.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C14-06 — Physical access authorization and visitor control | Facility / asset owner | Where a project-controlled facility or sensitive area is in scope: at personnel grant, role change or termination, each visit, visitor departure or credential expiry, and planned access review | Apply only to facilities or sensitive areas that the project itself controls; hosted and provider facilities rely on scoped provider evidence under PM-C14-02, and the absence of a project-controlled area is recorded rather than assumed. Grant physical access by default deny, limited to recorded job need and approved by an accountable owner other than the grantee; issue an identifiable physical credential only through a recorded grant. On termination or loss of job need, revoke access and record recovery or disablement of each physical credential. Visitors require preauthorization, a named host, escort where required and a visibly distinct credential with an expiry that is recovered or disabled at departure or expiry. Keep a restricted visitor record with visitor name, organization, visit time and authorizer, and no further personal data. Do not monitor unrelated household or non-project premises. Logical identity lifecycle remains PM-C05-02 to PM-C05-06, entrance monitoring PM-C16-06 and PM-C10-05, visitor record minimization and retention PM-C16-06, and provider facility assurance PM-C14-02. | PM-V14-06: Using synthetic grant, credential and visit records, a grant without recorded job need or approved by the grantee is rejected; a terminated holder whose physical credential has no recorded recovery or disablement is flagged and escalated; a visit without preauthorization or authorizer is flagged; a visitor credential not recovered or disabled at expiry is flagged; a visitor record missing a required field or holding personal data beyond the defined fields fails validation; a profile without a project-controlled area records that absence with its provider evidence reference instead of passing silently; a complete grant and visit lifecycle passes. | Physical access grant register, credential issuance and recovery records, visitor records, access review and scope absence decision |
| PM-C14-07 — Endpoint admission posture and exceptions | Endpoint / asset owner | Before a device is admitted to project resources, at session establishment, on reported posture change and at exception expiry | Admit a device to project resources only when it is registered to an accountable custodian under PM-C14-03 and a qualified endpoint service or attested record reports the safeguards required for its role as present and active, such as supported operating system, storage encryption, screen lock, security updates and malware protection where required. Unknown or stale posture is not compliant. A user cannot disable or alter a required safeguard without an authorized, time-limited exception that records justification, approver, compensating measures and expiry; at expiry the device is denied until compliant. A posture change to noncompliant ends affected scoped sessions. Reuse existing enterprise endpoint management where qualified; no new endpoint platform is mandated. Safeguard baselines remain PM-C04-03, malware detection PM-C08-03, authentication PM-C05-04, encryption PM-C07-04 and network admission PM-C03-03. | PM-V14-07: Using isolated synthetic device records, an unregistered device, a device reporting a disabled required safeguard and a device with stale or unknown posture are each denied; an exception without approver or expiry is rejected; an expired exception results in denial; a device that becomes noncompliant during a session loses the affected scoped session; a compliant registered device and a device with a valid approved exception are admitted with the decision recorded. | Device registry, posture source and freshness, admission decisions, exception approvals and expiry, session revocation records |

### Physical, device and media reconciliation crosswalk

These rows supplement the earlier PM-C14 crosswalk rows; earlier links are retained.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C14-02 | PM-VPCI-9-1-2, PM-VPCI-9-4-1-2, PM-VSOC-A1-2 |
| PM-C14-03 | PM-VISO-A-5-11 |
| PM-C14-04 | PM-VPCI-9-4-1-1, PM-VPCI-9-4-4, PM-VPCI-9-4-7, PM-VSOC-C1-2 |
| PM-C14-05 | PM-VSOC-A1-2 |
| PM-C14-06 | PM-VPCI-9-3-1, PM-VPCI-9-3-1-1, PM-VPCI-9-3-2, PM-VPCI-9-3-3, PM-VPCI-9-3-4, PM-VISO-A-5-15 |
| PM-C14-07 | PM-VPCI-1-5-1, PM-VISO-A-8-1 |

### Physical, device and media pair dispositions

Each row records the disposition of one previously uncovered PM-C14 parent pair. A pair is recorded as a new subcontrol disposition when any of its links is to PM-C14-06 or PM-C14-07. Conditional and historical source conditions in PM-40, PM-41 and PM-42 are unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VPCI-1-3-3 | Unresolved | — | Wireless-to-protected reachability is PM-C03-03; no PM-C14 test exercises a wireless access point or its physical placement (see open question) |
| PM-VPCI-1-5-1 | New subcontrol | PM-C14-07 | Unregistered device, disabled safeguard and expired exception denied at admission; safeguard baselines remain PM-C04-03 and PM-C08-03; dual-connected condition retained |
| PM-VPCI-2-3-1 | Unresolved | — | Wireless default settings are PM-C04-03; no PM-C14 test of wireless configuration; project-managed wireless condition retained |
| PM-VPCI-2-3-2 | Unresolved | — | Shared wireless key rotation is PM-C05-06 and PM-C07-05; PM-V14-03 tests device loss, not key-holder departure |
| PM-VPCI-4-2-1-2 | Unresolved | — | Wireless transmission protection is PM-C03-03 and PM-C07-02; no PM-C14 test |
| PM-VPCI-9-1-1 | Unresolved | — | Physical procedure revision and acknowledgement are PM-C01-05; no PM-C14 test exercises procedure revision or communication (see open question) |
| PM-VPCI-9-1-2 | Linked | PM-C14-02 | Physical responsibility allocation between project and provider; unknown required provider coverage blocks affected use; named role assignment remains PM-C01-04 |
| PM-VPCI-9-2-2 | Unresolved | — | Physical port admission is PM-C03-03; no PM-C14 test; public facility port condition retained |
| PM-VPCI-9-2-4 | Unresolved | — | Console lock and reauthentication are PM-C05-04; PM-V14-03 does not exercise an unattended console |
| PM-VPCI-9-3-1 | New subcontrol | PM-C14-06 | Physical access grant limited to recorded job need and issued only through the grant; provider facilities rely on PM-C14-02 evidence; applicable facilities condition retained |
| PM-VPCI-9-3-1-1 | New subcontrol | PM-C14-06 | Termination without recorded physical credential recovery or disablement is flagged; logical revocation remains PM-C05-06; sensitive-area condition retained |
| PM-VPCI-9-3-2 | New subcontrol | PM-C14-06 | Visitor preauthorization, escort and distinct expiring credential; visitor condition retained |
| PM-VPCI-9-3-3 | New subcontrol | PM-C14-06 | Visitor credential recovered or disabled at departure or expiry; visitor condition retained |
| PM-VPCI-9-3-4 | New subcontrol | PM-C14-06 | Visitor record required fields including authorizer; minimization and retention subject to law remain PM-C16-06 and event fields PM-C10-02 |
| PM-VPCI-9-4-1-1 | Linked | PM-C14-04 | Physical custody portion: offline backup media cannot leave authorized scope or be destroyed under hold; retrieval remains PM-C13-06 and encryption PM-C07-04; offline backup media condition retained |
| PM-VPCI-9-4-1-2 | Linked | PM-C14-02 | Physical boundary and provider evidence of each backup storage location; review interval and overdue escalation remain PM-C13-06; offline backup facilities condition retained (see open question) |
| PM-VPCI-9-4-4 | Linked | PM-C14-04 | Transfer of media outside authorized scope denied; binding of approval to a specific recipient and media item is not separately exercised (see open question) |
| PM-VPCI-9-4-5 | Unresolved | — | PM-C14-04 reconciles inventory in its contract, but PM-V14-04 does not exercise a missing inventory entry; component discrepancy is PM-C04-02 (see open question) |
| PM-VPCI-9-4-5-1 | Unresolved | — | Periodic media inventory verification is PM-C04-04 and PM-C10-03; no PM-C14 test of a dated reconciliation |
| PM-VPCI-9-4-7 | Linked | PM-C14-04 | Disposable synthetic media yields sanitization evidence and destruction under hold is denied; retention and provider disposal remain PM-C06-04 |
| PM-VPCI-9-5-1 | Unresolved | — | Card-present point-of-interaction condition not enabled; no PM-C14 test; design a narrower control only if that scope is authorized |
| PM-VPCI-9-5-1-1 | Unresolved | — | Conditional point-of-interaction device inventory; condition not enabled; no PM-C14 test |
| PM-VPCI-9-5-1-2 | Unresolved | — | Conditional point-of-interaction tamper inspection; condition not enabled; no PM-C14 test |
| PM-VPCI-9-5-1-2-1 | Unresolved | — | Conditional inspection interval analysis is PM-C02-03 and PM-C10-03; condition not enabled; no PM-C14 test |
| PM-VPCI-9-5-1-3 | Unresolved | — | Conditional personnel training is PM-C02-06; condition not enabled; no PM-C14 test |
| PM-VPCI-10-7-2 | Unresolved | — | No PM-C14 test exercises failure of a physical safeguard; network, release and evidence liveness remain PM-C03-07, PM-C09-06 and PM-C10-07 (see open question) |
| PM-VSOC-A1-2 | Linked | PM-C14-02, PM-C14-05 | Environmental responsibility records and simulated utility loss with verified recovery; backup failure alerting remains PM-C13-02 and PM-C10-03; category selection condition retained |
| PM-VSOC-C1-2 | Linked | PM-C14-04 | Physical media sanitization portion with hold denial; derivative, cache, backup and provider copy cleanup remain PM-C06-04; category selection condition retained |
| PM-VISO-A-5-11 | Linked | PM-C14-03 | Device custody reconciliation and revocation when a device is not returned; return of information and client assets is not tested (see open question) |
| PM-VISO-A-5-15 | New subcontrol | PM-C14-06 | Physical access portion: default-deny grants with recorded justification; logical access policy remains PM-C05-03 |
| PM-VISO-A-8-1 | New subcontrol | PM-C14-07 | Noncompliant or unknown-posture device denied and session ended on posture change; authentication remains PM-C05-04 |

Open questions for independent review: (1) Confirm that endpoint admission posture belongs in PM-C14-07 rather than PM-C05 or PM-C04, given the earlier identity disposition that PM-C05-04 does not assert posture-conditioned access, and confirm its boundary against PM-C04-03, PM-C08-03 and PM-C07-04. (2) PM-C14-06 applies only where the project controls a facility or sensitive area; the proposed synthetic local profile may have none. Decide whether a recorded absence plus PM-C14-02 provider evidence is acceptable reliance for PCI 9.3.1 to 9.3.4 and ISO A.5.15 once actual scope is confirmed under BL-007 and BL-008. (3) PM-V14-04 does not exercise a missing media inventory entry, a dated periodic reconciliation or an approval bound to a specific recipient; decide whether to extend that test with recorded history or rely on PM-C04-02, PM-C04-04 and PM-C05-03, before the PCI 9.4.4 link is relied on and before linking PCI 9.4.5 and 9.4.5.1. (4) The PCI 9.4.1.2 and SOC 2 A1.2 links to PM-C14-02 rely on scoped provider evidence; decide whether evidence freshness under PM-C02-05 must also be shown for an annual location review. (5) Several unresolved pairs carry a PM-C14-01 parent reference on rows whose assertions and tests contain no physical, device or media element (PCI 1.3.3, 2.3.1, 2.3.2 and 4.2.1.2 wireless rows, 9.1.1 and 10.7.2), and ISO A.5.11 information return has no test; decide whether those parent references are erroneous, or whether access point placement, procedure communication and physical safeguard health need a PM-C14 assertion. Any parent correction requires a recorded matrix change with history.

## Configuration and component inventory family semantic reconciliation

2026-12-23, proposed and unreviewed. Reconciled each of the 52 PM-C04 parent pairs that lacked a narrower link at baseline `2766c69` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C04 subcontrol. One narrower design addresses a gap that no existing subcontrol tests: using the component inventory as the authoritative population against which each required safeguard's actual enrolled population is reconciled. PM-C04-02 tests that an unregistered component or stale version produces a discrepancy, but not that a registered component lacks a safeguard required for its role; PM-C08-02 tests scanner capability for discovered component types, not reconciliation across safeguards; PM-C10-03 reconciles expected events, not enabled audit sources. Several framework rows ask for exactly this comparison (protection, audit source, enforcement point and scan coverage against assets). Most uncovered PM-C04 pairs are scope, risk, physical, time, logging health, conditional and capacity rows whose assertions match other families or whose conditions are not enabled; these remain unresolved rather than linked to an ill-fitting test. A link records draft engineering traceability only; it does not activate a conditional requirement, decide applicability or claim normative equivalence. All tests are unexecuted. Existing rows, identifiers and earlier crosswalk rows are unchanged.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C04-06 — Inventory-based safeguard coverage reconciliation | Platform / security | On component registration, change or retirement, on safeguard enrollment change and at planned reconciliation | Use the PM-C04-02 inventory as the authoritative component population. For each component class, record the safeguards required for its role, such as malware protection, vulnerability scanning, audit source and authorization enforcement point, with the control that owns each safeguard. Reconcile the inventory against the actual enrolled or observed population of each safeguard. An applicable component missing from a safeguard population without a current, approved and scoped evaluation or exception is a coverage gap that blocks affected readiness. A component reported by a safeguard but absent from the inventory is a discrepancy. An evaluation or exception whose basis has changed or whose review date has lapsed is not current. Coverage reconciliation does not show that a safeguard is configured correctly or operating; detection, configuration, freshness and liveness remain with the owning controls: malware protection PM-C08-03, scanner capability and feed freshness PM-C08-02, audit event content and completeness PM-C10-02 and PM-C10-03, authorization enforcement PM-C05-03, device admission PM-C14-07 and control health PM-C10-07. Reuse existing inventory and safeguard records; no new inventory or GRC platform is mandated. | PM-V04-06: Using synthetic inventory and safeguard enrollment records, a registered runner without required malware protection and without an evaluation is flagged and blocks readiness; a component with a lapsed not-at-risk evaluation is flagged; an API component with no registered authorization enforcement point and a data store with no enabled audit source are each flagged; a host reported by a scanner but absent from the inventory raises a discrepancy; a fully covered component and a component with a current approved evaluation pass, and each reconciliation result is recorded. | Component-class safeguard requirements, safeguard enrollment populations, reconciliation results, evaluation and exception records |

### Configuration and component inventory reconciliation crosswalk

These rows supplement the earlier PM-C04 crosswalk rows; earlier links are retained.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C04-02 | PM-VPCI-6-3-1, PM-VPCI-6-3-3, PM-VISO-A-8-8 |
| PM-C04-03 | PM-VPCI-1-2-5, PM-VPCI-2-1-1 |
| PM-C04-04 | PM-VISO-A-7-13, PM-VISO-A-8-20 |
| PM-C04-06 | PM-VPCI-5-2-1, PM-VPCI-5-2-3, PM-VPCI-7-3-1, PM-VPCI-10-2-1, PM-VPCI-11-3-1, PM-VSOC-CC6-1 |

### Configuration and component inventory pair dispositions

Each row records the disposition of one previously uncovered PM-C04 parent pair. A pair is recorded as a new subcontrol disposition when any of its links is to PM-C04-06. Conditional and historical source conditions in PM-40, PM-41 and PM-42 are unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VPCI-1-2-5 | Linked | PM-C04-03 | Exposed-service portion: an unintended exposed service fails qualification against the baseline; approved port, protocol and purpose inventory remains PM-C03-02 |
| PM-VPCI-1-2-7 | Unresolved | — | Six-monthly rule review and overdue escalation are PM-C03 and PM-C10-03; no PM-C04 test of a dated rule review |
| PM-VPCI-2-1-1 | Linked | PM-C04-03 | Application portion: versioned baseline applied and validated against effective settings; policy revision, review and communication remain PM-C01-05 |
| PM-VPCI-2-1-2 | Unresolved | — | Accountable configuration roles are PM-C01-04; no PM-C04 test of an unowned baseline |
| PM-VPCI-2-2-3 | Unresolved | — | Isolation of differing trust levels is PM-C03-04; PM-V04-03 tests privileged images and exposed services, not co-location by trust level (see open question) |
| PM-VPCI-4-2-1-1 | Unresolved | — | Certificate and key inventory and expiry are PM-C07-02 and PM-C07-05; PM-V04-02 exercises components, not trust material |
| PM-VPCI-5-2-1 | New subcontrol | PM-C04-06 | Registered component lacking required malware protection and evaluation blocks readiness; detection and protection remain PM-C08-03 |
| PM-VPCI-5-2-3 | New subcontrol | PM-C04-06 | Evaluations matched to uncovered components and lapsed evaluation not current; emerging-threat review remains PM-C08 and PM-C02-03 |
| PM-VPCI-5-3-1 | Unresolved | — | Detection update currency and stale-update gate are PM-C08-03 and PM-C10-06; no PM-C04 test |
| PM-VPCI-5-3-3 | Unresolved | — | Removable media mount denial is PM-C03-04 and media scanning PM-C08-03; PM-V04-03 does not exercise a removable mount |
| PM-VPCI-6-3-1 | Linked | PM-C04-02 | Affected-version tracing portion: inventory resolves each component to its actual version; advisory intake, ranking and remediation remain PM-C08-02, PM-C08-04 and PM-C10-06 |
| PM-VPCI-6-3-3 | Linked | PM-C04-02 | Installed-version portion: observed versions reconciled with inventory; release dates, deadlines and escalation remain PM-C08-04 (see open question) |
| PM-VPCI-6-4-2 | Unresolved | — | Web protection layer, bypass and alert triage are PM-C03-03 and PM-C10-06; no PM-C04 test; public-facing web application condition retained |
| PM-VPCI-6-4-3 | Unresolved | — | Payment page script inventory and integrity; condition not enabled; no PM-C04 test of rendered script integrity |
| PM-VPCI-6-5-6 | Unresolved | — | Test account and dataset removal before promotion is PM-C09-04; PM-V04-03 exercises default credentials, not test accounts |
| PM-VPCI-7-3-1 | New subcontrol | PM-C04-06 | Component without a registered authorization enforcement point flagged; route and bypass testing remain PM-C05-03 |
| PM-VPCI-9-2-2 | Unresolved | — | Physical port admission is PM-C03-03; no PM-C04 test; public facility port condition retained |
| PM-VPCI-9-2-3 | Unresolved | — | Physical protection of network equipment is PM-C14-02; no PM-C04 test; project-controlled equipment condition retained |
| PM-VPCI-10-2-1 | New subcontrol | PM-C04-06 | Data store or component without an enabled audit source flagged against inventory; event content and completeness remain PM-C10-02, PM-C10-03 and PM-C15-05 |
| PM-VPCI-10-2-1-6 | Unresolved | — | Audit source start, stop and pause detection is PM-C10-03 and PM-C10-06; no PM-C04 test |
| PM-VPCI-10-3-4 | Unresolved | — | Audit record integrity monitoring is PM-C10-04; PM-V04-04 detects configuration drift, not record tampering |
| PM-VPCI-10-6-2 | Unresolved | — | Time source configuration is a configuration item, but no PM-C04 test exercises an unauthorized time-source change; time consistency remains PM-C10-07 (see open question) |
| PM-VPCI-10-7-2 | Unresolved | — | Critical control liveness is PM-C10-07 and PM-C12-02; PM-V04-06 tests coverage, not operation |
| PM-VPCI-11-2-1 | Unresolved | — | Quarterly wireless discovery is PM-C03-02; authorized access point inventory is already PM-C04-02 under 11.2.2; physical network condition retained |
| PM-VPCI-11-3-1 | New subcontrol | PM-C04-06 | Asset coverage portion: host reported by scanner but absent from inventory, or registered asset absent from scan population, flagged; scanner qualification, cadence and rescans remain PM-C08-02 and PM-C08-05 |
| PM-VPCI-12-5-2 | Unresolved | — | Scope confirmation is PM-C01-02; component inventory input is PM-C04-02 under 12.5.1; no PM-C04 test of scope confirmation |
| PM-VPCI-12-5-2-1 | Unresolved | — | Service provider scope cadence is PM-C01-02 and PM-C02-03; condition not confirmed; no PM-C04 test |
| PM-VPCI-12-5-3 | Unresolved | — | Organizational restructuring review is PM-C01-02; service provider condition retained; no PM-C04 test |
| PM-VPCI-A1-1-3 | Unresolved | — | Tenant resource allocation is PM-C03-04 and PM-C17-02; PM-V04-05 rejects a wrong environment, not cross-tenant allocation |
| PM-VPCI-A2-1-1 | Unresolved | — | Protocol policy is PM-C07-02; legacy point-of-interaction condition not enabled; no PM-C04 test |
| PM-VPCI-A3-2-1 | Unresolved | — | Designated-entity scope revalidation is PM-C01-02; designation condition retained; no PM-C04 test |
| PM-VPCI-A3-2-5 | Unresolved | — | Data discovery is PM-C06-02; designation condition retained; no PM-C04 test |
| PM-VPCI-A3-3-1 | Unresolved | — | Control health monitoring is PM-C10-07 and PM-C12-02; designation condition retained; PM-V04-06 tests coverage, not liveness |
| PM-VSOC-CC3-2 | Unresolved | — | Risk records linked to assets are PM-C02-02; no PM-C04 test of risk asset coverage |
| PM-VSOC-CC3-4 | Unresolved | — | Change risk assessment is PM-C02-02; no PM-C04 test |
| PM-VSOC-CC6-1 | New subcontrol | PM-C04-06 | Inventory compared with effective enforcement points; authorization, tenant and credential tests remain PM-C05-03 and PM-C07-03; asset classification remains PM-C06 |
| PM-VSOC-A1-1 | Unresolved | — | Capacity tracking and forecasting are PM-C17-02 to PM-C17-04; no PM-C04 test; category selection condition retained |
| PM-VSOC-PI1-1 | Unresolved | — | Requirement and schema versioning are PM-C15-02 and PM-C09-02; no PM-C04 test; category selection condition retained |
| PM-VSOC-C1-1 | Unresolved | — | Confidential classification and protection are PM-C06-03, PM-C07-04 and PM-C15-03; no PM-C04 test; category selection condition retained |
| PM-VISO-4-3 | Unresolved | — | ISMS scope reconciliation is PM-C01-02; component inventory input is PM-C04-02; no PM-C04 test of scope |
| PM-VISO-8-2 | Unresolved | — | Risk reassessment on change is PM-C02-02; no PM-C04 test |
| PM-VISO-A-5-11 | Unresolved | — | Asset return is PM-C05-06 and PM-C14-03; PM-V04-02 does not exercise an unreturned asset; information return gap retained |
| PM-VISO-A-7-1 | Unresolved | — | Physical location boundaries are PM-C14-02; PM-C04-02 records component identity, not physical location |
| PM-VISO-A-7-3 | Unresolved | — | Secure storage and workspace arrangements are PM-C14-02 and PM-C14-03; no PM-C04 test |
| PM-VISO-A-7-8 | Unresolved | — | Equipment placement and environmental limits are PM-C14-05; no PM-C04 test |
| PM-VISO-A-7-12 | Unresolved | — | Cabling protection is PM-C14-05 and unauthorized connection PM-C03-03; no PM-C04 test |
| PM-VISO-A-7-13 | Linked | PM-C04-04 | Post-maintenance verification portion: effective settings compared with approved revision without overwriting the authorized maintenance change; authorization and custody remain PM-C14-05 |
| PM-VISO-A-7-14 | Unresolved | — | Retirement sanitization and inventory reconciliation are PM-C14-04; PM-V04-02 does not exercise component retirement (see open question) |
| PM-VISO-A-8-7 | Unresolved | — | Malicious artifact detection and quarantine are PM-C08-03; PM-V04-03 does not exercise download or execution restriction |
| PM-VISO-A-8-8 | Linked | PM-C04-02 | Component discovery portion: unregistered component produces a discrepancy; advisories, deadlines and retest remain PM-C08-02, PM-C08-04 and PM-C11-05 |
| PM-VISO-A-8-17 | Unresolved | — | Reliable time and skew handling are PM-C10-07; no PM-C04 test of time configuration (see open question) |
| PM-VISO-A-8-20 | Linked | PM-C04-04 | Policy drift portion named in the row test: effective network policy drift detected and corrected; ingress and egress denial remain PM-C03-02 and PM-C03-03 |

Open questions for independent review: (1) Confirm the PM-C04-06 boundary against PM-C08-02 scanner coverage, PM-C10-03 expected population and PM-C14-07 device admission, and decide whether one cross-safeguard reconciliation should own population comparison or each family should test coverage of its own safeguard. (2) The PCI 6.3.1 and 6.3.3 and ISO A.8.8 links rely on PM-V04-02 resolving actual installed versions; decide whether that is sufficient or whether PM-V04-02 needs an explicit advisory-match fixture before the links are relied on. (3) Time source configuration (PCI 10.6.2, ISO A.8.17) could be added as a drift fixture to PM-V04-04; decide whether to extend that test with recorded history or leave these pairs with PM-C10-07. (4) PCI 2.2.3 trust-level co-location and ISO A.7.14 retirement inventory reconciliation have no PM-C04 test; decide whether PM-V04-03 and PM-V04-02 should gain those fixtures or whether PM-C03-04 and PM-C14-04 are the correct sole owners. (5) Several unresolved pairs carry a PM-C04-01 parent reference on rows whose assertions and tests contain no configuration or inventory element (SOC 2 CC3.4, A1.1, PI1.1, C1.1, ISO 8.2, A.7.3, A.7.8, A.7.12, PCI 10.3.4 and 12.5.3); decide whether those parent references are erroneous rather than design gaps. Any parent correction requires a recorded matrix change with history.

## Cryptography and key lifecycle family semantic reconciliation

2026-12-23, proposed and unreviewed. Reconciled each of the 72 PM-C07 parent pairs that lacked a narrower link at baseline `a73fa77` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C07 subcontrol. Three narrower designs address gaps that no existing subcontrol tests. First, insecure protocol denial with bounded exceptions: PM-C07-02 asserts that prohibited protocol configuration is rejected, but its test exercises only certificate name, expiry and trust; no test refuses a plaintext or deprecated protocol, a forced downgrade or an expired exception. Second, cryptographic inventory, key location and environment separation: PM-C07-05 asserts inventory tracking, but its test exercises rotation only; no test reconciles deployed keys and observed key locations with an inventory, or denies use of a key across environments or outside its recorded purpose. Third, key destruction and cryptographic erasure: PM-C07-05 and PM-C13-06 prevent premature destruction, but no test distinguishes decrypt-only retirement from destruction, shows that destruction after the last authorized copy disposition makes copied ciphertext unrecoverable, or limits a cryptographic erasure claim to cases where every key copy is destroyed. Most uncovered PM-C07 pairs are authentication, policy, accountability, supplier, retention, deletion, logging and conditional payment rows whose assertions match other families or whose conditions are not enabled; these remain unresolved rather than linked to an ill-fitting test. A link records draft engineering traceability only; it does not activate a conditional requirement, decide applicability or claim normative equivalence. All tests are unexecuted. Existing rows, identifiers and earlier crosswalk rows are unchanged.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C07-06 — Insecure protocol denial and bounded exceptions | Platform / security | At connection establishment, protocol or service configuration change, exception request and exception expiry | Deny plaintext, deprecated or otherwise prohibited protocols, protocol versions, cipher configurations and insecure service functions by default for every governed connection and component, including local, cloud and model traffic. The prohibited set comes from the approved cryptographic policy and the PM-C02-07 deprecation review. Where an authorized integration genuinely requires an otherwise prohibited protocol, permit it only through a recorded exception that states necessity, bounded scope and endpoints, risk record, enforced compensating protection, an approver other than the requester and an expiry. An exception cannot override a mandatory prohibition; such a request is rejected. At expiry, or when the compensating protection is no longer observed, the connection is denied until the exception is renewed or removed. A negotiated downgrade from an approved to a prohibited configuration is refused. Endpoint identity and certificate validation remain PM-C07-02, network admission PM-C03-03, service minimization PM-C04-03 and deprecation decisions PM-C02-07. | PM-V07-06: In isolated fixtures, a plaintext connection, a prohibited protocol version and a forced downgrade attempt are each refused with the decision recorded; an exception without risk record, compensating protection, approver or expiry is rejected; an exception approved by its requester is rejected; an exception against a mandatory prohibition is rejected; an expired exception and an exception whose compensating protection has been removed each result in denial; an approved protocol connection and a current scoped exception with observed compensating protection succeed. | Prohibited protocol policy revision, effective protocol configuration, connection decisions, exception records and compensating protection evidence |
| PM-C07-07 — Cryptographic inventory, key location and environment separation | Platform / security | At introduction, change or retirement of a key, certificate or algorithm, at environment provisioning and at planned reconciliation | Maintain a cryptographic inventory that records, for each key and cryptographic configuration, its identifier and version, algorithm and strength, purpose, environment, owning service, custodian role, approved storage and backup locations, provider key service boundary, validity and rotation reference. Record identifiers and metadata only, never key values. Reconcile the inventory against the actual deployed configuration and against key locations observed by scoped discovery, including repositories, logs, caches, artifacts and model context. A key or key copy in a location not approved for it, a deployed key or algorithm absent from the inventory, or an inventory entry whose deployment cannot be observed is a discrepancy that escalates to the accountable owner; a location outside discovery coverage is reported as unknown, not clean. Bind each key to one environment and one purpose: a principal of one environment cannot use a key of another, and a key cannot be used for an operation outside its recorded purpose, such as using a keyed-digest key for encryption. Reuse existing provider key services and records where qualified; no new key management platform is mandated. Endpoint trust material validation remains PM-C07-02, secret issuance and disclosure prevention PM-C07-03, encryption and decrypt authorization PM-C07-04, rotation PM-C07-05, component inventory PM-C04-02 and suite deprecation PM-C02-07. | PM-V07-07: Using synthetic keys and inventory records, a deployed key absent from the inventory and an inventory entry with no observed deployment are each flagged; a synthetic key copy placed in an unapproved cache, file share or test artifact location is detected and escalated; a location outside discovery coverage is reported as unknown; a test environment principal cannot use a production key, and the reverse is denied; a keyed-digest key used for encryption is denied; evidence records identifiers and metadata without key values; a fully reconciled inventory passes and each reconciliation result is recorded. | Cryptographic inventory, deployed configuration and location discovery results, discrepancy and escalation records, cross-environment and purpose denial results |
| PM-C07-08 — Key destruction and cryptographic erasure | Security / platform | At an authorized key destruction request, at retirement of encrypted media or storage where cryptographic erasure is the selected sanitization method, and at the end of a provider deletion waiting period | Distinguish decrypt-only retirement from destruction: a retired key version may decrypt retained data but cannot encrypt new data; destruction makes all data protected only by that key version unrecoverable. Destroy a key version only after an authorized decision that identifies every dependent record, backup copy and media item and its recorded disposition; a dependency without recorded disposition, an applicable hold or a required recovery blocks destruction. Claim cryptographic erasure as sanitization only where the data was encrypted under that key from the outset with an approved algorithm, every copy of the key, including key backups and provider-held copies, is destroyed or confirmed destroyed by scoped provider evidence, and any provider waiting period has ended; otherwise the media or storage requires another qualified sanitization method. Record each destruction with key identifier, version, authorizer, time and provider confirmation, never key material. Retention, holds and deletion decisions remain PM-C06-04, backup copy dependency PM-C13-06, media custody and other sanitization methods PM-C14-04, and rotation PM-C07-05. | PM-V07-08: Using isolated synthetic keys and disposable synthetic data, destruction of a key version still referenced by a retained record, a held record or a retained backup copy is blocked; destruction without an authorized decision is denied; a retired decrypt-only key decrypts retained data but cannot encrypt new data; after authorized destruction following recorded disposition of the last dependent copy, a previously copied ciphertext cannot be decrypted by any principal; a key in a provider deletion waiting period, or with an undestroyed key backup, is not reported as destroyed and cannot support a cryptographic erasure claim; destruction records contain identifiers without key material. | Key destruction decisions, dependency and disposition records, provider deletion confirmations, unrecoverability results and sanitization method records |

### Cryptography and key lifecycle reconciliation crosswalk

These rows supplement the earlier PM-C07 crosswalk rows; earlier links are retained.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C07-02 | PM-VPCI-4-2-1-2 |
| PM-C07-03 | PM-VPCI-3-6-1-4, PM-VPCI-7-2-5, PM-VPCI-11-3-1-2 |
| PM-C07-04 | PM-VPCI-9-4-1 |
| PM-C07-06 | PM-VPCI-1-2-6, PM-VPCI-2-2-5, PM-VPCI-4-2-1-2, PM-VPCI-A2-1-2 |
| PM-C07-07 | PM-VPCI-3-5-1-1, PM-VPCI-3-6-1-1, PM-VPCI-3-6-1-4, PM-VPCI-6-5-3, PM-VISO-A-8-33 |
| PM-C07-08 | PM-VPCI-9-4-7, PM-VSOC-CC6-5, PM-VISO-A-7-14 |

### Cryptography and key lifecycle pair dispositions

Each row records the disposition of one previously uncovered PM-C07 parent pair. A pair is recorded as a new subcontrol disposition when any of its links is to PM-C07-06, PM-C07-07 or PM-C07-08. Conditional and historical source conditions in PM-40, PM-41 and PM-42 are unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VPCI-1-2-6 | New subcontrol | PM-C07-06 | Insecure protocol refused by default; an exception needs risk record, compensating protection, approver and expiry and lapses to denial; route restriction remains PM-C03-03 |
| PM-VPCI-1-3-2 | Unresolved | — | Egress destination authorization is PM-C03-03; no PM-C07 assertion or test concerns destination restriction (see open question) |
| PM-VPCI-2-2-2 | Unresolved | — | Default account detection and disablement are PM-C04-03 and PM-C05-02; PM-V07-05 rotates an issued credential, not a vendor default at provisioning (see open question) |
| PM-VPCI-2-2-5 | New subcontrol | PM-C07-06 | Insecure protocol portion: unapproved insecure protocol denied and an authorized exception bounded by compensating protection and expiry; service inventory and minimization remain PM-C04-03 |
| PM-VPCI-2-3-1 | Unresolved | — | Wireless default key change and key access protection apply only to project-managed wireless; no PM-C07 test exercises a wireless key; project-controlled wireless condition retained |
| PM-VPCI-3-1-1 | Unresolved | — | Policy and runbook versioning and communication are PM-C01-05; no PM-C07 test of cryptographic runbook currency |
| PM-VPCI-3-1-2 | Unresolved | — | Named custodian assignment is PM-C01-04; no PM-C07 test rejects an unassigned key custodian role |
| PM-VPCI-3-3-2 | Unresolved | — | Pre-authorization storage condition not enabled; exclusion is PM-C06-02; no PM-C07 test; any future storage design requires separate encryption review |
| PM-VPCI-3-3-3 | Unresolved | — | Issuer-only condition not enabled; exclusion is PM-C06-02 and scope record PM-C01-02; no PM-C07 test |
| PM-VPCI-3-5-1-1 | New subcontrol | PM-C07-07 | Keyed-digest key bound to one environment and purpose and denied for other use; absence of an account-data hash path and of raw input persistence remain PM-C06-02; conditional PAN hashing not enabled |
| PM-VPCI-3-6-1-1 | New subcontrol | PM-C07-07 | Deployed configuration reconciled with the cryptographic inventory and cross-environment key use denied, with identifiers only in evidence; service-provider condition retained |
| PM-VPCI-3-6-1-4 | New subcontrol | PM-C07-03, PM-C07-07 | Unapproved key copy in an observed location detected and escalated under PM-C07-07; disclosure to Git and model context denied under PM-C07-03 |
| PM-VPCI-3-7-9 | Unresolved | — | Conditional shared payment key distribution not enabled; no PM-C07 test; customer guidance would remain PM-C02 if later enabled |
| PM-VPCI-4-1-1 | Unresolved | — | Transport policy communication is PM-C01-05 and governed route inventory PM-C03-02; no PM-C07 test of policy currency |
| PM-VPCI-4-1-2 | Unresolved | — | Named transport owners are PM-C01-04; no PM-C07 test rejects a missing owner |
| PM-VPCI-4-2-1-2 | New subcontrol | PM-C07-02, PM-C07-06 | Project connections require endpoint-verified encryption regardless of the wireless network, and an insecure connection is refused; wireless network controls remain PM-C03-03 and PM-C14; project-controlled wireless condition retained |
| PM-VPCI-4-2-2 | Unresolved | — | Restricted marker blocking in messaging is PM-C06-03 and PM-C16-03; encryption does not authorize transmission; no PM-C07 test |
| PM-VPCI-5-4-1 | Unresolved | — | Phishing detection, blocking and reporting are PM-C08-03 and PM-C12-02; no PM-C07 test of message authentication |
| PM-VPCI-6-2-4 | Unresolved | — | Cryptographic defect fixtures in custom code are PM-C09 and PM-C11 tests; no PM-C07 test exercises source-level cryptographic misuse (see open question) |
| PM-VPCI-6-4-3 | Unresolved | — | Payment page condition not enabled; script inventory and integrity are PM-C04 and PM-C09; no PM-C07 test |
| PM-VPCI-6-5-3 | New subcontrol | PM-C07-07 | Environment-bound keys: a preproduction principal cannot use a production key; route and identity separation remain PM-C03-03 and PM-C05-03, promotion PM-C09-04 |
| PM-VPCI-7-2-5 | Linked | PM-C07-03 | Credential issuance portion: workload credential issued by reference for an approved action and audience, wrong-audience use denied; effective service permissions remain PM-C05-05 and PM-C15-03 |
| PM-VPCI-8-2-5 | Unresolved | — | Termination revocation of credentials, sessions and tokens is PM-C05-06; PM-V07-05 tests rotation, not offboarding propagation |
| PM-VPCI-8-3-1 | Unresolved | — | Factor qualification and authentication enforcement are PM-C05-04; no PM-C07 test |
| PM-VPCI-8-3-5 | Unresolved | — | Temporary password issuance is PM-C05-04; no PM-C07 test of credential generation; password-based authentication condition retained |
| PM-VPCI-8-3-6 | Unresolved | — | Password length and character rules are PM-C05-04; no PM-C07 test; password-based authentication condition retained |
| PM-VPCI-8-3-7 | Unresolved | — | Password history is PM-C05-04; storage without plaintext relies on the identity service and no PM-C07 test exercises stored verifier form (see open question); password-based authentication condition retained |
| PM-VPCI-8-3-11 | Unresolved | — | Factor binding and lost-factor revocation are PM-C05-02; no PM-C07 test binds a certificate or token to an individual |
| PM-VPCI-8-4-1 | Unresolved | — | Privileged MFA enforcement is PM-C05-04; no PM-C07 test |
| PM-VPCI-8-4-2 | Unresolved | — | Non-console MFA entry enforcement is PM-C05-04; no PM-C07 test; CDE access condition retained |
| PM-VPCI-8-4-3 | Unresolved | — | Remote access MFA is PM-C05-04; no PM-C07 test; CDE impact condition retained |
| PM-VPCI-8-5-1 | Unresolved | — | Factor independence, replay and bypass denial are PM-C05-04; no PM-C07 test |
| PM-VPCI-9-4-1 | Linked | PM-C07-04 | Encryption portion: protected media content cannot be decrypted by an unauthorized principal; physical custody remains PM-C14-04 |
| PM-VPCI-9-4-3 | Unresolved | — | Offsite custody, receipt and loss escalation are PM-C14-04; the row test exercises custody events, not decryption |
| PM-VPCI-9-4-7 | New subcontrol | PM-C07-08 | Cryptographic erasure portion: key destruction only after recorded disposition, blocked while a dependency or hold remains, and claimed only when every key copy is destroyed; other sanitization methods remain PM-C14-04 |
| PM-VPCI-10-2-1-5 | Unresolved | — | Lifecycle event capture is PM-C10-02; PM-C07-03 asserts telemetry exclusion but PM-V07-03 tests model and Git disclosure, not audit records (see open question) |
| PM-VPCI-10-3-2 | Unresolved | — | Audit record integrity and integrity anchors are PM-C10-04; no PM-C07 test of anchor key custody |
| PM-VPCI-10-3-3 | Unresolved | — | Resilient log collection and delivery gap monitoring are PM-C10; no PM-C07 test |
| PM-VPCI-10-5-1 | Unresolved | — | Audit retention and archive restore are PM-C10-05 and PM-C06-04; no PM-C07 test |
| PM-VPCI-11-3-1-2 | Linked | PM-C07-03 | Scanner credential portion: credential issued by reference to the approved scanner action and unauthorized lookup denied; credentialed coverage and unsupported systems remain PM-C08-05 |
| PM-VPCI-12-3-1 | Unresolved | — | Targeted risk analysis is PM-C02-03; no PM-C07 test |
| PM-VPCI-12-3-2 | Unresolved | — | Customized approach not authorized; PM-C02 governs any later request; no PM-C07 test |
| PM-VPCI-12-3-4 | Unresolved | — | Technology support review is PM-C02-07, which already covers cryptographic suites under 12.3.3; no PM-C07 test |
| PM-VPCI-12-8-1 | Unresolved | — | Service provider inventory is PM-C02; no PM-C07 test |
| PM-VPCI-12-8-2 | Unresolved | — | Provider agreements are PM-C02; no PM-C07 test |
| PM-VPCI-12-8-3 | Unresolved | — | Provider due diligence is PM-C02; no PM-C07 test |
| PM-VPCI-12-8-4 | Unresolved | — | Provider compliance status review is PM-C02; no PM-C07 test |
| PM-VPCI-12-8-5 | Unresolved | — | Shared responsibility allocation is PM-C02; provider key service boundaries are recorded by PM-C07-07, but the row test reconciles per-requirement obligations, not cryptographic configuration |
| PM-VPCI-A2-1-2 | New subcontrol | PM-C07-06 | Legacy protocol denial portion named in the row test; migration plan and vulnerability monitoring remain PM-C02-07 and PM-C08; legacy point-of-interaction condition not enabled |
| PM-VSOC-CC6-5 | New subcontrol | PM-C07-08 | Sanitization result portion where cryptographic erasure is selected: authorized key destruction after disposition, blocked under hold; media custody and inventory disposition remain PM-C14-04 |
| PM-VSOC-CC6-6 | Unresolved | — | Entry-point and route restriction are PM-C03-02 and PM-C03-03; transmission protection is PM-C07-02 under CC6.7; the row test exercises unauthorized requests, not transport |
| PM-VSOC-CC9-2 | Unresolved | — | Supplier assessment, agreements and exit are PM-C02; no PM-C07 test |
| PM-VSOC-PI1-5 | Unresolved | — | Durable state integrity and restore are PM-C15-05, PM-C10-04 and PM-C13-03; no PM-C07 test; category selection condition retained |
| PM-VSOC-P4-2 | Unresolved | — | Retention and holds are PM-C06-04 and backup copy expiry PM-C13-06; the row test exercises expiry and hold, not decryption; category selection condition retained |
| PM-VSOC-P4-3 | Unresolved | — | Deletion across derivatives and backups is PM-C06-04 and PM-C06-05; cryptographic erasure applies only where a dedicated key protects the deleted scope, which no current design establishes (see open question); category selection condition retained |
| PM-VSOC-P6-1 | Unresolved | — | Disclosure gating is PM-C16-03 and PM-C15-03; no PM-C07 test; category selection condition retained |
| PM-VSOC-P6-4 | Unresolved | — | Third-party privacy commitments are PM-C02 and PM-C16; no PM-C07 test; category selection condition retained |
| PM-VISO-A-5-19 | Unresolved | — | Supplier risk assessment is PM-C02; no PM-C07 test |
| PM-VISO-A-5-23 | Unresolved | — | Provider responsibilities, exit and revocation are PM-C02-04, PM-C02-05 and PM-C13-03; no PM-C07 test of key portability or provider-held key revocation (see open question) |
| PM-VISO-A-5-28 | Unresolved | — | Evidence hashing and custody are PM-C10-04 and PM-C12-03; no PM-C07 test |
| PM-VISO-A-5-33 | Unresolved | — | Record integrity, recovery and disposal are PM-C10-04, PM-C13-03 and PM-C06-04; no PM-C07 test |
| PM-VISO-A-6-5 | Unresolved | — | Credential expiry on role change is PM-C05-06; PM-V07-05 tests rotation, not role transition |
| PM-VISO-A-6-7 | Unresolved | — | Remote device, session and lost-device response are PM-C14-03, PM-C14-07 and PM-C05-04; storage and transport encryption are PM-C07-04 and PM-C07-02, but the row test does not exercise them |
| PM-VISO-A-7-9 | Unresolved | — | Device encryption posture is PM-C14-07 and loss response PM-C14-03; PM-V07-04 tests service storage, not portable devices |
| PM-VISO-A-7-10 | Unresolved | — | Media custody and transfer denial are PM-C14-04; media encryption is PM-C07-04, but the row test exercises custody and transfer |
| PM-VISO-A-7-14 | New subcontrol | PM-C07-08 | Sanitization evidence and hold protection portion where cryptographic erasure is selected; inventory reconciliation and licensed software removal remain PM-C14-04 |
| PM-VISO-A-8-1 | Unresolved | — | Endpoint admission is PM-C14-07; PM-V07-04 tests service storage, not device encryption posture |
| PM-VISO-A-8-5 | Unresolved | — | Authentication, MFA, recovery and session revocation are PM-C05-02 and PM-C05-04; no PM-C07 test |
| PM-VISO-A-8-10 | Unresolved | — | Deletion across originals, derivatives and backups is PM-C06-04 and PM-C06-05; cryptographic erasure applies only where a dedicated key protects the deleted scope (see open question) |
| PM-VISO-A-8-12 | Unresolved | — | Outbound classification and destination enforcement are PM-C06-03, PM-C03-03 and PM-C15-03; no PM-C07 test |
| PM-VISO-A-8-21 | Unresolved | — | Network service requirements and failure behavior are PM-C02 and PM-C13-04; no PM-C07 test |
| PM-VISO-A-8-33 | New subcontrol | PM-C07-07 | Production key or credential in a test environment or test artifact location detected as unapproved and denied for cross-environment use; synthetic fixtures and disposal remain PM-C06 and PM-C09-04 |

Open questions for independent review: (1) Confirm the PM-C07-06 boundary against PM-C07-02 endpoint validation, PM-C03-03 network admission, PM-C04-03 service minimization and PM-C02-07 deprecation decisions, and decide whether time-limited exceptions in PM-C07-06, PM-C04-06 and PM-C14-07 should share one deterministic exception rule under PM-48 rather than three family-specific contracts. (2) Confirm PM-C07-07 as the single owner of cryptographic inventory and key location reconciliation, with PM-C04-02 as the component population and PM-C07-02 as endpoint trust material validation under PCI 4.2.1.1; key location discovery depends on qualified scanner coverage, and decide what discovery coverage is required before the PCI 3.6.1.4 link is relied on. (3) PM-C07-08 separates decrypt-only retirement from destruction, as requested at the backup and recovery checkpoint; decide by media type and provider whether cryptographic erasure is an acceptable sanitization method before the PCI 9.4.7, SOC 2 CC6.5 and ISO A.7.14 links are relied on, and whether per-scope keys should be designed so that SOC 2 P4.3 and ISO A.8.10 deletion could use it, or whether those rows remain solely PM-C06. (4) PCI 2.2.2 vendor default credential replacement, 8.3.7 stored verifier form, 10.2.1.5 secret exclusion from audit records and 6.2.4 cryptographic misuse in custom code have no PM-C07 test; decide whether PM-V07-05 and PM-V07-03 should gain those fixtures with recorded history, or whether PM-C04-03, PM-C05-04, PM-C10-02 and PM-C11 are the correct sole owners. (5) ISO A.5.23 provider exit has no test of key portability or revocation of provider-held keys; decide whether that belongs in PM-C07-07, PM-C07-08 or PM-C02-05. (6) Several unresolved pairs carry a PM-C07-01 parent reference on rows whose assertions and tests contain no cryptographic element (PCI 1.3.2, 5.4.1, 8.3.1, 8.4.1 to 8.4.3, 8.5.1, 10.3.3, 12.3.1, 12.3.2 and 12.8.1 to 12.8.4, SOC 2 CC9.2, P6.1 and P6.4, ISO A.5.19, A.8.12 and A.8.21); decide whether those parent references are erroneous rather than design gaps. Any parent correction requires a recorded matrix change with history.

## Threat exposure and malware family semantic reconciliation

2026-12-23, proposed and unreviewed. Reconciled each of the 39 PM-C08 parent pairs that lacked a narrower link at baseline `fa673ed` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C08 subcontrol. Two narrower designs address gaps that no existing subcontrol tests. First, vulnerability identification fidelity and advisory matching: PM-V08-02 tests that an unsupported component or stale feed yields a coverage gap, but no test shows that a qualified scanner actually detects a seeded known weakness, or that an advisory is matched to the exact installed component version rather than a name; earlier dispositions already rely on PM-C08 for scanner detection of vulnerable fixtures, and the configuration and component inventory checkpoint asked for a version-to-advisory matching fixture. Second, malware protection operating state: PM-C04-06 assigns malware protection freshness and liveness to PM-C08, but PM-V08-03 tests only that a recognized fixture is detected and a missing detector is not reported clean; no test reports stale detection content, a missed scheduled scan, disabled protection or a silent event producer. Most uncovered PM-C08 pairs are procedure, accountability, review, monitoring, network detection, technology review and conditional payment rows whose assertions match other families or whose conditions are not enabled; these remain unresolved rather than linked to an ill-fitting test. The promotion gate on unresolved findings and silent scanners remains PM-C09-06 and is not duplicated. A link records draft engineering traceability only; it does not activate a conditional requirement, decide applicability or claim normative equivalence. All tests are unexecuted. Existing rows, identifiers and earlier crosswalk rows are unchanged.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C08-06 — Vulnerability identification fidelity and advisory matching | Security / engineering | At scanner qualification, on scanner, rule or advisory feed change, at advisory or report receipt and at planned requalification | Before relying on a scanner for a supported ecosystem recorded under PM-C08-02, qualify it against harmless seeded fixtures with known published weaknesses, such as a vulnerable direct and transitive dependency, an image package and a vulnerable code pattern from the applicable defect categories; requalify after a scanner, rule or feed change. Match each advisory and scanner result to the exact inventoried component, version and artifact digest from PM-C04-02, not to a name alone; a component whose version cannot be resolved is recorded as unknown, not unaffected. Record each match as a finding with advisory or report identifier, source, publication and receipt time, affected component and version and applicability decision. A privately received vulnerability report enters the same record with restricted visibility, and reclassification never resets the receipt time. An advisory or threat notice that affects a hardening baseline or a risk-based technology decision opens a review item for PM-C04-03 or PM-C02-07. A seeded fixture that is not detected is a failed qualification, and results from an unqualified scanner are not clean. Scanner coverage remains PM-C08-02, ranking and deadlines PM-C08-04, the promotion gate PM-C09-06, retest PM-C11-05 and report triage and notification PM-C12-02 and PM-C12-04. | PM-V08-06: In isolated fixtures, a seeded vulnerable direct dependency, transitive dependency, image package and code pattern are each detected and matched to the exact component version and digest; a scanner that returns no result for a seeded fixture fails qualification and its other results are not reported as clean; results after a rule update are not relied on until requalification passes; an advisory compared with an unresolved component version records unknown, and a fixed version is not matched; a synthetic advisory affecting a hardening setting opens a baseline review item; a synthetic private report creates a restricted finding whose receipt time survives reclassification. | Scanner qualification fixtures and results, advisory and report records, component match results, findings with timestamps and review items |
| PM-C08-07 — Malware protection operating state | Security / operations | Continuously for enrolled components, at each scheduled or triggered scan, at detection content update and on protection state change | For each component or device enrolled for malware protection in the PM-C04-06 population, observe that protection is active, detection content is updated within the approved interval, each configured scan mode runs, including on-access or mount-triggered scanning of permitted removable media and periodic scans at the interval derived under PM-C02-03 where that approach is used, and detection, update, scan completion and protection state events are generated and delivered with attribution to the restricted evidence path. Stale content, a missed scheduled scan, disabled or altered protection and a silent event producer are each reported as not protected, raise a control-health alert to the accountable role and are never reported as clean. The state is reported as observed regardless of any exception; whether an exception permits continued admission or readiness is decided under PM-C14-07 or PM-C04-06, and no exception waives a mandatory safeguard. Use only harmless recognized test files; no live malware. Detection capability remains PM-C08-03, coverage population PM-C04-06, device admission PM-C14-07, cadence PM-C02-03, mount denial PM-C03-04, evidence integrity and retention PM-C10-04 and PM-C10-05, review PM-C10-06 and response PM-C12-02. | PM-V08-07: In isolated fixtures with harmless recognized test files, stale detection content, a missed scheduled scan, disabled protection and a stopped event producer each report not protected and raise an alert to the assigned role; disabled protection covered by a recorded exception is still reported as disabled; mounting approved isolated test media triggers a scan and a recorded detection event; detection, update and scan completion events each reach restricted evidence with component and time attribution; a current component with completed scans reports protected and the result is recorded. | Protection state population, detection content version and age, scan schedule and completion records, delivered events and health alerts |

### Threat exposure and malware reconciliation crosswalk

These rows supplement the earlier PM-C08 crosswalk rows; earlier links are retained.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C08-02 | PM-VPCI-6-2-4 |
| PM-C08-04 | PM-VPCI-11-4-4 |
| PM-C08-06 | PM-VPCI-2-2-1, PM-VPCI-6-2-4, PM-VPCI-A1-2-3, PM-VSOC-CC3-2, PM-VISO-A-5-21, PM-VISO-A-8-28 |
| PM-C08-07 | PM-VPCI-1-5-1, PM-VPCI-5-3-2-1, PM-VPCI-5-3-3, PM-VPCI-5-3-4, PM-VPCI-10-7-2 |

### Threat exposure and malware pair dispositions

Each row records the disposition of one previously uncovered PM-C08 parent pair. A pair is recorded as a new subcontrol disposition when any of its links is to PM-C08-06 or PM-C08-07. Conditional and historical source conditions in PM-40, PM-41 and PM-42 are unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VPCI-1-5-1 | New subcontrol | PM-C08-07 | Malware protection state portion: disabled or stale protection on a device is reported as not protected, never clean; admission, exceptions and session revocation remain PM-C14-07; dual-connected condition retained |
| PM-VPCI-2-2-1 | New subcontrol | PM-C08-06 | Newly discovered weakness portion: an advisory affecting a hardening setting opens a baseline review item; profiles remain PM-C04-03 and the pre-production gate PM-C09-06 |
| PM-VPCI-2-2-6 | Unresolved | — | Security parameter profiles and misconfiguration blocking are PM-C04-03; no PM-C08 test exercises a misconfiguration fixture |
| PM-VPCI-5-1-1 | Unresolved | — | Procedure versioning, review and communication are PM-C01-05; no PM-C08 test of procedure currency or acknowledgment |
| PM-VPCI-5-1-2 | Unresolved | — | Named accountable roles are PM-C01-04; no PM-C08 test rejects a missing malware or triage role |
| PM-VPCI-5-2-3-1 | Unresolved | — | Evaluation cadence from a targeted analysis is PM-C02-03 and lapsed evaluation PM-C04-06; no PM-C08 test of reassessment due dates |
| PM-VPCI-5-3-2-1 | New subcontrol | PM-C08-07 | Missed scheduled malware scan reported as not protected and escalated; interval derivation remains PM-C02-03; periodic-scan condition retained |
| PM-VPCI-5-3-3 | New subcontrol | PM-C08-07 | Approved isolated test media triggers a scan on mount with a recorded detection event; mount denial remains PM-C03-04; removable-media assessment condition retained |
| PM-VPCI-5-3-4 | New subcontrol | PM-C08-07 | Detection, update and scan completion events generated and delivered with attribution to restricted evidence; retention and tamper resistance remain PM-C10-04 and PM-C10-05 under PCI 10.5.1 |
| PM-VPCI-6-2-3 | Unresolved | — | Pre-release code review is PM-C09-02; no PM-C08 test exercises review detection of a seeded regression |
| PM-VPCI-6-2-4 | New subcontrol | PM-C08-02, PM-C08-06 | Per-component scanner coverage gap under PM-C08-02 and seeded defect fixture detection under PM-C08-06; category fixtures, typed inputs and release block remain PM-C11-02, PM-C15-02 and PM-C09-06 |
| PM-VPCI-6-4-1 | Unresolved | — | Historical superseded row; web finding retest is already traced through PM-C11-04; a PM-C08 link would add no current verification |
| PM-VPCI-6-4-2 | Unresolved | — | Web protection layer, rule freshness and bypass are PM-C03-03 and PM-C10-06; no PM-C08 test of protection rule currency; public-facing web application condition retained |
| PM-VPCI-10-4-1 | Unresolved | — | Daily review of security event sources is PM-C10-03 and PM-C10-06; PM-V08-07 tests event delivery, not review |
| PM-VPCI-10-6-1 | Unresolved | — | Time synchronization is PM-C10-07 and its configuration PM-C04-03; no PM-C08 test exercises time service vulnerability status |
| PM-VPCI-10-7-2 | New subcontrol | PM-C08-07 | Malware defense failure portion: disabled protection, stale content and a silent event producer raise a control-health alert; other control classes remain PM-C03-07, PM-C09-06 and PM-C10-07, response PM-C12-02 |
| PM-VPCI-11-4-4 | Linked | PM-C08-04 | Risk-based correction deadline portion: exploitable findings carry a controlling deadline and escalate when overdue; repeat testing remains PM-C11-05 |
| PM-VPCI-11-5-1 | Unresolved | — | Network intrusion detection and sensor health are PM-C03-07 and PM-C10-06; no PM-C08 test of intrusion detection content currency (see open question) |
| PM-VPCI-11-5-1-1 | Unresolved | — | Covert outbound channel detection is PM-C03-07; PM-V08-03 detects content, not communications; service-provider condition retained (see open question) |
| PM-VPCI-11-6-1 | Unresolved | — | Payment page condition not enabled; no PM-C08 test |
| PM-VPCI-12-3-2 | Unresolved | — | Customized approach not authorized; PM-C02 governs any later request; no PM-C08 test |
| PM-VPCI-12-3-3 | Unresolved | — | Cryptographic inventory and deprecation review are PM-C07-07 and PM-C02-07; no PM-C08 test |
| PM-VPCI-A1-2-3 | New subcontrol | PM-C08-06 | Vulnerability report portion: a synthetic private report is recorded as a restricted finding with its original receipt time; reporting channel, triage and notification remain PM-C12-02 and PM-C12-04 (see open question); multi-tenant service provider condition retained |
| PM-VPCI-A2-1-1 | Unresolved | — | Legacy point-of-interaction condition not enabled; protocol denial is PM-C07-06; no PM-C08 test |
| PM-VPCI-A2-1-2 | Unresolved | — | Legacy point-of-interaction condition not enabled; emerging vulnerability monitoring would be assessed only if that scope is approved; migration plan remains PM-C02-07 |
| PM-VPCI-A3-3-2 | Unresolved | — | Technology suitability review is PM-C02-07 and drift PM-C04-04; designation condition retained; no PM-C08 test |
| PM-VPCI-A3-5-1 | Unresolved | — | Cross-system event correlation is PM-C10-06 and PM-C12-02; designation condition retained; no PM-C08 test |
| PM-VSOC-CC3-2 | New subcontrol | PM-C08-06 | New threat portion: a synthetic advisory matched to an inventoried component creates a finding or review item; risk register, treatment and residual risk remain PM-C02-02 |
| PM-VSOC-CC4-1 | Unresolved | — | General control monitoring and separate evaluation are PM-C10-03 and PM-C11-02; PM-V08-07 covers a single safeguard (see open question) |
| PM-VSOC-CC6-6 | Unresolved | — | Entry points and route restriction are PM-C03-02 and PM-C03-03; no PM-C08 test |
| PM-VSOC-CC7-2 | Unresolved | — | Cross-service anomaly correlation is PM-C10-06, PM-C12-02 and PM-C15-07; PM-V08-07 detects malware protection outage only (see open question) |
| PM-VISO-A-5-21 | New subcontrol | PM-C08-06 | Dependency vulnerability portion: a seeded vulnerable transitive dependency is detected and matched to the exact version; inventory, provenance and licensing remain PM-C09-03 and supplier evidence PM-C02-05 |
| PM-VISO-A-7-13 | Unresolved | — | Maintenance authorization and post-maintenance verification are PM-C14-05 and PM-C04-04; no PM-C08 element in the row test |
| PM-VISO-A-8-1 | Unresolved | — | Endpoint admission is PM-C14-07; the row names software support, encryption, lock and patching but not malware protection, and no PM-C08 test exercises device patch posture |
| PM-VISO-A-8-16 | Unresolved | — | Anomaly detection and monitor interruption are PM-C10-06, PM-C12-02 and PM-C15-07; PM-V08-07 detects malware protection outage only (see open question) |
| PM-VISO-A-8-19 | Unresolved | — | Row test exercises unapproved package rejection and rollback, linked to PM-C09-03 and PM-C09-05; scan before promotion is gated by PM-C09-06; no PM-C08 test in the row |
| PM-VISO-A-8-23 | Unresolved | — | Destination and redirect blocking are PM-C03-03 and PM-C15-03; PM-V08-03 detects content, not destinations |
| PM-VISO-A-8-25 | Unresolved | — | Delivery evidence gate is PM-C09-02 and PM-C09-06 and test derivation PM-C11-02; the row test exercises the gate, not scanner fidelity |
| PM-VISO-A-8-28 | New subcontrol | PM-C08-06 | Safe vulnerable fixtures verify deterministic scanner detection, and a missed fixture is a failed qualification; review and regression gate remain PM-C09-02 and PM-C11-04 |

Open questions for independent review: (1) Confirm the PM-C08-06 boundary against PM-C08-02 coverage, PM-C04-02 inventory, PM-C09-06 promotion gate and PM-C12-02 report triage. The configuration and component inventory checkpoint asked for an artifact and version to advisory matching fixture before the PCI 6.3.1, 6.3.3 and ISO A.8.8 links to PM-V04-02 are relied on; decide whether PM-V08-06 is the correct location for that fixture and whether those already covered pairs should also link PM-C08-06. They were not linked in this batch because they were not uncovered pairs. (2) Confirm PM-C08-07 as the reporter of malware protection state, with PM-C14-07 and PM-C04-06 as the admission and readiness decision owners; decide whether PM-C08-07 should also support the general monitoring rows SOC 2 CC4.1 and CC7.2 and ISO A.8.16, or whether those remain solely with PM-C10-06, PM-C12-02 and PM-C15-07 because it covers one safeguard. (3) The PCI A1.2.3 link covers only recording a privately reported vulnerability; decide whether an authenticated private reporting channel with isolation between reporters needs its own design and which family owns it. The multi-tenant service provider condition is unconfirmed. (4) PCI 11.5.1 intrusion detection content currency and 11.5.1.1 covert malware communication have no PM-C08 test; decide whether the PM-C03-07 sensor health and outbound anomaly fixtures are sufficient or whether a detection content currency fixture is needed. (5) Several unresolved pairs carry a PM-C08-01 parent reference on rows whose assertions and tests contain no vulnerability or malware element (PCI 2.2.6, 12.3.2 and 12.3.3, SOC 2 CC6.6, ISO A.7.13); decide whether those parent references are erroneous rather than design gaps. Any parent correction requires a recorded matrix change with history.

## Incident detection and response family semantic reconciliation

2026-12-23, proposed and unreviewed. Reconciled each of the 86 PM-C12 parent pairs that lacked a narrower link at baseline `72356f2` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C12 subcontrol. Links to PM-C12-02 follow one rule: a row is linked only where its design or test requires an alert or anomaly to reach accountable triage, response, escalation or case handling; a row that requires only alert generation or detection remains with the detecting family. Three narrower designs address gaps that no existing subcontrol tests. First, reported security event intake: PM-V12-02 exercises machine alerts and silent control failure, but no test shows that a report from personnel, a user or a supplier of suspected compromise, phishing or an incident enters the same triage path with its original receipt time and protected reporter identity. Second, restricted data exposure case handling: earlier dispositions assign accidental exposure response to PM-C12, but PM-V12-03 exercises credential revocation only; no test traces an exposed restricted marker across affected locations and derivatives to verified removal and redacted case evidence. Third, incident response procedure, roles and exercise: earlier dispositions assign incident roles, runbooks and exercises to PM-C12, but PM-V12-05 tests incident closure only; no test rejects a missing runbook, an unassigned or agent-held response role, an unacknowledged procedure revision or an overdue exercise. Most uncovered PM-C12 pairs are identity, logging, awareness, vulnerability, media, governance and conditional payment rows whose assertions and tests contain no incident response element or whose conditions are not enabled; these remain unresolved rather than linked to an ill-fitting test. A link records draft engineering traceability only; it does not activate a conditional or historical requirement, decide applicability or claim normative equivalence. All tests are unexecuted. Existing rows, identifiers and earlier crosswalk rows are unchanged.

| Subcontrol | Proposed owner role | Trigger | Implementation contract | Verification ID and pass condition | Required evidence |
| --- | --- | --- | --- | --- | --- |
| PM-C12-06 — Reported security event intake | Security / operations | At each report from personnel, operators, users, customers or suppliers and on reporting channel change | Maintain listed reporting channels for suspected security events, including suspected credential or factor compromise, phishing or impersonation attempts including AI-assisted attempts, suspicious device or service behavior and supplier incident notices, and communicate them to applicable personnel and suppliers. Each report creates a restricted triage record with original receipt time, channel, reporter reference and reported scope, and enters the same triage and escalation path as detected alerts under PM-C12-02; unknown impact escalates. Reporter identity and report content are visible only to assigned responders. A report received outside a listed channel is still recorded and routed, and the channel gap is flagged. A report cannot be closed without a recorded disposition, and reclassification never resets the receipt time. Supplier notification obligations remain PM-C02-04, awareness content PM-C02-06, phishing blocking PM-C08-03, vulnerability report recording PM-C08-06, privacy complaints and conduct concerns PM-C16-05 and notice decisions PM-C12-04. | PM-V12-06: In isolated fixtures, a synthetic operator report of suspected factor compromise, a forwarded benign phishing indicator and a synthetic supplier incident notice each create a restricted triage record with original receipt time and reach the assigned triage role; a report with unknown impact escalates; a report received through an unlisted channel is recorded, routed and flags the channel gap; closing a report without a disposition is rejected; reclassification preserves the receipt time; an unassigned reader cannot see reporter identity. | Channel inventory and communication record, report records, routing, access decisions and disposition |
| PM-C12-07 — Restricted data exposure case handling | Security / privacy | At detection or report of restricted data in an unauthorized location | When restricted data, such as a payment data or sensitive authentication data marker, a secret or personal data, is detected or reported in an unauthorized store, log, cache, prompt record, derived index, artifact or repository, open a restricted case recording original detection time, detecting source, data class and each affected location and derivative. Restrict access to affected locations under PM-C12-03, trace the source and propagation path from recorded lineage, and remove or otherwise handle the data across originals and derivatives according to approved scope and applicable obligations. Record residual backup copies with their expiry rather than claiming premature erasure. Case updates append to history and never overwrite the original scope. Close the case only after verified absence in each affected active location, a restore reconciliation that does not reexpose the data, and redacted evidence; the restricted value is never copied into the case or its evidence. Ingress classification remains PM-C06-02, lineage PM-C06-06, discovery at rest PM-C06-07, derivative propagation PM-C06-08, retention and residual copies PM-C06-04, restore tombstones PM-C06-05, evidence redaction PM-C10-05, and privacy impact and notice duties PM-C16-05 and PM-C12-04. Use synthetic markers only; never introduce real payment or personal data. | PM-V12-07: In isolated fixtures, a synthetic restricted marker placed in a log, a cache and a derived index opens one restricted case with the original detection time and all three locations; access to the affected locations is restricted; the case cannot close while any location is unverified, or after restoring an older backup reexposes the marker; adding a newly found location preserves the original scope in history; residual backup copies are recorded with expiry, not reported erased; neither the case nor its evidence contains the marker value. | Case record, affected location population, access restriction, lineage trace, removal verification, restore reconciliation and redacted evidence |
| PM-C12-08 — Incident response procedure, roles and exercise | Incident owner / governance | At procedure or role change, at planned exercise and after a material incident or change | Version incident response procedures and runbooks for each applicable incident class, such as detected and reported security events, control failure, credential compromise, malware or phishing, and restricted data exposure, and link each to its enforcing workflow. Assign incident lead, triage, containment, communication and recovery roles to accountable humans with stated coverage; agents may execute bounded runbook steps but cannot hold or appoint these roles. Communicate material revisions to assigned responders and record acknowledgment of the current revision. Exercise each procedure at the approved cadence and after material change; each exercise or incident finding leads to a recorded procedure revision or a documented no-change decision with corrective work. Responder training remains PM-C02-06, evidence procedures PM-C10-08, general policy governance PM-C01-05, delegation PM-C01-04 and incident closure PM-C12-05. | PM-V12-08: A synthetic incident class without a current runbook; a triage or containment role that is unassigned, held by an agent or held by a person who has not acknowledged the current revision; an overdue exercise; and an exercise finding without a revision or no-change decision are each flagged; a walkthrough in an isolated fixture executes the current runbook steps and records revision, outcome and gaps. | Procedure and runbook revisions, role assignments and acknowledgments, exercise schedule, results and revision decisions |

### Incident detection and response reconciliation crosswalk

These rows supplement the earlier PM-C12 crosswalk rows; earlier links are retained.

| Subcontrol | Existing framework verification intents |
| --- | --- |
| PM-C12-02 | PM-VPCI-6-4-2, PM-VPCI-10-4-1-1, PM-VPCI-10-4-3, PM-VPCI-11-2-1, PM-VPCI-11-5-1, PM-VPCI-11-5-1-1, PM-VPCI-A3-2-6, PM-VPCI-A3-3-1, PM-VPCI-A3-5-1, PM-VSOC-CC4-1, PM-VSOC-CC6-8, PM-VISO-A-8-7, PM-VISO-A-8-16 |
| PM-C12-03 | PM-VPCI-A1-2-2 |
| PM-C12-05 | PM-VPCI-10-4-3 |
| PM-C12-06 | PM-VPCI-5-4-1, PM-VPCI-8-3-8, PM-VSOC-CC2-2, PM-VSOC-P6-5, PM-VISO-7-3 |
| PM-C12-07 | PM-VPCI-3-2-1, PM-VPCI-3-3-1, PM-VPCI-6-5-5, PM-VSOC-P6-3 |
| PM-C12-08 | PM-VPCI-5-1-1, PM-VPCI-10-1-1, PM-VPCI-10-1-2, PM-VISO-A-5-37 |

### Incident detection and response pair dispositions

Each row records the disposition of one previously uncovered PM-C12 parent pair. A pair is recorded as a new subcontrol disposition when any of its links is to PM-C12-06, PM-C12-07 or PM-C12-08. Conditional and historical source conditions in PM-40, PM-41 and PM-42 are unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VPCI-2-3-2 | Unresolved | — | Compromise-triggered shared key replacement is PM-C07-05; PM-V12-03 revokes an individually scoped credential, and the shared wireless key condition is unconfirmed |
| PM-VPCI-3-2-1 | New subcontrol | PM-C12-07 | Accidental exposure containment portion: removal verified across affected stores with restore reconciliation; retention, disposal cadence and deletion remain PM-C06-04 and PM-C06-05 |
| PM-VPCI-3-3-1 | New subcontrol | PM-C12-07 | Quarantine of affected access, removal through incident handling, cleanup and restore with redacted evidence; rejection before durable writes remains PM-C06-02 |
| PM-VPCI-3-3-1-1 | Unresolved | — | Row test exercises prevention at ingress and absence in derived stores, which is PM-C06-02 and PM-C06-03; no exposure response element |
| PM-VPCI-3-3-1-2 | Unresolved | — | Row test exercises contextual denial and log absence, which is PM-C06-02; no exposure response element |
| PM-VPCI-3-3-1-3 | Unresolved | — | Row test exercises denial before persistence including crash and retry paths, which is PM-C06-02; no exposure response element |
| PM-VPCI-3-3-2 | Unresolved | — | Conditional pre-authorization storage not enabled; row test confirms absence of a store and scope gate, no response element |
| PM-VPCI-3-7-5 | Unresolved | — | Key replacement, decrypt-only retirement and destruction are PM-C07-05 and PM-C07-08; PM-V12-03 revokes credentials, not key versions |
| PM-VPCI-5-1-1 | New subcontrol | PM-C12-08 | Incident procedure portion: versioned runbook, acknowledgment and walkthrough; malware and phishing procedures remain unresolved for PM-C08 and policy governance is PM-C01-05 |
| PM-VPCI-5-2-2 | Unresolved | — | Artifact detection and quarantine are PM-C08-03; row test has no response routing element |
| PM-VPCI-5-3-5 | Unresolved | — | Unauthorized disable denial and exception expiry are PM-C05-05 and PM-C08-07; no PM-C12 element in the row test |
| PM-VPCI-5-4-1 | New subcontrol | PM-C12-06 | Report and escalation portion: a benign phishing indicator reported through an authorized channel reaches triage; detection and blocking remain PM-C08-03 |
| PM-VPCI-6-3-1 | Unresolved | — | Advisory matching and ranking are PM-C08-06 and PM-C08-04; no incident element in the row test |
| PM-VPCI-6-3-3 | Unresolved | — | Patch deadlines and overdue escalation are PM-C08-04; no incident element in the row test |
| PM-VPCI-6-4-2 | Linked | PM-C12-02 | Alert-only web protection detections route to triage; protection layer and bypass remain PM-C03-03; public-facing web application condition retained; immediacy not measured (see open question) |
| PM-VPCI-6-5-5 | New subcontrol | PM-C12-07 | Redacted incident evidence for accidental exposure; synthetic-only data and ingress denial remain PM-C06-02 |
| PM-VPCI-7-2-4 | Unresolved | — | Access review population and correction are PM-C05-06; no PM-C12 element in the row (see open question) |
| PM-VPCI-7-2-5-1 | Unresolved | — | Workload account review cadence and correction are PM-C02-03 and PM-C05-06; no PM-C12 element in the row |
| PM-VPCI-8-2-2 | Unresolved | — | Shared access exception and attributable emergency access are PM-C05-05; no incident element |
| PM-VPCI-8-2-5 | Unresolved | — | Termination revocation is PM-C05-06; offboarding is not incident containment |
| PM-VPCI-8-2-7 | Unresolved | — | Vendor access windows are PM-C05; anomalous activity alert generation is PM-C10-06 and the row test stops at alert generation; third-party remote access condition retained |
| PM-VPCI-8-3-3 | Unresolved | — | Identity-verified factor recovery and owner notice are PM-C05-04; an account-owner notice is not an incident notification |
| PM-VPCI-8-3-4 | Unresolved | — | Lockout and abuse monitoring are PM-C05-04; no triage element in the row test |
| PM-VPCI-8-3-8 | New subcontrol | PM-C12-06 | Reporting flow for suspected factor compromise; guidance content and acknowledgment remain PM-C02-06 |
| PM-VPCI-8-3-9 | Unresolved | — | Password-only risk enforcement or rotation is PM-C05-04; password-only condition retained; no PM-C12 element |
| PM-VPCI-8-3-10-1 | Unresolved | — | Customer password-only risk enforcement is PM-C05-04; service-provider condition retained; no PM-C12 element |
| PM-VPCI-8-5-1 | Unresolved | — | MFA replay and exception expiry are PM-C05-04 and PM-C05-05; no PM-C12 element |
| PM-VPCI-8-6-1 | Unresolved | — | Interactive service account denial and controlled emergency access are PM-C05-05; no incident element |
| PM-VPCI-8-6-3 | Unresolved | — | Workload password rotation and missed rotation alert are PM-C07-05 and PM-C02-03; the row test has no compromise scenario |
| PM-VPCI-9-4-6 | Unresolved | — | Hard-copy staging and disposal are PM-C14-04 and PM-C06-04; no PM-C12 element |
| PM-VPCI-9-4-7 | Unresolved | — | Media sanitization is PM-C14-04 and PM-C07-08; no PM-C12 element |
| PM-VPCI-9-5-1 | Unresolved | — | Card-present POI scope not enabled; incident exercise applies only if enabled |
| PM-VPCI-9-5-1-2 | Unresolved | — | Conditional POI scope not enabled; suspicious device quarantine has no PM-C12 test |
| PM-VPCI-9-5-1-3 | Unresolved | — | Conditional POI scope not enabled; personnel reporting would use PM-C12-06 if enabled, but training content is PM-C02-06 |
| PM-VPCI-10-1-1 | New subcontrol | PM-C12-08 | Control-failure response procedure portion: current revision and responder acknowledgment; logging and retention procedures remain PM-C10-08 |
| PM-VPCI-10-1-2 | New subcontrol | PM-C12-08 | Alert triage and recovery role portion: assigned human roles with acknowledgment; ingestion, review, retention and time roles remain PM-C10-08 and PM-C01-04 |
| PM-VPCI-10-2-1-4 | Unresolved | — | Failed authentication and authorization events are PM-C10-02; no PM-C12 element |
| PM-VPCI-10-2-1-6 | Unresolved | — | Independent alert on source stop is PM-C10-07 and PM-C10-06; the row test stops at alert generation |
| PM-VPCI-10-3-4 | Unresolved | — | Tamper detection is PM-C10-04; the row test stops at alert generation |
| PM-VPCI-10-4-1 | Unresolved | — | Daily review coverage and missed-review escalation are PM-C10-06; no incident triage element distinct from the review |
| PM-VPCI-10-4-1-1 | Linked | PM-C12-02 | Triage portion: automated anomaly alerts reach accountable triage and model assistance cannot suppress them; detection remains PM-C10-06 |
| PM-VPCI-10-4-2-1 | Unresolved | — | Risk-derived review cadence and overdue escalation are PM-C02-03 and PM-C10-06; no PM-C12 element |
| PM-VPCI-10-4-3 | Linked | PM-C12-02, PM-C12-05 | Anomalies are triaged and classified, including false positives, and the case stays open without corrective evidence; signal routing remains PM-C15-07 |
| PM-VPCI-10-6-3 | Unresolved | — | Time setting restriction and change review are PM-C05 and PM-C10-07; no PM-C12 element |
| PM-VPCI-11-2-1 | Linked | PM-C12-02 | Unauthorized wireless detection alert routes to an operator; discovery schedule remains PM-C11-06; physical network condition retained |
| PM-VPCI-11-4-4 | Unresolved | — | Risk-ranked correction and repeat testing are PM-C08-04 and PM-C11-05; no incident element |
| PM-VPCI-11-5-1 | Linked | PM-C12-02 | Response routing portion: benign intrusion alert fixture reaches triage; sensor coverage and health remain PM-C03-07; network detection condition retained |
| PM-VPCI-11-5-1-1 | Linked | PM-C12-02 | Response routing portion: benign suspicious egress alert reaches triage; detection remains PM-C03-07; service-provider condition retained |
| PM-VPCI-11-5-2 | Unresolved | — | Critical file change detection is PM-C04-04 and PM-C10-04; the row test stops at detection and authorized change handling |
| PM-VPCI-11-6-1 | Unresolved | — | Payment-page condition not enabled |
| PM-VPCI-12-6-1 | Unresolved | — | Awareness programme is PM-C02-06; no PM-C12 element |
| PM-VPCI-12-6-2 | Unresolved | — | Awareness programme review is PM-C02-06; no PM-C12 element |
| PM-VPCI-12-6-3 | Unresolved | — | Training and acknowledgment dates are PM-C02-06; no PM-C12 element |
| PM-VPCI-12-6-3-1 | Unresolved | — | Phishing and impersonation training content is PM-C02-06; the row test exercises course scenarios, not report intake (see open question) |
| PM-VPCI-12-6-3-2 | Unresolved | — | Acceptable-use training is PM-C02-06; no PM-C12 element |
| PM-VPCI-A1-2-2 | Linked | PM-C12-03 | Evidence preservation and tenant-isolated response portion; timely approved export to the tenant remains PM-C10-05; multi-tenant service provider condition retained |
| PM-VPCI-A3-2-6 | Linked | PM-C12-02 | Alert routing portion: a blocked export alert reaches triage; enforcement remains PM-C06-03 and PM-C03-03; designation condition retained |
| PM-VPCI-A3-3-1 | Linked | PM-C12-02 | Triage portion: injected control failures reach triage; liveness and gate remain PM-C10-07 and family health controls; designation condition retained |
| PM-VPCI-A3-5-1 | Linked | PM-C12-02 | Case handling portion: anomalous events reach accountable responders; correlation remains PM-C10-06; designation condition retained; timeliness not measured (see open question) |
| PM-VSOC-CC1-1 | Unresolved | — | Conduct concern intake and correction were assigned to PM-C16-05 and PM-C01-05; not a security event report (see open question) |
| PM-VSOC-CC1-5 | Unresolved | — | Accountability and gate-bypass denial are PM-C01-04 and PM-C09-02; no PM-C12 element |
| PM-VSOC-CC2-2 | New subcontrol | PM-C12-06 | Security report routing portion: a report through an authorized channel reaches the assigned role with restricted reporter identity; policy communication remains PM-C01-05 and PM-C10-08 |
| PM-VSOC-CC4-1 | Linked | PM-C12-02 | Follow-up portion: an injected control failure reaches triage; evaluation population remains PM-C10-03 and PM-C11 |
| PM-VSOC-CC4-2 | Unresolved | — | Deficiency tracking to independent acceptance is PM-C01-06 and PM-C11-05 |
| PM-VSOC-CC5-3 | Unresolved | — | Procedure execution population is PM-C01-05 and PM-C10-03; no incident-specific procedure in the row test |
| PM-VSOC-CC6-8 | Linked | PM-C12-02 | Response portion: a detected suspicious artifact alert reaches triage; detection, quarantine and install restriction remain PM-C08-03 and PM-C09-03 |
| PM-VSOC-CC9-1 | Unresolved | — | Disruption scenarios and measured recovery are PM-C13-04 and PM-C17-04; no PM-C12 test of key operator loss |
| PM-VSOC-C1-2 | Unresolved | — | Confidential disposal is PM-C06-04 and PM-C14-04; no PM-C12 element |
| PM-VSOC-P4-3 | Unresolved | — | Deletion across derivatives and restore is PM-C06-08 and PM-C06-05; no PM-C12 element |
| PM-VSOC-P6-3 | New subcontrol | PM-C12-07 | Disclosure case portion: case creation, affected scope, appended updates and restricted access; privacy impact assessment remains PM-C16-05 |
| PM-VSOC-P6-5 | New subcontrol | PM-C12-06 | Supplier incident notice receipt and escalation; contractual notification obligation remains PM-C02-04 and privacy assessment PM-C16-05 |
| PM-VSOC-P8-1 | Unresolved | — | Complaint intake, resolution and privacy monitoring are PM-C16-05 |
| PM-VISO-7-3 | New subcontrol | PM-C12-06 | Harmless reporting scenario portion; awareness content and evidence remain PM-C02-06 |
| PM-VISO-9-2-2 | Unresolved | — | Audit programme is PM-C01-06 and PM-C11-06 |
| PM-VISO-9-3-2 | Unresolved | — | Management review inputs are PM-C01-05; no PM-C12 test supplies incident inputs to the review packet |
| PM-VISO-9-3-3 | Unresolved | — | Management review decisions and follow-up are PM-C01-05 |
| PM-VISO-10-1 | Unresolved | — | Improvement outcome measurement is PM-C01-05 and PM-C01-07; PM-V12-05 tests incident closure, not improvement outcome |
| PM-VISO-A-5-22 | Unresolved | — | Supplier service review is PM-C02-05; the row test exercises expired evidence only, not supplier incident intake |
| PM-VISO-A-5-29 | Unresolved | — | Safeguards during disruption are PM-C13-04 and PM-C13-05; no PM-C12 element |
| PM-VISO-A-5-36 | Unresolved | — | Adherence sampling and corrective closure are PM-C01-06; the periodic adherence sampling gap remains explicit |
| PM-VISO-A-5-37 | New subcontrol | PM-C12-08 | Incident runbook portion: isolated walkthrough records revision, outcome and gaps; build and deployment procedures remain PM-C09-07 and backup procedures PM-C13 |
| PM-VISO-A-6-3 | Unresolved | — | Competence assessment is PM-C02-06; the row test assesses understanding, not report intake |
| PM-VISO-A-8-7 | Linked | PM-C12-02 | Response tracking portion: a detected test fixture alert reaches triage; detection, quarantine and remediation remain PM-C08-03 |
| PM-VISO-A-8-15 | Unresolved | — | Event collection, integrity and missing-log alerts are PM-C10-02 to PM-C10-07; no triage element |
| PM-VISO-A-8-16 | Linked | PM-C12-02 | Classification and escalation of benign anomalies and telemetry interruption; detection remains PM-C10-06, PM-C15-07 and PM-C03-07 |
| PM-VISO-A-8-34 | Unresolved | — | Audit test authorization, scope and stop criteria are PM-C11 and PM-C03-05; no PM-C12 element |

Open questions for independent review: (1) Confirm the PM-C12-06 boundary against PM-C16-05 for privacy complaints and conduct concerns, PM-C08-06 for privately reported vulnerabilities and PM-C02-04 for supplier notification obligations; decide whether SOC 2 CC1.1 conduct concerns should use the same intake, and whether already covered PCI A1.2.3 and ISO A.6.8 should also link PM-C12-06. They were not linked in this batch because they were not uncovered pairs. (2) PCI 12.10.7 and A3.2.5.2 are linked to PM-C12-03, whose test exercises credential revocation only; decide whether those pairs should also link PM-C12-07 before they are relied on, and confirm residual backup copy handling with PM-C06-04 and PM-C13-06. (3) PCI 12.10.1, 12.10.2 and 12.10.6 and ISO A.5.24 are linked to PM-C12-02, PM-C12-05 and PM-C10-08, but no linked test exercises plan revision, role assignment or exercise cadence; decide whether they should also link PM-C12-08, and where 24-hour response coverage for 12.10.3 is tested. (4) PM-V12-02 does not measure the time from alert to triage; PCI 6.4.2 requires immediate investigation and A3.5.1 timely handling. Decide whether a measured routing deadline must be added to PM-V12-02 before those links are relied on. (5) Many unresolved pairs carry a PM-C12-01 parent reference on rows whose assertions and tests contain no incident response element, including PCI 7.2.4, 7.2.5.1, 8.2.2, 8.2.5, 8.3.3, 8.3.4, 8.3.9, 8.3.10.1, 8.5.1, 9.4.6, 9.4.7, 10.2.1.4, 10.4.2.1, 10.6.3 and 12.6.1 to 12.6.3.2 and SOC 2 C1.2 and P4.3; separately, PCI 8.2.7, 10.2.1.6, 10.3.4 and 11.5.2 require alert generation but not routing. Decide whether those parent references are erroneous or imply an untested routing obligation. Any parent correction requires a recorded matrix revision and preservation of the original reference history.

## Resource and capacity family semantic reconciliation

2026-12-24, proposed and unreviewed. Reconciled the single PM-C17 parent pair that lacked a narrower link at baseline `e46df79` against the draft requirement assertion, source condition and planned verification of the framework row, and the assertion and test of each existing PM-C17 subcontrol. ISO/IEC 27001 clause 5.1 asks for accountable leadership, resource allocation, security objectives and integration with routine engineering, with review of actual results and corrective decisions; PM-VISO-5-1 inspects management decisions, allocated resources and follow-up evidence and separates project ownership from independent assurance. PM-C17-02 to PM-C17-05 test technical budgets, backpressure, capacity measurement and resource health. PM-V17-04 rejects capacity claims and scale-out decisions without measurement data, but it tests no management decision, allocated management system resource, follow-up or independence. Management review and resource decisions are already PM-C01-05, and resource planning against assigned capacity is PM-C01-07. PM-C01-07 explicitly assigns technical capacity to PM-C17-04. A new PM-C17 subcontrol would duplicate PM-C01-07, so no link or subcontrol is added. The pair remains unresolved and the gap stays visible. No acceptance, applicability decision or normative compliance claim is made.

### Resource and capacity pair dispositions

Each row records the disposition of one previously uncovered PM-C17 parent pair. Earlier PM-C17 crosswalk rows are retained unchanged.

| Framework intent | Disposition | Narrower control | Rationale |
| --- | --- | --- | --- |
| PM-VISO-5-1 | Unresolved | — | Leadership commitment and resource decisions are PM-C01-05 and PM-C01-07; PM-V17-04 tests technical capacity measurement, not management decisions, follow-up or independence |

Open questions for independent review: (1) Decide whether the PM-C17-01 parent reference on ISO 5.1 is intended. The reference may come only from the shared term "resource allocation" rather than from a leadership obligation. Any parent correction requires a recorded matrix revision and preservation of the original reference history. (2) If the reference is retained, decide whether the PM-C17-04 owner-reviewed capacity thresholds and decision should become a defined input to the PM-C01-05 management review packet. Record that input as a PM-C01-05 assertion with a test, not as a PM-C17 link. (3) The earlier links from PM-C17-04 to ISO 6.2, 7.1 and 9.1 were not part of this batch. The PM-C01 reconciliation linked 6.2 and 7.1 to PM-C01-07 and assigns technical capacity to PM-C17-04. Confirm that the PM-C17-04 links are limited to the technical capacity portion of those rows.

## Evidence record and lifecycle

Persist a versioned control assessment record and immutable evidence references: framework/version/requirement, formal applicability and rationale, baseline relevance and risk rationale, scope, control design/revision, actual accountable owner, responsibility split, ADR and implementation reference, verification ID and criteria, trigger/cadence, expected event population, observed timestamp and actor, result (pass/fail/missing/not run), artifact digest, evidence classification/location/retention, reviewer, corrective action, exception authority and expiry. Do not infer success from absent evidence. Store confidential evidence in authorized project systems, not public Git. Use existing CI artifacts and operational records; retain integrity and independently verify completeness. Only an authorized independent reviewer and accountable human can close a finding; an AI-generated recommendation alone cannot.

## Scope assessment records

| Profile | Formal applicability | Mandatory baseline | Activation condition |
| --- | --- | --- | --- |
| Solo local development | Pending actual activities and agreements | All relevant safeguards; no real payment data | Confirm local device, repo, model, runner and data scope |
| Solo OCI development | Pending tenancy, activities and dependencies | Same safeguards; synthetic or approved non-sensitive fixtures | Verify free eligibility, provider responsibility, network, secrets, backup and evidence |
| Team/Enterprise or client project | Pending deployment and client obligations | Same safeguards with scoped memberships and external dependency assurance | Confirm service boundary, commitments, CDE influence, ISMS and lawful processing as appropriate |
| CDE-influencing work | Requires specific PCI scoping; absence of PAN storage does not exclude influence | Explicit authorization, isolated execution, restricted model/data access and protected publication | Do not enable until applicable requirements, supplier obligations and independent scope/control verification are established |

## Authoritative reference access

- PCI SSC [document library](https://www.pcisecuritystandards.org/document_library/) confirms v4.0.1, June 2024. Direct official PDF link did not open in the review tool; a [readable PCI SSC edition copy](https://www.middlebury.edu/sites/default/files/2025-01/PCI-DSS-v4_0_1.pdf) hosted by Middlebury College was retrieved and cover/version checked. Full individual reconciliation remains pending; see [PM-46](REMEDIATION_BLOCKERS.md).
- AICPA [2017 Trust Services Criteria, 2022 revised points of focus](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022) is confirmed; full download requires account access. Obtain authorized TSC and applicable Description Criteria.
- ISO [27001:2022](https://www.iso.org/standard/27001) and [Amd 1:2024](https://www.iso.org/standard/88435.html) confirmed published. Licensed normative clauses and Annex A remain unavailable for full verification. Obtain authorized text and applicable ISO/IEC 27002 guidance.

The existing matrix IDs and mappings are provisional, not authoritative inventories. Never mark a formal applicability exclusion or verified requirement from an unchecked row. No affected ADR approval until source reconciliation and required control design are complete.

## Individual requirement reconciliation progress

The planned inventories now contain 280 PCI DSS drafts (including 30 Appendix A rows and three historical IDs), 61 SOC 2 drafts and 123 ISO/IEC 27001 drafts (30 leaf clauses and 93 Annex A controls). See [RM-08 cross-framework consolidation](reviews/2026-12-20-rm08-control-design.md#cross-framework-consolidation--author-level-structural-review) for the author-level structural checks, control-family link counts, each open finding's treatment and unresolved dependencies. All 464 verification intents remain unexecuted; source locators, normative completeness, actual applicability, ownership, narrower tests and independent acceptance remain pending. Reuse evidence only where its scope, assertions, revision and period match. PM-47 and PM-48 supply deterministic scanner and rule decision contracts, not proof of enforcement.

## Static audit and coverage gap worklist

The [2026-12-21 static audit](reviews/2026-12-21-static-control-audit.md) verifies the repository inventory, 464 unique framework IDs, 91 control and test IDs, and 388 narrower links. All 17 families have initial designs; 206 framework rows lack any narrower link and 1,168 of 1,509 parent pairs still lack a narrower link. The explicit worklist is preserved in the audit record. Continue semantic mapping and source/condition reconciliation rather than treating family coverage as complete compliance.

2026-12-21 follow-up: reviewed draft requirement assertions against existing narrower controls for all previously unlinked SOC 2 and ISO rows and seven PCI audit-event rows. Added 87 targeted links. Revalidated all 475 unique links against the 464 existing verification rows and their parent families. Coverage: 304/464 rows, 423/1509 parent pairs; 160 rows and 1086 parent pairs remain. These are draft semantic mappings and structural checks, not source or runtime verification. Historical source inspection statements have not been independently reproduced; treat them as provisional, including national adoption references. International ISO/IEC remains the baseline. No new source access, independent acceptance or runtime tests claimed.

2026-12-21 follow-up: assigned initial narrower-control links for all 160 previously unlinked PCI draft rows based on their existing design assertions. Added 161 links. All 464 framework rows now have at least one narrower-control link; 636 unique links cover 584/1509 parent-family pairs, leaving 925 parent pairs without narrower coverage. Historical and conditional PCI rows retain their original disposition; a crosswalk link neither activates a historical requirement nor authorizes an excluded feature. All link identifiers and parent compatibility were revalidated. This is an initial draft crosswalk, not a complete semantic or normative validation, implemented control, or executed test. Remaining pairs require actual design review and source/scope reconciliation; do not mechanically generate links simply to eliminate gaps.

2026-12-21: reconciled all 125 remaining audit-family parent pairs against existing draft requirement assertions. Added PM-C10-08 for procedure/accountability evidence governance where existing event-specific controls were insufficient. All 168 PM-C10 pairs now have initial narrower coverage; 75 subcontrols, 761 links, 709/1509 covered parent pairs; 800 remain. This is a draft design reconciliation and structural validation, not full normative review, actual applicability or executed controls.

2026-12-22, proposed and unreviewed: reconciled all 97 previously uncovered PM-C05 parent pairs ([identity family semantic reconciliation](#identity-family-semantic-reconciliation)). 46 pairs linked to existing PM-C05 subcontrols (47 links), 14 pairs linked to three new subcontrols PM-C05-07 to PM-C05-09, and 37 pairs left unresolved with recorded reasons. Structural validation reports zero errors; 78 subcontrols, 822 links, 769/1509 covered parent pairs; 740 remain, of which 37 are PM-C05. Independent semantic review is required before any link is relied on.

2026-12-22, proposed and unreviewed: reconciled all 55 previously uncovered PM-C03 parent pairs ([network and execution boundary family semantic reconciliation](#network-and-execution-boundary-family-semantic-reconciliation)). 12 pairs linked to existing PM-C03 subcontrols, 8 pairs linked to two new subcontrols PM-C03-06 and PM-C03-07, and 35 pairs left unresolved with recorded reasons. Structural validation reports zero errors; 80 subcontrols, 842 links, 789/1509 covered parent pairs; 720 remain, of which 35 are PM-C03. Independent semantic review is required before any link is relied on.

2026-12-22, proposed and unreviewed: reconciled all 33 previously uncovered PM-C15 parent pairs ([governed workflow family semantic reconciliation](#governed-workflow-family-semantic-reconciliation)). 8 pairs linked to existing PM-C15 subcontrols (10 links), 6 pairs linked to two new subcontrols PM-C15-07 and PM-C15-08, and 19 pairs left unresolved with recorded reasons. Structural validation reports zero errors; 82 subcontrols, 858 links, 803/1509 covered parent pairs; 706 remain, of which 19 are PM-C15. Independent semantic review is required before any link is relied on.

2026-12-22, proposed and unreviewed: reconciled all 80 previously uncovered PM-C06 parent pairs ([data protection and lifecycle family semantic reconciliation](#data-protection-and-lifecycle-family-semantic-reconciliation)). 16 pairs linked to existing PM-C06 subcontrols (16 links), 13 pairs linked to three new subcontrols PM-C06-06 to PM-C06-08 (19 links, including 5 to existing subcontrols), and 51 pairs left unresolved with recorded reasons. Structural validation reports zero errors; 85 subcontrols, 893 links, 832/1509 covered parent pairs; 677 remain, of which 51 are PM-C06. Independent semantic review is required before any link is relied on.

2026-12-22, proposed and unreviewed: reconciled all 49 previously uncovered PM-C09 parent pairs ([software change and release family semantic reconciliation](#software-change-and-release-family-semantic-reconciliation)). 10 pairs linked to existing PM-C09 subcontrols (11 links), 14 pairs linked to two new subcontrols PM-C09-06 and PM-C09-07 (14 links), and 25 pairs left unresolved with recorded reasons. Structural validation reports zero errors; 87 subcontrols, 918 links, 856/1509 covered parent pairs; 653 remain, of which 25 are PM-C09. Independent semantic review is required before any link is relied on.

2026-12-22, proposed and unreviewed: reconciled all 67 previously uncovered PM-C02 parent pairs ([risk, supplier and competence family semantic reconciliation](#risk-supplier-and-competence-family-semantic-reconciliation)). 6 pairs linked to existing PM-C02 subcontrols (7 links), 4 pairs linked to one new subcontrol PM-C02-07 (4 links), and 57 pairs left unresolved with recorded reasons; most unresolved pairs are policy, leadership and accountability rows whose assertions match PM-C01 subcontrols. Structural validation reports zero errors; 88 subcontrols, 929 links, 866/1509 covered parent pairs; 643 remain, of which 57 are PM-C02. Independent semantic review is required before any link is relied on.

2026-12-22, proposed and unreviewed: reconciled all 55 previously uncovered PM-C11 parent pairs ([assurance and testing family semantic reconciliation](#assurance-and-testing-family-semantic-reconciliation)). 18 pairs linked to existing PM-C11 subcontrols (19 links), 10 pairs linked to one new subcontrol PM-C11-06 (13 links, including 3 to existing PM-C11-05), and 27 pairs left unresolved with recorded reasons; most unresolved pairs are governance, competence, recovery, privacy and identity rows whose assertions match other families. Structural validation reports zero errors; 89 subcontrols, 961 links, 894/1509 covered parent pairs; 615 remain, of which 27 are PM-C11. Independent semantic review is required before any link is relied on.

2026-12-22, proposed and unreviewed: reconciled all 22 previously uncovered PM-C16 parent pairs ([privacy and personal data family semantic reconciliation](#privacy-and-personal-data-family-semantic-reconciliation)). 4 pairs linked to existing PM-C16 subcontrols (4 links), 3 pairs linked to one new subcontrol PM-C16-06 (3 links), and 15 pairs left unresolved with recorded reasons; most unresolved pairs are risk, communication, supplier, personnel, classification and masking rows whose assertions match other families. Structural validation reports zero errors; 90 subcontrols, 968 links, 901/1509 covered parent pairs; 608 remain, of which 15 are PM-C16. Independent semantic review is required before any link is relied on.

2026-12-22, proposed and unreviewed: reconciled all 34 previously uncovered PM-C01 parent pairs ([scope, governance and accountability family semantic reconciliation](#scope-governance-and-accountability-family-semantic-reconciliation)). 7 pairs linked to existing PM-C01 subcontrols (7 links), 4 pairs linked to one new subcontrol PM-C01-07 (4 links), and 23 pairs left unresolved with recorded reasons; most unresolved pairs are cryptography, anti-malware, development, change, supplier, privacy, competence, incident, procedure and architecture rows whose assertions match other families. Structural validation reports zero errors; 91 subcontrols, 979 links, 912/1509 covered parent pairs; 597 remain, of which 23 are PM-C01. Independent semantic review is required before any link is relied on.

2026-12-22, proposed and unreviewed: reconciled all 27 previously uncovered PM-C13 parent pairs ([backup and recovery family semantic reconciliation](#backup-and-recovery-family-semantic-reconciliation)). 8 pairs linked to existing PM-C13 subcontrols (8 links), 5 pairs linked to one new subcontrol PM-C13-06 (6 links, including 1 to existing PM-C13-04), and 14 pairs left unresolved with recorded reasons; most unresolved pairs are incident plan, responder, alert routing, competence, documentation and equipment rows whose assertions match other families. Structural validation reports zero errors; 92 subcontrols, 993 links, 925/1509 covered parent pairs; 584 remain, of which 14 are PM-C13. Independent semantic review is required before any link is relied on.

2026-12-23, proposed and unreviewed: reconciled all 31 previously uncovered PM-C14 parent pairs ([physical, device and media family semantic reconciliation](#physical-device-and-media-family-semantic-reconciliation)). 8 pairs linked to existing PM-C14 subcontrols (9 links), 8 pairs linked to two new subcontrols PM-C14-06 and PM-C14-07 (8 links), and 15 pairs left unresolved with recorded reasons; most unresolved pairs are wireless, conditional point-of-interaction, procedure, console lock, media inventory and control health rows whose assertions match other families or whose conditions are not enabled. Structural validation reports zero errors; 94 subcontrols, 1010 links, 941/1509 covered parent pairs; 568 remain, of which 15 are PM-C14. Independent semantic review is required before any link is relied on.

2026-12-23, proposed and unreviewed: reconciled all 52 previously uncovered PM-C04 parent pairs ([configuration and component inventory family semantic reconciliation](#configuration-and-component-inventory-family-semantic-reconciliation)). 7 pairs linked to existing PM-C04 subcontrols (7 links), 6 pairs linked to one new subcontrol PM-C04-06 (6 links), and 39 pairs left unresolved with recorded reasons; most unresolved pairs are scope, risk, physical, time, logging health, conditional and capacity rows whose assertions match other families or whose conditions are not enabled. Structural validation reports zero errors; 95 subcontrols, 1023 links, 954/1509 covered parent pairs; 555 remain, of which 39 are PM-C04. Independent semantic review is required before any link is relied on.

2026-12-23, proposed and unreviewed: reconciled all 72 previously uncovered PM-C07 parent pairs ([cryptography and key lifecycle family semantic reconciliation](#cryptography-and-key-lifecycle-family-semantic-reconciliation)). 3 pairs linked to existing PM-C07 subcontrols (3 links), 12 pairs linked to three new subcontrols PM-C07-06 to PM-C07-08 (14 links, including 2 to existing PM-C07-02 and PM-C07-03), and 57 pairs left unresolved with recorded reasons; most unresolved pairs are authentication, policy, accountability, supplier, retention, deletion, logging and conditional payment rows whose assertions match other families or whose conditions are not enabled. Structural validation reports zero errors; 98 subcontrols, 1040 links, 969/1509 covered parent pairs; 540 remain, of which 57 are PM-C07. Independent semantic review is required before any link is relied on.

2026-12-23, proposed and unreviewed: reconciled all 39 previously uncovered PM-C08 parent pairs ([threat exposure and malware family semantic reconciliation](#threat-exposure-and-malware-family-semantic-reconciliation)). 1 pair linked to existing PM-C08 subcontrols (1 link), 11 pairs linked to two new subcontrols PM-C08-06 and PM-C08-07 (12 links, including 1 to existing PM-C08-02), and 27 pairs left unresolved with recorded reasons; most unresolved pairs are procedure, accountability, review, monitoring, network detection, technology review and conditional payment rows whose assertions match other families or whose conditions are not enabled. Structural validation reports zero errors; 100 subcontrols, 1053 links, 981/1509 covered parent pairs; 528 remain, of which 27 are PM-C08. Independent semantic review is required before any link is relied on.

2026-12-23, proposed and unreviewed: reconciled all 86 previously uncovered PM-C12 parent pairs ([incident detection and response family semantic reconciliation](#incident-detection-and-response-family-semantic-reconciliation)). 14 pairs linked to existing PM-C12 subcontrols (15 links), 13 pairs linked to three new subcontrols PM-C12-06 to PM-C12-08 (13 links), and 59 pairs left unresolved with recorded reasons; most unresolved pairs are identity, logging, awareness, vulnerability, media, governance and conditional payment rows whose assertions and tests contain no incident response element or whose conditions are not enabled. Structural validation reports zero errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, of which 59 are PM-C12. Independent semantic review is required before any link is relied on.

2026-12-24, proposed and unreviewed: reconciled the single previously uncovered PM-C17 parent pair ([resource and capacity family semantic reconciliation](#resource-and-capacity-family-semantic-reconciliation)). No pair was linked to an existing subcontrol and no new subcontrol was added. ISO 5.1 is left unresolved because its leadership and resource decision assertions match PM-C01-05 and PM-C01-07, not a PM-C17 test. Structural validation reports zero errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, of which 1 is PM-C17. Independent semantic review is required before the disposition is relied on.

2026-12-24, proposed and unreviewed: applied the recorded PM-C05 review corrections ([identity correction pass](#identity-correction-pass)). Tightened PM-V05-02, PM-V05-03, PM-V05-05, PM-V05-06 and PM-V05-07 so existing links fit the linked rows' planned verification; marked PCI 6.2.3.1 as a partial link; confirmed PCI 3.7.6 remains unresolved. No link added or removed. Structural validation reports zero errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, of which 37 are PM-C05. Independent semantic review is required before any link is relied on.

2026-12-24, proposed and unreviewed: applied the recorded PM-C03 review corrections ([network and execution boundary correction pass](#network-and-execution-boundary-correction-pass)). Tightened the PM-C03-07 contract and PM-V03-07 with detection content currency, unavailable or failed content update and covert outbound channel cases, so the existing PCI 11.5.1 and 11.5.1.1 links fit those rows' planned verification; confirmed PCI 6.2.4, 7.2.1, 7.3.3 and 10.6.2 remain unresolved for PM-C03. No link added or removed. Structural validation reports zero errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, of which 35 are PM-C03. Independent semantic review is required before any link is relied on.

2026-12-24, proposed and unreviewed: reviewed the recorded PM-C15 corrections ([governed workflow correction pass](#governed-workflow-correction-pass)). Both requests naming PM-C15 were already satisfied by the first pass; no recorded comment asks for a change to a PM-C15 subcontrol, link, assertion or test. No link added or removed and no pass condition changed. Structural validation reports zero errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, of which 19 are PM-C15. Independent semantic review is required before any link is relied on.

2026-12-24, proposed and unreviewed: reviewed the recorded PM-C06 corrections ([data protection correction pass](#data-protection-correction-pass)). The request to reconcile all PM-C06 pairs was already satisfied by the first pass, and the retention and hold ownership boundary stated in the PM-C13 review already matches PM-C06-04 and PM-C13-06; no recorded comment asks for a change to a PM-C06 subcontrol, link, assertion or test. No link added or removed and no pass condition changed. Structural validation reports zero errors; 103 subcontrols, 1081 links, 1008/1509 covered parent pairs; 501 remain, of which 51 are PM-C06. Independent semantic review is required before any link is relied on.

## Acceptance criteria

- [ ] Reconcile exact requirement IDs, conditions and verification procedures from authorized text; add omitted IDs and remove erroneous entries with history.
- [ ] Complete scope-specific formal applicability and baseline relevance; approve required control decomposition, actual owners and test criteria.
- [ ] Qualify selected technologies and existing external services against each required control.
- [ ] Execute verification cases and preserve evidence; independently review and obtain human acceptance.

## Related documentation

[Control register](CONTROL_REGISTER.md), [Compliance](COMPLIANCE.md), [PCI matrix](PCI_DSS_IMPLEMENTATION_MATRIX.md), [SOC 2 matrix](SOC2_IMPLEMENTATION_MATRIX.md), [ISO matrix](ISO27001_IMPLEMENTATION_MATRIX.md), [Remediation](REMEDIATION_PLAN.md).

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-20 | Added initial project control designs, stable verification intents and evidence contracts |
| 0.2 | 2026-12-20 | Updated PCI access status and blocker reference |
| 0.3 | 2026-12-20 | Linked first source-backed PCI control mapping and SOC source progress |
| 0.4 | 2026-12-20 | Linked source-backed secure configuration mapping |
| 0.5 | 2026-12-20 | Linked data protection and transport design intents |
| 0.6 | 2026-12-20 | Corrected stale mapping summary and linked cross-framework structural review, evidence and outstanding gaps |
| 0.7 | 2026-12-21 | Decomposed four primary RM-08 bundles into twenty proposed subcontrols with initial framework crosswalk and evidence contract |
| 0.8 | 2026-12-21 | Recorded owner-approved direction and 22 proposed execution, identity, cryptography, workflow and resource subcontrols |
| 0.9 | 2026-12-21 | Completed initial narrower design coverage across 17 families; full requirement reconciliation remains open |
| 0.10 | 2026-12-21 | Linked executed whole-tree static checks and exact outstanding coverage worklist |
| 0.11 | 2026-12-21 | Expanded narrower crosswalk and rechecked structural coverage |
| 0.12 | 2026-12-21 | Completed initial narrower links for all framework draft rows; retained remaining pair-level gaps |
| 0.13 | 2026-12-21 | Reconciled audit family and added procedure evidence control |
| 0.14 | 2026-12-22 | Proposed identity family pair reconciliation and three narrower identity subcontrols; unresolved pairs recorded |
| 0.15 | 2026-12-22 | Proposed network and execution boundary family pair reconciliation and two narrower PM-C03 subcontrols; unresolved pairs recorded |
| 0.16 | 2026-12-22 | Proposed governed workflow family pair reconciliation and two narrower PM-C15 subcontrols; unresolved pairs recorded |
| 0.17 | 2026-12-22 | Proposed data protection and lifecycle family pair reconciliation and three narrower PM-C06 subcontrols; unresolved pairs recorded |
| 0.18 | 2026-12-22 | Proposed software change and release family pair reconciliation and two narrower PM-C09 subcontrols; unresolved pairs recorded |
| 0.19 | 2026-12-22 | Proposed risk, supplier and competence family pair reconciliation and one narrower PM-C02 subcontrol; unresolved pairs and open questions recorded |
| 0.20 | 2026-12-22 | Proposed assurance and testing family pair reconciliation and one narrower PM-C11 subcontrol; unresolved pairs and open questions recorded |
| 0.21 | 2026-12-22 | Proposed privacy and personal data family pair reconciliation and one narrower PM-C16 subcontrol; unresolved pairs and open questions recorded |
| 0.22 | 2026-12-22 | Proposed scope, governance and accountability family pair reconciliation and one narrower PM-C01 subcontrol; unresolved pairs and open questions recorded |
| 0.23 | 2026-12-22 | Proposed backup and recovery family pair reconciliation and one narrower PM-C13 subcontrol; unresolved pairs and open questions recorded |
| 0.24 | 2026-12-23 | Proposed physical, device and media family pair reconciliation and two narrower PM-C14 subcontrols; unresolved pairs and open questions recorded |
| 0.25 | 2026-12-23 | Proposed configuration and component inventory family pair reconciliation and one narrower PM-C04 subcontrol; unresolved pairs and open questions recorded |
| 0.26 | 2026-12-23 | Proposed cryptography and key lifecycle family pair reconciliation and three narrower PM-C07 subcontrols; unresolved pairs and open questions recorded |
| 0.27 | 2026-12-23 | Proposed threat exposure and malware family pair reconciliation and two narrower PM-C08 subcontrols; unresolved pairs and open questions recorded |
| 0.28 | 2026-12-23 | Proposed incident detection and response family pair reconciliation and three narrower PM-C12 subcontrols; unresolved pairs and open questions recorded |
| 0.29 | 2026-12-24 | Proposed resource and capacity family pair reconciliation; one unresolved PM-C17 pair and open questions recorded; no new subcontrol |
| 0.30 | 2026-12-24 | Proposed PM-C05 review corrections: five identity verification pass conditions tightened, one partial link marked, PCI 3.7.6 kept unresolved; no link change |
| 0.31 | 2026-12-24 | Proposed PM-C03 review corrections: PM-C03-07 contract and PM-V03-07 gain detection content currency and covert outbound channel cases; four unresolved pairs confirmed; no link change |
| 0.32 | 2026-12-24 | Proposed PM-C15 correction pass: both recorded requests already satisfied; no subcontrol, link or pass condition change |
| 0.33 | 2026-12-24 | Proposed PM-C06 correction pass: both recorded requests already satisfied; no subcontrol, link or pass condition change |
| 0.34 | 2026-12-24 | Proposed PM-C09 review corrections: PM-C09-02, PM-C09-06, PM-V09-02 and PM-V09-06 tightened with review effectiveness, unclassifiable change, safeguard loss, fail-closed result qualifiers, configuration deviation and overdue patch cases; PCI 2.2.1 and 6.3.3 marked partial; three unresolved pairs confirmed; no link change |
