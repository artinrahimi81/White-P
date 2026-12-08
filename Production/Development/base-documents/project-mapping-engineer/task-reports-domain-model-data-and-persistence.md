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
