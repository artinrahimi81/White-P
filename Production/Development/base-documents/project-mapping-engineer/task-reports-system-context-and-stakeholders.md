# System Context and Stakeholders — WP-ARCH-001

**Record state:** First independently reviewable slice of the WP-ARCH-001 architecture baseline. This is a source-traceable target-architecture map, not an owner-approved technology decision and not evidence that planned components have been implemented.

**Repository baseline:** artinrahimi81/White-P, main, commit 17da7e9bdbd33f7db1b7f249bcbed7056690ec33 (v 0.1.20).

**Authoritative source:** Production/task-decomposition/main-document.md, §§1, 2, 14, 17, 29 and 32. The source remains read-only.

## 1. System of interest

WHITE-P is specified as a Windows-first desktop application for using AI models locally and coordinating AI computation across multiple computers. Its wider ecosystem includes service/task workflows, identity and network management, verification, rewards, a separate blockchain network and a wallet. The initial user interface language is English.

The architecture preserves three distinct responsibility domains:

1. **AI Compute Network** — executes model workloads, assigns model stages to compute nodes, schedules work, discovers nodes, transfers intermediate results and handles compute-node failures.
2. **Management and ownership layer** — handles identity, membership/configuration, coordination metadata, task/prompt definitions, records and reward-related coordination. Its physical deployment topology is not established by this document.
3. **Blockchain Network** — maintains its own peer-to-peer ledger, transactions, consensus, validators, native-coin accounting, wallet-facing operations and governance.

These domains may exchange authenticated events or settlement references under later-defined contracts; they are not one infrastructure and do not share one responsibility model.

## 2. External actors and stakeholders

| Actor / stakeholder | Source-defined responsibility | Boundary / current status |
|---|---|---|
| End user / desktop operator | Installs and operates the Windows application; runs local work or joins a network | Human principal; product UI/runtime is not present in the inspected repository snapshot |
| Model user / task requester | Selects a permitted model or defines/requests an AI service or task | Owns task intent and inputs; authorization, billing and privacy details require dedicated contracts |
| Compute provider / node operator | Offers computer resources and operates compute nodes | Provides compute capacity; this role alone does not grant blockchain validator authority |
| Compute node | Executes an assigned model stage and exchanges intermediate output | AI execution role; distinct from blockchain full node, validator and task verifier |
| Network owner / coordinator | Manages network configuration and coordination responsibilities | Logical management role; authority delegation and high-availability topology remain open |
| Model publisher / source registry | Supplies model artifacts, versions, metadata and licence terms | External provenance/licensing boundary; review is version-specific |
| Blockchain full-node operator | Receives and validates blocks/transactions and maintains ledger state | Ledger participation does not imply consensus-validator selection |
| Blockchain validator | Participates in the separately selected blockchain consensus process | Identity, eligibility, stake and protocol duties must be distinct from compute participation |
| AI Task Verification Node | Reviews order/delivery/reputation/reward evidence and signs a verification result | Business/task verification is distinct from model execution and blockchain consensus |
| Customer / service provider | Participates in service, order, delivery, feedback and settlement workflows | Commercial workflow roles; permissions and dispute rules need dedicated contracts |
| External network / infrastructure operator | Provides operating-system, network transport and connectivity outside WHITE-P | Availability, latency and failure behavior are external dependencies |
| Private object-storage operator, where used | Stores delivered files or private artifacts under a separate control boundary | Storage topology, key management, retention and access policy are unresolved |

A single physical computer may host multiple roles, but the roles remain logically separate. Identity, credentials, permissions, eligibility, stake/collateral, reward and penalty treatment must not be merged merely because the same machine hosts them.

## 3. Logical context and trust boundaries

### 3.1 Windows desktop client

The client is the user's primary Windows-first interaction point. It is intended to expose local AI use, network creation/joining, task/service workflows and blockchain/wallet views. The UI framework, runtime stack, packaging target and installer are not selected here.

### 3.2 Local AI execution

In local mode, a model is obtained from an allowed source, its version and integrity are checked, applicable licence conditions are evaluated, and inference is performed on the user's own machine. Model sourcing, runtime compatibility, hardware admission and licence enforcement require dedicated contracts and tasks.

