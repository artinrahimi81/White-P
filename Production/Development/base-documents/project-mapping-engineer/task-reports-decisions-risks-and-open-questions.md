# Architecture Decision, Open-Question, Risk and Task Traceability Register

- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Output:** OUT-008 — Consolidated architecture decision, open-question, risk and task traceability register
- **Status:** Consolidated source-to-task register. Open questions remain open; this document is not an owner approval, ADR approval, legal opinion, security certification or implementation claim.
- **Repository snapshot:** `artinrahimi81/White-P`, `main`, commit `7a794eb9cfb7eab0a24e35b4cb483d712eedc89c`.
- **Authoritative product source:** `Production/task-decomposition/main-document.md`, blob `5253d29bd2f70043719777d6335200b498c81ffb`.
- **Task catalogue:** `Production/Development/task-catalog.md`, blob `34a8805d87fc47ec4d872f7002f62a33f236413c`.
- **Dependency graph:** `Production/Development/dependency-graph.json`, blob `0d37bae8f0ddcf847542fea090dafd11509d041a`.
- **Windows product build manifest:** `Production/Development/windows-product-build.json`, blob `87221704b3b865f77b25216f96629e430d3a3801`.

## 1. Purpose and decision-control rules

This register consolidates the unresolved architectural, product, security, economic, operational and deployment choices surfaced by the product source and the WP-ARCH-001 architecture partitions. It gives each question a stable reference **within this document**, records the current evidence boundary, and links it to existing task ownership.

The references `OD-01` through `OD-20` are register-local identifiers only. They are not approved Architecture Decision Record IDs, Change IDs, Graph task IDs or evidence that a decision has been made.

Decision states used here:

- **Source-defined constraint:** the product source already defines a requirement or invariant. It must not be re-opened as though it were a free choice unless a formal requirement change is approved.
- **Open — owner decision:** a material choice is explicitly unresolved and must not be made by implementation convenience.
- **Open — specialist specification:** a downstream task must produce the alternatives, evidence, contract or recommendation; approval remains with the authority designated by the project.
- **Observed repository state:** a fact read from this exact repository snapshot, not an architecture preference.
- **Deferred/future consideration:** a possible later capability, not a version-one commitment.

No proposal, example, likely technology, default framework, public repository sample or previous discussion is treated as approval unless the canonical project record explicitly records the owner decision.

For each unresolved decision, the responsible downstream task must:
1. define the question and boundaries;
2. present viable options, trade-offs, constraints and evidence;
3. distinguish recommendation from decision;
4. record the authorized decision and its approver where owner approval is required;
5. update affected interfaces, schemas, tests and task traceability;
6. identify affected tasks and revalidation obligations.

A task being listed as an owner does not authorize it to approve a decision reserved for the project owner.

## 2. Source-defined constraints that are not open choices

The following points are already established by the current product source and must be preserved in downstream work unless the owner approves a formal requirement change:

- **Windows-first v1 and English UI:** the initial desktop product is for Windows and the UI text is English. The specific framework, language, runtime, packaging and update mechanism are not chosen.
- **Pipeline Parallelism:** distributed inference assigns model stages across computers. Do not silently substitute Tensor Parallelism. The possible future role of Tensor Parallelism remains a future consideration.
- **Independent networks:** AI Compute Network and Blockchain Network have separate responsibilities and protocol boundaries. A compute node is not automatically a Blockchain Full Node, Blockchain Validator or AI Task Verification Node.
- **Local inference independence:** local model execution does not require joining another user's compute network or participating in blockchain consensus.
- **Initial hardware headroom:** the source defines a 20% initial safety margin for hardware compatibility. This does not replace practical benchmarks or define universal performance guarantees.
- **Node identity:** a display alias is not technical identity proof; network membership requires a verifiable node identity and owner admission.
- **Role separation:** where one computer hosts multiple roles, identity, keys, privileges, eligibility/stake, duties, rewards and penalties remain separate.
- **Sensitive management state:** the Network Owner's computer must not be the sole copy of critical network management information; required management data is to be protected and backed up.
- **Intermediate-data privacy limit:** encrypted transport alone does not hide plaintext intermediate model data from a participating compute node that must process it. Material distributed-processing exposure must be disclosed.
- **Private deliverables:** delivery files require private storage, integrity/validation controls and server-side authorization scoped to the customer/order. Hiding a URL is not access control.
- **Payment gate:** in-app orders are not admitted to execution merely because a transaction was submitted; the specified blockchain finality condition must be met. External payment uses its separate authorized verification path.
- **Feedback semantics:** `Satisfied`, `Not Satisfied` and `No Feedback` are distinct. Silence is not satisfaction, and negative feedback alone is not proof of misconduct or a Dispute.
- **Two-stage verification:** stage one requires exactly 100 valid votes and at least 80 approvals; stage two requires a separate, non-overlapping committee of exactly 100 valid votes and at least 90 approvals. Nonresponse is not an approval. A complete two-stage path therefore needs at least 200 eligible independent members.
- **Settlement safety:** final settlement follows successful completion of both verification stages; failed second-stage audit blocks finalization and invokes the source-defined Frozen/Dispute/Re-Review path. Duplicate payment/reward is prohibited.
- **Public-chain privacy:** private files, prompts, personal customer data and download links are not to be published to the public chain; only the source-permitted minimized settlement anchors are considered.
- **Unapproved choices remain open:** proposal, example, status label or conceptual map must never be treated as owner approval.

## 3. Consolidated open-decision docket

