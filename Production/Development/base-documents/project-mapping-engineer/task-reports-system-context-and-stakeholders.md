# System context and stakeholders

- **Map element / partition:** MAP-SYS-001
- **Map update:** MAP-WP-ARCH-001-001
- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Revision:** baseline map revision 1
- **Evidence scope:** main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33; task working revision 6cec3513f713d73fd8ea3dc0af3e4f0e65a0bacf
- **Current-state summary:** repository inspection found no application source/project/solution or executable product artifact in the main tree; product capabilities below are source-defined unless explicitly labelled otherwise.
- **Status vocabulary:** verified_implemented, source_defined, approved_planned, proposed_unapproved, inferred_unverified, unknown, conflict.

## 1. System boundary

WHITE-P is specified as a Windows-first open-source desktop application that supports two AI operating modes—full local inference and distributed inference over participating computers—and a distinct but related blockchain network. The desktop application is the user-facing boundary; the compute network executes model stages and transfers intermediate results; the blockchain network maintains ledger, transaction, native-coin and governance responsibilities. The product-level relationship is source_defined, not an implemented deployment topology.

## 2. Stakeholders and actors

| Stable ID | Actor / stakeholder | Primary concern or responsibility | Evidence status |
|---|---|---|---|
| MAP-SYS-ACT-001 | Desktop user | Install/use the Windows application; choose local inference or network participation; configure settings | source_defined |
| MAP-SYS-ACT-002 | Model user / customer | Select a model or service, submit task inputs, pay, receive and review delivery | source_defined |
| MAP-SYS-ACT-003 | Service provider | Define services/tasks, publish availability, execute work and upload delivery | source_defined |
| MAP-SYS-ACT-004 | Compute-network owner | Create/manage a compute network, approve members, assign stages and manage backup/recovery | source_defined |
| MAP-SYS-ACT-005 | Compute-node member | Voluntarily contribute bounded hardware/network resources and run assigned model stages | source_defined |
| MAP-SYS-ACT-006 | Blockchain Full Node | Receive/validate transactions and maintain ledger state according to protocol | source_defined |
| MAP-SYS-ACT-007 | Blockchain Validator | Participate in the blockchain consensus role according to the eventual protocol | source_defined |
| MAP-SYS-ACT-008 | AI Task Verification Node | Review order/settlement evidence and sign task-verification results | source_defined |
| MAP-SYS-ACT-009 | External model repository/operator | Supply official model versions, weights, code and license terms | source_defined |
| MAP-SYS-ACT-010 | External payment / FX provider | Provide external-payment evidence or conversion information where selected | source_defined; provider design unknown |
| MAP-SYS-ACT-011 | Private object-storage operator | Store private delivery files and enforce per-order/customer access | source_defined; implementation unknown |
| MAP-SYS-ACT-012 | Project operator / governance authority | Own unresolved product, network, protocol and launch decisions | source_defined; governance mechanics unknown |

A physical computer may host multiple roles. Co-location does not merge identities, eligibility, authority, stake, keys, rewards or penalties.

## 3. Context relationships

| From | To | Relationship / data or control flow | Evidence status |
|---|---|---|---|
| User | Windows desktop application | User intent, configuration, interaction and result display | source_defined |
| Desktop application | Local Model Runtime | Local model selection, validation and inference invocation | source_defined; runtime contract unknown |
| Desktop application / Network Owner | AI Compute Network | Network creation/joining, member administration and task dispatch | source_defined |
| Compute Node stage N | Compute Node stage N+1 | Sequential Pipeline Parallelism intermediate output | source_defined |
| Desktop application | Official model repository | Versioned model metadata/weights acquisition and integrity/licence review | source_defined |
| Customer | Explore / Order workflow | Service discovery, input submission and order creation | source_defined |
| Order workflow | Payment rail | In-app native-coin transaction or accepted external-payment review | source_defined; specific rails/policies partly open |
| Order workflow | AI execution provider | Dispatch only after the applicable payment condition is satisfied | source_defined |
| Provider | Private Object Storage | Final delivery upload and manifest/hash association | source_defined |
| Customer | Delivery workflow | Authorized download and feedback/dispute entry | source_defined |
| Settlement workflow | AI Task Verification committees | Evidence review, signed votes, first-stage and independent second-stage review | source_defined |
| Settlement workflow | Blockchain Network | Ledger-linked payment/reward/finality records | source_defined; exact adapter/event contract unknown |

## 4. In-scope system context versus exclusions

- The AI Compute Network and Blockchain Network are separate systems with explicit integration points.
- The model runtime and model partition manager are compute responsibilities, not blockchain responsibilities.
- Blockchain Full Node, Blockchain Validator and AI Task Verification Node are distinct roles.
- This context map does not approve any consensus, protocol, wallet-custody, registry-topology, payment-provider or deployment choice.
- Detailed actor catalogues and operating-mode matrices are assigned to WP-ARCH-007 and WP-ARCH-008; detailed subsystem ownership is assigned to WP-ARCH-009 and WP-ARCH-010.

## 5. Current versus target state

- **Current observed repository state — unknown/absent product implementation:** main tree contains no application source files, UI project, executable or product solution. No deployment diagram can be labelled implemented.
- **Source-defined target:** Windows desktop app, local model execution, distributed Pipeline Parallelism, marketplace/order workflows, two separate networks and associated roles.
- **Approved-planned:** no additional approval is inferred beyond the source-defined product direction.
- **Unknown:** actual deployable containers/processes, model runtime, peer transport, storage provider, blockchain implementation, network topology and production operator boundaries.

## 6. Change-impact pointers

Changes to system boundary or actors affect requirements traceability (MAP-REQ), deployment decomposition (MAP-ARCH), responsibility ownership (MAP-COMP), interfaces (MAP-IFC), data ownership (MAP-DOM), security trust boundaries (MAP-SEC), and test coverage (MAP-TST).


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

- Production/task-decomposition/main-document.md §1, lines 54–77; §2, lines 78–93; §14, lines 642–683; §17, lines 871–913; §32, lines 1818–1853.
- Supporting UI and business context: §3, lines 94–220; §§9–13, lines 424–641.
- Product source blob SHA: 5253d29bd2f70043719777d6335200b498c81ffb.
- Task catalog blob SHA: 34a8805d87fc47ec4d872f7002f62a33f236413c.
- Dependency graph blob SHA: 2a976a99d0f3d7ff369ac6690d012530f57bed09.
- Map update: MAP-WP-ARCH-001-001; Task working revision at mapping activation: 5615f20a12547d571cffb73c56b5e949aece60f2; artifact commit: 5615f20a12547d571cffb73c56b5e949aece60f2.
