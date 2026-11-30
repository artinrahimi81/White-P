# WHITE-P — Product Architecture Baseline

| Field | Value |
|---|---|
| Document ID | WP-ARCH-001 / OUT-001 |
| Document title | Product architecture boundaries and shared contracts |
| Document revision | 0.1.0 — working baseline |
| Date | 2026-11-30 |
| Document state | Candidate architecture baseline; Senior Engineer review and owner decisions remain pending |
| Product platform | Windows-first desktop application; English UI |
| Authoring owner | Project Mapping Engineer, Team 01 |
| Canonical path | Production/Development/architecture/product-architecture-baseline.md |
| Authoritative product source | Production/task-decomposition/main-document.md, source version 1.0 |
| Immutable Task snapshot | 01df7fc76be4bb6801b38649033830ee6a94ce48 |
| Task snapshot Tree | 09c8d9daf35a1f2df6254a2dc500ae5d77265641 |
| Catalog revision | 44d2ae5fa81ab3bb48dae2a6ff30a45bd3f4751d |
| Graph revision | fb76699684908c8a6774186a709515509c46eee6 |
| Registry revision | b76469410497f2204928656c671cfedeedf1a05c |
| Work Breakdown revision | a19bb904b0d75958d592d4b289eabe9cbbd1cab2 |
| Current-main inspection | e0e3cbed1a713b0e9696aa586fd0d5e21d103cca; Tree 3152d180c8de4e41839c7adfc10d81c1da9682ae |

> **Status and evidence boundary.** This is a source-traceable architecture description and planning baseline, not an implementation, deployed topology, approved API specification, security certification, or proof of product behavior. The repository revision inspected for this Task contains the development process, task records, role prompts, planning material, Graph Guard and its tests; it does not contain an observed Windows application, product runtime, model execution engine, product API, database schema, blockchain node or private-delivery service. A component described below is therefore classified by evidence state and must not be read as an implemented component.

---

## 1. Executive architecture statement

WHITE-P is specified as a Windows-first desktop product that allows a user to run eligible AI models locally or participate in a multi-computer AI-computation network. The product also describes a separate blockchain network and native asset for ledger, transaction, validator, wallet, reward and governance functions. The AI-computation network and blockchain network are related at selected business boundaries, but they are not one network and their roles or authorities must not be merged.

The architecture baseline preserves six system-level rules:

1. **Local and distributed inference are distinct operating modes.** A user must not be forced into blockchain participation merely to run a model locally.
2. **Pipeline Parallelism is the specified distributed baseline.** Consecutive model layers or blocks are assigned to ordered stages, and stage outputs flow to the next stage. Tensor Parallelism is a different technique and is not a synonym, hidden fallback or assumed implementation.
3. **The AI-computation and blockchain infrastructures are distinct.** Their identities, protocols, state, trust boundaries, failure modes and operational ownership remain separate even when one physical computer hosts multiple node roles.
4. **Node roles are distinct.** Compute Node, Blockchain Full Node, Blockchain Validator and AI Task Verification Node have different purposes and authority. Shared hardware does not merge their identities, keys, eligibility, rewards or penalties.
5. **Application UI is a consumer of real domain capabilities.** Team 01 defines application-level boundaries and experience, but cannot invent another team's APIs, persistence schemas, runtime behavior, chain rules or payment semantics.
6. **Unknown decisions remain unknown.** No technology stack, API, event schema, consensus mechanism, key algorithm, custody model, storage provider, economic parameter, quality threshold or legal conclusion is approved by being mentioned in this document.

The intended product boundary includes the desktop application, local model/runtime capability, distributed AI-compute participation, service/task discovery, order and delivery workflows, wallet and blockchain-facing experiences, plus the supporting remote or peer capabilities described by the source. The actual deployment topology and internal service decomposition are not yet established by implementation evidence.

### 1.1 Architecture outcomes of this revision

| Area | Result in this document | Evidence state |
|---|---|---|
| System context and major actors | Mapped | source_defined |
| Application shell and major destinations | Mapped from the source and approved Design/UX baselines | approved_planned |
| AI-compute / blockchain boundary | Explicitly separated | source_defined |
| Compute and validator role boundaries | Explicitly separated | source_defined |
| Local / distributed execution and Pipeline Parallelism | Mapped without selecting a runtime | source_defined |
| Major domain components and expected team ownership | Mapped at domain level | source_defined / approved_planned |
| Cross-domain contract details | Boundary candidates identified; real contract artifacts are absent | unknown / issue_found |
| Data entities and privacy zones | Conceptual model only; no database or wire schemas are asserted | source_defined / unknown |
| Quality attributes and failure concerns | Mapped without unsupported numeric targets | source_defined |
| Security and privacy risks | Mapped as potential architecture risks, not observed vulnerabilities | source_defined / proposed_unapproved |
| Owner decisions | Preserved as an explicit decision docket | unknown |
| Product implementation and runtime verification | Not present in the inspected repository state | unknown / not implemented in observed tree |

### 1.2 What this baseline does not approve

This document does not approve a programming language, UI framework, model runtime, inference engine, database, message broker, P2P protocol, RPC transport, blockchain framework, consensus algorithm, signature scheme, cryptographic primitive, key store, cloud provider, object-storage vendor, identity provider, telemetry stack, deployment unit, container boundary, numeric SLA, tokenomics parameter or legal/regulatory position.

---

## 2. Scope, evidence rules and architecture vocabulary

### 2.1 Scope

This baseline covers:

- product boundary, actors and stakeholder concerns;
- the Windows desktop application shell and major application areas;
- conceptual component decomposition and domain ownership;
- local inference, distributed Pipeline Parallelism and network participation boundaries;
- marketplace/order/delivery and blockchain/wallet integration seams;
- domain information classes, trust boundaries and data-flow constraints;
- quality attributes, failure concerns, operational dependencies and open decisions;
- traceability from source requirements to WP-ARCH child work packages.

It does not implement features, define final provider/consumer schemas, make decisions owned by Teams 02–04, or replace the detailed specifications assigned to WP-ARCH-002 through WP-ARCH-006 and their children.

### 2.2 Evidence states

Every material architecture statement must be interpreted using one of these states:

| State | Meaning |
|---|---|
| verified_implemented | Directly inspected in the identified repository revision and supported by appropriate behavior/test evidence |
| source_defined | Explicitly described in the authoritative product specification; implementation is not implied |
| approved_planned | A target or design constraint recorded in an owner-directed baseline, but not implemented |
| proposed_unapproved | A possible control, option or design idea that has not been approved |
| inferred_unverified | A reasoned hypothesis that still needs confirmation |
| unknown | Available evidence is insufficient to determine the answer |
| conflict | Authoritative sources or observed behavior disagree and need reconciliation |

For the inspected repository revision, this baseline does not identify any product feature as verified_implemented. Source-defined requirements are not upgraded to implementation facts merely because they appear in diagrams, tables, Work Logs or task records.

### 2.3 Source precedence

For product intent, Production/task-decomposition/main-document.md version 1.0 is the read-only source. The canonical Task Catalog defines WP-ARCH-001 scope, deliverable and acceptance. The Graph is the sole source of Task IDs, direct prerequisites and graph status. The Team Registry establishes team ownership. The Work Breakdown refines the domain packages. The five role-level overall-vision documents provide approved cross-cutting UI, UX, safety, structure and mapping constraints.

Where these sources do not define a concrete answer, the document records an unknown or an owner decision. It does not silently select a design.

### 2.4 Stable map identifiers

Identifiers beginning with MAP-WP-ARCH-001 are documentation identifiers used only to keep references stable inside this architecture baseline and any later project-map partitions. They are not Task IDs, API names, event names, Contract IDs, database identifiers, protocol identifiers or authorization tokens.

---

## 3. Product context and stakeholder concerns

### 3.1 Product purpose

The source describes an open-source, Windows-first desktop application whose users can obtain and run appropriately licensed model versions locally or use participating computers for distributed AI computation. The long-term direction is collaborative compute using heterogeneous personal computers, not a proven claim of data-center-equivalent performance or guaranteed throughput.

The product also describes a blockchain network and native coin for ledger, transaction, validator, wallet, reward, settlement and governance concerns. The presence of a blockchain does not make it the model execution engine, and local inference does not require joining a blockchain network.

### 3.2 Stakeholder and actor catalogue

| Map ID | Actor / stakeholder | Goals and responsibilities from the source | Authority boundary | Evidence state |
|---|---|---|---|---|
| MAP-WP-ARCH-001-ACT-001 | Application user | Use the Windows application, select local or distributed AI use, configure or join services/networks and access relevant product areas | User actions are subject to account, network, order and wallet permissions; detailed personas and validated needs are absent | source_defined |
| MAP-WP-ARCH-001-ACT-002 | Customer | Discover a service, submit an order and inputs, receive a private result/delivery, provide feedback and use wallet/payment functions | Customer input is data, not privileged provider instructions; a Not Satisfied response is not proof of provider misconduct | source_defined |
| MAP-WP-ARCH-001-ACT-003 | Service provider | Define a service/task, permitted parameters and provider-side prompt or processing instructions; handle incoming orders and delivery | Provider-defined instructions must remain separate from untrusted customer values | source_defined |
| MAP-WP-ARCH-001-ACT-004 | Network Owner | Create and manage an AI compute network, its configuration, partition mapping, tasks and member admission | Owner-management authority is not the same as compute-member permission or blockchain-validator authority | source_defined |
| MAP-WP-ARCH-001-ACT-005 | Network Member / Compute Node | Contribute compute resources and execute an assigned model stage | A node can see the data required by its stage; network membership does not grant wallet, owner or validator privileges | source_defined |
| MAP-WP-ARCH-001-ACT-006 | Blockchain Full Node | Receive blocks/transactions, verify them under protocol rules and maintain ledger state | Full-node operation does not automatically confer validator or AI-task-verifier status | source_defined |
| MAP-WP-ARCH-001-ACT-007 | Blockchain Validator | Participate in the selected blockchain consensus mechanism and associated validator duties | Exact consensus, key, eligibility, stake and penalty rules remain unresolved | source_defined / unknown |
| MAP-WP-ARCH-001-ACT-008 | AI Task Verification Node | Review order/payment/delivery/feedback/Reputation/settlement evidence and sign a verification result | This role is not a model-output correctness oracle and is not automatically a blockchain consensus validator | source_defined |
| MAP-WP-ARCH-001-ACT-009 | Verification committee member | Participate in one of the source-defined independent review committees | Committee independence concerns real ownership and eligibility, not merely different aliases; selection rules remain unresolved | source_defined / unknown |
| MAP-WP-ARCH-001-ACT-010 | Model publisher or repository | Supply model weights, metadata and version/licence information | Each exact model/version and intended use require licence and provenance review | source_defined |
| MAP-WP-ARCH-001-ACT-011 | External payment, storage or infrastructure provider | Could support a payment, private-delivery or infrastructure boundary if later selected | No actual vendor, contract or deployed provider is identified in this Task | unknown |
| MAP-WP-ARCH-001-ACT-012 | Project owner / governance authority | Approve unresolved product, policy, economic and risk decisions | Authority for specific operational emergency powers, legal decisions and residual risk must be explicitly assigned | inferred_unverified / unknown |

