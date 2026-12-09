# Operations, Observability and Recovery Map — WP-ARCH-001

- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts.
- **Partition ID:** OPS-BASELINE-WP-ARCH-001.
- **Inspection baseline:** main commit 8f0ae5ea4591d630a610a4aecc0fbd6a95b0f9bc.
- **Authority:** read-only product source §§9–11, 13–19, 21, 23–29 and 31; Task Catalog; Windows product build manifest; existing architecture, workflow and security maps.
- **Status:** evidence-backed operations requirements and recovery boundaries are mapped. No production service, monitoring stack, telemetry pipeline, backup product or deployment topology is claimed implemented.

## 1. Observed repository and product operations state

The inspected tracked repository contains development documentation, task records, Python validation tools/tests, workflow definitions and a Windows build manifest. No Windows application source target, executable, deployed compute-network service, blockchain service, private object-storage service or production operations configuration was found in the inspected tracked snapshot.

The current Production/Development/windows-product-build.json manifest has:
- status: pending_decision;
- decision_task_id: WP-ARCH-020;
- approval.approved: false;
- technology: null, product_target: null, product_source_roots: [];
- Restore/Build/Test/Publish/Smoke Test commands set to null;
- executable and installer paths set to null.

Consequently, there is no product deployment or runtime to monitor, no production service-level objective to report and no product backup/restore drill to claim. The repository's GitHub Actions quality workflow is CI for the repository's validation system, not runtime observability for the future Windows product.

## 2. Operations responsibility map

| Operations ID | Operational area | Source-defined responsibility / observable state | Recovery or operational invariant | Owner task / open implementation |
|---|---|---|---|---|
| OPS-01 | Windows desktop installation and update | A real Windows-first application, its approved technology, package, executable and user-facing launch path are required by the product target | Do not configure or publish an executable before the technology/product target is approved and the manifest is complete | WP-ARCH-020 is the decision gate; WP-APP-020 creates the first real approved target; later app tasks own integration and release |
| OPS-02 | Local model acquisition and execution | Exact model version, official source, integrity/licence status, hardware compatibility and runtime status affect local operation | A missing, corrupted, incompatible or disallowed model version is not reported as usable; local inference remains distinct from distributed participation | WP-MODEL-001 and WP-AI-LOCAL-001; model runtime, provenance and compatibility mechanisms remain unselected |
| OPS-03 | Compute-node health and admission | Source connection states are Active, Inactive, Weak Connection and Unavailable; membership requires owner approval and technically verifiable identity | A stale/unavailable node is not treated as available capacity; node resource participation can be paused; node identity is not inferred from a display alias | WP-NET-CREATE-001; WP-NET-JOIN-001; WP-IDENTITY-001; exact heartbeat/freshness/admission protocol remains open |
| OPS-04 | Network test and capacity | Network Test covers connectivity, transfer speed, latency, packet loss, runtime/model compatibility, stage order, a complete request and uncovered stages | An estimate or count of volunteer computers is not evidence of actual performance; uncovered model stages remain visible | WP-NET-OPS-001 and its children; numeric latency/availability thresholds and benchmark suite remain open |
| OPS-05 | Pipeline execution and failover | The scheduler and backup manager need node health, current stage assignment, model compatibility and last valid computation state | Replacement resumes from the last valid computation state and must avoid duplicate or inconsistent output | WP-NET-OPS-001; checkpoint format, retry policy, duplicate suppression and promotion protocol remain open |
| OPS-06 | Network Owner management data | Network identity/configuration, model manifest/partition map, tasks/prompts, reward settings, payout addresses, management records, logs and backups are owner-managed data | Sensitive management data is encrypted and backed up; the owner computer must not hold the only critical copy | WP-NET-CREATE-001, WP-SECURITY-008 and identity/security tasks; backup authority, key custody and failover remain open |
| OPS-07 | Private delivery and application records | Private deliverables need file type/size checks, security scanning, integrity hashes, encryption at rest, order/customer-scoped access and download history | Authorization is checked server-side on every request; download access is short-lived and revocable; private files and URLs stay off the public chain | WP-DELIVERY-001 and WP-SECURITY-007; storage provider, scanning engine, key owner, retention and restore plan remain open |
| OPS-08 | Blockchain, wallet and settlement operations | Transaction state/finality, validator status, committee membership/votes and Project Settlement Record states are separate operational views | No settlement before both required verification stages pass; failed second-stage audit uses Frozen/Dispute/Re-Review; no double payment | WP-CHAIN-001, WP-WALLET-001, WP-VALIDATOR-001, WP-VERIFY-NODES-001, WP-SETTLEMENT-RECORD-001 and WP-SETTLEMENT-FINAL-001 |