| Ref | Open question / decision boundary | Required evidence or decision package | Existing task ownership |
|---|---|---|---|
| OD-01 | **Windows application technology and product target:** select UI framework/runtime/language, exact target/project structure, toolchain, packaging/installer and reproducible Windows build process. | Evidence-backed comparison, licensing and maintenance review, selected target/source roots, exact argv commands, artifact paths, Windows CI and explicit owner approval. | `WP-ARCH-020` (feasibility-engineer; owner approval required); after approval only, `WP-APP-020` bootstraps the real Windows target. |
| OD-02 | **Model catalogue, initial model set and licence eligibility:** which exact models/versions and modalities are eligible for local execution or distributed weight/stage placement; how provenance, integrity and licence constraints are verified. | Per-version metadata, official source, file-integrity evidence, licence assessment for local use and distributed/redistributed weights, runtime compatibility and eligibility decision. | `WP-MODEL-001` and `WP-MODEL-002–006`; related security controls in `WP-SECURITY-004`. |
| OD-03 | **Partition granularity and stage suitability:** define the smallest independently assignable model stage for each supported model and how model-specific stage graphs are validated. | Model/runtime-specific partition contract, stage compatibility rules, benchmark evidence, dependency/order validation and explicit unsupported cases. | `WP-NET-CREATE-001`, especially `WP-NET-CREATE-002–003`; local/model prerequisites in `WP-MODEL-001). |
| OD-04 | **Network scale and multi-network participation:** maximum network size, whether a computer may join several networks, and resource isolation when multiple roles/workloads coexist. | Capacity assumptions, resource contention tests, operator/user controls, admission rules and failure analysis. | `WP-NET-CREATE-001`, `WP-NET-JOIN-001`, `WP-NET-OPS-001`; identity and authorization in `WP-IDENTITY-001). |
| OD-05 | **Network Owner and management authority:** which management actions require owner authorization, whether/delegation of administration exists, and how management state survives owner-device loss. | Authority matrix, protected management configuration, encrypted backup format, recovery authority, restore/failover exercise and auditable ownership changes. | `WP-NET-CREATE-004–006`, `WP-IDENTITY-001`, `WP-SECURITY-003` and `WP-SECURITY-008`. |
| OD-06 | **Node identity, ownership proof and admission:** how principals, accounts, devices, compute nodes and protocol roles are bound; how invitations, owner approval, resource quotas, credential suspension and revocation work. | Identity/principal schema, role-to-key matrix, owner approval and user-consent rules, server-side authorization, lifecycle/revocation evidence and privacy-preserving ownership/Sybil analysis. | `WP-IDENTITY-001–006`; network admission `WP-NET-JOIN-001`; granular identity work packages `WP-IDENTITY-007–016`. |
| OD-07 | **Health thresholds, scheduling and failover:** numeric connection-health thresholds, heartbeats, stage assignment, backup coverage, checkpoint cadence, retries and recovery consistency. | Observable network-test dimensions, measured thresholds with target owner, primary/backup coverage, last-valid-state checkpoint model, failure injection and duplicate/stale-output tests. | `WP-NET-OPS-001–007`; granular telemetry/failover tasks `WP-NET-OPS-008–019`; compute setup `WP-NET-CREATE-001`. |
| OD-08 | **Intermediate-data confidentiality:** acceptable visibility of prompts, customer inputs and intermediate stage data to participating nodes; whether confidential-compute technology is feasible and required. | Data-flow and minimization analysis, explicit user disclosure, threat assessment for each stage, feasible alternatives and measured limitations; no claim that transport encryption alone protects plaintext from the compute node. | `WP-SECURITY-001`, `WP-SECURITY-005–006`, `WP-MODEL-001`, and integrated readiness `WP-MAINNET-READINESS-001`. |
| OD-09 | **Prompt-injection and execution isolation:** exact boundary between trusted instructions and customer-provided values, sandbox capability, allowed runtime permissions and abuse handling. | Prompt/input isolation rules, threat cases, sandbox capability matrix, resource limits, malicious-input and peer-workload tests. | `WP-SECURITY-005` and its children `WP-SECURITY-015–016`; task authoring `WP-AI-TASK-001` family. |
| OD-10 | **Wallet custody and role-key custody:** whether wallet custody is Self-Custody or Managed; how wallet, owner, treasury, validator and task-verifier keys are generated, protected, backed up, recovered, rotated and revoked. | Explicit custody decision, user-responsibility comparison, threat model, protected key lifecycle, role separation, recovery/compromise response and owner approval where required. | `WP-WALLET-002` (custody decision and key threat model), `WP-WALLET-003–007`, granular `WP-WALLET-008–019`, plus `WP-IDENTITY-003` and `WP-SECURITY-003`. |
| OD-11 | **Blockchain consensus and finality:** consensus mechanism, peer protocol, block finality/reorganization behavior, validator admission and protocol-upgrade authority. | Consensus threat model, option comparison, safety/liveness and failure analysis, finality definition, interoperability/upgrade evidence and explicit owner decision. | `WP-CHAIN-001`; especially `WP-CHAIN-002` and its consensus decision children `WP-CHAIN-008–009`; related protocol tasks `WP-CHAIN-003–007`. |
| OD-12 | **Native coin and protocol economics:** supply/issuance, block rewards, transaction fees, treasury, validator/task-verifier incentives, minimum stakes and penalties. | Deterministic accounting model, conservation/reconciliation vectors, role-separated reward sources, economic attack analysis and explicit owner-approved parameters. | `WP-CHAIN-001`, `WP-REWARD-001`, `WP-PROTOCOL-REWARDS-001`, `WP-VALIDATOR-001`, `WP-VERIFY-NODES-001`; mainnet readiness `WP-MAINNET-READINESS-001`. |
| OD-13 | **Service price, currency conversion and external payment:** authoritative FX source/quote expiry, accepted external methods, proof/reconciliation, pricing snapshot and payment/refund semantics. | Versioned accepted-terms snapshot, FX provenance/expiry, payment evidence and reviewer authority, transaction finality/reconciliation and negative-path tests. | `WP-MARKET-001`, `WP-ORDER-001` and children `WP-ORDER-002–009); granular external-payment and FX work packages `WP-ORDER-012–017`. |
| OD-14 | **Customer feedback and Reputation:** exact Popularity Percentage calculation, No Feedback deadline/treatment, release/lock policy, and conditions that create a Dispute. | Three-outcome state model, review-window decision, deterministic calculation, dispute separation, customer/provider evidence and owner-approved rules for unresolved outcomes. | `WP-FEEDBACK-001–004`, `WP-REPUTATION-001` family, `WP-ORDER-008` and `WP-SETTLEMENT-RECORD-001`. |
| OD-15 | **Cancellation, dispute, refund and Frozen resolution:** rejection/cancellation eligibility, who adjudicates, how escrow/reputation are held or released, appeal/re-review window and who may unfreeze a record. | State-transition guards, authority matrix, evidence classification, refund/reversal conservation, no-double-payment tests and recorded owner approval for policy choices. | `WP-ORDER-001` children `WP-ORDER-006–009`; `WP-FEEDBACK-001`; `WP-SETTLEMENT-RECORD-001`; `WP-SETTLEMENT-FINAL-001`. |
| OD-16 | **Task Verification committee selection and independence:** verifiable randomness, eligibility, ownership/conflict detection, Sybil resistance, unavailable-member replacement and re-review limits. | Selection protocol comparison, disjoint-set proof, common-ownership/conflict evidence, full 100-member capacity test and safe Pending Verification behavior when capacity is insufficient. | `WP-VERIFY-NODES-001` and children `WP-VERIFY-NODES-002–007`; `WP-IDENTITY-006`; `WP-SECURITY-002`; chain randomness/finality dependency in `WP-CHAIN-001`. |
| OD-17 | **Settlement record canonicalization and signatures:** field ownership/mutability, deterministic serialization, version/hash, signature format, signer role and key-history verification. | Field-level schema/classification, canonical encoding vectors, mutation invalidation, signed-object envelope, algorithm/library decision and historical key verification. | `WP-SETTLEMENT-RECORD-001` and children `WP-SETTLEMENT-RECORD-002–006`; granular `WP-SETTLEMENT-RECORD-007–016); role keys in `WP-IDENTITY-003`. |
| OD-18 | **Final payout formula and exactly-once execution:** exact fee/reward percentages, allocation/rounding, escrow order, idempotency key scope and unknown-result reconciliation. | Eligibility predicate, deterministic golden vectors, conservation tests, payout journal, duplicate/retry fault-injection and partial-failure recovery. | `WP-SETTLEMENT-FINAL-001` and children `WP-SETTLEMENT-FINAL-002–006`; granular `WP-SETTLEMENT-FINAL-007–016`; accounting in `WP-REWARD-001`. |
| OD-19 | **Private storage and data lifecycle:** object-storage provider/location, encryption/key owner, malware-scanning engine, retention/deletion, backup and revocation behavior. | Data classification, provider/security comparison, field-level private/off-chain matrix, encryption/key ownership, per-request server-side authorization, deletion/restore and negative access tests. | `WP-DELIVERY-001` children `WP-DELIVERY-002–007`; granular `WP-DELIVERY-014–020`; `WP-SECURITY-007`. |
| OD-20 | **Legal/economic/security launch readiness and residual-risk acceptance:** which jurisdictions/rules apply, what evidence is mandatory, who accepts residual risk and what conditions stop/roll back release. | Jurisdictional legal review, security and performance evidence, economic attack analysis, recovery exercises, risk register, explicit approval and testable go/no-go/rollback criteria. | `WP-MAINNET-READINESS-001` and children `WP-MAINNET-READINESS-002–007`; cross-cutting `WP-SECURITY-001`, `WP-ARCH-006`, `WP-REWARD-001`. |

## 4. Windows technology and product-build gate — current observed state

The exact manifest at this snapshot is:

- `status = pending_decision`
- `decision_task_id = WP-ARCH-020`
- `approval.approved = false`
- `technology = null`
- `product_target = null`
- `product_source_roots = []`
- Restore/Build/Test/Publish/Smoke Test commands are null
- executable and installer paths are null.

The graph records `WP-ARCH-020 = not_started` and `WP-APP-020 = not_started`. The latter depends on `WP-APP-001`, `WP-ARCH-020` and `WP-INIT-003`.

Consequences:

1. No Windows UI framework, language or runtime is approved by this register.
2. Do not configure executable build commands or invent product source roots.
3. Do not begin `WP-APP-020` before the required owner-approved `WP-ARCH-020` decision and the approved manifest state.
4. Once the owner-approved technology and target are recorded, `WP-APP-020` may create the first real target, source roots, executable entry point and test/smoke path as its explicit scope permits.
5. The repository Quality workflow validates planning/manifest integrity; it is not evidence of a Windows product build or runtime.

