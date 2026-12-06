# Domain model, data and persistence

- **Map element / partition:** MAP-DOM-001
- **Map update:** MAP-WP-ARCH-001-001
- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Revision:** baseline map revision 1
- **Evidence scope:** main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33; task working revision 6cec3513f713d73fd8ea3dc0af3e4f0e65a0bacf
- **Current-state summary:** repository inspection found no application source/project/solution or executable product artifact in the main tree; product capabilities below are source-defined unless explicitly labelled otherwise.
- **Status vocabulary:** verified_implemented, source_defined, approved_planned, proposed_unapproved, inferred_unverified, unknown, conflict.

## 1. Domain boundaries

This register identifies source-defined concepts and logical ownership only. It does not invent a database, storage engine, schema field set, partition key, consistency protocol, retention duration or migration format. A record is called authoritative only where the product source makes it the governing record for a defined business/ledger outcome.

## 2. Core domain concepts

| Domain ID | Concept / entity | Logical owner / source of truth | Known relationships | State |
|---|---|---|---|---|
| MAP-DOM-001 | Model | Model Catalogue | Has one or more exact Model Versions; supports local or distributed use | source_defined |
| MAP-DOM-002 | Model Version | Model Provenance / Catalogue | Belongs to Model; references official source, architecture, size, supported runtime/quantization and exact licence review | source_defined |
| MAP-DOM-003 | Compute Network | Network Management | Has owner, network ID, selected model, members, assigned stages and health/coverage state | source_defined |
| MAP-DOM-004 | Compute Node | Node Identity / Network Membership | Belongs to a network, has technical identity/alias, resources, connection state and stage assignments | source_defined |
| MAP-DOM-005 | Model Stage / Partition | Partition Manager | Ordered stage in Pipeline Parallelism; assigned to a compatible compute node and potentially a backup node | source_defined; schema/partition granularity unknown |
| MAP-DOM-006 | Defined Task | Task Authoring | Has input parameter definitions, prompt and task metadata; can be executed locally or through a network-backed service | source_defined |
| MAP-DOM-007 | Service Listing | Marketplace / Provider | Exposes a Defined Task for discovery with provider, model, mode, category, price, availability and reputation context | source_defined |
| MAP-DOM-008 | Order | Order Workflow | References service/provider/customer, accepted inputs/terms, payment, execution, delivery and settlement | source_defined |
| MAP-DOM-009 | Payment Record | Payment / Ledger boundary | Records payment method, asset/amount/time/status and order binding; external and on-chain payment must remain distinct | source_defined |
| MAP-DOM-010 | Delivery | Private Delivery Manager | Belongs to an order; has file manifest/version/hash and controlled customer access | source_defined |
| MAP-DOM-011 | Customer Feedback | Feedback Workflow | Satisfied, Not Satisfied and No Feedback are distinct outcomes; Dispute is separate | source_defined |
| MAP-DOM-012 | Reputation Record | Reputation domain | Tracks Good/Bad Reputation and Popularity Percentage allocation under order-linked rules | source_defined; detailed lifecycle in WP-REPUTATION-001 |
| MAP-DOM-013 | Project Settlement Record | Settlement Record domain | Per-order auditable record linking contract, payment, delivery, feedback, reputation, committee signatures and rewards | source_defined |
| MAP-DOM-014 | Verification Committee / Vote | Task Verification domain | Two disjoint committees review record evidence; votes/signatures bind to record version | source_defined |
| MAP-DOM-015 | Blockchain Transaction / Block | Blockchain Core | Transactions are validated and included in chain according to consensus/finality rules | source_defined; schema/protocol unknown |
| MAP-DOM-016 | Wallet / Key Material | Wallet domain | Private keys sign transactions; wallet balances/history are related to ledger state | source_defined; custody/recovery unknown |
| MAP-DOM-017 | Reward Event / Balance | Reward Accounting | Compute, AI verification and blockchain validator/protocol rewards remain separate | source_defined |
| MAP-DOM-018 | Principal / Node Identity / Role Credential | Identity domain | Principal, node and role identities must not be collapsed into a display alias | source_defined; credential schema unknown |

