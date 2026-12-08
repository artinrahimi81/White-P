# Components and Logical Ownership — WP-ARCH-001

**Map state:** Source-defined component catalogue and logical ownership view. Components are target/source-defined unless an implementation path and runtime evidence are explicitly identified; this document does not declare them implemented.

**Baseline:** `artinrahimi81/White-P`, `main`, commit `03e406ff57476ab8dbc6fb1d6e9b7e276c0912c5`. The authoritative product source is `Production/task-decomposition/main-document.md` and remains read-only.

**Source sections:** §§1–2, 4–13, 14–17, 21–29 and 32; detailed component names in §14, role separation in §17, management ownership in §9.3, order lifecycle in §13, settlement record in §23, and technical constraints in §29.

## 1. Ownership semantics and status vocabulary

This view distinguishes **logical responsibility** from an approved team, person, process, machine or deployment topology. The source does not assign individual code owners or final deployment owners. Therefore, the tables identify the logical domain that should own each responsibility, while treating its physical owner and source-code path as unresolved until a later task and actual implementation establish them.

Status labels used here:

- `source_defined` — the source explicitly names the component, role or responsibility; this does not prove implementation.
- `inferred_unverified` — a useful logical boundary or provider/consumer relationship derived from multiple source sections, pending a dedicated contract or implementation review.
- `unknown` — the source does not settle the implementation owner, exact schema, protocol, storage engine, or deployment target.

At this baseline, the inspected repository has no desktop product source tree, executable target or component implementation paths. The detailed product elements below are consequently `source_defined` or `inferred_unverified`, not `verified_implemented`.

## 2. System-level responsibility map

| Logical domain | Owns | Primary inputs | Primary outputs | Main consumers / collaborators | Evidence and state |
|---|---|---|---|---|---|
| Windows desktop application | User-facing application shell, local operation, network creation/joining, task/service workflows and wallet-facing views | User intent, account/network context, model/service metadata, local configuration | UI actions, local requests, network/task commands, views of orders and ledger state | Local AI path, AI Compute Network, management layer, service/order domain, blockchain-facing APIs | Source §§2–3, 5–13, 16; `source_defined`, no implementation target observed |
| AI Compute Network | Discovery and admission of compute nodes, model stage allocation, scheduling, stage execution, intermediate transfer and compute recovery | Model/version manifest, task request, node capability/availability, model partition map | Stage assignments, inference output/intermediate activations, execution status and compute evidence | Desktop client, management layer, model/service workflow, task-verification process | Source §§1, 5, 9–11, 14, 29; `source_defined` |
| Management and ownership layer | Network identity/configuration, model manifest and partition map, defined tasks/prompts, reward settings, payout addresses, ownership/management records, logs and backups | Owner/admin actions, network membership, approved model/task settings, operational events | Configuration and identity records, task definitions, coordination metadata, backup and audit records | Desktop client, AI Compute Network, service/order domain, wallet/reward functions | Source §9.3; separate from model architecture; `source_defined` |
| Service, order and settlement domain | Service discovery, order contract, payment state, execution request, delivery, feedback, verification and order-linked settlement evidence | Customer request, service definition, provider, payment result, execution/delivery evidence, feedback and verification | Order state, delivery metadata, Project Settlement Record, dispute/refund/final-settlement state | Explore/UI, AI Compute Network, private storage, task verifiers, reward accounting, Blockchain Network | Source §§6–8, 12–13, 21–26, 32; `source_defined` |
| Blockchain Network | Ledger, transaction processing, P2P propagation, consensus, validators, native-coin accounting, wallet-facing operations, explorer/API and governance | Valid transaction requests, protocol rules, authorized signatures, settlement references and governance inputs | Canonical ledger state, transaction/finality status, wallet balances, protocol/reward records | Wallet/UI, service settlement, reward accounting, validators, governance and external clients | Source §§14–20, 23–28, 32; `source_defined` |
| Identity, trust and access boundary | Distinct identities, credentials, permissions and role eligibility across the product's actors and node roles | Account credentials, network membership, role enrollment and policy decisions | Authenticated identities, authorization decisions and role-specific eligibility | Desktop application, compute nodes, full nodes, validators, AI Task Verification Nodes and management | Implied by source role/ownership/security requirements; exact identity architecture remains `inferred_unverified` |

These are logical responsibility domains, not a declaration that each domain must run as a separate process or service. Component boundaries at deployment level remain an architecture decision.

## 3. AI Compute Network component catalogue

Section 14.1 explicitly names eight core components. Their responsibilities, inputs, outputs and consumers are mapped below without selecting an implementation technology.