## 5. Risk and residual-uncertainty register

Likelihood and numeric severity are not scored in this architecture task because the source and inspected repository do not provide deployment telemetry, validated adversary assumptions or empirical failure rates. This is not a low-risk classification. The following entries state plausible impact and the evidence/owner needed to close the risk.

| Risk | Potential consequence | Required evidence / owner task |
|---|---|---|
| Participating compute nodes may observe plaintext intermediate data | Exposure of customer prompts or sensitive input even when transport is encrypted | Data-minimization/disclosure and confidential-compute feasibility in `WP-SECURITY-006` and feature-specific tasks |
| Sybil identities, common ownership or colluding verification nodes | False acceptance/rejection of a Settlement Record; loss of committee independence | Verifiable identity and ownership/conflict proof in `WP-IDENTITY-006`, `WP-VERIFY-NODES-001`, `WP-SECURITY-002` |
| Model or software artifact substitution | Execution of malicious/incorrect artifacts or use beyond licence permission | Provenance, exact version, integrity and secure-update tests in `WP-MODEL-001` and `WP-SECURITY-004` |
| Owner device is lost or compromised | Loss or unauthorized alteration of network-management state | Encrypted backup, recovery authority and restoration drill in `WP-NET-CREATE-006` and `WP-SECURITY-008` |
| Unsafe or over-privileged peer workload | Local machine compromise, resource exhaustion or cross-task access | Sandbox/resource isolation and malicious workload tests in `WP-SECURITY-005` |
| Pipeline node outage, latency or stale checkpoint | Partial inference, duplicate work, invalid stage output or degraded performance | Measured health, backup coverage, checkpoint/failover and fault injection in `WP-NET-OPS-001` |
| Private storage or authorization defect | Cross-customer disclosure, unauthorized download or malicious file processing | Per-order/customer server authorization, file scan, integrity, deletion and negative tests in `WP-DELIVERY-001` and `WP-SECURITY-007` |
| Wallet/role key compromise | Unauthorized transfer, validator misuse or privilege escalation | Custody/role-key lifecycle/recovery decisions in `WP-WALLET-002`, `WP-IDENTITY-003`, `WP-SECURITY-003` |
| Unclear payment finality, idempotency or refund recovery | Duplicate payout, funds stuck in an unknown state or inconsistent settlement | Finality, exactly-once and fault-injection evidence in `WP-ORDER-001`, `WP-CHAIN-001`, `WP-SETTLEMENT-FINAL-001` |
| Insufficient independent committee capacity | Verification cannot complete safely or a reduced committee is misrepresented as valid | Keep order Pending Verification until full eligible committees exist; address in `WP-VERIFY-NODES-001` |
| Unresolved No Feedback, Dispute or Frozen policy | Reputation or funds released/held incorrectly; unfair or inconsistent outcomes | Owner-approved state and authority rules in `WP-FEEDBACK-001`, `WP-ORDER-001`, `WP-SETTLEMENT-RECORD-001`, `WP-SETTLEMENT-FINAL-001` |
| Unapproved consensus/tokenomics or legal requirements | Unsafe launch, protocol instability, mispriced rewards or regulatory exposure | Chain/economic/legal evidence and owner go/no-go in `WP-CHAIN-001`, `WP-REWARD-001`, `WP-MAINNET-READINESS-001` |

A risk is not closed because it appears in this register. It is closed only when its assigned task supplies the required evidence, the acceptance authority reviews it and any necessary owner decision is recorded.

## 6. Architecture work-package hierarchy and handoff

The Catalog decomposes the next architecture baseline into these bounded packages. Their graph status at this snapshot is `not_started`; none is silently marked complete by the present parent mapping output.

| Architecture package | Scope and principal child outputs | Task status at snapshot |
|---|---|---|
| `WP-ARCH-002` — System context, actors and operating modes | `WP-ARCH-007` actor/principal catalogue; `WP-ARCH-008` operating-mode capability matrix | `not_started` |
| `WP-ARCH-003` — Subsystem and responsibility decomposition | `WP-ARCH-009` subsystem boundary catalogue; `WP-ARCH-010` responsibility/shared-service matrix | `not_started` |
| `WP-ARCH-004` — End-to-end data and control-flow models | `WP-ARCH-011` local inference/Defined Task; `WP-ARCH-012` compute network/recovery; `WP-ARCH-013` marketplace/order/payment; `WP-ARCH-014` delivery/feedback/two-stage settlement | `not_started` |
| `WP-ARCH-005` — Cross-domain interface and event contracts | `WP-ARCH-015` request/response/error conventions; `WP-ARCH-016` event envelope/compatibility; `WP-ARCH-017` idempotency/correlation | `not_started` |
| `WP-ARCH-006` — Quality attributes, failure model and decision records | `WP-ARCH-018` measurable quality register; `WP-ARCH-019` failure catalogue/ADR docket; `WP-ARCH-020` Windows technology/product-build decision | `not_started` |

The detailed execution breakdown states that each leaf's parent ID is a grouping/roll-up relation, not an extra prerequisite for its own decomposed children. The dependency graph remains authoritative for actual executable prerequisites. Do not infer a new edge from a grouping label.

The main feature-domain handoff is:

| Domain family | Required next baseline | Relevant prerequisite/ownership note |
|---|---|---|
| Model catalogue/provenance/licence | `WP-MODEL-001` and children `WP-MODEL-002–006` | `WP-INIT-002` and `WP-ARCH-001` are graph prerequisites |
| Create network | `WP-NET-CREATE-001` and children `WP-NET-CREATE-002–006` | Also requires model and identity baselines |
| Join network | `WP-NET-JOIN-001` and children `WP-NET-JOIN-002–005` | Requires network creation and identity |
| Network reliability/coverage | `WP-NET-OPS-001` and children `WP-NET-OPS-002–007` | Requires create and join baselines |
| Marketplace and orders | `WP-MARKET-001`, `WP-ORDER-001` and their catalogued children | Order baseline also waits for market, AI Task and chain prerequisites in the graph |
| Private delivery | `WP-DELIVERY-001` and children `WP-DELIVERY-002–007` | Requires order baseline |
| Customer feedback/Reputation | `WP-FEEDBACK-001` and `WP-REPUTATION-001` families | Exact order/delivery/reputation dependencies remain graph-governed |
| Identity and roles | `WP-IDENTITY-001` and children `WP-IDENTITY-002–006` | Precedes chain, node and validator roles |
| Blockchain/native coin | `WP-CHAIN-001` and children `WP-CHAIN-002–007` | Consensus/finality and economics remain owner-gated |
| Wallet | `WP-WALLET-001` and children `WP-WALLET-002–007` | Depends on application foundation and chain baseline |
| Blockchain validators | `WP-VALIDATOR-001` and children `WP-VALIDATOR-002–005` | Requires chain and identity |
| AI Task Verification | `WP-VERIFY-NODES-001` and children `WP-VERIFY-NODES-002–007` | Requires chain and identity; committee role stays distinct |
| Settlement record | `WP-SETTLEMENT-RECORD-001` and children `WP-SETTLEMENT-RECORD-002–006` | Requires order, delivery, feedback, reputation and chain prerequisites |
| Final settlement/rewards | `WP-SETTLEMENT-FINAL-001`, `WP-REWARD-001` and their children | Requires second-stage verification, settlement record, chain and reward inputs |
| Cross-cutting security | `WP-SECURITY-001` and children `WP-SECURITY-002–008` | Includes threat, keys, provenance, isolation, node privacy, storage and incident response |
| Integrated launch readiness | `WP-MAINNET-READINESS-001` and children `WP-MAINNET-READINESS-002–007` | Final integrated security/economic/legal gate; not replaced by architecture documentation |

## 7. Source-to-task traceability

