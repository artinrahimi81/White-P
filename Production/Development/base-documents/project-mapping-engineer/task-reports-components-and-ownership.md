# Components and ownership

- **Map element / partition:** MAP-COMP-001
- **Map update:** MAP-WP-ARCH-001-001
- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Revision:** baseline map revision 1
- **Evidence scope:** main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33; task working revision 6cec3513f713d73fd8ea3dc0af3e4f0e65a0bacf
- **Current-state summary:** repository inspection found no application source/project/solution or executable product artifact in the main tree; product capabilities below are source-defined unless explicitly labelled otherwise.
- **Status vocabulary:** verified_implemented, source_defined, approved_planned, proposed_unapproved, inferred_unverified, unknown, conflict.

## 1. Ownership model

Ownership in this register means the logical product responsibility or primary task-domain owner derived from the source and Task Catalog. It does not imply a deployed service, existing source-code directory, legal entity, or approved runtime boundary. Task Catalog owner fields are authoritative for work-package accountability; this map records product-level responsibility only.

## 2. Component and subsystem register

| Component ID | Component / responsibility | Primary logical owner | Inputs / outputs | Consumers / collaborators | State |
|---|---|---|---|---|---|
| MAP-COMP-001 | Windows Desktop Shell and Navigation | Desktop Application domain; detailed UI in WP-APP-001 | User actions, page state / visible workflow and status | All user-facing modules | source_defined |
| MAP-COMP-002 | Model Catalogue and Version Provenance | Model catalogue domain (WP-MODEL-001) | Official metadata, model version, hashes, licence / eligibility metadata | Local Runtime, Partition Manager, Explore | source_defined |
| MAP-COMP-003 | Model Licence Review | Model catalogue / compliance owner | Version-specific code, weights and terms / use and redistribution decision | Catalogue, local and distributed execution gates | source_defined |
| MAP-COMP-004 | Local Model Runtime | Local inference domain (WP-AI-LOCAL-001) | Selected model, user prompt, hardware profile / inference result | AI Workspace, Defined Task service | source_defined |
| MAP-COMP-005 | Hardware Compatibility and Profiling | Local/network feasibility domain | CPU/GPU/RAM/VRAM/storage/driver/network measurements / compatibility and capacity evidence | Local Runtime, Network Create/Join, Scheduler | source_defined |
| MAP-COMP-006 | Model Partition Manager | AI Compute Network domain (WP-NET-CREATE-001) | Model/stage metadata and capacity evidence / stage-to-node assignment | Scheduler, Compute Nodes, Backup Manager | source_defined |
| MAP-COMP-007 | Task Scheduler | AI Compute Network domain | Task request, network/node state / stage dispatch and execution progress | Coordinator, Nodes, History | source_defined |
| MAP-COMP-008 | Node Discovery and Admission | Network Join / identity domains | Network invitation/ID, node identity and capability / candidate and admitted members | Coordinator, Node Registry | source_defined |
| MAP-COMP-009 | Network Coordinator / Management State | Network owner-management domain | Network manifest, membership, task/partition state / orchestration state | Scheduler, Backup Manager, dashboard | source_defined |
| MAP-COMP-010 | Backup Node Manager | Network operations domain (WP-NET-OPS-001) | Stage coverage and node health / backup assignments and failover actions | Scheduler, coordinator, compute nodes | source_defined |
| MAP-COMP-011 | Defined Task Authoring | WP-AI-TASK-001 | Service definition, parameters, prompt and variables / publishable task definition | Explore, Order workflow, Local Runtime | source_defined |
| MAP-COMP-012 | Service Registry / Explore | WP-MARKET-001 | Provider/service metadata, category, price, availability / discovery results | Customer, Order workflow | source_defined; registry topology open |
| MAP-COMP-013 | Order and Payment Workflow | WP-ORDER-001 | Customer input, accepted terms, payment evidence / order state and execution eligibility | Scheduler/provider, delivery, settlement | source_defined |
| MAP-COMP-014 | Private Delivery Manager | WP-DELIVERY-001 | Provider outputs, file metadata/hash / authorized customer download | Order workflow, Settlement Record | source_defined; storage implementation unknown |
| MAP-COMP-015 | Feedback and Dispute Workflow | WP-FEEDBACK-001 | Customer response and dispute evidence / feedback/dispute state | Reputation, settlement, verification | source_defined |
| MAP-COMP-016 | Project Settlement Record | WP-SETTLEMENT-RECORD-001 | Order/payment/delivery/feedback/verification data / auditable per-order record and version hash | Verifier committees, settlement, blockchain | source_defined |
| MAP-COMP-017 | AI Task Verification Committees | WP-VERIFY-NODES-001, WP-VERIFY-STAGE1-001, WP-VERIFY-STAGE2-001 | Settlement version/evidence / signed review and audit outcomes | Settlement workflow | source_defined |
| MAP-COMP-018 | Blockchain Core and P2P | WP-CHAIN-001 | Transactions, peers and protocol state / ledger and chain state | Validators, RPC, Explorer, Wallet | source_defined; protocol unknown |
| MAP-COMP-019 | Blockchain Validator | WP-VALIDATOR-001 | Validator identity, key, eligibility and stake / consensus duties and protocol rewards | Blockchain Core | source_defined |
| MAP-COMP-020 | Wallet and Key Management | WP-WALLET-001 | User authorization and key material / address, signatures, balance and transactions | Blockchain transaction system, UI | source_defined; custody decision open |
| MAP-COMP-021 | Native Coin / Reward Accounting | WP-CHAIN-001, WP-REWARD-001, WP-PROTOCOL-REWARDS-001 | Chain events, protocol rules and reward events / ledger balances and reward records | Wallet, validators, providers, nodes | source_defined; economic parameters partly open |
| MAP-COMP-022 | Governance / Coin Rules / Explorer / RPC | WP-CHAIN-001 | Approved protocol and ledger state / query, governance and upgrade interfaces | Wallet, validators, node operators | source_defined; decision and API detail open |

