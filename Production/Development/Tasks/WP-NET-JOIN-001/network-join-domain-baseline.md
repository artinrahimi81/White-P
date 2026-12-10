# Existing-Network Admission and Resource Allocation — Domain Baseline

**Task:** WP-NET-JOIN-001 — Existing-network admission and resource allocation  
**Baseline:** 0.1.0-draft  
**Status:** Substantive domain draft; awaiting Safety Engineer, QA/Testing Engineer, Project Mapping Engineer and Senior Engineer review  
**Evidence baseline:** main commit `5269c15e951f7baf035290270f5d3a49dbe39389`  
**Authoritative source:** `Production/task-decomposition/main-document.md`, §§10, 14, 17 and 28 (read-only)  
**Accepted prerequisites:** WP-INIT-002, WP-NET-CREATE-001 and WP-IDENTITY-001  
**Primary consumers:** WP-NET-JOIN-002 through WP-NET-JOIN-005 and their registered leaves  
**Artifact type:** Technology-neutral domain architecture, lifecycle and acceptance contract. This is not application code, a database schema, a wire protocol, a cryptographic design, an admission-policy approval or evidence of an operational join service.

## 1. Purpose and interpretation

This baseline defines the domain boundary for admitting a candidate computer into an existing AI Compute Network. It connects the source-defined seven-step user journey to the identity, model/runtime, capability, resource-consent, owner-approval, node-registration and member-lifecycle responsibilities required by downstream implementation.

The central invariant is:

> A candidate is not an active network member merely because it knows a Network ID, possesses an invitation, passes a hardware preflight, submits a request, owns a computer or displays a familiar alias. Active membership requires a valid admission decision by the Network Owner or an already-authorized delegate, followed by registration of a separately verifiable Compute Node identity under the target Network ID.

The words **must** and **must not** express domain requirements. They do not prove that a current executable, service, policy engine, cryptographic control or runtime enforcement mechanism exists. Logical states and records in this baseline are conceptual; their final persisted names, field layouts and serialization remain with the designated child and approved architecture tasks.

Evidence labels used below:

- **Source-defined:** directly required by the read-only product specification.
- **Accepted prerequisite:** inherited from a completed and evidenced prerequisite Task.
- **Derived invariant:** required to make the source-defined flow coherent, secure and testable.
- **Open decision:** deliberately not selected in this Task and requiring the designated child, architecture process or owner decision.

## 2. Scope and boundaries

### 2.1 Included

- Entry through a Network ID or invitation, followed by discovery of information the candidate is authorized to see.
- Separation of user/owner principal, network identity, technical node identity, host/device, invitation, join request, membership and display alias.
- Review of the selected model revision, runtime compatibility, required resources and ordered Pipeline Parallelism stages.
- Evidence-based candidate preflight and stage suitability.
- Explicit user control over CPU, GPU, RAM, VRAM and bandwidth contribution.
- Submission, review, approval or denial of a join request.
- Registration and activation of a distinct Compute Node membership only after approval.
- Voluntary pause, withdrawal, outstanding-work handling, recovery and auditable state changes.
- Trust boundaries, security/privacy requirements, failure outcomes and child-task ownership.

### 2.2 Excluded

This Task does not implement a Windows UI, discovery service, invitation issuer, network coordinator, node registry, resource probe, scheduler, node agent, API, database, storage system, transport, cryptographic protocol, executable or operational network. It does not perform hardware benchmarks or claim measured network capacity.

This Task does not select an identity provider, proof/attestation method, invitation token format, token entropy or expiry, cryptographic algorithm, key custody mechanism, endpoint naming, serialization, persistence technology, network transport, admission algorithm, resource default, numeric quota threshold, telemetry retention period, privacy legal basis or jurisdictional policy.

This Task does not define blockchain membership, validator admission, AI Task Verification eligibility, wallet authority, stake, tokenomics, reward amounts or financial settlement. It does not duplicate the detailed contracts assigned to WP-NET-JOIN-002..005 and their leaves.

### 2.3 Current state versus target state

The repository contains accepted upstream domain and identity specifications and this Task's coordination records. The join baseline is a specification deliverable, not a deployed workflow. There is no evidence in this Task that a candidate can currently discover a live network, run a hardware preflight, submit a request, obtain approval or register a node in a running product.

The Windows Build Manifest remains `pending_decision` under WP-ARCH-020. This domain baseline is technology-neutral and does not resolve or bypass that decision.

## 3. Accepted upstream contracts

| Prerequisite | Consumed contract | Join-domain consequence |
|---|---|---|
| WP-INIT-002 | Canonical product decomposition, Catalog and compute-network work breakdown | Preserve the real Task IDs, direct prerequisite edges and ownership of WP-NET-JOIN-002..005 and WP-NET-JOIN-006..013. |
| WP-NET-CREATE-001 | Network identity, owner authority, model/revision references, management/execution-plane boundary and Pipeline Parallelism stage model | Reuse the existing Network ID and Network Owner concepts. Do not invent a second network identity model or treat a compute node as an owner. |
| WP-IDENTITY-001 | Principal, owner, host/device, node, role identity, authorization and credential-purpose boundaries | Reuse distinct identity concepts. A display alias, device label or wallet address is not proof of identity, ownership, authorization or admission. |

The network-creation baseline establishes that the AI Compute Network and Blockchain Network are independent infrastructures with explicit, limited integration points. The management plane owns network identity, owner-authorized membership/assignment decisions, configuration and management records. The execution data plane carries the model inputs, intermediate activations and stage outputs required by Pipeline Parallelism. A joining node receives only information needed for its admitted role and assignments.

The identity baseline establishes that owner-to-network association and node-to-network membership are separate relationships. A device is a host, not a person or role credential. Co-hosted node roles retain distinct identity, eligibility, authorization, credentials and accounting. This Task reuses those boundaries; it does not establish a new identity provider or proof technology.

## 4. Actors, logical entities and ownership

The following concepts are domain responsibilities, not prescribed classes, database tables or serialized field names.