| Component | Responsibility | Main inputs | Main outputs | Consumers / dependencies | Logical owner |
|---|---|---|---|---|---|
| **Compute Nodes** | Execute assigned model stages using the node's available compute resources | Model stage, model version/manifest, task input or intermediate activation, execution assignment, local hardware/runtime state | Stage result, intermediate activation, task output fragment, execution/health status | Model Runtime, next pipeline stage, Task Scheduler, Backup Node Manager, task-verification evidence flow | Compute provider / node operator for node operation; AI Compute domain for the assignment contract |
| **Model Runtime** | Load and execute a model or assigned stage in the selected local/distributed mode | Permitted model artifact and version, runtime configuration, stage definition, input data, hardware capability | Inference result or intermediate activation, runtime error/status, execution metrics | Compute Nodes, local inference path, Model Partition Manager and scheduler | AI model-execution domain; exact runtime product and vendor remain unselected |
| **Model Partition Manager** | Divide the model into execution stages/blocks and maintain the stage-to-node partition map required for Pipeline Parallelism | Model architecture/manifest, supported partition rules, node capability and memory/compute profile | Model Partition Map, stage descriptors and placement constraints | Task Scheduler, Network Coordinator, Model Runtime and Compute Nodes | AI Compute coordination domain; partition format and algorithms remain to be specified |
| **Task Scheduler** | Assign work/stages to eligible available nodes and coordinate task execution order | Task request, model partition map, node discovery/capacity state, network configuration and execution constraints | Task/stage assignment, execution schedule, retry or re-assignment request | Compute Nodes, Model Partition Manager, Node Discovery, Network Coordinator, Backup Node Manager | AI Compute coordination domain; scheduling/fairness policy remains open |
| **Node Discovery** | Discover candidate nodes and expose current network participation/capability information | Network discovery messages, node advertisements, membership and capability/availability metadata | Candidate-node set, discovery/liveness observations and node descriptors | Network Coordinator, Task Scheduler, Compute Nodes and backup/recovery coordination | AI Compute network-control domain; discovery protocol and trust checks remain open |
| **Network Coordinator** | Coordinate network configuration and the ownership/management control responsibilities needed to operate the compute network | Network Identity, Network Configuration, owner actions, node membership/health, model manifest and partition map | Coordination metadata, network configuration, membership/coordination updates and operational records | Node Discovery, Task Scheduler, Model Partition Manager, Backup Node Manager and desktop control surface | Management and ownership layer; high availability/delegation topology remains unresolved |
| **Backup Node Manager** | Coordinate backup/replacement behavior when participating computers become unavailable | Node health/availability, task/stage assignment, backup-node capability and network state | Recovery/replacement coordination and updated assignment requests | Task Scheduler, Network Coordinator, Compute Nodes and task execution state | AI Compute reliability/operations domain; recovery policy and backup reservation rules remain open |
| **Task Verification System** | Support the verification process for AI service/order evidence as distinguished from ordinary model execution and blockchain consensus | Order/contract terms, payment/delivery records, customer feedback, reputation/reward evidence and verifier signatures | Verification findings and signed verification evidence for the settlement workflow | Order/settlement domain, AI Task Verification Nodes, reward accounting and Blockchain-facing settlement | AI task-verification domain; committee selection and verification protocols remain open |

### 3.1 Local versus distributed execution

The local execution path uses a model runtime on the user's own Windows computer and must separately validate model provenance/version/licence and hardware compatibility. The distributed path coordinates stages across nodes using **Pipeline Parallelism**. The model partition manager and scheduler belong to the distributed orchestration path; they must not be interpreted as Tensor Parallelism.

### 3.2 Node-role separation

A Compute Node is an AI execution role. It is not automatically a Blockchain Full Node, Blockchain Validator or AI Task Verification Node. One machine may host multiple roles, but identities, credentials, eligibility, stake/collateral, rewards and penalties remain role-specific. This distinction is explicit in source §§14.3 and 17.

## 4. Blockchain Network component catalogue

Section 14.2 names ten core components. The consensus algorithm, finality, key custody and native-coin economics are not selected by this mapping.