No formal persona research, validated user-needs set or measurable persona-specific success criteria were found in the authoritative source or Task evidence. This gap is recorded as IA-03 issue_found; personas are not fabricated here.

### 3.3 Stakeholder concerns and corresponding views

| Concern | Relevant architecture view |
|---|---|
| Understand the product boundary and participating actors | System context and actor catalogue |
| Know what runs locally and what is sent to another computer | Operating-mode and distributed-data-flow views |
| Prevent compute membership from granting unrelated authority | Identity, node-role and trust-boundary view |
| Discover which application page owns a user journey | Application information architecture |
| Understand which domain owns a capability or interface | Component ownership and cross-domain boundary register |
| Know what a changed requirement or component affects | Source-to-Task traceability and change-impact view |
| Distinguish pending activity from final financial/verification state | Workflow and state views |
| Avoid exposing prompts, intermediate data, private files or keys | Security, privacy and data-boundary view |
| Evaluate performance and recovery realistically | Quality-attribute and failure view |
| Identify decisions requiring explicit approval | Decision and risk docket |

---

## 4. System context and boundaries

### 4.1 Context view

The following is a logical context diagram derived from the source. It is not a deployment diagram, network topology, or proof that the external services currently exist.

```mermaid
flowchart TB
    User[Users: Customer / Provider / Network Owner]
    Desktop[WHITE-P Windows Desktop Application]
    Models[Model sources and local model files]
    Compute[AI Compute Network]
    Chain[Separate Blockchain Network]
    Storage[Private delivery and application storage boundary]
    Payment[External payment evidence / payment rails if approved]

    User --> Desktop
    Models --> Desktop
    Desktop <--> Compute
    Desktop <--> Chain
    Desktop <--> Storage
    Desktop <--> Payment
    Compute <--> Chain
```

The Compute-to-Blockchain relationship in the diagram means that selected application workflows may depend on ledger, wallet, reward or verification capabilities. It does not mean the two networks share a consensus mechanism, node identity, protocol or runtime.

### 4.2 System boundary catalogue

| Boundary ID | Boundary | Inside the logical product scope | Outside / external or unresolved | Evidence state |
|---|---|---|---|---|
| MAP-WP-ARCH-001-BND-001 | Desktop application | Windows application shell, navigation, workspace views and user-facing orchestration | Windows OS, drivers and system services | source_defined / approved_planned |
| MAP-WP-ARCH-001-BND-002 | Local AI execution | Local model selection and invocation experience; a local runtime is required by the target | Exact runtime, framework, model format and GPU integration | source_defined / unknown |
| MAP-WP-ARCH-001-BND-003 | Distributed AI compute | Network participation, node/stage responsibilities and pipeline execution concepts | Actual peer transport, scheduler implementation, node runtime and coordinator deployment | source_defined / unknown |
| MAP-WP-ARCH-001-BND-004 | Marketplace and platform workflows | Service discovery, task definitions, order/user-facing delivery and feedback journeys | Concrete identity, payment, order and storage services/contracts | source_defined / unknown |
| MAP-WP-ARCH-001-BND-005 | Blockchain | Ledger, transaction, consensus, native coin, wallet, validator and explorer concepts | Selected blockchain implementation, protocol, consensus and RPC | source_defined / unknown |
| MAP-WP-ARCH-001-BND-006 | Private data and delivery | Private order data, delivery manifests and access-controlled download experience | Actual private storage provider, ACL implementation, retention and deletion service | source_defined / unknown |
| MAP-WP-ARCH-001-BND-007 | Governance and legal operation | Owner decisions, protocol governance and approval gates | Jurisdiction-specific legal, custody, payment and data-protection conclusions | source_defined / unknown |

### 4.3 Two related but independent networks

**AI Compute Network.** The source names Compute Nodes, Model Runtime, Model Partition Manager, Task Scheduler, Node Discovery, Network Coordinator, Backup Node Manager and Task Verification System. These are source-defined responsibilities. The implementation may later divide them into processes, modules or services, but that physical separation is not established by this Task.

**Blockchain Network.** The source names Blockchain Core, P2P Network, Transaction System, Consensus Mechanism, Blockchain Validators, Native Coin, Wallet, Explorer, RPC/API and Network Governance. These responsibilities are separate from AI model execution.

The following distinctions are mandatory:

- Compute Node ≠ Blockchain Full Node.
- Blockchain Full Node ≠ Blockchain Validator.
- Blockchain Validator ≠ AI Task Verification Node.
- AI Task Verification ≠ model-output correctness verification.
- Compute-network membership ≠ blockchain-validator authorization.
- One physical computer may host multiple roles, but identities, keys, privileges, eligibility, stake and reward accounting remain separate.

### 4.4 System context exclusions

The source does not establish a single global database, a shared identity service, a single trust domain, an API gateway, a microservice deployment, a central cloud, a chosen P2P implementation or an always-online requirement for local inference. Those cannot be drawn as implemented system components.

---

## 5. Application architecture and information architecture

### 5.1 Shared application shell

All product destinations use one shared application shell. Page-specific modules supply their own content; they do not create competing sidebars or top bars.

| Component ID | Shared shell element | Source/design responsibility | Evidence state |
|---|---|---|---|
| MAP-WP-ARCH-001-CMP-APP-001 | Application Shell | Owns shared window frame, navigation region, top bar and main content region | approved_planned |
| MAP-WP-ARCH-001-CMP-APP-002 | Navigation Sidebar | Provides stable access to product destinations | approved_planned |
| MAP-WP-ARCH-001-CMP-APP-003 | Top Bar | Presents page title, breadcrumbs where useful, Internet Status, Blockchain Synchronization Status, Wallet Balance, Notifications and Account Menu | approved_planned |
| MAP-WP-ARCH-001-CMP-APP-004 | Network Selector | Appears when multiple networks are active; it must not be shown as meaningful when no selection context exists | approved_planned |
| MAP-WP-ARCH-001-CMP-005 | Main Content Area | Hosts the active page and its scoped controls, state and supporting detail | approved_planned |

The shell must distinguish Internet connectivity from blockchain synchronization and from AI-compute network status. A single generic “online” indicator must not hide these separate conditions.

### 5.2 Global information architecture

| Destination | Source-defined pages or capabilities | Primary source references | Evidence state |
|---|---|---|---|
| Dashboard | Overview, Account Overview, AI Overview, Orders Overview, Recent Activity, Quick Actions | §§3.5, 11 | source_defined |
| AI Workspace | Run Model Locally, Create a Network, Join an Existing Network, Defined Tasks, Completed Tasks History, Rewards | §§3.2–3.3, 5–11 | source_defined |
| Explore | Discover Services, Categories, Search and Filters, Service Detail and Continue/Input flow | §§3.2, 6, 12 | source_defined |
| Orders & Deliveries | My Orders, Incoming Orders, Deliveries, Disputes, order lifecycle and delivery history | §§3.2, 7, 12–13, 21–26 | source_defined |
| Blockchain & Wallet | Overview, Wallet, Send, Receive, Transaction History, Reputation, Reputation Bonds, Validator Center, Task Verification Center, Coin Rules, Blockchain Explorer | §§3.2, 8, 14–20, 23–28 | source_defined |
| Settings | Account, Security, Wallet Security, Notifications, Privacy, Storage and Application Preferences | §§3.2, 16, 21, 28 | source_defined |

Dashboard and Orders & Deliveries are cross-cutting operational destinations in the detailed information architecture. They complement the four primary areas; they do not replace them.

### 5.3 UI module boundaries

- The shared shell owns global navigation, top-bar context and global interaction primitives.
- AI Workspace owns the presentation of local and distributed AI journeys; it does not own model execution or node scheduling.
- Explore owns service discovery and selection presentation; it does not own authoritative service listing, customer identity or payment state.
- Orders & Deliveries presents order/delivery/feedback/dispute state; authoritative order, payment and file-access behavior belongs to the owning platform domains.
- Blockchain & Wallet presents ledger, wallet, transaction, validator and verification views; it does not invent chain finality or signing results.
- Settings presents account and preference controls; it cannot imply that a backend setting has been persisted until the responsible service confirms it.
- Shared components (forms, tables, dialogs, status indicators, notifications, empty/loading/error views) are implemented once when implementation begins and are consumed by page modules.

### 5.4 UI state and feedback invariants

Where relevant, each page should define:

- initial, loading and progress states;
- empty state, including the difference between “no items exist” and “data unavailable”;
- success state only after the responsible operation has actually succeeded;
- validation and authorization errors;
- offline, timeout and interrupted-operation states;
- cancellation and recovery behavior;
- stale or partially available data;
- safe retry rules, especially for payment, signing, upload and settlement actions.

An unknown operation outcome must be labelled as unknown/pending rather than failed or successful. Blind retry must not be encouraged when the previous operation may have reached a remote service.

### 5.5 Approved visual and responsive baseline

The Design Engineer overall-vision defines the approved five-color palette:

| Token | HEX | Intended meaning |
|---|---|---|
| Primary Blue | #2563EB | Primary actions, selected navigation, links and focus indicators |
| Deep Navy | #0F172A | Primary text and high-emphasis content |
| Slate Gray | #64748B | Secondary text, metadata and dividers |
| Soft Gray | #F1F5F9 | Application canvas and grouped neutral surfaces |
| White | #FFFFFF | Cards, forms, dialogs, menus and elevated content |

Opacity variants may be derived from these colors. Do not introduce additional independent hues without an authorized change. State must never be communicated by color alone; text and/or iconography must identify pending, failed, blocked, confirmed, finalized and destructive actions.

Responsive behavior is based on logical viewport width, not physical monitor pixels:

| Logical width | Layout mode | Required behavior |
|---|---|---|
| >= 1440 px | Wide desktop | Expanded 256 px sidebar; flexible multi-column content where readable |
| 1200–1439 px | Standard desktop | Expanded sidebar; normally two or three content columns |
| 1024–1199 px | Compact desktop | 72 px icon rail with accessible labels/tooltips; at most two content columns |
| 768–1023 px | Narrow window | Accessible navigation drawer; one column by default |
| < 768 px | Very narrow fallback | Single-column flow and overlay navigation; preserve access to every action |

