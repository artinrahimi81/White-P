# Distributed Compute-Network Creation and Ownership — Domain Baseline

**Task:** WP-NET-CREATE-001 — Distributed compute-network creation and ownership  
**Baseline:** 0.1.0-draft  
**Status:** Substantive domain draft; awaiting Safety, QA, Project Mapping and Senior Engineer review  
**Evidence baseline:** main commit 409ec8df40473528871aa3cb8732644dc415c295; Task workspace initialized on main by d9bd7c0d6558b08cd8b59301038a0861bdcd9824.  
**Authoritative source:** Production/task-decomposition/main-document.md, §§1.1–1.2, 9.1–9.4, 14.1–14.3, 28.1–28.5 and 29 (read-only).  
**Direct prerequisites:** WP-INIT-002, WP-ARCH-001, WP-MODEL-001 and WP-IDENTITY-001; all four are done in the pinned graph.  
**Primary consumers:** WP-NET-CREATE-002 through WP-NET-CREATE-006 and their registered execution children.  
**Artifact type:** Technology-neutral domain contract and acceptance baseline. This is not application code, a database schema, a wire protocol, a deployment design, a selected runtime or evidence of an operational network.

## 1. Purpose and interpretation

This baseline defines the integrated domain boundary for creating an owner-managed distributed AI Compute Network, assigning a selected model's ordered execution stages to eligible computers, establishing the first network member, and preserving the management state needed to operate and recover the network.

The required distributed execution architecture is Pipeline Parallelism: a model is divided into sequential executable stages; a computer executes its assigned stage and transfers the resulting intermediate data to the next stage. This must not be reinterpreted as Tensor Parallelism, which divides work within a layer and has a different communication model.

The AI Compute Network and Blockchain Network are separate infrastructures with explicit, limited integration points. Creating a compute network does not create a blockchain, enroll a blockchain validator, issue a wallet credential or grant a compute node any blockchain role. A machine may later participate in multiple roles, but each role remains separately identified, authorized and accounted for.

“Must” and “must not” express domain requirements, not proof that a software control already exists. The terms “logical record”, “proposed lifecycle state” and “domain contract” do not prescribe class names, database tables, serialization keys, endpoint names or persisted enum values.

Evidence labels:
- **Source-defined:** directly required by the read-only product source.
- **Accepted prerequisite:** inherited from a completed prerequisite Task.
- **Derived invariant:** required to make the source-defined flow coherent and testable.
- **Open decision:** deliberately not selected in this parent Task; detailed ownership remains with the named child or owner approval.

## 2. Scope and boundary

### Included
- Network identity and uniqueness.
- Separation of Network Owner principal, owner computer/device, first node identity and network membership.
- Logical ownership of Network Identity, Network Configuration, Model Manifest, Model Partition Map and management records.
- Version-pinned Pipeline Parallelism stage/assignment contract.
- Evidence required before a stage is assigned to a node.
- Create Network preflight, initialization, first-node registration and activation lifecycle.
- Retry, partial-failure, compensation and recovery outcomes.
- Management backup/restore requirements that avoid reliance on a single owner device.
- Security, privacy, trust, operational failure and child-work-package boundaries.

### Excluded
No product screen, service, coordinator, node registry, scheduler, model runtime, storage service, API, database or cryptographic mechanism is implemented here. This task does not select a Windows UI framework, language, runtime, hosting model, transport, serialization format, database, identity provider, proof/attestation method, cryptographic profile, secret-management product, backup provider, blockchain protocol, wallet custody model, payout policy or tokenomics parameter.

This task does not perform quantitative hardware profiling or a partition benchmark. It does not duplicate child deliverables. It does not modify the source specification, Task Catalog, Execution Work Breakdown, graph dependencies or accepted upstream contracts.

### Current and target state
The accepted prerequisite records and mapping artifacts exist. The selected Task's workspace and structural hand-off were created during this execution. No tracked product implementation, live Network Coordinator, model partition runtime, node admission service or operational network is claimed by this document.

The Windows Build Manifest remains pending the owner-approved WP-ARCH-020 decision. That does not block this technology-neutral domain baseline, but this Task cannot select or assume the eventual Windows technology.