| Component | Responsibility | Main inputs | Main outputs | Consumers / dependencies | Logical owner |
|---|---|---|---|---|---|
| **Blockchain Core** | Maintain canonical chain/ledger state and coordinate block/transaction state transitions | Candidate blocks, accepted transactions, consensus/finality results and protocol rules | Canonical blocks, ledger state and transaction/finality outcomes | P2P Network, Transaction System, Consensus Mechanism, Explorer, RPC/API, Wallet | Blockchain protocol/core domain; implementation topology is open |
| **P2P Network** | Propagate blockchain peer messages, blocks and transactions between participating ledger nodes | Peer connections, block/transaction announcements and protocol messages | Peer-delivered blocks, transactions and network-health observations | Blockchain Core, Transaction System, Validators and full-node operators | Blockchain networking domain; transport and peer-admission rules remain open |
| **Transaction System** | Process and validate transaction requests under the eventual protocol rules | Signed transaction payload, account/nonce/fee/balance state and protocol constraints | Validated, rejected or pending transaction state for consensus/ledger processing | Blockchain Core, Consensus Mechanism, Wallet, RPC/API and service settlement | Blockchain transaction domain; transaction schema and fees require dedicated decisions |
| **Consensus Mechanism** | Coordinate agreement on valid block/state progression under a separately approved consensus design | Candidate blocks, validator participation and protocol-defined votes/proposals | Consensus decisions, block acceptance/finality evidence | Blockchain Core, Blockchain Validators, P2P Network and reward accounting | Blockchain protocol/governance domain; algorithm and finality remain unapproved |
| **Blockchain Validators** | Participate in the selected consensus role and perform validator duties defined by the protocol | Validator identity/eligibility, stake or collateral if approved, candidate blocks and protocol messages | Proposals/votes/signatures and validator-performance evidence | Consensus Mechanism, Blockchain Core and protocol reward accounting | Validator role owner; enrollment, selection, stake and penalties remain open |
| **Native Coin** | Represent the blockchain-native asset used by approved network/payment/reward rules | Approved issuance, transfer, fee, reward and treasury rules | Balances, transfer records and accounting state | Wallet, Transaction System, settlement, validators, reward distribution and governance | Blockchain/economic policy domain; tokenomics are not approved by this map |
| **Wallet** | Present wallet-facing account and transaction functions and protect user-controlled authorization material | Account/key material, user-authorized transaction intent, ledger and transaction state | Signed transaction requests, balance/history views and address information | Desktop UI, Transaction System, RPC/API, Blockchain Core and user | Wallet/security domain; custody, recovery and key-storage model remain open |
| **Explorer** | Provide read/query views of blockchain history and state | Canonical blocks, transactions and indexed ledger data | Read-only block, transaction and address views | Desktop UI, users, external API consumers and operations | Blockchain read/query domain; indexing strategy remains open |
| **RPC / API** | Expose a defined external/client interface to blockchain functions and read state | Authenticated client requests, transaction payloads and query parameters | Versioned responses, transaction submission results and state queries | Wallet, desktop application, service settlement and external clients | Blockchain interface domain; endpoint/auth/version/error contracts remain open |
| **Network Governance** | Manage protocol governance decisions and approved network parameters | Governance proposals, eligible-participant decisions and approved policy inputs | Accepted/rejected governance decisions and effective protocol parameters | Blockchain Core, Consensus Mechanism, Native Coin and validator operations | Governance domain; decision rights and process remain open |

### 4.1 Full node, validator and AI task verifier

| Role | Source-defined responsibility | Inputs / evidence | Outputs | Must not be conflated with |
|---|---|---|---|---|
| **Blockchain Full Node** | Receives blocks/transactions, validates transactions under protocol rules, maintains ledger state and rejects invalid blocks | Blocks, transactions and protocol rules | Local ledger state and block/transaction validation result | AI Compute Node and task-verification committee |
| **Blockchain Validator** | Participates in blockchain consensus, proposes or confirms blocks according to the eventual selection/protocol mechanism and preserves ledger security | Validator eligibility and consensus messages | Proposal/vote/block signatures and validator-performance evidence | Blockchain Full Node as an ordinary ledger participant; AI Task Verification Node |
| **AI Task Verification Node** | Reviews order contract/payment, delivery, customer feedback, reputation and reward allocations; digitally signs the review result | Project Settlement Record evidence, order/delivery data, customer feedback and reward calculations | Signed task/order verification result and audit evidence | Model-output execution, blockchain transaction validation and blockchain consensus |

Source §17 expressly distinguishes model-output verification, order/settlement verification and blockchain consensus as three different operations. The exact model-output validation mechanism remains a separate decision and is not assigned to AI Task Verification Node by implication.

## 5. Service, order, identity and settlement components

These cross-cutting business capabilities consume both the AI and blockchain domains, but they do not merge those infrastructures.

| Component / capability | Responsibility | Inputs | Outputs | Consumers / collaborators | Logical owner and status |
|---|---|---|---|---|---|
| **Model Catalogue and Licence Review** | Discover model metadata and verify version-specific provenance and licence conditions before use | Publisher/source metadata, model version, weights/code and licence terms | Model Manifest eligibility, version/provenance record and permitted-use decision | Local Model Runtime, Model Partition Manager, Desktop AI Workspace | Model governance domain; catalogue and policy details require dedicated work |
| **Local Inference Service** | Execute a model locally for a user-selected, permitted model | Model Manifest, installed model version, user prompt/input and local hardware state | Local inference output, run history and resource status | Desktop AI Workspace, task history and local defined tasks | Local AI execution domain; runtime not yet selected |
| **Defined Task and Prompt Management** | Store task definitions, input parameters, prompts and task metadata | User/provider task definition, permitted input parameters and model/service identity | Versioned task definition and invocation input for execution | Local inference path, distributed Task Scheduler, task history and service listings | Management/service domain; exact persistence and schema remain to define |
| **Explore / Service Catalogue** | Discover providers and services and initiate the order/input flow | Service listings, provider metadata, search/filter input and service availability | Service selection and order-creation request | Desktop UI, Defined Task Management and Order Management | Marketplace domain; listing and ranking rules require their own contracts |
| **Order Management** | Maintain customer/provider order, contract, payment, processing, delivery, feedback, dispute and final states | Customer request, service contract, payment result, task result, delivery and customer feedback | Order state history and settlement-record inputs | Marketplace, AI execution, private storage, verifiers and settlement | Service/order domain; exact state machine and compensation rules require a separate view |
| **Private Delivery Storage** | Store private deliverable files and provide controlled retrieval rather than public ledger publication | Delivery files, file manifest, hashes, sizes, security scan and access policy | Private storage reference, download authorization/status and delivery evidence | Order Management, customer UI and Project Settlement Record | Storage/security domain; provider, encryption, key ownership and retention are open |
| **Reputation and Reward Accounting** | Calculate and record order-linked reputation and role-specific reward allocations under approved rules | Order outcome, customer feedback, verified settlement evidence and role participation | Reputation record, role reward allocation and payout inputs | Order Management, Settlement Record, Wallet and Blockchain-facing transaction flow | Economic/reputation domain; formula and policy approval remain separate |
| **Project Settlement Record** | Maintain one auditable record tied to a unique order, covering contract/payment/delivery/feedback/verification/rewards/chain state | Order ID, Task ID, provider/customer IDs, model/version, payment, escrow, delivery, feedback, committee signatures and reward allocation | Complete private settlement document, stable record hash, settlement state and chain-linked proof | Order lifecycle, task-verification committees, Native Coin, Transaction System and Wallet | Settlement domain; the exact store is specified as private app database, with selected hash/transaction evidence on-chain |