## 3. Observability map — source-supported signals

These are the states and evidence that the source requires or names; they are not claims that a monitoring dashboard or telemetry exporter exists.

| Signal ID | Signal/evidence to preserve | Why it matters | Source / linked map |
|---|---|---|---|
| OBS-01 | Node connection/availability state and identity | Admission and scheduling must not rely on an alias or stale liveness | §§10–11, 14, 17; OUT-003/OUT-005/OUT-006 |
| OBS-02 | Resource compatibility, resource contribution and test outcomes | Heterogeneous hardware and the stated initial 20% margin affect stage suitability | §§5, 9–11; OUT-002/OUT-005/OUT-006 |
| OBS-03 | Pipeline stage assignment, stage order, uncovered stages and last valid state | Supports valid scheduling and safe recovery | §§1, 9–11, 29; OUT-005/OUT-006 |
| OBS-04 | Task/order state, payment status and finality | Prevents queue admission on an unverified payment state | §§12–13, 16, 23; OUT-005/OUT-006 |
| OBS-05 | Delivery hash, scan outcome, authorization decision and download history | Provides file integrity and access audit evidence | §§21, 23, 28; OUT-004/OUT-005/OUT-007 |
| OBS-06 | Settlement-record version hash, committee membership, votes, approvals and signatures | Keeps review bound to the exact record version and independent stages | §§19, 23–26; OUT-004/OUT-005/OUT-006/OUT-007 |
| OBS-07 | Backup/restore outcome and owner/management record integrity | Prevents loss of critical management data with a single owner device | §§9, 28–29; OUT-002/OUT-007/OUT-008 |
| OBS-08 | Wallet transaction progression and blockchain finality | Separates signed/broadcast/pending/confirmed/finalized/failed from business settlement completion | §§15–18, 23–27; OUT-005/OUT-006/OUT-007 |

The source does not establish a telemetry vendor, logging schema, retention period, dashboard, alert threshold, heartbeat interval, service-level objective or incident paging system. These must be designed and approved by the tasks that own the relevant implementation.

## 4. Failure and recovery boundaries

| Failure ID | Trigger / observed condition | Required safe response | Unspecified recovery detail |
|---|---|---|---|
| REC-01 | Compute node disconnects or becomes Weak Connection / Unavailable | Mark its capacity unavailable, consider a compatible backup and resume from last valid computation state | Detection window, checkpoint cadence, backup reservation and stale-result rejection |
| REC-02 | No compatible node covers a required model stage | Show uncovered stage and do not claim the model task can complete | Capacity admission, alternative model partition and scheduling policy |
| REC-03 | Network Owner computer fails | Preserve encrypted backups and avoid single-device-only management state | Recovery authority, delegated owner, backup location, restore procedure and recovery objectives |
| REC-04 | Model artifact or licence/integrity check fails | Do not use the affected version as eligible | Publisher-key trust, revocation, secure-update and cache-cleanup mechanism |
| REC-05 | Private delivery file or authorization check fails | Keep delivery private; deny unauthorized access; preserve integrity/scan evidence | Storage failover, token expiry/revocation propagation, malware tool and restore |
| REC-06 | Blockchain payment remains pending or fails | Do not treat it as final payment and do not pass the in-app execution gate prematurely | Chain-specific finality and unknown-transaction reconciliation |
| REC-07 | Verification capacity is insufficient | Keep the order Pending Verification; do not lower the committee size or threshold | Node replacement, timeout, resampling and appeal procedures |
| REC-08 | Second verification stage fails | Freeze settlement and route to Dispute/Re-Review; do not finalize funds | Re-review limits, arbitrator authority and dispute resolution policy |
| REC-09 | Wallet/role key is compromised or unavailable | Prevent unauthorized signing and use the separately approved recovery controls | Custody model, hardware-backed storage, rotation, revocation and recovery authority |
| REC-10 | Settlement/reward retry could duplicate a payment | Preserve the no-double-payment invariant and reconcile against the Settlement Record ID | Idempotency key design, transactional journal and partial-failure compensation |