The target is a coherent, reviewable domain contract for network creation and owner management, with detailed partition, capacity, owner-security, transactional-creation and backup/restore work delegated to the correct children.

## 3. Direct prerequisite contracts

| Prerequisite | Consumed output | Contract preserved |
|---|---|---|
| WP-INIT-002 | Product decomposition and source-to-task ownership map | Existing Task IDs, scope and child ownership are preserved. |
| WP-ARCH-001 | Architecture, actors, components and logical interfaces | AI Compute Network, management/ownership plane and Blockchain Network remain distinct logical responsibilities. A logical component is not automatically a process or deployed service. |
| WP-MODEL-001 | Model catalogue/provenance and model-revision baseline | Network use binds to an exact model revision and its licence/provenance eligibility; a model-family label alone is insufficient. |
| WP-IDENTITY-001 | Principal, owner, node and role identity boundaries | Owner principal, owner device, node instance, compute membership, validator and verifier roles remain distinct. An alias is not authority or proof. |

All four graph-listed edges are required and validated. No prerequisite edge is removed, downgraded or bypassed.

## 4. Domain concepts and ownership

The following are logical concepts, not final database or wire schemas.

| Concept | Responsibility | Authority / source of truth | Boundary |
|---|---|---|---|
| Network | One AI Compute Network with unique Network ID, lifecycle state and owner/model/partition references. | Network Management under Network Owner authority. | Not a blockchain network or ledger. |
| Network Owner | Authorized principal accountable for creating/managing the network. | Accepted Identity/Ownership domain. | Not the physical computer, node process, wallet or validator credential. |
| Owner Device | Physical computer used during setup and potentially eligible as a compute node. | Device/host evidence and local management context. | Possession alone is not continuing owner authority. |
| Compute Node | Separately identified participant admitted to the network and eligible for an explicit stage assignment. | Network membership/admission domain. | Membership grants no owner, full-node, validator or verifier privilege. |
| Model Revision | Immutable, provenance-bound model version eligible for the requested operation. | Model Catalogue/Provenance and publisher evidence. | A display name or mutable “latest” label is insufficient. |
| Model Manifest | Network reference to selected model identity/revision and reviewed execution metadata. | Catalogue supplies provenance; owner selects the network reference. | Full field schema is delegated to WP-NET-CREATE-002. |
| Partition Map | Versioned logical description of ordered executable stages for one Model Revision. | Model Partition Manager. | Must not mix revisions or imply Tensor Parallelism. |
| Stage | Independently assignable executable unit under the accepted model/runtime contract. | Model Partition Manager. | Not necessarily one transformer layer, block or file. |
| Stage Assignment | Proposed/active association between a stage and a Compute Node, supported by compatibility/capacity evidence. | Scheduler/Partition Manager. | Online/volunteer presence is not assignment evidence. |
| Capability Evidence | Timestamped evidence about resources, runtime/operator compatibility and network conditions for a stage. | Hardware/feasibility assessment and node capability domain. | Measured, estimated, user-declared and unavailable values must be distinguished. |
| Network Configuration | Owner-controlled settings for network creation and management. | Network Owner / Management domain. | No secrets in ordinary logs or member-visible metadata. |
| Management Record | Attributable history of creation, owner changes, configuration revisions, membership, assignment and recovery. | Management/Audit domain. | Not the blockchain ledger. |
| Backup Snapshot | Versioned, integrity-checkable recovery unit for critical management state. | Network Management / Recovery domain. | Copying a file alone does not establish a valid backup. |

### 4.1 Identity and ownership invariants

1. A Network ID identifies one network and is not reused for a different network.
2. Owner authority is attributable to an accepted principal; it is not inferred from a device ID, node ID, display alias or possession alone.
3. The owner device may also be registered as the first Compute Node, but that is a separate membership and eligibility decision.
4. First-node registration does not automatically grant Blockchain Full Node, Validator or AI Task Verification authority.
5. Ownership transfer, recovery and operator delegation are distinct events; a display name is not proof.
6. Additional management operators require an explicit authorization contract; no operator count or delegation policy is invented here.
7. Ownership, node membership, role eligibility and financial signing authority remain distinct identities and lifecycle dimensions.

