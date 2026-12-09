# Cross-Domain Interfaces, Contracts and Dependencies — WP-ARCH-001

**Map state:** Source-traceable logical interface catalogue and dependency contract. It defines what each boundary must exchange and the conditions that govern the exchange. It is not an implemented API, wire protocol, transport selection, database schema or approved protocol specification.

**Repository baseline:** `artinrahimi81/White-P`, `main`, commit `d374ad51eb7ad24b6aa22a7d5f9c0b340be48dd8`.

**Authoritative source:** `Production/task-decomposition/main-document.md`, especially §§4–6, 9–16, 17–19, 21–29 and 32; data boundary support also appears in the domain model and persistence map. The original source remains read-only.

## 1. Contract rules and status semantics

This map distinguishes a **logical interface contract** from its future wire-level implementation.

- `source_defined`: the source explicitly requires the interaction, component, field or state.
- `inferred_unverified`: a logical boundary required to connect source-defined components, but its final contract still requires a dedicated decision or protocol specification.
- `unknown`: the source does not specify the schema, endpoint, transport, encoding, version policy, authentication mechanism or exact error semantics.
- An interface ID (`IF-xx`) is a documentation identifier only. It is not a new protocol name, endpoint, API version or implementation identifier.
- The provider/consumer direction indicates logical responsibility; it does not claim that a component is a separate process, service or deployed machine.
- No request/response field, retry count, timeout, transport, serialization format, authentication algorithm or idempotency key is invented where the source is silent.
- Every actual contract introduced later must be versioned, authenticated where appropriate, compatibility-tested and traceable to its producer and consumers.

## 2. Logical interface catalogue