### 3.3 Distributed AI computation

The source specifies **Pipeline Parallelism**: a model is split into sequential stages/blocks, each assigned stage runs on a different node, and intermediate outputs move to the next stage. This is not Tensor Parallelism, which divides computation within a layer. Stage placement, model partition format, intermediate-data protection, scheduling, retry and node-failure recovery remain explicit architecture/implementation concerns.

### 3.4 Management and ownership

Management responsibilities include identity and membership, node configuration, network coordination metadata, task/prompt definitions, records and reward-related coordination. They are logically distinct from model inference and blockchain consensus. Source §29 identifies the availability/recovery implications of a single-owner control point; final topology and delegation remain open.

### 3.5 Blockchain and settlement

The blockchain subsystem owns ledger state, transaction validation, consensus and validator operation. A task-verification result or settlement record may be an input to a blockchain-facing transaction, but it is not itself blockchain consensus. The source's order/settlement workflow and native-coin accounting must not be represented as implemented until relevant contracts and runtime evidence exist.

### 3.6 External model and file boundaries

Model repositories and publishers are external trust boundaries. Model weights, code, terms and redistribution/commercial-use rights need version-specific review. Private files and intermediate model activations/results require separate confidentiality, access, integrity, retention and recovery decisions; public ledger data must not be assumed to contain private payloads.

## 4. Non-negotiable architecture distinctions

- Local inference and distributed inference are separate operating modes of the AI workload path.
- Distributed model execution uses Pipeline Parallelism; it must not be described or implemented as Tensor Parallelism.
- AI Compute Network, management/ownership responsibilities and Blockchain Network have separate responsibilities and contracts.
- Compute Node, Blockchain Full Node, Blockchain Validator and AI Task Verification Node are separate logical roles.
- Model-output verification, order/delivery/reputation verification and blockchain consensus are distinct operations.
- Model availability, integrity and licence eligibility are separate checks.
- A proposed component or flow is target architecture until real source code, tests and runtime evidence demonstrate implementation.
- No UI framework, model runtime, consensus algorithm, custody scheme, economic rule, privacy policy or legal conclusion is approved by this context map.

## 5. Current repository state versus target state

| Area | Observed at the captured main commit | Target described by the source |
|---|---|---|
| Product source / executable | The tracked tree contains process documentation, Python validation tools/tests, workflow definitions and a Windows build manifest; no desktop application source project or executable target was found | A real Windows application with a buildable source target and operational capabilities |
| Windows technology | windows-product-build.json is pending_decision; approval is false; technology, product target, source roots and build/test/publish/smoke commands are null | A technology and target selected only through WP-ARCH-020 and explicit owner approval |
| Local model runtime | No product runtime or local inference implementation is evidenced in this snapshot | Versioned model acquisition, integrity/licence checks, compatibility and local inference |
| Distributed compute | No operational compute-node or pipeline runtime is evidenced in this snapshot | Multi-node Pipeline Parallelism with scheduling, transfer and recovery |
| Blockchain / wallet | No product chain or wallet implementation is evidenced in this snapshot | Separate blockchain infrastructure, transaction/consensus, wallet and settlement workflows |
| UI / workflows | No application pages, navigation shell or executable UI are present in the inspected tree | Integrated English Windows UI and source-defined user journeys |

The statements above describe the inspected tracked repository snapshot. They do not make claims about untracked files or machines outside that snapshot.

## 6. Source-to-architecture traceability

| Source | Requirement represented here | Follow-on architecture / execution areas |
|---|---|---|
| §1 | Product purpose, local/distributed operation and Pipeline Parallelism | WP-ARCH-001 and compute architecture children |
| §2 | Windows-first scope, English UI, model sourcing and licence constraints | WP-ARCH-001, WP-ARCH-020 and model catalogue/runtime work |
| §14 | Separate AI Compute Network and Blockchain Network; component responsibilities | WP-ARCH-001 and architecture domain children |
| §17 | Distinct full-node, validator and AI task-verifier roles | WP-ARCH-001 and blockchain/verification/security children |
| §29 | Latency, heterogeneous hardware, node failures, control-plane risks, private storage and benchmarking | Quality/failure contracts and relevant compute, operations and security tasks |
| §32 | Wider ecosystem, service/order flows, rewards and auditable settlement record | Architecture, marketplace, blockchain, reputation and settlement children |