## 3. Accountability and work-package ownership

- Shared high-level system boundaries: WP-ARCH-001.
- Context, actors and operating modes: WP-ARCH-002, WP-ARCH-007, WP-ARCH-008.
- Subsystem responsibilities: WP-ARCH-003, WP-ARCH-009, WP-ARCH-010.
- Data/control-flow views: WP-ARCH-004, WP-ARCH-011–014.
- Cross-domain contract conventions: WP-ARCH-005, WP-ARCH-015–017.
- Quality/failure/Windows decision docket: WP-ARCH-006, WP-ARCH-018–020.
- Domain-specific catalogue and implementation work remain with the primary owners stated in task-catalog.md.

## 4. Current implementation check

At main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33, the repository tree contains no application source or desktop project file. Consequently every product component above is classified source_defined; none is verified_implemented. Task prompts, task folders and architecture documents are project-process artefacts, not executable product components.

## 5. Ownership gaps and risks

- A product responsibility may span multiple implementation modules; final module-level owners and paths are unknown until implementation tasks create and verify them.
- No service/process topology is approved.
- A single physical host may run multiple network roles, but role identity, privileges, keys, stake and audit must remain separate.
- A future code-level ownership map must cite real paths/symbols and update this partition instead of guessing paths now.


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

- Production/task-decomposition/main-document.md §14, lines 642–683; §17, lines 871–913; §32, lines 1818–1853; supporting §§3–13 and §§15–28.
- Primary work-package ownership, scope and child task relationships: Production/Development/task-catalog.md (main blob 34a8805d87fc47ec4d872f7002f62a33f236413c).
- Product source blob SHA: 5253d29bd2f70043719777d6335200b498c81ffb.
- Task catalog blob SHA: 34a8805d87fc47ec4d872f7002f62a33f236413c.
- Dependency graph blob SHA: 2a976a99d0f3d7ff369ac6690d012530f57bed09.
- Map update: MAP-WP-ARCH-001-001; Task working revision at mapping activation: 5615f20a12547d571cffb73c56b5e949aece60f2; artifact commit: 5615f20a12547d571cffb73c56b5e949aece60f2.
