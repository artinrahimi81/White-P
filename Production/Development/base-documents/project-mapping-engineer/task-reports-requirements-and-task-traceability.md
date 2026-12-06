# Requirements and Task traceability

- **Map element / partition:** MAP-REQ-001
- **Map update:** MAP-WP-ARCH-001-001
- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Revision:** baseline map revision 1
- **Evidence scope:** main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33; task working revision 6cec3513f713d73fd8ea3dc0af3e4f0e65a0bacf
- **Current-state summary:** repository inspection found no application source/project/solution or executable product artifact in the main tree; product capabilities below are source-defined unless explicitly labelled otherwise.
- **Status vocabulary:** verified_implemented, source_defined, approved_planned, proposed_unapproved, inferred_unverified, unknown, conflict.

## 1. Traceability convention

A requirement is assigned a stable MAP-scoped identifier for navigation. IDs in this file are map documentation IDs, not Task IDs and never belong in dependency-graph.json. Source section is authoritative; Task IDs identify the project work package assigned to elaborate or implement the requirement. A Task status is not evidence that the underlying product capability exists.

## 2. Source-to-Task-to-capability register

| Requirement ID | Source concern | Source-defined capability / constraint | Relevant Task IDs | Map destination | State |
|---|---|---|---|---|---|
| MAP-REQ-001 | §1 | Windows open-source AI application; local and distributed operation | WP-ARCH-001, WP-ARCH-002, WP-ARCH-003, WP-APP-001, WP-AI-LOCAL-001 | MAP-SYS, MAP-ARCH, MAP-COMP | source_defined |
| MAP-REQ-002 | §1.1 | Distributed inference uses Pipeline Parallelism; not the same as Tensor Parallelism | WP-ARCH-001, WP-ARCH-004, WP-NET-CREATE-001, WP-NET-OPS-001 | MAP-ARCH, MAP-IFC, MAP-WF | source_defined |
| MAP-REQ-003 | §1.2, §14 | Compute network and blockchain network are independent but related infrastructures | WP-ARCH-001, WP-ARCH-003, WP-ARCH-005, WP-CHAIN-001 | MAP-ARCH, MAP-COMP, MAP-IFC | source_defined |
| MAP-REQ-004 | §2 | Initial platform is Windows; UI language English; open-source direction | WP-ARCH-001, WP-APP-001, WP-ARCH-020 | MAP-SYS, MAP-ARCH, MAP-DEC | source_defined |
| MAP-REQ-005 | §§4–5 | Model catalogue, source/version provenance, licence checks, hardware compatibility and local execution | WP-MODEL-001, WP-AI-LOCAL-001, WP-ARCH-004 | MAP-DOM, MAP-IFC, MAP-SEC | source_defined |
| MAP-REQ-006 | §§6–7 | Defined Task authoring, parameters/prompting and task/order history | WP-AI-TASK-001, WP-AI-HISTORY-001, WP-ARCH-004 | MAP-DOM, MAP-WF, MAP-IFC | source_defined |
| MAP-REQ-007 | §§8, 20, 22, 27 | Distinct reward origins, Reputation, Popularity Percentage, feedback and protocol rewards | WP-REWARD-001, WP-REPUTATION-001, WP-PROTOCOL-REWARDS-001, WP-ARCH-004 | MAP-DOM, MAP-WF, MAP-DEC | source_defined; selected formulas/proposals vary by section |
| MAP-REQ-008 | §§9–11 | Create/join/manage compute networks, stage assignment, Network Test, coverage, backup and node state | WP-NET-CREATE-001, WP-NET-JOIN-001, WP-NET-OPS-001, WP-ARCH-002, WP-ARCH-004 | MAP-ARCH, MAP-WF, MAP-OPS | source_defined |
| MAP-REQ-009 | §§12–13 | Explore, service discovery, order intake, payment, execution, delivery and settlement workflow | WP-MARKET-001, WP-ORDER-001, WP-DELIVERY-001, WP-SETTLEMENT-FINAL-001, WP-ARCH-004 | MAP-DOM, MAP-WF, MAP-IFC | source_defined |
| MAP-REQ-010 | §§14, 17 | Network separation and distinct compute/full-node/validator/task-verifier roles | WP-ARCH-001, WP-ARCH-003, WP-IDENTITY-001, WP-CHAIN-001, WP-VALIDATOR-001, WP-VERIFY-NODES-001 | MAP-SYS, MAP-COMP, MAP-SEC | source_defined |
| MAP-REQ-011 | §§15–19 | Native blockchain/coin, wallet, validators, task-verification committees and distinct responsibilities | WP-CHAIN-001, WP-WALLET-001, WP-VALIDATOR-001, WP-VERIFY-NODES-001 | MAP-DOM, MAP-COMP, MAP-WF, MAP-DEC | source_defined; consensus/custody open |
| MAP-REQ-012 | §§21–26 | Private delivery, feedback, settlement record, independent verification stages and final settlement | WP-DELIVERY-001, WP-FEEDBACK-001, WP-SETTLEMENT-RECORD-001, WP-VERIFY-STAGE1-001, WP-VERIFY-STAGE2-001, WP-SETTLEMENT-FINAL-001 | MAP-DOM, MAP-WF, MAP-IFC, MAP-SEC | source_defined |
| MAP-REQ-013 | §§28–29 | Node, data, wallet, chain and management security; privacy and resilience risks | WP-SECURITY-001, WP-NET-OPS-001, WP-MAINNET-READINESS-001, WP-ARCH-006 | MAP-SEC, MAP-OPS, MAP-DEC | source_defined; controls not proven implemented |
| MAP-REQ-014 | §32 | Each order has its own auditable settlement record binding payment, delivery, feedback, verification, rewards and final settlement | WP-SETTLEMENT-RECORD-001, WP-SETTLEMENT-FINAL-001, WP-ARCH-001 | MAP-DOM, MAP-IFC, MAP-WF | source_defined |