## 5. Manifest and owner-management boundary

### 5.1 Logical manifest responsibilities

The network management view must be able to refer to:
- Network ID and its identity/version context.
- Accountable Network Owner principal reference.
- Selected Model identity and exact Model Revision.
- Corresponding Model Manifest and Partition Map references/revisions.
- Network Configuration revision and creation/activation state.
- Ownership/management records explaining who created, changed, recovered or transferred authority.

These are conceptual responsibilities, not a final serialized field list. Detailed manifest fields, validation schema, revision compatibility and stage-map encoding belong to WP-NET-CREATE-002. Owner principal, permissions and payout identity details belong to WP-NET-CREATE-004.

### 5.2 Management-plane assets

The product source identifies these owner-managed areas:
- Network Identity and Network Configuration.
- Model Manifest and Model Partition Map.
- Defined Tasks and Prompts.
- Reward Settings and Payout Address references.
- Ownership and Management Records.
- Required Logs and Backups.

This list describes management responsibility. It does not authorize secrets in a public manifest. Reward and payout references do not settle financial policy or wallet custody. A payout reference is opaque and authorized; private keys, seed phrases and active secrets are excluded from network metadata.

### 5.3 Management plane versus execution data plane

The management plane owns network identity, configuration revisions, owner-authorized membership/assignment decisions, model/partition references, management records and recovery orchestration.

The execution data plane carries model inputs, intermediate activations and stage outputs required by Pipeline Parallelism. It is not the source of owner identity or financial authority.

A node receives only the management metadata and stage/task context required for its assigned role. It does not automatically receive unrelated owner settings, private prompts, payout information, other nodes' identity evidence or complete management backups.

## 6. Pipeline Parallelism and stage assignment

### 6.1 Revision-bound stage map

A network binds to one exact Model Revision for a given partition-map revision. A model-family name, mutable tag or unreviewed download location cannot substitute for an accepted revision/provenance record.

The Partition Map describes an ordered set of executable stages. Its detailed contract must establish:
- Stage identity within a specific map revision.
- Stage order and immediate predecessor/successor relation.
- Model revision to which the stage belongs.
- Logical input/output boundary expected by adjacent stages.
- Stage-specific minimum resource and runtime/operator compatibility requirements.
- Whether a compatible eligible node assignment exists or the stage remains unassigned.

The stage graph must cover the required execution order without gaps, duplicate stages, incompatible cross-revision references or cycles. The complete map is treated as one coherent version; a partial update is not an active valid plan.

The final model format may represent a stage as layers, blocks, operator groups or another executable unit. The smallest independently assignable unit must be supported by the accepted model/runtime contract. The exact mapping schema belongs to WP-NET-CREATE-002.

### 6.2 Assignment evidence

An assignment can become eligible for activation only when evidence supports the match between a stage and its target node. Evidence categories include:
- Available RAM/VRAM relevant to the stage.
- CPU/GPU capability relevant to the selected model/runtime.
- Required storage and model/artifact availability.
- Runtime/operator compatibility for the exact revision and stage.
- Network quality relevant to stage hand-off.
- Current resource limits and existing commitments.
- Evidence timestamp, measurement context and confidence/limitations.

A report distinguishes measured values, estimates, user-declared limits and unavailable measurements. Unknown is not pass. Total RAM/VRAM or a generic “GPU compatible” label is not sufficient proof that a particular stage can execute.

WP-NET-CREATE-003 owns profiling, benchmark evidence, resource-capacity decisions and reserve-margin analysis. The source's initial 20% headroom is a requirement to evaluate, not an approved fixed threshold in this parent. No measured capacity, throughput or performance result is asserted here.

### 6.3 Ordered data hand-off

1. Bind task input to the exact model and partition revision.
2. Send the authorized input context to the first assigned stage.
3. Execute the stage and produce output for its expected successor.
4. Accept successor input only for the matching task, model revision, partition-map revision and stage-order context.
5. Continue in defined order until the final stage returns a result.
6. Surface a stage failure, missing successor, stale assignment or revision mismatch as incomplete/failed execution, never a successful response.