The catalog identifies WP-ARCH-002 through WP-ARCH-006 as the next architecture work packages. Their detailed deliverables remain separately owned; this context partition does not take over their implementation or detailed subsystem design.

## 7. Open boundaries carried forward

- Windows UI framework, language/toolchain, product target, packaging and build commands (WP-ARCH-020; owner approval required).
- Model runtime, supported model formats, version/provenance policy, redistribution permissions and hardware compatibility thresholds.
- Pipeline partition representation, node discovery/coordination topology, scheduling policy, intermediate-data protection and recovery semantics.
- Network identity, authority delegation, control-plane availability and owner recovery.
- Blockchain protocol, consensus/finality, validator selection, native-coin issuance, staking, fees, governance and custody.
- AI task verification committee design, Sybil/collusion controls, evidence format and dispute handling.
- Payment/escrow/refund rules, reputation precision, settlement and external FX dependencies.
- Storage provider/topology, encryption/key ownership, retention, privacy and jurisdictional/legal obligations.

Each item remains open until its designated task produces evidence and any required owner decision is recorded. No open decision is converted into an approval by appearing in this architecture map.

## 8. Acceptance boundary for this partition

This first slice is acceptable as a system-context and stakeholder map when its source traceability, current-versus-target distinction, infrastructure boundaries, role separation and unresolved-decision treatment are preserved. It does not complete WP-ARCH-001 by itself. Component ownership, domain/data contracts, interfaces, state/workflow maps, quality/failure analysis and the consolidated open-decision register remain outstanding.

**Evidence paths:** Production/task-decomposition/main-document.md; Production/Development/task-catalog.md; Production/Development/dependency-graph.json; Production/Development/windows-product-build.json.

## Final activation reconciliation — MAP-WP-ARCH-001-001 — 2026-12-07

The status statements above retain their original dated context. The consolidated Project Mapping activation now closes the earlier pending-partition references: all twelve canonical partitions are present with substantive, evidence-backed content; OUT-001 through OUT-008 remain verified; ACC-001 through ACC-007 are accepted in the final Task Status record. The root append-only index contains the MAP-WP-ARCH-001-001 record and the Senior Engineer coordinator hand-back is recorded in the Senior Engineer Work Log. The original Project Mapping activation was resumed and completed with `normal_activation_count = 1`; no additional specialist activation was created.

This acceptance is limited to the WP-ARCH-001 architecture-baseline and traceability scope. It does not approve any open product/technology decisions or claim a Windows application, executable, local model runtime, distributed network, blockchain service, wallet or production deployment exists. The Windows build manifest remains pending owner decision, and all downstream implementation/build/runtime tasks retain their own acceptance obligations.

## WP-AI-TASK-001 — Defined Task system context — MAP-WP-AI-TASK-001-001

**Pinned baseline:** `main` 47a2f04503319f0646c34b0350cab2a097d07a0c; source blob `5253d29bd2f70043719777d6335200b498c81ffb`; Catalog blob `34a8805d87fc47ec4d872f7002f62a33f236413c`; WBS blob `db292a2cd63094fe0fe7fdacb3ae576696729235`. All items below are source-defined or target-specified domain roles, not observed deployed components.

| Actor / boundary | Responsibility and consumer | Current evidence |
|---|---|---|
| Provider / task author | Owns a reusable Defined Task and authors parameters, Main Prompt and General Information. | Source §6; no provider authoring UI/API verified here. |
| Customer | Discovers a published service, reviews General Information, supplies values and places an order. | Source flow; no running Explore/order workflow verified. |
| WHITE-P Windows app | Intended product boundary containing AI Workspace/Defined Tasks authoring and Explore discovery. | Product target remains unconfigured; no executable verified. |
| Defined Task domain | Connects provider ownership, identity, revision, parameters, prompt and general metadata to an accepted order snapshot. | OUT-001 domain baseline; no DB/entity code verified. |
| Local model/runtime | Eventual consumer of validated task and customer input context. | Target consumer; invocation API/runtime not defined here. |
| AI-compute participants | May process assigned intermediate model data during distributed execution. | Source §28.2 says transport encryption alone does not hide intermediates from processing nodes. |
| Blockchain / validators | Separate financial/consensus infrastructure; not interchangeable with AI-compute nodes. | Existing project boundary; no validator permission/integration created by this Task. |

