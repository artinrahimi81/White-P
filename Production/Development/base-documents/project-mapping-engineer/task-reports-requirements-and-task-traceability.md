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

| Source area | Requirement concern | Relevant Task(s) | Current canonical map partition(s) |
|---|---|---|---|
| §§1–2 | Product purpose, Windows-first desktop, local/distributed AI, models/licensing | WP-ARCH-002, WP-ARCH-008 | [system-context-and-stakeholders](task-reports-system-context-and-stakeholders.md); [system-architecture-and-deployment](task-reports-system-architecture-and-deployment.md); [components-and-ownership](task-reports-components-and-ownership.md) |
| §3 | Application shell, navigation and product areas | WP-ARCH-003 and downstream application tasks | [components-and-ownership](task-reports-components-and-ownership.md) |
| §§5–6 | Model and provider-defined task/service inputs | WP-ARCH-003, WP-ARCH-004 | [components-and-ownership](task-reports-components-and-ownership.md); [domain-model-data-and-persistence](task-reports-domain-model-data-and-persistence.md); [interfaces-contracts-and-dependencies](task-reports-interfaces-contracts-and-dependencies.md) |
| §§7–8 | Orders, rewards and business workflows | WP-ARCH-004, WP-ARCH-005 | [workflows-and-state-machines](task-reports-workflows-and-state-machines.md); [domain-model-data-and-persistence](task-reports-domain-model-data-and-persistence.md) |
| §§9–11 | Create/join compute network, nodes, resources, backup | WP-ARCH-002, WP-ARCH-004 | [system-architecture-and-deployment](task-reports-system-architecture-and-deployment.md); [components-and-ownership](task-reports-components-and-ownership.md); [workflows-and-state-machines](task-reports-workflows-and-state-machines.md); [operations-observability-and-recovery](task-reports-operations-observability-and-recovery.md) |
| §§12–13 | Service discovery, orders and lifecycle | WP-ARCH-004 | [components-and-ownership](task-reports-components-and-ownership.md); [workflows-and-state-machines](task-reports-workflows-and-state-machines.md) |
| §§14–17 | AI/Blockchain network, coin, wallet and node roles | WP-ARCH-003, WP-ARCH-004, WP-ARCH-005 | [system-architecture-and-deployment](task-reports-system-architecture-and-deployment.md); [components-and-ownership](task-reports-components-and-ownership.md); [domain-model-data-and-persistence](task-reports-domain-model-data-and-persistence.md) |
| §§18–20 | Validator, task verification and Reputation | WP-ARCH-004, WP-ARCH-006 | [workflows-and-state-machines](task-reports-workflows-and-state-machines.md); [security-trust-boundaries-and-privacy](task-reports-security-trust-boundaries-and-privacy.md); [decisions-risks-and-open-questions](task-reports-decisions-risks-and-open-questions.md) |
| §§21–26 | Files, settlement record, committees and final settlement | WP-ARCH-004, WP-ARCH-005, WP-ARCH-006 | [domain-model-data-and-persistence](task-reports-domain-model-data-and-persistence.md); [workflows-and-state-machines](task-reports-workflows-and-state-machines.md); [security-trust-boundaries-and-privacy](task-reports-security-trust-boundaries-and-privacy.md); [decisions-risks-and-open-questions](task-reports-decisions-risks-and-open-questions.md) |
| §§27–29 | Protocol rewards, security/privacy and risks | WP-ARCH-006 | [security-trust-boundaries-and-privacy](task-reports-security-trust-boundaries-and-privacy.md); [operations-observability-and-recovery](task-reports-operations-observability-and-recovery.md); [decisions-risks-and-open-questions](task-reports-decisions-risks-and-open-questions.md) |
| §§31–32 | Open decisions and architecture principles | WP-ARCH-006 | [decisions-risks-and-open-questions](task-reports-decisions-risks-and-open-questions.md); [Project Mapping root index](task-reports.md) |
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

| Criterion | Current mapping evidence | Historical mapping result |
|---|---|---|
| ACC-001 | [system-context-and-stakeholders](task-reports-system-context-and-stakeholders.md); [system-architecture-and-deployment](task-reports-system-architecture-and-deployment.md); [components-and-ownership](task-reports-components-and-ownership.md) | Document content supplied for Senior review |
| ACC-002 | [system-architecture-and-deployment](task-reports-system-architecture-and-deployment.md); [components-and-ownership](task-reports-components-and-ownership.md); [workflows-and-state-machines](task-reports-workflows-and-state-machines.md) | Document content supplied for Senior review |
| ACC-003 | [interfaces-contracts-and-dependencies](task-reports-interfaces-contracts-and-dependencies.md); twelve interface-boundary candidates | issue_found: no real Contract IDs, versions, named owners or schemas registered |
| ACC-004 | [operations-observability-and-recovery](task-reports-operations-observability-and-recovery.md) | Document content supplied for Senior review |
| ACC-005 | [security-trust-boundaries-and-privacy](task-reports-security-trust-boundaries-and-privacy.md); [operations-observability-and-recovery](task-reports-operations-observability-and-recovery.md) | Architecture risks mapped; no control effectiveness certified |
| ACC-006 | [decisions-risks-and-open-questions](task-reports-decisions-risks-and-open-questions.md) | Open decisions preserved |
| ACC-007 | This partition; [tests-and-acceptance-evidence](task-reports-tests-and-acceptance-evidence.md); [change-impact-and-regression](task-reports-change-impact-and-regression.md) | Document content supplied for Senior review |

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
- Current map views: this partition and [tests-and-acceptance-evidence](task-reports-tests-and-acceptance-evidence.md).
