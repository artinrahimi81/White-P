# Integrated Workflow and State-Machine Map

- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Output:** OUT-006 — Cross-system workflow, state-transition and failure/recovery map
- **Status:** Source-traceable logical architecture map; not an approved executable protocol or implementation.
- **Authoritative source snapshot:** `Production/task-decomposition/main-document.md` at blob `5253d29bd2f70043719777d6335200b498c81ffb`, read from main commit `fd088d2c4d198ccd6e51e4c6a00146a781561115`.
- **Related architecture partitions:** system context, components and ownership, domain model/data/persistence, and interface/contracts/dependencies maps.

## 1. Purpose, method and boundaries

This document consolidates the workflows and state information explicitly described by the read-only product source. It connects network lifecycle, order lifecycle, delivery, customer feedback, verification, settlement and node-role lifecycles.

Three labels are used:

- **Source-defined state:** an exact state or status named by the source.
- **Source-defined workflow step:** an ordered action or milestone described by the source, but not necessarily a persisted state.
- **Open transition/policy:** a transition condition, timeout, retry, rollback, arbitration rule or state meaning that the source does not fully specify.

The sequences below are logical source mappings, not declarations that every adjacent pair is a complete implementation state machine. Where the source lists states without defining transition guards, this document does not invent them.

**Out of scope:** choosing transports, API styles, wire formats, database technology, storage provider, cryptographic signature scheme, consensus algorithm, custody model, economic parameters, timeout values, committee replacement algorithm or product runtime. These remain with the assigned architecture/protocol/security/feasibility tasks and owner decisions.

## 2. System planes and independent responsibilities

The product source distinguishes three responsibility areas:

1. **AI Compute Network:** model stages, compute nodes, node admission, scheduling/coverage, inference execution and recovery.
2. **Management and ownership plane:** Network Owner identity/configuration, model manifest and partition map, defined tasks/prompts, reward settings, payout addresses, management records, logs and backups.
3. **Blockchain Network:** ledger, transaction finality, blockchain full nodes, blockchain validators, wallet and protocol-level settlement/verification anchors.

The management plane is not part of the model architecture. The blockchain network is separate from the AI Compute Network. A machine may participate in more than one node role, but role identity, eligibility/stake, duties, rewards and penalties remain separate.

These operations must not be conflated: producing an AI model result; verifying an order/settlement record; and participating in blockchain consensus or validating ledger state. Distributed inference uses **Pipeline Parallelism**; this map does not substitute Tensor Parallelism.

## 3. Network creation, joining and operation

### 3.1 Create a network — source-defined workflow steps

1. Select a compatible model that supports partitioning into independently assignable execution stages.
2. Assess RAM/VRAM, CPU/GPU, storage, link speed/stability, runtime compatibility and the stated 20% safety margin.
3. Check the number of assignable stages through practical benchmarking; a resource estimate alone is not a performance guarantee.
4. The creator acts as Network Owner. The ownership/management plane establishes the Network ID and owner identity, registers the model and partition map, saves management settings, and registers the owner computer as the first member.

The source does not define a persisted Create-Network state enumeration, exact failure transition for partial creation, or rollback/retry protocol. These are open implementation details.

### 3.2 Join an existing network — source-defined workflow steps

1. Supply a Network ID or invitation.
2. Review model/resource requirements and run hardware compatibility checks.
3. Estimate the stages the device can execute.
4. Configure CPU, GPU, RAM, VRAM and bandwidth contribution limits and submit a membership request.
5. The Network Owner approves the request and the node is registered with a technically verifiable identity.

A node alias is display-only, not identity proof. Users can pause participation. Exact request states, approval timeout, rejection reason schema and revocation protocol are not defined by the source.

### 3.3 Network member and stage coverage statuses

The source names these compute-node connection statuses: `Active`, `Inactive`, `Weak Connection`, and `Unavailable`.

Normal stage coverage and backup coverage must be presented separately. A node assignment alone does not establish resilience.

### 3.4 Failure and backup-stage recovery

When a primary node disconnects or performance degrades, the relevant task may be transferred to a backup node. Recovery must account for the last valid computation state so that work is not duplicated and an inconsistent output is not accepted.

The source does not set numeric latency/availability thresholds, heartbeat intervals, retry counts, checkpoint frequency, stage handoff protocol or conflict-resolution rules. Real network testing must cover connectivity, transfer speed, latency, packet loss, runtime/model compatibility, stage order, a complete test request and uncovered stages.

## 4. Explore, payment and order lifecycle

### 4.1 Source-defined order statuses

The source enumerates the following order statuses without specifying a complete transition table or guard for every edge:

`Draft`, `Awaiting Payment`, `Payment Pending`, `Payment Verification`, `Queued`, `Running`, `Completed`, `Failed`, `Cancelled`, `Disputed`, and `Refunded`.

The detailed distinction between `Awaiting Payment` and `Payment Pending`, and exact conditions for entering `Failed`, `Cancelled`, `Disputed` and `Refunded`, remain to be specified.

### 4.2 Payment branches and queue admission