| ID | Provider → consumer | Purpose and contract obligation | Source-defined information crossing the boundary | Success / failure boundary | Status |
|---|---|---|---|---|---|
| **IF-01** | Model Catalogue / approved source → Local Model Runtime | Supply the exact model/version and the reviewed metadata needed before model installation or execution | Model ID/name/version, developer, official repository, architecture, size, quantization, supported inference engines, hardware requirements and version-specific licence/restrictions | Success only after source/version/integrity and licence checks pass; unavailable, corrupted, incompatible or disallowed version must not be presented as eligible | `source_defined`; artifact protocol and cache contract `unknown` (§§4–5) |
| **IF-02** | Local Hardware Assessment → Local Model Runtime / desktop client | Determine whether the selected local model can be run on this computer | CPU/GPU, RAM/VRAM, storage, drivers, Runtime compatibility, context memory and a 20% initial headroom estimate | `Compatible`, `Compatible with Performance Warning`, or `Not Compatible`; benchmark evidence supplements, not replaces, minimum-resource evaluation | `source_defined`; benchmark thresholds and measurement protocol remain open (§§5, 9.2) |
| **IF-03** | Desktop Network Setup / Network Owner → Network Coordinator | Create a network and establish its control identity/configuration | Network ID, owner identity, Network Identity, Network Configuration, Model Manifest, Model Partition Map and protected management records | Network creation succeeds only when the identity/configuration and required model/partition records are established; persistence must be encrypted/backed up and not owner-device-only | `source_defined`; provisioning protocol and owner recovery contract `unknown` (§9.3–9.4) |
| **IF-04** | Joining desktop / candidate node → Network Owner / Network Coordinator | Request admission to an existing network after the candidate understands the model and its resource commitment | Network ID or invitation, model/resource requirements, hardware assessment, estimated executable stages, resource contribution and technical node identity | Admission requires owner approval and registration; alias is display-only, and a node must have verifiable technical identity. Rejection, unavailable network and incompatible hardware are not successful admission | `source_defined`; invitation format, identity proof and admission-message schema `unknown` (§10) |
| **IF-05** | Node Discovery → Network Coordinator / Task Scheduler | Make candidate network nodes and their current liveness/capability visible to coordination | Node ID, model/runtime compatibility, stage capacity, resource contribution, connection status and last-seen/availability observations | Candidate may be Active, Inactive, Weak Connection or Unavailable; stale liveness must not be treated as available capacity | `source_defined` / `inferred_unverified`; discovery protocol, trust handshake and freshness contract `unknown` (§§11, 14) |
| **IF-06** | Model Partition Manager → Task Scheduler | Supply the valid stage/block map and constraints for Pipeline Parallelism | Model/version, executable stage descriptors, stage order, compatibility/resource requirements and stage-to-node placement map | A schedule must cover the required stage sequence; gaps/unassigned stages must be visible. Partition representation and validation format remain unspecified | `source_defined`; serialization and partition version compatibility `unknown` (§§1, 9, 11, 14) |
| **IF-07** | Task Scheduler → Compute Node / Model Runtime | Assign an executable task or model stage to an eligible node | Task/stage assignment, model/version and stage reference, input or intermediate activation reference, resource constraints and required execution context | Node must report execution status and a valid stage result or explicit failure; incompatible runtime, insufficient resources or disconnected node cannot produce a successful stage result | `source_defined`; assignment schema, authentication, execution isolation and error taxonomy `unknown` (§§9–11, 14, 28) |
| **IF-08** | Compute Node / Model Runtime → next pipeline stage / Task Scheduler | Transfer stage output to the next ordered stage and expose task progress | Intermediate activation/result, stage identity/order, model version, task reference and integrity evidence | Data is accepted only for the expected stage/model/task context; transport encryption does not conceal plaintext from a node processing the data. Serialization, confidentiality and integrity protocol remain open | `source_defined`; wire format and confidential-compute guarantee `unknown` (§§1, 14, 28.2) |
| **IF-09** | Node health / Compute Node → Backup Node Manager / Task Scheduler | Trigger safe replacement when a participating computer becomes unavailable or weak | Node identity, connection/health state, assigned stage, last valid computation state, backup availability and current assignment status | Replacement must use the last valid computation state and prevent duplicate or incompatible output; a backup assignment alone does not prove redundancy or readiness | `source_defined`; recovery checkpoint, duplicate suppression and promotion protocol `unknown` (§11.5, §29) |
| **IF-10** | Defined Task / Prompt Management → Explore / Order Management | Publish a discoverable service and validate customer input before creating an order | Service name/provider/category/specialty, AI type, model, price, estimated time, availability, reputation, defined Input Parameters, unique Keywords and prompt template | Required parameters must be completed; no more than 100 parameters per task; each Keyword is unique and at most 32 characters. Customer values are data, not trusted system instructions | `source_defined`; listing API, task-template versioning and prompt-resolution schema `unknown` (§§6, 12) |
| **IF-11** | Order Management → Payment / Escrow and Blockchain Transaction System | Accept an in-app payment and gate execution on final transaction confirmation | Order ID, agreed payment, payment asset, transaction reference, Escrow ID/status and payment state | In-app order moves to execution only after blockchain transaction finality; `Signed`, `Broadcast`, `Pending`, `Confirmed`, `Finalized` and `Failed` must not be collapsed into one success state | `source_defined`; escrow contract, chain finality rule and payment API `unknown` (§§12.2, 13, 16, 23) |
| **IF-12** | External payment evidence / provider → Payment Verification Queue / Order Management | Validate an accepted off-platform payment before an order is eligible for execution | Order ID, agreed price, external payment evidence and owner verification decision | Execution queue admission follows explicit payment verification; the external payment-to-settlement, refund and dispute proof contract remains open | `source_defined`; provider-specific verification and evidence model `unknown` (§12.3) |
| **IF-13** | Order Management → AI Compute execution path / local inference | Dispatch only an order whose payment or external verification condition has been met | Order/Task reference, accepted task definition, resolved customer inputs, selected local/network AI type, model/version and execution request | Order is `Queued` before `Running`; failure, cancellation, dispute, refund and payment-pending states must not be reported as successful execution | `source_defined`; execution envelope, authorization and cancellation semantics `unknown` (§§12.4, 13) |
| **IF-14** | Delivery provider → Private Object Storage / Order Management | Store completed outputs privately and attach verifiable delivery metadata to an order | Order ID, Delivery ID, filenames, file type/size/version, upload time, SHA-256 file hash, security-scan status and private storage reference | Upload accepted only after type/size/integrity and security checks; private file bytes and customer download URL must not be published to the public chain | `source_defined`; storage provider, object API, encryption-key and malware-scanning implementation `unknown` (§§21, 28.4) |
| **IF-15** | Private Object Storage / authorization service → authenticated customer | Provide private download for the customer associated with an order | Order ID, Customer ID, file metadata, private download route, authorization decision and download history | Access must be checked server-side for every request; link is short-lived and revocable. URL secrecy alone is not authorization | `source_defined`; token format, lifetime, revocation propagation and session binding `unknown` (§21.3) |
| **IF-16** | Customer feedback / Order Management → Reputation and Settlement | Record post-delivery feedback without inferring a vote where the customer did not respond | `Satisfied`, `Not Satisfied` or `No Feedback`, feedback timestamp/signature and separate dispute state | `No Feedback` is not positive or negative. `Not Satisfied` alone is not proof of provider misconduct; dispute is a separate path | `source_defined`; feedback evidence schema and no-response timeout policy `unknown` (§§22–23) |
| **IF-17** | Project Settlement Record / Order domain → First Task Verification Committee | Supply a version-bound record and evidence for the first independent review | Order ID, contract/payment, reputation calculations, delivery manifest/hash, reward distribution, record version hash, Committee ID, validator identity/public key, vote, evidence hash and signature | A complete first committee has 100 valid votes; approval requires at least 80 valid approvals. No response is not a vote. The vote must be signed against the exact record version | `source_defined`; committee selection proof, signing algorithm and verification wire schema `unknown` (§§23–24) |
| **IF-18** | First verification result → independent Audit Committee | Submit the completed first-stage evidence for an independent audit | First committee identity/member set, signatures, valid-vote counts, approval ratio, calculation evidence and exact record/version hashes | Second committee has 100 different, non-overlapping eligible nodes; at least 90 valid approvals are required. If the required committee capacity is unavailable, state remains Pending Verification; do not lower the committee size | `source_defined`; independent selection proof, anti-Sybil/collusion evidence and message schema `unknown` (§§19, 23, 25) |
| **IF-19** | Final Settlement / Reputation / Reward Accounting → Blockchain Transaction System | Anchor the approved settlement and submit ledger effects only after required verification | Settlement Record hash, Order ID, necessary financial information, cryptographic signature roots, transaction details and authorized reward/escrow movements | Full settlement document remains in the private application database; only the source-approved anchor data is on-chain. No duplicate payment/reward; each financial output remains tied to Settlement Record ID | `source_defined`; transaction batch, idempotency and on-chain schema `unknown` (§§23, 26) |
| **IF-20** | Wallet → Blockchain RPC/API / Transaction System | Create, sign and submit a user-authorized transaction and expose its progression | Recipient Address, Amount, Network, Transaction Fee, optional Memo, sender address and user signature | User reviews amount/address/fee before signing; lifecycle is `Signed` → `Broadcast` → `Pending` → `Confirmed` → `Finalized`, or `Failed`. Private keys remain under the user's control in the stated self-custody model | `source_defined`; key derivation, signing protocol, RPC schema and fee calculation `unknown` (§§15–16, 28.3) |
| **IF-21** | Blockchain P2P Network → Full Nodes / Blockchain Core / Consensus | Propagate transactions and candidate blocks; let full nodes validate and maintain ledger state | Protocol messages, transactions, blocks, peer observations and validation results | Full-node transaction/block validation and consensus acceptance are separate gates; invalid or conflicting data must not be treated as canonical | `source_defined`; P2P transport, peer admission, consensus and finality protocols `unknown` (§§14–17) |
| **IF-22** | Blockchain Core / Explorer / RPC API → desktop wallet and readers | Expose canonical ledger, transaction and synchronization information | Balance, transaction history, block height, finalized block, connected peers, validator state, synchronization and transaction/finality status | Read/query consumers must distinguish local pending state from canonical confirmed/finalized state; exact index/query consistency contract `unknown` | `source_defined`; API endpoints, query schema and consistency guarantees `unknown` (§§14–16) |
| **IF-23** | Network Governance / approved protocol configuration → Blockchain Core / Validators | Apply only protocol parameters that have passed the authorized governance process | Accepted governance decision, effective protocol parameter/version and activation reference | Governance decision must be distinguishable from ordinary management configuration; authority, quorum, delay and rollback semantics remain unresolved | `source_defined`; actual governance decision rules and protocol activation contract `unknown` (§§14–15) |