| Concept | Meaning and owner | Required boundary |
|---|---|---|
| User / Principal | The authenticated person or organization actor represented by the accepted identity domain. | A principal is not identified merely by an alias, host label, wallet address or invitation string. |
| Network Owner | The principal accountable for managing the target AI Compute Network. | Owner authority comes from the accepted ownership/authorization relationship, not from possession of a device or invitation. |
| Authorized Delegate | A principal granted a bounded network-management permission by the owner under an approved authorization contract. | Delegation must be explicit, attributable, scoped and revocable. No delegate mechanism or default permission set is selected here. |
| Network | The existing AI Compute Network identified by its accepted Network ID. | Network identity is not a blockchain Network ID and is not recreated during a join attempt. |
| Host / Device | The physical computer that may contribute resources. | A host identifier or device fingerprint is not, by itself, a person, owner, node identity or admission proof. |
| Candidate Node | The proposed technical participant before membership is active. | Candidate status permits only the bounded pre-admission actions defined by the approved flow. |
| Compute Node Identity | A technically verifiable identity for a node instance, based on the accepted identity domain. | It is separate from the human-readable alias and from the physical host. The proof method remains open. |
| Display Alias | A human-readable label shown to people. | Display only. It never authenticates, authorizes, proves ownership, grants a role or establishes uniqueness. |
| Invitation | A bounded reference or capability that may let a candidate begin a request flow. | It is not owner authority, a node identity, an approval decision or active membership. Exact token mechanics remain open. |
| Join Request | An attributable request by a candidate to be considered for membership in one target Network. | It records intent and review context; submission does not activate membership. |
| Preflight Assessment | A version/context-bound report of compatibility, resource evidence and limitations. | It is evidence for a decision, not a promise of performance or automatic owner approval. |
| Resource Contribution Policy | The candidate owner's explicit limits on resources offered to the network. | Only user-approved limits may be considered. Actual enforcement locations and numeric defaults are delegated or remain open. |
| Membership Record | The result of owner authorization and node registration for one network. | Membership must reference the network, node identity, authorization result and effective lifecycle state without merging unrelated roles. |
| Admission Audit Record | Attributable history of request, preflight version, owner decision, registration, pause, exit and recovery. | It must not expose secrets or unnecessary personal/host data to unauthorized consumers. |

### 4.1 Identity and membership invariants

1. Network ID, principal identity, Network Owner relationship, host/device identity, Compute Node identity, invitation identity, join-request identity, membership identity and display alias are distinct concepts.
2. An alias cannot substitute for technical node identity or proof of ownership/authorization.
3. Possession of a Network ID or invitation is insufficient to become a member.
4. A candidate's identity evidence must be verified to the degree required by the accepted identity domain before privileged membership activation. Unknown or unverified identity evidence is not a pass.
5. The Network Owner or a delegate with the specific approved admission permission is the authority for the owner decision. A candidate cannot approve itself.
6. Owner approval and node registration are both required before the membership is active.
7. Registration is scoped to one target AI Compute Network. It does not implicitly register the same node into another network.
8. Membership does not grant network ownership, management delegation, Blockchain Full Node, Blockchain Validator, AI Task Verification Node, wallet-signing or financial authority.
9. If one host runs more than one role, every role retains its own identity, eligibility, authorization, credential purpose, records and accounting.
10. Suspension, revocation, key rotation, recovery or removal of one role must not silently confer, erase or restore authority in another role.

## 5. Source-defined seven-step join journey

The seven steps below preserve the order and meaning of source §10. They describe the integrated domain journey; detailed invitation, discovery, preflight, quota, approval and lifecycle mechanics remain assigned to the child work packages.

| Step | Candidate / owner action | Required output or decision | Guard and state consequence |
|---|---|---|---|
| 1. Identify or enter the network | Candidate enters a Network ID or receives an invitation and begins network discovery. | A target network context and the minimum discovery information the requester is authorized to see. | No invitation or Network ID grants owner rights or active membership. Private-network discovery must not disclose whether an unauthorized target exists. |
| 2. Inspect model and resources | Candidate reviews the selected model/revision, runtime requirements, stage/resource requirements and contribution context exposed by the network. | A reviewable set of model/runtime requirements and requested contribution context. | Requirements must refer to a specific accepted model revision and compatible partition context; mutable labels alone are insufficient. |
| 3. Check local hardware | Candidate performs or obtains a preflight assessment for the local host and node environment. | Capability evidence with provenance, timestamp, units, measurement limitations and model/runtime context. | Missing, stale, estimated or unknown capability is not silently treated as a measured pass. |
| 4. Estimate executable stages | The preflight evaluates which ordered Pipeline Parallelism stages may fit the candidate's evidenced resources and runtime compatibility. | Stage-suitability results, including unsupported or unknown stages and reasons. | An estimate is not an execution guarantee or a stage assignment. Do not substitute Tensor Parallelism. |
| 5. Determine assignable resources | Candidate explicitly sets the resources it is willing to contribute, including CPU, GPU, RAM, VRAM and bandwidth limits. | A user-controlled contribution proposal and the constraints that the admission/scheduling path must respect. | No contribution may exceed the currently effective user-approved limits. Numeric defaults and policy thresholds are not chosen here. |
| 6. Submit join request | Candidate submits the request with the target Network, verifiable node identity reference, preflight context and contribution proposal required by the approved contract. | An attributable request pending owner review. | Submission does not activate membership, change ownership or grant execution assignments. Retries must not silently create duplicate active memberships. |
| 7. Owner approval and node registration | Network Owner or specifically authorized delegate approves or denies; after approval, the node is registered under the target Network. | Recorded decision and, only after successful registration, an active membership record. | Denial leaves the candidate inactive. Approval without successful registration is not active membership. Registration failure must be recoverable and auditable. |

## 6. Lifecycle model and transition invariants

The following is a conceptual lifecycle for domain review. It does not prescribe persisted enum values, endpoint names, event names or a storage schema. Child tasks must define the final detailed transitions without weakening these invariants.

| Conceptual state | Meaning | Permitted next outcomes |
|---|---|---|
| Discovered / identified | A target network context is available to the candidate through an authorized discovery path and the initiating principal/candidate context is identified. | Preflight, request preparation, or a disclosure-safe failure. |
| Preflight pending | Required model/runtime/capability evidence is being collected or evaluated. | Preflight ready, unsupported/insufficient, unknown, stale or failed. |
| Preflight ready | Evidence is sufficiently current and relevant to support a candidate request. | Contribution review and request submission. It is not admission. |
| Request submitted | An attributable request has been accepted for owner review. | Pending review, withdrawn, denied or expired according to the eventual contract. |
| Pending owner review | The authorized decision-maker has not yet issued a valid result. | Approved, denied, expired, cancelled or re-review where the governing policy requires it. |
| Approved | The owner decision is valid for this candidate, target network and request context. | Registration pending, or a recorded failure/reversal before activation. |
| Registration pending | The approved candidate's technical node identity and membership record are being registered. | Active only after registration succeeds; otherwise retryable or failed/inactive. |
| Active | Owner approval and node registration are both verified and current. | Paused, draining, suspended, revoked or exit requested under authorized transitions. |
| Paused | The member has stopped accepting new assignments under an explicit pause action or approved policy. | Active after required revalidation, draining, or exit. |
| Draining / exit requested | New work is stopped while outstanding assignments are completed, handed off or safely cancelled. | Removed after required reconciliation, or a recoverable failure state. |
| Removed / revoked | Membership is no longer authorized for new work. | A new request may be required for future participation; historical audit attribution is retained. |
| Failed / recovery required | A material failure prevents safe continuation or a transition could not be completed. | A bounded retry, compensation, re-review or terminal inactive outcome, according to the owning child contract. |

