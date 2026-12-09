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

## WP-ARCH-007 — Actor catalogue, principal types and responsibility boundaries

**Record state:** Source-traceable actor and identity-boundary catalogue. This is a conceptual architecture map, not an approved authentication protocol, credential design, permission policy, state machine, deployment topology or implementation record.

**Repository baseline:** `artinrahimi81/White-P`, `main`, commit `7b320e28d981bbcb7ffacaa85f8e88becff80679`.  
**Authoritative source:** `Production/task-decomposition/main-document.md`, §§1, 2, 14, 17 and 32. The source remains read-only.  
**Task contract:** `Production/Development/task-catalog.md` — WP-ARCH-007.  
**Prerequisites:** WP-ARCH-001 and WP-INIT-003; both were `done` in the captured graph and their canonical status/output records were present.

### 1. Identity vocabulary and modelling rules

The catalogue separates five concepts that must not be treated as interchangeable:

| Concept | Meaning in this map | Boundary |
|---|---|---|
| **Principal** | An accountable human or organization that can hold an account or be assigned a business role | A principal is not automatically a machine, service process or protocol participant |
| **Business role** | A context-specific responsibility such as customer, service provider, network owner or node operator | A role is an authorization/ownership assignment; it does not create a new account or inherit other roles |
| **Machine / node identity** | An identifier for one computer, node instance or runtime participant | It is separate from the human or organization operating the host |
| **Service identity** | An identity assigned to an automated component or external service acting without a human at each operation | It is not the personal account or credential of its operator |
| **Protocol-role identity** | An identity recognized for a protocol function such as blockchain validation or task verification | Eligibility and authority are role-specific; host co-location does not merge protocol roles |

These are mapping-level identity categories used to make ownership and trust boundaries explicit. The product source requires separation of network and node roles, but does not choose an account model, identity provider, credential format, cryptographic algorithm, key custody design, enrollment policy or role-authorization protocol.

### 2. Actor and principal catalogue

The lifecycle column records a **conceptual lifecycle boundary** to make the actor's entry, active responsibility and exit visible. It is not a normative state machine. Exact transition triggers, approval rules, timing, suspension causes, recovery and retention remain assigned to the relevant identity, security, compute or blockchain contracts.