| Product source scope | Baseline task owner(s) | Detailed descendants / related architecture output |
|---|---|---|
| §§1–2 — purpose, Windows-first platform and operating modes | `WP-ARCH-001`, `WP-MODEL-001`, `WP-SECURITY-001` | `WP-ARCH-002–006`; model/security children; OUT-001/OUT-002 |
| §§3, 16 — UI structure and wallet experience | `WP-APP-001`, `WP-WALLET-001` | App shell/pages and wallet children; OUT-003/OUT-005 |
| §§4–5 — model catalogue, licence, local inference and hardware compatibility | `WP-MODEL-001`, `WP-AI-LOCAL-001` | model catalogue/provenance and local inference children; OUT-003/OUT-004/OUT-006 |
| §6 — service/task authoring and prompt variables | `WP-AI-TASK-001`, `WP-SECURITY-001` | task-authoring children; `WP-SECURITY-005`; OUT-006/OUT-007 |
| §§8–11 — rewards and compute-network create/join/operation | `WP-REWARD-001`, `WP-NET-CREATE-001`, `WP-NET-JOIN-001`, `WP-NET-OPS-001`, `WP-IDENTITY-001` | respective catalogued network, identity and reward descendants; OUT-003/OUT-004/OUT-006/OUT-007 |
| §§12–13 — Explore, order, payment, delivery and customer feedback | `WP-MARKET-001`, `WP-ORDER-001`, `WP-DELIVERY-001`, `WP-FEEDBACK-001` | order, payment, delivery, feedback and dispute children; OUT-004/OUT-005/OUT-006/OUT-007 |
| §§14, 17–19 — network separation, node roles, validators and task verification | `WP-ARCH-001`, `WP-IDENTITY-001`, `WP-CHAIN-001`, `WP-VALIDATOR-001`, `WP-VERIFY-NODES-001` | role/identity, chain, validator and committee descendants; OUT-001/OUT-002/OUT-003/OUT-007 |
| §§15–16 — native coin, blockchain, governance and wallet | `WP-CHAIN-001`, `WP-REWARD-001`, `WP-WALLET-001` | consensus, accounting, wallet custody/key and transaction descendants; OUT-003/OUT-004/OUT-007 |
| §§20–22 — payments, private delivery, feedback and Reputation | `WP-ORDER-001`, `WP-DELIVERY-001`, `WP-FEEDBACK-001`, `WP-REPUTATION-001` | idempotency, private object storage, authorization, No Feedback and dispute children; OUT-004/OUT-006/OUT-007 |
| §§23–26 — settlement record, verification stages and final settlement | `WP-SETTLEMENT-RECORD-001`, `WP-VERIFY-NODES-001`, `WP-SETTLEMENT-FINAL-001` | record schema/version/signature/lifecycle, disjoint committees and payout/reconciliation descendants; OUT-004/OUT-005/OUT-006/OUT-007 |
| §§27–28 — roles, security, privacy, wallet and system threats | `WP-IDENTITY-001`, `WP-SECURITY-001`, `WP-CHAIN-001`, `WP-WALLET-001`, `WP-VERIFY-NODES-001` | role keys, sandbox, node communication, intermediate data, storage and incident response; OUT-003/OUT-007 |
| §§29–31 — performance constraints, failure risks and open decisions | `WP-ARCH-006`, `WP-NET-OPS-001`, `WP-SECURITY-001`, `WP-MAINNET-READINESS-001` | `WP-ARCH-018–020`, network operations, security and readiness descendants; OUT-002/OUT-007/OUT-008 |
| §32 — final product vision and settlement integration | `WP-ARCH-001`, `WP-SETTLEMENT-RECORD-001`, `WP-SETTLEMENT-FINAL-001` | integration/settlement child tasks; OUT-001 through OUT-008 |

The table is a source-to-task index, not a replacement for graph edges. The dependency graph and each Catalog leaf's explicit prerequisites govern executable order. A conceptual relationship or source mapping must not be turned into a new dependency edge without change review.

## 8. WP-ARCH-001 output register and evidence index

All eight deliverables required by the WP-ARCH-001 Task Status are expected at the following canonical paths:

| Output | Canonical evidence path | Purpose |
|---|---|---|
| OUT-001 | `Production/Development/base-documents/project-mapping-engineer/task-reports-system-context-and-stakeholders.md` | Product context, stakeholders, operating context and high-level boundaries |
| OUT-002 | `Production/Development/base-documents/project-mapping-engineer/task-reports-system-architecture-and-deployment.md` | System architecture and deployment contexts |
| OUT-003 | `Production/Development/base-documents/project-mapping-engineer/task-reports-components-and-ownership.md` | Components, actors and logical ownership |
| OUT-004 | `Production/Development/base-documents/project-mapping-engineer/task-reports-domain-model-data-and-persistence.md` | Domain/data model, data ownership and persistence |
| OUT-005 | `Production/Development/base-documents/project-mapping-engineer/task-reports-interfaces-contracts-and-dependencies.md` | Interface, dependency, producer/consumer and contract map |
| OUT-006 | `Production/Development/base-documents/project-mapping-engineer/task-reports-workflows-and-state-machines.md` | Workflow, state and failure/recovery map |
| OUT-007 | `Production/Development/base-documents/project-mapping-engineer/task-reports-security-trust-boundaries-and-privacy.md` | Security/privacy and trust-boundary map |
| OUT-008 | `Production/Development/base-documents/project-mapping-engineer/task-reports-decisions-risks-and-open-questions.md` | This consolidated decision/risk/task traceability register |

Each output remains a conceptual/domain-baseline artifact, not proof of implementation. The Task Status record is the canonical execution/evidence index; this document does not create a second source of execution truth.

## 9. Snapshot task/graph state and interpretation

At the referenced graph snapshot:

- Total tasks: **455**
- `done`: **3**
- `in_progress`: **1** (`WP-ARCH-001`)
- `not_started`: **451**
- `blocked`: **0**
- `deferred_final`: **0**
- Dependency edges: **1,126**
- Execution waves: **19**
- The graph has exactly the three permitted Node fields: `id`, `depends_on`, `status`.

The following decision-linked baselines were `not_started` at this snapshot: `WP-ARCH-002–006`, `WP-ARCH-007–020`, `WP-APP-020`, and the listed model, network, identity, security, payment, delivery, chain, wallet, validator, task-verification, settlement, reward and mainnet-readiness baseline tasks. `WP-ARCH-001` was the only `in_progress` task.

The three completed initialization tasks are not made incomplete by this map. The graph snapshot is not a product feature-completion measure: architecture documents do not prove local inference, distributed execution, blockchain operation, a Windows executable or a live marketplace.

## 10. Decision and change-control handoff

For each open decision, downstream owners must keep the following in the canonical Task Status/decision evidence:

- the exact question, source clause and affected workflow;
- baseline status and evidence;
- options, constraints, trade-offs and rejected alternatives;
- specialist recommendation, separated from owner approval;
- approval identity/date/record where required;
- affected producer/consumer contracts and graph tasks;
- revalidation, migration, test and rollout consequences;
- residual risks and explicit acceptance/mitigation owner.

A changed requirement, API, schema, protocol, data model or architecture decision must use the existing Change Register and Affected Task Reconciliation process. Re-review only genuinely affected tasks and preserve append-only history. Do not edit the read-only product source as a side effect of this mapping task.

No new Task ID, dependency edge, technology choice, protocol, financial ratio, legal interpretation or owner approval is created by this register.

## 11. Acceptance boundary

This register completes the **mapping** of the unresolved decisions and risks to source clauses and existing task ownership. It does not resolve those decisions, approve the Windows stack, certify controls, claim an application exists or authorize mainnet release.

**OUT-008 evidence:** this register; the read-only product source and Catalog blobs named above; the current dependency-graph snapshot; the current Windows build manifest; and the seven previously verified WP-ARCH-001 architecture partitions.

**Owner decisions still open:** all OD entries marked open, especially OD-01 / WP-ARCH-020 (Windows technology and product target). They must be resolved only by their assigned tasks and approval authorities.

**Implementation and launch boundary:** a completed WP-ARCH-001 baseline is not a completed product. The Windows application, local model runtime, distributed network, wallet, blockchain, delivery, settlement and feature security controls still require their own graph tasks, real code, tests, Windows Build/Runtime evidence, and integrated readiness approval.