## 5. Operational ownership and task hand-off

| Workstream | Primary baseline | Expected operational evidence before acceptance |
|---|---|---|
| Windows product install/update/build | WP-ARCH-020, WP-APP-020 onward | Approved manifest; actual source root; Windows restore/build/test/publish/smoke run and installed launch evidence |
| Local model runtime | WP-MODEL-001, WP-AI-LOCAL-001 | Exact model/version/licence; integrity and hardware checks; real inference and failure evidence |
| Compute-network operation/recovery | WP-NET-CREATE-001, WP-NET-JOIN-001, WP-NET-OPS-001 | Real node admission, stage coverage, measured network test, failure injection and recovery evidence |
| Identity and credentials | WP-IDENTITY-001 and children | Verifiable identity, access policy, role separation, key rotation/revocation and recovery evidence |
| Blockchain/wallet/verification | WP-CHAIN-001, WP-WALLET-001, WP-VALIDATOR-001, WP-VERIFY-NODES-001 | Real ledger/finality, key security, full committee capacity and signed record tests |
| Delivery/settlement | WP-DELIVERY-001, WP-SETTLEMENT-RECORD-001, WP-SETTLEMENT-FINAL-001 | Private storage, access denial tests, file integrity/scan, record version signatures, committee and exactly-once payout tests |
| Cross-cutting security and incident response | WP-SECURITY-001, WP-MAINNET-READINESS-001 | Threat assessment, negative tests, monitoring/alerts, backup restoration, incident drills and explicit residual-risk/launch approval |

## 6. Current CI and non-product operations

The repository quality workflow named White-P task graph quality gate is currently the only directly evidenced automated operational check for this task. On commit 8f0ae5ea4591d630a610a4aecc0fbd6a95b0f9bc, run 47882317590 completed successfully: 74 Python tests passed, compileall passed, manifest schema validation passed, and Graph Guard reported 455 tasks / 1,126 edges / 0 errors / 0 warnings. This validates repository planning/validation infrastructure only.

No Windows product build, desktop startup, local inference, distributed node, blockchain, storage, backup/restore or production monitoring test was executed. No operational readiness or deployment decision is implied by the CI result.

## 7. Open operational decisions

- Windows framework/toolchain, packaging, update strategy, executable target and installed smoke test.
- Model runtime, model cache/provenance, hardware benchmark method and licence distribution check.
- Node discovery/freshness, health thresholds, scheduler, backup coverage, checkpoint and failover semantics.
- Owner delegation/recovery, backup destination, key owner and restoration objectives.
- Private database/object-storage provider, encryption/key lifecycle, file scanning, deletion/retention and restore.
- Blockchain finality, RPC/API observability, wallet custody and signing recovery.
- Committee selection/independence, unavailable-member replacement, dispute and re-review procedure.
- Telemetry/event schema, dashboards, alert policy, log retention, incident response and operational objectives.

Each decision remains open until its assigned task supplies implementation-grade evidence and any required owner approval.


