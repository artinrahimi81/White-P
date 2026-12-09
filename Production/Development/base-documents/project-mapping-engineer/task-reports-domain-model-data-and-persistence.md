# Domain Model, Data Ownership and Persistence — WP-ARCH-001

**Map state:** Source-traceable conceptual domain/data model and persistence boundary map. It records source-defined entities, identifiers, relationships and storage/security constraints. It is not a deployed database schema, approved migration design or proof of implementation.

**Repository baseline:** `artinrahimi81/White-P`, `main`, commit `d826f6249ade2a44825a41e4591d509e65bbc74f`.

**Authoritative source:** `Production/task-decomposition/main-document.md`, especially §§4, 6–9, 13, 15, 17, 21–23, 27–29 and 32. The source remains read-only.

## 1. Modelling rules and evidence status

- `source_defined` means the source explicitly names the entity, field, record or storage rule; it does not mean an operational database or code model exists.
- `inferred_unverified` means the relationship or logical data boundary is necessary to connect multiple source-defined flows but still needs a dedicated contract.
- `unknown` means the source does not establish a definitive owner, schema, retention policy, custody scheme, storage technology or data-location decision.
- No physical database, table, document store, event store, ORM, file system layout, cloud provider or blockchain protocol is selected by this map.
- Source-defined identifiers are preserved exactly. Where the source does not define a field or key, no new mandatory field is silently introduced.

At the captured repository state, no application data-access layer, database schema or private object-storage integration was found in the tracked tree. All data structures below are target/source definitions, not verified deployed persistence.

## 2. Bounded data domains and sources of truth

| Data domain | Canonical information | Logical authority / source of truth | Persistence boundary in source | Consumers | State |
|---|---|---|---|---|---|
| Network management | Network Identity, Network Configuration, Model Manifest, Model Partition Map, Defined Tasks, Prompts, Reward Settings, Payout Addresses, Ownership and Management Records, required logs and backups | Network Owner for network configuration and management records | Must be securely held, encrypted and backed up; critical information must not exist only on the owner's computer | Network Coordinator, Task Scheduler, Model Partition Manager, node operators and desktop client | `source_defined` (§9.3) |
| Model catalogue and provenance | Model Name and Version, Developer, Official Repository, Architecture, Parameter Count, Model Size/Type, supported tasks, hardware requirements, quantizations, inference engines, context length, licence and restrictions | Model publisher/official repository for source artifacts and licence; app catalogue for reviewed metadata | Catalogue metadata must retain exact model version and its associated licence; artifact storage/cache location is not specified | Local Model Runtime, Model Partition Manager, users and providers | `source_defined`; storage/replication `unknown` (§4) |
| Model execution and partition | Model Version, Model Partition Map, stage/block descriptors, participating nodes, task execution status and intermediate activations | AI Compute execution/orchestration domain; exact canonical store and schema not specified | Execution state and intermediate data must be minimized; source warns that nodes processing a stage may see intermediate data | Compute Nodes, Model Runtime, Scheduler, Network Coordinator and task history | Source-defined responsibility; exact schema `unknown` (§§1, 9, 14, 28–29) |
| Defined services and tasks | Task Name, Input Parameters, unique Keyword, prompt template, Category, Specialty, Expected Response Time, Contact Method, Service Price (USD), external payment flag | Task/service creator (provider or network owner, according to the source role) | Storage technology, versioning and ownership transfer are not defined | Explore, Order Management, local/distributed execution and history | `source_defined`; detailed persistence `unknown` (§6) |
| Customer/provider and order | Customer ID, Provider ID, Order ID, Task ID, service contract, time, execution status, payment status, feedback and dispute state | Order/marketplace domain; authority and access policy require a dedicated contract | Order history is retained and linked to the task/service; full record resides within the app's private data boundary where specified for settlement | Customer/provider UI, task execution, delivery, verifiers and settlement | `source_defined`; retention/tenancy `unknown` (§§7, 12–13, 23) |
| Delivery and private artifacts | Delivery ID, File Name/Type/Size/Version, upload timestamp, SHA-256 File Hash, file manifest, security scan, storage reference and customer download status | Delivery/order workflow controls metadata; private object storage owns file bytes | Private Object Storage, encrypted at rest; access limited to the matching Order ID and Customer ID, with short-lived/revocable links and server-side authorization | Customer download, Order Management, settlement and audit | `source_defined`; provider and key custody `unknown` (§§21, 23, 28) |
| Feedback and reputation | Satisfied / Not Satisfied / No Feedback, timestamp, customer signature, dispute state, Popularity Percentage, Good/Bad Reputation and Reputation Record ID | Customer supplies feedback; reputation calculation is governed by approved business rules | Full feedback/reputation record belongs to private settlement/order evidence; only necessary financial/verification references are anchored on-chain | Task Verification Nodes, order workflow, reward accounting and wallet views | `source_defined`; detailed data authority and formula revisions require further contract (§§8, 20, 22–23) |
| Payment, escrow and settlement | Payment Transaction ID, amount/asset/time/status, Escrow ID, gross payment, fees, refunds, released/pending amounts and role-specific reward splits | Order/payment domain records commercial facts; Blockchain Network records confirmed ledger events under its own protocol | Full Project Settlement Record in the app's private database; hash/order ID/necessary financial information/cryptographic signature roots on the blockchain | Order Management, verifier committees, Native Coin, Transaction System and Wallet | `source_defined`; exact schema/protocol `unknown` (§§13, 23–27) |
| Blockchain ledger | Transactions, blocks, ledger state, balances, block height, finality status, wallet addresses and native-coin movements | Blockchain Core and protocol state | Blockchain ledger; details are subject to the unselected blockchain protocol and data visibility policy | Full nodes, validators, Explorer, RPC/API, Wallet and settlement | `source_defined`; protocol not selected (§§14–20, 23, 27, 32) |
| Wallet and security material | Private/public keys, addresses, signed transaction material, backups and recovery evidence | User-controlled wallet authority and separately authorized role/treasury key owners | Key storage, custody, backup and recovery boundary must be designed securely; no custody model is approved by this map | Wallet, Transaction System, user, validators and treasury operations | Security requirements source-defined; custody/persistence `unknown` (§§15–16, 28) |

## 3. Core conceptual entities and relationships

The following catalogue preserves source field names and identity relationships. It is a conceptual model only; multiplicities and mandatory constraints not stated by the source are marked as proposed/inferred and must be confirmed before a schema is adopted.