## 3. Cross-domain dependency and control-flow view

| Flow | Producer → consumer chain | Required dependency gate | Critical boundary |
|---|---|---|---|
| Local model use | Model source/catalogue → version/licence/integrity review → hardware assessment → Local Model Runtime → desktop conversation/history | Exact model version, integrity/licence and hardware/runtime compatibility must pass | No dependency on other compute nodes for local inference; model-source eligibility is distinct from runtime availability |
| Network creation | Owner desktop → Network Identity/Configuration → Model Manifest/Partition Map → Network Coordinator → first registered node | Network identity and model/partition record exist before scheduling network work | Management records are separate from model architecture and must be encrypted/backed up |
| Node joining | Candidate desktop → network/invitation → model information → hardware assessment → resource contribution → owner approval → technical identity registration → Node Discovery | Explicit owner admission and verifiable technical node identity | Display alias is not identity; resource commitment is separately controlled by the node operator |
| Distributed model execution | Network Coordinator / Node Discovery → Model Partition Manager → Task Scheduler → Compute Node / Model Runtime → next stage → final output | Every required stage must have compatible, assigned, reachable compute capacity; no uncovered stage | Pipeline order and intermediate-data exposure are explicit; Tensor Parallelism is not inferred |
| Node failure recovery | Node health observation → Backup Node Manager → Task Scheduler → replacement node → resume from last valid computation state | Replacement node must be compatible and the last valid checkpoint/stage state must be known | Must avoid duplicate execution and stale/intermediate-result acceptance; recovery protocol remains open |
| In-app order | Explore → Defined Task/Input Parameters → Order Contract → Wallet/Transaction System → chain finality → order queue → local/distributed execution → private delivery → feedback → first verification → second audit → final settlement | Chain payment finality before queue; both verification stages before final settlement | Private delivery and full settlement record stay off-chain; public anchor is minimized |
| External payment order | Explore → Defined Task → Order Contract → Payment Verification Queue → explicit owner verification → execution queue → delivery/review/verification/settlement | Explicit verification of external payment before execution | External evidence and refund/settlement rules require a separate provider-specific contract |
| Reputation and rewards | Order feedback/settlement → Reputation calculations → role-specific reward allocations → verifier/audit approval → final settlement → wallet/ledger | Order-fixed Popularity Percentage, valid feedback state, both committee stages and settlement acceptance | Compute, Verification and Blockchain rewards have distinct sources and accounting paths |
| Blockchain transaction | Wallet/user authorization → signature → RPC/API → transaction validation → P2P propagation → consensus → block/ledger → finality/query | Valid signature, transaction rules and consensus finality | Full node, validator and AI task verifier roles remain distinct |

## 4. Contract data classes and visibility

| Data class | Examples | Allowed logical recipients | Public-chain rule |
|---|---|---|---|
| Public service metadata | Service name, provider display identity, category/specialty, AI type, model, price and availability | Explore and interested users, subject to listing policy | Not automatically written to chain; on-chain publication is not implied |
| Network coordination metadata | Network ID, node ID, node status, assigned stage and resource contribution | Network owner, coordinator and participating nodes according to membership/authorization | Not automatically public; public disclosure and peer discovery policy remain open |
| Model/version provenance | Model ID/version, repository, licence, integrity and hardware/runtime requirements | Catalogue, runtime, partition manager, owner and user | Model weights or licences are not published to chain by this interface map |
| Customer/task input | Order inputs, prompt values and customer content | Only components/nodes required for the selected local or distributed execution, under an approved data-minimization policy | Never publish private prompt/customer payloads to a public chain |
| Intermediate activation | Model stage input/output transferred between compute nodes | The next authorized stage/node and coordination evidence where required | Never publish intermediate activations to a public chain |
| Payment/settlement evidence | Payment state, settlement hash, Order ID, necessary financial data, signature roots | Order/payment/verifier/settlement components; narrowly scoped blockchain transaction data | The full Settlement Record is private; only the specified anchor fields are on-chain |
| Private deliverables | File bytes, private storage references and download route | Authorized storage and the authenticated customer bound to the order | Never publish private files or download links to a public chain |
| Wallet/validator secrets | Private keys, consensus keys, role credentials and recovery material | Only the role-specific secure signing boundary and authorized user/operator | Private keys and secret credentials must never be published |

## 5. Success, failure and retry boundaries

These are source-derived boundary rules. They do not define a final common error-code catalogue or retry protocol.

1. **Model admission:** a missing, corrupted, incompatible or unlicensed model version is not eligible for execution. A later model-version change requires the exact new version to pass its own checks.
2. **Hardware admission:** `Not Compatible` must stop assignment of the unavailable stage to that node. `Compatible with Performance Warning` is not equivalent to benchmark-proven performance.
3. **Network admission:** a display alias is not a verifiable node identity. Owner approval and registration are prerequisites to network membership.
4. **Stage assignment:** scheduler acceptance is not a computation result. A node must return a result tied to the expected task, model and stage; disconnection or runtime error is an execution failure state.
5. **Intermediate transfer:** transport encryption does not prove that the processing node cannot view plaintext activations. Data-minimization and explicit disclosure remain required.
6. **Recovery:** a backup node must resume from the last valid computation state; stale outputs and duplicate stage completion must not be accepted. A complete recovery protocol is still open.
7. **Payment:** `Signed`, `Broadcast`, `Pending`, `Confirmed` and `Finalized` are separate states. A transaction not finalized under the chain rule does not satisfy the source's in-app execution gate.
8. **External payment:** acceptance of an external-payment option does not equal payment verification; the order stays in the payment-verification path until the required approval exists.
9. **Delivery:** upload completion is not acceptance of file security/integrity. File type/size, security scan, SHA-256 integrity and customer-scoped authorization remain required.
10. **Feedback:** `No Feedback` is distinct from both positive and negative feedback. `Not Satisfied` does not itself establish provider misconduct; a dispute is a separate state path.
11. **First verification:** approval requires 100 valid votes and at least 80 approvals. Missing votes do not count as approvals and an undersized committee must not be treated as complete.
12. **Second verification:** the second 100-node committee must be independent and non-overlapping, with at least 90 approvals. Failure freezes settlement and routes the record to dispute/re-review under the source rules.
13. **Settlement:** all financial outputs remain linked to the Settlement Record ID and duplicate payment/reward must be prevented. Final settlement depends on the required verification stages.
14. **Blockchain:** a transaction's local submission or broadcast does not prove canonical finality; consumers must use the blockchain's authoritative finality state.

