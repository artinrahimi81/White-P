# System Architecture and Deployment-Context Map

- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Output:** OUT-002 — System architecture and deployment-context map
- **Status:** Source-traceable target-architecture view; no technology, runtime, hosting topology or product target is selected by this document.
- **Authoritative product source:** Production/task-decomposition/main-document.md, blob 5253d29bd2f70043719777d6335200b498c81ffb, read at main commit 1651c45cc0fa32715a607a235eedff83393269b0.
- **Current Windows build manifest:** Production/Development/windows-product-build.json, blob 87221704b3b865f77b25216f96629e430d3a3801; status pending_decision, owner approval false.
- **Related maps:** system context and stakeholders; components/ownership; domain/data/persistence; interfaces/contracts/dependencies; workflows/state machines; security/trust/privacy.

## 1. Architecture interpretation

WHITE-P is specified as a Windows-first desktop product with two separate but connected networks: the AI Compute Network and the Blockchain Network. The architecture also includes a management/ownership plane, marketplace and order workflows, private delivery/storage, task verification, wallet functions and settlement.

This map describes **logical components, responsibility boundaries and deployment contexts**, not a chosen physical topology or implementation stack. A logical subsystem is not automatically a Windows process, service, microservice, container, cloud resource or independently deployed binary.

The product's distributed inference model is Pipeline Parallelism: model stages are assigned to different computers. Tensor Parallelism is not silently substituted for that design.

### Evidence/status vocabulary

- **Source-defined target:** directly required or described by the product specification.
- **Logical grouping:** a responsibility boundary used to organize architecture; physical deployment may differ.
- **Open deployment decision:** hosting, protocol, process, storage or runtime choice not approved by the source.
- **Observed repository state:** actual files/manifest at the inspected SHA. It is not inferred from the target architecture.

## 2. Top-level logical planes

| Plane | Primary responsibility | Main actors/components | Boundary |
|---|---|---|---|
| Windows desktop experience | User-facing entry point for local AI, network, marketplace and wallet capabilities | Windows client UI, navigation, dashboard, settings and application workflows | User session/host operating system; exact UI/runtime technology remains unselected |
| Local AI execution | Catalogue, install/verify and run a model on the user's own computer | Model catalogue/provenance, hardware preflight, local runtime, model files, prompt/task authoring and history | Local host resources and model artifact trust; local inference does not require joining another compute network |
| AI Compute Network | Coordinate and execute distributed model stages | Network Owner, compute nodes, model partition map, discovery, scheduler, stage transfer, health/backup/failover and task execution | Separate node identity, resource consent, stage-data transfer and recovery boundary |
| Management and ownership | Maintain network identity/configuration and owner-controlled records | Owner identity, manifest/partition map, tasks/prompts, reward/payout settings, management records, logs and backups | Separate from model architecture and blockchain consensus; critical state must not exist only on the owner computer |
| Marketplace and order domain | Discover providers and manage accepted work through payment and execution dispatch | Explore registry, provider/listing, customer, order, contract/pricing snapshot, payment-verification queue | Order and payment state ownership; execution starts only after the applicable payment condition |
| Delivery and settlement | Protect final deliverables, feedback, verification and payout | Private delivery manifest/storage, customer download authorization, Settlement Record, reputation, two verification committees and final settlement | Private application data vs minimized public-chain commitment; no payout before both verification stages pass |
| Blockchain Network | Maintain ledger, transactions, consensus/finality, native coin and governance | Blockchain Core, P2P, full nodes, validators, transaction system, wallet, Explorer, RPC/API and governance | Independent protocol/network boundary; compute membership does not grant validator authority |
| AI Task Verification | Independently inspect order/settlement evidence and sign verification results | Eligible task-verification nodes, first committee and independent audit committee | Separate from model execution and blockchain consensus; identity/eligibility/reward/penalty remain role-specific |
| Application private data/storage | Preserve private application records and customer deliverables | Private application database and private object storage | Logical privacy boundary; provider, physical location, replication and key ownership are still open |

The table shows logical responsibility groups, not a final deployment count or service decomposition. The existing component and interface maps remain the more detailed source for per-component ownership and provider/consumer relationships.

## 3. Windows desktop client context

The Windows application is the user's primary experience and local integration point. At a logical level it contains:

- **Presentation and navigation:** AI Workspace, Explore, Blockchain & Wallet, Settings and other source-defined pages/flows.
- **Application workflow orchestration:** coordinates local inference, service/task authoring, network setup/join, order, delivery, wallet and identity interactions.
- **Local model integration:** reads model metadata, checks the local host, obtains approved model artifacts, verifies version/file integrity and invokes the selected local runtime.
- **Network member/owner integration:** manages user consent, resource limits, Network Owner operations and node participation where enabled.
- **Wallet and blockchain integration:** presents wallet/transaction workflows while delegating ledger validity/finality to the separate blockchain protocol.
- **Local data and security boundary:** protects local session data, credentials, downloaded artifacts and any locally held management state.

The source requires the initial application platform to be Windows and the user interface text to be English. It does not choose WPF, WinUI, MAUI, Electron, Qt, .NET, Rust, C++, WebView, a packaging format or any other framework/runtime.

No operating-system service model, install/update mechanism, single-instance policy, local IPC mechanism or concrete process boundary is selected here.

## 4. Local inference deployment context

**Logical placement:** the Windows client, its local model catalogue/management and the selected local inference runtime execute in the user's local computer context. Model artifacts are stored locally after acquisition from an official/verified source.

**Logical interaction:**

1. The user selects a catalogue model and reviews its exact version, licence and hardware requirements.
2. The client assesses CPU/GPU, RAM/VRAM, storage, drivers and runtime compatibility.
3. Compatibility result follows the source's Compatible / Compatible with Performance Warning / Not Compatible criteria, including the 20% initial safety margin.
4. The model is obtained from the approved official source; exact version and file integrity are checked; the applicable licence is reviewed.
5. The local runtime loads the model and receives prompt/task input.
6. Inference result and task history are returned to the local application workflow.

Local inference does not require another user's compute node and does not imply participation in the Blockchain Network. A local model runtime is not selected by this map. The source also requires customer input to remain data rather than trusted prompt instructions.

## 5. AI Compute Network deployment context

### 5.1 Network Owner environment

The Network Owner's computer initiates a network and is also registered as its first member. The logical management plane holds or controls:

- Network Identity and Configuration;
- Model Manifest and Model Partition Map;
- Defined Tasks and Prompts;
- Reward Settings and Payout Addresses;
- Ownership/Management Records;
- Required Logs and Backups.

This management/ownership responsibility is not part of the mathematical/model architecture. Sensitive management information must be encrypted and backed up; the owner computer must not be the only copy of critical state.

The physical deployment of coordinator/owner services, delegated administration, backup authority and management failover is not fixed.

### 5.2 Joining/member environment

A joining computer receives or enters a Network ID/invitation, reviews model/resource requirements, performs compatibility checks, estimates stage capacity, configures CPU/GPU/RAM/VRAM/bandwidth contribution limits and requests membership. The owner approves; the node is registered with a technically verifiable identity.

A display alias is not identity proof. A member can pause participation. The exact credential issuer, admission protocol, process hosting and resource-enforcement technology remain open.

### 5.3 Distributed execution control plane

Logical responsibilities include:
- network discovery and membership/admission;
- model manifest and partition graph;
- stage suitability and assignment;
- scheduler/coordinator decisions;
- node health and connection state;
- primary/backup coverage;
- checkpoint/resume eligibility;
- failure isolation, reassignment and recovery;
- operator alerts and network-test results.

The source-defined node connection states are Active, Inactive, Weak Connection and Unavailable. Normal coverage and backup coverage must be distinct.

### 5.4 Distributed execution data plane

The data plane transfers inputs/intermediate model-stage data and outputs between participating computers in Pipeline Parallelism order. It must preserve model/stage compatibility and permit recovery from the last valid computation state without duplicate or inconsistent output.

Participating nodes may see the intermediate data needed for their assigned computation. Encrypted transport does not make that plaintext invisible to the receiving compute node. Confidential-compute mechanisms remain a future/open investigation, not a selected guarantee.

### 5.5 Network failure and capacity

A Network Test must assess connectivity, transfer speed, latency, packet loss, model/runtime compatibility, stage order, a complete test request and uncovered stages. A resource estimate or count of volunteer computers is not proof of actual performance.

The source does not assign a physical coordinator topology, heartbeat interval, numeric latency target, scheduler algorithm, checkpoint cadence, backup placement algorithm or failover transport.

## 6. Marketplace, application data and delivery deployment context

### 6.1 Marketplace and order

Explore displays local/network services, providers and public listing information. Customer input is bound to an immutable order/contract context. Payment is validated through a branch:
- in-app: execution queue admission follows blockchain transaction finality;
- external: an accepted method is routed to a Payment Verification Queue, then to execution after authorized manager verification.