Additional approved constraints: minimum recommended usable window target is 800 × 600 logical pixels; support Windows display scaling at 100%, 125%, 150%, 175% and 200%; keep critical financial/security/validation information accessible; confine horizontal scrolling to genuinely wide tables; keep dialogs within the viewport and internally scrollable when necessary.

These are design requirements, not evidence that any screen has passed visual, keyboard or DPI testing.

### 5.6 Accessibility and interaction requirements

The application baseline requires consistent terminology, readable labels, visible keyboard focus, keyboard-reachable navigation/actions, predictable dialog focus, sufficient contrast for actual text/background pairs, readable scaling, and preservation of critical information when the window narrows. Screen-reader semantics, focus restoration, tab order and high-consequence confirmation behavior must be verified when the UI is implemented.

For wallet and financial actions, the review surface must expose the full recipient address, network, amount, fee and total before signing/submission. Available, Locked, Pending, Unbonding and Finalized balances must not be visually interchangeable. Pending is never presented as final.

---

## 6. Logical component architecture and ownership

### 6.1 Component catalogue

The catalogue below is a target responsibility decomposition. It does not assert source files, classes, processes, services or deployed containers exist.

| Component ID | Logical component | Responsibility boundary | Expected domain owner | Evidence state |
|---|---|---|---|---|
| MAP-WP-ARCH-001-CMP-001 | Windows Desktop Application | User-facing product entry point and application lifecycle | Team 01 — Application & UX | approved_planned |
| MAP-WP-ARCH-001-CMP-002 | Shared Application Shell | Shared window shell, global navigation and top-bar context | Team 01 | approved_planned |
| MAP-WP-ARCH-001-CMP-003 | AI Workspace UI | Local inference, create/join network, tasks/history/reward presentation | Team 01 UI; Team 02 capability owner | approved_planned |
| MAP-WP-ARCH-001-CMP-004 | Explore UI | Service discovery, category/search/filter and service detail presentation | Team 01 UI; Team 03 service-domain owner | approved_planned |
| MAP-WP-ARCH-001-CMP-005 | Orders & Deliveries UI | Order list/detail, delivery, feedback, dispute and lifecycle presentation | Team 01 UI; Team 03 domain owner | approved_planned |
| MAP-WP-ARCH-001-CMP-006 | Blockchain & Wallet UI | Wallet, transactions, Reputation, validator and verification presentation | Team 01 UI; Team 04 domain owner | approved_planned |
| MAP-WP-ARCH-001-CMP-007 | Settings UI | Account, security, privacy, notification, storage and application preferences | Team 01 UI; underlying domain ownership varies | approved_planned |
| MAP-WP-ARCH-001-CMP-008 | Model Catalogue and Licence Metadata | Model discovery, exact model/version metadata and relevant licence/provenance information | Team 02 expected | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-009 | Local Model Runtime | Loads and executes a selected model locally | Team 02 expected | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-010 | Compute Network Control Plane | Network identity/configuration, node discovery/admission, scheduling and management state | Team 02 expected | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-011 | Model Partition Manager | Maps ordered model layers/blocks to pipeline stages | Team 02 expected | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-012 | Distributed Model Runtime | Executes assigned stages and transfers intermediate stage results | Team 02 expected | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-013 | Compute Node | Participates in AI computation under a node identity and assigned resource limits | Team 02 expected | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-014 | Backup Node Management | Handles backup-node capability and failure continuity as specified by later design | Team 02 expected | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-015 | Service/Defined Task Domain | Provider-defined service/task description, parameters and prompt/template boundary | Team 03 expected, with UI coordination from Team 01 | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-016 | Identity and Account Domain | User/account identity and authorization required by platform workflows | Team 03 expected | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-017 | Marketplace and Order Domain | Service listing, customer request, order lifecycle and payment coordination | Team 03 expected | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-018 | Private Delivery Domain | File manifest, protected storage reference, customer authorization and delivery state | Team 03 expected | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-019 | Blockchain Core and P2P | Ledger, blocks, peer communication and protocol state | Team 04 expected | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-020 | Transaction and Consensus Domain | Transaction validation, consensus and finality rules | Team 04 expected | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-021 | Native Asset and Wallet Domain | Addresses, key lifecycle, signing, balances, transfers and wallet recovery | Team 04 expected; custody decision by owner | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-022 | Blockchain Full Node | Maintains and validates ledger state under the selected protocol | Team 04 expected | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-023 | Blockchain Validator | Participates in blockchain consensus under separate validator identity/eligibility | Team 04 expected | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-024 | AI Task Verification Domain | Reviews order-linked evidence and signs the result of the specified verification process | Team 04 expected; order evidence originates in Team 03 domain | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-025 | Reputation and Settlement Domain | Project Settlement Record, reputation allocation, reward/fee accounting and settlement lifecycle | Team 03 and Team 04 boundaries; exact ownership split unresolved | source_defined / unknown |
| MAP-WP-ARCH-001-CMP-026 | Explorer and Read-facing Chain Data | Exposes chain/transaction and validator information for user inspection | Team 04 expected | source_defined / unknown |

### 6.2 Team ownership boundaries

The live Team Registry assigns task prefixes and responsibility domains. For this baseline, the expected domain split is:

| Team | Expected responsibility | Does not imply |
|---|---|---|
| Team 01 — Application & UX | Application shell, Windows lifecycle, navigation, user journeys, UI state and application-level architecture boundaries | Ownership of compute runtime, platform payment/data services or blockchain protocol internals |
| Team 02 — AI & Distributed Computing | Model catalogue/provenance, local execution, compute nodes, distributed Pipeline Parallelism, scheduling, node communication and compute recovery | Ownership of account/payment/settlement policy or blockchain consensus |
| Team 03 — Platform & Marketplace | Identity/account, service discovery, defined tasks, orders, payment coordination, private delivery, feedback and Reputation-facing platform workflows | Ownership of model runtime or blockchain consensus/validator internals |
| Team 04 — Blockchain & Financial Infrastructure | Blockchain core/P2P, transactions, consensus, wallet/asset, Full Nodes, Validators, AI Task Verification and chain-side reward/settlement interfaces | Ownership of application navigation, compute-node scheduling or customer-facing order policy |

This is a responsibility map, not a versioned Provider/Consumer contract register. The Task Status currently has owned_contract_ids=[] and consumed_contract_ids=[]. No contract identifier, concrete provider artifact, API/schema version, provider Task ID or consumer Task ID is registered. FE-T02 and QA-T02 therefore remain issue_found.

### 6.3 Shared capability ownership

Capabilities that appear across multiple user journeys must still have one accountable owner for their authoritative data and behavior. The application may present a notification, account, network status or transaction view, but it does not automatically own the state being displayed. The authoritative state source and interface owner must be registered before implementation relies on it.

No shared database, common event bus, global authorization service, central notification service or unified audit log is assumed by this baseline.

---

## 7. AI execution architecture

### 7.1 Local inference mode

The source defines a local mode in which the user selects an eligible model and runs it on the local computer. The user-facing flow belongs in AI Workspace. The actual runtime, model format, accelerator integration, memory management, download/cache strategy, process isolation and supported hardware matrix remain unselected.

Local inference is logically independent of joining an AI Compute Network or operating a blockchain validator. If local execution is available while external network services are offline, the UI should distinguish local readiness from remote service availability; actual offline guarantees remain subject to the selected runtime and licensing design.

### 7.2 Distributed Pipeline Parallelism

The specified baseline splits a model into consecutive ordered layers/blocks and assigns those stages to participating computers. Output from one stage becomes input to the next. The assigned stage can observe the data it processes.

```mermaid
flowchart LR
    Client[Windows client / request]
    S1[Pipeline Stage 1]
    S2[Pipeline Stage 2]
    S3[Pipeline Stage N]
    Result[Result returned to requester]
    Client --> S1 --> S2 --> S3 --> Result
```

The diagram is conceptual. It does not select stage count, partition file format, communication protocol, serialization, scheduler, checkpoint format, tensor layout, batching policy or failover strategy.

**Pipeline Parallelism** assigns different model layers/blocks to different stages or nodes. **Tensor Parallelism** splits operations within layers and has different communication and synchronization characteristics. Tensor Parallelism is not the specified baseline and must not be presented as implemented or silently substituted.

### 7.3 Compute-network control versus model execution

The source identifies a management/control responsibility for network identity, configuration, node admission, partition maps, tasks, prompts, resource assignment, backup nodes and network records. This responsibility is distinct from the inference computation itself.

The following responsibilities must not collapse into one vague “network manager” capability:

- network creation and owner configuration;
- invitation/discovery and member admission;
- resource and hardware compatibility checks;
- ordered model-stage mapping;
- task assignment and execution lifecycle;
- peer/node identity and communication;
- stage result correlation and integrity;
- checkpoint, node loss and reassignment;
- backup-node eligibility and continuity.

The exact component/process split and the authority for each operation remain to be defined by Team 02 and its owner-approved contracts.

### 7.4 Node roles and identity separation

| Role | Primary responsibility | Must not inherit automatically |
|---|---|---|
| Compute Node | Execute assigned model computation | Owner management, blockchain consensus, wallet signing or AI task-verification authority |
| Blockchain Full Node | Maintain and validate ledger state | Validator signing authority, compute privileges or owner administration |
| Blockchain Validator | Participate in blockchain consensus | Compute-stage authority or AI Task Verification authority |
| AI Task Verification Node | Review specified settlement/order evidence and sign a verification result | Consensus authority or ability to certify model output quality merely by being a verifier |

A computer can host more than one role only where the relevant implementation supports it, but each role must retain distinct identity, credentials, permissions, eligibility, stake/reward records and lifecycle. Alias, IP address or shared hardware is not sufficient proof of independent identity.

---

## 8. Platform, marketplace and delivery architecture

### 8.1 Defined Task and service

The source distinguishes provider-defined task/service configuration from customer-supplied values. Provider instructions/templates and customer values are different trust classes. A customer value must remain untrusted data and must not gain privileged instruction authority through prompt construction.

The service domain is expected to expose enough source-defined metadata for discovery, category/search/filter, service detail and required input collection. Exact listing schema, input type system, validation contract, maximum parameter policy, versioning and authorization behavior must be defined in its owning Task; this baseline does not create these schemas.

### 8.2 Order lifecycle and payment boundary

The source describes a user journey from service discovery through request/order, payment evidence, compute execution, delivery, feedback, verification and settlement. The order and payment domains are expected to be owned by Team 03; compute execution is expected to be owned by Team 02; chain/validator/verification responsibilities are expected to be owned by Team 04.

The UI must not imply that:
- an order is accepted merely because a submit button was pressed;
- a payment is final because a client-side value changed;
- an upload is private merely because its URL is difficult to guess;
- a delivered file is accessible without server-side authorization;
- a customer complaint automatically establishes provider misconduct;
- a verification vote is the same as blockchain consensus.