| Actor / role | Principal and identity class | Definition and responsibility | Conceptual lifecycle boundary (not an approved protocol) | Accountable logical owner domain | Main relationships / consumers |
|---|---|---|---|---|---|
| **End user / desktop operator** | Human principal; application account/session identity | Installs and operates the Windows client; selects local or distributed use and interacts with the product | Account established → active use/session → suspended or closed; session lifecycle remains distinct from account lifecycle | Windows desktop application and Identity & Access responsibility | AI Workspace, Explore, Orders & Deliveries, Blockchain & Wallet, Settings |
| **Customer / task requester** | Human or organization principal holding a requester role | Requests an AI service or task and participates in the customer side of the order and delivery lifecycle | Requester role enabled → order requested/active → completed, cancelled or disputed order; business-role status is separate from account status | Marketplace, Order and Settlement domain | Service provider, Defined Task/Service, payment, delivery, feedback, verification and settlement |
| **Service provider** | Human or organization principal holding a provider role | Defines and offers an AI service/Defined Task and fulfils accepted customer requests | Provider profile configured → service listed/active → paused or withdrawn; listing eligibility rules remain open | Marketplace and Service Lifecycle domain | Explore, customer/requester, AI execution, orders, delivery and reputation |
| **Network owner** | Human or organization principal with an owner assignment | Holds the logical ownership responsibility for a compute network's configuration and management records | Ownership assigned → owner-active → delegated, transferred or revoked; delegation and recovery authority remain open | Network Management and Ownership layer | Network Coordinator, membership, configuration, model manifest, task/prompt and operational records |
| **Network coordinator** | Service identity, acting under an owner-authorized management boundary | Performs coordination responsibilities for network configuration, membership and model-stage assignment metadata | Service provisioned → authorized/active → unavailable, replaced or decommissioned; authority delegation and high-availability topology remain open | Network Management and AI Compute coordination | Network owner, Node Discovery, Task Scheduler, Model Partition Manager and Compute Nodes |
| **Network member** | Human or organization principal with a network-membership role | Joins an existing compute network and participates under the network's membership rules | Invitation/request → admitted → active member → suspended, left or removed; admission and removal criteria remain open | Network Management and Membership domain | Network owner, compute providers, Compute Nodes and network configuration |
| **Compute provider / node operator** | Human or organization principal; operator role | Contributes and operates a computer's resources for AI computation | Provider participation enabled → host/resource associated → operating → withdrawn or suspended; resource commitments and sanctions remain open | AI Compute Operations / Node Operations | Compute Node, Network Owner, capability inventory, node admission and scheduling |
| **Compute Node** | Machine / node-instance identity; may use a separate service identity | Executes an assigned model stage and exchanges the stage output/intermediate activation with the next Pipeline Parallelism stage | Provisioned → discovered → admitted → online/eligible → offline or quarantined → withdrawn; health/admission criteria remain open | AI Compute execution and Node Operations | Compute provider/operator, Model Runtime, Task Scheduler, Model Partition Manager and next pipeline stage |
| **Model publisher / source registry** | Organization principal and/or external service identity | Publishes model metadata, exact revisions, artifacts, source provenance and licence information | Source identified → exact revision observed/reviewed → context-specific eligible, restricted, rejected or unknown; a source name is not blanket approval | Model Catalogue and Provenance domain | Model Catalogue, Model Revision, Artifact Integrity and Licence Assessment |
| **Blockchain full-node operator** | Human or organization principal; operator role | Runs and maintains a blockchain full node | Operator provisioned → node configured/operated → maintenance or retired; operating permission is distinct from validator eligibility | Blockchain Network Operations | Blockchain Full Node, P2P Network, ledger operations and node health |
| **Blockchain Full Node** | Machine / service identity for a ledger participant | Receives blocks and transactions, validates transactions under protocol rules, maintains ledger state and rejects invalid blocks | Initialized → joining/synchronizing → synchronized/active → stale/offline → withdrawn; synchronization and admission rules remain open | Blockchain node operations / Blockchain Network | Blockchain Core, P2P Network, Transaction System and ledger state; not automatically a validator |
| **Blockchain Validator** | Protocol-role identity; operator is a separate human or organization principal | Participates in the separately governed blockchain consensus process and performs validator duties defined by the eventual protocol | Candidate/eligible → selected/active → inactive, suspended or removed; selection, stake/collateral, penalties and finality rules remain open | Blockchain Protocol and Consensus Governance | Consensus Mechanism, Blockchain Core, validator operations and protocol reward accounting |
| **AI Task Verification Node** | Protocol-role or service identity; operator is separate | Reviews order/contract, payment, delivery, customer feedback, reputation and reward evidence and signs a verification result | Registered → eligible → assigned to a review → reviewing → signed/released → inactive or removed; committee selection and quorum remain open | AI Task Verification domain | Project Settlement Record, Order/Delivery, feedback, reputation/reward accounting and settlement |
| **External network / infrastructure operator** | External organization principal and/or service identity | Supplies operating-system, network transport, connectivity or other infrastructure outside WHITE-P's responsibility boundary | Provider identified → service available → degraded/unavailable → replaced or retired; service-level and jurisdiction terms remain external dependencies | External Infrastructure boundary; exact contract owner not established | Windows host, network transport, external endpoints and operations |
| **Private object-storage operator** | External organization principal and/or storage service identity | Stores or serves private delivery files/artifacts under a separate access and data-control boundary | Provider configured → object stored/served → access revoked or retention expiry → deleted/withdrawn; retention duration, deletion verification and key ownership remain open | Private Storage / Delivery domain | Delivery workflow, authorized customer/provider access, privacy and settlement evidence |

**Actor/role interpretation:** one person may act as a customer, provider, network owner or node operator, but the account principal and each role assignment remain distinguishable. An organization may own or operate resources without making every employee the organization principal. A machine may host several processes, but the host does not collapse their logical identities.

### 3. Role separation and identity ownership constraints