## Final activation reconciliation — MAP-WP-ARCH-001-001 — 2026-12-07

The status statements above retain their original dated context. The consolidated Project Mapping activation now closes the earlier pending-partition references: all twelve canonical partitions are present with substantive, evidence-backed content; OUT-001 through OUT-008 remain verified; ACC-001 through ACC-007 are accepted in the final Task Status record. The root append-only index contains the MAP-WP-ARCH-001-001 record and the Senior Engineer coordinator hand-back is recorded in the Senior Engineer Work Log. The original Project Mapping activation was resumed and completed with `normal_activation_count = 1`; no additional specialist activation was created.

This acceptance is limited to the WP-ARCH-001 architecture-baseline and traceability scope. It does not approve any open product/technology decisions or claim a Windows application, executable, local model runtime, distributed network, blockchain service, wallet or production deployment exists. The Windows build manifest remains pending owner decision, and all downstream implementation/build/runtime tasks retain their own acceptance obligations.


## WP-APP-001 — UI decision and open-question traceability — MAP-WP-APP-001-001 — 2026-12-07

**Inspected task revision:** 4cb75588f1a04056d781038629010a679a07ae97. The WP-APP-001 design baseline records the following as open or delegated; none is approved by this mapping pass.

| Question / boundary | Current status | Owning task / authority | Required evidence before closure |
|---|---|---|---|
| Windows UI framework, runtime, toolchain, product target and source roots | Open — owner decision; manifest remains pending_decision and approval.approved=false | WP-ARCH-020 plus explicit owner approval; only then WP-APP-020 may bootstrap the product target | Approved decision record, configured manifest, real source target and Windows build/test/publish/smoke commands |
| Stable destination/route IDs, authorization gates, breadcrumbs and navigation history | Detailed specification pending; no route-ID syntax approved here | WP-APP-003 and its children | Canonical destination registry, access/route contract, transition/history behavior and tests |
| Dashboard producers, units where unspecified, query contracts, refresh cadence and stale thresholds | Open / unassigned values must not be fabricated | WP-APP-005; data dictionary and producer mapping WP-APP-014; actions/errors WP-APP-015 | Authoritative producer for each field, query/authorization/freshness contract, unknown/error/zero semantics and tests |
| Settings fields, types, defaults and local-vs-account-synced persistence | Open; WP-APP-001 specifies only the seven source-defined categories | WP-APP-006; preference schema/ownership WP-APP-016; edit/save/reset behavior WP-APP-017 | Typed preference catalog, data classification, persistence owner, validation, success/failure and recovery tests |
| Exact minimum window size, control-level keyboard/focus, contrast and high-DPI behavior | Minimum dimensions remain an open implementation decision; approved breakpoints/scaling are preserved | WP-APP-007; detailed focus/keyboard and contrast/high-DPI WP-APP-018/019 | Measurable viewport, keyboard/focus, contrast, scaling and screen-reader acceptance with Windows runtime evidence |
| Wallet, secrets, privacy, role/authorization and high-consequence interactions in the shell | No new secret, custody, privacy, authorization or retry policy is approved by the UI baseline | Existing wallet/identity/security tasks and approved source policies | Domain-owned interaction contracts, security review and negative/authorization tests |

### Mapping decision boundary

The design specification may identify where a source-defined status, balance or action belongs in the UI, but it does not choose the API, source of truth, permission rule, retention policy, custody method, error/retry semantics or runtime mechanism. Unknown data must remain distinguishable from a numeric zero, and status unknown/stale/unavailable must not be displayed as healthy.

The current quality workflow's successful manifest-schema and Graph Guard steps do not approve the Windows technology or prove that an executable exists. No decision entry above changes owner approval, creates a Change ID, or changes any graph edge/status. Resolve each item only through its listed task and approval authority.

---

## WP-MODEL-001 — Model catalogue decisions, risks and open questions — MAP-WP-MODEL-001-001 — 2026-12-08

**Inspected revision:** main `1afe27ea76e6bf4754e7a502d1b11a9d7dc9891e`; source blob `5253d29bd2f70043719777d6335200b498c81ffb`; Task Catalog and model execution breakdown. The entries below extend the existing OD-01..OD-20 register; they are mapping references, not approvals or new Change IDs.

### 1. Model-domain open-decision docket

| Decision ID | Open question / evidence needed | Owner / downstream work | Status and guardrail |
|---|---|---|---|
| OD-21 | Initial model families, exact model versions and supported modalities for the first release | Product owner/architecture and WP-MODEL-002/-006 after the required approval | Open; do not invent a model list or claim a supported modality |
| OD-22 | Approved model publishers/repository origins, allowlist process, redirect policy and immutable revision selection | WP-MODEL-003; WP-MODEL-009/-010; security owner approval where required | Open; discovery/source hosting is not approval; mutable `latest` is not a verified revision |
| OD-23 | Digest/signature algorithms, signer trust roots, key distribution, rotation, revocation and authenticity attestation | WP-MODEL-004; WP-MODEL-011/-012; relevant Security/cryptographic decision and owner approval | Open; never treat a locally computed or same-channel digest as publisher authenticity |
| OD-24 | Exact-version legal/licence clearance and conditions for local, commercial, redistribution, node transfer, caching and user download | WP-MODEL-005; WP-MODEL-013/-014; competent reviewer/authorized owner | Open; no exact model, licence, legal conclusion or family-wide permission is approved |
| OD-25 | Windows product technology, target, source roots and inference runtime | WP-ARCH-020 and explicit owner approval; current `windows-product-build.json` | Open; manifest remains `pending_decision`, `approval.approved=false`, technology/target/roots/commands unset |
| OD-26 | Smallest executable Pipeline Parallelism stage for each model, stage compatibility/serialization, maximum node count and multi-network membership | WP-MODEL-006; WP-NET-CREATE-001 and related network architecture tasks; owner decision for source §31.1 items | Open; do not substitute Tensor Parallelism or infer a universal layer/block partition |
| OD-27 | Benchmark-validated hardware compatibility margin, supported CPU/GPU/memory profiles and workload performance limits | WP-MODEL-006; WP-MODEL-015/-016; benchmark evidence and architecture acceptance | Open; source 20% headroom is provisional, not validated performance or universal compatibility |

### 2. Observed repository state and implementation gaps

At inspected main revision `1afe27ea76e6bf4754e7a502d1b11a9d7dc9891e`, the tracked tree contains the model-domain planning records and repository validation tooling, but no model catalogue service, acquisition adapter, artifact verifier, model runtime or product model-source implementation path was found. The Windows Product Build manifest is still pending owner decision, with no configured product target/source roots or build/test/publish/smoke commands. No model was selected/downloaded and no runtime was executed.

The parent task's outputs are specification/evidence records. They do not prove a running product capability. Downstream implementation tasks must supply real source code, executable tests and runtime evidence before any corresponding component changes to an implemented state.

### 3. Risk and evidence boundary

Key unresolved risks remain: compromised or misleading publisher/source; mutable revision or cross-origin redirect; untrusted digest/signing key; incomplete/mixed model artifacts; unsafe parser/runtime input; licence mismatch across use contexts; unauthorized node transfer/cache; exposure of intermediate pipeline data; unvalidated hardware assumptions. The Safety report documents threat paths and required controls but does not establish that controls are deployed or effective.

The model-domain map does not accept a residual risk, approve an external origin, select cryptography, define storage/retention, approve a runtime or authorize distributed weight use. Each decision requires evidence and the designated approval path.


## WP-AI-LOCAL-001 — Local execution decisions, risks and open questions — MAP-WP-AI-LOCAL-001-001 — 2026-12-08

**Map baseline:** main eb029196804d250ceace247317ae2cd099032a47. This is a task-scoped evidence docket; it does not approve any technology, licensing interpretation, security primitive, economic assumption or runtime policy.

### 1. Decision and open-question register