### Context flows

1. Provider authors a draft → parameter/prompt validation → publication creates an immutable revision.
2. Customer discovers an offering → reviews General Information → supplies required/optional values → order binds to the exact accepted revision.
3. Eventual execution uses trusted task instructions separately from untrusted customer values.
4. If distributed AI compute is used, assigned intermediate data enters the participating-node trust boundary; minimization and disclosure apply.

Provider-owned content cannot override platform/system policy. Customer values remain data after substitution. A compute participant does not acquire access to other orders or validator authority.

### Current versus target

- **Current observed:** OUT-001, QA boundary matrix, OUT-002 Safety review, Task Status/WBS and role records exist.
- **Not observed:** product source component, executable UI, provider authoring screen, order runtime, model runner, database, API or node data path.
- **Target specified:** versioned provider-owned Defined Task; accepted order references exact immutable version; customer values remain untrusted; distributed processing exposure is minimized and disclosed.
- **Not inferred:** deployment topology, API, database, consent mechanism, key management, node attestation, cryptography or Windows runtime technology.

### Stable context elements

- `MAP-DT-CTX-001` — actors, system context and AI-compute/blockchain boundary.
- `MAP-DT-CTX-002` — provider→draft→validation→publication→customer order→execution consumer flow.
- `MAP-DT-CTX-003` — current observed versus target-specified state.

**Evidence:** `Production/task-decomposition/main-document.md` §§6.1–6.3, §7 and §28.2; OUT-001/OUT-002; WBS WP-AI-TASK-002..005.

## WP-IDENTITY-001 — Identity principal, network ownership and node-role context — MAP-WP-IDENTITY-001-001 — 2026-12-09

**Pinned mapping baseline:** `artinrahimi81/White-P`, `main`, commit `1c9a173640e60bdd978c71ec5ae359459e146a3f`.  
**Authoritative source:** `Production/task-decomposition/main-document.md`, blob `5253d29bd2f70043719777d6335200b498c81ffb`, §§9.3, 10, 14.1–14.3, 15.2–15.3, 17.1–17.3, 18.1–18.5, 19.1–19.3 and 28.1–28.5.  
**Task output:** OUT-001 in `Production/Development/base-documents/safety-engineer/task-reports.md`, checkpoints 1 and 2. This is a conceptual source-to-domain context map, not an implemented identity service.

### Identity actors and system context

| Context element | Logical identity / responsibility | Relationship and relying boundary | Current status |
|---|---|---|---|
| Human/account principal | Person or organizational principal using or administering WHITE-P. | May receive domain roles; principal identity is not the same as a device or node identity. Exact account/org schema and provider are open. | Target/domain concept only; no account or identity-provider implementation found. |
| Network Owner | Principal assigned the source-defined network ownership/management responsibility. | Owns network configuration and management records; does not automatically own every participant's device or private role credentials. | Domain requirement; no management runtime found. |
| Network | Network ID/identity and configuration boundary. | Contains admitted node membership and management metadata; owner association and node membership are separate relationships. | Source-defined concept; no network registry runtime found. |
| Device / host | Physical computer hosting application or one or more node processes. | May host multiple logical roles, but device possession or ID is not proof of human identity, network ownership or role authorization. | Conceptual boundary; hardware attestation/provider not selected. |
| Node instance | Technically distinguishable participant admitted to a network. | Has its own node identity and membership evidence; may expose one or more separate role assignments. | Domain requirement; no node identity registry/runtime found. |
| AI Compute Node | Executes an assigned model stage and transfers permitted intermediate output in the AI Compute Network. | Does not acquire ledger consensus, wallet-spend or task-verification authority from compute participation. | Target role; no compute node runtime found. |
| Blockchain Full Node | Participates in ledger synchronization and protocol-defined transaction/block validation. | Full-node operation does not imply validator consensus signing. | Target role; no full-node service found. |
| Blockchain Validator | Performs the separately governed blockchain consensus role under validator eligibility/lifecycle. | Has its own role identity, eligibility/stake/accounting and consensus purpose. | Target role; no validator service or approved protocol implementation found. |
| AI Task Verification Node | Reviews source-defined order/delivery/reputation/reward evidence and signs a verification result. | Business/task verification is distinct from model execution and blockchain consensus. | Target role; no verifier service/committee selector found. |
| Wallet / treasury authority | Financial signing and separately governed treasury authority. | Wallet address is not a universal human, owner, device or node identity; wallet/treasury key purpose is distinct from other roles. | Target domain boundary; no wallet/key custody runtime found. |
| Display alias | Human-readable label for a network/node participant. | Presentation only; never authentication, authorization, ownership proof or unique credential. | Source-aligned constraint; no alias service behavior verified. |