Source §23 states that the complete Settlement Record is stored in the application's private database, while the record hash, order identifier, necessary financial information and cryptographic signature roots are recorded on the blockchain. Private customer data, private prompts, project files and private download links must not be published to a public chain.

## 6. Ownership and consumer summary

| Logical owner / responsibility domain | Components and roles it is accountable for at the logical architecture level | Key consumers | Boundary that remains separate |
|---|---|---|---|
| Desktop application | Windows client, global UI, local AI and wallet-facing views | End user and operators; all domain APIs | Must not own ledger consensus or distributed model execution internals |
| AI Compute execution | Compute Nodes, Model Runtime and Local Inference Service | Task Scheduler, Model Partition Manager and UI | Does not imply blockchain validator or task-verifier status |
| AI Compute coordination | Model Partition Manager, Task Scheduler, Node Discovery and Backup Node Manager | Compute Nodes, Network Coordinator and model/service requests | Does not own blockchain peer propagation or consensus |
| Network management and ownership | Network Owner, Network Coordinator, identity/configuration, manifests, prompts, reward settings, payout addresses, records/logs/backups | AI Compute coordination, node membership, desktop settings and network services | Not part of model architecture; management data must not reside only on a single owner device |
| Marketplace and service lifecycle | Explore, Defined Task/Prompt Management, Order Management, Private Delivery Storage and order records | Customers, providers, AI execution and settlement | Not the blockchain ledger or consensus engine |
| AI task verification | Task Verification System and AI Task Verification Nodes | Order/Settlement Record, reputation/reward accounting and settlement | Not model inference and not blockchain consensus |
| Blockchain protocol | Blockchain Core, P2P Network, Transaction System and Consensus Mechanism | Full nodes, validators, RPC/API, Explorer and Wallet | Remains a separate infrastructure from AI Compute Network |
| Blockchain operations and governance | Blockchain Full Nodes, Blockchain Validators, Network Governance and protocol operations | Blockchain Core, transaction and consensus layers | Full-node, validator and AI task-verifier identities remain distinct |
| Economic and settlement domain | Native Coin, Wallet-facing accounting, Reputation and Reward Accounting, Project Settlement Record | Wallet, marketplace, orders, validators and reward recipients | Economic/consensus/custody rules require explicit separate approval |

The owner columns above name responsibility domains only. They are not approved organizational assignments and do not assign source-code ownership to an unverified repository path.

## 7. Contract and deployment boundaries intentionally left open

The component list is sufficient to identify the major providers and consumers, but it does not yet define the final interface or deployment contract. The following details remain pending their dedicated architecture work:

- Exact API/event/message schemas, versions, authentication and authorization, compatibility, error model, retries and idempotency.
- Runtime process/container boundaries, node placement, resource isolation, scaling and network transport.
- Model partition representation, supported model/runtime formats, stage compatibility and intermediate-activation serialization.
- Node discovery/bootstrap protocol, coordinator availability, ownership transfer and backup/recovery policy.
- Blockchain protocol, consensus algorithm, validator selection/finality, native-coin issuance, fees, governance and wallet custody.
- Order state transitions, escrow/refund/dispute handling, settlement verification quorum and independent committee selection.
- Private-storage provider, encryption and key ownership, retention, access revocation and data jurisdiction.
- Exact ownership of shared records, data schema, migration policy and event/audit retention.

These unknowns are explicit architecture work, not permission to invent default values or implement a protocol before its required decision is approved.

## 8. Source traceability and next architecture partitions

