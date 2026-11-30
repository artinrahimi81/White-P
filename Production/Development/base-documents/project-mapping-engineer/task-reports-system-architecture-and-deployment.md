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

This partition is source_defined / approved_planned, not verified_implemented. the Project Mapping partitions Sections 4, 6–7 and 14–17 define the logical decomposition and explicitly report that the inspected Tree contains no product application, local runtime, node runtime, blockchain core, private storage or deployment configuration.