**In-app payment**
- Payment uses the project's native cryptocurrency.
- The order is admitted to the execution queue only after the blockchain transaction reaches finality.
- Escrow status and release conditions must follow the approved policy; this map does not define that policy.

**External payment**
- The provider/manager must have accepted the external payment method.
- The order enters the Payment Verification Queue.
- It moves to the execution queue only after the manager verifies the payment.

The source leaves open how external payment is connected to the settlement record, price snapshot, Reputation and refund policy. No external-payment proof mechanism is selected here.

### 4.3 End-to-end order workflow

The source-defined happy-path milestones are:

1. Discover a local or network service in Explore.
2. Review the public service information.
3. Continue and complete required input parameters.
4. Create the order and its contract/version.
5. Validate the accepted in-app or external payment method.
6. Admit the order to the execution queue after its payment condition is satisfied.
7. Execute with a local model or through the distributed compute network.
8. Upload the provider's final output.
9. Make the deliverable available to the customer for review.
10. Record `Satisfied`, `Not Satisfied` or `No Feedback`.
11. Submit the Settlement Record to verification stage one, then stage two.
12. Run Final Settlement only after both verification stages pass.
13. Record resulting payment, Reputation, rewards and final order status.

Error, cancellation, dispute and refund paths must also be supported. The absence of a customer response must not automatically be interpreted as positive or negative feedback.

## 5. Delivery and customer feedback

### 5.1 Private delivery workflow

A completed task's deliverable is uploaded to application-owned private object storage. The source requires a manifest containing Order ID, Delivery ID, file name/type/size/version, upload timestamp and SHA-256 file hash. Multiple files and a final project package are supported.

Required controls include:
- no public storage;
- no disclosure of the underlying storage name/address to other users;
- encryption at rest;
- validation of actual file type and size;
- a security scan before download;
- Order ID and Customer ID scoped access;
- authenticated customer access;
- short-lived, revocable download authorization checked server-side on every request;
- download history.

After upload, the customer receives a delivery-available indication and can inspect file details/integrity and download the project. The review-window duration is not stated and must not be guessed.

### 5.2 Customer feedback states and semantics

The source-defined feedback values are `Satisfied`, `Not Satisfied`, and `No Feedback`.

- **Satisfied:** store feedback, allocate the full Popularity Percentage to Good Reputation, then proceed to first-stage verification.
- **Not Satisfied:** store feedback; assign 10% of the total payment amount to Bad Reputation; if Popularity Percentage exceeds 10%, allocate the excess to Good Reputation. This choice alone is not proof of provider misconduct. A contractual complaint is a separate `Dispute`.
- **No Feedback:** record that exact state and leave Reputation pending until an approved policy determines its treatment. Do not infer satisfaction/dissatisfaction from silence or elapsed time.

The review-window duration, No Feedback resolution, dispute triggers and dispute-resolution process remain open.

## 6. Project Settlement Record lifecycle

A separate Project Settlement Record is created for each completed order. It is the authoritative private record connecting:
- order/customer/provider and task/model identifiers;
- agreed price, payment amount/asset, timestamp and price/FX snapshots;
- payment transaction and escrow status;
- Reputation and lock/release details;
- delivery manifest, hashes, sizes, scan status and private storage reference;
- customer feedback and dispute status;
- first- and second-stage committee membership, votes, ratios, results and signatures;
- reward allocation, refund/released/pending amounts;
- settlement hash, blockchain transaction, block height and finality.

The full record remains in the application's private database. Only the settlement hash, order identifier, necessary financial information and signature roots are anchored on-chain. Private files, prompts, customer personal data and download links must not be published to the public chain.

### 6.1 Source-defined Settlement Record statuses

`Created`, `Payment Locked`, `Processing`, `Delivery Uploaded`, `Awaiting Customer Feedback`, `Awaiting First Verification`, `First Verification Closed`, `Awaiting Second Verification`, `Audit Completed`, `Approved`, `Disputed`, `Rejected`, `Settled`, `Refunded`, `Closed`, and the additionally specified `Frozen` state.

The source explicitly associates a failed second-stage audit with `Frozen`: payment must not be finalized, the reason is recorded, and the record enters Dispute/Re-Review. A successful second-stage audit leads to `Audit Completed` and makes the record ready for Final Settlement.

Other exact transition guards, reopening conditions, status ownership and terminal-state semantics are not fully specified. Order statuses and Settlement Record statuses are distinct vocabularies and must not be merged into one status field.

## 7. Two-stage Task Verification

Task Verification Nodes are independent from Blockchain Validators. A computer may perform both roles, but identities, eligibility, stake, duties, rewards and penalties remain distinct.

### 7.1 Stage one — 100-member committee

- Select 100 eligible and independent Task Verification Nodes.
- Selection must be verifiably random, registered, conflict-aware and resistant to Sybil/control concentration.
- Exactly 100 valid votes are required.
- At least 80 must approve; at most 20 may reject.
- 80/20 and 85/15 are passing examples; 79 approvals is not approved.
- Nonresponse is not an approval.
- Each vote is digitally signed and bound to the exact Settlement Record version hash and evidence hash. Changing the record invalidates signatures for the prior version.
- After 100 valid votes, protocol rules calculate and close the stage; the last submitter does not acquire unilateral authority to close it.