| Mapped area | Primary source sections | Detailed map follow-up |
|---|---|---|
| AI Compute component names and roles | §§1, 5, 9–11, 14.1, 29 | system architecture/deployment; interfaces/contracts; workflows/state machines |
| Management/ownership and configuration records | §9.3, §§14.3, 29 | domain/data/persistence; security/trust/privacy; operations/recovery |
| Blockchain component names and node-role boundaries | §§14.2–14.3, 15, 17–20 | interfaces/contracts; security/trust/privacy; decisions/risks |
| Marketplace, orders, delivery and customer feedback | §§6–8, 12–13, 21–22 | domain/data; workflows/state machines; acceptance evidence |
| Settlement record, rewards and blockchain connection | §§8, 23–27, 32 | data/persistence; interface contracts; security/privacy; decisions/risks |
| Technical failure, performance and private-storage concerns | §§21, 28–29 | quality attributes, operations/recovery and security/privacy |

## 9. Acceptance boundary

This partition provides the source-defined component catalogue and maps logical responsibilities, inputs, outputs and consumers without inventing code paths or organizational owners. It supports the WP-ARCH-001 component/ownership criterion; it does not approve any technology, protocol, consensus, custody, economic rule, physical deployment or implementation. The domain/data, interface/versioning, workflow/state, security/privacy and final decision/traceability partitions remain outstanding.

**Evidence paths:** `Production/task-decomposition/main-document.md`; `Production/Development/task-catalog.md`; `Production/Development/windows-product-build.json`; `Production/Development/dependency-graph.json`.

## Final activation reconciliation — MAP-WP-ARCH-001-001 — 2026-12-07

The status statements above retain their original dated context. The consolidated Project Mapping activation now closes the earlier pending-partition references: all twelve canonical partitions are present with substantive, evidence-backed content; OUT-001 through OUT-008 remain verified; ACC-001 through ACC-007 are accepted in the final Task Status record. The root append-only index contains the MAP-WP-ARCH-001-001 record and the Senior Engineer coordinator hand-back is recorded in the Senior Engineer Work Log. The original Project Mapping activation was resumed and completed with `normal_activation_count = 1`; no additional specialist activation was created.

This acceptance is limited to the WP-ARCH-001 architecture-baseline and traceability scope. It does not approve any open product/technology decisions or claim a Windows application, executable, local model runtime, distributed network, blockchain service, wallet or production deployment exists. The Windows build manifest remains pending owner decision, and all downstream implementation/build/runtime tasks retain their own acceptance obligations.

## Windows UI shell and page components — MAP-WP-APP-001-001 — 2026-12-07

Inspection baseline: main commit 4cb75588f1a04056d781038629010a679a07ae97; source version 1.0 / Blob 5253d29bd2f70043719777d6335200b498c81ffb; design specification Blob d1173fe86299a0caac30a9d6076133089b5a8774.

The following are stable documentation identifiers, not Task IDs or graph nodes. Each entry is source_defined / design_specified and not verified_implemented unless a later task provides a real source path, executable tests and runtime evidence. Physical/code owners remain unknown pending the approved Windows target and implementation.

| Map component ID | Component / responsibility | Inputs and outputs / consumers | Logical owner and task ownership | Current evidence state |
|---|---|---|---|---|
| MAP-UI-COMP-001 | Application Shell — one shared application frame hosting global navigation, Top Bar and page content | Current destination and authorized global session/network context in; consistent frame/content host out; consumed by all pages | Logical owner: Windows desktop app. Lifecycle/resize: WP-APP-002; composition: WP-APP-004 | Source-defined shell; design-specified in §§1–2; no product code path or executable observed |
| MAP-UI-COMP-002 | Global Navigation — canonical hierarchy for Dashboard, AI Workspace, Explore, Orders & Deliveries, Blockchain & Wallet and Settings | Destination registry/authorized visibility in; selected destination/navigation action out; consumed by all pages | Route identity/access/history: WP-APP-003; shared controls: WP-APP-004 | Inventory/grouping specified; route and authorization behavior future work |
| MAP-UI-COMP-003 | Global Top Bar — title, breadcrumbs, connectivity/chain status, wallet balance, notifications, account menu and conditional Network selector | Route context and authoritative status/account/network data in; visible global context out; consumed by all shell pages | Shell composition: WP-APP-002/004; route context: WP-APP-003; data producers retain domain ownership | Field contract specified; source producers, authorization, refresh and stale-data semantics unresolved |
| MAP-UI-COMP-004 | Main Content Host — render current page under shared heading/layout and common loading/empty/error/focus conventions | Selected page module and approved state in; page content/contextual actions out; consumed by page modules | Desktop UI composition; common controls: WP-APP-004; pages retain feature-task ownership | Design-specified region; no runtime content host observed |
| MAP-UI-COMP-005 | Dashboard View — Account, AI, Orders, Recent Activity and Quick Actions groups | Authoritative balance/reputation/stake/reward, model/network/task health, order and event data in; summary/activity/actions out | Layout/data-field/freshness: WP-APP-005; data dictionary/producers: WP-APP-014; actions/errors: WP-APP-015 | Field inventory and destination map specified; producers/query/freshness and UI implementation open |
| MAP-UI-COMP-006 | Settings View and Preference Categories — Account, Security, Wallet Security, Notifications, Privacy, Storage and Application Preferences | Authorized preference metadata/stored values in; settings view and change intents out | Category baseline: WP-APP-001; preference design: WP-APP-006; schema/persistence: WP-APP-016; edit/save/reset: WP-APP-017 | Seven categories specified; no defaults, persistence or product code path asserted |
| MAP-UI-COMP-007 | Shared UI Component/State System — reusable controls, cards, forms, tables, dialogs, status indicators, notifications and semantic states | Page data/interaction state in; reusable visual/interaction primitives out; consumed by all pages | Component contracts: WP-APP-004; accessibility integration: WP-APP-007; keyboard/focus and contrast/high-DPI: WP-APP-018/019 | Design conventions enumerated; no component library/rendered UI verified |