The application must preserve the order, payment and execution state boundaries. Exact external-payment evidence, FX authority and order-state transition guards remain open.

### 6.2 Application-private record storage

The full Project Settlement Record is kept in the application's private database. The source identifies the record's order/contract, price/payment, reputation, delivery, feedback, committee, vote, signature, reward and settlement fields. This is a logical private application-data context; it does not select a database engine, hosting provider, replication topology or retention model.

### 6.3 Private object storage and download

Final deliverables use private object storage. Customer access is authenticated and scoped to the Order ID and Customer ID, with short-lived/revocable download authorization verified server-side on each request. File type/size, malware/security scan and SHA-256 integrity are part of the delivery boundary.

The storage provider, region, replication, encryption-key owner, backup and deletion/retention periods remain open.

## 7. Blockchain Network deployment context

The Blockchain Network is a distinct network with its own protocol and peer/ledger lifecycle. Its source-defined logical components include Blockchain Core, P2P Network, transaction system, consensus mechanism, Blockchain Validators, Native Coin, Wallet, Explorer, RPC/API and governance.

- **Blockchain Full Node:** receives blocks/transactions, validates them according to protocol rules and maintains ledger state.
- **Blockchain Validator:** participates in the chain's consensus/validator duties.
- **AI Task Verification Node:** reviews order/settlement evidence and signs verification results; it is not a blockchain consensus role.
- **Wallet:** manages user-authorized address/key/transaction workflows; role-specific keys and credentials are separate.
- **Settlement anchoring:** only the settlement hash, order identifier, necessary financial information and signature roots are specified for public-chain anchoring. Private project files, customer personal data, prompts and download links remain off-chain.

A compute node is not automatically a full node or validator. The same computer may host multiple roles, but identity, key, eligibility/stake, duties, reward and penalty are separate for each role.

Consensus, finality, P2P protocol, RPC design, validator hosting, staking, custody and chain deployment topology remain unapproved.

## 8. Task Verification and settlement deployment context

Task Verification is a separate logical function from both AI inference and Blockchain consensus. After delivery and customer feedback, the Project Settlement Record is inspected by:
1. a first independent committee of exactly 100 eligible Task Verification Nodes, with at least 80 valid approvals;
2. a second independent, non-overlapping committee of exactly 100 eligible nodes, with at least 90 valid approvals.

Nonresponse is not approval. If full committee capacity is unavailable, the order stays Pending Verification; a smaller committee is not represented as a complete stage. If second-stage audit fails, the record becomes Frozen, payment is not finalized, and the dispute/re-review path is entered.

Only after both stages pass can Final Settlement validate payment/reputation, calculate authorized fees/rewards, release approved escrow, record reward transactions and final settlement hash, and mark completion.

The committee selection/randomness, common ownership detection, replacement policy, signature algorithm, key custody and re-review process are not selected here.

## 9. Cross-plane flow and trust boundaries

| Flow | Source/initiator | Destination/consumer | Boundary that must be preserved |
|---|---|---|---|
| Local model acquisition | Verified model catalogue/source | Local model storage/runtime | Exact version, file integrity, licence and runtime compatibility |
| Local inference | User/application | Local runtime | Customer inputs remain data; local execution does not imply distributed participation |
| Network formation | Network Owner application | AI Compute Network management/control plane | Owner authority and management records are protected and backed up |
| Member admission | Candidate node/user | Owner admission and compute network | Owner approval, technical identity and user resource limits |
| Stage execution | Scheduler/assigned node | Next assigned compute node | Pipeline order, stage compatibility, data exposure and last-valid-state recovery |
| Marketplace dispatch | Order/payment domain | AI execution service/network | Applicable payment condition must be met before queue dispatch |
| Delivery | Provider/compute workflow | Private storage and customer | Private file integrity; per-order/customer authorization and safe download |
| Settlement verification | Private Settlement Record | Independent task-verification committees | Immutable record version/evidence hash, separate roles and exact thresholds |
| Financial anchoring | Settlement logic | Blockchain Network/public ledger | Finality, no double payment and minimized on-chain data |

These are logical boundaries and flows, not selected network routes, message types or API schemas.

## 10. Repository-observed product/build state

At main commit 1651c45cc0fa32715a607a235eedff83393269b0, the Windows build manifest records:

- status: **pending_decision**;
- owner approval: **false**;
- technology and product target: **null**;
- product source roots: empty;
- Restore/Build/Test/Publish/Smoke Test commands: null;
- executable and installer paths: null.