Retry policy, idempotency key, timeout budget, compensation semantics, retry ownership and exact error codes are all `unknown` until assigned to an approved interface/protocol task.

## 6. Versioning and compatibility obligations (without inventing a protocol)

Each future concrete contract must specify at least:

- Stable contract identifier and owning producer.
- Consumer list and compatibility expectations.
- Versioned schema with backward/forward compatibility rules.
- Required versus optional fields and validation constraints.
- Authentication, authorization and role eligibility.
- Data classification, confidentiality, integrity and privacy rules.
- Success, pending, rejection and failure outcomes.
- Idempotency, duplicate suppression, retry and timeout semantics.
- Observability/audit evidence and correlation to Task ID, Order ID, Node ID or Settlement Record ID as applicable.
- Deprecation and migration approach.

The current source does not select REST, gRPC, message queues, libp2p, WebSockets, a serialization format, database protocol, cryptographic signature algorithm or consensus messages. No such choice is made in this map.

## 7. Unresolved contract decisions and owner boundaries

- Node discovery/bootstrap, peer admission, node identity proof and membership revocation.
- Network Coordinator authority, delegation, availability, state replication and owner recovery.
- Model Manifest/Partition Map schema, model artifact provenance/signature and stage compatibility.
- Scheduler fairness, placement, stage-result acceptance, checkpointing, recovery and duplicate suppression.
- Intermediate activation protection, data minimization, transport and processing-node visibility.
- Order contract versioning, payment idempotency, escrow, external-payment proof, cancellation/dispute/refund and price/FX snapshots.
- Private Object Storage API, encryption keys, malware scanning, download token and access-revocation propagation.
- Committee selection randomness/independence proofs, role eligibility, conflict-of-interest, anti-Sybil/collusion and signature format.
- Project Settlement Record canonical serialization/hash, allowed on-chain fields, transaction batching and finality confirmation.
- Wallet key derivation/storage/recovery, signing and role-specific key separation.
- RPC/API authentication, query consistency, rate limiting, governance authorization and protocol activation.

These choices remain open where the source assigns them to later protocol, feasibility, security, economic or owner decisions. This document does not approve any of them.

## 8. Source traceability

| Interface / flow | Primary source sections |
|---|---|
| Model catalogue, licence, local inference and hardware gates | §§4–5 |
| Defined Tasks, parameters, prompt injection boundary and listing | §§6, 12 |
| Network setup, management, node join and health/recovery | §§9–11 |
| Payment, order and execution flow | §§12–13 |
| AI Compute / Blockchain separation and role boundaries | §§14–17 |
| Validator and Task Verification committee eligibility | §§18–19 |
| Reputation calculation and reward semantics | §§8, 20, 23, 27 |
| Private file delivery, customer authorization and data protection | §§21–23, 28 |
| Settlement record, independent verification, audit and final settlement | §§23–26 |
| Node failures, network security, customer data and owner-node failure | §§28–29 |
| Wider service and settlement ecosystem | §32 |

## 9. Acceptance boundary

This partition maps the source-defined producer/consumer boundaries, required data classes, dependency gates and observable success/failure states across local inference, distributed compute, order/payment, delivery, verification, settlement and blockchain. It does not create executable APIs, schemas, transport protocols or security primitives. The separate detailed workflow/state-machine map, security/privacy review and consolidated decision register remain outstanding; no product interface is claimed as implemented.

**Evidence paths:** `Production/task-decomposition/main-document.md`; `Production/Development/base-documents/project-mapping-engineer/task-reports-system-context-and-stakeholders.md`; `Production/Development/base-documents/project-mapping-engineer/task-reports-components-and-ownership.md`; `Production/Development/base-documents/project-mapping-engineer/task-reports-domain-model-data-and-persistence.md`.

## Final activation reconciliation — MAP-WP-ARCH-001-001 — 2026-12-07

The status statements above retain their original dated context. The consolidated Project Mapping activation now closes the earlier pending-partition references: all twelve canonical partitions are present with substantive, evidence-backed content; OUT-001 through OUT-008 remain verified; ACC-001 through ACC-007 are accepted in the final Task Status record. The root append-only index contains the MAP-WP-ARCH-001-001 record and the Senior Engineer coordinator hand-back is recorded in the Senior Engineer Work Log. The original Project Mapping activation was resumed and completed with `normal_activation_count = 1`; no additional specialist activation was created.

This acceptance is limited to the WP-ARCH-001 architecture-baseline and traceability scope. It does not approve any open product/technology decisions or claim a Windows application, executable, local model runtime, distributed network, blockchain service, wallet or production deployment exists. The Windows build manifest remains pending owner decision, and all downstream implementation/build/runtime tasks retain their own acceptance obligations.

---

## WP-MODEL-001 — Model-domain interfaces and data/control flows — MAP-WP-MODEL-001-001 — 2026-12-08

**Baseline:** main commit `1afe27ea76e6bf4754e7a502d1b11a9d7dc9891e`; source blob `5253d29bd2f70043719777d6335200b498c81ffb`; §§4, 4.1, 5, 9.1–9.3 and 31.1.  
**Assurance:** source-defined logical interfaces only. No API, transport, serialization format or product endpoint is implemented or approved by this parent mapping.

### 1. Logical model-domain interface catalogue

