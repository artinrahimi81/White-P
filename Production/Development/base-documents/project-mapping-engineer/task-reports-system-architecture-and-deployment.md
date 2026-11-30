# System Architecture and Deployment — WHITE-P

> Current authority: this file is one of the canonical Project Mapping partitions indexed by `task-reports.md`. Its stable MAP identifiers are documentation references. This partition is the current map view for its subject; no separate project-wide architecture document is required.


## Historical map update MAP-WP-ARCH-001-001 — stable origin identifier retained
- Historical provenance: initial project-wide mapping pass; see the append-only root report.
- Task Base: 01df7fc76be4bb6801b38649033830ee6a94ce48
- Current architecture authority: the twelve canonical Project Mapping partitions indexed by task-reports.md.
- Candidate: 4e56479a31a72becd2c1b6d747f9023b4c841b39

## Logical system context

WHITE-P is specified as a Windows desktop product connecting users to distinct domain capabilities. The AI Compute Network executes local or distributed model work. A separate Blockchain Network provides ledger/transaction/consensus and related financial capabilities. Marketplace, orders, private delivery and identity responsibilities are distinct platform concerns.

These are logical boundaries, not evidence of deployed services, containers or processes.

## Logical system boundary register

| Stable boundary ID | Boundary | Inside the logical product scope | External or unresolved boundary |
|---|---|---|---|
| MAP-WP-ARCH-001-BND-001 | Desktop application | Windows application shell, navigation, workspace views and user-facing orchestration | Windows OS, drivers and system services |
| MAP-WP-ARCH-001-BND-002 | Local AI execution | Local model selection and invocation experience; a local runtime is required by the target | Exact runtime, framework, model format and GPU integration |
| MAP-WP-ARCH-001-BND-003 | Distributed AI compute | Network participation, node/stage responsibilities and pipeline execution concepts | Actual peer transport, scheduler implementation, node runtime and coordinator deployment |
| MAP-WP-ARCH-001-BND-004 | Marketplace and platform workflows | Service discovery, task definitions, order/user-facing delivery and feedback journeys | Concrete identity, payment, order and storage services/contracts |
| MAP-WP-ARCH-001-BND-005 | Blockchain | Ledger, transaction, consensus, native coin, wallet, validator and explorer concepts | Selected blockchain implementation, protocol, consensus and RPC |
| MAP-WP-ARCH-001-BND-006 | Private data and delivery | Private order data, delivery manifests and access-controlled download experience | Actual private storage provider, ACL implementation, retention and deletion service |
| MAP-WP-ARCH-001-BND-007 | Governance and legal operation | Owner decisions, protocol governance and approval gates | Jurisdiction-specific legal, custody, payment and data-protection conclusions |

These boundary IDs remain stable documentation identifiers. Their presence does not establish a deployed component or an API/Contract ID.

## Two related but independent networks

**AI Compute Network.** The source names Compute Nodes, Model Runtime, Model Partition Manager, Task Scheduler, Node Discovery, Network Coordinator, Backup Node Manager and Task Verification System. These are source-defined responsibilities. The implementation may later divide them into processes, modules or services, but that physical separation is not established by this map.

**Blockchain Network.** The source names Blockchain Core, P2P Network, Transaction System, Consensus Mechanism, Blockchain Validators, Native Coin, Wallet, Explorer, RPC/API and Network Governance. These responsibilities are separate from AI model execution.

The following role/authority distinctions are mandatory:
- Compute Node ≠ Blockchain Full Node.
- Blockchain Full Node ≠ Blockchain Validator.
- Blockchain Validator ≠ AI Task Verification Node.
- AI Task Verification ≠ model-output correctness verification.
- Compute-network membership ≠ blockchain-validator authorization.
- One physical computer may host multiple roles only where supported, while identities, keys, privileges, eligibility, stake and reward accounting remain separate.

## System-context exclusions

The source does not establish a single global database, shared identity service, single trust domain, API gateway, microservice deployment, central cloud, selected P2P implementation or an always-online requirement for local inference. These cannot be mapped as implemented components.

## Logical container / subsystem view

| Map ID | Logical subsystem | Responsibility | Expected owner | Evidence state |
|---|---|---|---|---|
| MAP-WP-ARCH-001-CNT-001 | Windows Desktop Application | Application entry, shell and user-facing orchestration | Team 01 | approved_planned |
| MAP-WP-ARCH-001-CNT-002 | Local AI Execution | Local model load and inference | Team 02 | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CNT-003 | AI Compute Control Plane | Network identity/configuration, node admission, stage mapping and task scheduling | Team 02 | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CNT-004 | Distributed Model Execution | Pipeline stage execution and intermediate-data transfer | Team 02 | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CNT-005 | Platform and Marketplace | Service discovery, task definition, identity, orders, feedback and delivery coordination | Team 03 | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CNT-006 | Blockchain Infrastructure | Ledger, transaction, consensus, wallet and chain nodes | Team 04 | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CNT-007 | AI Task Verification and Settlement | Order-linked evidence review, committee result and settlement boundaries | Team 04 with Team 03 data origin | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CNT-008 | Private Data / Delivery | Private files, manifests, access control and retention | Team 03 expected | source_defined / unknown implementation |

## Physical deployment status

No product deployment topology was observed in the inspected repository Tree. The following are unknown and must not be inferred:
- whether a capability is an in-process module, separate process, service or remote API;
- whether the application uses a local database, remote store or both;
- whether the AI control plane is owner-hosted, peer-hosted or centrally managed;
- which peer transport, RPC, message protocol or container technology is selected;
- where blockchain nodes, wallet key stores, private delivery storage or telemetry run;
- what operating-system and GPU/runtime compatibility envelope is supported.

## Trust and deployment boundaries

The Windows application, local model runtime, remote compute peers, platform services, private storage and blockchain peers are different trust zones. A physical host may run multiple roles, but role identity and authorization remain separate. A deployment view must be updated only when actual modules/processes/configuration and their deployment evidence exist.

## Deployment/operations evidence requirements

A future implementation map must identify:
1. executable/process/service name and actual repository path;
2. owning Task and Team;
3. runtime/OS/version/configuration;
4. network exposure and trust boundary;
5. data store and authoritative writer;
6. secrets/key boundary;
7. health, logs, metrics and recovery owner;
8. deployment and rollback evidence.

## Evidence state

This partition is source_defined / approved_planned, not verified_implemented. Related current views are [System Context and Stakeholders](task-reports-system-context-and-stakeholders.md), [Components and Ownership](task-reports-components-and-ownership.md), [Domain Model, Data and Persistence](task-reports-domain-model-data-and-persistence.md), and [Operations, Observability and Recovery](task-reports-operations-observability-and-recovery.md). The inspected Tree contains no product application, local runtime, node runtime, blockchain core, private storage or deployment configuration.


## Architecture vocabulary

| Term | Meaning in this map |
|---|---|
| AI Compute Network | Separate infrastructure that schedules and executes AI model work across participating computers |
| Blockchain Network | Separate ledger, transaction and consensus infrastructure |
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
| Contract ID | Canonical identifier for an actual owner-backed interface contract; the historical mapping snapshot had none registered |
| Map ID | Stable documentation reference; not a Task ID or Contract ID |
| Finality | A chain/protocol-defined state after which a transaction is considered final; the exact mechanism remains unknown |

