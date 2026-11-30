# Operations, Observability and Recovery — WHITE-P

> Current authority: this file is one of the canonical Project Mapping partitions indexed by `task-reports.md`. Its stable MAP identifiers are documentation references. This partition is the current map view for its subject; no separate project-wide architecture document is required.


## Historical map update MAP-WP-ARCH-001-001 — stable origin identifier retained
- Historical provenance: initial project-wide mapping pass; see the append-only root report.
- Task Base: 01df7fc76be4bb6801b38649033830ee6a94ce48
- Current architecture authority: the twelve canonical Project Mapping partitions indexed by task-reports.md.
- Candidate: 4e56479a31a72becd2c1b6d747f9023b4c841b39

## Operational architecture status

No product runtime, deployment configuration, observability backend, health endpoint, logging service, backup system or operational runbook was observed in the inspected repository Tree. The sections below are requirements and ownership questions, not operational capabilities.

## Quality attributes requiring measurable acceptance

| Attribute | Concern | Evidence required later | Expected owner |
|---|---|---|---|
| Latency | Distributed stages add remote round trips; local and distributed modes differ | Per-stage and end-to-end measurements with model/hardware/network context | Team 02 |
| Throughput | Workload, model size, stage balance and hardware heterogeneity affect throughput | Reproducible workload and resource profile | Team 02 |
| Availability | Local runtime, compute network, platform services and chain fail independently | Separate availability measurement per domain | Each Team |
| Integrity | Model provenance, stage outputs, file hashes, signatures and settlement records require correlation | Hash/version consistency, duplicate detection and reconciliation tests | Teams 02–04 |
| Confidentiality | Prompts, intermediate data, private files, keys and logs cross trust boundaries | Negative authorization and data-visibility tests | Teams 02–04 |
| Resource utilization | CPU/GPU, RAM/VRAM, disk and network resources vary by host | Reproducible measurements and compatibility envelope | Team 02 |
| Recovery | Node loss, interrupted transfer, owner-device loss and payment uncertainty differ | Fault injection, checkpoint and no-duplicate-effect evidence | Responsible domain |
| Compatibility | Windows, scaling, GPU/driver, model and runtime versions interact | Supported configuration matrix and regression results | Teams 01 / 02 |
| Observability | Cross-domain diagnosis must not expose sensitive input or secrets | Correlation/redaction tests and approved schemas | Each service owner |
| Maintainability | Shared contracts and central UI foundations can create broad impact | Versioned contract tests and change-impact coverage | All Teams |

No numeric SLA, throughput, capacity, recovery time or availability threshold is approved in the current Project Mapping set.

## Windows verification constraints

The Design baseline requires checks at logical viewport sizes 1024×768, 1280×720, 1366×768, 1920×1080, 2560×1440 and 3440×1440, with representative Windows scaling at 100%, 125%, 150% and 200%, including resize, maximize/restore and snapped-window states. The 800×600 size is a recommended usable-window target, not permission to clip content below it.

## Failure and recovery register

| Failure | Safe behavior requirement | Owner / evidence needed |
|---|---|---|
| Model/version missing or incompatible | Block or explain unsupported selection | Team 02 provenance/compatibility contract |
| Local runtime unavailable | Show local unavailability; do not silently imply distributed execution | Team 02 runtime behavior |
| Compute node disappears | Do not present partial output as complete; preserve correlated recovery state | Team 02 checkpoint/reassignment design |
| Network partition | Distinguish network unavailable from local inference readiness | Team 02 control-plane recovery |
| Peer authentication or integrity fails | Reject affected peer/message and record safe failure | Team 02/04 identity and protocol |
| Verification capacity insufficient | Keep order Pending Verification; do not fabricate quorum | Team 04 selection/capacity proof |
| Private-file authorization fails | Deny access without disclosing another order/file | Team 03 storage/ACL tests |
| Wallet broadcast outcome unknown | Reconcile before retry | Team 04 transaction/finality contract |
| Settlement disputed | Hold only under approved authority; prevent duplicate payment | Teams 03/04 and owner |
| Owner device or data store lost | Restore only from integrity-verified, restricted backup | Domain owner and recovery drill |
| Application/model artifact integrity mismatch | Prevent unverified activation | Team 01 UX / Team 02 provenance controls |

## Operational ownership questions

The final incident commander, credential-revocation authority, node-isolation authority, settlement hold/freeze authority, wallet recovery owner, backup operator and emergency-stop authority are not fully assigned. No component receives administrative power merely because it appears in the architecture map.

## Evidence boundary

This current operations/quality/failure partition; Safety and Feasibility Work Logs. Related system boundaries are in [system-architecture-and-deployment](task-reports-system-architecture-and-deployment.md). No operational test or runbook was executed. This partition records future evidence requirements only.