### 7.2 Stage two — independent 100-member audit committee

- Select a second committee of 100 nodes with no overlap with stage one.
- It audits the correctness and independence of stage one rather than blindly repeating the same review.
- Exactly 100 valid audit votes are required.
- At least 90 must approve; at most 10 may reject.
- On success, record `Audit Completed`, confirm the first-stage result and make the record eligible for Final Settlement.
- On failure, set the Settlement Record to `Frozen`, do not finalize payments, record the reason, and route into Dispute/Re-Review.

At least 200 eligible independent nodes are therefore needed for the complete two-committee workflow. If that capacity is unavailable, the order remains `Pending Verification`; do not present a smaller committee as a complete 100-member stage.

Selection randomness, common ownership detection, conflict proof, unavailable-member replacement, re-review limits and appeal periods remain open.

## 8. Final Settlement and idempotency boundary

Final Settlement is permitted only after stage one and stage two pass. The source-defined settlement steps are:

1. Finalize the Project Settlement Record.
2. Validate customer payment and Good/Bad Reputation allocations and locks.
3. Calculate platform fee and the source-defined provider, network-owner, compute, task-verification and blockchain-related rewards.
4. Release only authorized escrow amounts.
5. Record reward transactions.
6. Record the Final Settlement Hash.
7. Mark settlement complete.

No payment may occur twice. Every financial output must link to its Settlement Record ID and be reflected in the ledger. Exact fee/reward percentages, idempotency key design, transaction batching and rollback/refund mechanics are not specified here.

## 9. Blockchain Validator lifecycle (separate from Task Verification)

The source-defined Blockchain Validator statuses are `Not Registered`, `Registration Pending`, `Active`, `Standby`, `Inactive`, `Exiting`, `Unbonding`, `Suspended`, and `Slashed`.

The described join lifecycle is: hardware compatibility check → generate validator identity → register validator key → lock the required stake → submit registration transaction → activation queue → active validator.

The described exit lifecycle is: request unstake → stop selection for new duties → complete active commitments → enter Unbonding → release stake after the applicable violation check and unbonding period.

The stake amount, duration, penalty rules and final consensus process are not determined in this architecture map. Blockchain Full Node, Blockchain Validator and AI Task Verification Node remain distinct roles.

## 10. Failure, recovery and quality constraints

| Risk or failure | Source-required response / invariant | Unspecified detail |
|---|---|---|
| Primary compute node unavailable or weak | Consider backup node and last valid computation state; prevent duplicate/inconsistent work | Detection threshold, checkpoint and transfer protocol |
| Heterogeneous hardware or insufficient resources | Compatibility assessment, 20% margin, runtime check and practical benchmark | Benchmark suite and capacity model |
| Slow/unstable network | Test connectivity, throughput, latency, packet loss and full-request behavior; show missing coverage | Numeric service thresholds and adaptive scheduler |
| Owner computer failure | Protect management data and keep encrypted backups; do not make one computer the only copy | Recovery authority and failover topology |
| Intermediate model data exposure | Minimize inputs, disclose distributed processing and avoid unnecessary retention | Confidential-compute design and approved protection level |
| Malicious or replayed node traffic | Verify identity, protect communication, prevent replay/tampering, sandbox execution and restrict privileges | Wire protocol, cryptographic suite and concrete enforcement design |
| Private deliverable access abuse | Server-side authorization per request, scoped access, short-lived revocable link and download history | Storage provider, key management and scan implementation |
| Committee capacity/independence failure | Keep order Pending Verification until full independent committees are available | Replacement, timeout and resampling policy |
| Verification rejection or audit failure | Do not settle; record reason and use Frozen/Dispute/Re-Review when second audit fails | Appeal deadlines, arbitrator and re-review count |
| Duplicate settlement/reward | Enforce no-double-payment invariant and link all financial outputs to Settlement Record ID | Concrete idempotency and recovery mechanism |

The source also warns that internet latency can severely constrain Pipeline Parallelism; large numbers of volunteer computers do not automatically provide datacenter-scale performance; and private object storage remains an application infrastructure dependency rather than a decentralized compute capability.

## 11. Decisions that remain explicitly open

This map does not turn unresolved questions into implementation decisions. Material open items include:

- order response/review time limits; meaning and transition guards for intermediate order statuses; failed/cancelled/refund/dispute conditions;
- No Feedback policy and its effect on Popularity Percentage and Reputation; dispute triggers and resolution;
- external-payment verification evidence, pricing/FX snapshots and refund linkage;
- Escrow release, Frozen resolution and repeated settlement protection;
- committee randomness, eligibility, anti-Sybil/common-ownership and conflict checks; handling unavailable members; second-stage replacement and re-review;
- signature algorithm, key custody/rotation/recovery, record canonicalization and on-chain anchor schema;
- consensus/finality, blockchain validator stake, penalties and unbonding duration;
- compute-node thresholds, stage scheduling, checkpoint/recovery protocol and intermediate-data confidentiality;
- private object-storage provider, encryption/key ownership, malware scan and retention;
- detailed API/transport, message schemas, retry policy and operational observability.