### Ownership and dependency boundaries

1. Shared shell is a presentation boundary. It does not merge AI Compute, management/ownership or Blockchain Network responsibilities and is not their data source.
2. Internet connectivity and Blockchain synchronization are separate status concepts. Wallet/network values must come from authorized sources; this map defines no APIs or persistence.
3. Dashboard is an account-level projection, not a second source of truth. Orders, transactions, rewards, model/network/task state and recent events retain their owning producers.
4. Settings categories do not authorize a new secret-handling, wallet custody, privacy, retention or synchronization policy.
5. The navigation map is target information architecture. Stable route IDs, authorization and history remain owned by WP-APP-003.
6. No component is classified verified_implemented because a design description exists. A later mapping update must cite code, tests, build and observed behavior before changing implementation status.

Change-impact consumers are WP-APP-002 through WP-APP-007 and the relevant child tasks identified above. These are responsibility relations, not additional prerequisite edges.

---

## WP-MODEL-001 — Model catalogue logical ownership — MAP-WP-MODEL-001-001 — 2026-12-08

**Mapping baseline:** main commit `1afe27ea76e6bf4754e7a502d1b11a9d7dc9891e`; product source blob `5253d29bd2f70043719777d6335200b498c81ffb`; source §§4, 4.1, 5, 9 and 31.1.  
**State vocabulary:** all entries below are `source_defined` logical components or contracts, not `verified_implemented` components.

### 1. Model-domain component registry

| Stable map ID | Logical component | Inputs | Outputs / responsibilities | Owner / consumers | Current state |
|---|---|---|---|---|---|
| MAP-WP-MODEL-001-COMP-001 | Model Catalogue and Provenance | Publisher-declared metadata, official repository identity, immutable revision references, artifact inventory and retrieval observations | Versioned model catalogue entry; source/revision provenance; Model Manifest input | Parent domain baseline; WP-MODEL-002/-003; consumers: Desktop AI Workspace, Local Model Runtime and Model Partition Manager | `source_defined`; no product service/source path observed |
| MAP-WP-MODEL-001-COMP-002 | Artifact Integrity and Authenticity Gate | Exact revision, manifest item, expected size/digest evidence, trusted signer statement and retrieved bytes | Separate integrity and authenticity outcomes; rejection/quarantine evidence | WP-MODEL-004; consumers: verified model store, Local Model Runtime and network model distribution | `source_defined`; verifier not implemented |
| MAP-WP-MODEL-001-COMP-003 | Licence Evidence and Context Eligibility | Exact model revision, weights/code/related artifact scope, primary licence text, publisher terms, reviewer evidence and intended usage context | Context-specific allow/restrict/block/unknown decision and obligations | WP-MODEL-005; consumers: local runtime, commercial service path, redistribution/node transfer, node cache and user download | `source_defined`; no legal clearance or eligibility service observed |
| MAP-WP-MODEL-001-COMP-004 | Hardware and Runtime Compatibility Evidence | Publisher requirements, repository observations, local CPU/GPU/RAM/VRAM/storage/driver data, runtime/format and benchmark evidence | Version-scoped compatibility/preflight result; warning vs incompatible distinction | WP-MODEL-006; consumers: local inference and distributed admission/scheduler | `source_defined`; no runtime or benchmark implementation observed |
| MAP-WP-MODEL-001-COMP-005 | Model Partition Map / stage descriptors | Exact Model Version, model architecture, supported partition rule and node capabilities | Ordered stage/block descriptors and stage-to-node placement constraints | WP-NET-CREATE-001 and distributed compute orchestration; Network Owner manages the manifest/map | `source_defined`; schema, partition algorithm and stage granularity unknown |

### 2. Inputs, outputs and boundary ownership

The model catalogue is a domain responsibility that supplies inputs to local inference and distributed orchestration. It does not own execution, compute-node admission, order settlement or blockchain consensus. Model Manifest and Model Partition Map are management records controlled by the Network Owner under source §9.3; that control-plane responsibility is not part of the mathematical model or the model catalogue's data schema.

The local consumer chain is: catalogue entry → exact-version/source/integrity/licence assessment → host hardware/runtime compatibility → Local Model Runtime → local conversation/task history. Local inference does not require joining another user's compute network.

The distributed consumer chain is: catalogue/model version → independent transfer/cache licence gate → model-stage suitability/partition map → Network Owner/network coordination → scheduler and eligible compute nodes running successive Pipeline Parallelism stages. Model permission for local execution does not authorize redistribution, transfer to nodes or caching.