## Final activation reconciliation — MAP-WP-ARCH-001-001 — 2026-12-07

The status statements above retain their original dated context. The consolidated Project Mapping activation now closes the earlier pending-partition references: all twelve canonical partitions are present with substantive, evidence-backed content; OUT-001 through OUT-008 remain verified; ACC-001 through ACC-007 are accepted in the final Task Status record. The root append-only index contains the MAP-WP-ARCH-001-001 record and the Senior Engineer coordinator hand-back is recorded in the Senior Engineer Work Log. The original Project Mapping activation was resumed and completed with `normal_activation_count = 1`; no additional specialist activation was created.

This acceptance is limited to the WP-ARCH-001 architecture-baseline and traceability scope. It does not approve any open product/technology decisions or claim a Windows application, executable, local model runtime, distributed network, blockchain service, wallet or production deployment exists. The Windows build manifest remains pending owner decision, and all downstream implementation/build/runtime tasks retain their own acceptance obligations.


## WP-AI-LOCAL-001 — Local model execution operations and recovery requirements — MAP-WP-AI-LOCAL-001-001 — 2026-12-08

**Map baseline:** main eb029196804d250ceace247317ae2cd099032a47. This entry extends the existing OPS-02 local acquisition/execution concern with the task's specific operational hand-offs. No operational runtime, telemetry pipeline, backup service or deployment is evidenced.

### 1. Local execution operational responsibility map

| Operational element ID | Responsibility / operational concern | Trigger or required evidence | Expected operational behavior | Owner / current state |
|---|---|---|---|---|
| MAP-WP-AI-LOCAL-001-OPS-001 | Host readiness and evidence freshness | Host capability snapshot, device/driver/runtime identity, value/unit/method/time/provenance and availability | Re-evaluate when mandatory evidence is missing, stale or materially changed; do not promote unknown telemetry to readiness | WP-AI-LOCAL-007/008/009; specification only, no probe/health service observed |
| MAP-WP-AI-LOCAL-001-OPS-002 | Model acquisition and verified cache operation | Exact revision, complete artifact inventory, source/redirect provenance, storage preflight, transfer result and verification evidence | Partial/cancelled/corrupt/untrusted artifacts remain inactive; activation is atomic; protect pinned/in-use versions | WP-AI-LOCAL-011/012/013 and WP-MODEL-001; no downloader/cache observed |
| MAP-WP-AI-LOCAL-001-OPS-003 | Runtime readiness and resource lifecycle | Approved runtime/provider, exact model/format/device support, successful load and resource reservation | Ready only after required gates pass; release reservations on complete/cancel/failure/unload; report safe failure if release fails | WP-AI-LOCAL-014/015/016; runtime and resource telemetry unimplemented |
| MAP-WP-AI-LOCAL-001-OPS-004 | Session response and cancellation operations | Session/turn identity, exact model revision, context status, runtime result and cancel acknowledgement | Preserve order/isolation; distinguish partial/completed/cancelled/failed results; do not claim a partial answer as final | WP-AI-LOCAL-017/018; no session service or response pipeline observed |
| MAP-WP-AI-LOCAL-001-OPS-005 | Safe diagnostics and recovery | Non-sensitive operation state, failure category, resource state and recovery outcome | Provide actionable local failure/recovery information while redacting prompts, private output, secrets and sensitive file content; never silently remote-fallback | WP-AI-LOCAL-016/018 and Safety OUT-002; no logging/redaction/egress control tested |

### 2. Operational failure and recovery map