### Context flows and trust boundaries

1. A principal creates or manages a network under a Network Owner assignment; the network retains a distinct Network ID and management record.
2. A participant identifies the target network, supplies the source-required admission request/evidence, completes resource/hardware review, receives owner approval and has a node registered. A display alias cannot replace any admission proof.
3. A device/host may run more than one node role, but each role remains independently attributable, eligible and authorized.
4. Compute execution, blockchain ledger/consensus, and order/task verification are separate responsibility domains. A signed task-verification result may be consumed by settlement workflow; it is not itself a consensus decision.
5. Wallet/treasury operations rely on their own financial authority boundary; they do not inherit authority from the Network Owner or node roles.

### Current versus target state

- **Current observed:** repository contains process/domain documents, Python validation tools/tests, GitHub workflow definitions and a Windows build manifest. The exact recursive tree at `1c9a173640e60bdd978c71ec5ae359459e146a3f` has 288 entries and is not truncated; no application product source, account/identity runtime, node registry, auth service, blockchain node, validator or task-verifier executable was found.
- **Target specified:** distinct principal, owner, network, device, node and role identities; evidence-backed owner/network/node linkage; purpose-separated authority and lifecycle requirements.
- **Not selected:** identity provider, principal/account schema, node ID format/issuer, ownership proof/attestation, cryptographic profile, credential custody, deployment topology, revocation protocol or legal/privacy policy.
- **Confidence:** high for source-defined role separation and alias restriction; conceptual entity realization/cardinality is not a deployed schema and remains subject to identity child-task contracts.

**Cross-partition trace:** detailed components/owners are in `task-reports-components-and-ownership.md`; conceptual entities in `task-reports-domain-model-data-and-persistence.md`; logical producer/consumer boundaries in `task-reports-interfaces-contracts-and-dependencies.md`; lifecycle in `task-reports-workflows-and-state-machines.md`; security boundaries in `task-reports-security-trust-boundaries-and-privacy.md`.


## WP-NET-CREATE-001 — Distributed compute-network creation and ownership — MAP-WP-NET-CREATE-001-001 — 2026-12-09

**Evidence baseline:** main `ad76c46b95e3d815d431be894f8bf17525e0dece`; OUT-001 `Production/Development/Tasks/WP-NET-CREATE-001/network-creation-domain-baseline.md`; source `Production/task-decomposition/main-document.md` §§1.1–1.2, 9.1–9.4, 14.1–14.3, 28.1–28.5 and 29. This is a logical system-context map, not an implemented service or deployment.

### Stakeholders and actors