### 6.1 Activation invariant

A membership may be represented as active only when all of the following remain true:

- The target Network ID is valid and the request is scoped to that network.
- The candidate's Compute Node identity has the required accepted verification evidence.
- The owner decision is attributable to the Network Owner or a delegate authorized for this exact action.
- The decision applies to the submitted candidate, network and request context and has not been superseded, withdrawn or revoked.
- The node registration has succeeded and is linked to the approved membership.
- The effective contribution limits and any required compatibility conditions are available to the systems that may assign work.
- No known suspension, revocation, stale authorization or unresolved safety condition invalidates admission.

A successful invitation redemption, a green-looking preflight, network discovery, a submitted request, an owner-device match or a display alias must never independently satisfy this invariant.

### 6.2 Idempotency and stale-decision invariant

Repeated submissions, approval messages or registration retries must not create duplicate active memberships, bypass owner review, change the target Network ID or silently overwrite a later decision. A retry may resume or return a prior result only when the future contract proves request equivalence and authorization are still valid.

A preflight or approval based on an outdated model revision, node identity, authorization state or resource proposal must not be silently applied to a materially different request. The owning child defines revision binding and revalidation rules.

## 7. Preflight, capability evidence and Pipeline Parallelism stage fit

Preflight is a decision-supporting assessment. It must distinguish what is measured, estimated, declared, stale, unavailable or unknown. Every material result must be tied to the candidate host/node context, exact model/runtime revision where relevant, and the observation context needed to interpret it.

### 7.1 Evidence classes

| Evidence class | Meaning | Admission interpretation |
|---|---|---|
| Measured | Directly observed by an identified probe or accepted measurement source, with units and observation context. | May support a decision within its stated scope and freshness; it is not a universal execution guarantee. |
| Estimated | Calculated or inferred from declared or measured inputs using a stated method and assumptions. | Must remain labelled as an estimate and include limitations/confidence. It cannot be represented as observed capacity. |
| User-declared | A value or limit explicitly supplied by the device owner, including a resource cap or availability preference. | It expresses consent or a claim, not proof that the machine can deliver that capacity. |
| Stale | Previously valid evidence outside the freshness requirement established by the responsible child/approved policy. | Must not be presented as current; re-probe or mark unavailable/unknown. |
| Unavailable / unknown | The measurement, version, probe or source is absent or inconclusive. | Unknown is not pass. Unsupported conclusions must not be inferred. |

Each evidence item should identify, where applicable: subject (host/node), metric and unit, source/probe, collection time, sample interval or observation context, exact model/runtime/partition revision, method/version, result class, confidence/limitations and any failure or missing field. The detailed record schema belongs to WP-NET-JOIN-003 and architecture approval where it crosses a shared interface.

### 7.2 Compatibility dimensions

Preflight must consider the actual requirements of the selected model revision and the candidate's intended contribution, including:

- Runtime and operator/kernel compatibility for the supported model revision.
- Required model/artifact availability, integrity and licence/provenance eligibility inherited from the model domain.
- CPU/GPU capability relevant to the specific stage rather than a generic device label.
- RAM/VRAM headroom and existing resource commitments.
- Required storage and any required local model/stage artifacts.
- Network bandwidth, latency, stability and transfer characteristics relevant to the stage hand-off.
- Current user-approved limits, availability/pause preference and other active assignments.
- Platform, driver and runtime compatibility evidence, with unsupported/unknown values visible.

An assessment must not claim a node can run a stage merely because total RAM is large enough, a GPU is present, a generic “compatible” label exists or another model revision worked previously.

### 7.3 Stage suitability

The compute architecture is Pipeline Parallelism. A model is divided into sequential executable stages, and a node is considered for a stage only against the accepted model revision, partition-map revision, stage requirements and relevant capability evidence.

A suitability result describes whether the available evidence supports consideration of a stage assignment. It does not itself assign a stage, activate the node, reserve capacity or promise throughput. An unsupported stage must state the limiting evidence or missing prerequisite. A partially supported pipeline must not be represented as a complete executable pipeline.

Tensor Parallelism is not an alternative interpretation of the join workflow. Any future proposal to change the required compute architecture is a separate architecture decision and must not be introduced implicitly in this baseline.

## 8. User-controlled resource contribution and enforcement boundary

The candidate's owner must be able to set limits for the resource dimensions named in source §10:

- CPU
- GPU
- RAM
- VRAM
- Network bandwidth

The wider resource model may later include storage, duty time, availability windows or other dimensions only where their owning task and source/approved requirements justify them. This Task does not silently expand the current source-defined minimum.

### 8.1 Resource-limit invariants

1. A resource limit is an explicit contribution constraint set or confirmed by the device owner; it is not inferred solely from hardware capacity.
2. The effective limit must be distinguishable from measured total capacity, currently free capacity, an estimate and a proposed target allocation.
3. A scheduler or assignment decision must not authorize work that exceeds the effective user-approved cap or conflicts with current commitments.
4. Unknown capacity, unavailable telemetry or stale evidence cannot be treated as unlimited capacity.
5. Lowering a limit or pausing participation must take effect at a defined safe transition. New work must stop before an existing assignment is assumed safe to terminate.
6. A failed enforcement or inability to confirm the effective cap must fail closed for new assignments rather than silently over-allocate.
7. Numeric defaults, maximum percentages, reserve margins, scheduling priorities, enforcement algorithms and safe-point timing thresholds remain open until approved by the owning tasks/owner.

### 8.2 Enforcement responsibilities

- **Resource owner / local host:** supplies the user's explicit contribution intent and is the authority for changing that local consent.
- **Local resource enforcement boundary:** must prevent the local contribution from exceeding the effective approved limits. Its concrete component, isolation mechanism and operating-system integration remain unselected.
- **Network admission/management boundary:** records the accepted contribution proposal and any owner decision or policy condition; it must not manufacture consent.
- **Scheduling/assignment boundary:** consumes the current accepted limits and capability evidence before assigning a stage; it must not infer extra capacity from stale measurements.
- **Audit boundary:** records attributable changes to limits, pause, assignment eligibility and relevant decisions without exposing unnecessary personal data or secrets.

These are responsibility boundaries, not claims that the respective software components currently exist or enforce the rules.

## 9. Owner review, authorization and node registration

### 9.1 Request contents at the domain level

The request must be attributable and sufficiently bound to:

- The target AI Compute Network.
- The requesting principal and candidate node identity reference.
- The relevant discovery/invitation context, where used.
- The preflight assessment and the model/runtime/partition context it evaluated.
- The user's contribution proposal and the revision/effective context of those limits.
- A unique request context that supports audit and safe retry.

This is a conceptual information requirement, not a final field list or JSON/API schema. WP-NET-JOIN-002, WP-NET-JOIN-003 and the approved architecture own the detailed representations.

### 9.2 Decision authority