| Condition | Required local operational state | Safe recovery boundary | Evidence required from child implementation |
|---|---|---|---|
| Mandatory host probe unavailable/stale | Compatibility evaluation incomplete | Refresh the relevant probe; no compatibility pass/load | Probe provenance/freshness and unavailable-sensor tests |
| Model source/revision/eligibility unknown | Model not eligible for local activation | Re-establish approved exact revision and local-use evidence | Source/redirect, revision and licence gate tests |
| Transfer interrupted or cancelled | Partial transfer non-loadable | Resume only same immutable artifact or safely discard; no partial cache activation | Interrupted transfer, cancellation and cleanup tests |
| Verification mismatch or untrusted artifact | Rejected/quarantined artifact | Preserve last verified revision; require fresh evidence/review | Manifest completeness, integrity/authenticity and atomic promotion tests |
| Storage or memory insufficient | Operation rejected/cancelled with explicit resource reason | Do not evict in-use/pinned content; release acquired resources | Storage pressure, cache pinning, resource reservation/release tests |
| Runtime unsupported/load failure/crash | Runtime failed; session result not successful | Contain runtime failure, release reservations, retain verified files, do not remote-fallback | Adapter, isolation, crash-containment and retry tests |
| Session cancellation/timeout | Turn cancelled or explicit stop failure | Do not report complete output; do not duplicate completed turns on retry | Cancellation acknowledgement, retry idempotency and partial-output tests |

### 3. Observability and operations not selected

This parent baseline does not select a telemetry platform, log schema, metric names, trace exporter, retention duration, crash-report destination, alert threshold, backup engine, restore mechanism, local encryption technology, cache path, update service or operational SLO. Those require child specifications and/or explicit owner decisions. Diagnostics requirements are limited to actionable non-sensitive status and redaction boundaries; they are not evidence of an implemented observability system.

The existing project-level local-operation concept OPS-02 is refined by this entry, not replaced. The AI Compute Network and Blockchain Network have separate node/validator/operations ownership and do not become local inference recovery dependencies.

## WP-IDENTITY-001 — Identity lifecycle operations, audit and recovery requirements — MAP-WP-IDENTITY-001-001 — 2026-12-09

**Evidence baseline:** main `1c9a173640e60bdd978c71ec5ae359459e146a3f`; OUT-001 §§10–13; source §§9.3, 10, 18–19 and 28.1–28.5. This is an operational-requirements map; no running identity service, monitoring pipeline or recovery utility is evidenced.

### Operational responsibilities and events

| Operations ID | Domain responsibility / trigger | Required observable record or outcome | Owner / current state |
|---|---|---|---|
| `MAP-WP-IDENTITY-001-OPS-001` | Principal enrollment and owner/network/node binding | Record the claim, evidence-review decision, owner approval/rejection, node registration and effective membership state with attributable time/authority. Missing/conflicting evidence remains pending/rejected. | WP-IDENTITY-002 (007/008); specification only. |
| `MAP-WP-IDENTITY-001-OPS-002` | Role grant, denial and eligibility change | Record the exact role/purpose, approving domain, eligibility basis, effective state and affected consumers; do not infer other roles from a grant. | WP-IDENTITY-004 (011/012) plus role-owning domains; no enforcement/logging service found. |
| `MAP-WP-IDENTITY-001-OPS-003` | Credential registration and rotation | Record credential-purpose association, verification result, cutover/effective state and bounded overlap; never record secret material. | WP-IDENTITY-003 (009/010); crypto/custody and rotation method open. |
| `MAP-WP-IDENTITY-001-OPS-004` | Suspension and revocation | Record initiator/authority, affected role, reason, effective point and propagation state; consumers reject future privileged actions after effective revocation. Unknown propagation is not reported as complete. | WP-IDENTITY-005 (013/014); no revocation worker/cache service found. |
| `MAP-WP-IDENTITY-001-OPS-005` | Ownership dispute, recovery or device replacement | Keep recovery pending until evidence and role eligibility are re-established; restore only explicit approved roles and preserve historical attribution. | WP-IDENTITY-002/005/006; recovery proof/quorum/appeal remain open. |
| `MAP-WP-IDENTITY-001-OPS-006` | Validator lifecycle operations | Preserve validator-specific registration, active/standby/inactive, exit, unbonding, suspension and slashing state separately from ordinary account/node identity. | Validator/consensus work packages; protocol implementation/thresholds open. |
| `MAP-WP-IDENTITY-001-OPS-007` | Verifier committee eligibility and conflict review | Record eligible pool, common-control/conflict evaluation, committee membership and whether both full 100-member non-overlapping committees were formed; otherwise keep order Pending Verification. | WP-IDENTITY-006 (015/016) and verification-domain owners; no selector found. |
| `MAP-WP-IDENTITY-001-OPS-008` | Security audit and privacy operations | Capture grants/denials, owner/node changes, credential lifecycle and committee decisions while excluding private keys, recovery secrets and unnecessary identity attributes. | Safety/privacy and operations domains; no telemetry/redaction implementation found. |