| Map ID | Actor | Responsibility / boundary | Evidence and state |
|---|---|---|---|
| MAP-WP-NET-CREATE-001-ACT-001 | Network Owner principal | Authorizes creation and owner-controlled management; distinct from device, node, alias and wallet. | Source §9.3; OUT-001 §§4–5, 7. Domain-defined; identity runtime not observed. |
| MAP-WP-NET-CREATE-001-ACT-002 | Owner device / host | Setup host and possible first-node candidate subject to resource/runtime evidence. | Source §§9.2–9.4; OUT-001 §§4, 6, 9. Not proof of owner authority. |
| MAP-WP-NET-CREATE-001-ACT-003 | First Compute Node candidate | Requests distinct node identity, admission and explicit stage assignment; no inherited owner privileges. | Source §9.4; OUT-001 §§4, 9, 11. |
| MAP-WP-NET-CREATE-001-ACT-004 | Additional Compute Node / volunteer host | Receives only the stage/task context required for its admitted role. | Source §§1.1, 14.1; OUT-001 §§6, 11. |
| MAP-WP-NET-CREATE-001-ACT-005 | Model Catalogue / provenance domain | Supplies model identity, exact revision, publisher/provenance and licence eligibility evidence. | Source §9.1; prerequisite WP-MODEL-001; OUT-001 §§5–7. |
| MAP-WP-NET-CREATE-001-ACT-006 | Partition Manager | Defines ordered revision-bound stage map and logical inter-stage I/O boundaries. | Source §§1.1, 9.1; WP-NET-CREATE-002 / children 007–008. |
| MAP-WP-NET-CREATE-001-ACT-007 | Hardware / feasibility evidence producer | Supplies timestamped measured, estimated, user-declared or unavailable capacity and compatibility observations. | Source §9.2; WP-NET-CREATE-003 / children 009–010. |
| MAP-WP-NET-CREATE-001-ACT-008 | Network Management control plane | Owns network identity/configuration, owner-authorized admission/assignment, management records and recovery orchestration. | OUT-001 §§5, 7, 10. Domain responsibility; no executable service observed. |
| MAP-WP-NET-CREATE-001-ACT-009 | Blockchain Network actors | Full Node, Validator, wallet and treasury remain separate authority domains. | Source §§1.2, 14.2–14.3, 28; OUT-001 §§11, 17. |
| MAP-WP-NET-CREATE-001-ACT-010 | Safety / privacy / operations stakeholders | Need explicit owner authority, least privilege, secret classification, recovery and distributed-data exposure boundaries. | Source §§28–29; Safety §17 and QA-T06/T07. |

### Context flows and trust boundaries

1. Owner intent → Network Management preflight: an authorized principal and attributable operation context are required before advertising an active network.
2. Model Catalogue → Management: exact model revision, provenance and licence evidence; a display name or mutable “latest” label is insufficient.
3. Partition Manager → Management: one coherent, ordered and revision-bound stage graph; detailed schema is owned by WP-NET-CREATE-002.
4. Hardware/feasibility → stage assignment: stage-specific capability evidence; unknown/unavailable is not a pass. The source's 20% headroom is a requirement to evaluate, not an approved fixed value.
5. Management → first-node admission: the owner's device is assessed separately from owner authority; explicit distinct node identity and admission precede activation.
6. Management ↔ Recovery: backup and restore are authorized, version-aware and auditable; possession of backup is not ownership.
7. Compute data plane ↔ admitted nodes: each node receives the model input/intermediate stage data it processes. A receiving node may see plaintext intermediate data; transport encryption does not conceal it from that node.
8. AI Compute Network ↔ Blockchain Network: separate roles and credentials; no API, shared consensus path or automatic authority grant is defined here.

### Current versus target state

- **Current observed:** pinned tree `c6cd85b075f335efa079c5a5c5c1ae45fad61d4f` at the reviewed 173-entry snapshot contains domain/process records, tools/tests, workflows and the Windows manifest. No `.sln`, `.csproj`, `.xaml`, `.cs`, `.exe`, `.dll`, MSIX/AppX or Product Source Root was found. Manifest blob `87221704b3b865f77b25216f96629e430d3a3801` remains `pending_decision`.
- **Target specified:** a separately authorized Network Owner manages an AI Compute Network; nodes execute a revision-bound Pipeline Parallelism stage graph; node identity/admission and capability evidence remain distinct; Blockchain duties remain separate; recovery does not depend on the original owner device.
- **Unselected:** identity provider/proof, node ID issuer/format, API/protocol, process/deployment topology, model runtime, storage, cryptographic profile, backup provider, custody and legal policy.
- **Confidence:** high for source-defined boundaries and OUT-001 domain rules; no actor/service/runtime above is claimed to exist as running product code.

**Cross-partition trace:** components/ownership, domain model, interfaces/contracts, workflows/state machines and security/privacy are recorded in the corresponding canonical mapping partitions.