| Stable decision ID | Decision / open question | Current evidence and status | Owner / required closure evidence |
|---|---|---|---|
| MAP-WP-AI-LOCAL-001-DEC-001 | Which Windows UI technology, product target and compatible local inference runtime/provider are approved? | Windows Manifest status is pending_decision; approval.approved=false; technology/product_target null; source roots and Build/Publish/Smoke Test commands empty. No technology is selected by OUT-001 or FE-001. | WP-ARCH-020 and explicit owner approval; update approved Manifest only after decision |
| MAP-WP-AI-LOCAL-001-DEC-002 | Which exact model revisions, formats/quantizations and publisher sources are supported for local inference? | WP-MODEL-001 baseline establishes exact-version/provenance/licence gates, but no concrete model revision, artifact manifest or allowlisted source was selected by this Task. | WP-MODEL-001 descendants and local runtime compatibility children; exact revision/source evidence and owner-approved support matrix |
| MAP-WP-AI-LOCAL-001-DEC-003 | Which digest/signature method, signer trust roots, revocation and key lifecycle establish authenticity? | OUT-001/OUT-002 require integrity and authenticity to remain separate; no algorithm, key custody, trust root or signing policy was approved. | Security/cryptographic decision owner; evidence and explicit approval before implementation |
| MAP-WP-AI-LOCAL-001-DEC-004 | How should the initial 20% hardware reserve be calibrated? | Source defines a provisional 20% rule; FE-001 provides deterministic boundaries, but no representative hardware benchmark exists. | WP-AI-LOCAL-009 threshold policy and WP-AI-LOCAL-010 benchmark protocol/results; do not promote provisional margin to guarantee |
| MAP-WP-AI-LOCAL-001-DEC-005 | Which Windows probes, driver/runtime support matrix and snapshot freshness/invalidation rules are adopted? | Required dimensions are known; no host was probed and no Windows API/vendor adapter/support matrix was selected. | WP-AI-LOCAL-007/008 and WP-ARCH-020 where platform-specific approval is required |
| MAP-WP-AI-LOCAL-001-DEC-006 | What are the verified-cache location, quotas, eviction, retention and model pinning/storage policy? | OUT-001 requires staged verification, atomic activation and protection of in-use revisions; exact path, quota and retention are not approved. | WP-AI-LOCAL-011/012/013 and privacy/storage owner decisions |
| MAP-WP-AI-LOCAL-001-DEC-007 | What runtime isolation, permissions, network egress, memory limits and crash-containment technology is used? | OUT-002 records the risk and required treatment; no runtime or isolation technology is selected or implemented. | WP-AI-LOCAL-014/015/016 and Security Engineer/owner approval |
| MAP-WP-AI-LOCAL-001-DEC-008 | What session persistence, encryption-at-rest, retention/deletion, backup/sync and telemetry policy applies? | OUT-001/OUT-002 require local-data confidentiality and safe diagnostics; no database, retention duration, telemetry destination or encryption technology is approved. | WP-AI-LOCAL-017/018 plus privacy/security owner decisions |
| MAP-WP-AI-LOCAL-001-DEC-009 | What performance SLOs, supported hardware matrix and operational support/cost budget are acceptable? | No service level, device inventory, benchmark or vendor price/capacity data was observed; FE-001 intentionally does not invent time/cost estimates. | Owner-approved target/SLO, representative benchmark and feasibility/cost evidence |

### 2. Risk register and residual uncertainty

| Risk ID | Residual risk / uncertainty | Impacted map elements and child owners | Current disposition |
|---|---|---|---|
| MAP-WP-AI-LOCAL-001-RISK-001 | No approved runtime/Windows target can make the current design non-executable or require a contract adjustment after WP-ARCH-020 | COMP-004; IF-005/006; WP-AI-LOCAL-014/015/016 | Open; no technology selection permitted by this Task |
| MAP-WP-AI-LOCAL-001-RISK-002 | Source or revision substitution, incomplete artifacts, or untrusted authenticity evidence could allow unsafe activation | COMP-003; DOM-005/006; IF-003/004; TB-001/002; WP-AI-LOCAL-011/012 | Design controls specified; no implementation/effectiveness evidence |
| MAP-WP-AI-LOCAL-001-RISK-003 | Missing/stale host telemetry or uncalibrated 20% margin could produce false compatibility or poor performance | COMP-001/002; DOM-001/002/004; WP-AI-LOCAL-007/008/009/010 | Provisional margin explicit; hardware and benchmark evidence pending |
| MAP-WP-AI-LOCAL-001-RISK-004 | Runtime parser/dependency, cache race, resource exhaustion or crash may corrupt state or expose private data | COMP-003/004/005; TB-002/003/005/008; WP-AI-LOCAL-012/013/014/015/016 | Threats and safe outcomes specified; isolation and runtime not implemented |
| MAP-WP-AI-LOCAL-001-RISK-005 | Prompt/session/output leakage through logs, telemetry or silent remote fallback | COMP-005; IF-006/007; TB-005/006/007; WP-AI-LOCAL-016/017/018 | Local boundary and redaction requirements specified; no runtime/egress/log test |
| MAP-WP-AI-LOCAL-001-RISK-006 | Local-use licence/provenance may be incorrectly generalized to commercial, redistribution, node-transfer or cache contexts | WP-MODEL-001; COMP-003; IF-003/004; WP-AI-LOCAL-011/012 | Exact-version and context separation retained; no model-specific legal clearance |
| MAP-WP-AI-LOCAL-001-RISK-007 | Persistence, cache, storage and recovery assumptions may conflict with future approved retention/backup/privacy policy | DOM-005/006/008; OPS-002/005; WP-AI-LOCAL-013/017/018 | Unknowns explicitly preserved; owner/child decisions pending |

OUT-002 reports qualitative likelihood/impact by LOC-R01..LOC-R14; the risk labels above are a map-level grouping of those scenarios and do not replace the Safety Engineer's risk assessment. No risk is closed by this map. High-impact risks cannot be treated as accepted without the required owner disposition.

### 3. Rejected assumptions and constraints preserved

- Downloadable, open-weight or locally executable does not imply commercial, redistribution, node-transfer, node-cache or user-download permission.
- A digest match alone does not establish publisher authenticity.
- A detected device or total memory figure does not prove current available capacity or model/runtime compatibility.
- The 20% margin is provisional; compatibility does not guarantee response time or sustained throughput.
- A local-runtime error must not silently route prompts/context to distributed compute or blockchain.
- A design document, Task Status declaration or repository CI result does not prove an executable, operational local inference, deployed security control or model legal clearance.
- No decision above authorizes a Windows framework, runtime, crypto primitive, source allowlist, persistence technology or operational SLO.


## WP-AI-TASK-001 — Defined Task decisions and unresolved risks — MAP-WP-AI-TASK-001-001

**Baseline:** `main` 47a2f04503319f0646c34b0350cab2a097d07a0c; source blob `5253d29bd2f70043719777d6335200b498c81ffb`; OUT-001/OUT-002 and WBS inspected. No owner-reserved decision is inferred.