| Stable map ID | Producer → consumer | Inputs / contract data | Output / success condition | Failure / boundary |
|---|---|---|---|---|
| MAP-WP-MODEL-001-IF-001 | Approved-source registry / catalogue → acquisition adapter | Model identity, publisher/repository identity, immutable revision, requested URI, approved-origin evidence | Adapter receives a source/revision request tied to one immutable revision | Unknown/unapproved origin, unpinned revision or redirect outside approved origin fails closed; no silent fallback |
| MAP-WP-MODEL-001-IF-002 | Acquisition adapter → manifest/integrity verifier | Retrieved artifact bytes, exact revision binding, artifact identity/role, expected size, manifest completeness, retrieval/redirect provenance | Per-artifact verification input bound to exact version and expected inventory | Partial, extra, missing or revision-mixed artifacts cannot be promoted |
| MAP-WP-MODEL-001-IF-003 | Integrity/authenticity verifier → quarantine / verified-artifact boundary | Digest comparison evidence, signature/signer statement, trust-root reference and manifest result | Separate integrity and authenticity outcomes; only complete, accepted artifact may proceed | Digest match alone does not establish signer identity; missing/mismatched/untrusted evidence remains rejected or quarantined |
| MAP-WP-MODEL-001-IF-004 | Licence evidence register / reviewer → context eligibility gate | Exact model version, artifact scope, primary licence text and terms, retrieval/review dates, reviewer/scope, attribution and restrictions | One allow/restrict/block/unknown outcome per intended use context | Unclear/conflicting terms or missing reviewer evidence block the affected context; no cross-context inheritance |
| MAP-WP-MODEL-001-IF-005 | Source/integrity/licence gates + compatibility preflight → local model runtime | Exact version/manifest, source status, integrity/authenticity evidence, local-inference eligibility, runtime/format and host measurement evidence | Local execution may be offered only when all independent required gates pass | A compatible runtime does not cure licence/source failure; a permitted licence does not prove runtime compatibility |
| MAP-WP-MODEL-001-IF-006 | Catalogue/model version + stage compatibility → Model Partition Manager / Network Owner | Exact Model Version, architecture, supported partition rule, smallest executable stage evidence, node capability/resource profile and distributed-use eligibility | Version-bound ordered Model Partition Map with stage descriptors and placement constraints | Unsupported granularity, unknown node suitability or missing distributed licence/cache permission blocks assignment; no Tensor Parallelism substitution |

### 2. Context eligibility is an explicit input gate

The six contexts are separate contract dimensions: local inference; commercial service; redistribution; transfer to compute nodes; node caching; and user download. Each decision carries its own exact-version and artifact evidence, conditions and reviewer. A local-use outcome does not satisfy the distributed transfer/cache gate. A user-download permission does not imply redistribution or commercial-service permission.

### 3. Logical data/control flow and network separation

Local flow: catalogue discovery → approved-origin/revision check → artifact retrieval → integrity/authenticity review → exact-version licence decision for local use → local hardware/runtime preflight → local runtime. No external compute-node membership is required.

Distributed flow: catalogue/model version → distributed-use licence and cache eligibility → stage/partition suitability → Network Owner's Model Manifest/Partition Map → network coordination and scheduler → eligible compute nodes processing successive stages → final output. Pipeline Parallelism sends intermediate stage outputs to the next stage; this is not Tensor Parallelism.

The Network Owner's Model Manifest and Model Partition Map are management/ownership-plane inputs under source §9.3. They are not a model's internal architecture and do not merge the AI Compute Network with the Blockchain Network. Blockchain consensus, wallet signing and order settlement are not catalogue interfaces.

### 4. Contracts deliberately not invented

The parent map does not define endpoint names, function signatures, schema field spelling, wire protocol, transport, database, queue, retry count, timeout, idempotency key, digest/signature algorithm or public API. The canonical schema and detailed adapter/verifier/preflight contracts are assigned to WP-MODEL-002..006 and WP-MODEL-007..016. Existing architecture interface IF-01 for Catalogue → Local Model Runtime remains the broad system-level relation; the MAP-WP-MODEL-specific IDs refine this task's data/control concerns without replacing that interface or declaring its endpoint implemented.


## WP-AI-LOCAL-001 — Local execution interfaces, contracts and data/control flows — MAP-WP-AI-LOCAL-001-001 — 2026-12-08

**Map baseline:** main eb029196804d250ceace247317ae2cd099032a47. **Authority:** source §§1–2, 4–6, 28–29; OUT-001 §§2–8; OUT-002 §§2–6; accepted WP-APP-001 and WP-MODEL-001 boundaries; local WBS. This is a logical contract map, not an executable API or wire/schema specification.

### 1. Logical interface catalogue

| Stable interface ID | Producer → consumer | Inputs / evidence transferred | Expected output / postcondition | Failure and compatibility boundary | Contract owner / state |
|---|---|---|---|---|---|
| MAP-WP-AI-LOCAL-001-IF-001 | Windows hardware probes (WP-AI-LOCAL-007) → normalized capability snapshot (WP-AI-LOCAL-008) | CPU/GPU identity and capability, RAM/VRAM, available storage, driver/runtime observations; units, method, device, timestamp, provenance and confidence | Per-host/per-device snapshot with explicit missing, stale or inaccessible values | Missing mandatory telemetry is unavailable, not zero; incomparable units or devices are not silently merged | WP-AI-LOCAL-002 / 007 / 008; contract to be specified and implemented by children |
| MAP-WP-AI-LOCAL-001-IF-002 | Model requirement evidence (WP-MODEL-001) + Host Capability Snapshot (IF-001) → Compatibility Evaluator (WP-AI-LOCAL-009) | Exact model revision/format/context requirement profile; host snapshot; required driver/runtime predicates | Revision/snapshot-bound outcome and reasons: Compatible, Compatible with Performance Warning or Not Compatible | Incomplete evidence emits no compatibility pass; warning is not a performance guarantee; margin remains provisional until benchmark calibration | WP-AI-LOCAL-003 / 009 / 010; source-defined outcome, executable contract unknown |
| MAP-WP-AI-LOCAL-001-IF-003 | WP-MODEL-001 catalogue/source/provenance/licence evidence → acquisition adapter (WP-AI-LOCAL-011) | Model ID, immutable revision, approved source/origin, exact artifact inventory, local-inference eligibility and restrictions | Acquisition request tied to one exact revision and intended local-use context | Mutable reference, unknown/unapproved origin, disallowed local use or unresolved eligibility fails closed; local-use permission is not distributed-transfer permission | WP-MODEL-001 and WP-AI-LOCAL-004 / 011; source/model gate ownership preserved |
| MAP-WP-AI-LOCAL-001-IF-004 | Acquisition staging (WP-AI-LOCAL-011) → integrity/authenticity and eligibility gate (WP-MODEL-001 / WP-AI-LOCAL-012) → verified cache | Retrieved bytes, exact revision and artifact identity, expected size/manifest, requested/final origin and redirect evidence, verification/eligibility results | Complete accepted artifact set; atomic cache activation only after every required gate passes | Partial, mismatched, corrupt, unauthenticated, unpinned or ineligible artifacts cannot become loadable; a digest match alone is not publisher authenticity | WP-AI-LOCAL-004 / 011 / 012 / 013 plus WP-MODEL-001; algorithms, trust root and cache schema unresolved |
| MAP-WP-AI-LOCAL-001-IF-005 | Verified cache + accepted local eligibility + compatibility result + approved runtime configuration → runtime adapter (WP-AI-LOCAL-014) | Exact model revision/artifact set, gate evidence, host snapshot reference, runtime/provider capability and resource reservation request | Runtime model instance bound to the exact revision; ready only after load and reservation succeed | A compatible host does not cure source/licence failure; a permitted model does not prove runtime compatibility; unapproved runtime remains ineligible | WP-AI-LOCAL-005 / 014 / 015 / 016; runtime/provider not selected |
| MAP-WP-AI-LOCAL-001-IF-006 | Local session coordinator (WP-AI-LOCAL-017/018) ↔ runtime adapter (WP-AI-LOCAL-014) | Session/turn identity, exact model revision, ordered input/context, runtime operation request and cancellation request | Open/load, run, stream where supported, stop/cancel and close/unload outcomes; separate partial/completed/failed status | Only ready runtime accepts inference; cancellation must acknowledge stop or return an explicit failure/timeout; partial output is not final; retry must not duplicate a completed turn | WP-AI-LOCAL-005 / 006 and granular children; exact API signatures and streaming/cancel semantics remain child-owned |
| MAP-WP-AI-LOCAL-001-IF-007 | Runtime/session failure and resource events → local UI/diagnostic boundary | Non-sensitive operation ID, model revision reference, status/error category, resource state and safe diagnostic context | Actionable local status and recovery guidance without private prompt/context payloads | Prompts, secrets, private outputs and sensitive file content are not ordinary diagnostic payloads; a local failure does not trigger silent remote execution | WP-AI-LOCAL-016 / 018 and Safety OUT-002; no logging/telemetry implementation observed |