## 3. Relationships and cardinality (only where source supports them)

- Model 1:N Model Version — exact version is necessary for provenance and licence review.
- Compute Network 1:N Compute Node — a network may have multiple members.
- Model Partition 1:N assigned execution/backup placement — stage coverage and backup coverage are distinct; exact placement data model is unknown.
- Defined Task 1:N Order — history is grouped by task and contains associated orders.
- Service Listing 1:N Order — the service is discoverable before customer-specific inputs are submitted.
- Order 1:1 Project Settlement Record — source requires one independent settlement record per completed order.
- Order 1:N Delivery files/versions may be supported; exact manifest cardinality and correction semantics require detailed contract tasks.
- Project Settlement Record 1:N verification signatures/votes across two non-overlapping committees.
- Wallet 1:N Transaction and reward/lock events — detailed ledger projection and custody model remain open.

## 4. Source-defined data ownership boundaries

- Model metadata/licence provenance belongs to catalogue/provenance domain.
- Network membership, hardware contribution and stage assignment belong to AI Compute Network management.
- Execution progress/history belongs to task/history/order domains; local execution must not fabricate network nodes.
- Order terms/payment are order-linked immutable snapshots according to source requirements.
- Private delivery bytes and customer access authorization belong to private delivery storage; private file content must not be made public on-chain.
- Project Settlement Record is the per-order canonical evidence record. Corrections/versioning/signatures must preserve auditability.
- Blockchain ledger and wallet balances are controlled by chain rules; they are not duplicated by marketplace screens as a second financial truth.
- Identity/role authority is distinct from human-readable aliases.

## 5. Persistence and schema decisions

Unknown and deliberately deferred: database engine, local versus remote persistence split, canonical serialization, field-level schema, indexes, IDs, event sourcing strategy, consistency/replication model, migrations, retention/deletion durations, encrypted backup format, key wrapping and recovery. No database or field name has been inferred from a UI label.

## 6. Data integrity invariants from source

1. A model version is not approved merely because weights can be downloaded; version-specific source, integrity and licence must be checked.
2. Model stage sequence must be preserved for Pipeline Parallelism.
3. Local execution history must not display fictitious network participants.
4. No Feedback is not equivalent to Satisfied or Not Satisfied.
5. Pending chain payment is distinct from finality; final settlement follows required verification stages.
6. Verification signatures bind the exact Settlement Record version/hash; a changed record invalidates signatures for the changed version.
7. Every financial/reward outcome must be linked to its Order/Settlement Record; duplicate payouts are not allowed.
8. Private delivery file content remains private; only appropriate evidence/hash/metadata may be carried in public/chain-facing records as allowed by approved design.

## 7. Child-task ownership

WP-MODEL-001, WP-AI-LOCAL-001, WP-AI-TASK-001, WP-AI-HISTORY-001, WP-ORDER-001, WP-DELIVERY-001, WP-FEEDBACK-001, WP-SETTLEMENT-RECORD-001, WP-REWARD-001, WP-REPUTATION-001, WP-CHAIN-001, WP-WALLET-001, WP-VALIDATOR-001 and WP-VERIFY-NODES-001 own their detailed domain schemas and lifecycle definitions.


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

- Production/task-decomposition/main-document.md §§1–2, lines 54–93; §14, lines 642–683; §17, lines 871–913; §32, lines 1818–1853.
- Supporting domain records: §§6–8, lines 290–423; §§12–13, lines 564–641; §§15–16, lines 684–870; §§18–27, lines 914–1641; §28, lines 1642–1703.
- Product source blob SHA: 5253d29bd2f70043719777d6335200b498c81ffb.
- Task catalog blob SHA: 34a8805d87fc47ec4d872f7002f62a33f236413c.
- Dependency graph blob SHA: 2a976a99d0f3d7ff369ac6690d012530f57bed09.
- Map update: MAP-WP-ARCH-001-001; Task working revision at mapping activation: 5615f20a12547d571cffb73c56b5e949aece60f2; artifact commit: 5615f20a12547d571cffb73c56b5e949aece60f2.