The exact data envelope, authentication, transfer transport, serialization, timeout, retry and intermediate-data integrity protocol are not selected here. The detailed partition contract belongs to WP-NET-CREATE-002; a shared wire/API choice requires architecture approval and consumer reconciliation.

### 6.4 Tensor Parallelism exclusion

Pipeline Parallelism is the required architecture for this baseline. Any future intra-layer tensor-splitting proposal is a different architecture decision requiring explicit compatibility, communication and owner-approval analysis. It must not be introduced implicitly by describing a stage as distributed.

## 7. Create Network preflight and initialization

### 7.1 Preflight guards

Before a network is persisted/advertised as active, the workflow must establish:
- An authorized Network Owner principal and authority to perform this operation.
- A selected model whose exact revision/provenance and applicable licence eligibility were reviewed by the model domain.
- A valid Model Manifest reference and compatible Partition Map revision.
- Credible owner-device resource evidence for any stage it proposes to execute.
- Internally consistent configuration without unapproved secret/publication data.
- Required initial management-state persistence and recovery prerequisites.
- A unique Network ID allocation decision safe under retries and concurrent attempts.

Missing, stale or indeterminate prerequisites are not affirmative validation results.

### 7.2 Logical creation sequence

1. **Request received:** capture owner intent and a unique operation context. No active network is advertised.
2. **Identity established:** bind the request to an authorized owner principal. The owner device remains a separate host identity.
3. **Network identity allocated:** allocate one unique Network ID under the accepted identity boundary.
4. **Model bound:** select the exact Model Revision and associate its Model Manifest reference.
5. **Partition plan validated:** associate a coherent Partition Map revision and validate that the ordered stages are defined.
6. **Capacity evidence evaluated:** evaluate the owner machine against the stage(s) it proposes to run; missing evidence blocks that assignment.
7. **Management state recorded:** persist initial configuration and required ownership/management records under the approved management responsibility.
8. **First-node registration requested:** treat the owner computer as a candidate first member, not as a member merely because it owns the network.
9. **First-node eligibility confirmed:** register a distinct Compute Node identity and membership only after node identity, resource/runtime compatibility and admission conditions pass.
10. **Network activated:** advertise as active only when required initialization, first-node membership and recovery preconditions succeed.

WP-NET-CREATE-005 owns the detailed transaction boundary, persistence semantics, rollback/compensation and registration protocol. This parent establishes the observable success/failure boundary only.

### 7.3 Idempotency and partial initialization

A repeated creation request for the same operation must not silently allocate multiple active networks, duplicate the first node, overwrite a later configuration revision or repeat external side effects. An identical retry may resume or return the existing outcome only when request-equivalence and identity rules are proven by the later contract.

The domain distinguishes:
- No Network ID allocated.
- Identity allocated but configuration not committed.
- Initial management state recorded but first node not registered.
- First node registered but activation unconfirmed.
- Active network with coherent model/partition references.
- Partial failure requiring safe retry, compensation or recovery.

No partially configured network may be advertised as active. Whether a failed attempt is rolled back or retained as a recoverable draft is a child-owned persistence decision; the visible state must remain truthful.

## 8. Proposed logical lifecycle

These are domain concepts, not final enum names or stored field values. WP-NET-CREATE-005 owns the detailed state machine and transactional behavior.

| Logical state | Meaning and entry guard | Failure/exit boundary |
|---|---|---|
| Draft / Request Received | Owner starts a creation attempt; no active network exists. | Move to preflight only when required inputs are available. |
| Preflight | Evaluate owner, model revision/licence, configuration, partition and capability prerequisites. | Missing/indeterminate evidence blocks initialization; no active network is exposed. |
| Ready to Initialize | Required preflight checks pass. | Initialization may start under the later transaction contract. |
| Initializing | Network identity and initial management records are being established. | Partial failure remains recoverable or compensated. |
| Registering First Node | Candidate first member is registered as a distinct Compute Node. | Failed admission does not imply membership or active network. |
| Active | Required initial configuration and first-node membership are confirmed. | Later owner-approved changes, pause, failure or recovery follow their own contracts. |
| Retryable Failure | Failure is classified and the last valid state is known. | Retry only with idempotent semantics and unchanged relevant revisions. |
| Recovery Required | State consistency or owner/control-plane continuity cannot be proven. | Return to valid state only after authorized restore and integrity checks. |
| Aborted / Compensated | Attempt was safely abandoned or compensated. | New attempt gets a separate operation context; prior audit evidence remains. |