These decisions remain assigned to the corresponding downstream architecture/protocol/security/feasibility tasks and owner approvals. They must not be inferred from this workflow map.

## 12. Source traceability

| Map area | Primary authoritative sections |
|---|---|
| Network creation, hardware admission and owner responsibilities | §§9–11 |
| Explore, payment branches and order states | §12 |
| End-to-end order workflow | §13 |
| Role separation | §§14, 17 |
| Validator membership and exit states | §18 |
| Task Verification committees | §19, §§24–25 |
| Private deliverable and access controls | §21 |
| Customer feedback and Reputation semantics | §22 |
| Settlement record fields and record states | §23 |
| First/second verification gates | §§24–25 |
| Final Settlement | §26 |
| Node safety, intermediate data and wallet security | §28 |
| Performance and failure risks | §29 |
| Open decisions | §31 |

## 13. Acceptance and limitations

This partition is a source-traceable conceptual workflow/state map. It maps explicitly named lifecycle steps, status vocabularies, verification thresholds, security/failure invariants and unresolved transition decisions. It intentionally does not claim that a runtime state machine, API, scheduler, node failover, storage service, validator protocol, settlement engine or Windows application has been implemented.

**OUT-006 evidence:** this document, cross-checked against the read-only source sections listed above and the existing interface/dependency map.

**Still open for WP-ARCH-001:** OUT-002 system architecture/deployment context, OUT-007 security/trust/privacy map, OUT-008 consolidated decisions and task traceability. ACC-006 and ACC-007 remain pending; this step does not close the parent architecture task.


## Final activation reconciliation — MAP-WP-ARCH-001-001 — 2026-12-07

The status statements above retain their original dated context. The consolidated Project Mapping activation now closes the earlier pending-partition references: all twelve canonical partitions are present with substantive, evidence-backed content; OUT-001 through OUT-008 remain verified; ACC-001 through ACC-007 are accepted in the final Task Status record. The root append-only index contains the MAP-WP-ARCH-001-001 record and the Senior Engineer coordinator hand-back is recorded in the Senior Engineer Work Log. The original Project Mapping activation was resumed and completed with `normal_activation_count = 1`; no additional specialist activation was created.

This acceptance is limited to the WP-ARCH-001 architecture-baseline and traceability scope. It does not approve any open product/technology decisions or claim a Windows application, executable, local model runtime, distributed network, blockchain service, wallet or production deployment exists. The Windows build manifest remains pending owner decision, and all downstream implementation/build/runtime tasks retain their own acceptance obligations.


## WP-AI-LOCAL-001 — Local model execution workflows and state boundaries — MAP-WP-AI-LOCAL-001-001 — 2026-12-08

**Map baseline:** main eb029196804d250ceace247317ae2cd099032a47. **Evidence:** source §§4–6 and 28–29; OUT-001 §§4–9; OUT-002 §§3–6; FE-001 §§14.2–14.8. The state models below capture source/task-specified behavior and intentionally leave implementation transition details to the assigned child tasks.

### 1. Local model readiness and execution activity flow

**Notation:** activity/decision flow (UML-style); logical stages, not executable workflow code.

1. User enters the existing AI Workspace → Run Model Locally flow (entry/navigation ownership remains WP-APP-001).
2. The model catalogue supplies a candidate exact model revision and version-specific model evidence (WP-MODEL-001).
3. Confirm local-inference eligibility for the exact revision and intended use. A model that is merely downloadable, or eligible for another use context, is not automatically locally eligible.
4. Obtain current host resource/runtime observations (WP-AI-LOCAL-007/008). Preserve per-device values, canonical units, provenance, time and unavailable states.
5. Evaluate the exact model/runtime requirement profile against the host snapshot (WP-AI-LOCAL-009/010):
   - **Not Compatible:** at least one mandatory minimum is not met or a required non-numeric predicate is explicitly unsupported.
   - **Compatible with Performance Warning:** all minimums pass but at least one mandatory resource lacks the provisional 20% headroom.
   - **Compatible:** all mandatory minimums and non-numeric predicates pass and each comparable mandatory numeric resource meets the provisional 1.20x threshold.
   - If mandatory evidence is missing, stale, untrusted or incomparable, the evaluation is incomplete and no compatibility pass is emitted. Incomplete is not a fourth compatibility class.