### 3. Ownership and current-versus-target classification

The Task Catalog/EWB owns the work-package responsibilities listed in the requirements partition. This parent does not designate a named code owner, implementation repository path, process boundary, service deployment or storage engine. Those are unknown until a downstream approved task records them.

The inspected tracked tree has no model catalogue, model acquisition adapter, artifact verifier, model runtime or product source component path. The current Windows manifest is `pending_decision`, with owner approval false, no technology/target/source roots and null build/test/publish/smoke commands. These target components must not be described as implemented.

### 4. Non-conflation rules

- Catalogue discovery is not source approval.
- A publisher metadata claim is not an independent hardware measurement.
- Repository observation is not proof of the later retrieved bytes.
- Digest equality is not signer/publisher authenticity.
- Artifact integrity is not licence permission.
- Local-inference eligibility is not commercial, redistribution, node-transfer, cache or download eligibility.
- Hardware compatibility is not runtime execution proof or benchmarked performance.
- Model Partition Map / Network Owner management does not turn the separate AI Compute Network into the Blockchain Network.


## WP-AI-LOCAL-001 — Local execution logical component ownership — MAP-WP-AI-LOCAL-001-001 — 2026-12-08

**Map baseline:** main eb029196804d250ceace247317ae2cd099032a47.  
**Task outputs:** OUT-001 (including FE-001) in Production/Development/base-documents/project-structure-engineer/task-reports.md; OUT-002 in Production/Development/base-documents/safety-engineer/task-reports.md.  
**Scope:** logical responsibilities and downstream ownership only. The component names below are documentation identifiers, not approved module/class names, source paths, processes or implemented services.

### 1. Local execution component registry

| Stable component ID | Logical component / responsibility | Inputs | Outputs / responsibilities | Owner and consumers | Current evidence/status |
|---|---|---|---|---|---|
| MAP-WP-AI-LOCAL-001-COMP-001 | Host Capability Inventory and Snapshot | Windows host observations for CPU, each GPU, RAM, per-device VRAM, storage, driver and runtime; probe provenance, units, timestamps and availability | Normalized, time-bound capability snapshot; explicit unavailable/stale values; resource/device identity | WP-AI-LOCAL-002; detailed owners WP-AI-LOCAL-007 and WP-AI-LOCAL-008. Consumer: compatibility evaluation | source_defined dimensions; logical decomposition specified by OUT-001 §3 and FE-001 §14.2; no probe service or snapshot schema implementation observed |
| MAP-WP-AI-LOCAL-001-COMP-002 | Local Compatibility Evaluator | Exact model/runtime requirement profile, current host snapshot, required non-numeric driver/runtime predicates | Compatible, Compatible with Performance Warning or Not Compatible; reasons and limiting dimensions; incomplete evidence prevents a result | WP-AI-LOCAL-003; detailed owners WP-AI-LOCAL-009 and WP-AI-LOCAL-010. Consumers: model readiness and local runtime gating | source_defined outcomes; task-level deterministic predicate specified by OUT-001 §4 and FE-001 §14.3; no executable evaluator or calibrated benchmark observed |
| MAP-WP-AI-LOCAL-001-COMP-003 | Model Acquisition and Verified Cache Lifecycle | Exact-version model catalogue/provenance/licence evidence from WP-MODEL-001; approved source/revision, complete artifact inventory, destination storage and transfer request | Transfer/resume/cancel result; staged artifacts; integrity/authenticity/eligibility gate outcomes; atomic verified-cache activation; quarantine/failure result | WP-AI-LOCAL-004; detailed owners WP-AI-LOCAL-011, WP-AI-LOCAL-012 and WP-AI-LOCAL-013. Consumers: local runtime and selected model UI | source_defined acquisition sequence and model-domain gates; OUT-001 §5 / OUT-002 §§3–6; no downloader, verifier, cache service or artifact store implementation observed |
| MAP-WP-AI-LOCAL-001-COMP-004 | Local Inference Runtime Adapter and Model Lifecycle | Verified, locally eligible exact model revision; compatibility evidence; approved runtime/provider and configuration; reserved host resources | Provider-neutral open/load, run/stream, stop/cancel and close/unload outcomes; model/runtime lifecycle and resource release | WP-AI-LOCAL-005; detailed owners WP-AI-LOCAL-014, WP-AI-LOCAL-015 and WP-AI-LOCAL-016. Consumer: local session coordinator | source_defined local runtime requirement; logical adapter/lifecycle specified in OUT-001 §6; exact provider, framework, adapter and process boundary remain unselected/unimplemented |
| MAP-WP-AI-LOCAL-001-COMP-005 | Local Session, Context and Response Coordinator | User input, session identity, ordered messages, exact model revision, runtime binding and context configuration | Isolated local turn execution; context/overflow outcome; cancellation acknowledgement/failure; partial, completed or failed response state; session history boundary | WP-AI-LOCAL-006; detailed owners WP-AI-LOCAL-017 and WP-AI-LOCAL-018. Consumers: accepted AI Workspace shell and local task/history use cases | source_defined local conversation behavior; OUT-001 §7 and OUT-002 privacy review; no session store/service or inference response implementation observed |