The Network Owner, or a delegate with an explicit and current admission permission, is the decision authority. The authorization check must be bound to the target network and the requested action.

The following are not substitutes for that authority:

- The candidate itself.
- An invitation issuer who lacks the relevant management permission.
- A device owner inferred from host possession.
- A Blockchain Full Node or Blockchain Validator merely because it runs on the same host.
- An AI Task Verification Node or a reviewer of an AI order.
- A wallet address, payout reference or display alias.

A decision must be attributable and distinguish approval, denial and any other outcome the approved child contract allows. The denial path must leave the candidate inactive. An undecided or unavailable owner is pending, not an implicit approval.

### 9.3 Registration and activation

After approval, registration must bind the accepted node identity to the target Network ID and the authorized membership decision. The registration result must be independently distinguishable from the approval record.

If registration fails, the member remains inactive. A retry must be safe and must not create duplicate memberships or treat a partial record as active. The exact transactional boundary, persistence semantics, revocation propagation and recovery operation remain with the relevant child/architecture tasks.

## 10. Voluntary pause, withdrawal and outstanding work

The device owner must be able to pause contribution. The domain contract must distinguish **stop accepting new assignments** from **finishing, transferring or cancelling current work**.

A safe pause/exit sequence must, at minimum:

1. Record an attributable pause or exit intent and the membership context.
2. Prevent new work assignments from being accepted once the action becomes effective.
3. Identify outstanding assignments and their current stage/task state.
4. Apply the approved drain, checkpoint/transfer or safe-cancel behavior for each outstanding assignment.
5. Preserve valid completion/failure evidence and the audit history required for reconciliation.
6. Confirm that outstanding work no longer depends on the departing node before completing removal.
7. Revoke or deactivate the membership authority for future work while retaining historical attribution.
8. Confirm the effective state to the owner without representing incomplete handoff as successful removal.

The policy for forced departure, abandonment, reward reconciliation, checkpoint format, handoff destination, timeout, compensation and dispute remains with the owning child tasks and approved economic/technical policy. This parent does not decide them.

## 11. Trust, security and privacy boundaries

The requirements below are design constraints and proposed controls. They must not be described as deployed or effective until implementation and security testing prove them.

### 11.1 Assets and actors

Relevant assets include Network ID and private network metadata, owner/delegate authority, node identity evidence, invitation material, join requests, preflight reports, model/runtime provenance references, user resource preferences, membership state, audit records, active assignment context and intermediate model data. Relevant actors include the candidate, device owner, Network Owner, authorized delegate, peer nodes, network-management components and any later identity/preflight/scheduling services.

### 11.2 Required trust boundaries

- **Discovery boundary:** unauthorized candidates must not enumerate private networks or learn sensitive membership details through different error messages.
- **Invitation boundary:** an invitation may authorize only the bounded request action defined by the eventual contract; it must not impersonate a node, transfer ownership or bypass approval.
- **Identity boundary:** aliases, host labels, device possession and wallet addresses are not proof of principal, owner or node identity.
- **Authorization boundary:** owner/delegate permission must be checked for the target network and action; stale or revoked authority must not be accepted.
- **Preflight boundary:** probe output, user declarations and remote claims must retain provenance and evidence class. A malicious or compromised peer must not turn an unsupported claim into trusted capacity.
- **Resource boundary:** resource exhaustion or inaccurate capacity claims must not cause work to be assigned outside user-approved limits.
- **Role boundary:** Compute Node membership is independent of Full Node, Validator, Task Verification, owner-management and wallet authority.
- **Execution-data boundary:** a node participating in distributed inference may observe the intermediate data it processes. Transport encryption alone does not make those intermediate activations confidential from that participating node.
- **Audit/privacy boundary:** logs and management records must be attributable and useful without storing invitation secrets, private keys, unnecessary personal identity information, customer prompts or unrelated model intermediates.

### 11.3 Required security outcomes

The later implementation and security tasks must address impersonation, replay, duplicate requests, invitation misuse, unauthorized private-network enumeration, stale/revoked authorization, malicious or compromised nodes, Sybil/common-control abuse, collusion, denial of service, resource exhaustion, network partition, owner unavailability and node disconnect.

The source also requires that unknown code received from other nodes is not executed, model/runtime artifacts are checked under their owning contracts, software integrity is considered, and access to system resources is limited. This Task records these as boundaries relevant to admission; it does not implement sandboxing, artifact verification or software-signature checks.

### 11.4 Data minimization and disclosure

The candidate should disclose only the information necessary for discovery, compatibility, owner review and registration. The workflow must explain that distributed compute nodes process model inputs/intermediate activations relevant to their assigned stage; it must not imply that encrypted transport hides plaintext from a participating stage node. Sensitive inputs should be minimized, unnecessary temporary persistence avoided, and data disclosed only to the recipients who need it for the assigned role.

The actual privacy notice, consent wording, lawful basis, data residency, retention/deletion periods, support access, telemetry collection and advanced confidential-computing strategy require separate approved decisions. No retention period or confidentiality guarantee is invented here.


### 11.5 Task-scoped qualitative risk assessment

This is a design-stage threat assessment, not an empirical incident-rate estimate. Likelihood is an ordinal view of exposure before controls; impact is assessed separately. "Uncertain" means the implementation, operating model or attack surface is not yet sufficiently specified to estimate likelihood. Ratings must be recalibrated when real architecture, telemetry, tests and deployment evidence exist. No combined numerical risk score is assigned.