Payment rails, escrow behavior, external-payment evidence, fees, FX snapshots and dispute/refund policy remain owner decisions.

### 8.3 Private delivery boundary

The source describes a private delivery record with a file manifest, file names, hashes, sizes, timestamps, scan state, private storage reference and customer download state. It explicitly requires private download links and private customer information to stay out of public blockchain payloads.

The expected design boundary is:

1. a provider-side delivery is associated with a specific order;
2. the private delivery domain records metadata and a storage reference;
3. access is authorized for the correct order/customer context;
4. revocation/expiry, audit, retention and deletion behavior are defined by the actual storage/service owner;
5. the user interface reports a download only after the service returns a trustworthy result.

No storage product, vendor, bucket scheme, link format, encryption design or retention period is selected.

---

## 9. Blockchain, wallet, verification and settlement architecture

### 9.1 Blockchain domain

The source describes a dedicated blockchain with P2P, transaction validation, consensus, native coin, block rewards, transaction fees, Explorer, RPC/API and governance. The chain implementation, consensus, finality definition, throughput, fees, validator-selection process, upgrade mechanism and governance authority remain unresolved.

### 9.2 Wallet boundary

The wallet is intended to be part of the Windows application experience. Source-described responsibilities include address creation, private-key management, transaction signing, send/receive, balance display, transaction history, backup and recovery. The custody model (Self-Custody versus Managed), key algorithms, key-storage mechanism, recovery authority and administrative access are not settled.

High-consequence UI actions must show the full recipient address, selected network, amount, network fee and total before signing or submission. Pending, Confirmed and Finalized are distinct states. A timeout with unknown broadcast result requires reconciliation before retry; it must not trigger a blind duplicate transfer.

### 9.3 AI Task Verification versus chain consensus

The AI Task Verification process concerns review of order/payment/delivery/feedback/Reputation/settlement evidence. Blockchain Validator duties concern consensus. The source also differentiates model-output verification from order-record verification and chain consensus. These processes must have separate responsibilities, identity/keys, input evidence, result types and reward paths.

### 9.4 Two-stage committee rule

The source describes a first committee of 100 eligible verification nodes and a second independent committee of 100 different eligible nodes. The source requires no overlap between the two committees and says that the complete process needs at least 200 independent eligible nodes. If sufficient independent capacity is unavailable, the order remains Pending Verification; the UI and backend must not label a smaller group as a complete committee.

The source specifies minimum 80 valid approvals from 100 for the first stage and 90 valid approvals from 100 for the audit stage. These are source-defined thresholds, not evidence of an implemented or Sybil-resistant committee. The independence proof, random selection, ownership concentration controls, conflict-of-interest policy, replacement and appeal process remain open.

### 9.5 Project Settlement Record

The source defines a Project Settlement Record containing order, task, provider/customer, model/version, financial terms, payment references, Reputation allocation, delivery manifest, customer feedback, committee results/signatures, reward distribution and blockchain settlement metadata.

The full record belongs in private application storage. Only the required hash, order reference and explicitly approved non-sensitive financial/signature commitments may be considered for public-chain recording. Private prompts, customer personal data, project files and private download links must not be placed in public-chain payloads.

The source lists lifecycle concepts including Created, Payment Locked, Processing, Delivery Uploaded, Awaiting Customer Feedback, Awaiting First Verification, First Verification Closed, Awaiting Second Verification, Audit Completed, Approved, Disputed, Rejected, Settled, Refunded and Closed. Frozen is described as a conditional hold state where required by the dispute/freeze process. Exact transition authority and chain-specific finality remain unresolved.

### 9.6 Reward and Reputation boundaries

The source distinguishes Compute Rewards, AI Task Verification Rewards and Blockchain Validator/Block Rewards. Their sources and accounting must remain separate to prevent double counting. The source also describes Good/Bad Reputation and Popularity Percentage, but formula details, release policy, allocations and business rules remain subject to the source's open decisions and future owner approval.

The 20-year declining protocol incentive schedule is a proposal in the source and requires economic simulation and approval. It is not treated as an implemented tokenomics rule by this baseline.

---

## 10. Domain data model and information ownership

### 10.1 Conceptual entities

The following are source-defined concepts. They are not database tables, field-level schemas, ORM entities, API payloads or finalized bounded contexts.

| Map ID | Concept | Important source-defined relationships | Actual schema / source-of-truth owner |
|---|---|---|---|
| MAP-WP-ARCH-001-DAT-001 | User / Account | Customer, Provider, Network Owner and other user roles may interact with the product | Unknown; Team 03 expected for platform identity |
| MAP-WP-ARCH-001-DAT-002 | Model / Model Version | A selected model/version is associated with weights, metadata, runtime compatibility and licence/provenance | Unknown; Team 02 expected |
| MAP-WP-ARCH-001-DAT-003 | Compute Network | Has owner/configuration, members, node identities, partition mapping and network status | Unknown; Team 02 expected |
| MAP-WP-ARCH-001-DAT-004 | Compute Node / Node Role | Participates in a network or protocol role with separate identity, capability and state | Unknown; owner varies by role |
| MAP-WP-ARCH-001-DAT-005 | Model Partition / Pipeline Stage | Represents ordered layers/blocks and the node assigned to a stage | Unknown; Team 02 expected |
| MAP-WP-ARCH-001-DAT-006 | Defined Task / Service | Provider-defined input parameters, categories and prompt/template details | Unknown; Team 03 expected |
| MAP-WP-ARCH-001-DAT-007 | Order | Connects customer request, provider service, payment, execution, delivery and feedback | Unknown; Team 03 expected |
| MAP-WP-ARCH-001-DAT-008 | Payment / Escrow Reference | Links payment evidence, amount/asset, status and order settlement | Unknown; Team 03 expected; chain-specific parts Team 04 |
| MAP-WP-ARCH-001-DAT-009 | Delivery / File Manifest | File name, hash, size, upload/scan status and private storage reference | Unknown; Team 03 expected |
| MAP-WP-ARCH-001-DAT-010 | Customer Feedback | Satisfied, Not Satisfied or No Feedback, with timestamp/signature where specified | Unknown; Team 03 expected |
| MAP-WP-ARCH-001-DAT-011 | Reputation Record | Good/Bad Reputation allocations, locks and release state | Unknown; cross-domain owner split unresolved |
| MAP-WP-ARCH-001-DAT-012 | Wallet / Transaction | Address, asset, balances, signed transaction and history | Unknown; Team 04 expected |
| MAP-WP-ARCH-001-DAT-013 | Validator / Stake Record | Validator identity, keys, eligibility, stake, rewards and penalties | Unknown; Team 04 expected |
| MAP-WP-ARCH-001-DAT-014 | Committee / Verification Vote | Eligible participant set, conflict checks, votes, evidence hashes and signatures | Unknown; Team 04 expected |
| MAP-WP-ARCH-001-DAT-015 | Project Settlement Record | Order/payment/delivery/feedback/committee/reward/finality evidence | Unknown; Team 03 / Team 04 ownership boundary unresolved |

### 10.2 Information classes and storage boundaries

| Information class | Examples | Expected protection / boundary | Public-chain rule |
|---|---|---|---|
| Public product metadata | Approved model/service descriptions, categories and public network information | Publication policy and provenance required | Publish only fields explicitly approved |
| Account and identity data | User/account identifiers, role links and permissions | Access-controlled identity domain | Do not expose private personal data by default |
| Prompts and customer inputs | Provider instructions, customer values and submitted task inputs | Keep trust levels separate; minimize access and retention | Do not publish private prompts/customer values |
| Intermediate inference data | Pipeline-stage input/output and temporary stage state | Participating stage may observe its plaintext; disclose and minimize | Do not publish |
| Model files and provenance | Weights, metadata, exact version, licence/provenance | Verify exact source/version/authorized use; local and cache exposure need design | Do not assume files or secrets are public |
| Private deliverables | File contents, manifests, download references and order/customer binding | Private storage and server-side authorization; audit and retention decision required | Never publish files or private download URLs |
| Wallet and key material | Private keys, backup/recovery material, signing state | Protected wallet boundary; never collect in ordinary logs or support forms | Never publish private keys/recovery secrets |
| Financial/settlement evidence | Payment refs, amount/asset, record hashes, votes and finality | Private full record; publish only minimal approved commitments | No private customer/order payload |
| Operational evidence | Logs, telemetry, backups and incident artifacts | Minimize and redact sensitive fields; role-restricted access | No secrets or private customer content |

### 10.3 Data ownership and consistency rules

No actual database, schema, persistence technology or authoritative store was observed. For each concept, the owning Task must later specify:

- authoritative writer and readers;
- stable identifier and versioning rules;
- field ownership and data classification;
- consistency, freshness and conflict resolution;
- event/history requirements;
- retention, deletion, backup and recovery;
- migration and compatibility behavior;
- auditability and access-control evidence.

A shared physical store must not be treated as shared ownership. Data ownership should be assigned by domain responsibility, not inferred from which UI page displays the value.

---

## 11. Cross-domain interface and dependency register

### 11.1 Current contract status

At the inspected Task Status revision:

- owned_contract_ids is empty;
- consumed_contract_ids is empty;
- no Provider/Consumer contract artifact with a real Contract ID, owner, version and schema is registered;
- no existing contract was available for revalidation;
- FE-T02 and QA-T02 are issue_found.

Therefore, the rows below are **logical interface boundaries to be specified**, not actual APIs, events, messages, endpoints or versioned contracts. Their MAP identifiers are mapping references only. The expected Team owner is a domain expectation, not a named Provider Task or confirmed Provider/Consumer contract.

### 11.2 Interface boundary candidates