The existing model-domain interface MAP-WP-MODEL-001-IF-005 already connects independent source/integrity/licence gates plus compatibility preflight to the local runtime. The local IF-003/004/005 entries refine the local transfer/cache/runtime responsibilities; they do not replace or contradict that model-domain relation.

### 2. Logical data and control flow

**Local data flow (logical):**

1. AI Workspace / Run Model Locally selects a model exposed by the existing WP-APP-001 shell boundary.
2. Model catalogue/provenance/licence evidence from WP-MODEL-001 supplies exact revision, artifact identity and local-use eligibility.
3. Host probes provide a time-bound capability snapshot; the compatibility evaluator compares it with the exact revision requirements and returns one of the source-defined outcomes or an incomplete-evidence condition.
4. The acquisition adapter retrieves only the approved exact revision and complete artifact inventory.
5. The integrity/authenticity and usage-eligibility gates evaluate the retrieved artifact set; only a complete accepted set is atomically activated in the verified cache.
6. The approved runtime adapter loads the exact verified revision after compatibility and runtime readiness pass.
7. The local session binds ordered messages/context to that exact revision/runtime, executes a turn, and distinguishes partial, completed, cancelled and failed outputs.
8. The runtime/session releases its reserved resources and preserves the local-data boundary on completion, cancellation or failure.

**Control flow and gate order:** exact identity/source/eligibility → current host evidence/compatibility → acquisition and artifact verification → approved runtime readiness/load → local session inference → response and release. Source, licence, integrity/authenticity, host compatibility and runtime readiness are separate gates; no one gate implies another.

**Network boundary:** approved model artifact/catalogue retrieval may use a network source. Local prompts, conversation context, private files, intermediate buffers and generated private outputs are not sent to volunteer compute nodes or blockchain in local mode. No failure fallback silently selects distributed compute. Creating/joining a network is a separate user operation.

### 3. Relationship semantics and dependencies

The relationship types used in this map are distinct:
- **supplies:** a producer provides evidence/data to a consumer.
- **gates:** a decision/evidence predicate permits or rejects a subsequent operation.
- **invokes:** a consumer requests an operation from an owner.
- **returns:** an operation produces an outcome/status for its caller.
- **pins:** a session/run remains bound to one exact model revision/artifact set.
- **owns:** the named Task owns the detailed contract/implementation acceptance.
- **traces-to:** a contract or component is linked to a source requirement and acceptance criterion.

Task prerequisites remain separate from these runtime/data/control relations. The only direct prerequisites of WP-AI-LOCAL-001 in dependency-graph.json are WP-INIT-002, WP-APP-001 and WP-MODEL-001. The graph's three-field node model is not used to store any interface, map element, runtime dependency or relationship above.

### 4. Contracts deliberately not invented

This Task and mapping do not define endpoint names, function signatures, DTO/property spelling, serialized JSON schema, database tables, cache path, transport, IPC, queue, event-bus, authentication primitive, authorization policy implementation, digest/signature algorithm, retry count, timeout number, idempotency key, thread/concurrency limit, model-specific context limit or runtime process topology. These remain unapproved or child-owned decisions. They must be specified and verified in WP-AI-LOCAL-007..018, WP-MODEL-001 descendants and WP-ARCH-020 where applicable.


## WP-AI-TASK-001 — Defined Task logical interface map — MAP-WP-AI-TASK-001-001

**Baseline:** `main` 47a2f04503319f0646c34b0350cab2a097d07a0c; source blob `5253d29bd2f70043719777d6335200b498c81ffb`; WBS blob `db292a2cd63094fe0fe7fdacb3ae576696729235`. Logical domain contracts only: no endpoint, RPC, DTO, wire format, event schema or persistence protocol is defined here.

