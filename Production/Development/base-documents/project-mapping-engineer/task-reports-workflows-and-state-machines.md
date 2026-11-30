# Workflows and State Machines — WHITE-P

> Current authority: this file is one of the canonical Project Mapping partitions indexed by `task-reports.md`. Its stable MAP identifiers are documentation references. This partition is the current map view for its subject; no separate project-wide architecture document is required.


## Historical map update MAP-WP-ARCH-001-001 — stable origin identifier retained
- Historical provenance: initial project-wide mapping pass; see the append-only root report.
- Task Base: 01df7fc76be4bb6801b38649033830ee6a94ce48
- Current architecture authority: the twelve canonical Project Mapping partitions indexed by task-reports.md.
- Candidate: 4e56479a31a72becd2c1b6d747f9023b4c841b39

## Workflow evidence status

The following are source-defined target workflows and conceptual lifecycle views. No product runtime, API trace, state store or deployed workflow engine was observed. State names are not executable enums until their owning Tasks define and validate them.

## Local inference

1. User opens AI Workspace.
2. Selects a model and exact version.
3. Licence and local compatibility are checked.
4. User supplies input.
5. Local runtime performs inference.
6. Application presents a result or a specific failure/recovery state.

Unknown: model catalogue contract, runtime selection, licence checking mechanism, model format, accelerator support, memory limits and concrete error taxonomy.

## Distributed inference

1. User creates or joins a compute network.
2. Candidate nodes are discovered/admitted and assessed for compatibility/resources.
3. Ordered model layers/blocks are mapped to pipeline stages.
4. Stages are assigned to eligible nodes.
5. Stage outputs flow to the next stage.
6. Completion is correlated and returned, or the task remains in a safe pending/recovery/failure state.

Pipeline Parallelism is the source-specified baseline. Tensor Parallelism is distinct and is not assumed as a fallback. Checkpoint format, safe retries, failover authority and node admission protocol remain Team 02 decisions.

## Service discovery, order and delivery

1. Customer discovers and inspects a provider service.
2. Customer supplies values; provider instructions remain separate from untrusted customer data.
3. Order is submitted and handled by the platform/payment domain.
4. The responsible compute domain performs the work.
5. Provider records a delivery manifest and private storage reference.
6. The platform authorizes the correct customer/order to download.
7. Customer feedback is recorded.
8. Verification and settlement follow their own evidence/authority rules.

This crosses Teams 03, 02 and 04. An application button click is not proof of order acceptance, payment finality, file privacy or settlement.

## Verification and settlement lifecycle concepts

The source describes concepts including Created, Payment Locked, Processing, Delivery Uploaded, Awaiting Customer Feedback, Awaiting First Verification, First Verification Closed, Awaiting Second Verification, Audit Completed, Approved, Disputed, Rejected, Settled, Refunded and Closed. Frozen is a conditional hold concept. Exact transition triggers, authority and finality remain unapproved.

The source describes two separate committees of 100 eligible verification nodes each. The first stage requires at least 80 valid approvals from its 100-member committee; the second audit stage requires at least 90 valid approvals from its separate 100-member committee. The two committees must not overlap, and the complete two-stage process therefore requires at least 200 independent eligible nodes. If sufficient independent capacity is unavailable, the order remains Pending Verification; smaller or aliased groups must not be presented as a complete committee. These are source-defined thresholds, not evidence that committee independence, randomness, capacity or Sybil resistance is implemented.

## Wallet transaction lifecycle concepts

Signed, Broadcast, Pending, Confirmed, Finalized and Failed are distinct. An unknown broadcast outcome requires reconciliation before retry; a timeout must not encourage duplicate transaction submission. Chain-specific finality and transaction APIs remain unknown.

## Feedback semantics

Satisfied, Not Satisfied and No Feedback are separate. No Feedback is not consent or a positive/negative vote. Not Satisfied alone does not establish misconduct; dispute and verification are separate decisions.

## Failure and retry invariants

- Partial model output is not presented as completed inference.
- A network partition is distinguishable from local runtime readiness.
- An unknown order/payment outcome is not automatically failed or successful.
- Private-file authorization failure does not disclose another user's order/file.
- A transaction retry follows reconciliation where the prior broadcast may have succeeded.
- A verification quorum is never fabricated.

## Evidence

This partition; source §§5–13, 18–26. Related views: [interfaces-contracts-and-dependencies](task-reports-interfaces-contracts-and-dependencies.md), [domain-model-data-and-persistence](task-reports-domain-model-data-and-persistence.md), and [security-trust-boundaries-and-privacy](task-reports-security-trust-boundaries-and-privacy.md). These are source-derived flows only; no runtime sequence or state transition was executed.