6. Only after the required local-use, source, artifact and compatibility gates are complete may acquisition/activation proceed.
7. Acquire the exact immutable revision and complete artifact inventory (WP-AI-LOCAL-011); verify integrity/authenticity and eligibility and atomically activate only a complete accepted artifact set (WP-AI-LOCAL-012); enforce cache/retention protections (WP-AI-LOCAL-013).
8. Confirm an approved runtime/provider and supported format/device capability under WP-ARCH-020 and WP-AI-LOCAL-014..016. Load the verified revision and reserve resources before reporting readiness.
9. Bind the local conversation session to the exact model revision/runtime instance, order inputs and enforce context/session isolation (WP-AI-LOCAL-017).
10. Execute the local inference turn; present partial output as partial, completed output as completed, and cancellation/failure as distinct outcomes (WP-AI-LOCAL-018).
11. Release runtime resources on normal completion, cancellation, failure or unload. Do not silently route the local request to volunteer compute nodes or blockchain at any point.

### 2. Compatibility decision state

| Evidence condition | Result | Permitted next action |
|---|---|---|
| Any mandatory host/model/runtime input is absent, stale, untrusted or incomparable | Incomplete evidence/evaluation | Refresh/repair the evidence; do not emit a compatibility pass or load |
| Any mandatory minimum is not met or a required driver/runtime predicate is explicitly unsupported | Not Compatible | Explain the limiting dimension; reject this exact configuration |
| All minimum requirements pass, but one or more numeric resources fall below 1.20x requirement | Compatible with Performance Warning | Permit only the source-defined warning path; do not promise sustained performance |
| All mandatory requirements pass and each mandatory numeric resource meets or exceeds 1.20x, with all non-numeric predicates supported | Compatible | Continue to separate source/licence/artifact/runtime gates |

The 20% margin is provisional. The compatibility outcome is not a benchmark, latency promise or measured throughput result. WP-AI-LOCAL-009 owns the policy register; WP-AI-LOCAL-010 owns benchmark calibration evidence.

### 3. Runtime/model lifecycle state machine

**Notation:** UML-style state machine; states are taken from the local runtime child contract and OUT-001 §6. The implementation and event/guard definitions remain unbuilt.

| State | Entry guard / meaning | Allowed next state(s) | Required behavior on failure |
|---|---|---|---|
| unloaded | No active model instance or reservation | loading | Refuse load if exact revision is not verified/eligible or compatibility/runtime evidence is incomplete |
| loading | Verified exact revision selected; approved runtime capability and resource reservation are being established | ready, failed, unloading | Release any partial reservation; preserve verified artifact; do not report ready |
| ready | Model loaded and required resources reserved; exact revision pinned | running, unloading, failed | Reject unsupported concurrency/operation rather than assuming it |
| running | An inference turn is active | ready, unloading, failed | Cancellation/failure must have an observable result; partial output is not final |
| unloading | Model instance is closing and resources are being released | unloaded, failed | Report failure to release; retain artifact if a live session/reference still pins it |
| failed | Load/run/unload operation failed; error and safe cleanup state are explicit | unloading, unloaded, loading only after explicit safe recovery/retry | Do not reuse stale/corrupt state or silently switch model/runtime/network |

This lifecycle is a target specification; no executable runtime or state machine has been inspected.

### 4. Local session and response lifecycle

**Notation:** sequence/state view; abstract operations only, not API names.

- A Local Session binds to one session identity, one exact model revision and runtime/model instance, ordered messages and an effective context configuration.
- Each Inference Turn binds to its owning session and model revision.
- Context overflow/truncation is explicit and reviewable; message order must be preserved.
- Cancellation applies to the specific turn and yields an acknowledgement or explicit inability/timeout result.
- Retry must not duplicate a completed turn or silently reuse a cancelled request.
- Output states are distinct: partial/streaming, completed, cancelled/stopped and failed. Only completed output may be represented as final.
- Sessions cannot read or mutate each other's messages, context, intermediate output or cancellation state.
- Session retention, persistence, synchronization and backup policy remain open; no database or cloud synchronization is inferred.

### 5. Failure and recovery transitions

| Trigger | Required state/result | Recovery and safety boundary | Owner |
|---|---|---|---|
| Missing or stale required host measurement | Compatibility evaluation incomplete | Refresh evidence; never convert unknown to compatible | WP-AI-LOCAL-007/008 |
| Minimum resource or required driver/runtime unsupported | Not Compatible | Reject this exact model/configuration with a limiting reason | WP-AI-LOCAL-009 |
| Transfer interrupted/cancelled | Partial transfer remains inactive/non-loadable | Resume only against the same immutable artifact; cancellation cannot leave a loadable partial artifact | WP-AI-LOCAL-011 |
| Manifest/integrity/authenticity/eligibility failure | Artifact rejected or quarantined; no cache activation | Preserve a prior verified version; re-review exact revision/source evidence | WP-MODEL-001 / WP-AI-LOCAL-012 |
| Cache full or cleanup conflict with active use | Activation/eviction does not proceed unsafely | Protect pinned/in-use versions; report storage requirement and permit safe retry | WP-AI-LOCAL-013 |
| Runtime unsupported or load/reservation fails | Runtime failed; model not ready | Release partial resources; retain verified files; report actionable local error | WP-AI-LOCAL-014/015 |
| Runtime crash or isolation breach | Runtime failed/contained | Protect unrelated application/session state; redact private payloads; do not silently remote-fallback | WP-AI-LOCAL-016 |
| Session/context/cancellation/retry fault | Turn/session reports explicit incomplete/cancelled/failed state | Preserve message order and session isolation; partial output is not final | WP-AI-LOCAL-017/018 |

