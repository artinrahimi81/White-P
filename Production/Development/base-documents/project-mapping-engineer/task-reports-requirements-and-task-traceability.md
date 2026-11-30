# Requirements and Task Traceability — WHITE-P

> Current authority: this file is one of the canonical Project Mapping partitions indexed by `task-reports.md`. Its stable MAP identifiers are documentation references. This partition is the current map view for its subject; no separate project-wide architecture document is required.


## Historical map update MAP-WP-ARCH-001-001 — stable origin identifier retained
- Historical provenance: initial project-wide mapping pass; see the append-only root report.
- Source baseline: Production/task-decomposition/main-document.md v1.0
- Task Base: 01df7fc76be4bb6801b38649033830ee6a94ce48
- Current architecture authority: the twelve canonical Project Mapping partitions indexed by task-reports.md.
- Candidate: 4e56479a31a72becd2c1b6d747f9023b4c841b39

## Traceability model

The intended chain is:

**Source requirement → canonical Task ID → approved capability/component → owning Team/Task → acceptance criterion → actual output/test/evidence.**

The dependency graph is solely a Task-prerequisite DAG. Runtime, build, data, deployment and architecture relationships belong in the mapping partitions, not in Graph nodes.

## Source coverage to architecture views and child Tasks

| Source area | Requirement concern | Relevant Task(s) | Project Mapping view |
|---|---|---|---|
| §§1–2 | Product purpose, Windows-first desktop, local/distributed AI, models/licensing | WP-ARCH-002, WP-ARCH-008 | §§1, 3, 7 |
| §3 | Application shell, navigation and product areas | WP-ARCH-003 and downstream application tasks | §5 |
| §§5–6 | Model and provider-defined task/service inputs | WP-ARCH-003, WP-ARCH-004 | §§7–8 |
| §§7–8 | Orders, rewards and business workflows | WP-ARCH-004, WP-ARCH-005 | §§8–9, 12 |
| §§9–11 | Create/join compute network, nodes, resources, backup | WP-ARCH-002, WP-ARCH-004 | §§4, 7, 14–15 |
| §§12–13 | Service discovery, orders and lifecycle | WP-ARCH-004 | §§5, 8, 12 |
| §§14–17 | AI/Blockchain network, coin, wallet and node roles | WP-ARCH-003, WP-ARCH-004, WP-ARCH-005 | §§4, 6, 9 |
| §§18–20 | Validator, task verification and Reputation | WP-ARCH-004, WP-ARCH-006 | §§9, 12, 18 |
| §§21–26 | Files, settlement record, committees and final settlement | WP-ARCH-004, WP-ARCH-005, WP-ARCH-006 | §§8–13 |
| §§27–29 | Protocol rewards, security/privacy and risks | WP-ARCH-006 | §§9, 13–15, 18 |
| §§31–32 | Open decisions and architecture principles | WP-ARCH-006 | Decisions, risks and open questions |

## Child package traceability

| Child Task | Expected mapped outcome | Parent package |
|---|---|---|
| WP-ARCH-007 | Actor catalogue and responsibility matrix | WP-ARCH-002 |
| WP-ARCH-008 | Local/network operating-mode matrix | WP-ARCH-002 |
| WP-ARCH-009 | Subsystem boundary decomposition | WP-ARCH-003 |
| WP-ARCH-010 | Responsibility and shared-service matrix | WP-ARCH-003 |
| WP-ARCH-011 | Local inference and Defined Task workflows | WP-ARCH-004 |
| WP-ARCH-012 | Compute-network formation, distributed flow and recovery | WP-ARCH-004 |
| WP-ARCH-013 | Marketplace order and payment flow | WP-ARCH-004 |
| WP-ARCH-014 | Delivery, feedback, verification and settlement flow | WP-ARCH-004 |
| WP-ARCH-015 | Service request/response and error convention | WP-ARCH-005 |
| WP-ARCH-016 | Event envelope and compatibility convention | WP-ARCH-005 |
| WP-ARCH-017 | Idempotency and correlation requirements | WP-ARCH-005 |
| WP-ARCH-018 | Quality attributes and measurable verification register | WP-ARCH-006 |
| WP-ARCH-019 | Failure catalogue and architecture decision backlog | WP-ARCH-006 |

Parent membership is a Work Breakdown/Catalog roll-up relation; it does not automatically create a direct blocking Graph edge from child to parent.

## Historical architecture acceptance trace

| Criterion | Architecture evidence | Mapping result |
|---|---|---|
| ACC-001 | the Project Mapping partitions §§3–6, context, actor and component catalogue | Document content supplied for Senior review |
| ACC-002 | the Project Mapping partitions §§4, 7 and 9; separate network and node roles; Pipeline/Tensor distinction | Document content supplied for Senior review |
| ACC-003 | the Project Mapping partitions §11; twelve interface-boundary candidates | issue_found: no real Contract IDs, versions, named owners or schemas registered |
| ACC-004 | the Project Mapping partitions §14; quality attributes without invented numeric thresholds | Document content supplied for Senior review |
| ACC-005 | the Project Mapping partitions §13; trust boundaries and potential risks | Architecture risks mapped; no control effectiveness certified |
| ACC-006 | the Project Mapping partitions §18; explicit decision docket | Open decisions preserved |
| ACC-007 | the Project Mapping partitions §§16–17 and 20; source, child Task, component and evidence mapping | Document content supplied for Senior review |

## Evidence states

Use source_defined, approved_planned, proposed_unapproved, inferred_unverified, unknown, conflict and verified_implemented only where justified. The inspected repository contains planning/control-plane records and does not establish product implementation. No product component is classified verified_implemented by this conceptual map.

## Gaps and limits

- IA-03: no validated persona/user-needs baseline.
- FE-T02 / QA-T02: no concrete provider-consumer contracts.
- SAF-06: no product controls/runtime to test.
- Product build, Windows runtime, local/distributed inference, network and blockchain tests remain unexecuted.

## References

- Catalog Blob 44d2ae5fa81ab3bb48dae2a6ff30a45bd3f4751d.
- Graph Blob at immutable Task Base fb76699684908c8a6774186a709515509c46eee6.
- Work Breakdown Blob a19bb904b0d75958d592d4b289eabe9cbbd1cab2.
- the Project Mapping partitions Sections 16–17.