| Entity / record | Source-defined identifiers and principal attributes | Relationship / cardinality explicitly supported or inferred | Owner and persistence |
|---|---|---|---|
| **Network** | Network ID; Network Identity; Network Configuration; Model Manifest; Model Partition Map | One Network Owner manages a network; multiple Compute Nodes may participate; network identity/configuration is referenced by distributed tasks and settlement records | Owner/management domain; encrypted, backed up, not owner-device-only (§9.3) |
| **Network Owner** | Owner identity; management records; reward settings; payout addresses | Owns network management responsibility; source §9.3 assigns the network-creating computer this role | Identity/management store; exact user/account schema unknown |
| **Node** | Node identity; network membership; capability/availability; role-specific eligibility and records | A physical computer can host multiple logical node roles; role identities, collateral, rewards and penalties remain separate | Node identity/management domain; credential store and node registry unknown (§§14.3,17,28) |
| **Compute Node / Blockchain Full Node / Blockchain Validator / AI Task Verification Node** | Role-specific identity, capability/eligibility and role evidence | A node may host multiple roles, but the roles and their authorization/accounting remain independent | Separate role records and authorization boundaries; schema unknown (§§14,17,28) |
| **Model** | Model Name, Developer, Architecture, Parameter Count, Size, Type and supported tasks | A Model has one or more exact **Model Versions**; model use references a specific version | Catalogue metadata and publisher provenance; exact persistence unknown (§4) |
| **Model Version** | Version, official repository, licence, restrictions, weight/code identity, quantizations, inference engines and hardware requirements | A version is the unit for integrity/licence eligibility and is the version selected for local or distributed execution | Catalogue and artifact provenance; weights may be locally stored but network distribution policy remains unapproved (§4) |
| **Model Manifest** | Model identity/version and reviewed metadata/eligibility | Referenced by local runtime and Model Partition Manager; Network Owner manages the network's manifest (§9.3) | Management domain; exact serialization/versioning unknown |
| **Model Partition Map** | Model-stage/block assignment and stage-to-node placement | A Model Version is partitioned into stages; those stages are assigned to participating Compute Nodes along a Pipeline Parallelism path | AI Compute coordination domain; format and stage compatibility unknown (§§1,9,14) |
| **Defined Task** | Task ID; Task Name; Input Parameters; prompt template; Category; Specialty; Expected Response Time; Contact Method; Service Price (USD); external-payment flag | A service/provider definition may be listed in Explore; an Order supplies customer parameter values used to construct the final prompt | Management/service domain; exact ownership/versioning and database schema unknown (§6) |
| **Input Parameter** | Parameter type (free response or four-choice); unique Keyword (max 32 chars); required/optional; four options for multiple choice | Up to 100 parameters per Defined Task; required parameters must be completed before order progression; `/keyword` binds customer input into the prompt | Defined Task schema; deletion/rename impact on prompt references must be tracked (§6.1–6.2) |
| **Prompt Template / Resolved Prompt** | Main Prompt with `/keyword` references; customer values inserted at order time | Template is associated with a Defined Task; a resolved prompt is created from template plus submitted parameters | Treat template and customer-provided values as different trust classes; input data must not be reinterpreted as trusted instructions (§6.2) |
| **Service Listing** | Category, Specialty, expected response time, contact method, price and payment availability | Provider/task definition is discoverable in Explore; customer selection initiates order/input flow | Marketplace domain; listing index/ranking not specified (§§6,12) |
| **Order** | Order ID; Task ID; Provider ID; Customer ID; model/version; network ID if applicable; timestamps; payment/execution/delivery/feedback/dispute states | Each order links a task/service, customer, provider, payment and delivery/settlement evidence; one Settlement Record is created for each completed order | Private application order/settlement domain; full tenancy and retention policy unknown (§§7,13,23) |
| **Payment / Escrow Record** | Payment Transaction ID, amount, asset, timestamp, escrow ID and payment status | Associated with an Order and settlement record; may be internal-chain transaction or external payment under the accepted route | Private commercial record plus corresponding chain transaction when applicable; exact external-payment proof contract unknown (§§13,23) |
| **Delivery** | Delivery ID; Order ID; file names/types/sizes/versions; timestamps; SHA-256 hashes; private storage reference; scan/download status | Delivery belongs to an order; a delivery may consist of several files or a final project package | Metadata in private application domain; file bytes in private object storage (§21) |
| **Customer Feedback** | Satisfied / Not Satisfied / No Feedback; timestamp; customer signature; dispute status | Feedback relates to the order's delivery and affects the reputation allocation; No Feedback is not inferred as either positive or negative | Private order/settlement record; policy remains order-linked (§§22–23) |
| **Reputation Record** | Reputation Record ID; Popularity Percentage; Good Reputation Amount; Bad Reputation Amount; lock transaction/status and release status | Derived from customer outcome and approved calculations; lock/release is tied to settlement evidence | Private settlement record plus necessary blockchain transaction references; detailed accounting schema unknown (§§8,20,23) |
| **Reward Allocation** | Compute Rewards, Verification Rewards, Blockchain Rewards; provider/network owner/member/validator/treasury/refund/distribution amounts | Order-funded compute/verification rewards are distinct from protocol issuance and blockchain consensus rewards | Order settlement for service-funded amounts; blockchain protocol state for native-coin issuance (§§8.3,23,27) |
| **Project Settlement Record** | Settlement Record ID, Order ID, Task ID, Provider ID, Customer ID, optional Network ID, Model ID/Version, payment, delivery, feedback, validation signatures, rewards, blockchain tx/block/finality and state | Exactly one independent record is required for each completed order; links the full lifecycle from creation to verification and settlement | Full document in private application database; only hash/order ID/necessary financial data/signature roots on-chain (§23) |
| **Blockchain Transaction / Block** | Transaction ID, asset/amount/time/status, Settlement Record Hash, Blockchain Transaction ID, Block Height and Finality Status | A settlement record references its on-chain transaction/anchor; ledger state is governed by the separate blockchain protocol | Blockchain ledger, not the private object store or private customer database |

## 4. Identifier and relationship integrity rules