1. **Human account is not a node key.** The human account/session identity used by the desktop operator must not be silently reused as the identity of a Compute Node, Blockchain Full Node, Validator or AI Task Verification Node.
2. **Operator is not operated node.** The human/organization responsible for a computer is the operator principal; the machine/process identity represents the node instance. Accountability links them without equating their credentials.
3. **Compute participation is not blockchain authority.** A Compute Node or Network Member does not automatically acquire Blockchain Full Node, Validator or AI Task Verification authority.
4. **Full node, validator and task verifier remain distinct.** Their inputs, operations, protocol permissions, evidence, rewards and penalties have different owners. The same physical computer may host multiple roles, but each role requires separately represented identity, eligibility and authority.
5. **Service identity is not a person's account.** Network coordination, storage and other automated operations require a service-identity boundary if/when implemented; this map does not choose its credential or deployment mechanism.
6. **Publisher provenance is not licence approval.** An identified model source does not establish that a specific model revision, artifact or intended use is licensed.
7. **Business roles do not imply permissions by similarity.** Customer, provider, network owner, member, node operator and protocol-role assignments must be granted and evaluated within their own authority boundary.

These constraints preserve the source-defined separation in §§1.2, 14.3 and 17. They do not specify cryptography, PKI, token formats, key storage, attestation, Sybil resistance, committee randomness or account recovery.

### 4. Logical ownership map

| Responsibility | Accountable logical owner | Owns / maintains | Explicitly does not imply |
|---|---|---|---|
| Human and organization principal lifecycle | Identity & Access responsibility (exact implementing domain remains to be allocated) | Principal record, account status and organization/member relationship | A selected identity provider, authentication protocol or credential type |
| Business role assignment | The domain that owns the role (Marketplace, Network Management, Compute Operations or Blockchain Governance) | Role purpose, eligibility input and role-specific lifecycle | Automatic inheritance of other roles or privileges |
| Compute-node identity and lifecycle | AI Compute Operations / Node Operations | Compute node registration, health and stage-execution participation | Blockchain validator status or ownership of the operator's personal account |
| Network ownership and coordinator authority | Network Management and Ownership | Network configuration, owner assignment, delegation/recovery requirements and coordination metadata | A centralized/single-device deployment decision or approved high-availability scheme |
| Blockchain full-node identity and operations | Blockchain Network Operations | Ledger participation, synchronization and node operations | Consensus-validator privileges |
| Validator identity and eligibility | Blockchain Protocol / Consensus Governance | Validator role, protocol eligibility and validator performance | An approved consensus algorithm, stake model or slashing policy |
| Task-verifier identity and review authority | AI Task Verification domain | Review assignment, evidence review and signed verification result | Model inference authority or blockchain consensus |
| Model publisher and source provenance | Model Catalogue and Provenance | Publisher/source identity, exact revision and provenance observations | Legal clearance or universal licence permission |
| External network and private storage | External Infrastructure / Private Delivery boundaries | Provider relationship and service-operation responsibility | Approval of data residency, retention, encryption or key custody |

The table names **logical accountability domains**, not named employees, teams, code owners or separate deployment processes. Organizational ownership and exact code paths remain unassigned until the relevant tasks and product target establish them.

### 5. Cross-domain identity relationships

| Relationship | Producer / accountable side | Consumer / relying side | Boundary to preserve |
|---|---|---|---|
| Desktop account → business role | Identity & Access / role-owning domain | Marketplace or Network Management | Account identity is stable; role grant is contextual and revocable |
| Network owner → coordinator service | Network Management / owner authority | AI Compute coordination | Owner authority and coordinator service identity are not the same principal |
| Node operator → Compute Node | Compute Operations / operator principal | Node admission and scheduling | Operator accountability does not replace node-instance identity |
| Compute Node → AI stage execution | AI Compute execution | Model Runtime, scheduler and next pipeline stage | Compute output is not blockchain consensus or order verification |
| Full-node operator → Blockchain Full Node | Blockchain Operations | Blockchain Core and P2P Network | Ordinary ledger participation does not grant Validator role |
| Validator identity → consensus | Blockchain Governance / Consensus Mechanism | Blockchain Core | Validator role is separate from Full Node and AI Task Verification |
| Verifier identity → signed review | AI Task Verification domain | Settlement workflow / blockchain-facing settlement reference | A signed review is not itself a consensus decision |
| Publisher/source → model revision | Model Catalogue and Provenance | Catalogue, integrity and licence gates | Source identity, artifact integrity and licence eligibility remain separate decisions |
| Storage operator → private delivery object | Private Storage / Delivery domain | Authorized customer/provider | Public ledger records must not be treated as private file storage |

These are logical responsibility and information-flow relationships, not approved APIs, message schemas, cryptographic signatures or network protocols. Versioning and transport are assigned to the relevant interface tasks.

### 6. Open decisions and evidence gaps

