# Interfaces, contracts and dependencies

- **Map element / partition:** MAP-IFC-001
- **Map update:** MAP-WP-ARCH-001-001
- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Revision:** baseline map revision 1
- **Evidence scope:** main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33; task working revision 6cec3513f713d73fd8ea3dc0af3e4f0e65a0bacf
- **Current-state summary:** repository inspection found no application source/project/solution or executable product artifact in the main tree; product capabilities below are source-defined unless explicitly labelled otherwise.
- **Status vocabulary:** verified_implemented, source_defined, approved_planned, proposed_unapproved, inferred_unverified, unknown, conflict.

## 1. Contract status convention

The product source identifies interactions and responsibilities but does not publish executable API paths, RPC method names, transport protocols, event schemas, version strings or serialization formats for the high-level boundaries below. Each row therefore records producer, consumer, purpose and accountable work-package owner while leaving the exact contract status explicitly unapproved/unknown. Interface revision is “not specified in source” unless a version is actually recorded.

## 2. Material producer–consumer register

| Contract ID | Producer | Consumer | Purpose / exchanged information | Accountable work-package owner | Revision / compatibility | State |
|---|---|---|---|---|---|---|
| MAP-IFC-001 | Model Catalogue | Local Model Runtime | Exact model version, source, metadata, runtime compatibility and licence eligibility | WP-MODEL-001 / WP-AI-LOCAL-001 | Schema/version not specified | source_defined; contract unknown |
| MAP-IFC-002 | Model Catalogue / Partition Manager | AI Compute Nodes | Model stage metadata and authorised executable partition package | WP-NET-CREATE-001 | Stage manifest schema not specified | source_defined; contract unknown |
| MAP-IFC-003 | Network Coordinator / Scheduler | Compute Node | Admission, assignment, task dispatch, control and status | WP-NET-CREATE-001 / WP-NET-JOIN-001 | Peer protocol not specified | source_defined; contract unknown |
| MAP-IFC-004 | Compute Node stage N | Compute Node stage N+1 | Intermediate model output for sequential Pipeline Parallelism | WP-NET-CREATE-001 / WP-NET-OPS-001 | Tensor/activation encoding and transport unknown | source_defined; contract unknown |
| MAP-IFC-005 | Hardware Profiler | Runtime / Partition Manager / Scheduler | Resource and compatibility evidence for placement | WP-AI-LOCAL-001 / WP-NET-CREATE-001 | Measurement schema unknown | source_defined; contract unknown |
| MAP-IFC-006 | Defined Task Authoring | Service Registry / Order workflow | Service definition, input constraints and prompt/task revision | WP-AI-TASK-001 / WP-MARKET-001 | Version/publication rules owned by child tasks | source_defined; contract unknown |
| MAP-IFC-007 | Service Registry / Explore | Customer Order workflow | Public service metadata, price and availability detail | WP-MARKET-001 / WP-ORDER-001 | Registry topology and query contract open | source_defined; contract unknown |
| MAP-IFC-008 | Order workflow | Payment adapter / external reviewer | Accepted terms, price/currency snapshot and payment evidence | WP-ORDER-001 | In-app vs external payment differ; interface not final | source_defined; contract unknown |
| MAP-IFC-009 | Payment adapter | Order Scheduler | Payment state/eligibility; execution is gated by applicable payment condition | WP-ORDER-001 | Exactly-once/idempotency details delegated to children | source_defined; contract unknown |
| MAP-IFC-010 | Order / Provider execution | Private Delivery Manager | Order-bound file upload, metadata and SHA-256 manifest | WP-DELIVERY-001 | Upload/API schema unknown | source_defined; contract unknown |
| MAP-IFC-011 | Private Delivery Manager | Customer | Authorized file access/download and audit event | WP-DELIVERY-001 | Authorization token/session contract unknown | source_defined; contract unknown |
| MAP-IFC-012 | Customer Feedback / Delivery | Project Settlement Record | Feedback, delivery manifest/hash and dispute reference | WP-FEEDBACK-001 / WP-SETTLEMENT-RECORD-001 | Record version schema detailed elsewhere | source_defined; contract unknown |
| MAP-IFC-013 | Project Settlement Record | Stage-1 verification committee | Immutable record version and evidence package for first review | WP-SETTLEMENT-RECORD-001 / WP-VERIFY-STAGE1-001 | Signature/vote structure source-defined at high level | source_defined; details in child tasks |
| MAP-IFC-014 | Stage-1 verification committee | Stage-2 audit committee | First-stage votes/signatures/evidence and committee identity | WP-VERIFY-STAGE1-001 / WP-VERIFY-STAGE2-001 | Second committee must be independent/non-overlapping | source_defined; details in child tasks |
| MAP-IFC-015 | Verification and settlement workflow | Blockchain transaction/ledger layer | Approved order-linked payout, rewards, locks and settlement hash/events | WP-SETTLEMENT-FINAL-001 / WP-CHAIN-001 | Chain event/RPC adapter unknown | source_defined; contract unknown |
| MAP-IFC-016 | Blockchain Core | Wallet / Explorer / RPC clients | Transaction, block, finality and account query/submit boundary | WP-CHAIN-001 / WP-WALLET-001 | Protocol/API version unknown | source_defined; contract unknown |
| MAP-IFC-017 | Identity domain | Compute, validator and task-verifier roles | Proof of principal/node/role identity, authorization and eligibility | WP-IDENTITY-001 | Credential/protocol schema unknown | source_defined; contract unknown |

## 3. Cross-network dependency boundary

The AI Compute Network produces execution/task evidence and the business/settlement domains consume order and verification evidence. The Blockchain Network provides ledger/transaction/finality and reward accounting responsibilities. The source establishes interaction but does not prescribe whether communication is via RPC, events, signed messages, local adapter, bridge or another transport. No direct peer-to-peer or shared-data-store design is assumed.

## 4. Compatibility and error contract gaps

Exact versioning, schema evolution, authentication, authorization, error taxonomy, retry semantics, idempotency keys, correlation IDs, ordering, timeout, replay handling, rate limiting, backpressure and recovery ownership are not fully established by WP-ARCH-001. Detailed deliverables are assigned to:
- WP-ARCH-005 / WP-ARCH-015: request/response and error conventions.
- WP-ARCH-016: event envelope and compatibility.
- WP-ARCH-017: idempotency and correlation register.
- WP-CHAIN-003/004 and leaf tasks: peer and transaction protocol.
- WP-ORDER-004/005/006 and delivery/settlement children: payment/order/delivery contracts.

## 5. Main graph boundary

The task prerequisite graph remains exactly the three-field graph. These runtime and data relationships exist only in this partition. Do not copy MAP-IFC IDs or any interface metadata into dependency-graph.json.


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

- Production/task-decomposition/main-document.md §1, lines 54–77; §14, lines 642–683; §17, lines 871–913; §32, lines 1818–1853.
- Supporting producer/consumer interactions: §§5, 9–10, lines 253–502; §§12–13, lines 564–641; §15, lines 684–753; §§21, 23–26, lines 1143–1531.
- Product source blob SHA: 5253d29bd2f70043719777d6335200b498c81ffb.
- Task catalog blob SHA: 34a8805d87fc47ec4d872f7002f62a33f236413c.
- Dependency graph blob SHA: 2a976a99d0f3d7ff369ac6690d012530f57bed09.
- Map update: MAP-WP-ARCH-001-001; Task working revision at mapping activation: 5615f20a12547d571cffb73c56b5e949aece60f2; artifact commit: 5615f20a12547d571cffb73c56b5e949aece60f2.