| Contract ID | Producer → consumer | Input → output / invariant | Owner |
|---|---|---|---|
| MAP-DT-IF-001 — draft definition | Provider authoring → Defined Task draft | Task name, parameters, prompt and General Information → revision-scoped draft. Invalid data remains distinguishable from publishable data. | WP-AI-TASK-002/006. |
| MAP-DT-IF-002 — parameter validation | Input editor → parameter validator/reference checks | Source-defined fields → type, requiredness, 100-field maximum, exact four-choice cardinality and unique 32-char keyword validation. | WP-AI-TASK-003/008/009. |
| MAP-DT-IF-003 — prompt reference resolution | Main Prompt template → same-revision parameter definitions | Template and `/keyword` uses → references bound to unique same-revision parameters or explicit errors. | WP-AI-TASK-004/010/011. |
| MAP-DT-IF-004 — publication snapshot | Validated draft → published revision/listing | Validated definition → new immutable version; prior versions remain unchanged. | WP-AI-TASK-002/006/007. |
| MAP-DT-IF-005 — order binding | Published offering → customer order | Selected published revision + customer acceptance → order bound to exact version. | WP-AI-TASK-002/007 and order package. |
| MAP-DT-IF-006 — customer values | Order context → prompt assembly | Submitted values mapped against accepted revision; required absence blocks, optional absence remains absent. | WP-AI-TASK-005/012/013. |
| MAP-DT-IF-007 — prompt to execution | Trust-separated prompt assembly → local/distributed model consumer | Platform/system instructions, provider prompt and customer data retain distinct trust classes; only scoped task context is passed. | WP-AI-TASK-005/012 and AI execution package. |
| MAP-DT-IF-008 — General Information | Defined Task domain → Explore/service detail | Approved fields are exposed; response time is an estimate and external-payment is a declaration. | WP-AI-TASK-002 domain, future Explore consumer. |

### Failure/consistency semantics

Unsupported type, excessive parameter count, invalid choice count, missing required value, duplicate/overlength keyword, or unresolved prompt reference must not be silently accepted. References are revision-scoped; order acceptance binds the exact published version; customer values remain untrusted. Distributed-compute transfer requires minimization/disclosure; transport encryption does not conceal processing data from the node handling it.

### Unselected details

No endpoint paths, HTTP/RPC methods, request/response JSON, field wire names, error-code enumeration, auth-token format, event bus, transaction boundary, storage protocol or crypto profile is specified. These require downstream contract ownership and approved architecture. No shared API/schema change or CHG is introduced by this map.

## WP-IDENTITY-001 — Identity and role logical interfaces — MAP-WP-IDENTITY-001-001 — 2026-12-09

**Evidence baseline:** main `1c9a173640e60bdd978c71ec5ae359459e146a3f`; OUT-001 §§2–15; source §§9.3, 10, 14.1–14.3, 15.2–15.3, 17–19 and 28. No API, protocol, schema or cryptographic wire contract is approved by this parent Task.

### Logical producer/consumer boundaries

| Interface ID | Producer / accountable side | Consumer / relying side | Logical input | Logical output / observable decision | Contract status and owner |
|---|---|---|---|---|---|
| `MAP-WP-IDENTITY-001-IF-001` | Principal / Identity domain | Network Management / Network Owner assignment | Principal identity evidence and owner-assignment request. | An attributable principal-to-owner relationship or explicit pending/rejected outcome. | Domain requirement only; principal schema/provider is WP-IDENTITY-002 (007/008). |
| `MAP-WP-IDENTITY-001-IF-002` | Node admission / membership domain | Network Management, node registry and compute/ledger consumers | Network ID/invitation, join request, resource/hardware review, owner decision and technical node-identity evidence. | Admitted node membership or explicit pending/rejected state. | Source-defined flow; exact proof and wire protocol remain open under WP-IDENTITY-002/005. |
| `MAP-WP-IDENTITY-001-IF-003` | Role-owning domain | Compute Operations, Blockchain Full Node, Validator Center, Task Verification, Wallet/Treasury | Role request, subject/node binding, purpose and role-specific eligibility evidence. | One explicit role grant/denial/suspension with its own authority scope. | Role taxonomy fixed; detailed permission matrix and enforcement are WP-IDENTITY-004 (011/012). |
| `MAP-WP-IDENTITY-001-IF-004` | Credential/key-purpose authority | The exact service/operation that relies on the credential | Purpose-bound credential assertion for principal/management, compute, full node, validator, task verifier, wallet or treasury. | An authorization decision only for the matching purpose/role/context; no cross-role inheritance. | Requirement only; algorithms, formats, issuer and custody are WP-IDENTITY-003 (009/010). |
| `MAP-WP-IDENTITY-001-IF-005` | Identity/credential lifecycle authority | Network membership, compute, full node, validator, verifier, wallet and audit consumers | Rotation, suspension, revocation or recovery decision and effective-state evidence. | Updated role/credential state, attributable event and confirmed/unknown propagation status. | Required boundary only; propagation/cache/history protocol is WP-IDENTITY-005 (013/014). |
| `MAP-WP-IDENTITY-001-IF-006` | Validator and Task Verification eligibility/selection domains | Blockchain consensus and order/settlement verification consumers | Role-specific eligibility and conflict/common-ownership evidence. | Validator participation decision or an appropriately sized independent verifier committee; otherwise Pending Verification. | Distinct responsibilities source-defined; selection evidence/mechanisms remain with validator and WP-IDENTITY-006 (015/016). |
| `MAP-WP-IDENTITY-001-IF-007` | Identity/ownership data authority | Network peers, validators, verifiers, owner workflows and security operations | Requested attributes for a defined purpose and role. | Minimum authorized disclosure, denial or unavailable/indeterminate evidence; no secret material disclosure. | Privacy requirement only; legal basis, consent, retention, residency and exact attribute contracts remain open. |

### Cross-domain data/control flow invariants

- Authentication/identity evidence is not a role grant; role eligibility is not the same as network membership.
- Network Owner management authority is distinct from a coordinator service identity, node-instance identity and wallet/treasury signing authority.
- A credential for one role/purpose is not accepted as authority for another. Co-hosting roles does not create shared credentials, stake, eligibility, rewards or penalties.
- Full Node ledger duties do not grant Validator consensus signing; Task Verification is not model execution or blockchain consensus.
- Revocation/suspension must reach future-action consumers; an unconfirmed propagation state is unknown, not success. Historical signatures retain their signing-time evidence and attribution.
- Public role metadata and display aliases cannot substitute for restricted ownership proof or secret credential data.

### Explicitly undefined interface contracts