The inspected tracked tree contains development planning documents, the task catalog/graph/status records, validation tools/tests and the Windows manifest. It does not contain a configured Windows application target or product source tree for an executable build at this baseline.

This is an observed current-state finding, not a statement that the target architecture is impossible. Windows technology and target selection remain gated by WP-ARCH-020 and explicit owner approval. The later WP-APP-020 bootstrap task may create the first real target only under the approved manifest contract. The Quality workflow's manifest-schema check is not a Windows product build.

## 11. Deployment decisions deliberately not made

The following are open and must not be inferred from this map:

- Windows UI/runtime framework, language, solution/project structure, installer/packaging and update strategy;
- local inference engine, model execution API and artifact storage location;
- coordinator/management process placement, service discovery, resource isolation and node admission protocol;
- network transport, peer protocol, message serialization, API style, authentication and event delivery;
- compute-node scheduling, checkpoint/backup placement and failover implementation;
- private database and object-storage providers, regions, replication, key management and retention;
- blockchain consensus/finality, P2P topology, RPC and transaction encoding;
- wallet custody, key protection/recovery and role-key hosting;
- committee randomness, independence/ownership proof, vote signing and replacement;
- observability, incident response, monitoring, backups and disaster-recovery topology.

No cloud provider, decentralized-storage network, database, transport protocol or operating-system service is selected.

## 12. Source and output traceability

| Architecture area | Primary product source | Related existing/next architecture output |
|---|---|---|
| Product context, Windows-first and operating modes | §§1–2 | OUT-001 system context; OUT-002 this document |
| AI/Blockchain network separation and roles | §§14,17 | OUT-001, OUT-003 components/ownership, OUT-005 interfaces |
| Local inference and model catalogue | §§4–6 | OUT-003, OUT-004 data map; WP-ARCH-011 and WP-MODEL-001 family |
| Network Owner, member, control/data plane | §§9–11,14,29 | OUT-003, OUT-006 workflows; WP-ARCH-012 and WP-NET-* families |
| Marketplace, orders, payment | §§12–13,23,26 | OUT-004, OUT-005, OUT-006; WP-ARCH-013, WP-ORDER-001 |
| Delivery and private storage | §§21,23,28 | OUT-004, OUT-007; WP-DELIVERY-001 |
| Task Verification and settlement | §§17,19,23–26 | OUT-006, OUT-007; WP-ARCH-014, WP-VERIFY-NODES-001, WP-SETTLEMENT-RECORD-001, WP-SETTLEMENT-FINAL-001 |
| Wallet, chain and validator role | §§14–18,27–28 | OUT-003, OUT-007; WP-CHAIN-001, WP-WALLET-001, WP-VALIDATOR-001 |
| Security, privacy, failure and quality | §§28–29,31 | OUT-007; WP-ARCH-018/019, WP-SECURITY-001, WP-MAINNET-READINESS-001 |
| Windows technology decision and executable build | §§2–3,29,32 | WP-ARCH-020; only after approval, WP-APP-020 |

## 13. Acceptance boundary

This output maps the Windows application context, local/distributed operating modes, AI Compute and Blockchain Network separation, management/ownership plane, marketplace/delivery/settlement and task-verification context, and the trust/deployment boundaries among them.

It does **not** choose technology or physical deployment, and it does not claim that a Windows application, network service, model runtime, wallet, private storage or blockchain implementation exists.

**OUT-002 evidence:** this document, the read-only product source at blob 5253d29bd2f70043719777d6335200b498c81ffb, the current Windows manifest at blob 87221704b3b865f77b25216f96629e430d3a3801, and the other source-traceable WP-ARCH-001 mapping outputs.

**Remaining WP-ARCH-001 output:** OUT-008 consolidated decisions, residual risks and downstream task traceability. All remaining open choices must stay unapproved until their assigned tasks and required owner decisions are complete.


## Final activation reconciliation — MAP-WP-ARCH-001-001 — 2026-12-07

The status statements above retain their original dated context. The consolidated Project Mapping activation now closes the earlier pending-partition references: all twelve canonical partitions are present with substantive, evidence-backed content; OUT-001 through OUT-008 remain verified; ACC-001 through ACC-007 are accepted in the final Task Status record. The root append-only index contains the MAP-WP-ARCH-001-001 record and the Senior Engineer coordinator hand-back is recorded in the Senior Engineer Work Log. The original Project Mapping activation was resumed and completed with `normal_activation_count = 1`; no additional specialist activation was created.