The source-defined node connection states Active, Inactive, Weak Connection and Unavailable remain separate from this network-creation lifecycle. Ongoing node health, member pause/exit, failover and task execution are not defined by the state names above.

## 9. First-node registration

The source creation flow registers the owner's computer as the first member after identity, model/partition references and management settings are established. This does not collapse Network Owner and Compute Node into one identity.

The first-node candidate must have:
- A distinct technical node identity and attributable registration.
- Compatibility evidence for each stage assigned to it.
- Explicit resource limits and current availability.
- An authorized association with the target Network ID.
- A clear membership outcome: accepted, rejected, pending or indeterminate.
- A record tying registration to the creation operation and the relevant model/partition revision.

An owner identity check alone does not prove that the owner's hardware can execute the selected stage. A capable machine does not thereby become the Network Owner. A duplicate registration attempt must not produce duplicate membership records or conflicting active assignments. An unknown registration outcome must be reconciled before another possibly duplicative action is issued.

WP-NET-CREATE-005 owns the detailed first-node registration/initialization contract. WP-NET-CREATE-004 owns detailed owner principal/permissions/payout identity and configuration/secrets boundaries.

## 10. Management backup and recovery

### 10.1 Critical state

The management responsibility includes Network Identity, Network Configuration, Model Manifest and Partition Map references, Defined Tasks and Prompts, Reward Settings and Payout Address references, Ownership/Management Records, required logs and backups. WP-NET-CREATE-006 owns the final backup package inventory.

### 10.2 Minimum recovery invariants

- Critical management state must not exist only on the owner computer.
- A backup is versioned and attributable to the network and management revision it represents.
- Integrity can be checked before restored state is trusted.
- Restore does not silently revert the model revision, partition map or configuration without exposing the version difference.
- Restore requires an authorized owner/recovery decision; possession of a backup alone is not authority to assume management.
- A replaced/lost owner device can have stale authority removed when the accepted identity/security mechanism permits.
- After restore, network identity, owner reference, model/partition references, membership and management records are reconciled before activation.
- Recovery records remain auditable; restoration does not erase actor, reason or restored revision.
- Private keys, credentials, recovery secrets and private prompts are excluded from ordinary logs, member payloads and public-chain metadata.

### 10.3 Confidentiality and integrity

Encryption at rest/in transit are security concerns in the source, but this parent does not select an algorithm, key store or backup provider. Confidentiality does not prove backup integrity, and an integrity checksum does not provide authorization or confidentiality. WP-NET-CREATE-006 owns the backup package, validation, restore workflow and recovery drill. One copy on the original owner machine is not an acceptable recovery design.

## 11. Security, trust, privacy and operational boundaries

1. Only an authorized owner principal or explicitly delegated actor can change owner-controlled network management state.
2. Technical node identity and membership must be verifiable under an approved mechanism; this baseline does not choose it.
3. A Compute Node receives only management metadata and stage/task context needed for its role.
4. Compute membership does not create Blockchain Full Node, Validator, Task Verification, Wallet or Treasury authority.
5. Owner/management, compute, blockchain, validator, task-verifier, wallet and treasury credential purposes remain distinct; no common credential is assumed.
6. Secrets do not enter logs, public manifests, public blockchain records or member-visible payloads.
7. Distributed nodes may see the intermediate model data they process. Transport encryption does not conceal that data from the receiving node. Sensitive inputs must be minimized and distributed-processing disclosure must be explicit.
8. Network use binds to the accepted model revision and provenance/licence review; model name alone is not authorization.
9. A peer-provided payload is not executed merely because it originates from a network member. Runtime isolation and software-signature controls remain implementation/security work.
10. Repeated operations must be bound to the correct operation/revision context and must not duplicate creation or membership side effects.
11. Loss of the original owner device must not imply that critical management state is irrecoverable.
12. Connectivity gaps and conflicting management revisions remain explicit; stale state is not silently treated as current.
13. Node presence or volunteer status does not establish stage suitability, integrity or trust.
14. Identity data, private prompts, customer inputs, payout references and recovery evidence require data minimization and an approved legal/retention policy; this parent does not invent that policy.