| Map reference | Logical interaction to specify | Expected provider domain | Expected consumer domain | Contract ID / version / schema | Current disposition |
|---|---|---|---|---|---|
| MAP-WP-ARCH-001-IF-001 | Model catalogue metadata and exact-version/licence information | Team 02 expected | Desktop Application / AI Workspace | Not registered / unknown / not supplied | Open; source-defined need |
| MAP-WP-ARCH-001-IF-002 | Local model load, inference request/result and runtime failure reporting | Team 02 expected | Desktop Application / AI Workspace | Not registered / unknown / not supplied | Open; runtime not observed |
| MAP-WP-ARCH-001-IF-003 | Compute-network create/join, node admission, capability and network status | Team 02 expected | Desktop Application / AI Workspace | Not registered / unknown / not supplied | Open; no API/schema |
| MAP-WP-ARCH-001-IF-004 | Pipeline manifest, stage assignment, stage input/output and failure/recovery correlation | Team 02 expected | Compute Nodes / scheduler / application status view | Not registered / unknown / not supplied | Open; no wire format |
| MAP-WP-ARCH-001-IF-005 | Service listing, detail and customer input definition | Team 03 expected | Explore UI | Not registered / unknown / not supplied | Open; no listing schema |
| MAP-WP-ARCH-001-IF-006 | Order creation, order status and payment evidence | Team 03 expected | Orders UI / customer application | Not registered / unknown / not supplied | Open; no order/payment API |
| MAP-WP-ARCH-001-IF-007 | Accepted order to compute execution request and execution result | Team 03 / Team 02 boundary | Platform order domain / AI Compute domain | Not registered / unknown / not supplied | Open; provider/consumer direction must be agreed |
| MAP-WP-ARCH-001-IF-008 | Delivery manifest, private storage reference, authorization and download status | Team 03 expected | Orders & Deliveries UI | Not registered / unknown / not supplied | Open; storage owner and ACL contract missing |
| MAP-WP-ARCH-001-IF-009 | Wallet balance, address, transaction submission and finality status | Team 04 expected | Blockchain & Wallet UI | Not registered / unknown / not supplied | Open; RPC and finality contract missing |
| MAP-WP-ARCH-001-IF-010 | Order settlement evidence, verifier committee result and chain-side commitment | Team 03 / Team 04 boundary | Settlement / AI Task Verification / Blockchain | Not registered / unknown / not supplied | Open; record ownership and signing contract missing |
| MAP-WP-ARCH-001-IF-011 | Validator registration, stake, consensus participation and reward history | Team 04 expected | Validator Center UI | Not registered / unknown / not supplied | Open; consensus/eligibility rules missing |
| MAP-WP-ARCH-001-IF-012 | Notifications for order, execution, delivery, transaction and verification changes | Domain owners not assigned | Shared application shell | Not registered / unknown / not supplied | Open; no canonical notification producer |

### 11.3 Required fields for a future real contract

Before any row is used for implementation or a hard dependency, its owning teams must provide at minimum:

1. canonical Contract ID and accountable owner;
2. Provider Task/component and Consumer Task/component;
3. contract version and compatibility policy;
4. request/response, event or message schema with field ownership and classification;
5. authentication/authorization boundary;
6. success, validation, authorization and partial-failure semantics;
7. timeout, retry, cancellation and idempotency behavior where relevant;
8. freshness, ordering, correlation and consistency behavior;
9. source artifact/path and test/acceptance evidence;
10. an explicit Graph/catalog dependency only if the consumer cannot be accepted without the provider's output or contract.

Do not turn every conceptual relationship into a blocking Task edge. Runtime, build, deployment, data and Task-prerequisite relationships have different meanings. The dependency-graph.json remains the minimal Senior Engineer-owned Task graph with exactly id, depends_on and status fields per node.

### 11.4 Contract conclusion

ACC-003 is **not demonstrated as passed** by this baseline. The absence of concrete contract artifacts is preserved as an issue, not hidden by adding placeholder schemas. The Senior Engineer must obtain owner-backed contracts or retain the affected work as unresolved before downstream implementation depends on those boundaries.

---

## 12. End-to-end workflow and state views

These flows are source-traceable target workflows. They are not observed runtime sequences or API traces.

### 12.1 Local inference

```mermaid
flowchart TD
    A[Open AI Workspace] --> B[Select local model and version]
    B --> C[Validate licence and local compatibility]
    C --> D{Ready?}
    D -- No --> E[Explain missing capability or block]
    D -- Yes --> F[Submit local inference input]
    F --> G[Local runtime executes model]
    G --> H{Execution result}
    H -- Success --> I[Present result]
    H -- Error --> J[Report error and safe recovery options]
```

The source defines the local use case, but the model/runtime selection API, compatibility checks, licence validation process and error taxonomy are not implemented or specified as versioned contracts in this Task.

### 12.2 Distributed inference

```mermaid
flowchart TD
    A[Open AI Workspace] --> B[Create or join compute network]
    B --> C[Discover / admit eligible nodes]
    C --> D[Assess resources and compatibility]
    D --> E[Map ordered model stages]
    E --> F[Assign stages to nodes]
    F --> G[Execute Pipeline Parallelism]
    G --> H{All required stages complete?}
    H -- Yes --> I[Return correlated result]
    H -- No --> J[Hold / recover / reassign / fail]
    J --> K[Verify checkpoint and duplicate-work state]
    K --> G
```

Exact state transitions, checkpoint format, safe retry, failover authority and node-admission protocol remain Team 02 decisions. A partial result must not be presented as a completed inference.

### 12.3 Service discovery, order and delivery

```mermaid
flowchart TD
    A[Explore services] --> B[Open service detail]
    B --> C[Collect customer values]
    C --> D[Validate and submit order]
    D --> E[Platform payment/order handling]
    E --> F[Compute execution by responsible domain]
    F --> G[Provider uploads delivery]
    G --> H[Private authorization and download]
    H --> I[Customer feedback]
    I --> J[Verification and settlement workflow]
```

This flow crosses Team 03, Team 02 and Team 04 boundaries. The actual sequence, escrow rules, owner approvals, payment confirmation source, private storage, order cancellation and compensation behavior require real contracts before implementation.

### 12.4 Verification and settlement lifecycle

The source describes a two-stage committee process and a Project Settlement Record. A high-level state progression is:

```mermaid
stateDiagram-v2
    [*] --> Created
    Created --> PaymentLocked
    PaymentLocked --> Processing
    Processing --> DeliveryUploaded
    DeliveryUploaded --> AwaitingCustomerFeedback
    AwaitingCustomerFeedback --> AwaitingFirstVerification
    AwaitingFirstVerification --> FirstVerificationClosed
    FirstVerificationClosed --> AwaitingSecondVerification
    AwaitingSecondVerification --> AuditCompleted
    AuditCompleted --> Approved
    Approved --> Settled
    AwaitingSecondVerification --> Frozen
    Frozen --> Disputed
    Disputed --> ReReview
    ReReview --> AwaitingFirstVerification
    AuditCompleted --> Rejected
    Rejected --> Refunded
    Settled --> Closed
    Refunded --> Closed
```

The diagram illustrates source-described concepts only. It is not a final state machine: precise trigger permissions, terminal-state behavior, reversal/refund rules, dispute authority and chain finality must be approved by the owning domains. Frozen is conditional in the source and is not a deployed control.

### 12.5 Wallet transaction lifecycle

The source distinguishes Signed, Broadcast, Pending, Confirmed, Finalized and Failed. The UI must preserve these distinctions. A timeout after broadcast may leave the result unknown; the client must reconcile using the actual chain/provider interface before retrying. No chain-specific finality model or RPC contract is yet registered.

### 12.6 No-feedback and customer-satisfaction outcomes

Satisfied, Not Satisfied and No Feedback remain separate values. No Feedback must not be interpreted as positive or negative consent. Not Satisfied alone does not establish misconduct; dispute and verification outcomes are separate decisions.

---

## 13. Security, privacy and trust boundaries

### 13.1 Security posture statement

The Safety Engineer's review identified material threat and privacy boundaries, but no product implementation controls were verified. The risks below are architecture-level potential risks grounded in the source and review; they are not confirmed deployed vulnerabilities, and no residual risk is accepted by this document.

### 13.2 Assets and trust boundaries

| Trust boundary | Protected assets / data | Key concern | Expected domain owner |
|---|---|---|---|
| Desktop application ↔ Windows OS | User files, local model files, processes, GPU/driver and local settings | Least privilege, process isolation, local secret protection | Team 01 / Team 02 |
| Model supply ↔ local runtime | Weights, exact version, provenance, licence and dependencies | Malicious or unauthorized model/runtime artifacts | Team 02 |
| Provider template ↔ customer input | Trusted provider instructions and untrusted customer values | Prompt injection and instruction-authority confusion | Team 03 / Team 02 |
| Network Owner ↔ member nodes | Network settings, prompts, partition manifest, task assignments and payout configuration | Unauthorized owner privilege, identity spoofing and management-state exposure | Team 02 |
| Compute node ↔ compute node | Intermediate stage data, outputs, checkpoints and execution metadata | Peer impersonation, replay, tampering and plaintext visibility | Team 02 |
| App/runtime ↔ private storage | Customer files, delivery manifests, order/customer association and private link references | Cross-customer access, link leakage, retention and revocation | Team 03 |
| Application ↔ wallet | Private keys, backup/recovery material, transaction intent and signing authorization | Unauthorized signing, custody ambiguity and recovery failure | Team 04 / owner |
| AI Compute ↔ Blockchain | Network identities, reward/verification references and settlement commitments | Role/authority conflation and cross-domain consistency | Teams 02–04 |
| Settlement record ↔ committee | Private order evidence, versions, votes, signatures and record hashes | Collusion, Sybil, replay, wrong-record signing and false quorum | Teams 03 / 04 |
| Operations ↔ logs/backups | Secrets, customer data, network settings, keys and incident evidence | Excessive collection, unauthorized access and untested restore | Domain owners |

### 13.3 Source-grounded risk register

| Risk ID | Scenario | Likelihood / impact note | Preventive/detective requirements to evaluate | Evidence state |
|---|---|---|---|---|
| MAP-WP-ARCH-001-RSK-001 | Participating compute node sees intermediate model data | Visibility is inherent for the stage data it processes; impact depends on workload sensitivity | Data minimization, clear disclosure, classification, temporary-data policy and confidential-compute options as an open decision | source_defined / proposed_unapproved |
| MAP-WP-ARCH-001-RSK-002 | Prompt injection or untrusted customer value changes instruction authority | Plausible source-named risk; actual exploitability unknown | Separate template instructions and customer values; structured binding and adversarial tests | source_defined / proposed_unapproved |
| MAP-WP-ARCH-001-RSK-003 | Malicious model, weights or dependency enters the runtime | Plausible; provenance/trust root not selected | Exact version provenance, licence, integrity validation and update/rollback policy | source_defined / proposed_unapproved |
| MAP-WP-ARCH-001-RSK-004 | Untrusted peer workload escapes runtime isolation | Potential critical impact; no sandbox implementation observed | Least privilege and measurable OS/runtime isolation; independent fault/security testing | source_defined / proposed_unapproved |
| MAP-WP-ARCH-001-RSK-005 | Node impersonation, message replay or stage-result tampering | Plausible; identity/protocol contract absent | Authenticated peers, protocol/context binding, anti-replay, key lifecycle and result correlation | source_defined / proposed_unapproved |
| MAP-WP-ARCH-001-RSK-006 | Sybil identities, common ownership or colluding verification committees | Potential critical impact; resistance mechanism unknown | Ownership/independence evidence, conflict checks, auditable selection and disjoint committee enforcement | source_defined / unknown |
| MAP-WP-ARCH-001-RSK-007 | Wallet key compromise or authority conflation | Potential critical impact; custody and key lifecycle unresolved | Separate role keys/permissions, protected backup/recovery and explicit signing confirmation | source_defined / unknown |
| MAP-WP-ARCH-001-RSK-008 | Private file or customer-order data is accessed by an unauthorized party | High potential impact; storage and ACL provider absent | Server-side authorization, private storage, revocable access, scanning, audit and data lifecycle | source_defined / proposed_unapproved |
| MAP-WP-ARCH-001-RSK-009 | Private customer content leaks onto a public chain or Explorer | Potentially irreversible exposure | Strict public/private field allowlist and contract review; never publish prompts/files/private links | source_defined |
| MAP-WP-ARCH-001-RSK-010 | Settlement signature/retry/replay causes duplicate payout or invalid finality | Potential critical financial impact; chain/payment contracts absent | Bind signatures to exact record version/hash; idempotency, reconciliation and chain-specific finality evidence | source_defined / proposed_unapproved |
| MAP-WP-ARCH-001-RSK-011 | Owner/control-plane computer or management state becomes unavailable | Availability risk identified in source; topology and recovery not designed | Protected backups, recovery drills and explicit authority for replacement/control-plane recovery | source_defined / unknown |
| MAP-WP-ARCH-001-RSK-012 | DoS, network partition, node loss or heterogeneous hardware stalls a pipeline | Source identifies these constraints; thresholds unknown | Capacity/health measures, safe hold/fail states, checkpoints and resource limits | source_defined / proposed_unapproved |
| MAP-WP-ARCH-001-RSK-013 | Logs, backups or telemetry expose secrets/customer data | Plausible; observability schemas absent | Minimize collection, redact secrets, restrict access and approve retention | source_defined / proposed_unapproved |
| MAP-WP-ARCH-001-RSK-014 | Legal, retention, custody or licensing decisions are unresolved | Legal/operational outcome unknown | Named qualified decision owners, jurisdiction and approval evidence before affected deployment | unknown |