| Threat / failure scenario | Likelihood | Impact | Basis and uncertainty | Preventive controls to be owned | Detection, containment and recovery owner |
|---|---|---|---|---|---|
| Invitation theft, forgery, over-broad scope or replay | Medium; actual exploitability uncertain | High | Invitation material is an admission entry point; format, entropy, issuer, expiry and revocation are open. | WP-NET-JOIN-002 / security owner: define a scoped, freshness-bound and revocable request capability; do not allow it to confer identity, ownership or approval. | WP-NET-JOIN-002: detect repeated/invalid redemption and scope mismatch; revoke affected invitations and keep the candidate inactive. |
| Private-network discovery enumeration or metadata disclosure | Medium | Medium–High | Risk depends on whether discovery is public, private or invitation-gated; the topology and response contract are open. | WP-NET-JOIN-002: enforce authorization before disclosure and use disclosure-safe outcomes that do not reveal protected network existence or membership. | Discovery owner: monitor abusive lookup patterns, restrict the offending principal and review disclosed metadata. |
| Candidate/node impersonation, alias substitution or Sybil/common-control abuse | Medium; proof strength and Sybil method uncertain | High | Volunteer nodes are not inherently trusted; the proof and ownership-clustering approach is unapproved. | Identity owner / WP-IDENTITY children: verify a technical node identity separately from principal, host, alias and role; require owner approval; keep anti-Sybil policy open for approval. | Identity and network owner: detect conflicting identity/use patterns, suspend the affected candidate and revalidate affected memberships without merging unrelated role history. |
| Owner/delegate authority confusion, stale grant or unauthorized approval | Medium; actual authorization architecture unknown | High | A privileged owner action changes membership; delegation and revocation propagation are not selected. | WP-NET-JOIN-005 / authorization owner: bind permission to target Network and action; verify current grant at decision and registration; require attributable delegation. | Network owner: audit approvals and grant changes; suspend activation when authority is stale, revoked or ambiguous; re-review under an approved recovery path. |
| Duplicate request, replayed approval or registration retry creates repeated side effects | Medium | High | Network retries and interrupted connectivity are expected; idempotency and transaction boundary are open. | WP-NET-JOIN-005: bind decisions and registration to one request context; define idempotent retry and duplicate prevention before implementation. | Registration owner: detect duplicate request/membership outcomes, stop activation, reconcile partial records and apply a documented compensating recovery. |
| False/stale capability report, resource exhaustion or bypass of local contribution limits | High exposure; exploit rate unmeasured | High | Heterogeneous and potentially untrusted hosts can overstate capacity, become unavailable or change resources after preflight. | WP-NET-JOIN-003/004: preserve measured/estimated/declarative distinctions; require user-approved CPU/GPU/RAM/VRAM/bandwidth caps; enforce limits at the local host and fail closed for new assignments when current capacity is unknown. | Local enforcement / scheduler: detect cap violations, stale readings and abnormal consumption; stop new assignments, pause contribution and re-evaluate outstanding work. |
| Disclosure of prompts, customer inputs or intermediate activations to a participating compute node | High / inherent exposure for data actually processed by a stage node | High when the processed data is sensitive | A node needs access to the data for its assigned stage; transport encryption does not conceal that plaintext from the participating node. The exact data classes and stage visibility remain open. | Product/privacy owner: minimize inputs and stage disclosure, provide clear user notice/consent, and do not route sensitive data without an approved risk decision. Confidential-compute options remain unselected. | Data controller / security owner: restrict recipients and access, investigate exposure, follow approved incident response and data-handling decisions; no unsupported confidentiality guarantee. |
| Compute role inherits Blockchain Validator, Full Node, Task Verification, owner or wallet authority | Medium | High | A host may co-locate several roles; credential reuse or implicit role conversion would create privilege escalation. | Identity/role owners: use distinct role identities, credentials, eligibility and action-specific authorization; never grant a role through host co-location, alias or wallet address. | Security / identity owner: audit role grants and signing purposes; revoke the affected role credential and preserve unrelated role history. |
| Node disconnect, owner loss or pause while work is outstanding | Medium | Medium–High | Volunteer availability, owner-device loss and network partitions are normal failure conditions; drain/checkpoint timing is not defined. | WP-NET-JOIN-005: stop new assignments first; define safe drain, handoff/cancel, backup and last-valid-state recovery before implementation. | Scheduler / network owner: detect heartbeat or assignment interruption, quarantine unavailable capacity, reconcile work and restore only from valid evidence. |
| Secrets, identity evidence or private metadata leak through logs and support paths | Medium | High | Join records may contain invitation references, personal/host metadata and authorization context; exact telemetry/retention remains open. | Data/privacy owner: redact secrets and unnecessary personal/host data, restrict log access and keep recovery material out of ordinary logs/support. | Operations/security owner: audit access, detect anomalous reads, contain the disclosure and follow the separately approved retention/deletion and incident process. |
| Untrusted code or compromised model/runtime artifact is executed on a joining host | Medium; trust and update pipeline not yet implemented | High | A node may receive software or model artifacts from another participant; this Task does not establish a safe distribution or runtime boundary. | Model/runtime and software-integrity owners: do not execute unknown peer code; verify artifact provenance/integrity under the owning contracts; isolate execution and limit local privileges. | Runtime/security owner: detect integrity mismatch or sandbox failure, quarantine the node/artifact, stop assignments and roll back using an approved recovery procedure. |

The controls in this register are required design outcomes or proposed responsibilities, not controls observed in a deployed system. The risk owner labels identify the owning work package or decision authority; they do not assign a final organizational/legal accountable person.

### 11.6 Control-effectiveness and implementation evidence boundary

The current repository evidence supports a specification review only. The Task workspace contains domain documentation and coordination records; the repository snapshot has no implemented join service, candidate probe, local resource-enforcement component, admission authorization middleware, node-registration runtime or Windows product executable. Accordingly:

- No preventive, detective, containment, revocation, isolation, recovery, identity-proof or privacy control in this baseline is certified effective or deployed.
- No penetration test, abuse simulation, resource-exhaustion test, protocol replay test, authorization test, node-isolation test, privacy test or runtime recovery test was run for this Task.
- The successful repository Quality CI run verifies repository tests and static task/manifest integrity; it is not a security test of a join implementation.
- Verification of operational control effectiveness is not applicable at this domain-baseline stage and must be performed by the relevant implementation/security/QA tasks against the real product and the approved Windows target.
- Any future claim of an effective control must cite the exact implementation, configuration, test environment, test result and relevant source commit.

### 11.7 Safety review findings and owner-reserved decisions

No immediate architecture change is necessary to complete the technology-neutral parent baseline. The join flow can safely retain the current open decisions while remaining explicit about their consequences. Before implementation, the owner/architecture process must resolve, at minimum, invitation construction/expiry/revocation, identity proof and anti-Sybil approach, discovery privacy, owner delegation/revocation, idempotent registration semantics, numeric resource limits and local enforcement, safe outstanding-work handoff, data classes/consent/retention and any confidentiality claim beyond transport encryption.

These matters are not approved by this review. A child implementation must not infer a provider, algorithm, transport, framework, threshold, retention period or regulatory conclusion from the qualitative ratings above.

## 12. Failure and recovery contract

