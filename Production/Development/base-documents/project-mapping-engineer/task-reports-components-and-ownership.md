# Components and Ownership — WHITE-P

> Current authority: this file is one of the canonical Project Mapping partitions indexed by `task-reports.md`. Its stable MAP identifiers are documentation references. This partition is the current map view for its subject; no separate project-wide architecture document is required.


## Historical map update MAP-WP-ARCH-001-001 — stable origin identifier retained
- Historical provenance: initial project-wide mapping pass; see the append-only root report.
- Task Base: 01df7fc76be4bb6801b38649033830ee6a94ce48
- Current architecture authority: the twelve canonical Project Mapping partitions indexed by task-reports.md.
- Candidate: 4e56479a31a72becd2c1b6d747f9023b4c841b39

## Ownership semantics

The components below are logical responsibility areas derived from the source, Catalog and Team Registry. A named Team is an expected domain owner, not proof that a source module, API, service or Contract already exists. UI ownership and authoritative data/behavior ownership must remain distinct.

## Component registry

| Map ID | Logical component | Responsibility | Expected owner | State |
|---|---|---|---|---|
| MAP-WP-ARCH-001-CMP-001 | Windows Desktop Application | User-facing product entry and lifecycle | Team 01 | approved_planned |
| MAP-WP-ARCH-001-CMP-002 | Shared Application Shell | Shared window frame, navigation and top-bar context | Team 01 | approved_planned |
| MAP-WP-ARCH-001-CMP-003 | AI Workspace UI | Local inference, network create/join and AI task presentation | Team 01 UI; Team 02 capability | approved_planned |
| MAP-WP-ARCH-001-CMP-004 | Explore UI | Service discovery, search/filter and details | Team 01 UI; Team 03 capability | approved_planned |
| MAP-WP-ARCH-001-CMP-005 | Orders & Deliveries UI | Order, delivery, feedback and dispute presentation | Team 01 UI; Team 03 capability | approved_planned |
| MAP-WP-ARCH-001-CMP-006 | Blockchain & Wallet UI | Wallet, transactions, validator and verification views | Team 01 UI; Team 04 capability | approved_planned |
| MAP-WP-ARCH-001-CMP-007 | Settings UI | Account, security, privacy, notification and application preferences | Team 01 UI; underlying owner varies | approved_planned |
| MAP-WP-ARCH-001-CMP-008 | Model Catalogue and Licence Metadata | Exact model/version metadata and licensing/provenance information | Team 02 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-009 | Local Model Runtime | Local model load and inference execution | Team 02 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-010 | Compute Network Control Plane | Network identity/configuration, node admission, scheduling and management state | Team 02 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-011 | Model Partition Manager | Maps ordered model layers/blocks to pipeline stages | Team 02 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-012 | Distributed Model Runtime | Executes assigned stages and transfers intermediate results | Team 02 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-013 | Compute Node | Participates in AI computation under a node identity | Team 02 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-014 | Backup Node Management | Handles backup-node capability and failure continuity | Team 02 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-015 | Service / Defined Task Domain | Provider-defined offering and customer input boundary | Team 03 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-016 | Identity and Account Domain | User identity and authorization for platform workflows | Team 03 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-017 | Marketplace and Order Domain | Service listing, customer request, order lifecycle and payment coordination | Team 03 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-018 | Private Delivery Domain | File manifest, protected storage reference and customer authorization | Team 03 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-019 | Blockchain Core and P2P | Ledger, blocks, peer communication and protocol state | Team 04 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-020 | Transaction and Consensus Domain | Transaction validation, consensus and finality rules | Team 04 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-021 | Native Asset and Wallet Domain | Addresses, key lifecycle, signing, balances and recovery | Team 04 expected; custody decision by owner | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-022 | Blockchain Full Node | Maintains and validates ledger state | Team 04 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-023 | Blockchain Validator | Participates in consensus under a separate role identity | Team 04 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-024 | AI Task Verification Domain | Reviews order-linked evidence and signs a verification result | Team 04 expected; evidence originates in Team 03 | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-025 | Reputation and Settlement Domain | Settlement record, Reputation allocation, reward/fee accounting | Team 03 and Team 04 boundary; split unresolved | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-026 | Explorer and Read-facing Chain Data | Exposes chain/transaction and validator information | Team 04 expected | source_defined / unknown implementation |

## Team boundary summary

| Team | Expected responsibility | Explicit non-ownership boundary |
|---|---|---|
| Team 01 — Application & UX | Application shell, Windows lifecycle, navigation, UI state and user journeys | Does not define compute runtime, platform payment/data services or blockchain protocol internals |
| Team 02 — AI & Distributed Computing | Model provenance, local execution, compute nodes, Pipeline Parallelism, scheduling, node communication and compute recovery | Does not own account/payment/settlement policy or blockchain consensus |
| Team 03 — Platform & Marketplace | Identity/account, service discovery, defined tasks, orders, payment coordination, private delivery, feedback and platform Reputation workflows | Does not own model runtime or blockchain consensus/validator internals |
| Team 04 — Blockchain & Financial Infrastructure | Blockchain core/P2P, transactions, consensus, wallet/asset, Full Nodes, Validators, AI Task Verification and chain-side reward/settlement | Does not own application navigation, compute scheduling or customer-facing order policy |

## Shared-capability rule

A UI component may present a status or action without owning the authoritative state. The domain owner must provide the source of truth and a real contract before the application depends on it. No shared database, event bus, global authorization service, notification service or audit log is assumed.

## Evidence and limits

Source §§1–3, 9–20 and 21–29; Team Registry Blob b76469410497f2204928656c671cfedeedf1a05c; the Project Mapping partitions §6. No product modules, source symbols or deployed services were present in the inspected current-main Tree; this is a logical ownership catalogue only.