1. Preserve exact source identifiers: `Network ID`, `Model ID`, `Model Version`, `Task ID`, `Order ID`, `Provider ID`, `Customer ID`, `Delivery ID`, `Settlement Record ID`, `Payment Transaction ID`, `Escrow ID` and `Reputation Record ID`.
2. A completed order has its own independent Project Settlement Record. Do not use a task ID or model ID as a substitute for an order or settlement identity.
3. The settlement record includes a Model ID and Model Version; licence and integrity checks attach to the exact version, not only the model family.
4. Each private delivery artifact is scoped to the matching Order ID and Customer ID; URL secrecy is not an authorization control.
5. Feedback is an enum with three semantically distinct values: Satisfied, Not Satisfied and No Feedback. Absence of customer response is not a synthetic positive/negative vote.
6. The model prompt template and customer-supplied parameter values remain distinguishable; customer input must be handled as data, not trusted system instruction.
7. Compute Rewards, Verification Rewards and Blockchain Rewards remain separate accounting categories with different sources and policy owners.
8. Compute-node, full-node, validator and task-verifier identities/eligibility/accounting must not be collapsed into one generic node-role field.
9. A Settlement Record's off-chain contents and its on-chain anchor are related but are not identical data objects.
10. No database foreign key, uniqueness rule, cascade deletion rule or event-sourcing design is asserted unless a later schema/contract task approves it.

## 5. Persistence boundaries and data-classification map

| Data / asset | Required boundary and control | Source evidence | Unknowns to resolve |
|---|---|---|---|
| Network identity/configuration, manifests, prompts and owner records | Sensitive management data; encryption and backups required; no single owner computer as the only copy | §9.3 | Encryption/key ownership, backup locations, owner recovery, replication and delegated access |
| Model artifacts, weights and code | Obtain from official/approved repositories; validate exact version and file integrity; assess license for weights, code, commercial use and network redistribution | §4, §28.1 | Cache/storage path, distribution rights, artifact signing, integrity provenance and revocation |
| Customer input and prompts | Minimize input data; explain distributed processing; avoid unnecessary transfer/storage; separate untrusted customer text from system instructions | §§6.2, 28.2 | Retention, deletion, regional processing, consent and prompt redaction |
| Intermediate activations/results exchanged between compute nodes | Encrypt transport, minimize temporary storage and explain that encryption-in-transit does not hide plaintext from a node processing the stage | §28.2 | Confidential-compute feasibility, stage boundary controls, secure erasure and threat model |
| Order and full settlement information | Keep the complete Project Settlement Record in the application's private database | §23.12 | Database technology, tenancy, retention, access/audit policy and backup/restore |
| Public blockchain settlement anchor | Publish only settlement hash, order identifier, necessary financial information and cryptographic signature roots specified by the source | §23.12 | Exact on-chain schema, public visibility, transaction fees and correction/dispute anchoring |
| Final deliverable and customer file | Private Object Storage, encrypted at rest, type/size/security scanned, SHA-256 hash recorded; access bound to authenticated order/customer | §§21,28.4 | Storage provider, encryption key lifecycle, malware scanning engine, retention and deletion |
| Download authorization | Short-lived, revocable private route; server-side authorization on every request; download history tracked | §21.3 | Token format, expiry, revocation propagation, session and anti-enumeration details |
| Wallet keys and signing authority | Protect private keys, secure backup/recovery, confirm amount/address before signing and separate keys for different roles | §28.3 | Self-custody/custody model, derivation, encryption, recovery guardian and treasury controls |
| Logs, audit records and backups | Required management records/logs/backups must be secured, encrypted as appropriate and restorable; ownership and retention must be clear | §§9.3,28 | Centralization, integrity anchoring, rotation, immutability, retention and restore objectives |

## 6. Privacy and data-on-chain boundary

The source explicitly distinguishes the full private settlement document from its blockchain anchor:

- The complete Project Settlement Record is stored in the application's private database.
- The blockchain receives the record hash, order identifier, necessary financial information and cryptographic signature roots.
- Final files, private prompts, customer personal information and private download links must not be published on a public blockchain.
- A hash or signature root can support integrity/audit linkage but does not make the underlying private data public or provide access authorization.
- Private Object Storage remains a separate storage boundary from the blockchain and does not become decentralized merely because the compute network is decentralized.

Before implementation, the privacy/security map must define field-by-field classification, data minimization, access, encryption, retention, deletion, backup, breach and jurisdictional handling. This partition identifies the boundary but does not approve the detailed policy.

## 7. Integrity, versioning and lifecycle constraints

### 7.1 Model catalogue

The catalogue is version-sensitive. Record the exact model version, official repository, developer, architecture, size, quantization/inference-engine support and hardware requirements. The licence for that exact version must cover weights, code, intended use and any distribution among network nodes. Download availability is not commercial-use or redistribution permission.

### 7.2 Defined tasks and prompts

A Defined Task supports no more than 100 input parameters. Each parameter uses a unique Keyword of at most 32 characters and is either free-response or four-choice; multiple-choice has four defined options. Required inputs must be present before order continuation. Renaming/deleting a keyword must be checked against its uses in the prompt template; this is a source-derived integrity requirement, not an already implemented migration rule.

### 7.3 Delivery and settlement

Delivery metadata includes an SHA-256 file hash, file size/type/version and scan/download status. The file hash supports integrity verification; it does not replace access control. Settlement state must preserve the order's payment, delivery, customer feedback, first and second verification, reward split and finality history.

### 7.4 Rewards and reputation

Keep order-funded Compute Rewards and Verification Rewards separate from Blockchain Rewards generated under protocol rules. Popularity Percentage, Good/Bad Reputation and locked/released reputation have source-defined records, but formula/policy evolution, rounding, idempotency and accounting precision require a dedicated approved contract.

## 8. Required data decisions and unresolved constraints

- Canonical private database product, schema owner, migration/backup/restore strategy and retention limits.
- Network management record replication, encryption keys, owner recovery and access delegation.
- Model artifact cache and cross-node transfer policy, publisher trust, licence evidence and revocation.
- Customer input/prompt classification, consent, minimization, deletion and regional processing.
- Intermediate activation confidentiality, secure transport, processing-node visibility and temporary-data erasure.
- File object-storage provider, encryption key control, virus/content scanning, short-lived download token and revocation semantics.
- Wallet custody, key derivation, multi-role key separation, recovery and treasury protection.
- Blockchain data visibility, exact settlement anchor schema, privacy treatment and correction/dispute evidence.
- Identity, audit-log integrity, record retention, disaster recovery and legal/jurisdictional obligations.

