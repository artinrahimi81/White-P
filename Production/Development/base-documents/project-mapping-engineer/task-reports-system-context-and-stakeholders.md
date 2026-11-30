# System Context and Stakeholders — WHITE-P

> Current authority: this file is one of the canonical Project Mapping partitions indexed by `task-reports.md`. Its stable MAP identifiers are documentation references. This partition is the current map view for its subject; no separate project-wide architecture document is required.


## Historical map update MAP-WP-ARCH-001-001 — stable origin identifier retained
- Historical provenance: initial project-wide mapping pass; see the append-only root report.
- Inspected Task Base: 01df7fc76be4bb6801b38649033830ee6a94ce48
- Current architecture authority: the twelve canonical Project Mapping partitions indexed by task-reports.md.
- Candidate: 4e56479a31a72becd2c1b6d747f9023b4c841b39
- State: source-derived / approved-planned context; not an implemented topology

## Product purpose and system boundary

The source describes a Windows-first English desktop product for local model use and distributed AI computation over participating computers. A separate blockchain network supports ledger, transaction, wallet, validator, reward, verification and settlement concerns. The networks are related at selected business boundaries but do not share one identity, consensus or execution authority.

The application is the user-facing boundary. Windows, model repositories, external payment rails, private storage providers and participating computers are external or separately owned dependencies unless a later Task proves otherwise.

## Context relationships

| Context element | Interaction with WHITE-P | Evidence state |
|---|---|---|
| Customer / Provider / Network Owner | Use desktop journeys for models, services, networks, orders, delivery and wallet | source_defined |
| Windows desktop application | Presents product areas and consumes owned domain capabilities | approved_planned |
| Model sources / weights | Supply exact model/version and licence/provenance information | source_defined; provider unknown |
| AI Compute Network | Executes local or distributed model work; distributed baseline is Pipeline Parallelism | source_defined; runtime unknown |
| Blockchain Network | Maintains ledger/transactions and blockchain roles | source_defined; protocol unknown |
| Private delivery/storage | Holds order-linked output files and controlled access references | source_defined; service/provider unknown |
| External payment infrastructure | May provide payment evidence/rails | unknown; no provider contract registered |

## Stakeholder and actor catalogue

| Map ID | Actor | Responsibility | Authority boundary |
|---|---|---|---|
| MAP-WP-ARCH-001-ACT-001 | Application user | Operates the desktop application | Specific permissions depend on real identity/domain contracts |
| MAP-WP-ARCH-001-ACT-002 | Customer | Discovers a service, submits inputs, receives delivery and provides feedback | Customer input is untrusted data; dissatisfaction is not proof of misconduct |
| MAP-WP-ARCH-001-ACT-003 | Service Provider | Defines services/tasks and handles incoming orders/delivery | Provider instructions are separate from customer values |
| MAP-WP-ARCH-001-ACT-004 | Network Owner | Creates/configures an AI compute network and manages admission | Owner authority is not compute-member or validator authority |
| MAP-WP-ARCH-001-ACT-005 | Compute Node / Member | Executes an assigned model stage | No automatic owner, wallet, validator or verification privilege |
| MAP-WP-ARCH-001-ACT-006 | Blockchain Full Node | Maintains and validates ledger state | Does not automatically become a validator |
| MAP-WP-ARCH-001-ACT-007 | Blockchain Validator | Participates in consensus | Does not become an AI task verifier by role name |
| MAP-WP-ARCH-001-ACT-008 | AI Task Verification Node | Reviews order-linked evidence and signs a verification result | Not a model-output correctness oracle or consensus validator |
| MAP-WP-ARCH-001-ACT-009 | Verification committee member | Participates in source-defined review stages | Independence depends on actual ownership/eligibility, not aliases |
| MAP-WP-ARCH-001-ACT-010 | Model publisher/repository | Supplies model artifacts and licence/version information | Exact model version and intended use require validation |

## Stakeholder concerns

1. Users must understand whether a task runs locally or shares intermediate data with participating compute nodes.
2. Compute membership, blockchain full-node operation, validator status and AI task verification must remain separate.
3. Users must distinguish application status from authoritative order, payment, delivery and chain state.
4. Private prompts, customer data, files, keys and private links must not become public-chain payloads.
5. Every future integration must identify the actual provider, consumer, owner, version and evidence.

## Open stakeholder-research gap

The source does not supply validated personas, per-persona needs or measurable success criteria. IA-03 remains issue_found. The actor catalogue is source-derived and is not presented as user research.

## Evidence and limits

- Source: Production/task-decomposition/main-document.md v1.0, especially §§1–3, 14, 17, 29 and 32; Blob 5253d29bd2f70043719777d6335200b498c81ffb.
- Historical source snapshot: immutable Base 01df7fc76be4bb6801b38649033830ee6a94ce48.
- Current architecture context: this partition; [System Architecture and Deployment](task-reports-system-architecture-and-deployment.md); and [Components and Ownership](task-reports-components-and-ownership.md).
- No deployed application, external provider or runtime interaction was observed. This partition describes source-defined context and approved planning only.