## 3. Bidirectional navigation

- **From source to Tasks:** use the register above; exact Task title, type and direct prerequisites are authoritative in task-catalog.md and dependency-graph.json at main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33.
- **From Task to source:** WP-ARCH-001 maps to §§1, 2, 14, 17, 29, 32 and owns the common domain boundary only. WP-ARCH-002–006 and the leaf tasks own detailed context, components, flows, contracts, quality/failure and Windows decision artifacts.
- **From capability to component:** use MAP-COMP IDs in the components partition; this file does not create another component catalogue.
- **From component to interface/data:** follow MAP-IFC and MAP-DOM identifiers.
- **From acceptance to tests:** follow MAP-TST. A test plan or Task definition is not a test result.

## 4. Dependency semantics

The main graph contains only task prerequisites (id, depends_on, status). It is not a runtime dependency map. Runtime calls, data flows, deployment relationships and event interactions belong to the relevant map partitions. Current graph node WP-ARCH-001 is not_started on main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33; the selected work branch records it in_progress at 6cec3513f713d73fd8ea3dc0af3e4f0e65a0bacf. This branch scheduling state is not a main-branch change.

## 5. Traceability gaps

- No product implementation source path, symbol or executable can yet be linked to these requirements.
- Detailed API/event schemas are not approved in WP-ARCH-001; WP-ARCH-015–017 own these definitions.
- Detailed state machines and transaction/consensus specifics remain with the designated child/domain Tasks.
- Numeric latency, throughput, availability and recovery targets are not present as approved numeric values in the source; they remain open for WP-ARCH-018/019 and owner review.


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
- Task identifiers, types, ownership and prerequisite references: Production/Development/task-catalog.md and Production/Development/dependency-graph.json, both pinned to main.
- Product source blob SHA: 5253d29bd2f70043719777d6335200b498c81ffb.
- Task catalog blob SHA: 34a8805d87fc47ec4d872f7002f62a33f236413c.
- Dependency graph blob SHA: 2a976a99d0f3d7ff369ac6690d012530f57bed09.
- Map update: MAP-WP-ARCH-001-001; Task working revision at mapping activation: 5615f20a12547d571cffb73c56b5e949aece60f2; artifact commit: 5615f20a12547d571cffb73c56b5e949aece60f2.
