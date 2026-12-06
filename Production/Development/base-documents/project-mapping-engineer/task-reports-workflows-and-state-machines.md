# Workflows and state machines

- **Map element / partition:** MAP-WF-001
- **Map update:** MAP-WP-ARCH-001-001
- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Revision:** baseline map revision 1
- **Evidence scope:** main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33; task working revision 6cec3513f713d73fd8ea3dc0af3e4f0e65a0bacf
- **Current-state summary:** repository inspection found no application source/project/solution or executable product artifact in the main tree; product capabilities below are source-defined unless explicitly labelled otherwise.
- **Status vocabulary:** verified_implemented, source_defined, approved_planned, proposed_unapproved, inferred_unverified, unknown, conflict.

## 1. Scope and modelling rule

This is a high-level workflow map. It records source-defined steps and meaningful state distinctions; it is not the detailed executable UML state machine or protocol specification. Detailed transitions, guards, retries, timeout/cancellation/compensation and event schemas belong to the assigned child Tasks.

## 2. Workflow catalogue

### MAP-WF-001 — Local inference
1. User chooses Run Model Locally.
2. Catalogue presents available model/version information.
3. Hardware compatibility evaluates CPU, GPU, RAM, VRAM, storage, drivers and runtime compatibility.
4. Compatibility is shown as Compatible, Compatible with Performance Warning or Not Compatible; the 20% margin is an initial source rule and requires real benchmarking.
5. Model is acquired from an official source, exact version/integrity and licence are reviewed, then local execution is available.
6. Result and local history are recorded without inventing network participants.
- Owners: WP-AI-LOCAL-001 and WP-MODEL-001.
- Current implementation: not verified_implemented.

### MAP-WF-002 — Create an AI Compute Network
1. Select model suitable for partitioning.
2. Assess resources and minimum executable stage requirements.
3. Establish owner identity/configuration and network manifest.
4. Divide model into sequential stages.
5. Allocate stages and backup coverage based on measured capability.
6. Initialize the network and show management dashboard.
7. Run Network Test covering connectivity, transfer speed, latency, packet loss, runtime compatibility, stage order, end-to-end execution and uncovered stages.
- Owners: WP-NET-CREATE-001 and WP-NET-OPS-001.
- Open: stage granularity, model support, topology and recovery policy.

### MAP-WF-003 — Join an existing network
1. Enter network ID or receive invitation.
2. Review model/resources.
3. Run hardware compatibility.
4. Estimate supported stages.
5. Set user-controlled resource limits.
6. Submit join request.
7. Owner approves and node is registered.
- Owners: WP-NET-JOIN-001 and WP-IDENTITY-001.
- Node alias is display-only, not authority.

### MAP-WF-004 — Marketplace order to delivery and settlement
1. Customer discovers service in Explore.
2. Review public details, then Continue and supply required inputs.
3. Create order/contract with accepted terms snapshot.
4. Complete in-app or approved external payment verification.
5. After applicable payment gate, queue execution.
6. Provider runs task locally or on compute network.
7. Provider uploads final deliverable to private storage.
8. Customer receives/downloads the order-bound delivery.
9. Customer selects Satisfied or Not Satisfied; no response is No Feedback. A dispute is separate.
10. Create/complete the Project Settlement Record.
11. Stage 1: 100 independent task verifiers; 80/20 threshold.
12. Stage 2: separate 100-member non-overlapping audit committee; 90/10 threshold.
13. After both stages pass, execute idempotent Final Settlement and record final hash/events.
- Owners: WP-MARKET-001, WP-ORDER-001, WP-DELIVERY-001, WP-FEEDBACK-001, WP-SETTLEMENT-RECORD-001, WP-VERIFY-STAGE1-001, WP-VERIFY-STAGE2-001 and WP-SETTLEMENT-FINAL-001.

## 3. Source-defined states and distinctions

| Lifecycle | Distinction that must remain explicit | Evidence |
|---|---|---|
| Hardware compatibility | Compatible / Compatible with Performance Warning / Not Compatible | §5 |
| Network member connection | Active / Inactive / Weak Connection / Unavailable | §11 |
| Customer feedback | Satisfied / Not Satisfied / No Feedback | §§13, 22 |
| Dispute | Separate from Not Satisfied; negative feedback alone is not misconduct proof | §22 |
| Order/payment | Payment Pending / applicable payment verification and queue admission; full transition contract belongs to WP-ORDER children | §§12–13 |
| Verification | Stage 1 pass/fail and independent Stage 2 audit outcome | §§24–25 |
| Final settlement | Only after both required verifications; duplicate payout prohibited | §26 |
| Blockchain transaction | Pending/confirmed/finality semantics are not interchangeable; exact state protocol belongs to blockchain/payment child Tasks | §§12, 15, 31 |

## 4. Failure and recovery boundaries

- Network latency and packet loss degrade stage-to-stage pipeline progress.
- Heterogeneous hardware may invalidate stage placement assumptions.
- Node outage or partition requires health detection, backup coverage, checkpoint/failover and prevention of stale outputs.
- Owner-device concentration is a single-point-of-failure risk for management state.
- Insufficient verifier capacity means the order stays Pending Verification; do not lower committee size to force settlement.
- External payment evidence, storage access, customer silence, disputed deliveries and chain finality require distinct handling; detailed rules remain assigned to the corresponding child Tasks.

## 5. Ownership and non-duplication

Detailed local inference and Defined Task sequences: WP-ARCH-011. Compute network formation/recovery: WP-ARCH-012. Marketplace order/payment sequences: WP-ARCH-013. Delivery/feedback/two-stage settlement sequences: WP-ARCH-014. WP-ARCH-001 records only this cross-domain overview.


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

- Production/task-decomposition/main-document.md §1, lines 54–77; §14, lines 642–683; §17, lines 871–913; §29, lines 1704–1725; §32, lines 1818–1853.
- Detailed source workflows: §5, lines 253–289; §§9–13, lines 424–641; §22, lines 1203–1238; §§24–26, lines 1386–1531.
- Product source blob SHA: 5253d29bd2f70043719777d6335200b498c81ffb.
- Task catalog blob SHA: 34a8805d87fc47ec4d872f7002f62a33f236413c.
- Dependency graph blob SHA: 2a976a99d0f3d7ff369ac6690d012530f57bed09.
- Map update: MAP-WP-ARCH-001-001; Task working revision at mapping activation: 5615f20a12547d571cffb73c56b5e949aece60f2; artifact commit: 5615f20a12547d571cffb73c56b5e949aece60f2.
