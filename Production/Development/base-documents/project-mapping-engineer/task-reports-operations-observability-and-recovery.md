# Operations, observability and recovery

- **Map element / partition:** MAP-OPS-001
- **Map update:** MAP-WP-ARCH-001-001
- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Revision:** baseline map revision 1
- **Evidence scope:** main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33; task working revision 6cec3513f713d73fd8ea3dc0af3e4f0e65a0bacf
- **Current-state summary:** repository inspection found no application source/project/solution or executable product artifact in the main tree; product capabilities below are source-defined unless explicitly labelled otherwise.
- **Status vocabulary:** verified_implemented, source_defined, approved_planned, proposed_unapproved, inferred_unverified, unknown, conflict.

## 1. Operational responsibility map

The product source requires observable node/network state, model/runtime compatibility, stage coverage and recovery. It does not set approved numeric service-level objectives, production operating model, telemetry backend, retention period, backup provider or incident-response implementation. This partition therefore records operational concerns and required evidence rather than prescribing infrastructure.

## 2. Operational components and signals

| Operation ID | Concern | Source-visible signal / control | Owner Task | State |
|---|---|---|---|---|
| MAP-OPS-001 | Hardware readiness | CPU/GPU/RAM/VRAM/storage/drivers/runtime capacity and 20% initial margin | WP-AI-LOCAL-001 / WP-NET-CREATE-001 | source_defined; benchmark pending |
| MAP-OPS-002 | Node health | Active, Inactive, Weak Connection, Unavailable; last-seen and contribution | WP-NET-OPS-001 | source_defined |
| MAP-OPS-003 | Network test | Connectivity, transfer speed, latency, packet loss, runtime compatibility, stage order and complete request | WP-NET-OPS-001 | source_defined |
| MAP-OPS-004 | Stage coverage | Allocated stage coverage separate from backup coverage | WP-NET-OPS-001 | source_defined |
| MAP-OPS-005 | Compute continuity | Backup node coverage, checkpoint, last valid state and failover/recovery | WP-NET-OPS-001 | source-defined need; mechanism detailed by child task |
| MAP-OPS-006 | Management-plane continuity | Encrypt and back up critical state; avoid owner device as sole recovery source | WP-NET-CREATE-001 / WP-SECURITY-001 | source_defined |
| MAP-OPS-007 | Model supply chain | Exact source/version, integrity, runtime compatibility and licence eligibility | WP-MODEL-001 / WP-AI-LOCAL-001 | source_defined |
| MAP-OPS-008 | Delivery operations | Private storage, access control, file type/size checks, hash, scanning and download authorization | WP-DELIVERY-001 | source_defined |
| MAP-OPS-009 | Ledger operations | Chain synchronization, peer status, block/finality and transaction state | WP-CHAIN-001 | source_defined; protocol and targets open |
| MAP-OPS-010 | Verification capacity | 100-member Stage 1 committee and disjoint 100-member Stage 2 committee | WP-VERIFY-NODES-001 | source-defined requirement; actual capacity unknown |

## 3. Failure scenarios and recovery evidence

| Failure ID | Trigger / impact | Required detection or containment | Recovery / evidence needed |
|---|---|---|---|
| MAP-OPS-F-001 | High latency or packet loss degrades Pipeline Parallelism | Measure per-link latency, bandwidth and loss; surface Weak Connection | Benchmark and network-test results; scheduling/fallback policy |
| MAP-OPS-F-002 | Heterogeneous resource profiles produce unbalanced stages | Hardware profiling and stage benchmark | Reassignment evidence; capacity/compatibility record |
| MAP-OPS-F-003 | Compute node disconnects or becomes unavailable | Health/last-seen state and stage coverage monitoring | Checkpoint/failover to last valid state; proof stale output not accepted |
| MAP-OPS-F-004 | Owner device or coordinator is unavailable | Redundancy of critical management data; backup visibility | Restore/recovery rehearsal that proves owner-device is not a single point of failure |
| MAP-OPS-F-005 | Model file/version mismatch or licence invalidity | Exact version/integrity/licence gate | Block execution/distribution until provenance and eligibility are resolved |
| MAP-OPS-F-006 | Private object storage access error or exposure | Order/customer authorization and audit | Containment, revocation, secure restore and access evidence |
| MAP-OPS-F-007 | Insufficient independent verification nodes | Eligibility and non-overlap/capacity check | Keep order Pending Verification; do not weaken committee requirement |
| MAP-OPS-F-008 | Chain partition/reorganization or pending finality | Transaction/chain observation under approved protocol | Exact finality/reconciliation handling; details remain open |

## 4. Observability boundaries

Known source-required signals include node identity/alias, assigned stages, resource contribution, connection status, last seen, network test dimensions, active/backup coverage, blockchain synchronization/block height/peers/transaction status, order/delivery status and verifier activity. Metrics names, export format, log/trace schema, alert thresholds, operator dashboards and data retention are unknown.

## 5. Reliability and performance targets

No numeric latency, throughput, RTO, RPO, availability, error-rate, storage-retention or scale target is approved by WP-ARCH-001. The 20% hardware margin and two 100-node committee requirement are source constraints, not an application-wide SLO. Numeric requirements and test protocols belong to WP-ARCH-018/019 and relevant network/identity/security child tasks.

## 6. Operational ownership gaps

The source distinguishes the owner/control plane from model execution, but does not establish a final multi-operator support model, infrastructure vendor, monitoring stack, backup topology, secure update process, recovery authority or production escalation path. Keep these unknown until the owning Tasks and approvals resolve them.


## Evidence and revision

- **Map update:** MAP-WP-ARCH-001-001
- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Inspected main commit:** 17da7e9bdbd33f7db1b7f249bcbed7056690ec33
- **Task working baseline commit:** 6cec3513f713d73fd8ea3dc0af3e4f0e65a0bacf
- **Authoritative source blob:** 5253d29bd2f70043719777d6335200b498c81ffb
- **Graph blob:** 2a976a99d0f3d7ff369ac6690d012530f57bed09
- **Catalog blob:** 34a8805d87fc47ec4d872f7002f62a33f236413c
- **Mapping method:** source-to-task-to-capability/component-to-interface/data/workflow-to-acceptance/evidence traceability; current observed repository state is separated from source-defined target state.
- **Confidence rule:** no source requirement, plan, prompt or work-log statement is treated as proof of implemented behavior.


## Source references and evidence — main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33

- Production/task-decomposition/main-document.md §14, lines 642–683; §29, lines 1704–1725.
- Operational source constraints: §5, lines 253–289; §§9–11, lines 424–563; §13, lines 618–641; §§15, 18–19, lines 684–1035; §§21, 28, lines 1143–1202 and 1642–1703; §31, lines 1745–1817.
- Product source blob SHA: 5253d29bd2f70043719777d6335200b498c81ffb.
- Task catalog blob SHA: 34a8805d87fc47ec4d872f7002f62a33f236413c.
- Dependency graph blob SHA: 2a976a99d0f3d7ff369ac6690d012530f57bed09.
- Map update: MAP-WP-ARCH-001-001; Task working revision at mapping activation: 5615f20a12547d571cffb73c56b5e949aece60f2; artifact commit: 5615f20a12547d571cffb73c56b5e949aece60f2.