### Failure containment and recovery boundaries

- Unknown, missing or contradictory identity proof: no privileged activation; retain pending/rejected evidence and a review path.
- Suspected credential compromise: suspend/revoke the affected purpose/role, deny future use, assess co-hosted roles independently and preserve prior signed evidence.
- Revocation propagation unavailable or unconfirmed: treat affected privileged authorization as unknown/denied until consumer reconciliation; never silently accept stale authority.
- Recovery or ownership transfer interrupted: preserve an explicit pending/unknown state; do not restore wallet, validator, verifier or unrelated node roles by implication.
- Conflicted/ineligible verifier: remove from future selection and re-evaluate committee completeness under the approved procedure; do not mark an undersized/overlapping committee complete.
- Historical signature verification: distinguish signing before effective revocation, after effective revocation, and indeterminate because required signing-time evidence is missing. Current revocation does not erase historical attribution.

### Current operations versus target

No identity runtime, audit-event pipeline, alert/monitoring rule, revocation propagation worker, recovery workflow, key-backup system, committee selector or operational playbook implementation was found in the tracked tree at `1c9a173640e60bdd978c71ec5ae359459e146a3f`. Event schemas, log retention, alert thresholds, service-level objectives, recovery quorum, custody, backup/deletion technology and escalation authority remain unspecified. The entries above are requirements for child/operations tasks, not running operational controls.


## WP-NET-CREATE-001 — Distributed compute-network creation and ownership — MAP-WP-NET-CREATE-001-001 — 2026-12-09

**Evidence baseline:** domain baseline `Production/Development/Tasks/WP-NET-CREATE-001/network-creation-domain-baseline.md` §§7–14, especially §10 management backup/recovery, §12 failure scenarios and §13 child ownership; read-only source §§9.3–9.4, 28.1–28.5 and 29; existing Safety and Project Mapping trust/privacy sections. This is a logical operational/recovery map, not an implemented backup service, approved disaster-recovery plan or selected provider/policy.

### Operational ownership and recovery authority

| Operational actor | Permitted responsibility in this domain | Explicit boundary |
|---|---|---|
| Network Owner principal | Authorize management-state backup/restore and approve recovery/ownership actions under the future accepted identity and recovery contracts. | Device possession, backup possession, display alias or node membership is not proof of owner authority. |
| Explicitly delegated recovery actor | Execute only the delegated and attributable recovery action after its scope and validity are verified. | Delegation does not silently grant wallet, Validator, Task Verifier, treasury or general node administration rights. |
| Compute Node / owner host | Supply only the stage or device capability and node state needed for its separate compute role. | Compute participation does not create access to management secrets, backup custody or restore authority. |
| Operations / audit consumer | Observe integrity, backup/restore outcomes, state reconciliation and attributable changes. | Must not receive private keys, recovery secrets, private prompts or unnecessary identity proof. |
| Blockchain Network roles | Continue their separate ledger/validator/verifier/wallet/treasury responsibilities. | No compute-network recovery or owner action implicitly grants chain authority. |

### Management-state inventory and backup boundary