### 6. Workflow-to-acceptance and implementation status

- ACC-001: host-local versus network/blockchain workflow boundary — specified in OUT-001 §§1–2 and OUT-002 §2.
- ACC-002/ACC-003: host snapshot and compatibility decision flow — specified in OUT-001 §§3–4 and FE-001 §§14.2–14.3.
- ACC-004: exact revision, acquisition, verification and activation gates — specified in OUT-001 §5 and OUT-002 §§3–6.
- ACC-005: runtime/model lifecycle and resource release — specified in OUT-001 §6.
- ACC-006: session/context/response lifecycle — specified in OUT-001 §7 and OUT-002 privacy boundaries.
- ACC-007: failure/recovery and containment — specified in OUT-001 §9 and OUT-002 §§3–6.
- ACC-008: cross-file mapping and current-versus-target hand-back — linked to this update and the other affected canonical partitions; pending Senior Engineer acceptance.

All of the states and flows above are source-defined or task-specified target behavior. They are not verified_implemented. No live model download, runtime load, inference, session, cancellation, storage-pressure or crash-recovery test was executed for this Task.

## WP-AI-TASK-001 — Defined Task workflow and state boundaries — MAP-WP-AI-TASK-001-001

**Baseline:** `main` 47a2f04503319f0646c34b0350cab2a097d07a0c; source blob `5253d29bd2f70043719777d6335200b498c81ffb`; WBS blob `db292a2cd63094fe0fe7fdacb3ae576696729235`. These are target/domain flows; no workflow engine or runtime was executed.

### WF-DT-001 — Provider authoring and validation

1. Provider creates/edits a draft task definition.
2. Provider defines at most 100 parameters; only long-form response or single-choice with exactly four options; required/optional; unique keyword, maximum 32 characters.
3. Provider authors Main Prompt with `/keyword` references; editor target distinguishes tokens, suggests existing keywords and identifies references affected by rename/delete.
4. Validate parameter and same-revision reference integrity. Unknown, ambiguous, deleted or renamed references are explicit errors; exact malformed-token grammar belongs to WP-AI-TASK-010.
5. Only a valid draft advances to publication. Zero-parameter behavior remains unresolved because the source defines only a maximum.

**Owners:** WP-AI-TASK-002/006–007; WP-AI-TASK-003/008–009; WP-AI-TASK-004/010–011.

### WF-DT-002 — Publish, revise, pause/retire and order binding

1. A validated draft is eligible for publication.
2. Publication creates a new immutable revision; it does not mutate prior published versions.
3. Subsequent edits create a new draft/revision candidate.
4. Pause/retire and new-order eligibility rules belong to WP-AI-TASK-007.
5. Customer reviews General Information, continues to the defined inputs, supplies required values and may omit optional values.
6. Accepted order binds to the exact published revision and related parameter/prompt snapshot.

**Owners:** WP-AI-TASK-002/006/007; customer order workflow is a downstream consumer.

### WF-DT-003 — Input substitution and execution hand-off

1. Submitted customer values are associated with one order and the exact accepted revision.
2. Each `/keyword` resolves to the corresponding parameter in that same revision; no fallback to another revision or similarly named parameter.
3. Platform/system instruction, provider-authored task content and customer values remain separate trust classes.
4. The execution consumer receives only task context/data necessary for the assigned operation.
5. If distributed AI compute is used, material processing is disclosed and inputs/intermediates minimized. A participating node may see data it processes.
6. Payments/settlement, reputation and blockchain state transitions are outside this Task.

### State boundary

Draft → validation → published immutable revision; edits create a new draft. Pause/retire affects future eligibility under WP-AI-TASK-007 without rewriting accepted historical order snapshots. Exact state names, transition guards, retries, cancellation and transaction semantics remain with the child/owning workflow task; none is invented here.

**Evidence:** source §§6.1–6.3 and §7; OUT-001 §§5–6/13/16; OUT-002; WBS WP-AI-TASK-006..013.

## WP-IDENTITY-001 — Identity enrollment, role lifecycle and verification workflows — MAP-WP-IDENTITY-001-001 — 2026-12-09

**Evidence baseline:** main `1c9a173640e60bdd978c71ec5ae359459e146a3f`; OUT-001 §§3–6, 9–12; source §§10, 14.3, 18.1–18.5 and 19.1–19.3. The flows below are domain/state requirements, not an implemented workflow engine or executable state machine.

### WF-WP-IDENTITY-001-001 — Network/node admission and owner binding

1. A principal identifies the target network through the source-defined Network ID/invitation context.
2. The prospective member/node submits its join/admission request and required resource/hardware/identity evidence.
3. The network/owner workflow evaluates membership and admission conditions.
4. The Network Owner makes the source-required approval decision.
5. The node is registered with a technically verifiable node identity and a separate network-membership relationship.
6. Only the admitted membership and separately approved roles are made available to their intended consumers.

