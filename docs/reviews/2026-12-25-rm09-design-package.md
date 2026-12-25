# RM-09 Design Package: Operational Security, Recovery and Resilience

| Document control | Value |
| --- | --- |
| Identifier | PM-REV-027 |
| Revision | 0.2 |
| Updated | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; author-level; unreviewed; no acceptance, approval or test result claimed |
| Package | [RM-09](../REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| Decision | [ADR 0019](../adr/0019-operational-security-backup-recovery.md) (Proposed) |
| Builds on | [PM-REV-021](2026-12-25-rm02-design-package.md) to [PM-REV-026](2026-12-25-rm07-design-package.md) with [ADR 0012](../adr/0012-minimal-single-host-topology.md) to [ADR 0018](../adr/0018-secure-delivery-supply-chain.md) (PM-REV-021, ADR 0012 and ADR 0013 approved by the owner on 2026-12-25; the others proposed, unreviewed) |

## Purpose and scope

Give the owner what is needed to approve the RM-09 decision and give a developer what is needed to start building: the applicable controls, an ordered build plan and a disposition for each of the sixteen RM-09 findings and risk records SR-14, SR-16, SR-17 and SR-18. Scope is operation of the first version on one host: recovery points and restore, health and fail-closed behaviour, alerts, incident handling, audit protection, vulnerability deadlines, upgrades and the operations guide. It builds on [PM-09](../INFRASTRUCTURE.md), [PM-17](../OBSERVABILITY.md), [PM-19](../ARCHITECTURE_CONTRACTS.md), [PM-36](../PLATFORM_ENGINEERING.md) and [PM-45](../CONTROL_IMPLEMENTATION_DESIGN.md) and does not restate them. Mechanisms already designed in earlier packages (export, grant, approval and tombstone reconciliation, containment, journal minimization, release and installation) are reused, not redesigned.

## 1. Recommendation

Operate the first version with what the host and the earlier packages already provide, plus one backup tool. Every 15 minutes a separate `praxis-backup` account takes one consistent snapshot of database, Git, artifacts, audit checkpoint and tombstone ledger under a single manifest, and stores it encrypted in a restic repository on the host; when the owner connects an external drive, new snapshots are copied to it. Restore always runs the existing reconciliation chain and keeps the system closed until every reopening check passes. A one-minute health timer closes admission on any security control failure until the owner reopens, and on resource failures until they clear; alerts reach the owner on screen and at login. A small incident case record, an audit hash chain anchored in the backups, a vulnerability deadline table and a preflighted upgrade command complete the set. No monitoring stack, incident tool, cloud backup or network path. The 15-minute recovery point holds only while the host disk survives; for loss of the computer the recovery point is the age of the last external copy, which the owner decides (OD-14). Reasons and the comparison are in ADR 0019.

## 2. Controls that apply to this decision

Only first-version needs are listed. "Portion" means the part of the PM-V case that the first version can exercise; the rest waits for the gate in the next table. All verification cases are planned and unexecuted. Framework links per subcontrol are in PM-45 and are not repeated.

### Applicable to the first version

| Subcontrol | Verification | What the first version must show | Build task | Qualifying package |
| --- | --- | --- | --- | --- |
| PM-C13-01 Backup and recovery (parent) | PM-V13-01 (local portion) | A complete restore verifies integrity, authorization and non-resurrection of deleted data, and records measured recovery point and recovery time against the targets | O05, O06 | RM-09 |
| PM-C13-02 Compatible protected backups | PM-V13-02 | A snapshot with a missing object, failed digest or unreadable key is incomplete and not a recovery point; a complete manifest validates; a copied snapshot read without the backup key is unreadable (PM-C07-04 integration fixture) | O03 | RM-09 |
| PM-C13-03 Isolated restoration | PM-V13-03 (local portion) | Restore into an empty installation or temporary cluster rebuilds the index, applies tombstones, suspends grants, voids approvals and marks operations uncertain before reopening; restore time measured | O05, O06 | RM-09 (reconciliation steps RM-03, RM-05, RM-06) |
| PM-C13-04 Dependency continuity | PM-V13-04 (local portion) | PostgreSQL stopped, disk full, inference down, backup drive absent and power loss each end in safe stop or degraded state with safeguards intact, and recover through the documented path | O01, O11 | RM-09 |
| PM-C13-05 Controlled reopening | PM-V13-05 | Restored state with a failed reopening check stays closed; a recovery deficiency closes only after a passing restore retest and a recorded disposition, not with a security retest | O05, O06 | RM-09 |
| PM-C13-06 Backup copy custody and retention | PM-V13-06 (local portion) | The copy register records location, failure domain, custodian, key version, retention and holds per copy; a copy set without a recent independent copy is reported as an open deficiency; retrieval by an account other than `praxis-backup` or the owner through `praxis-maint` is denied; a retired key cannot encrypt a new snapshot | O03, O04 | RM-09 |
| PM-C07-04 At-rest encryption and key separation | PM-V07-04 (backup portion) | Repository contents are unreadable without the key; `praxis` and the owner's ordinary login cannot read the key credential | O03 | RM-09 |
| PM-C07-05 Credential and key rotation | PM-V07-05 (backup key portion) | After rotation the old key no longer opens either repository and the new key restores the latest snapshot | O04 | RM-09 |
| PM-C05-05 Elevation and segregation of duties | PM-V05-05 (backup portion) | `praxis` cannot read the backup key; `praxis-backup` cannot write application tables, reach the API socket or open a network connection | O03 | RM-03 / RM-09 |
| PM-C10-03 Expected population and completeness | PM-V10-03 (local portion) | A transition, approval or operation without its audit event is found by the daily reconciliation, raises an alert and suspends affected protected operations; a duplicate is reported, not counted twice | O07 | RM-08 / RM-09 |
| PM-C10-04 Integrity and custody | PM-V10-04 (local portion) | Altering, deleting or reordering an audit row breaks the chain and latches `closed`; the checkpoint in a backup copy detects replacement of the whole chain | O07 | RM-08 / RM-09 |
| PM-C10-06 Review, detection and escalation | PM-V10-06 (local portion) | A seeded benign anomaly reaches triage; a missed weekly alert review is flagged; model text cannot acknowledge or dismiss an alert | O02 | RM-09 |
| PM-C10-07 Evidence availability and trustworthy time | PM-V10-07 (clock and audit-store portion) | An unsynchronized clock or a wall-clock jump against the monotonic clock is reported and closes admission for protected effects; audit insert failure denies new protected effects | O01 | RM-09 (intent portion RM-05) |
| PM-C12-01 Incident response (parent) | PM-V12-01 (local portion) | A synthetic secret exposure opens a case with containment, alert and evidence; the case cannot close without a corrective disposition | O10 | RM-09 |
| PM-C12-02 Detection and escalation | PM-V12-02 | A benign alert and a silent control failure (stopped watcher, stopped signal writer) each reach triage; unknown impact is escalated, never auto-closed | O01, O02 | RM-09 |
| PM-C12-03 Containment and custody | PM-V12-03 (case portion) | Case notes and evidence are readable only by the assigned principal through the human socket and are stored apart from affected locations; containment reuses G08 | O10 | RM-04 / RM-09 |
| PM-C12-05 Incident recovery and learning | PM-V12-05 | A case stays open while an affected control lacks verified restoration or corrective evidence | O10 | RM-09 |
| PM-C12-07 Restricted data exposure case handling | PM-V12-07 (local portion) | A K10 discovery finding opens a case automatically; residual backup copies get a recorded disposition; reexposure after closure reopens the case | O10 | RM-06 / RM-09 |
| PM-C12-08 Incident procedure, roles and exercise | PM-V12-08 (Solo portion) | Procedures are versioned and linked to commands; the owner holds every role; the missing backup holder is flagged; a tabletop exercise is recorded with findings and revisions | O12 | RM-09 |
| PM-C12-04 Notification and coordination | PM-V12-04 (assessment portion) | A case with the personal-data flag cannot close without a recorded notification decision; nothing is sent automatically | O10 | RM-09 |
| PM-C16-05 Privacy incidents | PM-V16-05 (case portion) | A synthetic disclosure case records scope and assessment and stays open until a documented disposition | O10 | RM-06 / RM-09 |
| PM-C08-01 Vulnerability and malware management (parent) | PM-V08-01 (vulnerability portion) | A known vulnerable fixture is found, escalated when its deadline passes and closes only after a rescan shows the fixed version | O08 | RM-09 |
| PM-C08-02 Exposure coverage | PM-V08-02 (host package portion) | Pending host security updates and required restarts are reported; an unavailable package index or advisory source gives not passed | O08 | RM-07 / RM-09 |
| PM-C08-04 Remediation deadlines | PM-V08-04 | Critical and high deadlines run from the upstream release time; rescanning or reclassifying does not reset them; a missing release time is flagged; installation counts only on the observed fixed version | O08 | RM-09 |
| PM-C08-05 Scan closure | PM-V08-05 (internal scan portion) | A remediated finding stays open until a passing rescan; a failed or incomplete scan cannot establish closure | O08 | RM-09 |
| PM-C09-06 Change-triggered security verification gate | PM-V09-06 (overdue patch portion) | An overdue finding makes the release check fail | O08 | RM-07 / RM-09 |
| PM-C09-05 Reproducible release and recovery | PM-V09-05 (upgrade portion) | Upgrade without a fresh snapshot is refused; an upgrade interrupted at each step ends on the previous version or recovers forward; the original failure is kept | O09 | RM-07 / RM-09 |
| PM-C04-04 Drift correction | PM-V04-04 (runtime portion) | Drift reported by `praxis doctor` on the watch timer raises an alert and, for safeguard files, latches `closed`; nothing is reverted automatically | O01 | RM-07 / RM-09 |
| PM-C17-05 Resource health and dependency limits | PM-V17-05 (operations portion) | Disk below the floor, PostgreSQL unreachable and inference unavailable each give the stated health state without bypassing controls | O01, O11 | RM-02 / RM-09 |
| PM-C14-05 Facilities maintenance and resilience | PM-V14-05 (local portion) | A hard power-off during work recovers with committed state intact and uncertain operations reconciled; no availability promise | O11 | RM-09 |
| PM-C02-03 Targeted risk-derived cadence | PM-V02-03 (operations portion) | Every recurring activity has an interval with its basis; an overdue activity is flagged and its missed occurrence kept | O02, O12 | RM-08 / RM-09 |
| PM-C15-07 Agent activity anomaly signals | PM-V15-07 (routing portion) | Each G08 signal becomes an alert the owner can triage; a stopped signal producer is reported unhealthy | O01, O02 | RM-04 / RM-09 |

Topology intent completed with other packages: PM-VTOP-07 (restore compatible state, Git, artifacts and audit; reconcile grants, tombstones and uncertain actions; measure RPO and RTO), with B13, I10, W08 and K08, through O05 and O06.

### Controls that wait, and their gate

Waiting never means waived; each blocks the named gate until verified.

| Control | Why it waits | Gate |
| --- | --- | --- |
| PM-C08-03 and PM-C08-07 malware protection and its operating state | The first version accepts no binary content from unreviewed sources: runner output is text patches validated by G05, images, packages and models are pinned and reviewed (RM-07). Protection of the owner's computer as an endpoint is outside the PraxisMesh responsibility boundary and is recorded as a dependency. A targeted risk analysis is written in O12 | First content from an unreviewed source, first real data, or a targeted analysis that finds the risk applicable |
| PM-C08-05 external, credentialed and independent scans; PM-C11-01 penetration testing; PM-C03-05 segmentation assurance | No network listener or internet-facing component; no qualified independent tester assigned | Before any network listener, real data or affected release acceptance |
| PM-C12-04 external notification with jurisdiction deadlines; PM-C16-05 full privacy incident workflow | No real personal data (OD-09 working assumption) | Before real personal data or client material (OD-09) |
| Off-host alert delivery; PCI 12.10.3 24-hour response coverage; PM-C12-08 backup role holder | One owner, no outbound route (OD-15) | Team mode, a second operator, or the first outbound route |
| Off-site or cloud backup copy (OCI Object Storage or other); PM-C02-04, PM-C02-05, PM-C14-02 provider evidence; PM-C16-03 transfer; PM-C07-02 secure channel | Not needed for the first-version requirements; adds supplier and network controls (OD-01) | Owner request for a remote copy, or the reference hosting gate (ADR 0013) |
| PM-C07-08 key destruction and cryptographic erasure | Backup keys are only retired in the first version | First key destruction or erasure request |
| PM-C10-04 external anchoring of audit checkpoints beyond backup copies | Backup copies hold the checkpoint; no real publication | Real protected publication gate |
| Rate limiting, web application firewall and entry-point authentication for network interfaces (SR-17) | Local sockets only; per-principal admission limits exist (B05) | Before any network listener |
| Detector qualification for classifiers (SR-18) | No classifier in the first version; G08 signals are deterministic counters and markers | Before any probabilistic detector is added |
| PM-C13-04 provider failure modes | No provider | Reference hosting gate |
| Independent walkthrough of the operations guide; independent review of recovery and incident evidence | No qualified independent reviewer assigned (BL-002, BL-007) | Before affected release acceptance |
| Requirement-level framework mapping of these controls | Source and mapping work under BL-004 to BL-008 | Before affected ADR approval |

## 3. Build plan

Same repository layout and test conventions as PM-REV-021 section 3, plus `deploy/systemd/` units named below and `config/ops/`. Test IDs are `O<task>-P<n>` (positive) and `O<task>-N<n>` (negative). Recovery and fault tests run against real PostgreSQL, Git, Podman and restic on a virtual machine; the product contains no fault-injection switch (faults are injected by the test harness from outside, as in W08). No task has been started.

### Combined order with RM-02 to RM-07

D01 → D02 → D03 → D04 → D05 → B01 + D06 + D07 + D08 → B02 → B03 → I01 → I02 → I09 → I03 → B04 + I04 → I05 → W01 → W02 → K01 → B05 → W03 → I06 → B10 → K02 → B06 → B08 → D09 → B07 → G01 → G02 → G03 → B09 → I07 → K03 → K05 → G04 → B11 → G05 → K06 → G06 → K09 → D10 → W04 → W05 → W06 → K04 → B12 → I08 → G07 → W07 → G08 → **O01 → O02 → O07** → B13 → I10 → K07 → K08 → K10 → **O03 → O04 → O05 → O10** → I11 → I12 → D11 → **O08 → O09** → W08 → **O06** → K11 → G09 → K12 → D12 → **O11** → B14 → I13 → G10 → W09 → K13 → D13 → **O12 → O13** → B15.

O01 can start as soon as G08 is done. O12's targeted risk analysis and procedure outline can be drafted earlier as documentation; its commands are verified only after O11.

### Changes to earlier tasks

| Task | Change | Reason |
| --- | --- | --- |
| B02 | `deploy/sysusers/praxis.conf` adds `praxis-backup`; `praxis doctor` checks its absence of API socket access, network and write grants | Separate backup identity |
| B03 and the RM-03 B03 change | `praxis_backup` is also mapped from `praxis-backup` (scheduled snapshots cannot use `sudo`); `praxis-maint` keeps its mapping for manual export | Scheduled backups under a separate identity (PM-C05-05) |
| B10 and ADR 0016 audit functions | The audit insert function computes the chain digest (O07); no other change to the insert-only design | Audit integrity |
| B13 | Manifest version 1 gains, before B13 is built: scope repository ref values, audit chain checkpoint, snapshot lock reference and `incomplete` reasons. `praxis export` stays for portability; encrypted copies come from O03, replacing the B13 optional restic copy | One manifest for export and backup |
| I09 | The pre-migration export check accepts the newest complete O03 snapshot | No duplicate export step |
| K07 | Backup snapshot pruning uses the `export` profile through O03; `retention run` checks that pruning ran; holds suspend pruning of affected snapshots | One retention rule |
| K08 and K07 | The physical-removal phase takes the lifecycle lock exclusively (O03 takes it shared) | Snapshot consistency |
| K09 | Health, alert, backup and incident events get field allowlists | Log minimization |
| D07 | The placeholder rule is replaced by the O08 policy; the 24-hour advisory database age stays as the currency limit | RM-07 assumption 6 |
| D11 | `release_check.py` fails when O08 reports an overdue finding; `install.sh` is called by O09 | Overdue patches block release |
| G08 | Signals create O02 alerts; the signal writer is an O01 latched check | One alert path |
| B14 | Measures watch, backup and restore-verification overhead and snapshot duration against the R2 trigger in ADR 0019 | PR-06, R2 trigger |

### O01 — Health checks and fail-closed admission

- **Creates:** `src/praxismesh/health/`; `deploy/systemd/praxis-watch.timer` and `.service`; migration for `health_state` and `health_check_result`; `config/ops/health.yaml`.
- **Interfaces:** `praxis watch` (run by the timer as `praxis`, every 60 seconds placeholder) evaluates the check list and writes one `health_state(state, changed_at, latched_by[], evaluated_at)`. Latched security checks (close until `praxis reopen` on the human socket): policy file digest differs from the last `praxis-maint` record or file missing; firewall rule set missing; audit insert probe fails; audit chain verification fails (after O07); safeguard drift from `praxis doctor` (D11); signal writer probe fails (G08). Self-clearing checks: free disk below the floor (placeholder 10 %), PostgreSQL unreachable. Degraded: inference unavailable. Informational: pending security updates, restart required, backup age (after O03). Clock: `NTPSynchronized` false or wall-clock jump of more than 60 seconds (placeholder) against the monotonic reference closes protected effects. `admit()` (B05) and protected effect dispatch (W05) call `health.gate()`, which returns `closed` when the state is `closed` or older than three intervals. `praxis reopen [--reason]` on the human socket clears latches only when every latched check now passes.
- **Depends on:** B04, B05, B07, B10, G08, W05.
- **Tests:** O01-P1 a healthy host reports `ok` and admits work. O01-N1 removing the firewall rule set closes admission within two intervals and it stays closed after the rule set returns until `praxis reopen`. O01-N2 revoking the audit insert grant closes admission and denies protected effects (PM-V10-07). O01-N3 changing a policy file without `praxis-maint` latches `closed` (PM-V04-04). O01-N4 stopping the watch timer makes `admit()` refuse after three intervals (PM-V12-02 silent failure). O01-N5 filling the disk below the floor closes admission and reopens it automatically when space is freed. O01-N6 stopping the inference service gives `degraded`, suspends model calls and starts no fallback (PM-V17-05). O01-N7 `praxis reopen` through the agent socket is denied. O01-N8 a wall-clock jump closes protected effects (PM-V10-07 clock portion).
- **Done when:** all tests pass on a virtual machine with the real units installed.

### O02 — Alerts, local notification and recurring activity schedule

- **Creates:** `src/praxismesh/alerts/`; migration for `alert` and `activity_occurrence`; `praxis alert list | ack | triage`; `deploy/user/praxis-notify.service` (owner user service); `deploy/profile.d/praxis-status.sh` (login banner); `config/ops/schedule.yaml`.
- **Interfaces:** `alerts.raise(kind, check, scope_count, detail_code)` with deduplication key `(kind, check, scope)` and a counter, so a storm creates one row; allowlisted journal event per raise. `ack(id, note)` and `triage(id, false_positive | accepted | incident)` on the human socket only; `incident` calls O10. The notifier polls `praxis status --alerts` on the human socket and uses the desktop notification interface; the banner prints open alerts and health at login. Schedule entries: activity, interval, basis (`source`, `risk`, `internal`), last occurrence; first list: weekly alert review, weekly vulnerability check, weekly independent copy (OD-14 placeholder), monthly restore verification, yearly key-copy verification, yearly tabletop exercise, yearly procedure review, access review (RM-03 interval). An overdue activity raises an alert and keeps the missed occurrence when completed late.
- **Depends on:** O01, G08.
- **Tests:** O02-P1 a health change appears in the notifier and the banner. O02-N1 one thousand identical raises create one alert row with the correct count (PR-06 bound). O02-N2 acknowledging or triaging through the agent socket is denied; model text containing "acknowledge alert" changes nothing (PM-V10-06). O02-N3 with the notifier stopped, the banner still shows open alerts. O02-N4 an alert detail containing a canary is stored redacted (K09 allowlist). O02-N5 a weekly review not recorded within its interval raises an overdue alert; completing it later records a late occurrence, not an on-time one (PM-V02-03). O02-N6 a G08 signal produces an alert that can be triaged (PM-V15-07).
- **Done when:** all tests pass with a real owner session on a virtual machine.

### O07 — Audit chain, checkpoints and completeness reconciliation

- **Creates:** migration changing the audit insert function; `src/praxismesh/audit/chain.py`; `praxis audit verify | checkpoint | reconcile`; daily timer entry.
- **Interfaces:** each row stores `chain_digest = SHA-256(previous chain_digest || canonical row encoding)` using the ADR 0016 canonical encoding; inserts are serialized by the function. `checkpoint()` writes `(head_digest, row_count, time)` to `audit_checkpoint` and is copied into every O03 manifest. `verify(from_checkpoint)` recomputes and compares. `reconcile(day)` derives the expected events from task transitions, approvals and operations (ADR 0016) and reports missing and duplicate events; missing events raise an alert and set affected protected operations to `suspended_evidence_gap`.
- **Depends on:** B10, W01 to W06, O02.
- **Tests:** O07-P1 a normal day verifies and reconciles clean. O07-N1 as the database superuser in the test harness, altering one audit row is detected by `verify` and latches `closed` (PM-V10-04). O07-N2 deleting a row or swapping two rows is detected. O07-N3 replacing the entire chain with a consistent forgery is detected against the checkpoint held in a backup copy. O07-N4 a transition without its audit event is reported and its protected operation suspended (PM-V10-03). O07-N5 a duplicated event is reported once and not counted twice. O07-N6 the runtime role cannot write `audit_checkpoint` directly.
- **Done when:** all tests pass on real PostgreSQL.

### O03 — Backup account, consistent snapshots and retention

- **Creates:** `src/praxismesh/backup/`; `praxis backup run | list | check`; `deploy/systemd/praxis-backup.timer` and `.service` (account `praxis-backup`, `LoadCredentialEncrypted=` for the repository key, no network, read-only bind of data paths); install step that initializes the local repository and shows the recovery key once; lifecycle lock migration.
- **Interfaces:** `run()`: take `pg_advisory_lock_shared(lifecycle)`; start the dump in one snapshot as `praxis_backup`; bundle each scope repository and record its refs; list artifacts with digests; copy the tombstone ledger last; write the manifest with the audit checkpoint and install manifest digest; verify every digest; `restic backup` of the staging directory with tags `manifest-digest`, `schema`, `complete|incomplete`; remove staging; release the lock. Any missing object not covered by a tombstone, failed digest or unreadable key marks the snapshot `incomplete` and raises an alert; two consecutive incomplete runs raise a backup deficiency alert that stays open until a complete snapshot exists, without closing admission. `prune()` applies the `export` retention profile (35 days placeholder, OD-10) except snapshots under a K07 hold. `check()` runs the repository's own integrity check with a data subset (exact options to verify).
- **Depends on:** B02, B03, B13, K07, K08, O07.
- **Tests:** O03-P1 a scheduled run produces a complete snapshot whose manifest validates (PM-V13-02). O03-N1 an artifact removed from disk without a tombstone makes the snapshot `incomplete`. O03-N2 a deletion in progress waits for the snapshot, and a snapshot never contains a record whose deletion had committed its tombstone. O03-N3 a snapshot copied off the host cannot be read without the key (PM-V13-02 PM-C07-04 fixture, PM-V07-04). O03-N4 the `praxis` account and the owner's ordinary login cannot read the key credential or the repository (PM-V05-05). O03-N5 `praxis-backup` cannot write application tables, open the API socket or reach an external address. O03-N6 a snapshot older than the profile is pruned; a snapshot under hold is kept. O03-N7 a retired key version cannot create a new snapshot (PM-V13-06).
- **Done when:** all tests pass on a virtual machine; snapshot duration and size for the B14 workloads are recorded.

### O04 — Independent copy, copy register and key custody

- **Creates:** `praxis backup copy | copies | verify-key | rotate-key`; `deploy/systemd/praxis-backup-copy.path` and `.service` triggered when the labelled drive is mounted; migration for `backup_copy` and `backup_key_version`; drive preparation command `praxis backup init-drive <mount>` (run through `praxis-maint`).
- **Interfaces:** `copy(mount)` copies new snapshots to the drive repository, checks a data subset and writes a register row: copy ID, location label, failure domain (`host_disk` or `removable_drive`), custodian (owner principal), key version, retention end, holds, independence assessment (`independent` only for the drive repository). `copies()` reports the newest independent copy age; above the limit (placeholder 7 days until OD-14) it raises an open recovery deficiency in status and in every backup report. `verify-key` reads the owner's recovery copy from the terminal and confirms it opens both repositories without storing it. `rotate-key` adds a new key to both repositories, removes the old one after a successful copy, and records the retired version. Retrieval (`restore`, `copy` out) is allowed only to `praxis-backup` and to the owner through `praxis-maint`, and each is recorded.
- **Depends on:** O03.
- **Tests:** O04-P1 connecting the drive copies new snapshots and records an independent copy. O04-N1 with no drive for longer than the limit, status and backup reports show the deficiency, and it clears only after a new copy (PM-V13-06). O04-N2 a copy to a directory on the host disk is recorded as `host_disk` and never as independent. O04-N3 a corrupted chunk on the drive is detected by the post-copy check. O04-N4 after `rotate-key` the old key opens neither repository and the new key restores the latest snapshot (PM-V07-05). O04-N5 a wrong recovery key in `verify-key` fails without revealing anything. O04-N6 a retrieval attempt by `praxis` is denied and recorded.
- **Done when:** all tests pass with a real removable virtual disk.

### O05 — Restore from backup and reopening gate

- **Creates:** `praxis restore --from-backup <snapshot> [--repository local|drive]`; `praxis reopen`; `src/praxismesh/backup/restore.py`; reopening checklist in `config/ops/reopen.yaml`.
- **Interfaces:** refuses a non-empty installation (B13-N4). Steps, each recorded with its result: fetch snapshot; verify manifest and digests; schema gate (I09); load the dump; restore Git bundles and reset each scope ref to the head recorded in the database, discarding newer commits; restore artifacts and remove unreferenced ones; merge and apply tombstone ledgers (K08); suspend grants and disable agent principals (I10); void unconsumed approvals and mark in-flight operations uncertain (ADR 0016 restore rule); rebuild the search index (B09); verify the audit chain against the manifest checkpoint (O07); run `praxis doctor` and the O01 checks. The system stays `closed` with latch `restore_pending`. `praxis reopen` on the human socket passes only when every step succeeded, the owner has run `praxis access review --confirm` (I10) and uncertain operations are reconciled or explicitly left blocked; it records the recovery point age (from the last `recovery_marker` row, written each minute by O01) and the elapsed restore time.
- **Depends on:** O03, O04, B09, B13, I10, K08, W05, W06.
- **Tests:** O05-P1 restore of a snapshot from the drive on a second clean virtual machine reopens and serves the owner; counts and digests match (PM-V13-01, PM-V13-03, PM-VTOP-07). O05-N1 a grant revoked after the snapshot is not usable after restore (reuses I10-N1). O05-N2 a record deleted after the snapshot is not retrievable from the database, index or Git history before reopening (reuses K08-N2). O05-N3 an operation in flight at snapshot time is uncertain and blocks new effects until reconciled (reuses W08 cell). O05-N4 an altered audit row in the snapshot fails chain verification and reopening is refused (PM-V13-05). O05-N5 `praxis reopen` before access confirmation is refused. O05-N6 a snapshot marked `incomplete` is refused unless `--accept-incomplete` with a reason is given through `praxis-maint`, and the result is recorded as a deviation. O05-N7 a Git commit newer than the database head is not visible after restore.
- **Done when:** all tests pass, including one restore from the drive repository on a second clean virtual machine; measured recovery point age and restore time are recorded.

### O10 — Incident cases and restricted data exposure

- **Creates:** `src/praxismesh/incident/`; migration for schema `incident` (tables `case`, `case_event`, `case_link`) writable only through security-definer functions; `praxis incident open | note | link | contain | assign | close | report`; incident evidence directory under the data root, readable only through the human socket by assigned principals.
- **Interfaces:** `open(source, summary_code, scope, data_classes, personal_data: bool)` records original receipt time (never changed by reclassification); `link(alert | containment | finding | tombstone | snapshot)`; `contain` calls G08 and links the record; `close(disposition, root_cause, corrective_actions[], retest_refs[])` fails when an affected control has no verified restoration or retest, when the personal-data flag is set without a recorded notification decision (`not_required` with reason, `required` with deadline and recipients, or `undetermined` which blocks closure), or when a restricted-data case has residual backup copies without a disposition (`expire_isolated` with hold and restore prevention through the tombstone ledger, or `delete_snapshots` through `praxis-maint`). K10 findings call `open` automatically with source `discovery`. `report` is the owner's intake for suspected events seen outside the product, and vulnerability reports received through the repository host's private reporting are linked to O08 findings rather than duplicated. A new K10 finding matching a closed case's digest reopens it.
- **Depends on:** O02, G08, K08, K10.
- **Tests:** O10-P1 a synthetic secret exposure opens a case, containment is linked and the case closes with disposition and retest (PM-V12-01). O10-N1 closing without corrective evidence is refused (PM-V12-05). O10-N2 a personal-data case without a notification decision cannot close; nothing is sent anywhere (PM-V12-04, PM-V16-05). O10-N3 case notes are not readable through the agent socket or by an unassigned principal, and evidence files are absent from affected locations (PM-V12-03 case portion). O10-N4 a K10 finding opens a case; residual snapshots without a disposition block closure; after closure, reexposure of the same digest reopens the case (PM-V12-07). O10-N5 reclassifying a case leaves its receipt time unchanged. O10-N6 case records contain no copied content (scan of tables and evidence directory with the K02 detectors).
- **Done when:** all tests pass on a virtual machine.

### O08 — Vulnerability deadlines and patch status

- **Creates:** `src/praxismesh/vulns/`; migration for `vuln_finding` and `vuln_exception`; `praxis vulns import | status | except`; weekly timer; `config/ops/vuln-policy.yaml`; change to `tools/delivery/release_check.py` and D07.
- **Interfaces:** `import(report)` accepts D07 and D09 reports and a host package report (pending security updates from the package manager, restart-required flag) and upserts by `(ecosystem, name, version, digest, advisory)`. Fields: severity, upstream fix release time, advisory publication time, discovery time, deadline, observed installed version, state. Deadline: critical and high with an available fix, upstream release time plus one month (draft reading, to verify); others plus three months (placeholder, basis `risk`). Missing release time: state `data_gap`, alert, no deadline computed from discovery. Rescan or reclassification never changes the deadline. A finding is `fixed` only when a later scan shows the observed installed version at or above the fixed version. Exceptions: only for findings classified exception-eligible, with expiry, never past a mandatory limit. Overdue: alert and release check failure. An unavailable package index or advisory database gives `incomplete`, never clean.
- **Depends on:** D07, D09, D11, O02.
- **Tests:** O08-P1 a seeded vulnerable fixture gets a deadline from its upstream release time and closes after the fixed version is observed (PM-V08-01). O08-N1 a finding discovered three weeks after release is due one week after discovery, not one month (PM-V08-04). O08-N2 rescanning or changing severity leaves the deadline unchanged. O08-N3 a finding without a release time is `data_gap`. O08-N4 a recorded fix whose installed version is unchanged stays open (PM-V08-05). O08-N5 an overdue finding makes `release_check.py` fail (PM-V09-06). O08-N6 an exception beyond the mandatory limit is refused. O08-N7 an unreachable package index gives `incomplete` (PM-V08-02). O08-N8 a restart-required host is reported in status.
- **Done when:** all tests pass; the D07 placeholder rule is removed through a reviewed change.

### O09 — Upgrade and forward recovery

- **Creates:** `praxis upgrade --to <tag>`; `src/praxismesh/ops/upgrade.py`; upgrade record in the install manifest history.
- **Interfaces:** steps, each recorded: preflight (`praxis doctor`; newest complete snapshot younger than one interval or take one; free disk for one more snapshot and the new version; target schema compatible according to the release record); close admission and wait for running tasks to reach a step boundary (timeout placeholder 15 minutes, then refuse); pre-upgrade snapshot; `install.sh --ref <tag>` (D11); `praxis migrate` (I09); health checks; reopen. Failure before migration: previous tag stays installed. Failure after an expand-only migration: reinstall the previous tag, which runs on the expanded schema. Failure inside a data migration: restore the pre-upgrade snapshot (O05) and continue forward with a fixed release. `praxis upgrade --resume` continues from the last recorded step.
- **Depends on:** D11, I09, O03, O05, O01.
- **Tests:** O09-P1 upgrade from the previous signed tag to the next passes on a virtual machine. O09-N1 upgrade without a fresh complete snapshot and without space for one is refused. O09-N2 the process is killed after install and before migration; `--resume` completes or rolls back, and the previous version runs meanwhile (PM-V09-05). O09-N3 killed during an expand-only migration: rerun completes; the previous version starts on the expanded schema. O09-N4 a failing data migration fixture leads to restore of the pre-upgrade snapshot with no data loss beyond that point; the original failure stays recorded. O09-N5 an unsigned target tag is refused before any change.
- **Done when:** all tests pass on a virtual machine.

### O06 — Restore verification and recovery measurement

- **Creates:** `praxis backup verify-restore`; monthly timer; `tests/host/recovery_exercise.sh` for the clean virtual machine exercise; migration for `recovery_exercise` and `recovery_deficiency`.
- **Interfaces:** `verify-restore` (as `praxis-backup`) restores the latest complete snapshot into a temporary PostgreSQL cluster (`initdb` in a temporary directory, socket only, removed afterwards) and temporary Git and artifact directories, runs the O05 verification steps that do not need the live installation (digests, schema, tombstones, chain, counts, index rebuild), and records elapsed time and recovery point age against the 15-minute and 2-hour targets. A failure or a missed target opens a `recovery_deficiency`; it closes only with a passing restore retest and a recorded disposition, never with a security retest (PM-C13-05, PM-C11-05). The clean virtual machine exercise runs the full O05 path from the drive repository.
- **Depends on:** O05, W08.
- **Tests:** O06-P1 a monthly verification passes and records measurements. O06-N1 a corrupted snapshot fails verification and opens a deficiency. O06-N2 closing that deficiency with a security retest reference is refused; a passing restore retest closes it (PM-V13-05, PM-V11-05). O06-N3 a missed monthly run raises an overdue alert (O02 schedule). O06-N4 the temporary cluster accepts no TCP connection and is removed after the run.
- **Done when:** all tests pass; one clean virtual machine exercise is recorded with measured recovery point age and restore time, and any missed target is recorded as a deviation.

### O11 — Fault, resilience and detector suite

- **Creates:** `tests/resilience/` matrix runner; detector corpus `tests/resilience/signals/` with seeded benign and hostile task traces.
- **Interfaces:** each fault is injected from outside the product, and the expected health state, alert and recovery are asserted: PostgreSQL stopped and restarted; disk filled; inference killed; firewall rules flushed; policy file corrupted; audit insert grant revoked; watch timer stopped; signal writer failing; backup drive removed during copy; clock stepped; hard power-off of the virtual machine during a task and during a snapshot; restic repository lock left behind. The detector corpus measures G08 signal false positives on benign traces and false negatives on hostile ones; results are advisory evidence and never change authorization.
- **Depends on:** O01 to O10, W08. Overhead measurement stays in B14, which runs after this suite.
- **Tests:** every matrix cell has an expected outcome and is asserted, including: power-off during a task leaves committed state intact and the task uncertain, not re-run (PM-V14-05, PM-V15-05); power-off during a snapshot leaves the previous complete snapshot usable and the partial one marked or absent; a stale repository lock is reported, not silently removed; every injected fault yields its alert and, where stated, `closed`. O11-N1 a copy of the suite in which `health.gate()` is replaced by a function that always admits fails (shows the suite tests real enforcement).
- **Done when:** the matrix passes on a fresh virtual machine; detector rates are recorded with corpus version.

### O12 — Operations guide, targeted analyses and first exercise

- **Creates:** an operations guide page under `docs/` (identifier assigned when written) with procedures for installation, daily and weekly checks, backup and drive handling, recovery key custody, restore and reopening, upgrade and rollback, emergency stop (`praxis contain --all`), incident, privacy incident, restricted data exposure, vulnerability handling and key rotation; a responsibility table (owner holds every role; backup holder missing and flagged; external dependencies: repository host, Ubuntu archive, package indexes, model source, owner's computer and drive, with what PraxisMesh does when each is unavailable); targeted risk analyses for malware protection and for each `risk`-based interval in the schedule; an exercise record template; the first tabletop exercise record under `docs/reviews/`.
- **Interfaces:** every command in the guide is run on a virtual machine by the test `tests/host/test_runbook_commands.py`, which extracts the fenced commands and fails on an unknown command or option.
- **Depends on:** O01 to O11 (procedure outline may start earlier).
- **Tests:** O12-N1 a guide that references a removed command fails the runbook test. O12-N2 a schedule entry with basis `risk` and no analysis reference fails the schedule check (PM-V02-03). O12-P1 the tabletop record lists scenario (synthetic secret exposure plus lost computer), timeline, findings and a procedure revision or a no-change decision for each finding (PM-V12-08).
- **Done when:** the runbook test passes and the first exercise is recorded. Independent walkthrough stays open (BL-002).

### O13 — Operations evidence record

- **Creates:** an evidence record under `docs/reviews/`: O01 to O11 results, measured recovery point age and restore time against the targets with deviations, copy register sample and independence assessment, backup key custody record (no key material), audit chain verification output, vulnerability status with deadlines, upgrade test record, alert and incident samples (redacted), detector rates, telemetry overhead from B14, the waiting controls with their gates.
- **Depends on:** O01 to O12, B14.
- **Done when:** submitted for independent review. Submission does not close any finding.

## 4. Finding dispositions

Every finding and risk record stays open. Register status is unchanged.

| Finding | Design treatment | Evidence that would close it |
| --- | --- | --- |
| PA-05 common consistency and recovery model across stores | One snapshot under a lifecycle lock and one manifest for database, Git refs, artifacts, ledger and audit checkpoint; database is authority for Git heads; restore runs the full reconciliation chain | O03-P1, O03-N1, O03-N2, O05-P1, O05-N7, O06 measurements; PM-VTOP-07 |
| SE-07 resource limits, audit protection and safe policy failure | Health gate closing admission on policy, firewall, audit or drift failure with latches; audit hash chain with checkpoints in backups; resource limits from B05 and B06 kept | O01-N1 to N5, O07-N1 to N4, O11 matrix |
| SE-08 consistent secure recovery | Encrypted snapshots under a separate account and key; independent copy; restore closed until reconciliation and owner confirmation | O03-N3, O03-N4, O04, O05-N1 to N5 |
| SE-09 AI-assisted external attack prevention and resilient detection | No listener or outbound route; per-principal admission limits; deterministic G08 signals routed to alerts and incidents; detector rates measured; network-facing defences wait for a listener | O02-N6, O11 detector results; network gate controls when a listener is added |
| DP-13 privacy incident response | Incident case with personal-data flag, affected data and roles, timeline and a notification decision required before closure; jurisdiction deadlines wait for OD-09 | O10-N2, O12 tabletop; PM-C12-04 full at the real personal data gate |
| PCI-09 operational security tests | Schedule of recurring tests with interval and basis; internal scans weekly; restore verification monthly; external, credentialed and penetration tests wait for their gates | O02-N5, O08, O06, O12 analyses; applicability under BL-004 to BL-008 |
| SOC-07 security monitoring and response | Health checks, alerts, triage, incident cases, containment link, recovery and exercise | O01, O02, O10, O11, O12 tabletop |
| SOC-08 availability and processing commitments | No availability commitment in the first version; recovery targets measured and deviations recorded; processing integrity through ADR 0016 reconciliation after restore | O06 measurements, O05-N3; OD-04 for capacity targets |
| ISO-05 operational readiness | Incident, vulnerability, continuity, recovery and supplier dependency procedures in one guide, each exercised or tested | O12 guide and runbook test, O13 record; independent walkthrough (BL-002) |
| DO-06 consistent disaster recovery | Recovery manifest, retention by profile, derived index rebuild, tombstones and grant reconciliation, key recovery copy verified, independent copy | O04-N4, O04-N5, O05-P1, O06 clean virtual machine exercise |
| DO-07 operational security and incident readiness | Patch status and deadlines, triage, containment, evidence protection and monitored health | O08, O10, O01, O12 tabletop |
| DO-08 upgrade and rollback safety | Versioned install and schema, preflight with fresh snapshot, interrupted upgrade recovery and forward recovery | O09-N1 to N5 |
| DO-10 observability and cost overhead | Essential redacted telemetry without a metrics stack; journal limits; overhead measured | O02-N1, O02-N4, B14 overhead figures |
| DO-12 operational documentation and ownership | Operations guide with responsibility table and command test; owner roles recorded, backup holder gap flagged | O12-N1, O12 guide; independent walkthrough |
| PR-04 failure recovery and state continuity | Fault matrix for database, model, runner, power, clock and policy failures; uncertain actions reconciled; measured end-to-end restore | O11 matrix, O05, O06 |
| PR-06 observability overhead and cardinality | Fixed status field set with bounded labels, deduplicated alerts, journal limits; audit in PostgreSQL independent of log retention | O02-N1, K09-N4, O07, B14 |
| SR-14 inconsistent or stale restore (risk) | Manifest, closed restore, tombstones, grant suspension, approval voiding, chain verification | O05-N1 to N5 |
| SR-16 control outage or malicious configuration (risk) | Fail-closed health gate with latches, stale-state closure, emergency stop, drift detection | O01-N1 to N4, O11 |
| SR-17 AI-assisted probing of interfaces (risk) | No network attack surface in the first version; admission limits; signals; network defences at the listener gate | O11 detector results; listener gate controls |
| SR-18 detector evasion or manipulation (risk) | Signals advisory; deterministic authorization authoritative; model text cannot dismiss alerts; detector rates measured; classifiers need qualification first | O02-N2, G08-N5, O11 detector results |

## 5. Owner decisions

OD-14 (where the independent backup copy is kept and how often, and keeping the recovery key away from the computer) and OD-15 (alerts only on this computer) are added to [PM-49](../OWNER_DECISIONS.md). A note is added to OD-10, without changing its question or recommendation: its answer also sets how long backup recovery points are kept, replacing for the first version the earlier PM-09 target of monthly recovery points for 12 months. OD-01 keeps cloud backup out, OD-06 other people out and OD-09 real personal data out.

## 6. Scope challenge

Not in the first version, and why: Prometheus, Grafana, Alertmanager, an OpenTelemetry collector, Loki or Langfuse (a fixed check list and local alerts meet requirements 4, 5 and 8; `praxis status --json` keeps the door open); a host intrusion detection agent or SIEM (large footprint unrelated to PraxisMesh; the project boundary excludes administration of the owner's computer); pgBackRest and WAL archiving (a logical snapshot every 15 minutes is enough for a small database until B14 shows otherwise); cloud or OCI backup (outbound route and supplier controls not needed while an owner-held drive gives an independent copy); a ticketing, paging or governance tool (a case table enforces the closure rules); ClamAV or another malware scanner (no unreviewed binary content enters; targeted analysis instead); high availability, replicas or a standby host (one owner, no availability commitment); email or push notification (needs an outbound route; OD-15); a separate key management service or hardware key for backups (one encrypted service credential plus an offline recovery copy). None of these removes a control: each control they would serve is met by the simpler mechanism or listed in section 2 as waiting for the gate that introduces the need.

Recorded push-back on existing targets: the PM-09 targets stay as written, but the design states that the 15-minute recovery point holds only while the host disk survives, and that monthly 12-month recovery points conflict with bounded deletion and are replaced in the first version subject to OD-10. The monthly restore exercise is kept as an automated restore verification, with the full clean virtual machine exercise at release gates, so the baseline cadence costs the owner no monthly manual work.

## 7. Assumptions

1. ADR 0012 and ADR 0014 to ADR 0018 hold, including the separate `praxis-maint` account, the human and agent sockets, the insert-only audit schema with security-definer functions, the tombstone ledger outside the restore target and the signed-tag installation.
2. restic on the verified Ubuntu release supports encrypted local repositories, copying snapshots between repositories, adding and removing keys and integrity checks with a data subset; systemd supports encrypted service credentials; to verify in O03 and O04. If `copy` is unavailable, a second `restic backup` of the same staging directory to the drive repository is used.
3. Unattended security updates are available and enabled by default on the target Ubuntu release; to verify in O08.
4. Until OD-14 is answered: the owner has a removable drive, connects it at least weekly and keeps the printed recovery key away from the computer; the 7-day deficiency limit applies.
5. Until OD-15 is answered: alerts are only shown on this computer.
6. Until OD-10 is answered: backup snapshots are kept 35 days and no 12-month recovery points exist.
7. Placeholders (60-second watch interval, 10 % disk floor, 60-second clock jump, 15-minute drain timeout, three-month deadline for lower severities) are replaced by measured or owner-reviewed values after B14 and O11.
8. Named control owners are still pending (BL-007); roles above are proposed.

## Related documentation

- [Remediation plan](../REMEDIATION_PLAN.md)
- [Findings register](../FINDINGS_REGISTER.md)
- [Security risk register](../SECURITY_RISK_REGISTER.md)
- [Blocker register](../REMEDIATION_BLOCKERS.md)
- [Session continuity](../SESSION_CONTINUITY.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-09 design package; author-level, unreviewed |
| 0.2 | 2026-12-25 | Recorded the owner approval of RM-02 (comment 8077708560) under Builds on; plan unchanged |