| Record family | Minimum recovery/reconciliation concern | Evidence needed before trust | Ownership |
|---|---|---|---|
| Network identity and owner reference | Network ID and ownership binding remain unique and attributable. | Exact Network identity, owner-reference revision and integrity result. | WP-NET-CREATE-004/006 |
| Network configuration and management revision | Restored configuration is not silently treated as the latest or overwritten without visibility. | Snapshot/revision identity, source and restore decision. | WP-NET-CREATE-004/006 |
| Model Manifest and Partition Map references | Restore does not silently revert or substitute the exact model/partition revision. | Model revision, provenance/licence evidence and Partition Map revision. | WP-NET-CREATE-002/006 |
| Defined Tasks and task-management metadata | Restored management state is consistent with the accepted Network and revision. | Record identity, revision and relationship to Network. | WP-NET-CREATE-005/006 |
| Reward Settings and payout-address references | Financial references are not changed by a stale or unauthorized restore. | Owner-authorized revision comparison and audit trail. | WP-NET-CREATE-004/006; economic policy remains separate |
| Ownership, delegation and management records | Stale owner/device authority is not silently revived. | Authority revision, effective revocation state and attributable recovery grant. | WP-NET-CREATE-004/006 |
| Required management logs and audit history | Historical actor, reason, action and restored revision remain traceable. | Log integrity and redaction review. | WP-NET-CREATE-006 and operations/security tasks |
| Backup metadata and integrity evidence | Backup is attributable to a Network and a management revision; integrity can be checked before use. | Backup identity, revision, time/source and integrity result; possession alone is insufficient authority. | WP-NET-CREATE-006 |

Private keys, credentials, recovery secrets and private prompts are not ordinary backup inventory fields or log payloads. Their storage/custody design is reserved for owner-approved identity/security decisions and WP-NET-CREATE-004/006.

### Logical backup and recovery workflow

The sequence below maps required guard points; it does not prescribe a backup provider, encryption algorithm, schedule, topology, RPO/RTO or persisted state enum.

| Sequence | Logical operation | Guard / expected outcome | Evidence and owner |
|---|---|---|---|
| 1 — Backup requested | An attributable management backup operation is initiated for a specific Network. | Request identifies Network and relevant management revision; no backup is assumed available merely because a request was made. | WP-NET-CREATE-006; attributable operation/audit context. |
| 2 — Authority checked | Verify Network Owner or validly delegated recovery/backup authority. | Missing, stale, conflicting or indeterminate authority denies or leaves the operation pending. | WP-NET-CREATE-004/006; authority decision evidence. |
| 3 — Inventory frozen for review | Identify required management record families and revision relationships. | Required records are present or explicitly marked unavailable; secrets and private prompts are excluded from ordinary artifacts/logs. | Inventory/revision evidence; WP-NET-CREATE-006. |
| 4 — Backup integrity established | Verify that the produced backup can be attributed and its integrity checked. | Unknown/failed integrity is not promoted to trusted/available recovery evidence. | Backup identity, version and integrity result; exact mechanism remains open. |
| 5 — Backup recorded | Associate the backup with the target Network and management revision. | Retain a traceable record without publishing secret contents to members or the blockchain. | Backup manifest/index and audit event; WP-NET-CREATE-006. |
| 6 — Recovery requested | Owner-authorized recovery begins after original device loss, corruption or other accepted trigger. | Recovery is a distinct operation with its own authority and reason; backup possession alone is not authorization. | WP-NET-CREATE-004/006; recovery request evidence. |
| 7 — Restore preflight | Verify backup identity, integrity, version, Network binding, authority and relevant model/partition revisions. | Missing, stale, conflicting or corrupt evidence blocks safe activation; expose version differences rather than silently reverting them. | Preflight decision record; WP-NET-CREATE-006. |
| 8 — Restore staged state | Apply only the authorized management-state revision under the downstream recovery contract. | Partial restore remains non-active / recovery-required; detailed atomicity and rollback are child-owned. | Restore outcome and record lineage; WP-NET-CREATE-005/006. |
| 9 — Reconcile identities and references | Reconcile Network ID, owner reference, model/partition references, membership and management records. | No stale owner/device authority, conflicting Network membership or wrong model revision is silently accepted. | Reconciliation record; WP-NET-CREATE-004/006. |
| 10 — Authorize activation | Verify all required restore and membership preconditions and obtain the accepted owner/recovery decision. | Active is exposed only when the downstream transaction/recovery contracts confirm the required state. | Final authorization and integrity evidence; WP-NET-CREATE-005/006. |
| 11 — Preserve audit | Record actor, reason, source backup/revision, result and restored revision. | Recovery does not erase historical management actions; secret/private data remain redacted. | Append-only audit evidence; WP-NET-CREATE-006 / operations. |