## 12. Failure and recovery scenarios

| Scenario | Required outcome | Evidence expected from detailed child |
|---|---|---|
| Duplicate Network ID / allocation collision | One identity wins under a defined uniqueness rule; no duplicate active network. | Collision negative case and uniqueness proof — WP-NET-CREATE-005. |
| Owner authority absent/indeterminate | Creation remains blocked/pending; no authorized management state is committed. | Unauthorized-owner negative case — WP-NET-CREATE-004. |
| Model revision/licence evidence unavailable | Model is not eligible; no active partition plan. | Exact-revision/provenance negative case — WP-NET-CREATE-002. |
| Partition map has gap/cycle/revision mismatch | Plan rejected or remains draft; no assignment/activation. | Stage graph boundary cases — WP-NET-CREATE-002. |
| Node capacity/runtime compatibility unknown | Assignment remains unassigned/pending; capacity is not guessed. | Unknown-measurement case and benchmark evidence — WP-NET-CREATE-003. |
| Owner device cannot run required stage | Owner identity alone cannot make the network active. | First-node eligibility rejection — WP-NET-CREATE-003/005. |
| Failure during management persistence | No partially configured active network; retryable/recovery-required state is explicit. | Failure injection and reconciliation — WP-NET-CREATE-005. |
| Failure after node registration but before activation | Registration and operation are reconciled; retry does not duplicate membership. | Idempotent retry/partial-commit case — WP-NET-CREATE-005. |
| Backup missing, stale or integrity-invalid | Restore rejected or explicitly degraded; invalid state is not trusted. | Backup inventory/version/integrity-negative case — WP-NET-CREATE-006. |
| Original owner device lost | Recovery proceeds only through authorized recovery; device is not the sole copy. | Replacement-device restore drill and stale-authority revocation — WP-NET-CREATE-004/006. |
| Compute node attempts owner or blockchain administration | Deny unless a separate explicit role/authority is granted. | Cross-role denial tests — WP-NET-CREATE-004. |
| Intermediate data exposed beyond required stage | Reject/minimize transfer and surface privacy consequence. | Data-scope review and negative disclosure case — Safety/child reviews. |

## 13. Child work-package ownership

This parent supplies shared invariants; each child owns its detailed deliverable. Parent acceptance must not mark a child done, pre-create its workspace or duplicate its complete output.

| Child | Detailed responsibility | Parent hand-off | Non-duplication boundary |
|---|---|---|---|
| WP-NET-CREATE-002 | Model Manifest/Partition Map detail, stage descriptors, model-revision binding, compatibility predicates and stage validation. | Consume §§5–6 and ACC-003/004. | Does not redo owner configuration, transactional initialization or backup. |
| WP-NET-CREATE-003 | Profiling method, resource measurements, benchmark protocol, stage-capacity decision and reserve-margin evidence. | Consume capability evidence categories and assignment guard in §6. | Does not invent stage structure or owner authorization; 20% reserve remains provisional until approved. |
| WP-NET-CREATE-004 | Owner principal/permissions/payout identity, management configuration ownership, secret classification, access, rotation and recovery authority. | Consume §§4–5 and §§10–11. | Does not implement create transaction or backup drill package. |
| WP-NET-CREATE-005 | Transactional initialization, unique ID allocation, idempotency, first-node registration, activation/rollback and recovery workflow. | Consume §§7–9 and failure cases in §12. | Does not define complete partition schema, benchmark method or backup package. |
| WP-NET-CREATE-006 | Backup inventory/package, versioning/integrity, secure backup, restore workflow, owner-device replacement and recovery drill. | Consume §10 and owner/lifecycle dependencies. | Does not redefine identity provider, custody technology or creation transaction. |