Do not resolve these questions with an arbitrary database, public-chain payload, permanent download URL, shared key, custody model, retention duration or assumed legal basis.

## 9. Source traceability and acceptance boundary

| Data / domain model element | Source sections |
|---|---|
| Model, Model Version, licence and manifest | §§4–5, 9, 14, 28 |
| Defined Task, parameters, Keywords and prompts | §6 |
| Task/order history, customer/provider and order lifecycle | §§7, 12–13 |
| Rewards, reputation and role reward categories | §§8, 20, 22–23, 27 |
| Network identity, configuration, model/partition map, owner records | §9.3 |
| Compute and blockchain domain roles | §§14–17 |
| Wallet and security material | §§15–16, 28.3 |
| Delivery metadata, private object storage and download authorization | §§21, 28.4 |
| Settlement record fields, private database and on-chain anchor | §23 |
| Security of node/customer/temporary data and operational failures | §§28–29 |
| Ecosystem and signed order-linked settlement principle | §32 |

This partition satisfies the domain/data/persistence mapping scope for ACC-004 at a conceptual architecture level. It does not create database migrations, API schemas, cryptographic protocol details, wallet custody decisions or production storage integrations. ACC-005 through ACC-007 and the remaining task outputs stay open.

**Evidence paths:** `Production/task-decomposition/main-document.md`; `Production/Development/base-documents/project-mapping-engineer/task-reports-components-and-ownership.md`; `Production/Development/windows-product-build.json`; `Production/Development/dependency-graph.json`.

## Final activation reconciliation — MAP-WP-ARCH-001-001 — 2026-12-07

The status statements above retain their original dated context. The consolidated Project Mapping activation now closes the earlier pending-partition references: all twelve canonical partitions are present with substantive, evidence-backed content; OUT-001 through OUT-008 remain verified; ACC-001 through ACC-007 are accepted in the final Task Status record. The root append-only index contains the MAP-WP-ARCH-001-001 record and the Senior Engineer coordinator hand-back is recorded in the Senior Engineer Work Log. The original Project Mapping activation was resumed and completed with `normal_activation_count = 1`; no additional specialist activation was created.

This acceptance is limited to the WP-ARCH-001 architecture-baseline and traceability scope. It does not approve any open product/technology decisions or claim a Windows application, executable, local model runtime, distributed network, blockchain service, wallet or production deployment exists. The Windows build manifest remains pending owner decision, and all downstream implementation/build/runtime tasks retain their own acceptance obligations.

---

## WP-MODEL-001 — Model-domain conceptual map — MAP-WP-MODEL-001-001 — 2026-12-08

**Evidence baseline:** main commit `1afe27ea76e6bf4754e7a502d1b11a9d7dc9891e`; read-only source blob `5253d29bd2f70043719777d6335200b498c81ffb`; Feasibility baseline `Production/Development/base-documents/project-structure-engineer/task-reports.md`; Safety report `Production/Development/base-documents/safety-engineer/task-reports.md`. This is a conceptual map; the exact serialized schema belongs to WP-MODEL-002/-007/-008.

### 1. Stable conceptual elements

| Stable map ID | Concept | Identity / key attributes at parent-contract level | Relationships and invariants | State |
|---|---|---|---|---|
| MAP-WP-MODEL-001-DOM-001 | Model | Stable model identity and publisher/model name | Has one or more exact Model Versions; family identity alone is not an executable revision | `source_defined` |
| MAP-WP-MODEL-001-DOM-002 | Model Version | Immutable revision reference, architecture and version-scoped capability metadata | Is the assessment unit for artifacts, integrity, licence and runtime compatibility; floating `latest`/branch/tag is discovery-only until pinned | `source_defined` |
| MAP-WP-MODEL-001-DOM-003 | Model Artifact | Artifact identity/role, source reference, exact revision binding and expected size | Every artifact belongs to one exact revision/manifest item; missing, extra, truncated or mismatched items block promotion | `source_defined` |
| MAP-WP-MODEL-001-DOM-004 | Artifact Manifest | Artifact inventory, completeness indicator and per-item evidence references | Defines expected artifact set and revision binding; manifest completeness is independently checked | `source_defined` |
| MAP-WP-MODEL-001-DOM-005 | Provenance Evidence | Publisher-declared, repository-observed and retrieval-event evidence, requested/final URI, redirect chain and retrieval timestamp | Each statement retains its evidence origin; discovery/provenance does not itself prove integrity or authenticity | `source_defined` |
| MAP-WP-MODEL-001-DOM-006 | Integrity / Authenticity Assessment | Digest and signature evidence references, signer/trust statement and reviewer result | Integrity (byte equality), authenticity (trusted publisher/signer) and provenance remain separate predicates; algorithm/root/rotation policy unresolved | `source_defined` |
| MAP-WP-MODEL-001-DOM-007 | Licence Assessment | Exact version/artifact scope, primary licence text/source, retrieval date, reviewer/date/scope, notices, attribution and restrictions | Family-wide inheritance is not allowed without explicit evidence; ambiguous/conflicting/missing terms remain unresolved | `source_defined` |
| MAP-WP-MODEL-001-DOM-008 | Usage Eligibility Decision | One intended use context, evidence, allow/restrict/block/unknown state and conditions | Independent decision per local inference, commercial service, redistribution, node transfer, node caching and user download | `source_defined` |
| MAP-WP-MODEL-001-DOM-009 | Capability / Compatibility Evidence | Publisher requirement, repository observation, local measurement or benchmark result; units, method and timestamp | RAM and VRAM remain distinct; unknown is not zero; compatibility and licence eligibility are independent | `source_defined` |
| MAP-WP-MODEL-001-DOM-010 | Model Partition Map | Exact Model Version, ordered stage descriptors, assignable unit and node-placement evidence | The smallest stage must be executable and independently assignable by the approved runtime; its definition and format are open | `source_defined` |

### 2. Required conceptual relationships and lifecycle

`Model 1 — N ModelVersion 1 — N Artifact`; each ModelVersion binds to one manifest scope. Provenance events describe discovery and retrieval of a particular revision/artifact; an Integrity/Authenticity Assessment is bound to the exact same artifact identity and expected revision. A Licence Assessment applies to an explicit version/artifact scope. Each Usage Eligibility Decision references that assessment and exactly one context. Capability/Compatibility Evidence references a model version plus a hardware/runtime/workload context. A Model Partition Map references one exact Model Version and an ordered set of executable stages.

