# Change Impact and Regression — WHITE-P

> Current authority: this file is one of the canonical Project Mapping partitions indexed by `task-reports.md`. Its stable MAP identifiers are documentation references. This partition is the current map view for its subject; no separate project-wide architecture document is required.


## Historical map update MAP-WP-ARCH-001-001 — stable origin identifier retained
- Historical provenance: initial project-wide mapping pass; see the append-only root report.
- Task Base: 01df7fc76be4bb6801b38649033830ee6a94ce48
- Current architecture authority: the twelve canonical Project Mapping partitions indexed by task-reports.md.
- Candidate: 4e56479a31a72becd2c1b6d747f9023b4c841b39

## Impact-analysis rule

These relationships are logical impact paths from source and architecture analysis, not confirmed code dependencies. Before a change, identify the exact Map ID, inspect the actual provider/consumer contract and traverse direct and transitive consumers. Preserve the previous state and evidence in a dated map update.

## Change-to-impact matrix

| Changed element | Directly affected areas | Transitive impact and required revalidation |
|---|---|---|
| Shared application shell/navigation | All global destinations, route context, Top Bar and notification surfaces | Keyboard/focus, responsive behavior, route integration and status semantics |
| Model catalogue/version/licence metadata | AI Workspace, local runtime and distributed model selection | Cache/download, provenance, permitted use, stage compatibility and rollback |
| Local runtime/model format | AI Workspace, settings and model catalogue | Windows/GPU support, resource measurements, licensing and integrity tests |
| Pipeline manifest or stage assignment | Scheduler, all participating nodes and result correlation | Compatibility, checkpointing, partial failure, reassignments and privacy disclosure |
| Compute-node identity or peer protocol | Admission, scheduling, stage transport and node status | Authentication, authorization, replay, key management, node isolation and recovery |
| Service/Defined Task schema | Provider configuration and Explore input forms | Validation, prompt trust, order payload, history and migration |
| Order/payment contract | Orders UI, payment/escrow, compute admission and settlement | Idempotency, unknown outcome, refund/dispute state, fees/FX and duplicate-payout tests |
| Delivery manifest/storage/authorization | Provider upload, customer download, order UI and verification evidence | ACLs, revocation, scanning, private-link exposure, retention and audit |
| Wallet custody/signing | Wallet UI, local key boundary, transactions, staking and recovery | Backup/restore, unauthorized signing, chain/account compatibility and security review |
| Blockchain consensus/finality | Full Nodes, Validators, Explorer and transaction status | Wallet state, payment finality, staking, rewards and chain upgrades |
| Verification committee policy | AI Task Verification, order settlement and reward eligibility | Identity/ownership, Sybil resistance, committee independence, capacity and appeals |
| Settlement or Reputation formulas | Order records, wallet/balances, verifier evidence and accounting | Ledger reconciliation, audit signatures, no-double-payment tests and dispute history |

## Required impact method

Before a future change:
1. identify the stable Map ID and source requirement;
2. reverse-trace direct consumers and transitive dependencies;
3. inspect the latest actual contract and ownership record;
4. identify affected data, state, workflow, security and deployment boundaries;
5. identify tests/acceptance criteria to rerun;
6. record whether the change alters a public/internal contract and its before/after version;
7. obtain owner approval;
8. update affected canonical partitions and Task/contract reconciliation through Coordinator-owned integration;
9. run exact regression/compatibility checks;
10. preserve superseded state and evidence.

Do not remove a component or contract from the map solely because it appears unused. Verify consumers, history, deployment and operational references first.

## Current Task impact result

The original project-level architecture work was documentation/specification only. Its current content is maintained by this twelve-part Project Mapping set; no product code, APIs, schemas, runtime state or deployment were changed. Domain-specific architecture packages and later implementation Tasks consume the relevant partitions. No existing product module consumer was observed because product code was not present in the inspected Tree.

## Regression scope and evidence

- Repository structure/Task integrity must be checked by Graph Guard on the exact Coordinator PR Head.
- Product UI, local/distributed inference, network, wallet, blockchain, storage and settlement tests remain not executed in this session.
- The control-plane CI runs from the activation PR are not product regression evidence.
- ACC-003/PM-T02 remain open until real contract artifacts exist.

## References

Current map views: [requirements-and-task-traceability](task-reports-requirements-and-task-traceability.md), [tests-and-acceptance-evidence](task-reports-tests-and-acceptance-evidence.md), [operations-observability-and-recovery](task-reports-operations-observability-and-recovery.md), and [decisions-risks-and-open-questions](task-reports-decisions-risks-and-open-questions.md). Historical Work Breakdown Blob a19bb904b0d75958d592d4b289eabe9cbbd1cab2 and Candidate 4e56479a31a72becd2c1b6d747f9023b4c841b39 remain provenance.