| Decision ID | Open question | Evidence / impact | Owner path | Disposition |
|---|---|---|---|---|
| MAP-DT-DEC-001 | Is zero Input Parameters allowed? | §6.1 defines maximum 100 but no minimum. | Product/domain owner; WP-AI-TASK-003/008. | Open. |
| MAP-DT-DEC-002 | Token boundaries, escaping, whitespace, case, repeats and Unicode rules? | Source uses `/keyword` but not full lexical grammar. | WP-AI-TASK-004/010/011. | Open; no grammar invented. |
| MAP-DT-DEC-003 | How are 32-char limit and uniqueness handled for Unicode normalization/counting? | Counting/normalization profile unspecified. | Product/domain owner; WP-AI-TASK-003/009. | Open. |
| MAP-DT-DEC-004 | Trusted FX source, freshness, fallback and USD→token display? | USD is not a token equivalent absent trusted FX. | Economic/market/payment owner. | Open; no FX selected. |
| MAP-DT-DEC-005 | What proves external payment, reconciliation and dispute outcome? | Yes/No is provider declaration, not receipt/settlement. | Order/payment owner; economic/legal approval. | Open. |
| MAP-DT-DEC-006 | Exact distributed-processing notice and any consent/choice? | §28.2 requires disclosure/minimization; OUT-002 flags consent detail. | Product/privacy/legal owner. | Open; wording/consent unapproved. |
| MAP-DT-DEC-007 | Retention, deletion, backups, logs, telemetry and data residency? | Temporary storage should be minimized; exact lifecycle unresolved. | Privacy/legal and storage/operations owners. | Open. |
| MAP-DT-DEC-008 | Cryptographic profile, key lifecycle, encryption-at-rest and confidential-compute claim? | Source gives concerns, not a cryptographic profile. | Security/architecture owner. | Open; no primitive/custody model chosen. |
| MAP-DT-DEC-009 | Node identity, authorization, attestation, replay protection, isolation and incident response? | OUT-002 and source §§28.1/28.5. | AI-compute/network/security owners. | Open. |
| MAP-DT-DEC-010 | Windows UI/runtime framework, Product Target and Source Root? | Manifest `pending_decision`; WP-ARCH-020 owner approval false. | WP-ARCH-020 and owner approval. | Open; no alternate target bootstrapped. |
| MAP-DT-DEC-011 | Exact draft/publish/pause/retire/historical-access transition guards? | Detailed lifecycle is assigned to WP-AI-TASK-007. | WP-AI-TASK-002/007. | Open downstream contract. |

### Residual risks

- Silent or cross-version reference resolution can alter provider intent; WP-AI-TASK-010/011 must define deterministic grammar and exact-revision validation.
- Customer data gaining instruction privilege requires controls owned by WP-AI-TASK-012.
- Cross-order exposure, excessive logging and retention require WP-AI-TASK-013 and storage/operations owners.
- Participating compute nodes may observe assigned intermediates; disclose/minimize and do not claim stronger confidentiality absent approved and tested controls.
- External-payment and USD metadata must not be misrepresented as settlement/token value.

All decisions remain **open** and are not blockers to accepting this bounded domain baseline; they remain blockers to downstream functionality that depends on a specific answer. No technology, law, crypto, FX provider, retention value, data residency or SLO is approved by this map.

## WP-IDENTITY-001 — Identity decisions, risks and open questions — MAP-WP-IDENTITY-001-001 — 2026-12-09

**Evidence baseline:** main `1c9a173640e60bdd978c71ec5ae359459e146a3f`; OUT-001 §§11–16; source §§9.3, 10, 14–19 and 28.1–28.5. This register records the nine unresolved identity decision groups and the eight qualitative risk scenarios from the Safety baseline. No decision is approved by being mapped here.

### Owner-reserved and downstream decisions

| Decision ID | Open decision | Why it remains open / required authority | Downstream ownership |
|---|---|---|---|
| `MAP-WP-IDENTITY-001-DEC-001` | Account/principal model, identity provider, stable identifier and account recovery authority. | Source distinguishes principals and roles but does not approve provider, account schema or recovery authority. Requires owner decision. | WP-IDENTITY-002 (007/008). |
| `MAP-WP-IDENTITY-001-DEC-002` | Node identity format, issuance authority, ownership-proof source/assurance and owner-to-device binding. | No proof technology, hardware attestation or external registry is approved. | WP-IDENTITY-002 (007/008). |
| `MAP-WP-IDENTITY-001-DEC-003` | Cryptographic algorithms/profile, public-key formats, signing context and key domain-separation mechanism. | This is a security-critical cross-component contract and cannot be selected by implementation convenience. | Owner-approved architecture; WP-IDENTITY-003 (009/010). |
| `MAP-WP-IDENTITY-001-DEC-004` | Key generation, storage/custody, hardware protection, backup, recovery quorum, rotation and compromise authority. | No custody or hardware-protection decision is approved. | WP-IDENTITY-003 (009/010). |
| `MAP-WP-IDENTITY-001-DEC-005` | Validator stake amount, entry/exit thresholds, unbonding and slashing/penalty thresholds. | Source requires validator eligibility/lifecycle but does not authorize numerical economic parameters in this Task. | Validator/reward/consensus work packages. |
| `MAP-WP-IDENTITY-001-DEC-006` | Task-verifier stake/eligibility threshold, selection entropy source, common-owner concentration limit, Sybil-control mechanism and appeal procedure. | Source specifies the independent committee outcome, not the selection algorithm or thresholds. | WP-IDENTITY-006 (015/016) and verification-domain work packages. |
| `MAP-WP-IDENTITY-001-DEC-007` | Conflict-of-interest evidence standard and permissible identity attributes for each consumer. | Domain requires conflict checks and privacy boundaries but not the accepted evidence/legal policy. | WP-IDENTITY-006 (015/016), verification and privacy owners. |
| `MAP-WP-IDENTITY-001-DEC-008` | Privacy legal basis, consent, retention/deletion, data residency and cross-border disclosure. | Jurisdiction- and product-policy choices are not approved by the source sections reviewed. | Explicit owner/legal decision before production identity collection; privacy/security tasks. |
| `MAP-WP-IDENTITY-001-DEC-009` | Identity continuity across ownership transfer, device replacement, network upgrades, role exit and historical evidence validation. | Attribution must be preserved, but exact transfer/continuity authority and procedure are delegated. | WP-IDENTITY-002/005 (007/008 and 013/014). |

All nine decisions remain **open**. No identity provider, proof technology, cryptographic profile, custody model, stake amount, Sybil algorithm, legal basis, consent mechanism, retention period or data-residency decision is selected in this map.

### Risk-register cross-reference

| Safety risk ID | Mapped scenario | Qualitative likelihood / impact from OUT-001 | Open mitigation owner |
|---|---|---|---|
| `ID-R01` | Alias, wallet address, device label or user-controlled ID treated as identity/ownership/authorization proof. | Medium / High | WP-IDENTITY-002/004. |
| `ID-R02` | Cross-role credential or permission reuse on one host. | Medium / Critical | WP-IDENTITY-003/004. |
| `ID-R03` | Common owner/coordinated operator creates apparent nodes and gains disproportionate validator/verifier representation. | High / Critical | WP-IDENTITY-002/006 and validator governance. |
| `ID-R04` | Conflicted/colluding verifier participates in a committee or signs a prohibited review. | Medium / Critical | WP-IDENTITY-006 and verification governance. |
| `ID-R05` | Stale consumer accepts a rotated/suspended/revoked credential. | Medium / High | WP-IDENTITY-005. |
| `ID-R06` | Shared-host compromise crosses role boundaries or exposes multiple role credentials. | Medium / Critical | WP-IDENTITY-003/004/005; platform/security tasks. |
| `ID-R07` | Excess identity/ownership/recovery data is disclosed to peers, committees or logs. | Medium / High | WP-IDENTITY-006 and privacy/operations tasks. |
| `ID-R08` | Recovery, transfer or device replacement hijacks a role or destroys historical attribution. | Medium / High | WP-IDENTITY-002/005/006. |

Likelihood and impact are the qualitative design-level assessments in OUT-001; confidence is limited by the absence of an approved proof/custody/enforcement design. These entries are not observed exploitation, measured frequency, penetration-test findings or accepted residual risks.

### Decision boundary

The nine decisions remain prerequisites for the downstream functionality that depends on a specific answer; they do not prevent this bounded parent domain baseline from recording explicit requirements and safe-failure outcomes. Acceptance of this map does not mean any risk is closed or any legal/security decision is approved.


## WP-NET-CREATE-001 — Distributed compute-network creation and ownership — MAP-WP-NET-CREATE-001-001 — 2026-12-09

**Evidence baseline:** domain baseline §§4–17, especially §§13–17; read-only product source §§9.1–9.4, 14.1–14.3 and 28.1–28.5; earlier Project Mapping workflow, trust/privacy, QA and operations/recovery sections; Task Catalog and compute-network WBS. This is a decision/risk traceability register. It does not approve any open choice, quantify risk, or assert an observed incident.

### Owner-reserved and child-owned decisions