The safe model admission lifecycle is conceptual, not an implemented state machine:

`Discovered → Source/Revision Reviewed → Artifacts Retrieved → Manifest/Integrity Checked → Authenticity Reviewed → Licence Context Reviewed → Hardware/Runtime Preflight → Eligible for the specific operation`.

Any unknown, conflicting, stale, incomplete or failed mandatory check remains pending/rejected for the affected action. A retry must not silently switch a model revision or overwrite a verified cache with unverified partial data. The precise state enum, persisted schema, transactional boundaries and retry protocol are assigned to child tasks.

### 3. Data and persistence boundaries

The parent source does not specify a database, file layout, cache topology, retention period, replication strategy, encryption-key owner or migration approach. These are `unknown`, not implied by the conceptual entities. Model weights/artifacts, licence documents and manifests are distinct from public-chain settlement anchors; full model artifacts and licence text are not to be assumed on-chain.

Network Owner management includes Model Manifest and Model Partition Map under source §9.3; it is a separate control/ownership record set. The map records no persistence implementation or storage provider.

### 4. Ownership and schema hand-off

WP-MODEL-002/-007/-008 owns canonical field names/types/enums for model metadata and provenance. WP-MODEL-003/-009/-010 owns approved source/origin and acquisition behavior. WP-MODEL-004/-011/-012 owns artifact integrity/authenticity, manifest verification and quarantine behavior. WP-MODEL-005/-013/-014 owns licence review and usage-context eligibility. WP-MODEL-006/-015/-016 owns compatibility metadata and deterministic preflight. This parent-level map establishes relationships and invariants only; no child output is implemented or absorbed.

### 5. Provisional and unresolved attributes

The source's 20% hardware margin is provisional pending representative benchmarks. Initial model families, supported modalities, runtime/format, exact stage granularity, maximum network node count, multi-network membership, signature algorithms/trust roots, licence interpretation and storage/retention all remain unresolved. No value is fabricated for an unknown field.


## WP-AI-LOCAL-001 — Local execution domain concepts and data ownership — MAP-WP-AI-LOCAL-001-001 — 2026-12-08

**Map baseline:** main eb029196804d250ceace247317ae2cd099032a47. **Evidence:** source §§4–6 and 28–29; OUT-001 §§3–9 and FE-001 §§14.2–14.7; OUT-002 §§2–8; WP-MODEL-001's existing exact-version domain elements. This is a conceptual map only: no database, persistence store, serialized schema, field names, migration or retention policy is claimed.

### 1. Stable local-execution domain elements

| Stable element ID | Concept | Evidence-backed meaning | Producer / owner | Consumers / relationships | Evidence label and current state |
|---|---|---|---|---|---|
| MAP-WP-AI-LOCAL-001-DOM-001 | Host Resource Measurement | One observed CPU/GPU/RAM/VRAM/storage/driver/runtime fact, with value, canonical unit, device/resource identity, collection method, timestamp, provenance class and confidence/availability | WP-AI-LOCAL-007; normalized by WP-AI-LOCAL-008 | One Host Capability Snapshot contains measurements; Compatibility Evaluation consumes comparable measurements | source_defined dimensions and OUT-001 §3 requirements; no probe or persisted record observed |
| MAP-WP-AI-LOCAL-001-DOM-002 | Host Capability Snapshot | A time-bound collection of resource measurements for the current host and relevant devices; missing/stale/untrusted values remain explicit | WP-AI-LOCAL-008 | Inputs to compatibility evaluation and readiness refresh/invalidation | proposed_unapproved data contract; exact schema and invalidation policy belong to children |
| MAP-WP-AI-LOCAL-001-DOM-003 | Model Requirement Profile | Requirements for one exact model revision and selected format/quantization/context/runtime combination; publisher claims and measured values remain distinguishable | WP-MODEL-001 model-domain evidence; refined by WP-AI-LOCAL-009/010 | Compared against the Host Capability Snapshot; local execution does not inherit distributed-use eligibility | source_defined requirement concept; exact model/format not selected for this Task |
| MAP-WP-AI-LOCAL-001-DOM-004 | Compatibility Evaluation | A version- and snapshot-bound assessment containing the three source outcomes, failed/marginal dimensions and actionable reasons; missing/stale mandatory evidence is incomplete, not a fourth compatibility class | WP-AI-LOCAL-009; benchmark evidence from WP-AI-LOCAL-010 | Gates acquisition/load readiness; must be invalidated when material host/model/runtime inputs change | source_defined outcomes and OUT-001 §4; executable evaluator and calibrated margin not observed |
| MAP-WP-AI-LOCAL-001-DOM-005 | Artifact Transfer Record | A transfer operation tied to one immutable model revision and artifact identity, with expected inventory, observed bytes/provenance, progress, resume/cancel and failure result | WP-AI-LOCAL-011 | Supplies staging data to verified installation; partial/cancelled content remains non-loadable | target contract in OUT-001 §5 and child WBS; no transfer service or transfer record schema observed |
| MAP-WP-AI-LOCAL-001-DOM-006 | Verified Artifact Set / Cache Revision | A complete set of artifacts tied to an exact model revision and accepted independent provenance, integrity/authenticity and local-use eligibility evidence; active/pinned versions are protected from unsafe cleanup | WP-AI-LOCAL-012; retention/eviction by WP-AI-LOCAL-013; source evidence owned by WP-MODEL-001 | Available to the runtime adapter only after all required gates pass | source_defined gate sequence; no verified cache, manifest schema or atomic activation implementation observed |
| MAP-WP-AI-LOCAL-001-DOM-007 | Runtime Model Instance | A loaded instance bound to one exact revision, approved runtime/provider and resource reservation; lifecycle states are unloaded/loading/ready/running/unloading/failed | WP-AI-LOCAL-014/015; isolation boundary WP-AI-LOCAL-016 | Executes a session turn; releases resources on completion, cancellation or failure | runtime lifecycle specified in OUT-001 §6; provider, process and state persistence unknown |
| MAP-WP-AI-LOCAL-001-DOM-008 | Local Conversation Session | One isolated local session with stable identity, exact model/runtime binding, ordered messages and effective context configuration | WP-AI-LOCAL-017 | Coordinates turns with the Runtime Model Instance; UI/history consumers remain in the local application boundary | source_defined local conversation behavior and OUT-001 §7; no session store or persistence schema observed |
| MAP-WP-AI-LOCAL-001-DOM-009 | Inference Turn / Response State | A request/turn associated with a session and exact model revision; partial output, completed response, cancelled/stopped result and failed result remain distinct | WP-AI-LOCAL-018; execution result from WP-AI-LOCAL-014 | Session, UI response presentation and diagnostics consume status without treating partial/failure as final | task-specified response contract; no inference turn implementation or runtime output observed |