The existing AI Workspace / Run Model Locally entry is owned by the accepted application-shell baseline WP-APP-001. This parent Task consumes that entry; it does not create another UI page, navigation root or competing application shell. Model identity, publisher/source provenance and licence evidence remain owned by the model domain WP-MODEL-001; the local execution components consume those decisions and do not duplicate or supersede them.

### 2. Producer/consumer and ownership relationships

| Producer / owner | Produces or owns | Consumer | Relationship | Boundary |
|---|---|---|---|---|
| WP-MODEL-001 model-domain catalogue/provenance/licence responsibilities | Exact model identity/revision, source evidence, artifact inventory and context-specific local-use eligibility | COMP-003 and COMP-004 | supplies / gates | Local use is an independent licence context; distributed transfer, node caching, commercial service and redistribution do not inherit local permission |
| COMP-001 / WP-AI-LOCAL-002 | Time-bound host capability snapshot and per-resource measurement provenance | COMP-002 | supplies | RAM and VRAM remain distinct; device values are not pooled without approved/runtime evidence |
| COMP-002 / WP-AI-LOCAL-003 | Compatibility outcome and reasons | COMP-003 / COMP-004 | gates | Incomplete mandatory telemetry is not a compatibility outcome and cannot be promoted to pass |
| COMP-003 / WP-AI-LOCAL-004 | Verified, active artifact set pinned to exact model revision | COMP-004 | supplies | Staging/partial/unverified artifacts are not loadable; cache and runtime lifecycle must protect active/pinned revisions |
| COMP-004 / WP-AI-LOCAL-005 | Runtime/model instance, operation results and resource lifecycle | COMP-005 | executes / returns | Runtime readiness is distinct from licence eligibility and host compatibility; runtime/provider is not selected |
| COMP-005 / WP-AI-LOCAL-006 | Local session/turn identity, context and response state | AI Workspace shell and task/history consumers | exposes / presents | Prompt, context, intermediate data and generated private output remain in the local boundary for local mode |
| Safety Engineer / OUT-002 | Threat and trust-boundary requirements | COMP-003, COMP-004 and COMP-005 | constrains / validates | Proposed controls are not evidence of deployment or runtime effectiveness |
| Project Mapping Engineer / OUT-003 | Requirement/component/child/evidence links | Senior Engineer and future change owners | traces / indexes | Mapping supports impact analysis; implementation and acceptance remain owned by Senior Engineer and responsible specialists |

### 3. Parent/child ownership and non-conflation

- WP-AI-LOCAL-002 owns the parent hardware/runtime inventory package; WP-AI-LOCAL-007 owns Windows hardware capability probe detail; WP-AI-LOCAL-008 owns normalized snapshot/provenance. The parent is a roll-up, not a duplicate implementation owner.
- WP-AI-LOCAL-003 owns compatibility/benchmark package; WP-AI-LOCAL-009 owns decision thresholds and margin policy; WP-AI-LOCAL-010 owns repeatable benchmark protocol and calibration evidence.
- WP-AI-LOCAL-004 owns transfer/install/cache package; WP-AI-LOCAL-011 owns transfer progress/resume/cancellation; WP-AI-LOCAL-012 owns verified installation/atomic activation; WP-AI-LOCAL-013 owns quota/cleanup/retention.
- WP-AI-LOCAL-005 owns runtime adapter/lifecycle package; WP-AI-LOCAL-014 owns adapter interface; WP-AI-LOCAL-015 owns load/unload and resource reservation; WP-AI-LOCAL-016 owns runtime isolation/failure containment.
- WP-AI-LOCAL-006 owns local session/context/cancellation package; WP-AI-LOCAL-017 owns session identity/context/message ordering; WP-AI-LOCAL-018 owns cancellation/retry/response presentation.

No component above is a Blockchain Validator, Task Verifier, AI Compute node or Network Owner. Local model runtime execution does not imply network membership or blockchain participation. The Model Catalogue and Local Runtime are distinct responsibilities; the model-domain Model Manifest/Partition Map remains a separate management concern and is not repurposed as a local session schema.

### 4. Current-versus-target classification

- **Current verified product implementation:** no local inference application component, runtime, hardware inventory service, compatibility evaluator, downloader, verifier, cache, session service or Windows product source path was found in the inspected repository snapshot. The recursive Git tree contains 222 entries and no application source/project file under Production/Development outside repository validation tools/tests.
- **Source-defined / task-specified target:** the five logical responsibility groups and their inputs/outputs above are grounded in source §§4–6, OUT-001 §§2–7, OUT-002 and the Catalog/WBS child assignments.
- **Owner-approved implementation technology:** unknown/pending. The Windows Manifest remains pending_decision under WP-ARCH-020; no runtime/provider, framework, native library, source root, product target or process topology is approved by this Task.
- **Implementation ownership:** the five parent/child packages are assigned in Catalog/WBS. This map does not create code ownership paths or claim any child has started or completed.

