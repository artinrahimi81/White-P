# System architecture and deployment

- **Map element / partition:** MAP-ARCH-001
- **Map update:** MAP-WP-ARCH-001-001
- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Revision:** baseline map revision 1
- **Evidence scope:** main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33; task working revision 6cec3513f713d73fd8ea3dc0af3e4f0e65a0bacf
- **Current-state summary:** repository inspection found no application source/project/solution or executable product artifact in the main tree; product capabilities below are source-defined unless explicitly labelled otherwise.
- **Status vocabulary:** verified_implemented, source_defined, approved_planned, proposed_unapproved, inferred_unverified, unknown, conflict.

## 1. Logical architecture views

This partition describes source-defined logical boundaries and deployment concerns. It does not choose a UI framework, runtime, peer protocol, service host, process model, database, container or physical deployment topology. Those are either assigned to child Tasks or require owner approval.

## 2. System context (C4-style level 1; descriptive, not implementation proof)

The system boundary is the Windows-first WHITE-P application and its two related but independent network systems. External dependencies include official model repositories, internet/network participants, private object storage, external payment/FX services where used, and Windows build/release infrastructure.

## 3. Logical containers / subsystems (C4-style level 2)

| Container ID | Logical container / subsystem | Responsibility | Network / trust domain | State |
|---|---|---|---|---|
| MAP-ARCH-C-001 | Windows Desktop Application | User journeys, navigation, settings and operational surfaces | User device | source_defined |
| MAP-ARCH-C-002 | Local Model Runtime | Execute the complete model on the local device | Local compute | source_defined; runtime unknown |
| MAP-ARCH-C-003 | AI Compute Control Plane | Network identity, configuration, partition map, task scheduling and node management | Compute management | source_defined |
| MAP-ARCH-C-004 | AI Compute Data Plane | Execute assigned model stages and transfer intermediate outputs | Compute-node network | source_defined |
| MAP-ARCH-C-005 | Model Catalogue / Provenance | Versioned metadata, official source, integrity and licence eligibility | Application / external repositories | source_defined |
| MAP-ARCH-C-006 | Service / Marketplace Domain | Defined Tasks, service listing, discovery and service detail | Application/business domain | source_defined |
| MAP-ARCH-C-007 | Order / Payment / Delivery Domain | Order contracts, payment gate, execution handoff and private delivery | Business / financial domain | source_defined |
| MAP-ARCH-C-008 | Settlement and AI Task Verification | Settlement record, evidence, two verification stages and outcome | Verification domain | source_defined |
| MAP-ARCH-C-009 | Blockchain Node / Ledger Domain | Blockchain core, peer network, transaction validation, consensus and ledger | Blockchain network | source_defined |
| MAP-ARCH-C-010 | Wallet / Identity / Governance Domain | Wallet functions, role identities, governance and key lifecycle | Identity / financial trust domain | source_defined; custody unknown |
| MAP-ARCH-C-011 | Private Delivery Storage | Private object storage, file manifest and controlled customer download | Application storage boundary | source_defined; provider/runtime unknown |

## 4. Logical decomposition (C4-style level 3)

### AI Compute Network
- Compute Nodes execute model stages.
- Model Runtime executes assigned work.
- Model Partition Manager describes stage/partition assignment.
- Task Scheduler coordinates work dispatch.
- Node Discovery locates participants.
- Network Coordinator manages network state and orchestration.
- Backup Node Manager supports stage coverage and failure recovery.
- Task Verification System is a distinct verification concern and must not be conflated with blockchain consensus.

### Blockchain Network
- Blockchain Core maintains the ledger protocol.
- P2P Network provides peer connectivity/synchronization.
- Transaction System validates and processes transactions.
- Consensus Mechanism coordinates block agreement/finality; actual mechanism remains undecided.
- Blockchain Validators participate under a distinct role.
- Native Coin, Wallet, Explorer, RPC/API and Network Governance remain separate responsibility areas.

## 5. Deployment and runtime state

| Deployment concern | Source-defined expectation | Current observed state |
|---|---|---|
| Desktop platform | Windows-first initial release | no verified application target/project in main tree |
| UI language | English | no runnable UI observed |
| Local inference | Full model runs on user's device | no runtime observed |
| Distributed compute | Sequential model stages across different computers | no live nodes/runtime observed |
| Blockchain | Separate network with its own roles and ledger | no chain implementation observed |
| Model files | Download from official sources; per-version integrity/licence review | no verified catalogue/download code observed |
| Delivery storage | Private object storage and order-bound access | no configured storage service evidenced |
| CI/build | Windows runner and manifest-based build gate | manifest pending_decision; no product target |

## 6. Architectural boundaries

1. A local model runtime is not the distributed compute scheduler.
2. The compute coordinator/control plane is not a model layer or stage.
3. Compute network membership is not blockchain validation eligibility.
4. Task Verification is not AI model inference correctness, and neither is blockchain consensus.
5. The blockchain network is not the private delivery file store.
6. Payment confirmation, chain finality, customer feedback, verification results and final settlement are separate events/states.

## 7. Child ownership

WP-ARCH-002/007/008 own detailed system context, actor catalogue and operating modes. WP-ARCH-003/009/010 own subsystem and responsibility decomposition. WP-ARCH-004/011–014 own sequence/data/control-flow models. WP-ARCH-005/015–017 own interface/event/idempotency contracts. WP-ARCH-006/018–020 own quality/failure decision records and the Windows technology/product-build decision.

No child Task is declared done or implemented by this map.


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

- Production/task-decomposition/main-document.md §§1–2, lines 54–93; §14, lines 642–683; §17, lines 871–913; §29, lines 1704–1725; §32, lines 1818–1853.
- Supporting product views: §3, lines 94–220; §§4–5, lines 221–289; §§9–11, lines 424–563; §§15–19, lines 684–1035; §28, lines 1642–1703.
- Product source blob SHA: 5253d29bd2f70043719777d6335200b498c81ffb.
- Task catalog blob SHA: 34a8805d87fc47ec4d872f7002f62a33f236413c.
- Dependency graph blob SHA: 2a976a99d0f3d7ff369ac6690d012530f57bed09.
- Map update: MAP-WP-ARCH-001-001; Task working revision at mapping activation: 5615f20a12547d571cffb73c56b5e949aece60f2; artifact commit: 5615f20a12547d571cffb73c56b5e949aece60f2.