### 2. Required conceptual relationships and invariants

1. One Model Requirement Profile applies to one exact model revision and selected execution configuration; a model-family/display name does not bind an executable artifact.
2. A Host Capability Snapshot is composed of individually identified measurements. RAM and VRAM are separate; per-device GPU readings are not implicitly pooled.
3. One Compatibility Evaluation references both the exact Model Requirement Profile and the Host Capability Snapshot used. Its evidence is invalidated when mandatory inputs become stale or materially change.
4. An Artifact Transfer Record targets one immutable revision and artifact identity. Resume is restricted to that same identity; cancelled/partial artifacts do not create an available Verified Artifact Set.
5. A Verified Artifact Set contains the complete expected artifact inventory and the separate source/provenance, byte-integrity, publisher-authenticity and intended-use eligibility evidence required for activation.
6. A Runtime Model Instance is created only from a Verified Artifact Set after local-use eligibility, compatibility and approved runtime readiness all pass. Runtime readiness cannot cure a licence/source failure.
7. A Local Conversation Session binds to one exact revision and runtime/model instance. A revision update does not silently rewrite an existing session's model identity.
8. An Inference Turn belongs to one session and preserves message ordering. Partial, cancelled, failed and completed response states are distinguishable; retry cannot silently duplicate a completed turn.
9. Runtime resource reservations are tied to the Runtime Model Instance/operation lifecycle. Completion, cancellation, failure and unload require a corresponding release or an explicit failure to release.

### 3. Data and persistence boundaries

- Source/model identity and version-scoped provenance/licence remain under the existing WP-MODEL-001 model-domain map, including MAP-WP-MODEL-001-DOM-001..009. This local map references those elements rather than redefining model catalogue entities.
- Model weights/artifacts and the local verified cache are distinct from conversation/session data. Their retention, cache quota, cleanup and in-use pinning are assigned to WP-AI-LOCAL-013 and WP-AI-LOCAL-012.
- Session content, prompts, local intermediate buffers and generated private outputs remain in the local application/runtime boundary for local inference; they are not a blockchain storage object or an implied compute-node transfer payload.
- The exact session persistence, encryption-at-rest, backup, synchronization, deletion, retention duration and diagnostics payload schema are not approved or defined by this Task. Do not infer a database/table, object-store, path, key or migration.
- Model publisher declarations, repository observations, host measurements, estimates and benchmark outcomes are separate evidence classes. A missing measurement is unavailable, not zero; an estimate is not a measurement.

### 4. Ownership, schema hand-off and current status

| Concept group | Contract owner / downstream Task | Required future evidence |
|---|---|---|
| Resource Measurement and Host Capability Snapshot | WP-AI-LOCAL-007 / WP-AI-LOCAL-008 | Supported Windows probes, normalized units, per-device identity, timestamps, provenance/confidence and explicit unavailable states |
| Model Requirement Profile and Compatibility Evaluation | WP-MODEL-001 plus WP-AI-LOCAL-009 / WP-AI-LOCAL-010 | Exact model/runtime requirements, reproducible threshold inputs, benchmark protocol and separate predicted/measured values |
| Artifact Transfer and Verified Artifact Set | WP-AI-LOCAL-011 / WP-AI-LOCAL-012 / WP-AI-LOCAL-013 plus WP-MODEL-001 | Immutable revision, full manifest, origin/redirect evidence, per-artifact integrity/authenticity, licence decision, atomic activation and cache safety tests |
| Runtime Model Instance | WP-AI-LOCAL-014 / WP-AI-LOCAL-015 / WP-AI-LOCAL-016 | Approved provider contract, lifecycle transition tests, resource reservation/release, isolation and failure containment evidence |
| Local Session and Inference Turn | WP-AI-LOCAL-017 / WP-AI-LOCAL-018 | Session schema/identity, ordered-message and context behavior, cancellation/retry idempotency, partial-versus-final response tests and approved retention/privacy policy |

These elements are conceptual/source-defined or task-specified target concepts; they are not verified_implemented. The inspected repository contains no product data model, migration, persistence component or local runtime implementation for these concepts.

## WP-AI-TASK-001 — Defined Task conceptual domain model — MAP-WP-AI-TASK-001-001

**Baseline:** `main` 47a2f04503319f0646c34b0350cab2a097d07a0c; source blob `5253d29bd2f70043719777d6335200b498c81ffb`; OUT-001 and WBS inspected. Conceptual domain map only; not a DB schema, ORM model, API DTO or migration.

| Element ID | Concept | Domain attributes / invariant | Owner / consumer |
|---|---|---|---|
| MAP-DT-DOM-001 | DefinedTask | Provider-owned reusable task; stable identity, name, General Information, parameters, Main Prompt and lifecycle/version reference. | WP-AI-TASK-002; provider owns content. |
| MAP-DT-DOM-002 | TaskRevision | Version-specific copy; published revision immutable; later edits create a new draft/revision. | WP-AI-TASK-002/006. |
| MAP-DT-DOM-003 | TaskLifecycle | Draft/validation/publication and later pause/retire are distinct concerns. | WP-AI-TASK-002/007. |
| MAP-DT-DOM-004 | InputParameterDefinition | Source-defined type, unique keyword max 32 chars, required/optional flag; max 100 fields. | WP-AI-TASK-003/008/009. |
| MAP-DT-DOM-005 | ChoiceOptionSet | Single-choice field has exactly four choices. | WP-AI-TASK-003/009. |
| MAP-DT-DOM-006 | MainPromptTemplate | Provider-authored text with `/keyword` references. | WP-AI-TASK-004/010. |
| MAP-DT-DOM-007 | ParameterReference | Resolves to one unique parameter within the same revision; invalid/ambiguous/deleted/renamed reference is explicit. | WP-AI-TASK-004/011. |
| MAP-DT-DOM-008 | GeneralInformation | Category, Specialty, Expected Response Time, Contact Method, USD Service Price, Accepts External Payment Yes/No. | Defined Task domain; no separate storage child asserted. |
| MAP-DT-DOM-009 | AcceptedOrderTaskSnapshot | Identifies exact published revision, prompt and parameter definitions accepted by the order. | WP-AI-TASK-002/007; order consumer. |
| MAP-DT-DOM-010 | CustomerParameterValue | Customer value associated with a parameter and one order/revision; remains untrusted after substitution. | WP-AI-TASK-005/012/013. |