**Failure/boundary:** missing, ambiguous, conflicting or unverifiable ownership/node evidence remains pending or is rejected; it is not replaced by a display alias, wallet address, device label or mere possession of the host.

### WF-WP-IDENTITY-001-002 — Role-specific activation on a shared device

1. A node/operator requests a specific role.
2. The owning domain identifies the subject, node, network and exact role purpose.
3. Role-specific credentials and eligibility evidence are reviewed.
4. The role is granted only for its intended purpose/action boundary, or the request is denied/remains pending.
5. Each role maintains independent eligibility, credentials, lifecycle, stake/collateral, reward, penalty and audit attribution.

**Failure/boundary:** a Compute Node credential cannot authorize Validator signing, Full Node or Task Verification authority, or wallet spending; Full Node status cannot confer Validator authority; Validator status cannot confer task-verification authority. Multiple roles on one host do not merge the state machines.

### WF-WP-IDENTITY-001-003 — Credential rotation, suspension, revocation and recovery

- **Active → Rotation pending → Active:** replacement evidence is checked before cutover; overlap/cutover policy remains open and must be bounded and auditable.
- **Active → Suspended:** deny new privileged actions for the affected identity/role while retaining the reason and prior evidence. Reinstatement requires an explicit reviewed transition.
- **Active/Suspended → Revocation effective:** reject new privileged actions relying on the revoked credential after the applicable effective point; retain historical attribution and signing-time evidence.
- **Recovery pending → Recovered/re-enrolled:** re-establish ownership, credential and role eligibility before restoring only the explicitly re-approved authority.
- **Unknown/interrupted transition:** keep the final state explicit; fail closed for the affected privileged operation until consumers reconcile.

Exact state names, timing, event delivery, cache invalidation, recovery quorum and historical signature-validation mechanism remain child-task/owner decisions.

### WF-WP-IDENTITY-001-004 — Validator lifecycle remains role-specific

Validator registration and participation follow the source-defined Validator Center flow and states (including pending registration, active/standby/inactive, exiting, unbonding, suspended and slashed). These validator states are not assigned to ordinary account, device or Compute Node identity. Validator eligibility/stake/penalty transitions remain governed by their own tasks and approved protocol.

### WF-WP-IDENTITY-001-005 — Task-verification committee formation

- Select a first eligible committee of 100 members.
- Select a second separate committee of 100 different eligible members; membership must be non-overlapping.
- Respect source-defined eligibility, common-ownership/concentration and conflict-of-interest constraints.
- Only a full, independent 100 + 100 set is represented as complete. If a full eligible set cannot be formed, the order remains **Pending Verification**; do not substitute an undersized or overlapping set.

Selection entropy, ownership proof, numeric concentration thresholds, conflict evidence, appeal and protocol implementation remain unapproved.

### Workflow and state-machine implementation boundary

No workflow engine, identity state table, enrollment endpoint, role-grant service, credential rotation/revocation worker, committee selector or runtime state transition implementation was found in the inspected tracked tree. These diagrams/flows define target requirements and negative/boundary oracles only.


## WP-NET-CREATE-001 — Distributed compute-network creation and ownership — MAP-WP-NET-CREATE-001-001 — 2026-12-09

**Evidence baseline:** main `bed3f8ba5b048d5f36dfd7efefd653d31f6eb8f3`; domain artifact `Production/Development/Tasks/WP-NET-CREATE-001/network-creation-domain-baseline.md` §§7–10, 12–16; read-only source §§1.1–1.2, 9.1–9.4, 14.1–14.3, 28.1–28.5 and 29. Logical requirements only; no executable workflow, persisted enum, protocol or runtime is asserted.

### WF-WP-NET-CREATE-001-001 — Create Network request and initialization

| Order | Logical action | Required guard / result | Responsible package |
|---|---|---|---|
| 1 | Receive owner creation intent with attributable operation context. | Draft only; no active Network is advertised. | WP-NET-CREATE-005 |
| 2 | Establish authorized Network Owner principal, distinct from setup device. | Missing, stale or indeterminate authority blocks preflight; device possession is not owner authority. | WP-NET-CREATE-004; WP-IDENTITY-001 prerequisite |
| 3 | Allocate a unique Network ID for the operation. | Duplicate/concurrent attempts cannot silently create multiple active Networks; allocator/transaction semantics remain child-owned. | WP-NET-CREATE-005 / child 013 |
| 4 | Bind the selected model's exact revision, provenance and licence evidence. | Mutable display name or unreviewed revision is insufficient. | WP-MODEL-001; WP-NET-CREATE-002 / children 007–008 |
| 5 | Validate the associated Partition Map revision. | Ordered, connected, acyclic stages with defined adjacent-stage I/O; Pipeline Parallelism only, not Tensor Parallelism. | WP-NET-CREATE-002 / children 007–008 |
| 6 | Evaluate host capability for each proposed assigned stage. | Compute, memory, storage, runtime/operator and network evidence must support assignment; unknown is not pass. The source's 20% headroom is not an approved fixed value. | WP-NET-CREATE-003 / children 009–010 |
| 7 | Record initial owner-authorized management state. | Management/recovery records must not exist only on the owner device; transaction details remain unselected. | WP-NET-CREATE-004/005/006 |
| 8 | Request first-node registration as a separate membership action. | Owner computer is only a candidate node; a distinct node identity and explicit admission are required. | WP-NET-CREATE-005 / child 014 |
| 9 | Confirm first-node eligibility and membership result. | Accepted, rejected, pending or indeterminate are distinct outcomes; an unknown outcome is reconciled before retry. | WP-NET-CREATE-003/004/005 |
| 10 | Expose Network as Active only after required initialization and first-node membership are confirmed. | Partial, failed or unknown initialization is never reported as Active. | WP-NET-CREATE-005; recovery prerequisites WP-NET-CREATE-006 |