The registered execution children retain their separate ownership: WP-NET-CREATE-007/008 refine model-partition responsibilities; 009/010 own profiling and benchmark; 011/012 own owner identity/permissions and management secrets; 013/014 own initialization and first-node registration; 015/016 own management backup/restore. Their existing graph prerequisites remain unchanged.

## 14. Open decisions

| Decision | Status / next owner | Not assumed by this baseline |
|---|---|---|
| Windows UI framework, product runtime and build target | Pending owner approval under WP-ARCH-020 | No language, framework, executable target or installer. |
| Manifest wire/persistence representation | Open; WP-NET-CREATE-002 and approved architecture | No JSON/protobuf/database/ORM or endpoint. |
| Hardware profile, benchmark method and reserve | Open; WP-NET-CREATE-003 and owner review | No actual capacity/speed/throughput; 20% is not finalized. |
| Owner identity provider, proof and delegated administration | Open; WP-NET-CREATE-004 / owner approval | No identity provider, attestation or proof issuer. |
| Cryptographic profile and key custody | Open; Safety/identity security and owner approval | No algorithm, key format, HSM, TPM, wallet or vault. |
| Transaction store and initialization atomicity/compensation | Open; WP-NET-CREATE-005 and approved architecture | No transaction manager or persistence technology. |
| Backup storage, encryption and recovery-key provider | Open; WP-NET-CREATE-006 and owner approval | No cloud provider, backup topology or custody design. |
| Compute transport, message protocol and data format | Open; WP-NET-CREATE-002/005 plus architecture | No HTTP/RPC, QUIC/TCP, event bus or serialization format. |
| Reward settings and payout policy | Open; reward/wallet/settlement tasks and owner decisions | No economic amount, split or tokenomics rule. |
| Privacy legal basis, consent, residency and retention | Open; Safety/legal and owner decision path | No jurisdictional or retention policy is represented as approved. |

## 15. Acceptance hand-off

This baseline is ready for specialist review, not final parent-task closure.

- **ACC-001:** unique Network ID identity and no reuse/collision ambiguity.
- **ACC-002:** owner principal, owner device and first node remain distinct.
- **ACC-003:** exact model revision and ordered, connected, acyclic Pipeline Parallelism stage contract; no Tensor Parallelism assumption.
- **ACC-004:** assignment requires relevant compatibility/capacity evidence; unknown/estimated values are not misrepresented as measured.
- **ACC-005:** Network Owner management responsibilities and plane separation are explicit.
- **ACC-006:** safe preflight, initialization, idempotency, first-node registration and active-state guards are explicit.
- **ACC-007:** backup/restore requirements avoid owner-device single point of failure and preserve revision/ownership integrity.
- **ACC-008:** compute/blockchain and trust/privacy boundaries remain separate.
- **ACC-009:** child work packages have distinct deliverables, consumers and acceptance hand-offs.

Safety review examines owner authority, management assets, secrets, recovery and privacy boundaries. QA maps positive, negative, retry, partial-failure and recovery scenarios to each criterion. Project Mapping reconciles source, artifact, mapping partitions, acceptance and downstream ownership. Senior Engineer performs final independent acceptance. No review outcome is pre-judged here.

## 16. Source traceability

| Source | Requirement consumed |
|---|---|
| §§1.1–1.2 | Pipeline Parallelism; separation of model execution, management/ownership and Blockchain Network. |
| §9.1 | Model selection and independently executable stage boundary. |
| §9.2 | Hardware resources, runtime/network compatibility, capacity estimation, 20% headroom and benchmark evidence. |
| §9.3 | Network Owner and owner-managed information; protected/backed-up management state; no owner-device-only critical copy. |
| §9.4 | Create Network sequence and owner computer as candidate first member. |
| §§14.1–14.3 | AI Compute Network components, separate Blockchain Network and distinct node roles. |
| §§28.1–28.5 | Node, data, key, file and operational security threats and boundaries. |
| §29 | Internet latency, heterogeneous hardware, node failure, owner-device centrality and benchmark limits. |

**Review note:** This is the first substantive domain draft for WP-NET-CREATE-001. It intentionally leaves detailed model/partition, profiling, owner/secrets, transactional initialization and backup package deliverables to registered child work packages. It does not claim an implemented network or a selected technology.