The following decisions remain explicitly open and are not resolved by this catalogue:

- Principal registration, authentication, account recovery, organization delegation and account-to-role association.
- Machine/node identity issuance, revocation, attestation, host replacement and hardware binding.
- Service-identity provisioning, secret storage, rotation, least-privilege scopes and service shutdown.
- Cryptographic algorithm, PKI/trust root, signature profile, key custody, backup and recovery.
- Network-member admission, owner succession/delegation, coordinator high availability and dispute authority.
- Validator selection, consensus protocol, stake/collateral, slashing, finality and reward rules.
- Task-verifier eligibility, selection, committee independence, quorum, conflict handling and signature format.
- Sybil resistance and the relationship between a human/org principal, multiple hosts and multiple node identities.
- Private storage provider, data jurisdiction, retention periods, deletion proof and authorization revocation.

No identity, credential, trust or security control is claimed implemented or effective by the presence of this document.

### 7. Current implementation state versus target catalogue

At the captured repository baseline, the tracked tree contained planning/architecture records, Python validation tools/tests, workflows and a Windows build manifest; no desktop product source project, executable target, compute-node runtime, blockchain full-node service, validator service or task-verifier runtime was evidenced in the inspected tree. The Windows build manifest remained `pending_decision`, with owner approval false and product target/source roots/build commands unset.

Accordingly, all actors and relationships in this section are **source-defined or mapping-level conceptual target roles**, not verified running product identities. A later mapping update may classify a role or component as implemented only after it identifies real source paths, reproducible tests, an exact-commit build where relevant and observed runtime evidence.

### 8. Source traceability and downstream ownership

| Source | Actor/identity requirement represented | Relevant downstream areas |
|---|---|---|
| §1 and §1.2 | Desktop use, local/distributed operation and separation of compute from management | Windows app, local AI and network management tasks |
| §2 | Windows-first operator context and version-specific model source/licence boundaries | Model Catalogue, local runtime and distribution eligibility |
| §9.3 | Network ownership, coordinator responsibility, configuration, membership and records | Network owner, membership, coordinator availability/recovery |
| §§12–13 | Customer/provider roles and order/payment/delivery lifecycle | Explore, marketplace, order, delivery and settlement |
| §§14.1–14.3 | Compute-node identity, separate AI and blockchain infrastructures, distinct roles | Compute, blockchain, role identity and coordination |
| §17 | Full node, validator and AI Task Verification responsibilities and their separation | Blockchain node operations, consensus and task verification |
| §§29 and 32 | External dependencies, node/owner availability, private storage, operators and wider ecosystem participation | Security/privacy, operations/recovery, private delivery and settlement |

**Acceptance boundary:** this section establishes a reviewable actor/principal taxonomy, source-defined responsibilities, conceptual lifecycles, logical accountable owner domains and explicit non-conflation/open-decision boundaries. It does not claim that authentication, authorization, node identities, validator selection or verifier committees have been implemented or approved.

## WP-AI-TASK-001 — Defined Task logical components and ownership — MAP-WP-AI-TASK-001-001

**Baseline:** `main` 47a2f04503319f0646c34b0350cab2a097d07a0c; source blob `5253d29bd2f70043719777d6335200b498c81ffb`; WBS blob `db292a2cd63094fe0fe7fdacb3ae576696729235`. Component names are logical domain responsibilities, not discovered source-code modules or deployed services.