| Scenario | Required domain outcome | What must not happen |
|---|---|---|
| Invalid, expired or revoked invitation | Reject the request path with a disclosure-safe outcome; retain only permitted audit evidence. | Do not reveal private network details or treat the invitation as identity/approval. |
| Unauthorized private-network lookup | Return a response that does not enable enumeration. | Do not disclose whether a protected network or member exists. |
| Unknown or stale model/runtime evidence | Mark the assessment inconclusive and require appropriate refresh or review. | Do not claim compatibility or allow unsupported stage assignment. |
| Insufficient or unknown CPU/GPU/RAM/VRAM/bandwidth | Show unsupported/unknown reasons and preserve owner limits. | Do not overstate capacity or allocate beyond consent. |
| Candidate identity cannot be verified | Keep the request inactive or reject according to the approved policy. | Do not substitute alias or host possession. |
| Owner/delegate unavailable | Keep the request pending or expired under the approved policy. | Do not auto-approve. |
| Owner denies the request | Record the attributable denial and leave candidate inactive. | Do not register or assign work. |
| Approval is revoked or becomes stale before registration | Stop activation and require a current valid decision. | Do not activate on stale approval. |
| Registration fails after approval | Keep membership inactive and expose a recoverable failure state. | Do not show the member as active or duplicate registration on retry. |
| Duplicate submission or replay | Resolve only under the future idempotency contract; preserve attributable outcomes. | Do not create duplicate active memberships or repeat side effects. |
| Resource limits are lowered while work is active | Stop new assignments and use an approved safe transition for current work. | Do not abruptly claim successful termination while work is unaccounted for. |
| Candidate disconnects during review or registration | Preserve a recoverable request state without assuming activation. | Do not infer consent or approval from a lost connection. |
| Active node disconnects or owner loses control | Apply the approved drain/handoff/failure path and retain evidence. | Do not silently leave new assignments enabled or discard outstanding work. |
| Evidence or authorization consumer is stale | Mark the result stale/unknown and fail closed for the affected privileged action. | Do not accept revoked authority or stale capacity as current. |
| Resource exhaustion or malicious capacity report | Reject or quarantine the affected evidence/assignment according to a future verified policy. | Do not let an untrusted report bypass local consent or safety limits. |

## 13. Logical contracts and information flow

The responsibilities below describe the minimum producer/consumer boundaries. They intentionally do not prescribe endpoints, messages, protocol names, persistence technologies or component deployment.

| Logical boundary | Produces / owns | Consumed by | Minimum contract |
|---|---|---|---|
| Network discovery and invitation | Authorized discovery/invitation domain | Candidate join flow | Target-network context, permitted visibility and bounded request eligibility; no owner or node authority implied. |
| Identity and authorization | Accepted identity/ownership domain | Discovery, request, owner review and registration | Verifiable principal/node references and current action-specific authority; aliases remain display-only. |
| Model/runtime requirement source | Model catalogue and network's accepted model/partition references | Preflight | Exact model/runtime/partition context and applicable compatibility requirements. |
| Preflight/capability assessment | Candidate host probes and accepted measurement sources | Candidate, owner review and admission | Evidence classes, provenance, units, timestamp, model context, limitations and stage suitability. |
| Resource-consent boundary | Device owner | Local enforcement and network assignment/admission | Current user-approved limits, revision/effective context and pause intent. |
| Owner admission decision | Network Owner or authorized delegate | Membership registration | Attributable decision bound to the specific request, candidate and target Network. |
| Membership registration | Authorized membership domain | Network management and scheduler | Verified node identity, target network, approved decision, effective membership state and contribution constraints. |
| Audit and recovery | Responsible management components | Owner and authorized reviewers | Attributable lifecycle history, safe failure outcomes and redacted evidence. |

Any shared interface or persisted representation must be designed in its owning child/architecture Task, reconciled with consumers and verified. This baseline does not justify creating a parallel identity, model, resource, scheduler or audit subsystem.

## 14. Child work-package ownership

The parent establishes integrated scope and acceptance boundaries. The following children retain detailed design and implementation ownership. No child workspace is created by this baseline.

| Child Task | Exclusive detailed focus | Parent-level hand-off |
|---|---|---|
| WP-NET-JOIN-002 | Invitation token and network discovery contract. | Invitation is bounded, discovery is disclosure-safe, and neither grants node identity, owner rights or membership. |
| WP-NET-JOIN-003 | Join preflight and hardware capability report. | Evidence classes, exact model/runtime context, unknown/stale handling and stage suitability are testable. |
| WP-NET-JOIN-004 | Resource quota, user limits and admission policy. | User consent, units/scope/owner, enforcement boundary and safe limit-change behavior are explicit; numeric policy remains open where unapproved. |
| WP-NET-JOIN-005 | Owner approval, registration and voluntary exit. | Approval precedes active membership; registration is distinct; pause/exit safely handle outstanding work and revoke future authority. |

Registered leaf ownership in the current WBS remains:

- **WP-NET-JOIN-006:** invitation issuance, scope and expiry contract — child of WP-NET-JOIN-002.
- **WP-NET-JOIN-007:** network discovery and invitation redemption — child of WP-NET-JOIN-002.
- **WP-NET-JOIN-008:** candidate node identity and runtime preflight — child of WP-NET-JOIN-003.
- **WP-NET-JOIN-009:** bandwidth, resource fit and stage suitability — child of WP-NET-JOIN-003.
- **WP-NET-JOIN-010:** resource quota semantics and enforcement points — child of WP-NET-JOIN-004.
- **WP-NET-JOIN-011:** admission policy, user consent and limit-change flow — child of WP-NET-JOIN-004.
- **WP-NET-JOIN-012:** admission decision, node registration and activation transitions — child of WP-NET-JOIN-005.
- **WP-NET-JOIN-013:** voluntary exit, pause and outstanding-work handoff — child of WP-NET-JOIN-005.

A child owns its detailed deliverable, acceptance and implementation evidence. The parent must not pre-empt that ownership by defining a complete invitation schema, hardware benchmark method, numeric quota policy, API/database contract or final state serialization.

## 15. Acceptance traceability

| Parent criterion | Baseline coverage | Review evidence still required |
|---|---|---|
| ACC-001 — Complete seven-step journey | §5 | Senior review against source §10 and all step inputs, outputs and transition guards. |
| ACC-002 — Identity separation | §§4.1, 9.1–9.2 | Senior review against WP-IDENTITY-001 and source §§10, 14 and 17. |
| ACC-003 — Evidence-based preflight and stage fit | §7 | Child WP-NET-JOIN-003 review and QA positive/negative/stale/unknown cases. |
| ACC-004 — User-controlled enforceable resource limits | §8 | Child WP-NET-JOIN-004 review; test owner consent, cap changes and over-allocation denial. |
| ACC-005 — Owner approval before active membership | §§6, 9 | Child WP-NET-JOIN-005 review; test unauthorized, denial, stale approval and registration failure. |
| ACC-006 — Compute/blockchain role separation | §§3, 4.1, 11.2 | Cross-check source §§14 and 17 and accepted identity role boundaries. |
| ACC-007 — Pause, exit and outstanding-work handling | §10 | Child WP-NET-JOIN-005 and QA disconnect/drain/handoff/cancel cases. |
| ACC-008 — Trust, privacy, security and recovery boundaries | §11 and §12 | Safety Engineer threat/control review; distinguish proposed controls from deployed controls. |
| ACC-009 — Child ownership and traceability | §14 | Project Mapping hand-back against current Catalog, graph and WBS, after substantive reviews. |

The acceptance criteria remain pending review until the required role hand-offs and Senior Engineer decisions are recorded. The existence of this draft alone does not pass them.

## 16. QA scenario coverage for downstream verification

The following cases are a verification design aid for the QA/Testing Engineer. They are not reported as executed tests.