| Decision ID | Decision that remains open | Why it is not selected here | Required closure evidence / decision authority |
|---|---|---|---|
| NET-DEC-001 | Owner identity provider, proof method, device binding, delegation and recovery authority. | Changes a fundamental identity/ownership contract and the boundary between person/principal, host, node and Network. | Explicit owner-approved architecture/identity decision; accepted proof/permission contract; negative impersonation and delegated-authority tests. WP-NET-CREATE-004 and identity owners. |
| NET-DEC-002 | Cryptographic profile, secret/key purpose separation, custody, backup protection, rotation and revocation. | No approved algorithm, hardware protection, provider, key format or custody model is in the accepted parent baseline. | Owner-approved security decision; threat analysis; key lifecycle/custody contract; tested storage, rotation, revocation, compromise and recovery controls. WP-NET-CREATE-004/006 and Safety. |
| NET-DEC-003 | Network ID allocation, persistence/transaction boundary, idempotency and compensation semantics. | The parent requires uniqueness and safe retry but must not choose storage, transaction manager or persistence implementation. | Approved creation/transaction contract; concurrency, duplicate, retry, interruption and partial-failure tests. WP-NET-CREATE-005 / children 013–014. |
| NET-DEC-004 | Model Manifest and Partition Map serialized schema, storage and compatibility representation. | The parent fixes logical revision/stage invariants; detailed representation belongs to the model/partition package and approved architecture. | WP-NET-CREATE-002 contract; schema/version migration rules; exact-revision, malformed-map and compatibility tests. |
| NET-DEC-005 | Hardware profiling methodology, accepted measurement confidence and capacity reserve margin. | No measured benchmark or approved reserve is available; source's 20% headroom is a requirement to evaluate, not an accepted constant. | WP-NET-CREATE-003 benchmark methodology, reproducible measurements, confidence/source metadata and explicit owner acceptance for any reserve value. |
| NET-DEC-006 | Backup location/provider, backup cadence, retention/deletion, encryption and recovery quorum; RPO/RTO and service objectives. | Provider, custody, topology, legal residency and recovery targets are material owner/security/operations decisions. | Owner-approved recovery/retention policy; backup inventory/integrity design; restore authority; successful replacement-device recovery drill. WP-NET-CREATE-006 and operations/security owners. |
| NET-DEC-007 | Compute transport, node admission proof, peer authentication, replay boundary and stage-payload protection. | The parent cannot invent network protocol, endpoint, cryptographic mechanism or admission provider. | Approved interface/transport/security contracts; authenticated admission, replay, confidentiality boundary and failure tests. WP-NET-CREATE-002/004/005 plus architecture/security. |
| NET-DEC-008 | Prompt/intermediate-data disclosure, consent, data retention, residency, deletion and cross-border transfer policy. | These are privacy/legal and owner-governance decisions; no legal basis, jurisdictional policy or retention duration is approved by this Task. | Explicit owner/legal/privacy decision; data inventory and purpose map; disclosure/consent and retention/deletion evidence; jurisdiction review. Privacy/legal owners and downstream compute tasks. |
| NET-DEC-009 | Reward/payout references and any wallet/treasury settlement behavior associated with a Network. | Network creation may reference reward/payout settings but must not merge compute management with blockchain, wallet, treasury or economic governance. | Separate approved economic/blockchain decision and role-specific contracts/tests; no implicit privilege from compute membership. Blockchain/economic work packages. |

### Residual design-risk register

The following IDs refer to the scenarios mapped in the trust/privacy partition. They are open design risks, not confirmed vulnerabilities or measured incidents; no likelihood/impact score is invented.

| Risk ID | Scenario and consequence | Existing requirement / evidence | Main dependency and closure evidence |
|---|---|---|---|
| MAP-WP-NET-CREATE-001-RISK-001 | Owner/device impersonation or invalid delegation mutates Network configuration. | AST-002/003; TB-001; ACC-002/005; QA-T02/T07; Safety SR-01. | NET-DEC-001 and owner authorization contract; adversarial identity/delegation denial tests (WP-NET-CREATE-004). |
| MAP-WP-NET-CREATE-001-RISK-002 | Replay, duplicate or concurrent creation/registration creates conflicting Network or membership records. | AST-001/004; TB-002/003; ACC-001/006; QA-T02/T05; Safety SR-02/SR-07. | NET-DEC-003/007; uniqueness, idempotency, interruption and concurrency proof (WP-NET-CREATE-005). |
| MAP-WP-NET-CREATE-001-RISK-003 | A malicious/compromised compute node observes, retains or exfiltrates the plaintext stage input/intermediate activations it receives. | AST-006; TB-006; ACC-008; QA-T07; Safety SR-03/SR-10. | NET-DEC-008 and approved node/data contracts; disclosure, minimization, access and retention tests in downstream compute/privacy work. |
| MAP-WP-NET-CREATE-001-RISK-004 | Wrong model revision, malformed partition or altered stage output is accepted for assignment/activation. | AST-005; TB-004/005; ACC-003/004; QA-T03/T04; Safety SR-04/SR-12. | NET-DEC-004/005; revision pinning, stage-map validation, capability provenance and later integrity/verification tests (WP-NET-CREATE-002/003 and downstream execution). |
| MAP-WP-NET-CREATE-001-RISK-005 | Management secret or recovery credential is exposed or reused for an unrelated role. | AST-007/009; TB-007/008; ACC-005/008; QA-T07; Safety SR-05/SR-09. | NET-DEC-001/002/007; purpose-separated custody, authorization, redaction, rotation and revocation proof (WP-NET-CREATE-004/006). |
| MAP-WP-NET-CREATE-001-RISK-006 | Loss of owner device or stale/corrupt backup prevents recovery or restores obsolete authority/revision. | AST-008; TB-009; ACC-007; QA-T06; Safety SR-06/SR-08/SR-11. | NET-DEC-002/006; integrity validation, authorized restore, reconciliation, stale-device handling and an executed recovery drill (WP-NET-CREATE-006). |
| MAP-WP-NET-CREATE-001-RISK-007 | Identity, prompt, payout or recovery information leaks into peers, logs or public-chain metadata. | AST-006/007/009; TB-006/007/008; ACC-005/008; QA-T07; Safety SR-03/SR-10. | NET-DEC-002/008/009; approved data classification, minimization, redaction, retention and role-boundary tests in security/privacy and blockchain work. |

### Decision dependency and sequencing

| Decision group | Blocks or constrains | Does not block by itself |
|---|---|---|
| NET-DEC-001/002 (identity and key custody) | Owner proof, secret-bearing management actions, delegated recovery and their executable acceptance. | Independent documentation/requirements mapping that preserves unknowns. |
| NET-DEC-003 (transaction) | Safe executable Create Network/first-node initialization and retry semantics. | Model partition, capacity and ownership requirements mapping. |
| NET-DEC-004/005 (partition/capacity) | Executable stage admission and compatibility validation. | Accepted high-level parent Pipeline Parallelism/capacity evidence categories. |
| NET-DEC-006 (backup/recovery) | Production-grade management recovery and replacement-device acceptance. | Documenting required state, evidence and recovery boundaries. |
| NET-DEC-007/008 (transport/privacy) | Peer admission, data-disclosure and production data-processing behavior. | Domain-level role separation and explicit disclosure requirement. |
| NET-DEC-009 (economic/blockchain) | Any reward settlement, payout or wallet/treasury integration. | Network identity and basic management-plane boundary definition. |

### Decision closure discipline

1. Keep each decision open until an attributable owner approval or an already approved canonical decision is linked.
2. Record the chosen option, rejected alternatives, rationale, risk, affected contract/task identifiers and effective revision in the appropriate authoritative decision record.
3. Reconcile only the directly/indirectly affected producer and consumer Tasks; do not silently change graph edges or mark downstream implementations accepted.
4. Define executable acceptance evidence for the selected contract before implementation claims are made.
5. Keep residual risks visible until the owner/security/legal authority accepts or mitigation evidence is verified; documentation alone is not mitigation proof.

**Current conclusion:** the decision/risk surface for this parent Task is now traceable, but all owner-reserved choices above remain open unless an authoritative approval exists elsewhere. This map neither requests nor fabricates approval and does not change architecture, dependency graph, economic rules or product code.