Safety risk labels are not probability estimates or CVSS values. The Safety Work Log classifies several potential families as High or Critical impact, but actual occurrence and residual exposure cannot be quantified without a selected design and implementation evidence.

### 13.4 Privacy invariants

- Transport encryption alone does not prevent a compute node from observing plaintext intermediate data processed by that node.
- Minimize customer input and intermediate data; disclose material data-sharing implications.
- Private files, prompts, personal customer data and private download URLs must not be placed in public blockchain payloads.
- Hidden URLs are not authorization. Access must be checked by the responsible service for the correct user/order context.
- Private keys and recovery secrets must not appear in ordinary forms, logs, notifications or support workflows.
- No retention duration is invented; deletion, replicas, caches, backups and legal hold need owner decisions.

---

## 14. Quality attributes and operational constraints

No numerical performance, availability, scalability or recovery target is approved by the evidence inspected. The following attributes require measurable acceptance in the appropriate downstream Tasks.

| Attribute | Architecture concern | Measurement/evidence required later | Owner / dependency |
|---|---|---|---|
| Latency | Pipeline stages and remote peer round trips add latency; local and distributed paths differ | Per-stage and end-to-end distributions on identified models/hardware/network | Team 02 |
| Throughput | Workload, model size, stage balance and hardware heterogeneity affect throughput | Reproducible workload, model/version, token/job rate and resource profile | Team 02 |
| Availability | Network coordinator, nodes, external services and chain availability affect different features | Separate availability measurement for local runtime, compute network, platform services and chain | Each owning Team |
| Integrity | Model provenance, stage outputs, file hashes, signatures and settlement records require correlation | Hash/version consistency, duplicate detection, signature validation and reconciliation tests | Teams 02–04 |
| Confidentiality | Inputs, intermediate data, private files, wallet keys and logs cross distinct trust boundaries | Negative authorization, data-visibility and secret-handling tests | Teams 02–04 |
| Resource utilization | CPU/GPU, RAM/VRAM, disk and network resources vary by host | Reproducible measurements and compatibility envelope; no unsupported minimum is assumed | Team 02 |
| Recovery | Node loss, interrupted transfer, owner-device loss and payment uncertainty have different recovery paths | Controlled fault injection, checkpoint recovery and no-duplicate-effect evidence | Responsible domain |
| Compatibility | Windows version, scaling, GPU/driver, model format/version and runtime version may interact | Supported configuration matrix and regression results | Teams 01 / 02 |
| Observability | Cross-domain operation diagnosis must avoid exposing sensitive input/secret data | Correlation and redaction tests; approved log/event/metric schema | Each service owner |
| Maintainability | Shared contracts and central UI foundations can create broad impact | Versioned contract tests, component ownership and impact/regression coverage | All Teams |

### 14.1 Windows and user-interface verification constraints

The design baseline calls for checks at 1024×768, 1280×720, 1366×768, 1920×1080, 2560×1440 and 3440×1440 logical pixels, plus representative 100%, 125%, 150% and 200% Windows scale settings. Include resizing, maximized/restored and snapped-window states. The target 800×600 is a recommended minimum usable size, not permission to clip content below it.

### 14.2 Operational responsibility

The final owner of incident command, credential revocation, node isolation, settlement hold/freeze, key recovery, backup restoration and emergency stop is not fully assigned by this Task. A component must not be given an administrative power simply because it appears in a diagram. Emergency authority and irreversible-chain limitations need an explicit owner-approved policy.

---

## 15. Failure handling and recovery boundaries

| Failure / uncertainty | Required safe presentation or state | Owner decision / evidence still needed |
|---|---|---|
| Model/version missing, incompatible or licence unclear | Block or clearly explain why the selected model/version cannot be used | Team 02 model provenance/licence process and compatibility contract |
| Local runtime unavailable | Show local execution unavailable without implying distributed compute is automatically enabled | Team 02 local runtime behavior |
| Compute node disappears during a stage | Do not present partial output as complete; preserve a correlated pending/failed/recovery result | Team 02 checkpoint and reassignment authority |
| Network partition or coordinator unavailable | Distinguish network unavailable from local inference status; avoid false online state | Team 02 network control and recovery design |
| Peer authentication or message integrity fails | Reject the affected peer/message and record a safe failure | Team 02/04 identity and protocol contracts |
| Required independent verification capacity absent | Keep the order Pending Verification; do not fabricate 100/200-member completion | Team 04 eligibility/selection rules and actual node capacity |
| Private file authorization fails or link is revoked | Deny access, make the failure clear and avoid leaking another user's order/file details | Team 03 storage/ACL contract and audit evidence |
| Wallet broadcast outcome unknown | Show outcome unknown/pending and reconcile before retry | Team 04 transaction and finality interface |
| Payment or settlement is disputed | Preserve the disputed/frozen state only under an approved authority; do not finalize or pay twice | Teams 03/04 and governance owner |
| Data store or owner device lost | Restore only from integrity-verified, access-controlled backup; avoid duplicate owner identity | Relevant storage/control-plane owner and recovery drill |
| Application update or model artifact integrity mismatch | Prevent unverified artifact activation and provide a safe failure state | Team 02 provenance/update controls; Team 01 UX presentation |

These are requirements for future design and testing. This baseline does not provide an executable operational runbook or claim that any recovery control exists.

---

## 16. Source-to-Task-to-component traceability

### 16.1 Domain baseline and child work packages

The canonical Work Breakdown assigns the following child packages under WP-ARCH-001:

| Parent Task | Child Task | Source concern and expected output | Primary role/domain responsibility |
|---|---|---|---|
| WP-ARCH-002 | WP-ARCH-007 | Actor catalogue and responsibility matrix | Actor identity/authority mapping |
| WP-ARCH-002 | WP-ARCH-008 | Operating-mode capability matrix for local inference, owner-managed network, joined node and blockchain distinction | Mode boundaries |
| WP-ARCH-003 | WP-ARCH-009 | Subsystem boundary decomposition across application, catalogue, local runtime, compute control, marketplace, orders, delivery, wallet, blockchain, verification, Reputation and settlement | Component ownership |
| WP-ARCH-003 | WP-ARCH-010 | Responsibility and shared-service matrix | Shared capability and data ownership |
| WP-ARCH-004 | WP-ARCH-011 | Local inference and Defined Task workflows | User and execution flows |
| WP-ARCH-004 | WP-ARCH-012 | Compute-network formation, distributed flow and recovery | Compute network workflows |
| WP-ARCH-004 | WP-ARCH-013 | Marketplace order and payment flow | Platform workflow |
| WP-ARCH-004 | WP-ARCH-014 | Delivery, feedback, two-stage verification and settlement flow | Cross-domain workflow |
| WP-ARCH-005 | WP-ARCH-015 | Service request/response and error convention | Interface contract foundation |
| WP-ARCH-005 | WP-ARCH-016 | Event envelope and compatibility convention | Event contract foundation |
| WP-ARCH-005 | WP-ARCH-017 | Idempotency and correlation requirements | Cross-domain consistency |
| WP-ARCH-006 | WP-ARCH-018 | Quality attributes and measurable verification register | Feasibility/QA quality baseline |
| WP-ARCH-006 | WP-ARCH-019 | Failure catalogue and architecture decision backlog | Safety/operations decision register |

The parent-child relation is defined by the Work Breakdown/Catalog roll-up semantics. Parent membership alone does not create a hard blocking Graph edge from a child to its parent.

### 16.2 Source coverage matrix

| Product source area | Architecture coverage in this baseline | Relevant Task traceability |
|---|---|---|
| §§1–2: purpose, Windows-first product, local/distributed AI, models/licensing | Product context, execution modes, model provenance and scope | WP-ARCH-001, WP-ARCH-002, WP-ARCH-008 |
| §3: application shell, navigation and product areas | Shared shell and information architecture | WP-ARCH-001, WP-ARCH-003, downstream application work packages |
| §§5–6: model and task/service inputs | Model catalogue/runtime and prompt/customer-input boundary | WP-ARCH-001, WP-ARCH-003, WP-ARCH-004 |
| §§7–8: orders, user rewards and related workflows | Marketplace/order, payment and reward boundary | WP-ARCH-001, WP-ARCH-004, WP-ARCH-005 |
| §§9–11: create/join network, nodes, resources and backup | Compute control plane, Pipeline stages, node identity and recovery | WP-ARCH-001, WP-ARCH-002, WP-ARCH-004 |
| §§12–13: service discovery, orders and lifecycle | Explore, order and delivery journeys | WP-ARCH-001, WP-ARCH-004 |
| §§14–17: AI/Blockchain network, coin, wallet and node roles | Network separation, component decomposition, role boundaries and wallet boundary | WP-ARCH-001, WP-ARCH-003, WP-ARCH-004, WP-ARCH-005 |
| §§18–20: validator center, verification center, Reputation | Validator/verification roles, feedback and Reputation boundary | WP-ARCH-001, WP-ARCH-004, WP-ARCH-006 |
| §§21–26: files, settlement record, committee stages and final settlement | Private delivery, evidence integrity, two-stage verification and settlement lifecycle | WP-ARCH-001, WP-ARCH-004, WP-ARCH-005, WP-ARCH-006 |
| §§27–29: protocol rewards, security/privacy and technical risks | Reward source separation, trust boundaries, quality and failure concerns | WP-ARCH-001, WP-ARCH-006 |
| §§31–32: open questions and final architecture principles | Decision docket and architecture invariants | WP-ARCH-001, WP-ARCH-006 |