| Area | Positive / normal case | Negative / boundary / recovery cases |
|---|---|---|
| Discovery and invitation | Authorized candidate receives permitted network information. | Invalid, expired, revoked or replayed invitation; private-network enumeration attempt; invitation used as identity/owner proof. |
| Identity | Verified node identity is bound to the intended candidate and network. | Alias/device label substituted for identity; wrong-network binding; stale/revoked credential; cross-role privilege reuse. |
| Preflight | Current measured evidence supports a candidate stage. | Unknown, stale, estimated-only or unavailable data; wrong model revision; unsupported runtime/operator; missing driver/artifact. |
| Stage fit | Ordered Pipeline Parallelism stage has relevant compatibility/capacity evidence. | Missing stage, revision mismatch, unsupported stage, generic GPU claim, estimate represented as guarantee, Tensor Parallelism conflation. |
| Resource consent | Candidate proposes limits within measured/available capability. | Zero, negative, malformed, contradictory or over-cap proposal; capacity changes; lower limit during active work; inability to enforce. |
| Owner decision | Authorized owner approves the exact current request. | Unauthorized delegate, candidate self-approval, owner unavailable, denial, approval revoked or stale, decision for a different candidate/network. |
| Registration | Approved node is registered once and appears active only after success. | Registration failure after approval, duplicate retry, partial record, replay, concurrent duplicate request, wrong Network ID. |
| Pause and exit | New work stops and outstanding work drains or transfers safely. | Disconnect during drain, owner loss, destination unavailable, failed checkpoint, cancellation, delayed revocation or rejoin attempt. |
| Privacy and abuse | Only necessary information reaches authorized consumers. | Private metadata leak, secret in log, unbounded resource request, malicious capability report, Sybil/common-control attempt, DoS or collusion. |

For every executed test, the owning QA task must record the exact input, expected result, command/environment where applicable, actual result and failure evidence. No test result is asserted by this table.

### 16.1 Criterion-to-test traceability and deterministic acceptance cases

This is the QA design hand-off for this domain-baseline Task. Each case defines its criterion, precondition, action, observable expected result and canonical child owner. Inputs remain parameterized where the owning child/owner must select units, freshness, thresholds, token semantics or recovery timing; this matrix does not invent policy values.

**Execution status for every row:** NOT RUN. The repository has no executable join flow, discovery/invitation service, preflight probe, resource enforcer, admission/registration service, scheduler handoff runtime or join-specific test harness. These are future deterministic tests, not passing product tests and not mocks/fixtures standing in for product evidence.

| Test ID | Criterion | Class | Deterministic setup and action | Observable expected result | Owner | Execution |
|---|---|---|---|---|---|---|
| JN-001 | ACC-001 | Positive | Authorized candidate completes all seven source-defined steps in order. | All transitions occur in order; active only after owner approval and registration. | WP-NET-JOIN-001 | NOT RUN — no join runtime. |
| JN-002 | ACC-001, ACC-005 | Negative | Attempt to skip preflight, owner review or registration. | Invalid transition rejected; candidate remains inactive. | WP-NET-JOIN-005/012 | NOT RUN — no state machine. |
| JN-003 | ACC-002 | Identity | Two candidates share an alias or one uses another member's alias. | Alias stays display-only; it cannot authenticate, authorize, establish uniqueness or bind membership. | WP-IDENTITY-001 | NOT RUN — no identity service. |
| JN-004 | ACC-002 | Identity | Host/device reference exists but verifiable principal/node identity is missing. | Identity remains unknown; host possession is not substituted; admission stays inactive. | WP-IDENTITY-001/008 | NOT RUN — no identity proof. |
| JN-005 | ACC-006 | Privilege | Host already runs a Full Node, Validator or Task Verification role and requests compute membership. | Compute admission grants none of those roles' privileges; identities, eligibility, credentials and accounting remain distinct. | Identity/blockchain tasks | NOT RUN — no role runtime. |
| JN-006 | ACC-003 | Positive | Current measured evidence supports exact model/runtime/partition revision and one Pipeline Parallelism stage. | Report source, time, unit and revision; suitability is not automatic assignment or performance guarantee. | WP-NET-JOIN-003/009 | NOT RUN — no probe. |
| JN-007 | ACC-003 | Evidence | Estimate/user declaration is the only evidence for a required capacity. | Preserve estimated/declarative class; never convert it into measured/pass. | WP-NET-JOIN-003/008 | NOT RUN — no evaluator. |
| JN-008 | ACC-003 | Stale/unknown | One measured field is stale and another is missing. | Mark stale/unknown; require re-probe or inconclusive result; never default missing capacity to pass. | WP-NET-JOIN-003/008 | NOT RUN — freshness/probes open. |
| JN-009 | ACC-003 | Compatibility | Candidate uses a different model revision, unsupported runtime/operator or partition map. | Reject or mark inconclusive; evidence from another revision cannot satisfy this one. | WP-NET-JOIN-003/008 | NOT RUN — no checker. |
| JN-010 | ACC-003 | Pipeline | One stage in an ordered Pipeline Parallelism partition is unsupported. | Unsupported stage remains visible; whole pipeline is not executable; no Tensor Parallelism substitution. | WP-NET-JOIN-003/009 | NOT RUN — no evaluator. |
| JN-011 | ACC-004 | Positive | User explicitly sets CPU, GPU, RAM, VRAM and bandwidth limits within accepted evidence. | Each dimension is separately owned/scoped; effective proposal does not exceed consent. | WP-NET-JOIN-004/010 | NOT RUN — no local enforcer. |
| JN-012 | ACC-004 | Boundary | One dimension exceeds its approved limit by its smallest defined unit or is malformed/unknown. | Reject/inconclusive; never allocate above consent or silently ignore unknown. | WP-NET-JOIN-004/010 | NOT RUN — quota policy open. |
| JN-013 | ACC-004, ACC-007 | Capacity | User lowers a resource cap while one assignment is active. | Stop new work at safe point; reconcile/drain/handoff/cancel existing work under approved policy. | WP-NET-JOIN-004/011/013 | NOT RUN — no scheduler/enforcer. |
| JN-014 | ACC-005 | Positive | Current Owner or specifically authorized delegate approves the exact request and registration succeeds. | Membership active only after both valid approval and successful registration. | WP-NET-JOIN-005/012 | NOT RUN — no admission service. |
| JN-015 | ACC-005 | Unauthorized | Candidate self-approves, unauthorized delegate approves, owner unavailable or owner denies. | Unauthorized approval rejected; unavailable owner remains pending/expired under policy; denial leaves candidate inactive. | WP-NET-JOIN-005/012 | NOT RUN — no authorization service. |
| JN-016 | ACC-005 | Revocation | Approval is revoked or stale after review but before registration. | Registration denied or re-review required; membership stays inactive. | WP-NET-JOIN-005/012 | NOT RUN — revocation open. |
| JN-017 | ACC-005 | Recovery | Owner approves but node registration fails or is interrupted after partial persistence. | Candidate remains inactive; recovery attributable; retry does not duplicate membership or bypass review. | WP-NET-JOIN-005/012 | NOT RUN — no registration runtime. |
| JN-018 | ACC-005, ACC-008 | Retry | Repeat request, replay approval or retry registration after interruption. | Equivalent retry resolves to one result/one membership; materially changed context requires revalidation. | WP-NET-JOIN-005/012 | NOT RUN — idempotency open. |
| JN-019 | ACC-008 | Invitation | Redeem invalid, expired, revoked or out-of-scope invitation; repeat redemption. | Reject; invitation grants no identity/owner right/approval; no network secrets disclosed. | WP-NET-JOIN-002/006/007 | NOT RUN — invite policy/service open. |
| JN-020 | ACC-008 | Discovery privacy | Unauthenticated actor probes multiple private Network IDs and compares responses. | Outcomes do not reveal protected network existence or membership metadata. | WP-NET-JOIN-002/007 | NOT RUN — no discovery service. |
| JN-021 | ACC-007 | Pause/exit | Active member with one assignment requests pause and then exit. | New assignments stop; current work drains/transfers/safely cancels; removal follows reconciliation and revokes future authority. | WP-NET-JOIN-005/013 | NOT RUN — no handoff runtime. |
| JN-022 | ACC-007, ACC-005 | Disconnect | Disconnect during review, registration or drain; owner may become unavailable. | No consent/approval/activation inferred; state recoverable; no duplicate work/membership; new work stops when safe state unknown. | WP-NET-JOIN-005/012/013 | NOT RUN — no recovery service. |
| JN-023 | ACC-008 | Privacy/data flow | Trace identity, host, model/runtime and contribution metadata to authorized consumers, logs and assigned stage data. | Disclose only necessary metadata; never log secrets/private keys; explain a stage node sees plaintext it processes; no false E2E guarantee. | WP-NET-JOIN-002..005 | NOT RUN — no live dataflow/log service. |
| JN-024 | ACC-009 | Ownership | Compare parent output with every Join child/leaf title, type, owner, output and prerequisite in Catalog/WBS. | Four scopes and eight leaves map to canonical owners; no duplicate task/path; decisions remain open. | WP-NET-JOIN-001/Project Mapping | NOT RUN — final Mapping pending. |