### WF-WP-NET-CREATE-001-002 — Logical lifecycle and failure boundaries

The following states are domain concepts from OUT-001 §8, not final enum names or persisted values.

| Logical state | Meaning / entry guard | Failure or transition boundary |
|---|---|---|
| Draft / Request Received | Creation intent exists; no active Network. | Preflight only when required inputs are available. |
| Preflight | Owner, model/licence, configuration, partition and capability checks. | Missing or indeterminate evidence remains pending/rejected; not a pass. |
| Ready to Initialize | Required preflight guards pass. | Initialization may begin under the later child transaction contract. |
| Initializing | Network identity and initial management records are being established. | Partial failure is recoverable or compensated; never Active. |
| Registering First Node | A distinct Compute Node identity and membership request are evaluated. | Failed/indeterminate admission does not imply membership. |
| Active | Required configuration and first-node membership are confirmed. | Subsequent changes, pause, failure and recovery use their own contracts. |
| Retryable Failure | Failure is classified and last valid result known. | Retry only with proven idempotency and unchanged relevant revisions. |
| Recovery Required | State consistency or management continuity cannot be proven. | Authorized restore and integrity/revision reconciliation precede reactivation. |
| Aborted / Compensated | The attempt was safely abandoned/compensated under child policy. | New operation context; prior audit evidence is retained. |

Node connectivity states `Active`, `Inactive`, `Weak Connection` and `Unavailable` are distinct from the Network creation lifecycle. Membership outcomes `accepted`, `rejected`, `pending` and `indeterminate` are not approved persisted enum values. Transaction isolation, rollback, event delivery, retry/idempotency and registration protocol belong to WP-NET-CREATE-005; backup inventory, restore authorization, revocation and drills belong to WP-NET-CREATE-006.

### WF-WP-NET-CREATE-001-003 — First-node registration and acceptance traceability

The first-node candidate requires distinct node identity; explicit association with the target Network ID and creation operation; stage-specific resource/runtime compatibility evidence; attributable admission outcome; and binding to the exact model/partition revision. Owner identity alone does not establish hardware capability, and a capable host does not thereby become the owner.

| Acceptance | Mapped workflow | Downstream evidence still required |
|---|---|---|
| ACC-001 — unique Network identity | WF-001 orders 1–3; WF-002 Draft, Initializing and Retryable Failure. | WP-NET-CREATE-005 uniqueness, concurrency and idempotency checks. |
| ACC-002 — owner/device/node separation | WF-001 orders 2, 8–9; WF-003. | WP-NET-CREATE-004 authorization and WP-NET-CREATE-005 admission tests. |
| ACC-003 — Pipeline Parallelism partition contract | WF-001 orders 4–5. | WP-NET-CREATE-002 schema/graph and stage-boundary checks. |
| ACC-004 — capability before assignment | WF-001 order 6 and WF-003. | WP-NET-CREATE-003 measured/estimated capability evidence. |
| ACC-005 — owner management authority | WF-001 orders 2 and 7; WF-002 Active guard. | WP-NET-CREATE-004 permissions and secret-boundary checks. |
| ACC-006 — safe creation/first node | WF-001 orders 1–10; WF-002 failure transitions; WF-003. | WP-NET-CREATE-005 transaction, partial-failure, duplicate and reconciliation tests. |
| ACC-007 — owner-device-independent recovery | WF-002 Recovery Required and WF-001 order 7. | WP-NET-CREATE-006 backup integrity, authorized restore and recovery drill. |
| ACC-008 — compute/blockchain and privacy separation | WF-002 Active guard and node/owner boundary. | Security/privacy decisions and downstream controls remain open. |
| ACC-009 — child ownership | Responsibility column and downstream proof rows. | Child packages must produce their own outputs; this map does not pre-accept them. |

**Current implementation state:** only source, domain specification, Task records and mapping documents were observed. No workflow engine, network creation service, node registry, endpoint, transaction manager, persistence schema, backup executor, runtime state transition or deployed network was found in the inspected repository tree. These are source-traceable target requirements and review oracles only; no runtime/integration/recovery/Windows test is claimed.