The source contains 32 numbered sections. This baseline maps the major concerns relevant to WP-ARCH-001; downstream child packages are responsible for detailed domain specifications, measurable acceptance and concrete contract artifacts.

### 16.3 Requirements-to-evidence chain

A future implementation claim should be traceable in this order:

**Source requirement → canonical Task ID → approved component/interface → owning Team/Task → acceptance criterion → actual source/test → executed result/CI evidence.**

A Graph edge is only a direct Task prerequisite. It is not a substitute for a component, runtime, data-flow or interface dependency map.

---

## 17. Verification strategy and current evidence

### 17.1 Current repository observation

The current-main recursive Tree inspected for this Task is Tree 3152d180c8de4e41839c7adfc10d81c1da9682ae, complete with 144 entries and truncated=false. The observed tree includes task/planning material, ten-role prompts and work logs, the dependency graph, Graph Guard, its test suite and the repository quality workflow. No product application source root, Windows shell, local runtime, model execution module, product service, database schema, blockchain implementation or private-storage implementation was found in that Tree.

The architecture output path was absent before this Candidate. The Project Structure Engineer approved only the exact expected path; that earlier gate did not create the file.

### 17.2 Role evidence inspected

All ten WP-ARCH-001 Work Logs were fetched from current main and were readable:

| Role | Work Log Blob | Observed record |
|---|---|---|
| senior-engineer | 95ac7375589bb91eb5ebb74a09b2ea886625e113 | Coordinator preflight/activation authorization record |
| execution-engineer | 07eeebe40735229a4fcd9ec1a5e332eaf9f5ca3e | Initial-only; not_applicable for this specification Task |
| qa-testing-engineer | 3f2b41d1a18e08527c285b5fe22abd013e3c24d7 | One QA activation; product acceptance and environment gaps recorded |
| safety-engineer | db69773e0f9b19d2a284c2f00a5db94d66c5b267 | One Safety activation; threats, controls and residual-risk ownership mapped |
| project-structure-engineer | 048161ab0a3567d2d4a3a58283a803ad18695420 | One structural gate; exact output path approved, not created |
| design-engineer | 5c3ec0d78a1fbf228ef611531b6de1bee1ca67aa | Initial-only; not_applicable for this architecture-only deliverable |
| ux-interaction-engineer | 9c4c65c4cb703a48083d9ca04303ab8e29788c45 | Initial-only; not_applicable for this architecture-only deliverable |
| feasibility-engineer | c44ab58e4d4dba8b0359e8c5da60f30020641cc3 | One feasibility activation; conditional findings and missing contracts recorded |
| idea-alignment-engineer | fd56279ed592ed81b705a848304fd416a4f0b6fd | One intent-alignment activation; IA-03 remains issue_found |
| project-mapping-engineer | 5d0257cb886911b5e32e57c99b6cf567e244a11d | Initial-only before this activation |

No missing, empty, truncated or unreadable role log was found. The five earlier selected specialist Work Logs are historical role evidence; none is repeated or reactivated in this activation.

### 17.3 Quality and acceptance coverage

| Acceptance ID | Document-level disposition after authorship | Remaining limitation |
|---|---|---|
| ACC-001 | Architecture context, actor catalogue and component decomposition are supplied in Sections 3–6 | Senior Engineer must independently review completeness and traceability |
| ACC-002 | Local/distributed compute, blockchain separation, node roles and Pipeline/Tensor distinction are explicit in Sections 4, 7 and 9 | Runtime boundaries and role enforcement are not implemented or tested |
| ACC-003 | Interface boundary candidates and the missing contract register are explicit in Section 11 | **Not passed:** no real Contract IDs, providers/consumers, versioned schemas or owner-backed artifacts exist |
| ACC-004 | Quality attributes and operational constraints are listed without unsupported numeric thresholds in Section 14 | Numeric targets, workload and environment must be approved and measured in later Tasks |
| ACC-005 | Trust boundaries, privacy constraints and potential risks are mapped in Section 13 | **Not a security certification:** product controls and their effectiveness have not been tested |
| ACC-006 | Approved/source-defined items, proposals and open owner decisions are separated in Sections 1–2 and 18 | Owner decisions remain open; no item is approved by implication |
| ACC-007 | Source sections are mapped to WP-ARCH child Tasks and architecture elements in Section 16 | Coordinator must reconcile detailed shared-map partitions and any future cross-team contract updates |

These are the Mapper's document-content assessments, not final Task acceptance. The Task Status acceptance criteria remain pending until the Senior Engineer independently reviews the artifact and updates the Coordinator-owned record. ACC-003 remains materially unresolved.

### 17.4 Executed checks versus non-executed product tests

| Evidence | Actual observation | What it proves |
|---|---|---|
| PR #20 CI Run #62 / ID 46486382473 | Successful on PR Head b53dad0e63e8ad5f8f46ba2035be4e514efe04ef; repository Graph Guard, compile and execution-record checks passed | Coordinator activation/control-plane integrity only |
| PR #20 merge | Squash merge SHA e0e3cbed1a713b0e9696aa586fd0d5e21d103cca; main was re-read at the same SHA | The authorization record is integrated |
| Post-merge CI Run #63 / ID 46486745303 | Successful on exact merge SHA e0e3cbed1a713b0e9696aa586fd0d5e21d103cca | Post-merge control-plane checks only |
| Product build/runtime/UI | Not executed; no product source/build/runtime target was present in the inspected Tree and no local Windows runner is exposed | No product behavior is proven |
| Local/distributed model execution, GPU, P2P, blockchain, wallet, storage ACL, settlement and recovery | Not executed | These remain downstream environment-limited verification gates |

No source inspection, diagram, static review, Work Log or repository control-plane CI is represented as a product runtime test.

---

## 18. Open decisions and owner approvals

The following decision docket is deliberately open. The assigned Team is an expected domain owner based on the Registry and source boundaries; the final accountable individual and approval authority must still be recorded.

| Decision ID | Open decision | Expected domain owner(s) | Required evidence before closure |
|---|---|---|---|
| MAP-WP-ARCH-001-DEC-001 | Approved personas, user needs and success criteria | Project owner / Team 01 | Owner-approved user groups, needs and measurable success outcomes; IA-03 remains issue_found |
| MAP-WP-ARCH-001-DEC-002 | Actual cross-domain Provider/Consumer contracts | Teams 01–04 by interface | Contract IDs, Provider/Consumer Tasks, owners, versions, schemas, errors and tests; FE-T02/QA-T02 remain issue_found |
| MAP-WP-ARCH-001-DEC-003 | Model catalogue, provenance and licence validation | Team 02 / qualified licensing owner | Exact model/version source, licence and permitted-use evidence |
| MAP-WP-ARCH-001-DEC-004 | Local runtime, model format, Windows/GPU compatibility and distribution | Team 02 | Technical selection, supported matrix, security review and reproducible tests |
| MAP-WP-ARCH-001-DEC-005 | Pipeline partition manifest, scheduler and stage compatibility | Team 02 | Versioned manifest/schema, stage contract, capacity measurement and recovery tests |
| MAP-WP-ARCH-001-DEC-006 | Compute-node identity, peer authentication, transport and key lifecycle | Team 02 / Safety | Threat review, protocol contract, key lifecycle and security evidence |
| MAP-WP-ARCH-001-DEC-007 | Compute control-plane topology, redundancy and owner-device recovery | Team 02 / project owner | Availability/recovery design, backup ownership and recovery drill |
| MAP-WP-ARCH-001-DEC-008 | Private storage provider, ACL, retention, deletion, scanning and link revocation | Team 03 / privacy owner | Storage contract, authorization tests, data lifecycle policy and incident procedure |
| MAP-WP-ARCH-001-DEC-009 | Blockchain protocol, consensus, finality and upgrade/governance model | Team 04 / project owner | Protocol design, safety analysis, simulation and owner approval |
| MAP-WP-ARCH-001-DEC-010 | Wallet custody, key storage, backup, recovery and signing authority | Team 04 / project owner | Explicit Self-Custody vs Managed decision, threat model and independent review |
| MAP-WP-ARCH-001-DEC-011 | Native coin supply, issuance, fee/reward allocation and 20-year proposal | Team 04 / economic owner | Tokenomics simulation, issuance model, treasury controls and approval |
| MAP-WP-ARCH-001-DEC-012 | Stake, lock-up, validator eligibility, penalty and unbonding rules | Team 04 | Protocol rules, failure/appeal policy and economic simulation |
| MAP-WP-ARCH-001-DEC-013 | Committee selection, randomness, ownership independence, conflicts and replacement | Team 04 / Team 03 identity evidence / governance owner | Auditable selection method, Sybil analysis, capacity proof and two-committee independence evidence |
| MAP-WP-ARCH-001-DEC-014 | Good/Bad Reputation formulas, Popularity Percentage and No Feedback policy | Team 03 / Team 04 where ledger-side | Exact formulas, rounding, event ownership and dispute/appeal policy |
| MAP-WP-ARCH-001-DEC-015 | Payment rails, external-payment evidence, fees, FX, escrow and refund rules | Team 03 / project owner | Payment provider/contract, jurisdiction, reconciliation and fee approval |
| MAP-WP-ARCH-001-DEC-016 | Dispute, Frozen, re-review and final-settlement authority | Teams 03 / 04 / project owner | State-transition authority, evidence ownership and non-duplication tests |
| MAP-WP-ARCH-001-DEC-017 | Data retention, deletion, privacy jurisdiction and legal obligations | Project owner / qualified legal and privacy owners | Jurisdiction-specific analysis, data inventory and approved policy |
| MAP-WP-ARCH-001-DEC-018 | Numeric latency, throughput, availability, resource and recovery targets | Each owning Team / project owner | Representative workloads, test environments, measurements and approved thresholds |
| MAP-WP-ARCH-001-DEC-019 | Monitoring, incident command, emergency powers and operational ownership | Each service owner / project owner | Named authority, escalation, audit, recovery and rollback procedure |

A decision is closed only by owner-backed evidence and an explicit recorded approval. A proposed option, Task completion, passing planning CI or an implementation convenience is not an approval.

---

## 19. Change-impact and regression guidance

This section identifies likely impact paths for future changes. They are architecture-analysis relationships, not confirmed code dependencies.

