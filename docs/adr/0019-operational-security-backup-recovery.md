# ADR 0019: Operational security, backup and recovery for the first version

| Document control | Value |
| --- | --- |
| Identifier | PM-ADR-0019 |
| Revision | 0.1 |
| Date | 2026-12-25 |
| Owner | GGCLTMGT |
| Status | Proposed; unreviewed; not approved |
| Package | [RM-09](../REMEDIATION_PLAN.md#rm-09--operational-security-recovery-and-resilience) |
| Design package | [PM-REV-027](../reviews/2026-12-25-rm09-design-package.md) (controls, build plan, finding dispositions) |

Status: Proposed

## Context and requirements

The first version runs on one Ubuntu host for one owner with synthetic data ([ADR 0012](0012-minimal-single-host-topology.md)). Earlier proposed decisions place state in PostgreSQL, approved knowledge in one Git repository per scope, artifacts in a write-once content-addressed directory and audit records in an insert-only schema ([ADR 0012](0012-minimal-single-host-topology.md), [ADR 0016](0016-task-state-approval-effect-reconciliation.md), [ADR 0017](0017-knowledge-integrity-data-lifecycle.md)). They already define a portable export and restore (RM-02 B13), restore reconciliation of grants (ADR 0014), of approvals and uncertain operations (ADR 0016) and of deletions through a tombstone ledger (ADR 0017), a containment command (ADR 0015), a journal namespace with field allowlists (ADR 0017), and release, installation and vulnerability scanning gates (ADR 0018). Each of those packages left recovery objectives, monitoring, incident handling, vulnerability deadlines and upgrade safety to RM-09. This record decides how those pieces are operated together, and adds only what is missing.

**Operating mode:** Solo, one owner, one host, synthetic data only during qualification. No network listener and no outbound route for any PraxisMesh account ([ADR 0012](0012-minimal-single-host-topology.md) B07). OCI and other hosting profiles are optional and wait for the reference hosting gate ([ADR 0013](0013-deployment-portability-contract.md)).

**Findings treated:** PA-05, SE-07, SE-08, SE-09, DP-13, PCI-09, SOC-07, SOC-08, ISO-05, DO-06, DO-07, DO-08, DO-10, DO-12, PR-04, PR-06. **Risk records:** SR-14, SR-16, SR-17, SR-18.

**Requirements this decision must meet** (from PM-09, PM-17, PM-19, PM-36, PM-37 and PM-45):

1. Recover a complete usable system, not only the database: state, Git, artifacts, audit and the tombstone ledger from one consistent recovery point, with derived indexes rebuilt and deletions, revoked grants and uncertain operations reconciled before reopening (PM-19 consistency contract).
2. Existing design targets stay as targets, not claims: recovery point 15 minutes, recovery time 2 hours, restore exercise monthly ([PM-09](../INFRASTRUCTURE.md#recovery-objectives)). They are measured, and a missed target is a recorded deviation.
3. Backups are encrypted with a key that the runtime account cannot use, and at least one copy is in a failure domain independent of the host, including its key dependency (PM-C13-06, PM-C05-05).
4. Missing policy, failed audit writing, lost firewall rules, changed safeguard files or an unknown health state stop new work; the system fails closed, never open (SR-16).
5. Security signals and control failures reach the owner and are triaged, contained and closed with a recorded disposition; detectors are advisory and deterministic authorization stays authoritative (SR-18).
6. Vulnerabilities in the host packages, Python environment and runner image have deadlines, escalation and a release block when overdue (PM-C08-04, PM-C09-06).
7. Upgrades are preflighted, backed up and recoverable when interrupted; recovery goes forward when rollback is unsafe (DO-08).
8. Essential telemetry only, with bounded labels, size and retention; audit completeness does not depend on log retention (PR-06, DO-10).
9. No new service, dashboard, paid dependency or outbound network path in the first version.

## Security, privacy, compliance and licensing impact

The applicable first-version subcontrols, their verification IDs and the controls that wait for a later gate are listed in [PM-REV-027 section 2](../reviews/2026-12-25-rm09-design-package.md#2-controls-that-apply-to-this-decision). In summary, this decision places the PM-C13-01 to PM-C13-06, PM-C12-01 to PM-C12-03, PM-C12-05, PM-C12-07, PM-C12-08, PM-C10-03, PM-C10-04, PM-C10-06, PM-C10-07, PM-C08-01, PM-C08-02, PM-C08-04, PM-C08-05, PM-C09-05, PM-C04-04, PM-C17-05 and PM-C14-05 first-version portions, with backup portions of PM-C05-05, PM-C07-04 and PM-C07-05. It does not qualify them.

**Trust zones added to ADR 0012** (recorded for PM-C03-02):

| Zone | Runs as | Holds | May reach |
| --- | --- | --- | --- |
| Backup | Dedicated system account `praxis-backup` | Backup repository key as an encrypted service credential; staging directory | PostgreSQL socket as `praxis_backup` (read only), read-only access to Git repositories, artifacts and the tombstone ledger, the local backup repository, the mounted external backup drive. No API socket, no network |
| Owner notifier | Owner's login session (user service) | Nothing | Human socket, read-only alert and status calls |

**Residual risks:**

- One host is one site. The local backup repository protects against logical damage, corruption, mistaken deletion and failed upgrades, not against loss of the disk or the computer. Against those, the achieved recovery point is the age of the last copy on the external drive, which depends on how often the owner connects it (OD-14). This is stated in every backup report; it is not hidden behind the 15-minute target.
- Fire, theft or a flood that affects the computer and the drive together is not covered unless the drive is stored elsewhere (OD-14 recommendation). An off-site or cloud copy waits for the reference hosting gate or an explicit owner request.
- `praxis_backup` reads every tenant's rows (it holds the row-security bypass for whole-database export, ADR 0014). A compromise of `praxis-backup` discloses all data but cannot change it; the account has no write grant, no API socket and no network.
- Alerts are shown only on this computer (OD-15). If the owner is away, nothing is delivered; the system stops new work on security failures instead of waiting for a response.
- The audit hash chain detects alteration of stored records but not a writer that never recorded an event; completeness reconciliation covers that against authoritative task, approval and operation records, not against events that left no record anywhere.

**Privacy:** backup copies contain the same data as the live system. They follow the ADR 0017 retention profile for exports and backup copies (OD-10), so deleted content leaves the last copy within that period, and restore applies the tombstone ledger before reopening. Incident records hold identifiers, codes and digests, never copied content. Notification to authorities or affected people is not triggered while OD-09 keeps real personal data out; the incident case still records a notification assessment as an open item whenever the personal-data flag is set.

**Licensing:** restic, PostgreSQL client tools, systemd components and unattended-upgrades must pass PM-33 review of the exact version through the RM-07 D01 or D06 records before use. Licence names and versions are *to verify*; none is asserted here.

## Alternatives and qualification

Scored qualitatively against the PM-14 selection criteria; no measurement exists yet, so no figure is claimed.

### Backup and recovery

| Criterion (PM-14 weight) | **R1 Scheduled consistent snapshots of the B13 export into an encrypted restic repository, copied to an owner-held external drive (recommended)** | R2 pgBackRest with continuous WAL archiving for PostgreSQL, plus restic for Git, artifacts and ledger | R3 File system or volume snapshots (LVM, Btrfs or ZFS) copied to a second disk | R4 OCI Object Storage as the off-site copy (optional profile) |
| --- | --- | --- | --- | --- |
| Suitability (25%) | One recovery point covers every store under one manifest; restore reuses the B13, I10, K08 and ADR 0016 reconciliation path that already exists | Point-in-time recovery for PostgreSQL only; Git and artifacts would need their own points, and choosing a consistent cross-store point becomes a new problem | Crash-consistent image of everything at once if all data sits on one snapshot-capable volume; depends on how the owner's disk is laid out | Same snapshot content as R1; adds an off-site destination |
| Security and reliability (20%) | Encryption and integrity checking built into the tool (to verify); separate key holder; frequent local points plus an offline copy | Strong PostgreSQL recovery; two tools and two repositories to protect, key and verify | No encryption of the copy by itself; reading a snapshot needs root; restore is all-or-nothing | Adds an outbound route, provider responsibility and transfer controls (PM-C02-04, PM-C16-03, PM-C07-02) |
| Licensing (20%) | One additional tool (licence to verify) | Two tools (licences to verify) | Kernel and distribution tools | Provider terms in addition |
| Maintainability (15%) | One timer, one command, prune by retention profile | WAL archive monitoring, retention of base backups and archives | Volume manager knowledge; layout fixed at installation | Account, bucket, credentials, cost watch |
| Performance (10%) | Full logical dump each interval; fine for a small database, to measure (B14) | Low steady overhead; best for large databases | Near-instant snapshots | Upload bandwidth (to measure) |
| Portability (5%) | Restore to any Ubuntu host; repository readable on other systems | Same | Tied to the volume technology | Tied to one provider until ADR 0013 is proven |
| Operating cost (5%) | Owner's existing disk and an external drive (OD-14; no purchase assumed) | Same | May require reinstalling onto a new layout | Free capacity not guaranteed (to verify against OCI terms) |
| Meets requirements 1 to 3 | Yes, with the external-copy limit stated in the residual risks | Requirement 1 needs extra design for a cross-store point | Requirement 3 needs an extra encryption step | Adds an independent site; not needed to meet the first-version requirements |

BorgBackup was compared as a tool alternative to restic inside R1: similar deduplication and encryption; restic is already the ADR 0012 candidate, is a single binary and has a later path to S3-compatible destinations such as OCI Object Storage (to verify). Plain `tar` with `age` was rejected because it lacks deduplication, so 15-minute points would multiply storage.

### Monitoring and alerting

| Criterion | **M1 Built-in health checks on a timer, alert records in PostgreSQL, journal events, local desktop notification and login banner (recommended)** | M2 Prometheus with node exporter and Alertmanager | M3 Host intrusion detection agent (for example Wazuh) |
| --- | --- | --- | --- |
| Suitability | Checks exactly the conditions that must stop work (policy, audit, firewall, drift, backup age, clock, disk, inference) and feeds admission directly | Good metrics and alert routing; the admission gate would still need its own checks | Broad host coverage; most rules unrelated to PraxisMesh |
| Security | No listener, no outbound; fail closed when the checker itself stops | Adds listeners and a scrape path to protect | Adds a privileged agent and a manager service |
| Cost and maintenance | A few hundred lines and two systemd units | Three services, configuration and retention | Large footprint; manager needed |
| Telemetry overhead (PR-06) | Fixed check list with bounded labels | Cardinality must be governed | Event volume to tune |

M2 returns when Team mode, a hosting profile or measured need requires off-host metrics; `praxis status --json` keeps a stable, bounded field set so an exporter can be added without changing the checks.

### Incident records

| Option | Assessment |
| --- | --- |
| **I1 Small case table and `praxis incident` commands in the existing database (recommended)** | Enforces receipt time that never resets, closure only with disposition and corrective evidence, links to containment records and restricted access; backed up and restored with everything else |
| I2 Text templates kept by hand in a private directory | Cheapest, but cannot enforce closure rules, restricted access or links to containment; evidence easily lands next to affected data |
| I3 External ticketing or governance service | A new service and supplier; PM-45 rules out a separate GRC product |

### Vulnerability and patch handling

Recommended: Ubuntu unattended security updates for host packages (default behaviour on the target release to verify), a weekly check of pending security updates and required restarts, and the RM-07 Trivy scans of the Python environment and runner image, all feeding one findings table with release-based deadlines. Alternatives compared: manual patching only (no evidence of timeliness), and a vulnerability management product (new service, contrary to PM-47 reuse of existing scanners).

## Decision and consequences

**Recommended:** R1, M1, I1 and the patch handling above.

1. **Recovery points.** A `praxis-backup` timer runs every 15 minutes. It holds a shared lifecycle lock that K07 disposal and K08 deletion take exclusively for their physical-removal phase, starts the database dump in one snapshot, then captures Git bundles and the artifact list, and the tombstone ledger last. The manifest (the B13 manifest, extended before B13 is built) records the dump digest, each scope repository's ref values, artifact digests, ledger digest, audit chain checkpoint, install manifest digest, schema and profile versions and the snapshot time. The staged export is stored as one snapshot in a restic repository on the host, then the staging directory is removed. A snapshot with any missing object, failed digest or unreadable key is recorded as incomplete and never counted as a recovery point.
2. **Independent copy.** When the owner connects the labelled external drive, a path unit copies new snapshots to a second repository on it, checks a sample of the copied data and records the copy in a copy register: location, failure domain, custodian, key version, retention end, holds and the independence assessment. When the newest independent copy is older than the configured limit (placeholder 7 days until OD-14), an open recovery deficiency is reported in every status and backup report.
3. **Keys.** The repository key is a systemd encrypted service credential readable only by `praxis-backup` (mechanism and Ubuntu release support to verify). At installation the owner writes down a recovery copy kept away from the computer; `praxis backup verify-key` confirms that copy opens both repositories, and is part of the yearly schedule. Rotation adds a new key, removes the old one from both repositories after the next copy, and records the retired version; destruction of key material waits for PM-C07-08.
4. **Retention.** Snapshots are pruned by the ADR 0017 `export` retention profile (35 days placeholder, OD-10). This replaces, for the first version, the PM-09 target of monthly recovery points for 12 months, because year-long copies would keep deleted content for a year. Holds under K07 suspend pruning of affected snapshots.
5. **Restore and reopening.** `praxis restore --from-backup <snapshot>` restores into an empty installation, verifies manifest and digests, applies the schema gate (I09), resets each scope repository's ref to the head recorded in the database, applies tombstones (K08), suspends grants (I10), voids unconsumed approvals and marks in-flight operations uncertain (ADR 0016), rebuilds the search index, verifies the audit chain against the manifest checkpoint and runs the health checks. The system stays closed until `praxis reopen` on the human socket succeeds, which requires every reopening check to pass (PM-C13-05).
6. **Recovery measurement.** A monthly timer restores the latest snapshot into a temporary PostgreSQL cluster and temporary directories owned by `praxis-backup`, runs the same verification, and records the measured restore time and the recovery point age. A full exercise on a second clean virtual machine runs before first-version acceptance and at every release that changes the schema or manifest. A failed or late exercise is a recovery deficiency that closes only after a passing restore retest (PM-C13-05), never by a security retest.
7. **Health and fail closed.** A `praxis-watch` timer (every minute, placeholder) evaluates a fixed check list and writes one health state: `ok`, `degraded` or `closed`. Security checks latch `closed` until the owner reopens through the human socket: policy files missing or changed outside `praxis-maint`, firewall rule set missing, audit insert failing, audit chain broken, safeguard drift reported by `praxis doctor`, signal writer failing. Resource checks close and reopen automatically when the condition clears: disk below the floor, PostgreSQL unreachable. Inference unavailable is `degraded`: model calls suspend, nothing falls back (ADR 0015). Admission treats a health state older than three intervals as `closed`, so a stopped watcher fails closed. `praxis contain --all` (ADR 0015) stays the human emergency stop.
8. **Alerts.** Health changes, G08 signals, backup and copy deficiencies, overdue vulnerability deadlines, overdue scheduled activities and clock problems create alert records with a bounded deduplication key and a count, and a journal event in the `praxis` namespace with allowlisted fields. The owner sees them through a user service that calls the desktop notification interface and through a login banner; both use the human socket. Alerts are acknowledged or triaged only on the human socket; triage records false positive, accepted event or incident.
9. **Incidents.** `praxis incident open | note | link | contain | close` keeps a restricted case: original receipt time, source, scope, data classes, affected locations, linked alerts and containment records, timeline, personal-data flag, notification assessment, root cause, corrective actions and retest references. A case cannot close without a disposition, corrective evidence for affected controls and, when the personal-data flag is set, a recorded notification decision. K10 restricted-data findings open a case automatically; residual backup copies receive a recorded disposition (expiry under hold isolation, or deletion of the affected snapshots) and restore prevention through the tombstone ledger. Case notes are readable only by principals assigned to the case through the human socket.
10. **Audit protection.** The audit insert function (ADR 0016 security-definer functions) adds a SHA-256 chain over each row and its predecessor. A daily checkpoint (head digest and count) goes into the backup manifest, so a copy outside the database holds independent evidence. `praxis audit verify` recomputes the chain; a break latches `closed`. A daily reconciliation compares task transitions, approvals and operations with their expected audit events; a gap raises an alert and suspends affected protected operations.
11. **Vulnerabilities and patches.** One findings table holds component coordinates, advisory, severity, upstream fix release time, discovery time and deadline. Critical and high findings with an available fix are due one month after the upstream release time (draft reading of PM-C08-04, to verify against applicable obligations); others three months (placeholder, recorded risk basis). Reclassification never resets a deadline; a missing release time is a data gap for review. Overdue findings raise an alert and make the RM-07 release check fail. This replaces the RM-07 D07 placeholder rule.
12. **Upgrades.** `praxis upgrade --to <tag>` runs preflight (`praxis doctor`, fresh complete snapshot, free disk, schema compatibility), closes admission and drains, takes a pre-upgrade snapshot, installs the signed tag (D11), migrates (I09), runs health checks and reopens. Migrations are expand-only within a release (ADR 0014), so the previous version still runs on the expanded schema: failure before or after migration rolls back to the previous tag; only a failed data migration restores the pre-upgrade snapshot and continues forward with a fix.
13. **Telemetry.** No metrics stack. `praxis status --json` returns a fixed field set with labels limited to check names, scope counts and states (never task, principal or content identifiers). Journal size and age limits come from the K09 namespace; audit records live in PostgreSQL and do not depend on journal retention.
14. **Operations guide.** One versioned guide covers installation, daily and weekly checks, backup, key custody, restore, upgrade, rollback, emergency stop, incident, privacy incident and vulnerability handling, with the owner holding every role and the missing backup holder recorded. Each procedure is reviewed and exercised at least every 12 months and after material change.

```mermaid
flowchart LR
  subgraph CP["Account praxis"]
    WATCH["praxis-watch timer: health checks"]
    CORE["Control plane: admission, audit chain, alerts, incidents"]
  end
  DB[("PostgreSQL")]
  GIT["Git repositories, artifacts, tombstone ledger"]
  subgraph BK["Account praxis-backup"]
    BT["Backup timer: consistent snapshot"]
    LR[("Local restic repository")]
  end
  EXT[("External drive repository (owner-held)")]
  OWNER["Owner session: notifier, login banner, human socket"]
  WATCH --> CORE
  CORE --> DB
  BT --> DB
  BT --> GIT
  BT --> LR
  LR -->|"copy when connected"| EXT
  CORE --> OWNER
```

**Consequences**

- One more system account, one more tool and four timers (watch, backup, restore verification, weekly vulnerability check); no new service, listener or network path.
- The 15-minute target is met only for failures that leave the host disk readable. For loss of the computer, the recovery point is the age of the last external copy. This is a stated deviation for the owner, not a hidden limitation.
- PM-09's 12-month monthly recovery points are not kept in the first version, in favour of bounded expiry of deleted content (OD-10).
- Security failures stop new work until the owner reopens, which can interrupt work for a false alarm; the alternative, continuing unsafely, is not acceptable under SR-16.
- No applicable control is waived. Controls that need a network, other people, real personal data or a hosting profile are listed with their gates in PM-REV-027 section 2.

**What would change the recommendation**

| Evidence | Change |
| --- | --- |
| B14 measurement shows a 15-minute dump takes longer than a third of the interval or disturbs task latency | Adopt R2 (pgBackRest with WAL archiving) for PostgreSQL inside the same manifest and lock protocol |
| The owner asks for an off-site copy without a drive to carry, or a hosting profile is approved | Add R4 through restic's S3-compatible backend after supplier, transfer and outbound-route controls; re-evaluate the OCI Always Free limits (to verify) |
| The owner's disk is already on a snapshot-capable volume and restore measurements favour it | Use R3 snapshots as the local tier, keeping restic for the independent copy |
| Team mode, a second operator or availability commitments | Off-host alert routing, 24-hour response coverage (PCI 12.10.3), M2 metrics and a backup role holder |
| OD-09 answered to allow real personal data | Jurisdiction-specific notification rules through PM-48 and the full PM-C16-05 privacy incident workflow before use |
| A classifier or other probabilistic detector is added | Detector qualification with seeded false-positive and false-negative fixtures before it can raise anything but advisory signals |
| A network listener is added | Authentication at that entry point, rate limiting, penetration testing and external scanning (SR-17) |
| RM-06 adopts per-record keys (ADR 0017 S4) | Re-evaluate backup retention and erasure by key destruction (PM-C07-08) |

## Implementation and verification

Build tasks O01 to O13, their interfaces, dependencies, positive and negative tests and done conditions are in [PM-REV-027 section 3](../reviews/2026-12-25-rm09-design-package.md#3-build-plan). Acceptance evidence maps to the PM-V IDs in section 2 and completes PM-VTOP-07 together with RM-02 B13, RM-03 I10, RM-05 W08 and RM-06 K08. No task has run; no measurement exists.

Before approval: owner answers to OD-14 and OD-15 and to OD-10 in [PM-49](../OWNER_DECISIONS.md); approval or equivalent decisions for ADR 0012 and ADR 0014 to ADR 0018; independent review of this record; and the RM-08 gates for affected ADR approval recorded in [PM-46](../REMEDIATION_BLOCKERS.md) (BL-004 to BL-008). Build tasks start only after the RM-07 repository bootstrap safeguards are in place for executable code.

## Related documentation

- [Infrastructure and recovery objectives](../INFRASTRUCTURE.md)
- [Observability](../OBSERVABILITY.md)
- [Architecture contracts](../ARCHITECTURE_CONTRACTS.md)
- [Control implementation design](../CONTROL_IMPLEMENTATION_DESIGN.md)
- [Security risk register](../SECURITY_RISK_REGISTER.md)
- [Owner decisions](../OWNER_DECISIONS.md)

## Revision history

| Revision | Date | Change |
| --- | --- | --- |
| 0.1 | 2026-12-25 | Proposed RM-09 operational security, backup and recovery decision; unreviewed |