| Component ID | Responsibility / data flow | Owner / consumer | Evidence status |
|---|---|---|---|
| MAP-DT-CMP-001 — provider authoring surface | Provider edits task name, parameters, Main Prompt and General Information → draft definition. | Provider; intended AI Workspace/Defined Tasks surface. | §6 specifies; UI source not observed. |
| MAP-DT-CMP-002 — task domain definition | Groups provider/owner, identity, version, prompt/parameter references and General Information. | WP-AI-TASK-002; publication/order consumers. | OUT-001/WBS target; no persisted entity implementation. |
| MAP-DT-CMP-003 — parameter definition | Type, unique keyword, required flag and four options when applicable. | WP-AI-TASK-003; validators/input consumer. | §6.1 domain contract; no validator code observed. |
| MAP-DT-CMP-004 — prompt template | Provider-authored text with `/keyword` references. | WP-AI-TASK-004; reference resolver. | §6.2/OUT-001; no editor/parser code observed. |
| MAP-DT-CMP-005 — General Information | Category, Specialty, response-time estimate, contact method, USD price, external-payment declaration. | WP-AI-TASK-002 domain scope; Explore/listing consumer. | §6.3; no listing API/storage observed. |
| MAP-DT-CMP-006 — draft validation/publication | Validate parameter/reference consistency and create a new immutable published revision. | WP-AI-TASK-002/003/004; child contracts remain separate. | WBS target responsibility, not a deployed service. |
| MAP-DT-CMP-007 — published revision snapshot | Identifies exact published definition, prompt and parameter revision accepted by an order. | WP-AI-TASK-002/006/007; order consumer. | OUT-001/WBS target; no storage format selected. |
| MAP-DT-CMP-008 — customer/order input context | Captures submitted values for one order and accepted revision. | WP-AI-TASK-005/012/013; prompt assembly consumer. | Source §§6–7; no order input handler verified. |
| MAP-DT-CMP-009 — trust-separated prompt assembly | Keeps platform/system instructions, provider prompt and customer values distinct. | WP-AI-TASK-005/012; eventual model runtime. | OUT-002 proposed control; not implemented/tested. |
| MAP-DT-CMP-010 — execution/compute consumer | Consumes validated task and scoped input; may use local or authorized distributed AI compute. | Separate AI execution/network work packages. | Target consumer only; no runtime/endpoint evidenced. |

Provider ownership does not confer platform instruction authority. AI-compute participation does not imply blockchain-validator authority. Exact API, storage, deployment and transactional boundaries remain unassigned/unselected in this Task.

**Current observed:** OUT-001/OUT-002, QA matrix, WBS, Task Status and role records. **Target specified:** the ten logical responsibilities above. **Not claimed:** C4 containers/code components, classes, functions, API endpoints, DB migrations, deployment artifacts or product runtime.

## WP-IDENTITY-001 — Identity logical components and ownership map — MAP-WP-IDENTITY-001-001 — 2026-12-09

**Evidence baseline:** main `1c9a173640e60bdd978c71ec5ae359459e146a3f`; OUT-001 checkpoints 1–2; QA Work Log and identity WBS. Component names below are logical responsibilities, not observed code modules, processes, containers or deployed services.

### Identity component registry

| Component ID | Logical component / responsibility | Accountable domain and downstream owner | Producers / consumers | Current implementation state |
|---|---|---|---|---|
| `MAP-WP-IDENTITY-001-CMP-001` | Principal / account identity boundary | Identity domain; schema and principal/device/node relationships in WP-IDENTITY-002 (children 007/008). | Human/organization principal → Network Owner assignment, membership and role-grant domains. | Conceptual requirement only; no account or identity-provider service found. |
| `MAP-WP-IDENTITY-001-CMP-002` | Network ownership and management authority | Network Management / Ownership; WP-IDENTITY-001 baseline and WP-IDENTITY-002/004 detail. | Owner principal → network configuration, membership decisions and coordinator authority. | Source-defined responsibility; no management-plane implementation found. |
| `MAP-WP-IDENTITY-001-CMP-003` | Device, node-instance and network membership identity | Identity/Network Admission domain; WP-IDENTITY-002 (007/008), with network-join tasks as consumers. | Device/host and admission evidence → registered node identity/membership → schedulers and network services. | Domain requirement only; no node registry, attestation or admission runtime found. |
| `MAP-WP-IDENTITY-001-CMP-004` | Role taxonomy and authorization boundary | Role-owning domains; detailed resource/action policy and enforcement in WP-IDENTITY-004 (011/012). | Role admission/eligibility → Compute Operations, Blockchain Operations, Validator Center, Task Verification, Wallet/Treasury. | Role distinctions and non-inheritance specified; no authorization middleware or enforcement code found. |
| `MAP-WP-IDENTITY-001-CMP-005` | Credential and key-purpose separation | Security/identity key domain; WP-IDENTITY-003 (009/010). | Purpose-specific credential assertion → only its assigned role/action context. | Requirements documented; no credential issuer, key store, signature service or custody implementation found. |
| `MAP-WP-IDENTITY-001-CMP-006` | Identity and role lifecycle / revocation coordination | Identity lifecycle domain; WP-IDENTITY-005 (013/014). | Enrollment, activation, rotation, suspension, revocation and recovery decisions → network, validator, verifier and financial consumers. | State/transition requirements documented; no lifecycle runtime or propagation service found. |
| `MAP-WP-IDENTITY-001-CMP-007` | Ownership assurance, common-control, Sybil and conflict-of-interest domain | Trust / eligibility domain; WP-IDENTITY-006 (015/016), validator and verification consumers. | Ownership/binding evidence and eligibility observations → validator/verifier selection and trust decisions. | Threat/outcome requirements documented; proof and anti-Sybil mechanism remain open. |
| `MAP-WP-IDENTITY-001-CMP-008` | Identity-data classification and security audit boundary | Safety/privacy and operations domains; WP-IDENTITY-006/016 plus security/operations tasks. | Restricted identity evidence, public role metadata, secrets and audit events → authorized minimum-disclosure consumers. | Classification and handling requirements only; no telemetry, redaction or policy-enforcement runtime found. |