This acceptance is limited to the WP-ARCH-001 architecture-baseline and traceability scope. It does not approve any open product/technology decisions or claim a Windows application, executable, local model runtime, distributed network, blockchain service, wallet or production deployment exists. The Windows build manifest remains pending owner decision, and all downstream implementation/build/runtime tasks retain their own acceptance obligations.


## WP-NET-CREATE-001 — Distributed compute-network creation and ownership — MAP-WP-NET-CREATE-001-001 — 2026-12-09

**Snapshot origin:** `db3a59accd3ebee6f8e58dd6647cf5fd88e58c07`, continued through `ad76c46b95e3d815d431be894f8bf17525e0dece`. **Domain artifact:** `Production/Development/Tasks/WP-NET-CREATE-001/network-creation-domain-baseline.md`. This is a specification/domain map, not a code or runtime claim.

### Logical architecture and responsibility boundary

| Map ID | Logical plane / component group | Responsibility / hand-offs | Current and target classification |
|---|---|---|---|
| MAP-WP-NET-CREATE-001-ARC-001 | Owner management plane | Network identity/configuration revisions, owner authority checks, Model Manifest/Partition Map references, Defined Tasks/Prompts, Reward Settings/Payout Address references, management records/logs and recovery. | Target domain responsibility; no service/module deployed. OUT-001 §5; source §9.3. |
| MAP-WP-NET-CREATE-001-ARC-002 | AI Compute Network control path | Validates owner authority, exact model revision/licence, partition map, capacity evidence and unique Network ID; initializes and admits first node before Active. | Logical flow only; no API/protocol. OUT-001 §§6–9. |
| MAP-WP-NET-CREATE-001-ARC-003 | AI Compute execution data path | Carries model input, intermediate activations and stage outputs through ordered Pipeline Parallelism stages hosted by admitted Compute Nodes. | Target only; no runtime/transport/stage serialization selected. Source §§1.1, 14.1. |
| MAP-WP-NET-CREATE-001-ARC-004 | Model / partition domain | Provenance and exact revision; versioned ordered stage graph and adjacent-stage logical I/O boundaries. | WP-NET-CREATE-002 / children 007–008; OUT-001 §6. |
| MAP-WP-NET-CREATE-001-ARC-005 | Capacity / compatibility domain | Time-bounded evidence for stage-specific compute, RAM/VRAM, storage, runtime/operator and network suitability before assignment. | WP-NET-CREATE-003 / children 009–010. |
| MAP-WP-NET-CREATE-001-ARC-006 | Identity and first-node admission | Separates owner principal, owner device, Network ID and Compute Node; explicit first-node admission. | WP-IDENTITY-001 prerequisite; WP-NET-CREATE-004/005; OUT-001 §§4, 7–9. |
| MAP-WP-NET-CREATE-001-ARC-007 | Blockchain Network | Independent ledger/consensus/full-node/validator/wallet/treasury responsibilities and authority; not AI Compute management. | WP-ARCH-001 prerequisite; source §§1.2, 14.2–14.3. |
| MAP-WP-NET-CREATE-001-ARC-008 | Management recovery domain | Version/integrity/authorization checks and reconciliation after owner-device loss. | WP-NET-CREATE-006 / children 015–016; OUT-001 §10. |

### Logical control and data flows

1. Owner principal → management: authorized intent and attributable operation; credential mechanism undefined.
2. Management ↔ prerequisite domains: owner authority, model provenance/licence, partition contract and capability evidence.
3. Management → initialization: unique Network ID decision, exact Model Revision, coherent Partition Map reference and initial state.
4. Management → node admission: distinct first-node identity, authorization and capability-backed stage assignment.
5. Compute data path: task input → stage 1 → ordered intermediate hand-offs → following stages → result; Pipeline Parallelism, not evidence of Tensor Parallelism.
6. Recovery: authorized owner/recovery actor → integrity/version checks → state reconciliation → controlled reactivation.
7. Blockchain: independent actors/credentials; no API, ledger event or wallet call is defined by this parent.

### Current versus target deployment

Observed at the pinned 173-entry tree: no .NET solution/project/source, executable, package or Product Source Root. `windows-product-build.json` blob `87221704b3b865f77b25216f96629e430d3a3801` is `pending_decision`; WP-ARCH-020 has no owner approval and technology/Product Target/Source Roots/Build/Publish/Smoke Test commands are unset. Target describes logical planes only. Windows UI/runtime, inference runtime, process split, DB, transport/API, discovery, message broker, blockchain deployment and key provider are not selected. Deployment disposition: `inspected_no_change`.