No HTTP/RPC endpoint, function signature, message/event name, field list, serialization, versioning, key format, signature algorithm, nonce/replay field, authorization token, retry/idempotency behavior, timeout or transport is specified by this parent baseline. These contracts remain with the identity children and owner-approved architecture. No API or protocol source was found in the tracked tree at `1c9a173640e60bdd978c71ec5ae359459e146a3f`.


## WP-NET-CREATE-001 — Distributed compute-network creation and ownership — MAP-WP-NET-CREATE-001-001 — 2026-12-09

### Logical producer / consumer contract register

These are domain-level interactions and responsibility boundaries. No executable endpoint, function, message, event, transport or serialization is asserted.

| Interface ID | Producer → consumer | Logical input / output boundary | Preconditions / failure semantics | Owner / source |
|---|---|---|---|---|
| MAP-WP-NET-CREATE-001-IF-001 | Owner workflow → Network Management | Owner intent and setup context → attributable creation operation request. | Missing/ambiguous authority is denied or pending; no active network is advertised. | WP-NET-CREATE-004/005; source §9.4; OUT-001 §7. |
| MAP-WP-NET-CREATE-001-IF-002 | Identity/Ownership domain → Network Management | Owner principal and authorization evidence → allow/deny/indeterminate outcome. | Device identity or display alias is not owner proof; unknown is not authorization. | WP-IDENTITY-001 prerequisite; WP-NET-CREATE-004/011; OUT-001 §§4, 7, 11. |
| MAP-WP-NET-CREATE-001-IF-003 | Model Catalogue/provenance → Network Management | Model identity, exact revision, provenance/licence evidence → eligible/ineligible model reference. | Missing, stale, mutable or unreviewed revision/licence prevents activation. | WP-MODEL-001; WP-NET-CREATE-002; source §9.1; OUT-001 §§5–7. |
| MAP-WP-NET-CREATE-001-IF-004 | Partition Manager → Network Management/Scheduler | Coherent map revision, ordered stages, predecessor/successor and stage I/O contracts → assignable logical stage plan. | Gap, cycle, duplicate stage, revision mismatch or incomplete map rejects the plan; detailed schema is child-owned. | WP-NET-CREATE-002/007/008; OUT-001 §6. |
| MAP-WP-NET-CREATE-001-IF-005 | Host/Compute Node capability assessment → Scheduler/Partition Manager | Timestamped measured/estimated/declarative/unavailable resource and runtime/network evidence → stage compatibility decision. | Unknown/unavailable is not pass; no assignment exceeds evidenced capacity. | WP-NET-CREATE-003/009/010; source §9.2; OUT-001 §6. |
| MAP-WP-NET-CREATE-001-IF-006 | Network Management → management persistence/ID allocation | Creation Operation, unique Network ID decision, model/partition references and initial management records → durable state or retryable/recovery-required outcome. | No partial state is Active; transaction/rollback/idempotency details belong to WP-NET-CREATE-005/013. | Source §9.4; OUT-001 §§7–8, 12. |
| MAP-WP-NET-CREATE-001-IF-007 | Network Management → Node Registry/first Compute Node | Authorized admission request with distinct node identity and stage/resource evidence → accepted, rejected, pending or indeterminate membership. | Owner identity alone is insufficient; retries reconcile previous outcome before duplicate side effects. | WP-NET-CREATE-005/014; source §9.4; OUT-001 §9. |
| MAP-WP-NET-CREATE-001-IF-008 | Management Backup/Restore → Network Management | Versioned backup reference, integrity/authorization evidence and restore request → reconciled management state and auditable recovery result. | Invalid/stale/unauthorized backup is not trusted; restore cannot silently change model/partition/config revision. | WP-NET-CREATE-006/015/016; source §§9.3, 28–29; OUT-001 §10. |
| MAP-WP-NET-CREATE-001-IF-009 | Pipeline stage N → next ordered stage | Model input/intermediate activation with exact model/partition revision and stage context → next-stage input/output. | Revision and stage order remain coherent; receiving node can inspect plaintext data assigned to it. | AI Compute Network/model runtime; source §1.1; OUT-001 §§6, 11. |
| MAP-WP-NET-CREATE-001-IF-010 | AI Compute Network ↔ Blockchain Network boundary | Separate domain references/authorized chain-facing operations only when later approved contracts define them. | Compute membership grants no chain/validator/verifier/wallet/treasury authority; no RPC/event/ledger contract is specified by this parent. | WP-ARCH-001; source §§1.2, 14.1–14.3; OUT-001 §11. |

### Cross-domain flow invariants

- Owner authorization is a management control input, not a compute payload or node membership outcome.
- Model revision/licence and Partition Map integrity precede stage assignment; neither is inferred from a UI label.
- Capability evidence is a precondition for assignment, not a post-hoc performance claim.
- Membership is an explicit management outcome and distinct from owner principal, device presence and stage assignment.
- Management data/recovery material is not sent to compute peers except the minimum role-required subset.
- Compute stage data can be visible to the receiving node; transport encryption alone does not provide confidentiality from that node.
- Blockchain, validator, verifier, wallet and treasury credentials and authority remain purpose-separated.

### Explicitly undefined interface contracts

No HTTP/RPC endpoint, URI, function signature, API version, message/event name, field list, serialization, schema version, node ID format, signature algorithm, key format, nonce/replay field, authorization token, transport, timeout, retry/backoff parameter or database transaction protocol is specified by this parent. These details belong to assigned child tasks and approved architecture; this map must not be used as if these interfaces were already implemented.

### Direct dependencies and child hand-off

- Incoming validated prerequisites: WP-INIT-002 (`hard_dependency`); WP-ARCH-001, WP-MODEL-001 and WP-IDENTITY-001 (`contract_or_interface_dependency`). The Task Status prerequisite review records the required artifact and consumer reason.
- Parent child packages: WP-NET-CREATE-002 model/partition; WP-NET-CREATE-003 capacity/benchmark; WP-NET-CREATE-004 owner identity/configuration/secrets; WP-NET-CREATE-005 transactional creation/first member; WP-NET-CREATE-006 management backup/restore.
- Detailed children: WP-NET-CREATE-007..008, 009..010, 011..012, 013..014 and 015..016 respectively. Parent membership does not imply a graph dependency from child back to parent or mark a child done.
- No dependency edge, Catalog item or task owner changed in this mapping activation.