| Changed element | Directly affected areas to inspect | Likely transitive impact and required revalidation |
|---|---|---|
| Shared application shell/navigation | All global destinations, route context, Top Bar and notification surfaces | Focus, keyboard access, responsive behavior, all route integration and status semantics |
| Model catalogue/version/licence metadata | AI Workspace, local runtime and distributed model selection | Cache/download, provenance, permitted use, stage manifest compatibility and upgrade/rollback |
| Local runtime or model format | AI Workspace, settings, model catalogue and local error states | Windows/GPU support, resource measurements, licensing, model integrity and regression corpus |
| Pipeline manifest or stage assignment | Scheduler, all participating nodes and result correlation | Compatibility, checkpointing, partial failure, reassignments, duplicate work and privacy disclosure |
| Compute-node identity or peer protocol | Admission, scheduling, stage transport and node status | Authentication, authorization, replay, keys, node isolation, recovery and security tests |
| Service/Defined Task schema | Provider configuration and Explore input forms | Validation, prompt trust, order payload, provider compatibility, stored order history and migration |
| Order/payment contract | Orders UI, payment/escrow, compute admission and settlement | Idempotency, unknown outcome, refund/dispute state, fees/FX and duplicate payout tests |
| Delivery manifest/storage/authorization | Provider upload, customer download, order UI and verification evidence | ACLs, revocation, scanning, private link exposure, retention/deletion, integrity and audit |
| Wallet custody or signing | Wallet UI, local key boundary, transactions, staking and recovery | Key backup/restore, unauthorized signing, chain/account compatibility and independent security review |
| Blockchain consensus/finality | Full Nodes, Validators, Explorer and transaction status | Wallet state, payment finality, staking, reward distribution, chain upgrade and reorg handling |
| Verification committee policy | AI Task Verification, order settlement and reward eligibility | Identity/ownership, Sybil resistance, two-committee independence, capacity and appeal tests |
| Settlement or Reputation formulas | Order records, wallet/balances, verifier evidence and accounting | Ledger reconciliation, audit signatures, no-double-payment tests, refund/dispute history and UI interpretation |

### 19.1 Required change procedure

Before modifying an element:

1. identify its stable map ID and source requirement;
2. reverse-trace direct consumers and transitive dependencies;
3. inspect the latest actual contract and ownership record;
4. identify affected data, state, workflow, security and deployment boundaries;
5. identify tests/acceptance criteria that must be re-run;
6. record whether the change alters a public or internal contract and its before/after version;
7. obtain the relevant owner approval;
8. update affected canonical map partitions and Task/contract reconciliation records through the Coordinator-owned process;
9. run the exact regression and compatibility checks;
10. retain the superseded decision/state and evidence in append-only history.

Do not remove a component or contract from the map solely because it appears unused. Verify its consumers, history, deployment and operational references first.

---

## 20. Traceability gaps and explicit limitations

### 20.1 Confirmed gaps

- No actual provider/consumer contract IDs, schemas or versions are recorded for WP-ARCH-001.
- No approved persona and user-needs research baseline was found.
- No product application source/runtime, product tests or platform integration evidence was found in the inspected repository Tree.
- No implementation evidence supports a selected storage provider, blockchain implementation, model runtime, identity system, key store, consensus, telemetry service or database.
- No quantitative performance, reliability, capacity, recovery or availability objective is approved.
- No owner has accepted the potential High/Critical security risk families identified by the Safety review.
- No real committee capacity or independence evidence is available.
- No legal/custody/privacy conclusion is established.

### 20.2 Current versus target state

| Area | Observed current repository state | Source-defined / approved target state |
|---|---|---|
| Windows application | No application source or executable shell found in inspected Tree | Windows-first English desktop product |
| AI Workspace / Explore / Orders / Wallet UI | No implemented pages found | Source-defined product destinations |
| Local inference | No local runtime implementation found | Local model use is a product mode |
| Distributed compute | No node runtime, pipeline scheduler or P2P implementation found | Multi-computer Pipeline Parallelism is the specified baseline |
| Blockchain | No chain core, wallet or node implementation found | Separate blockchain and native-asset system described |
| Contracts | No registered WP-ARCH-001 owned/consumed contract IDs | Versioned provider/consumer contracts required before integration |
| Private delivery | No storage/ACL implementation found | Private delivery with authorization and file-manifest integrity required |
| Security controls | No product control effectiveness verified | Safety/security controls are requirements for future implementation and testing |
| Quality evidence | Repository process CI exists; no product benchmark/runtime tests | Measurable quality verification required by downstream Tasks |

### 20.3 Acceptance hand-back

This baseline supplies the OUT-001 document candidate and records the known gaps. The Project Mapping Engineer does not own final Task acceptance, Graph status, Task Status or shared base-document writes. The Senior Engineer must review the document, reconcile the stale Coordinator integration fields in Task Status with the actual current Candidate/PR integration, decide which acceptance criteria can be accepted, preserve ACC-003 as an issue until real contracts exist, and decide how remaining QA/Safety/persona gaps affect WP-ARCH-001 closure.

---

## 21. Source and evidence index

### 21.1 Canonical Task inputs

| Source | Revision / SHA | Use |
|---|---|---|
| Production/task-decomposition/main-document.md | Version 1.0; Blob 5253d29bd2f70043719777d6335200b498c81ffb | Read-only product requirements and source sections |
| Production/Development/task-catalog.md | Blob 44d2ae5fa81ab3bb48dae2a6ff30a45bd3f4751d | WP-ARCH-001 scope, owner, deliverable and acceptance |
| Production/Development/dependency-graph.json | Blob fb76699684908c8a6774186a709515509c46eee6 | Task ID, direct prerequisite and immutable Task Base state |
| Production/Development/team-registry.json | Blob b76469410497f2204928656c671cfedeedf1a05c | Team/prefix ownership |
| Production/Development/execution-work-breakdown/01-architecture-desktop-and-ai.md | Blob a19bb904b0d75958d592d4b289eabe9cbbd1cab2 | WP-ARCH child packages and architecture responsibilities |
| Production/Development/agents/senior-engineer.md | Blob b6619e69f5d518b9a7091f74a4b0746f250c58d7 | Canonical 81 fixed parameter definitions and role governance |
| Production/Development/agents/project-mapping-engineer.md | Read from Task Base | Mapping scope, evidence and output constraints |
| Production/Development/tools/graph_guard.py | Blob d67cc5f6d6683b8228fbe6c3a1085cb8391059fc | Task status/Graph validation rules |
| Production/Development/tests/test_graph_guard.py | Blob 710065356cd504584e521c4f3ff5e1bae851a729 | Graph Guard test definitions |
| Production/Development/task-status-template.md | Blob 00c81117588deefd40939fa73a7ada4b59afebfc | Canonical Task Status structure |

### 21.2 Role and vision evidence

| Evidence | Blob / revision | Use |
|---|---|---|
| Safety Engineer overall vision | 91f6db75521669911ed83d4dcf9d9cf21272ba54 | Privacy, identity, security-state and risk boundaries |
| Design Engineer overall vision | d4ade0483340158065ae4703388df65295e04484 | Five-color palette, shared shell, breakpoints and DPI baseline |
| UX/Interaction Engineer overall vision | a4f2ad6f6fc153017b43cea12897b580e5c4ff83 | Journey, state, accessibility and interaction principles |
| Project Structure Engineer overall vision | fcc063dc3e4b832aa16b4887e47c50217e9559e2 | Repository/source ownership and shared UI structure |
| Project Mapping Engineer overall vision | 56ed3cdb934a035781d73e35ba07d22b60b1b223 | Mapping evidence, stable identifiers, partitions and change-impact rules |

### 21.3 Current integration and repository evidence

| Evidence | Identity | Scope |
|---|---|---|
| Current main at mapping activation | e0e3cbed1a713b0e9696aa586fd0d5e21d103cca | Coordinator activation record and current Task Status |
| Current main Tree | 3152d180c8de4e41839c7adfc10d81c1da9682ae; 144 entries; truncated=false | Actual repository-state inventory |
| Task Status current-main Blob | dc8f0b9786ca236e49c0140ba02104faf9f605ba | Role activation, outputs, contracts, acceptance and Task lifecycle |
| Coordinator activation PR | PR #20, Head b53dad0e63e8ad5f8f46ba2035be4e514efe04ef, Merge e0e3cbed1a713b0e9696aa586fd0d5e21d103cca | Authorization for one Mapper activation |
| PR CI | Run #62 / ID 46486382473 | Control-plane checks for activation PR |
| Post-merge CI | Run #63 / ID 46486745303 | Exact-merge-SHA control-plane checks |

---

## 22. Glossary

| Term | Meaning in this baseline |
|---|---|
| AI Compute Network | The separate infrastructure that schedules and executes AI model work across participating computers |
| Blockchain Network | The separate ledger/transaction/consensus infrastructure |
| Compute Node | A computer role assigned AI model computation |
| Blockchain Full Node | A node that maintains and validates ledger state |
| Blockchain Validator | A role participating in blockchain consensus |
| AI Task Verification Node | A role reviewing order-linked evidence and signing the prescribed verification result |
| Pipeline Parallelism | Partitioning consecutive model layers/blocks into ordered stages across nodes |
| Tensor Parallelism | A different parallelism technique that divides operations within layers; not the source-specified baseline |
| Defined Task / Service | A provider-defined offering with source-described metadata and customer input requirements |
| Order | A customer request linking service, payment, execution, delivery and later evidence |
| Delivery Manifest | Metadata identifying files, hashes, sizes and private storage reference |
| Project Settlement Record | The source-defined private record tying order/payment/delivery/feedback/verification/reward/settlement evidence together |
| Contract ID | A canonical identifier for an actual owner-backed interface contract; none is registered for this Task |
| Map ID | A stable documentation reference beginning MAP-WP-ARCH-001; not a Task or contract identifier |
| Finality | A chain/protocol-defined state after which a transaction is considered final; exact mechanism remains unknown |

---

## 23. Final architecture position

This revision establishes a source-traceable product context, application-area map, conceptual component ownership, AI-compute and blockchain boundaries, node-role separation, local/distributed execution model, workflow/data/privacy views, quality and failure concerns, and an explicit decision docket.

It does **not** close the real cross-domain contract gap, provide executable product behavior, establish production readiness, resolve owner policy questions or prove security/performance. Those matters remain assigned to the relevant domain Tasks and owner decisions. The next implementation work must use the exact owner-backed contracts and acceptance evidence produced by the corresponding WP-ARCH child and cross-team Tasks, rather than treating this baseline's conceptual interface rows as executable schemas.

**Document conclusion:** candidate architecture baseline produced; contract completeness and final Task acceptance remain with the Senior Engineer/Coordinator and accountable owners.