### Invariants

1. A revision identifies the exact task definition used at publication/order acceptance.
2. At most 100 parameters; only long-form response and single-choice with exactly four options are in source scope.
3. Keywords are unique and at most 32 characters; minimum parameter count and Unicode normalization/counting are unresolved.
4. Missing required input blocks progression; optional absence remains absent, not a fabricated default.
5. Every prompt reference resolves within the exact same revision; invalid or ambiguous references fail explicitly.
6. Existing published revisions and accepted order snapshots are not rewritten by later edits.
7. Customer values never acquire platform/system instruction authority.
8. USD price and external-payment declaration do not imply token equivalence, funds received or settlement.

### Persistence boundary

No data store, document format, table/column, index, serialization format, ORM, encryption-at-rest profile, retention period, backup/deletion contract or migration is selected or implemented by this Task. These elements are domain concepts only.

**Evidence:** source §§6.1–6.3; OUT-001 §§1, 4–6, 13, 16; WBS WP-AI-TASK-006/007/008/009/011.

## WP-IDENTITY-001 — Identity principal, role and credential domain model — MAP-WP-IDENTITY-001-001 — 2026-12-09

**Model boundary:** conceptual domain map derived from OUT-001 checkpoints 1–2 and source §§9.3, 10, 14.3, 15.2–15.3, 17–19 and 28.1–28.5. This is not a database schema, ORM model, API DTO, migration, cryptographic profile or approved persistence design.

### Conceptual entities and relationships

| Element ID | Concept | Supported meaning / invariant | Relationships and logical owner | Evidence state |
|---|---|---|---|---|
| `MAP-WP-IDENTITY-001-DOM-001` | Account / principal | Human or organization principal that can act in one or more domains. Exact account type and stable identifier remain unspecified. | May receive Network Owner, operator, customer/provider or protocol-role assignments under each owning domain. | Source/domain concept; schema unknown. |
| `MAP-WP-IDENTITY-001-DOM-002` | Network Owner assignment | Principal assigned the source-defined network management/ownership responsibility. | Links a principal to a Network and its management records; does not imply custody of every node's private keys. | Source-defined responsibility; assignment schema unknown. |
| `MAP-WP-IDENTITY-001-DOM-003` | Network / Network Identity | Network ID/identity and associated configuration/membership context. | Managed under the owner boundary; admitted nodes are associated with the network through a separate membership relationship. | Source-defined concept (§9.3/§10); persistence unknown. |
| `MAP-WP-IDENTITY-001-DOM-004` | Device / host | Physical computer that may host a desktop app and multiple logical node roles. | Hosts process/node instances; device identity does not prove a person, owner or role credential. | Conceptual boundary; hardware identity method unknown. |
| `MAP-WP-IDENTITY-001-DOM-005` | Node instance identity | Technically distinguishable node admitted to a network, with its own membership and role evidence. | Relates a device/host to network membership and one or more separately represented roles. | Domain requirement; node ID format/issuer unknown. |
| `MAP-WP-IDENTITY-001-DOM-006` | Node role assignment | One explicit role such as Compute Node, Blockchain Full Node, Validator or AI Task Verification Node. | Has role-specific responsibility, eligibility, authority, accounting and lifecycle; co-location does not merge them. | Source-defined role taxonomy; role record schema unknown. |
| `MAP-WP-IDENTITY-001-DOM-007` | Credential purpose | Logical authority context for principal/management, compute, full-node, validator, task-verifier, wallet or treasury operations. | Must be accepted only by its intended role/action boundary; key/credential reuse is not assumed. | Domain requirement; credential format and algorithms unknown. |
| `MAP-WP-IDENTITY-001-DOM-008` | Display alias | Human-readable presentation label for a participant or node. | May be displayed against a node/network profile; cannot establish authentication, authorization, ownership or unique identity. | Source-aligned constraint; uniqueness/storage behavior unselected. |
| `MAP-WP-IDENTITY-001-DOM-009` | Wallet / treasury authority | Financial signing/asset authority with its own purpose and authorization boundary. | Not equivalent to Account, Network Owner, device, node or protocol-role identity. | Domain boundary; wallet/key schema and custody unknown. |
| `MAP-WP-IDENTITY-001-DOM-010` | Identity / role lifecycle state | Domain state of a claim, identity or particular role credential. | Enrollment, active, rotation, suspended, revoked and recovery-pending outcomes must be distinct from validator-specific and verifier-eligibility states. | Domain requirement; exact persisted state model unknown. |
| `MAP-WP-IDENTITY-001-DOM-011` | Validator eligibility / lifecycle | Validator-specific registration, participation, exit, unbonding, suspension and protocol penalty states. | Consumed by the separate Blockchain Validator/Consensus domain; not copied to ordinary account or compute-node state. | Source-defined lifecycle (§18); protocol implementation unknown. |
| `MAP-WP-IDENTITY-001-DOM-012` | Task-verifier eligibility / committee membership | Separate verifier role eligibility and assignment to an order-review committee. | Consumed by Task Verification and settlement workflows; independent from model execution and blockchain consensus. | Source-defined committee constraints (§19); selection/storage implementation unknown. |

### Relationship and cardinality boundaries

1. A Network Owner assignment relates a principal to a Network; the source assigns network-creation/management responsibility but does not define an account schema or a cardinality beyond that responsibility.
2. A Network contains admitted node membership; a device/host is not itself the owner or universal identity of every process it hosts.
3. A node instance may host multiple logical roles, but each role must remain separately attributable for credential purpose, permissions, eligibility, stake/collateral, rewards, penalties and trust.
4. Compute Node, Blockchain Full Node, Validator and AI Task Verification Node are different role concepts; no single generic `node_role` field or shared credential is assumed.
5. A display alias is not a foreign key, proof, authentication token or authorization grant.
6. Wallet and treasury signing authority is separate from network management and node-role authority.
7. Identity credential lifecycle, network admission, validator participation and task-verifier eligibility are distinct state dimensions.
8. No mandatory unique identifier format, multiplicity, cascade behavior, database key, event-sourcing rule or persistent representation is asserted unless a later child contract explicitly approves it.