### Ownership and hand-off matrix

| Domain concern | Parent baseline | Granular implementation / contract owner | Explicit boundary |
|---|---|---|---|
| Principal/account/device/node domain and proof/binding | WP-IDENTITY-001 | WP-IDENTITY-002 → WP-IDENTITY-007/008 | No identity provider, ID format, proof issuer or attestation mechanism chosen here. |
| Role-to-key purpose/signing and key lifecycle | WP-IDENTITY-001 | WP-IDENTITY-003 → WP-IDENTITY-009/010 | No cryptographic profile, custody or hardware-protection choice. |
| Resource/action authorization and authoritative enforcement | WP-IDENTITY-001 | WP-IDENTITY-004 → WP-IDENTITY-011/012 | Parent defines role non-inheritance; detailed allow/deny policy and enforcement remain child-owned. |
| Enrollment, rotation, suspension, revocation and historical signature validation | WP-IDENTITY-001 | WP-IDENTITY-005 → WP-IDENTITY-013/014 | Parent specifies safe outcomes; exact protocol fields/propagation are downstream. |
| Ownership proof, conflict model, Sybil/privacy and appeal decisions | WP-IDENTITY-001 | WP-IDENTITY-006 → WP-IDENTITY-015/016 | Required outcomes are recorded; mechanism/thresholds/legal decisions remain open. |

The five numbered packages WP-IDENTITY-002..006 are downstream domain/implementation work packages. The Catalog's execution-child roll-up register separately registers each of these five as a roll-up parent for WP-IDENTITY-007..016. WP-IDENTITY-001 itself is not a registered execution-child roll-up parent.

### Current versus target component state

- **Current:** OUT-001, QA review, work logs, Task Status and map evidence exist as repository documents. The tracked tree contains no application product source project, executable target, identity module, account service, node registry, credential issuer, key store, authentication/authorization middleware, validator service or verifier service.
- **Target:** the logical identity/ownership/role/credential/lifecycle components and producer/consumer boundaries above.
- **Unknown:** deployment units, process/service boundaries, source roots, API names, persistence, message contracts, ownership of any future implementation module, key formats and technology.
- **Evidence status:** all components are `source_defined`, `derived_domain_requirement` or `target_unspecified`; none is `verified_implemented`.

**Trace cross-links:** principal/context `task-reports-system-context-and-stakeholders.md`; conceptual relationships `task-reports-domain-model-data-and-persistence.md`; logical contracts `task-reports-interfaces-contracts-and-dependencies.md`; security boundaries `task-reports-security-trust-boundaries-and-privacy.md`.


## WP-NET-CREATE-001 — Distributed compute-network creation and ownership — MAP-WP-NET-CREATE-001-001 — 2026-12-09

**Snapshot origin:** `db3a59accd3ebee6f8e58dd6647cf5fd88e58c07`; continued on the direct `main` chain. **Domain baseline:** `Production/Development/Tasks/WP-NET-CREATE-001/network-creation-domain-baseline.md`. These are logical domain maps only, not claims of implemented components.

### Component registry