**Criterion coverage:** ACC-001: JN-001..JN-002; ACC-002: JN-003..JN-004; ACC-003: JN-006..JN-010; ACC-004: JN-011..JN-013; ACC-005: JN-002 and JN-014..JN-018 plus JN-022; ACC-006: JN-005; ACC-007: JN-013 and JN-021..JN-022; ACC-008: JN-018..JN-020 and JN-023; ACC-009: JN-024.

**QA boundary:** GATE-004 can accept this complete, deterministic design-level mapping for the parent domain baseline. It does not certify test execution, integration, security controls, regressions or runtime behavior. Exact-SHA Quality CI is repository/process evidence only and does not substitute for any JN-* case above. Implementation children must convert these rows into executable tests, replace policy placeholders with approved values, run against real components and attach outcomes to their child Task Status records.
## 17. Open decisions and owner-reserved matters

The following remain open and must not be silently finalized by this baseline:

| Decision | Owner / source of resolution | Not decided here |
|---|---|---|
| Identity provider, identity proof strength and proof/attestation mechanism | WP-IDENTITY children and explicit owner/architecture approval | Provider, biometric/document collection, device attestation, hardware root of trust or external registry. |
| Invitation token construction, entropy, issuer, scope, expiry, usage count and revocation | WP-NET-JOIN-002 / WP-NET-JOIN-006 and owner-approved security policy | Token format, cryptographic algorithm, TTL, one-time versus reusable semantics or invitation delivery channel. |
| Public/private discovery mechanism and information disclosure | WP-NET-JOIN-002 / WP-NET-JOIN-007 plus architecture approval | Discovery transport, directory topology, endpoint, privacy-safe error encoding or public metadata fields. |
| Preflight probes, source trust, measurement windows and freshness thresholds | WP-NET-JOIN-003 / WP-NET-JOIN-008 / WP-NET-JOIN-009 | Probe technology, benchmark suite, freshness TTL, confidence formula or performance promise. |
| CPU/GPU/RAM/VRAM/bandwidth units, numeric defaults and hard limits | WP-NET-JOIN-004 / WP-NET-JOIN-010 and owner decision | Percentages, minimum reserves, duty-cycle defaults, resource-priority policy or threshold values. |
| Safe-point timing, drain deadlines and cancellation/compensation policy | WP-NET-JOIN-005 / WP-NET-JOIN-013 and related task owners | Timeout, checkpoint format, handoff protocol, cancellation semantics or reward reconciliation. |
| Owner delegation, review quorum or admission policy extensions | WP-NET-JOIN-005 and owner approval | Delegate count, quorum, automatic admission, multi-signature rule or appeal policy. |
| Persistence, protocol, transport, API, serialization and recovery mechanisms | Approved architecture and owning child Tasks | Database, ORM, HTTP/RPC, QUIC/TCP, event bus, JSON/protobuf, transaction manager or service topology. |
| Privacy notice, consent, legal basis, residency and retention/deletion policy | Safety/legal and explicit owner decision path | Jurisdictional legal conclusion, retention period, data residency or customer-consent mechanism. |
| Confidential-computing treatment of distributed intermediate activations | Security/architecture owner decisions | Secure enclave, cryptographic computation or any guarantee that participating stage nodes cannot observe their assigned plaintext. |
| Blockchain membership, validator/verifier eligibility, wallet and economic authority | Respective blockchain, identity, wallet and verification Tasks | Any automatic role grant, stake, wallet binding, reward or validator authority through compute admission. |

A future decision must include its owner, source, rationale, evidence, impacted contracts/consumers, approval state and any required affected-task reconciliation. A proposal is not an approved decision.

## 18. Current implementation boundary and acceptance hand-off

At this revision:

- The domain baseline is a written specification draft, not product code.
- No discovery or invitation service, preflight agent, node-registration service, admission API, resource enforcement component or live compute-network membership is claimed.
- No Windows target, Build, installer, executable or runtime acceptance is claimed.
- No transport, API, database, invitation cryptography, identity provider, quota default, retention period or blockchain permission has been selected.
- Source requirements remain read-only; accepted prerequisite contracts and child ownership are preserved.
- Safety review, QA review, final Project Mapping hand-back, Senior Engineer acceptance and exact-SHA repository Quality CI remain required before this Task can close.

**Execution Engineer hand-off:** review this document for scope completeness, source fidelity, identity/owner/role separation, seven-step coverage, evidence semantics, resource-consent invariants, safe state transitions and downstream ownership. Record any defects or missing evidence before handing the document to Safety Engineer. Do not mark the Task done and do not change the dependency graph.