### Failure detection, containment and observability

| Observation / trigger | Safe operational response | Evidence to retain | Not specified by this parent |
|---|---|---|---|
| Backup is missing, stale, corrupt or integrity cannot be checked | Do not trust or activate from it; preserve recovery-required/pending outcome and seek a valid authorized copy. | Backup identifier, target revision, failed check and actor/time. | Integrity algorithm, storage provider, retry schedule or retention period. |
| Owner device is lost or compromised | Do not infer that management authority is lost or transferred solely from device possession; invoke the approved recovery/authority process and assess stale-device revocation. | Owner/recovery decision, affected device reference, authority revision and revocation result. | Device-attestation mechanism, identity provider and revocation transport. |
| Restore partially applies or outcome is indeterminate | Keep Network non-active until transaction outcome and management references are reconciled. | Last confirmed revision, partial/unknown outcome, recovery attempt and reconciliation result. | Transaction store, compensation algorithm and atomicity implementation. |
| Model/partition or configuration revision differs from backup | Surface the difference and require an explicit accepted owner decision; do not silently downgrade or overwrite. | Before/after revision identifiers and decision attribution. | Automatic migration policy or revision-selection algorithm. |
| Old device/credential still appears authorized | Deny or quarantine privileged action until effective authority state is reconciled; do not silently revive old authorization. | Revocation request, effective state, consumers reconciled and unresolved consumers. | Key rotation, credential revocation worker and propagation SLA. |
| Audit/log integrity or redaction fails | Preserve the event as a security/operations issue; restrict exposure and do not write raw secrets into diagnostic logs. | Redacted failure record, integrity decision and remediation owner. | Log platform, schema, retention/deletion policy and alert thresholds. |
| Recovery authority is disputed or unavailable | Do not promote backup possession or node membership to owner authority; hold the affected recovery operation. | Competing claims and unresolved authority evidence with restricted access. | Dispute adjudication process and recovery quorum. |

### Recovery acceptance and evidence mapping

| Acceptance | Operational mapping | Required downstream proof |
|---|---|---|
| ACC-005 — owner management plane and records | Inventory, authority, backup attribution, redaction and role boundaries above. | WP-NET-CREATE-004 owner permission/secret controls and WP-NET-CREATE-006 management record/backup implementation. |
| ACC-007 — owner-device-independent recoverability | Steps 6–11, identity/revision reconciliation and stale-device handling. | WP-NET-CREATE-006 backup integrity, authorized restore, replacement-device reconciliation, stale-authority removal and executed recovery drill. |

### Operational readiness and owner-reserved decisions

No backup provider, cloud/on-prem topology, encryption/custody algorithm, hardware security module, key store, recovery quorum, backup frequency, retention period, data residency, RPO, RTO, service-level objective or revocation propagation target is selected here. These are open architecture/security/operations/owner decisions; choosing them would change a material control or operational contract.

**Observed implementation state:** the inspected tracked scope contains the domain baseline and mapping documents, but no Network backup executor, restore service, recovery API, snapshot/persistence layer, restore reconciliation worker, device-revocation service, operational alert pipeline or completed recovery drill was found. All procedures in this section are requirements and review oracles, not running controls or verified disaster-recovery capability.