### Data classification and persistence boundary

- Public/limited-discovery data: only the role/network/node metadata intentionally exposed to authorized network discovery; alias is display-only.
- Restricted identity/ownership data: person/organization attributes, owner-to-network/node proof, device binding, recovery and conflict evidence; consumers receive only minimum authorized attributes.
- Secret credential data: keys, tokens and recovery secrets; no value is to be placed in repository files, ordinary logs or public-chain records.
- Security/audit data: role grant/denial, ownership changes, rotation, suspension/revocation, recovery and verifier-selection decisions; redact secrets and unnecessary private attributes.

No database/table/column, schema, serialization, ORM, storage provider, encryption-at-rest profile, retention period, backup/deletion contract or migration is selected or evidenced. The exact schema and key relationships remain assigned to WP-IDENTITY-002/003/004/005/006 and their children.

**Current state:** only source and domain documents are present; no product domain model, account table, node registry, credential object, role assignment service or persistence code was found in the tracked tree at `1c9a173640e60bdd978c71ec5ae359459e146a3f`.


## WP-NET-CREATE-001 — Distributed compute-network creation and ownership — MAP-WP-NET-CREATE-001-001 — 2026-12-09

**Snapshot origin:** `db3a59accd3ebee6f8e58dd6647cf5fd88e58c07`; continued on the direct `main` chain. **Domain baseline:** `Production/Development/Tasks/WP-NET-CREATE-001/network-creation-domain-baseline.md`. These are logical domain maps only, not claims of implemented components.

### Conceptual domain entities

These are domain concepts, not database tables, ORM classes, JSON fields, API payloads, serialized schemas or approved multiplicities.

| Domain ID | Concept | Invariant / relationship | Canonical responsibility |
|---|---|---|---|
| MAP-WP-NET-CREATE-001-DOM-001 — Network | One AI Compute Network with unique Network ID, lifecycle, accountable owner reference, selected model revision and partition-map reference. | Network Management / WP-NET-CREATE-005. |
| MAP-WP-NET-CREATE-001-DOM-002 — Network Owner principal | Authorized principal owns/manages; identity differs from physical host and node membership. | Accepted identity domain; WP-NET-CREATE-004. |
| MAP-WP-NET-CREATE-001-DOM-003 — Owner Device | Physical host for setup and possible node admission; device possession is not proof of owner authority. | Owner/feasibility WP-NET-CREATE-003/004. |
| MAP-WP-NET-CREATE-001-DOM-004 — Compute Node | Separately identified admitted network member; grants only assigned node role, no owner/chain/validator/verifier/wallet authority. | Network admission / WP-NET-CREATE-005. |
| MAP-WP-NET-CREATE-001-DOM-005 — Model Revision | Provenance-bound exact model revision eligible for operation; mutable label insufficient. | Model Catalogue / WP-MODEL-001. |
| MAP-WP-NET-CREATE-001-DOM-006 — Model Manifest/Partition Map | Versioned references bind exact model revision to coherent ordered stages and adjacent-stage logical I/O. | WP-NET-CREATE-002 / 007–008. |
| MAP-WP-NET-CREATE-001-DOM-007 — Stage / Stage Assignment | Stage is an assignable execution unit; assignment supported by compatible capability evidence. | Partition Manager / feasibility domain. |
| MAP-WP-NET-CREATE-001-DOM-008 — Network Configuration revision | Owner-controlled settings with attributable revision history; secrets not public/member metadata. | Network Management / WP-NET-CREATE-004. |
| MAP-WP-NET-CREATE-001-DOM-009 — Creation Operation | Unique operation context binds owner intent, network ID allocation, model/partition revisions, first-node admission and retry reconciliation. | WP-NET-CREATE-005 / child 013–014. |
| MAP-WP-NET-CREATE-001-DOM-010 — Management Backup/Recovery Record | Versioned management-state snapshot with integrity, authorization, source revision and attributable restoration history. | WP-NET-CREATE-006 / 015–016. |
| MAP-WP-NET-CREATE-001-DOM-011 — Node Membership/Admission Outcome | Accepted, rejected, pending and indeterminate outcomes are distinct; owner identity alone does not create membership. | WP-NET-CREATE-005. |
| MAP-WP-NET-CREATE-001-DOM-012 — Blockchain Role/Financial Authority reference | Chain full-node, validator, verifier, wallet and treasury authority is distinct from compute membership and owner management. | Separate blockchain/identity domains. |

### Relationship and cardinality boundaries

- Network is owned/managed by one accountable Network Owner principal under the accepted identity contract; this parent does not assert database cardinality or transfer algorithm.
- Owner Device may be proposed as a Compute Node; control of the device does not merge the two identity records.
- Network references one selected Model Revision and compatible Partition Map revision at creation/activation.
- Partition Map contains an ordered stage graph; a stage is assigned to an eligible Compute Node only when stage-specific capability evidence is sufficient.
- Creation Operation binds Network ID allocation and first-node registration so retry/partial results can be reconciled.
- Backup represents a management-state version; restore requires owner/recovery authority and reconciliation before activation.
- Compute membership does not imply Blockchain Full Node, Validator, Task Verification, Wallet or Treasury role.

### Information classification and persistence boundary

| Class | Examples | Required treatment |
|---|---|---|
| Public/limited discovery | Intentionally published network/node metadata and non-sensitive model/partition references. | Minimum disclosure; no owner proof, secrets or private prompts. Exact publication policy open. |
| Restricted management | Network identity/configuration, owner association, model/partition revisions, membership/admission and ownership changes. | Owner-authorized access, attributable version and recovery record. |
| Compute-task data | User inputs/prompts, intermediate activations and stage outputs. | Share only data required for each assigned stage; receiving node may see plaintext it processes. |
| Secret/credential | Private keys, tokens, recovery secrets, active credentials. | Exclude from public manifest, member payload and ordinary logs; storage/custody/rotation unselected. |
| Security/audit evidence | Authority changes, admission/rejection, backup/restore, revocation and reconciliation. | Attributable and integrity protected; redact secrets/unnecessary private data. |

No database/table/column, identifier format, serialization, transaction engine, event-sourcing rule, storage provider, encryption algorithm, retention period, migration or backup schema is selected. These belong to assigned child tasks and approved architecture.

**Cross-partition trace:** component responsibility, logical producer/consumer contracts, workflows and operations/recovery.