| Component ID | Responsibility | Owner / producer / consumer | Current status |
|---|---|---|---|
| MAP-WP-NET-CREATE-001-CMP-001 — Network Owner principal binding | Accountable authority to create/manage network. | Identity/ownership domain; detailed owner contract WP-NET-CREATE-004/011. Management plane consumes authority result. | Source/domain specified; identity runtime not observed. |
| MAP-WP-NET-CREATE-001-CMP-002 — Owner Device/host | Setup host and optional first-node candidate. | Hardware/feasibility WP-NET-CREATE-003; admission WP-NET-CREATE-005. | Host agent/runtime not observed. Device possession is not owner authority. |
| MAP-WP-NET-CREATE-001-CMP-003 — Network aggregate/ID | Unique network identity, lifecycle and owner/model/partition references. | Creation transaction WP-NET-CREATE-005 / child 013; consumed by node registry/scheduling/recovery. | Domain specified; no persisted Network record observed. ID issuer/format open. |
| MAP-WP-NET-CREATE-001-CMP-004 — Network Management control plane | Owner authority, configuration, admission/assignment, management records and recovery orchestration. | Owner principal and management configuration WP-NET-CREATE-004 / children 011–012; consumes model/partition/capability evidence. | Target responsibility; no executable service observed. |
| MAP-WP-NET-CREATE-001-CMP-005 — Model Manifest/Partition Map | Exact model revision/provenance and versioned ordered stage graph. | WP-NET-CREATE-002 / children 007–008; source model catalogue WP-MODEL-001. | Domain concept; no final field schema or network runtime parser found. |
| MAP-WP-NET-CREATE-001-CMP-006 — Capability/compatibility evidence | Stage-specific RAM/VRAM, compute, storage, runtime/operator and network observations. | WP-NET-CREATE-003 / children 009–010; owner host/node produce evidence; feasibility qualifies it. | Required target evidence; no measured values/benchmarks in parent. |
| MAP-WP-NET-CREATE-001-CMP-007 — Compute Node identity/membership | Distinct node identity, explicit admission and accepted/rejected/pending/indeterminate membership outcomes. | WP-IDENTITY-001 prerequisite; WP-NET-CREATE-004/005 / child 014. | Domain specified; no node registry/service observed. |
| MAP-WP-NET-CREATE-001-CMP-008 — Pipeline stage runtime/scheduler | Executes pinned model/partition stages across eligible nodes. | Inputs from WP-NET-CREATE-002/003; later AI execution/runtime work. | Target only; no inference runtime/source observed. |
| MAP-WP-NET-CREATE-001-CMP-009 — Management backup/recovery | Versioned management state, integrity/authorization checks, restore and reconciliation. | WP-NET-CREATE-006 / children 015–016; owner authority input WP-NET-CREATE-004. | Domain requirement; no backup package/provider or restore run observed. |
| MAP-WP-NET-CREATE-001-CMP-010 — Independent Blockchain Network | Chain/consensus/full-node/validator/wallet/treasury duties and credentials. | WP-ARCH-001 accepted boundary; chain task families. | Source-defined separation; no chain implementation observed in current product tree. |

### Ownership and hand-off matrix

| Shared invariant | Parent responsibility | Detailed owner | Non-duplication boundary |
|---|---|---|---|
| Network identity, authority and lifecycle | WP-NET-CREATE-001 sets domain invariants and acceptance. | Consumed by WP-NET-CREATE-002..006. | Parent does not implement child schemas/services/drills. |
| Model revision and stage graph | Set revision binding and ordered-stage contract. | WP-NET-CREATE-002 → 007/008. | Does not redo owner configuration or transactions. |
| Capacity and compatibility evidence | Require evidence; unknown is not pass. | WP-NET-CREATE-003 → 009/010. | No benchmark values or approved 20% reserve are created here. |
| Owner permissions, configuration and secrets | Set principal/device/node separation. | WP-NET-CREATE-004 → 011/012. | No identity provider/key custody/payout policy selected. |
| Creation transaction and first-node registration | Set preflight, Active gate and observable outcomes. | WP-NET-CREATE-005 → 013/014. | No persistence fields/RPC/transaction implementation. |
| Backup and restore | Set recoverability/integrity/authorization requirements. | WP-NET-CREATE-006 → 015/016. | No encryption/provider/restore drill chosen. |

**Observed versus target:** the current 173-entry repository snapshot contains task/domain records but no product solution, compiled target, management service, node registry, inference runtime, database or backup executable. These conceptual components are not code modules/classes/packages; no source root, deployable process or file owner is assigned. APIs, serialization, storage, framework, dependency injection, runtime, deployment and custody remain unselected. No component is marked `verified_implemented`.

**Cross-partition trace:** actor context; requirements register; domain concepts; logical interfaces; workflows; trust/privacy partitions.
