# Security, Trust-Boundary and Privacy Map

- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Output:** OUT-007 — Security, trust-boundary, privacy and residual-risk map
- **Status:** Source-traceable architecture/security map; not a threat-model approval, implemented control, security certification or deployed privacy guarantee.
- **Authoritative product source:** Production/task-decomposition/main-document.md, blob 5253d29bd2f70043719777d6335200b498c81ffb, read at main commit ff839d0cf30715f137b9e40ad0629c07e0f44f0d.
- **Safety baseline reviewed:** Production/Development/base-documents/safety-engineer/overall-vision.md, blob 91f6db75521669911ed83d4dcf9d9cf21272ba54.
- **Related maps:** system context; components and logical ownership; domain model/data/persistence; interfaces/contracts/dependencies; integrated workflow/state-machine map.

## 1. Purpose and assurance boundary

This partition identifies the security-relevant assets, actors, privileges, data classes, trust boundaries, source-required controls, failure scenarios and residual decisions described by the product specification and the durable Safety Engineer baseline.

The map distinguishes four evidence states:

- **Source requirement:** a normative control or boundary explicitly required by the product source. It is not proof that the control exists in code.
- **Durable baseline rule:** a cross-task constraint from the Safety Engineer baseline. It is not a deployed control.
- **Open decision:** the source identifies a need but does not choose the mechanism, policy or owner.
- **Observed implementation evidence:** an inspectable code path and test/build/runtime result proving a control is implemented. No product implementation evidence was found for this task's mapped areas at this repository baseline.

Likelihood is not scored here because the source supplies no empirical threat-frequency, deployment or adversary data. Potential impact is described separately so that unknown likelihood is not mistaken for low risk. Dedicated security tasks must perform scoped threat assessment, verify implementations and record residual-risk disposition.

## 2. Security objectives and quality attributes

The source and Safety Engineer baseline require the following properties to be addressed:

1. **Identity and role separation:** prove technical node identity; do not treat display aliases as identity; keep compute, full-node, blockchain-validator, task-verification, owner and wallet roles/keys/privileges separate.
2. **Confidentiality and privacy:** protect customer inputs, prompts, intermediate model data, private files, wallet secrets and management records; disclose material distributed-processing exposure.
3. **Integrity and provenance:** verify exact model version/files and software versions; bind signatures to the exact Settlement Record version and evidence; detect replay, tampering and conflicting transactions.
4. **Authorization and least privilege:** scope private file access to the relevant customer/order; check access server-side; restrict process privileges and unknown code execution.
5. **Availability and recoverability:** account for node failure, network partition, latency, heterogeneous hardware and owner-computer failure; maintain backup/recovery paths.
6. **Financial correctness:** preserve transaction finality, explicit states, role separation and the no-double-payment invariant.
7. **Auditability:** keep inspectable identity, delivery, download, transaction, vote, signature and settlement evidence while avoiding disclosure of private payloads.
8. **Safe failure:** do not silently treat an unknown transaction result as success; do not auto-convert No Feedback into satisfaction; do not finalize funds when required verification fails.

These are product requirements and architecture constraints. They are not claims about present implementation or test coverage.

## 3. Assets and data classification

| Asset / data | Security property | Source-supported handling boundary |
|---|---|---|
| Model weights, files, version and licence | Authenticity, integrity, usage rights | Official/verified source; exact version and file integrity checked; licence tied to that version and redistribution/use examined |
| Application/software version and runtime | Integrity and execution trust | Signed software version requirement; runtime compatibility; isolated/limited execution environment |
| Customer parameters, prompt and generated prompt | Confidentiality and instruction integrity | Treat customer input as data, separate it from trusted prompt instructions; minimize sensitive input |
| Intermediate Pipeline Parallelism data / activations | Confidentiality and integrity | Data may be visible to assigned compute nodes; transport encryption alone does not hide plaintext from a participating node |
| Network identity/configuration and owner records | Integrity, availability and confidentiality | Encrypt sensitive management data; maintain backups; do not keep the only critical copy on the owner computer |
| Node/role credentials and signing keys | Authenticity, authorization and secrecy | Technically verifiable identity; separate role keys; protect private keys and recovery material |
| Wallet, treasury and validator funds | Authorization and financial integrity | Review recipient, network and amount before signing; protect keys; prevent double spending |
| Order, payment and Settlement Record | Integrity, non-repudiation and privacy | Bind vote/signature to exact record version; keep the full record private; anchor only permitted summary data on-chain |
| Delivery files and private storage references | Confidentiality, integrity and access control | Private storage; encryption at rest; hash, type/size checks and security scan; server-side order/customer authorization |
| Committee membership, votes and evidence | Integrity, independence and accountability | Verifiable selection, conflict/Sybil resistance, separate non-overlapping committees and signed evidence |
| Public blockchain data | Integrity and appropriate disclosure | Only the settlement hash, order identifier, necessary financial data and signature roots are specified for public-chain anchoring; private payloads and download URLs stay off-chain |

The labels “private”, “restricted” and “integrity-critical” describe the source-supported security intent; they do not replace a future approved data-classification schema or retention policy.

## 4. Actors, privileges and role boundaries

| Actor / role | Legitimate responsibility in the source | Boundary that must remain explicit |
|---|---|---|
| Local application user / customer | Select models, provide task inputs, use local inference, place orders, review delivery and use wallet | Customer input is untrusted data; the user must not gain access to another customer's records or files |
| Network Owner | Own/manage network identity, configuration, model manifest/partition map, defined tasks/prompts, rewards, payout addresses, records, logs and backups | Owner authority is separate from model execution and blockchain consensus; owner device must not be the only copy of critical state |
| Compute Node / provider | Execute assigned model stages and contribute bounded resources | A compute role does not grant wallet, owner, blockchain-validator or task-verifier authority; assigned nodes may observe data sent to them |
| Network management/coordinator functions | Coordinate membership, stage assignment, node discovery and recovery within the approved architecture | Exact coordinator authority, delegation and recovery topology remain open |
| Blockchain Full Node | Receive blocks/transactions, verify ledger rules and maintain ledger state | Not interchangeable with compute or Task Verification roles |
| Blockchain Validator | Participate in blockchain consensus and validator duties | Separate identity, key, eligibility/stake, rewards and penalties |
| AI Task Verification Node | Review order/settlement evidence, calculations, delivery and feedback; sign review results | Not a blockchain consensus vote and not a model-output execution node |
| Service provider / AI task manager | Define service/task inputs, prompts, price and payment acceptance; deliver work | Must not treat customer-supplied values as trusted system instructions or expose another customer's data |
| Private object-storage service | Store final deliverables privately for the application | Storage provider and key ownership are unresolved; server-side authorization remains required |
| Model/software publisher | Supply model artifacts or application software | Repository availability alone does not establish a safe model, valid licence or trusted software update |

A computer can host multiple roles, but role co-location does not merge credentials, privileges, stake, records or approval authority.

## 5. Trust-boundary register

### TB-01 — Official model source to local model catalogue and runtime

**Assets:** model files/weights, manifest, exact version, licence, runtime package.

**Threat/failure:** tampered or substituted model files; incompatible or impermissibly redistributed weights; untrusted software/runtime version.

**Source requirements:** obtain models from official/verified repositories; record exact version and licence; verify received files; assess the licence for the intended local or distributed use, including weight distribution; use signed software versions; check runtime compatibility.

**Open:** signature format and trust roots, model manifest schema, provenance attestation, key revocation, package/update verification implementation and licence-review owner. A model being downloadable does not establish commercial or redistribution permission.

### TB-02 — User/customer input to trusted prompt and model execution

**Assets:** customer parameters, prompt content, substituted values and generated prompt.

**Threat/failure:** prompt injection or untrusted customer text being interpreted as privileged instructions; unnecessary collection or disclosure of sensitive inputs.

**Source requirements:** customer input is separated from the manager's main prompt as data; variable substitution must not turn it into trusted system instructions; minimize inputs and explain material data use.

**Open:** exact prompt-template isolation, input filtering/validation, policy enforcement, logging/redaction and retention. No prompt-injection defense is claimed implemented by this map.

### TB-03 — Application process to local operating system and model runtime

**Assets:** local files, process privileges, model memory, CPU/GPU/RAM/VRAM/storage and user data.

**Threat/failure:** malicious or malformed model/runtime behavior, excessive resource use, unauthorized local access or unsafe execution of received code.

**Source requirements:** do not execute unknown code received from other nodes; execute models in a limited/isolated environment; restrict system-resource privileges; check model files and runtime compatibility; benchmark actual resource use.

**Open:** sandbox technology, operating-system isolation boundary, permission model, quotas, local secret access, crash containment and update rollback. No Windows UI/runtime framework or isolation technology is selected here.

### TB-04 — Network Owner management plane to compute-network members

**Assets:** Network Identity, Network Configuration, Model Manifest, Model Partition Map, Defined Tasks, Prompts, Reward Settings, Payout Addresses, ownership/management records, logs and backups.

**Threat/failure:** owner-device compromise or loss; unauthorized management changes; exposure of sensitive network settings; a single computer becoming the only recovery point.

**Source requirements:** keep management/ownership separate from model architecture; encrypt sensitive management information and back it up; do not store the only critical copy on the owner's computer; technically verify node identities; allow contributors to bound and pause resource participation.

**Open:** coordinator authority/delegation, management authentication and authorization, backup encryption/key custody, owner recovery/failover, audit trails, revocation and conflict resolution.

### TB-05 — Compute-node to compute-node Pipeline Parallelism transfer

**Assets:** model-stage inputs/outputs, intermediate activations, task identifiers, stage assignments and checkpoint/recovery state.

**Threat/failure:** participating nodes observe intermediate plaintext; data leakage or tampering; malicious/compromised node returns invalid results; duplicate or inconsistent stage execution after a failure.

**Source requirements:** protect communications, verify node identity, prevent replay/tampering, isolate execution, minimize customer input, disclose distributed-processing implications, avoid unnecessary temporary-data retention, and recover using the last valid computation state.

**Critical privacy limitation:** encryption in transit does not prevent a node participating in the computation from observing plaintext that it must process. The source explicitly recognizes this limitation and only identifies more advanced confidential-computing approaches for future investigation.

**Open:** exact activation visibility, per-stage data minimization, confidential-compute feasibility, stage-output attestation, checkpoint format, deletion proof, retry/deduplication protocol and malicious-result detection.

### TB-06 — Node admission, identity and network discovery

**Assets:** node identity, owner relationship, invitations, membership records, contribution limits and node availability.

**Threat/failure:** Sybil identities, node impersonation, unauthorized joining, abusive resource allocation or misleading display aliases.

**Source requirements:** technically verifiable node identity; alias is display-only; owner approval for membership; user-configurable CPU/GPU/RAM/VRAM/bandwidth limits and ability to pause.

**Open:** identity issuance/proof, ownership clustering, invitation expiry, revocation, anti-Sybil mechanism, role credential rotation and owner recovery.

### TB-07 — AI Compute Network to Blockchain Network and public ledger

**Assets:** order/payment references, finality status, settlement hash, financial summaries, signature roots and role credentials.

**Threat/failure:** conflated compute/consensus authority; duplicate spending or settlement; public disclosure of customer payload or file references; accepting a transaction before finality.

**Source requirements:** keep AI Compute and Blockchain networks separate; wait for chain finality before in-app order execution; keep private files, prompts, customer personal data and download links off public chain; record only the specified minimized settlement anchors; avoid double spending and duplicate reward/payment.

**Open:** consensus/finality rules, RPC authentication, public-data minimization, settlement serialization, transaction idempotency and cross-network failure handling.

### TB-08 — Wallet/role secrets to signing and recovery operations

**Assets:** wallet private keys, backup/recovery material, validator keys, task-verifier keys, owner/treasury keys and payout addresses.

**Threat/failure:** theft or disclosure of private keys; accidental signing to a wrong recipient/network/amount; shared credentials causing privilege escalation; unsafe recovery; double spending.

**Source requirements:** protect private keys; provide backup/recovery; review amount/address before signing; separate keys for different roles; protect treasury and management keys. The UI baseline says never request private keys/recovery phrases in ordinary forms, logs, notifications or support flows.

**Open:** custody model, key derivation/storage, hardware-backed protection, backup encryption, recovery authority, key rotation/revocation, multi-party authorization and role-specific signing policies. The source's Self-Custody discussion is not a final approved choice for all wallets.

### TB-09 — Application backend to private object storage and customer download

**Assets:** final deliverable, file manifest, customer/order identifiers, private storage reference, download authorization and download history.

**Threat/failure:** public exposure of files; cross-customer/order access; URL leakage; malicious or malformed files; silent file modification.

**Source requirements:** private object storage; encryption at rest; actual file type/size validation; security scan before download; SHA-256 file hash; access scoped to Order ID and Customer ID; authenticated customer; short-lived and revocable download authorization; server-side authorization on every request; download history. Hiding a URL alone is insufficient.

**Open:** storage provider, key ownership/rotation, malware-scanning engine, file-size/type policy, deletion/retention period, token issuance/revocation propagation and backup/restore.

### TB-10 — Settlement Record to verification committees and chain anchor

**Assets:** contract/price/payment snapshots, Reputation calculations, delivery hashes, feedback, committee identities/votes, signatures, evidence hashes and reward allocations.

**Threat/failure:** altered record after a vote; non-independent or colluding committee; Sybil control; invalid signatures; incorrect financial calculation; duplicate reward or premature settlement.

**Source requirements:** bind each signed vote to the exact Settlement Record version hash and evidence hash; any record change invalidates signatures for its previous version; require exactly 100 valid votes in each stage; require at least 80 approvals in stage one and 90 in the independent non-overlapping second stage; nonresponse is not approval; do not settle after failed audit; keep private payloads off public chain.

**Open:** signature standard and library, committee random-selection source, conflict/common-owner proof, anti-collusion controls, member replacement, appeal/re-review process, evidence availability and settlement-record canonicalization. The source explicitly warns that a majority vote alone does not provide sufficient security against fake identities, collusion and vote manipulation.

## 6. Source-required controls versus implementation evidence

| Control area | Source-required / baseline control | Evidence status at this repository snapshot |
|---|---|---|
| Model provenance and licence | Official source, exact version, file integrity and version-specific licence review | Requirement mapped; no model catalogue/runtime implementation inspected or certified |
| Node identity and messaging | Verifiable identity, encrypted communication, replay/tampering protection | Requirement mapped; no deployed node protocol or test evidence |
| Code execution | No unknown peer code; sandbox/isolated model execution; least privilege | Requirement mapped; isolation technology not selected or verified |
| Prompt safety | Separate untrusted customer input from trusted prompt instructions | Requirement mapped; no implementation test evidence |
| Intermediate-data privacy | Minimize and disclose; no false claim that transport encryption hides plaintext from participating nodes | Risk explicitly documented; confidential-compute approach remains open |
| Owner management resilience | Encrypt sensitive data and maintain backups beyond a single owner device | Requirement mapped; backup/recovery implementation not verified |
| Wallet security | Private-key protection, backup/recovery, role-key separation and transaction review | Requirement mapped; custody and key architecture remain open |
| Delivery privacy | Private storage, encryption at rest, file checks, server-side authorization, scoped short-lived links | Requirement mapped; no storage or authorization service implementation evidence |
| Committee and settlement integrity | Independent committees, version-bound signatures, anti-Sybil/conflict controls and no-double-payment | Requirements mapped; no selection/consensus/settlement implementation evidence |
| Public-chain privacy | Only specified minimized settlement anchors; no private files, prompts, personal data or URLs | Requirement mapped; no chain schema or deployment evidence |

**No control in this table is marked implemented or effective.** The current repository tree at the inspected commit contains planning records, validation tools/tests and a pending Windows build manifest; it does not contain a configured Windows application target or product source/runtime proving these controls. Static planning validation is not product security testing.

## 7. Threat and failure register

Impact is described qualitatively. Likelihood is **not assessed at this architecture-mapping gate** because no deployment topology, adversary telemetry or runtime evidence is available.

| Scenario named or directly grounded in the source | Potential impact | Required response / evidence still needed |
|---|---|---|
| Sybil identities or common ownership across committee nodes | One actor may dominate admission or verification and undermine independence | Verifiable identity/ownership controls, auditable selection evidence and anti-Sybil tests |
| Node impersonation or replayed/tampered messages | Unauthorized membership, false stage/control messages or altered results | Identity proof, message integrity/replay protection and adversarial protocol tests |
| Malicious compute node or invalid computation result | Incorrect output, customer-data exposure or corrupted pipeline state | Isolation, provenance, independent result checks and failure/recovery tests |
| Collusion or committee vote manipulation | Invalid settlement accepted or legitimate settlement rejected | Conflict/independence proofs, role separation, signed version-bound votes and adversarial committee testing |
| Denial of service or network partition | Inference/verification stalls; availability degrades | Capacity/health testing, bounded retries, safe pending states and recovery evidence |
| Owner-node failure | Loss of management capability or inability to recover network state | Encrypted backups, recovery authority and restoration exercises |
| Intermediate data exposed to participating nodes | Customer prompt/data confidentiality may be lost even with encrypted transport | Minimize inputs, explicit disclosure, data-flow restrictions and evidence for any stronger confidentiality technology |
| Wallet key compromise or wrong signing context | Unauthorized asset transfer or loss of funds | Protected key lifecycle, role separation and transaction review/recovery testing |
| Double spending or duplicate payout | Financial loss and inconsistent ledger/settlement state | Consensus/finality checks, idempotent settlement and replay/duplicate-submission tests |
| Private delivery access-control failure | Cross-customer disclosure or unauthorized download | Server-side authorization, order/customer scoping, revocable links and negative access tests |
| Malformed/malicious deliverable | Unsafe file processing or customer endpoint exposure | File type/size inspection, security scanning and safe download validation |
| Model/file/software substitution | Execution of untrusted artifacts or licence violation | Version/file integrity, official-source provenance, signed updates and supply-chain tests |

## 8. Availability, resilience and privacy constraints

- Internet latency can materially constrain Pipeline Parallelism. Hardware heterogeneity complicates balanced placement; practical benchmarks are required, not just resource estimates.
- Primary-node loss requires backup coverage and recovery from the last valid computation state. The source does not define checkpoint cadence, timeouts or consistency protocol.
- The owner computer must not be the sole location of critical management state. Backup integrity and recovery need later tests.
- A network of many volunteer computers does not automatically achieve datacenter or supercomputer performance; real measurements are required.
- The two independent verification committees require at least 200 eligible nodes. When that capacity is absent, the order must remain Pending Verification rather than pretending a smaller committee is complete.
- Private object storage remains an application infrastructure dependency and does not make the compute network itself decentralized.
- No unapproved retention period is inferred. Temporary data should not be retained without reason, but exact deletion timing and proof remain open.

## 9. User-facing trust and high-consequence interactions

The Safety Engineer baseline adds application-wide presentation constraints that preserve these security boundaries:

- Clearly label Compute Node, Blockchain Full Node, Blockchain Validator and AI Task Verification Node; do not use color alone to communicate trust, authorization, pending, failure or finality.
- Before signing/submitting a wallet transaction, show the full inspectable recipient address, selected network, amount, fee and total.
- Distinguish Signed, Broadcast, Pending, Confirmed, Finalized and Failed; do not show Pending as final.
- Distinguish available, locked, pending, unbonding and finalized balances; do not imply locked/pending funds are spendable.
- Keep Satisfied, Not Satisfied, No Feedback, Dispute and verification results separate.
- On timeouts or interrupted connections, distinguish confirmed failure from an unknown result; do not encourage blind retries for transactions, uploads or settlement.
- Do not expose private keys, recovery phrases, customer prompts, intermediate data, private storage references or other customers' order data to unauthorized users.

These are future UI requirements, not proof of backend authorization or secure key storage.

## 10. Residual risks and owner/downstream decisions

The following cannot be closed by this architecture map:

1. **Intermediate-data confidentiality:** participating compute nodes may observe plaintext model-stage data. Confidential-compute feasibility and acceptable disclosure must be assessed; transport encryption alone is insufficient.
2. **Identity and independence:** identity proof, common ownership, Sybil resistance, committee randomness and collusion controls need explicit protocol and test evidence.
3. **Key custody and recovery:** wallet custody, key storage, backup, role separation, rotation, revocation and owner/treasury recovery remain unresolved.
4. **Consensus and signatures:** consensus/finality mechanism, digital-signature standard/library, evidence serialization and signing-key lifecycle require approved technical decisions.
5. **Owner and coordinator failure:** management authority, delegated recovery, backup restoration and coordinator availability need a defined failover policy.
6. **Private storage and deletion:** provider, encryption/key owner, malware scanning, retention/deletion, revocation and backup policy remain open.
7. **Model/software supply chain:** provenance trust roots, signed update verification, licence compliance and rollback/revocation process need implementation and audit evidence.
8. **Operational response:** monitoring, incident triage, isolation, credential revocation, recovery ownership and security-event retention need dedicated operational/security tasks.
9. **Risk acceptance:** likelihood, impact/severity and residual-risk disposition must be assessed against an actual deployment and approved by the assigned owner. This map does not accept or waive risks.

The source's open-decision section and downstream security, identity, network, wallet, settlement and readiness tasks remain authoritative for assigning these decisions.

## 11. Source and baseline traceability

| Security map area | Primary source sections / baseline |
|---|---|
| Exact model version, licence, download integrity and runtime compatibility | §§4–5 |
| Customer inputs and prompt-injection boundary | §6.2 |
| Owner management assets, backup and node admission | §§9–10 |
| Independent AI Compute / Blockchain planes | §§14–17 |
| Wallet, role keys, transaction signing and status | §§15–16 |
| Node roles and privilege separation | §17 |
| Validator identity/stake lifecycle | §18 |
| Committee independence and Sybil/collusion controls | §19 |
| Private delivery, file hashes and authorization | §21 |
| Settlement record and private/on-chain data split | §23 |
| Version-bound signatures and voting rules | §§24–25 |
| No-double-payment and settlement integrity | §26 |
| Intermediate-data privacy, node security and named attacks | §28 |
| Latency, heterogeneity, failure, owner SPOF and private-storage dependency | §29 |
| Open security, custody, identity and committee decisions | §31 |
| Durable controls and UI trust rules | Safety Engineer overall-vision.md and task-reports.md |

## 12. Acceptance boundary

This output satisfies the source-mapping requirement for security/privacy trust boundaries, named threats and failure cases, role separation, quality attributes, and source-required versus proposed/open versus implemented evidence status.

It does **not** certify security, assign likelihood scores, approve cryptographic/custody/privacy policy, or prove that any control is deployed. Those require downstream specialist work, implementation and reproducible security tests.

**OUT-007 evidence:** this document, the read-only product source at blob 5253d29bd2f70043719777d6335200b498c81ffb, the Safety Engineer overall-vision baseline at blob 91f6db75521669911ed83d4dcf9d9cf21272ba54, and its durable task reports.

**Still open for WP-ARCH-001:** OUT-002 system architecture/deployment context and OUT-008 consolidated decisions/task traceability. ACC-007 remains pending; the parent task stays in_progress.


## Final activation reconciliation — MAP-WP-ARCH-001-001 — 2026-12-07

The status statements above retain their original dated context. The consolidated Project Mapping activation now closes the earlier pending-partition references: all twelve canonical partitions are present with substantive, evidence-backed content; OUT-001 through OUT-008 remain verified; ACC-001 through ACC-007 are accepted in the final Task Status record. The root append-only index contains the MAP-WP-ARCH-001-001 record and the Senior Engineer coordinator hand-back is recorded in the Senior Engineer Work Log. The original Project Mapping activation was resumed and completed with `normal_activation_count = 1`; no additional specialist activation was created.

This acceptance is limited to the WP-ARCH-001 architecture-baseline and traceability scope. It does not approve any open product/technology decisions or claim a Windows application, executable, local model runtime, distributed network, blockchain service, wallet or production deployment exists. The Windows build manifest remains pending owner decision, and all downstream implementation/build/runtime tasks retain their own acceptance obligations.

---

## WP-MODEL-001 — Model source/artifact security mapping — MAP-WP-MODEL-001-001 — 2026-12-08

**Evidence baseline:** main commit `1afe27ea76e6bf4754e7a502d1b11a9d7dc9891e`; source blob `5253d29bd2f70043719777d6335200b498c81ffb`; Safety report `Production/Development/base-documents/safety-engineer/task-reports.md`; Task Work Log `Tasks/WP-MODEL-001/safety-engineer/work-log.md`. This is a design-level trust-boundary map, not a penetration test or implemented security control.

### 1. Model-domain trust-boundary register

| Stable map ID | Boundary | Protected asset / threat | Required control outcome | Implementation evidence |
|---|---|---|---|---|
| MAP-WP-MODEL-001-TB-001 | Publisher / official repository → discovery and approved-source registry | Publisher identity, repository identity, version claims and licence terms may be false, stale or compromised | Discovery is not approval; origin/publisher allowlist and immutable-revision policy must be explicit | Not implemented/verified in product code |
| MAP-WP-MODEL-001-TB-002 | Repository/CDN/redirect chain → acquisition adapter | Cross-origin redirect, substituted metadata, mutable tags and silent source fallback | Record requested/final origin and redirect chain; reject unknown origin or changed revision pending review | Not implemented/verified |
| MAP-WP-MODEL-001-TB-003 | Download staging → manifest verifier/quarantine → verified store | Truncated, mixed, extra or malicious shards; unsafe cache promotion | Validate complete artifact inventory, per-file revision/size and integrity; use safe quarantine/atomic promotion rules | Not implemented/verified |
| MAP-WP-MODEL-001-TB-004 | Digest evidence → publisher authenticity decision | Attacker-controlled checksum may match attacker-supplied bytes; signing key may be misbound/compromised | Distinguish byte integrity from signer authenticity; trust source/key lifecycle must be approved | Algorithms, trust roots, revocation and key rotation remain open |
| MAP-WP-MODEL-001-TB-005 | Verified artifact boundary → parser/model runtime | Malformed configuration, tokenizer, weights, custom operator or executable model content may exploit parser/runtime | Treat verified bytes as untrusted input to the loader; sandbox/least-privilege and safe parser behavior require implementation and tests | No runtime or isolation technology selected |
| MAP-WP-MODEL-001-TB-006 | Local Network Owner → participating compute nodes | Unauthorized transfer, retention or redistribution of model weights; node cache may persist artifacts | Require separate transfer and cache eligibility for exact version/artifact; node authorization and retention rules must be enforced | No node transfer/cache implementation evidence |
| MAP-WP-MODEL-001-TB-007 | Licence evidence/reviewer → context-specific eligibility gate | Family-level licence assumption or local-use permission misapplied to commercial/distributed use | Require exact-version/artifact review and an independent decision for each context; unknown/conflicting terms block | No exact model or legal clearance |
| MAP-WP-MODEL-001-TB-008 | Compute node ↔ next Pipeline Parallelism stage | Intermediate activations may expose prompt/customer content to participating nodes; messages/results may be tampered with | Minimize and disclose data transfer; authenticate nodes and protect integrity; do not claim transit encryption hides plaintext from a processing node | No distributed runtime, protocol or privacy technology tested |

### 2. Safety review findings and risk boundary

The Safety Engineer's single normal activation completed a design-level assessment of assets, actors/privileges, trust transitions, malicious/substituted artifacts, mutable revisions, redirects, untrusted digests, signing-key compromise, interrupted/mixed transfers, malformed loader inputs, cache/replay, licence-context mismatch and compute-node data visibility. Likelihood is not empirically estimated; potential impact is described separately in the Safety report.

Required outcomes are fail-closed: unapproved source or floating revision cannot be represented as verified; incomplete/mismatched artifacts cannot be promoted; digest equality cannot be used as publisher authenticity; ambiguous licence evidence cannot authorize the affected use; model compatibility and licence eligibility remain separate; node transfer and cache require their own permission. Quarantine, trusted-key and runtime-isolation mechanisms are future work-package requirements, not implemented product controls.

### 3. Security work ownership and unclosed assurance

- WP-MODEL-003 / WP-MODEL-009 / WP-MODEL-010: approved sources, immutable revision and acquisition/redirect behavior.
- WP-MODEL-004 / WP-MODEL-011 / WP-MODEL-012: integrity/authenticity, manifest verification, partial transfer and quarantine.
- WP-MODEL-005 / WP-MODEL-013 / WP-MODEL-014: exact-version licence review and separate use-context eligibility.
- WP-MODEL-006 / WP-MODEL-015 / WP-MODEL-016: runtime/format/hardware compatibility and preflight.
- WP-SECURITY-004 and relevant cross-cutting security tasks: supply-chain, trust roots, execution isolation, node/privacy and revocation controls.

No penetration test, parser fuzzing, malicious model-artifact test, cryptographic verification, runtime sandbox test, model download, legal review or on-device inference test was run. The successful repository quality workflow validates repository tools/records only. No residual risk is accepted or waived by this map.


## WP-AI-LOCAL-001 — Local execution trust boundaries, threats and privacy mapping — MAP-WP-AI-LOCAL-001-001 — 2026-12-08

**Map baseline:** main eb029196804d250ceace247317ae2cd099032a47. **Primary safety evidence:** Safety Engineer OUT-002 in Production/Development/base-documents/safety-engineer/task-reports.md; 14 threat scenarios LOC-R01..LOC-R14; source §§2, 4–5 and 28–29. This map indexes risk/control requirements; it does not assert deployed controls or security effectiveness.

### 1. Assets and local trust zones

| Asset / boundary ID | Asset or trust boundary | Security property / data class | Owner / consumer | Evidence and state |
|---|---|---|---|---|
| MAP-WP-AI-LOCAL-001-TB-001 | Model source and revision → acquisition component | Source identity, official/approved origin, immutable revision, redirect chain and exact artifact inventory; external source data is untrusted until checked | WP-MODEL-001; WP-AI-LOCAL-011 | source_defined; no source allowlist or acquisition adapter implemented |
| MAP-WP-AI-LOCAL-001-TB-002 | Staging transfer → manifest/integrity/authenticity gate → verified cache | Artifact bytes, expected size/digest/signature evidence, completeness and eligibility; incomplete or mismatched artifacts must not become active | WP-MODEL-001; WP-AI-LOCAL-012/013 | source-defined and OUT-002 proposed controls; no verifier/cache implementation |
| MAP-WP-AI-LOCAL-001-TB-003 | Verified model cache → parser/runtime | Verified revision remains pinned; model metadata/weights remain untrusted input to the loader; least privilege/isolation required | WP-AI-LOCAL-014/015/016 | runtime/provider and isolation not selected; no executable loader |
| MAP-WP-AI-LOCAL-001-TB-004 | Host probe source → compatibility decision | Device identity, CPU/GPU, RAM/VRAM, storage, driver/runtime values with units, freshness and provenance | WP-AI-LOCAL-007/008/009 | no Windows host probe or capability snapshot observed |
| MAP-WP-AI-LOCAL-001-TB-005 | Local session/runtime → application UI and history | Prompts, messages, context, intermediate buffers and generated private outputs are confidential host-local data | WP-AI-LOCAL-017/018 and accepted WP-APP-001 shell boundary | source and OUT-002 privacy requirements; no session service or data-store enforcement observed |
| MAP-WP-AI-LOCAL-001-TB-006 | Local application/runtime → diagnostics and support evidence | Diagnostics may contain sensitive prompts, outputs, paths or secrets; only redacted operational context is permitted | WP-AI-LOCAL-016/018 and Safety/security owners | proposed redaction requirement; no logging implementation or redaction test observed |
| MAP-WP-AI-LOCAL-001-TB-007 | Local inference boundary ↔ AI Compute Network / Blockchain Network | Local prompts/context/intermediates do not flow to volunteer compute nodes or blockchain in local mode; network create/join is a separate explicit action | Local execution parent; network and chain tasks own their distinct interfaces | source §§1.2/5 and OUT-001 §8; no local runtime or egress test exists |
| MAP-WP-AI-LOCAL-001-TB-008 | User-scoped local storage/cache and Windows host | File ownership, temporary-file safety, active-version pinning, local session confidentiality and residual OS/administrator trust | WP-AI-LOCAL-012/013/016/017; platform decision owner | design requirement only; Windows target/storage/permission technology not approved |

### 2. Threat-to-component and control traceability

The Safety Engineer OUT-002 records 14 task-scoped scenarios. Their identifiers are retained here to preserve traceability; risk labels are qualitative design-time assessments, not measured incident probabilities.

| Safety threat ID | Scenario summary | Primary mapped boundary / component | Required treatment and evidence status |
|---|---|---|---|
| LOC-R01 | Source, mirror or redirect substitution | TB-001 / COMP-003 | Approved-origin policy, requested/final URI and redirect recording, reject unknown origin; proposed, not implemented |
| LOC-R02 | Mutable tag/branch or display name changes the model bytes | TB-001 / COMP-003 | Immutable revision and complete artifact inventory bound across catalogue, manifest, cache and session; proposed |
| LOC-R03 | Truncated, corrupt, incomplete or post-verification replaced artifact | TB-002 / COMP-003 | Per-artifact verification, completeness, staging/active separation, atomic promotion and quarantine; proposed |
| LOC-R04 | Digest treated as publisher authenticity or compromised signing path | TB-001/TB-002 / WP-MODEL-001 | Keep provenance, integrity and authenticity separate; signer trust/key lifecycle requires owner/security decision; open |
| LOC-R05 | Malformed model/configuration/parser causes unsafe runtime behavior | TB-003 / COMP-004 | Treat artifact as untrusted loader input; constrain parser/runtime privilege and test containment; runtime/isolation unselected |
| LOC-R06 | Compromised, unpinned or incompatible runtime/native dependency | TB-003 / COMP-004 | WP-ARCH-020 approval, pinned/reviewed dependencies and supported format/device matrix; not selected |
| LOC-R07 | Prompt/context/output/secrets leak through log, crash report, telemetry or silent remote fallback | TB-005/TB-006/TB-007 / COMP-005 | Local boundary, no silent remote failover, redact sensitive payloads; proposed, not runtime-tested |
| LOC-R08 | Other local process/account accesses cache/session/temp data | TB-008 / COMP-003/005 | User-scoped storage permissions, safe temporary paths and explicit encryption/recovery decisions; not implemented/approved |
| LOC-R09 | Large/malicious metadata exhausts disk/memory or causes instability | TB-002/TB-004 / COMP-001/003/004 | Bounded transfer, storage and resource preflight, quotas, cancellation and release; numerical limits remain child/benchmark-owned |
| LOC-R10 | TOCTOU race, concurrent install, cleanup or unload alters active content | TB-002/TB-003/TB-008 / COMP-003/004 | Immutable session pinning, atomic cache activation, active reference/lease protection and guarded lifecycle; proposed |
| LOC-R11 | Stale/inaccurate hardware or driver observations create false compatibility pass | TB-004 / COMP-001/002 | Record method/time/confidence, invalidate material changes and fail incomplete on missing mandatory input; no probes tested |
| LOC-R12 | Failed load/cancel/crash leaves partial artifacts, reserved resources or misleading final response | TB-002/TB-003/TB-005 / COMP-003/004/005 | Safe cleanup, release reservations, preserve verified version and separate partial from completed output; no product test |
| LOC-R13 | Model output later treated as trusted instruction by tool/file integration | TB-005/TB-006 / COMP-005 | Treat model output/metadata as untrusted data; any future tool action requires a separate authorization boundary; no tool feature claimed |
| LOC-R14 | Downloadable/open label interpreted as permission for all use contexts | TB-001/TB-002 / WP-MODEL-001 and COMP-003 | Exact-version/artifact-scope licence assessment per local, commercial, transfer, cache, redistribution and user-download context; no legal clearance |

### 3. Data-flow protection and local privacy boundary

The local-data set includes prompts, messages, conversation context, private user inputs, generated private outputs, local model artifacts, runtime inputs/intermediates, session identifiers and potentially sensitive paths/hardware metadata. The map distinguishes:

- **Allowed local operation:** user input → local session → approved local runtime → local output/history, with revision/session binding.
- **Separate acquisition network operation:** approved model source/catalogue → exact-version artifacts and provenance evidence → local staging/cache. This does not authorize prompt upload or remote inference.
- **Prohibited implicit flow:** local prompt/context/intermediate/output → volunteer compute node, AI Compute Network, blockchain, or remote fallback without a separate explicit and approved operation.
- **Diagnostics flow:** structured error/status and non-sensitive operational evidence may flow to the UI/diagnostic record only after redaction; prompt bodies, secrets, private outputs and recovery material are not ordinary log payloads.

### 4. Control implementation/effectiveness boundary

No product security control is classified verified_implemented. OUT-002 is a design-level Safety Engineer review and GATE-002 passed only at that scope. Repository-quality CI does not prove runtime isolation, file permission enforcement, egress prevention, log redaction, cryptographic trust, safe artifact promotion, penetration-test coverage or legal approval. The exact runtime sandbox, source allowlist, digest/signature algorithm, trust roots, key lifecycle, encryption-at-rest, retention and telemetry policy remain open under their owning tasks/owner decisions.


## WP-AI-TASK-001 — Defined Task trust, security and privacy map — MAP-WP-AI-TASK-001-001

**Baseline:** `main` 47a2f04503319f0646c34b0350cab2a097d07a0c; source blob `5253d29bd2f70043719777d6335200b498c81ffb`; OUT-002 Safety review inspected. Threat/control requirements are mapped; no deployed security control is asserted.

### Trust-class model

| Class | Producer | Permitted meaning | Prohibited elevation |
|---|---|---|---|
| Platform/system policy | Platform-owned boundary | Highest-precedence platform constraints. | Cannot be replaced by provider or customer content. |
| Provider-authored task instruction | Provider | Task-specific instructions, bounded by platform policy. | Cannot become platform policy or grant access to unrelated customer data. |
| Customer parameter value | Customer | Data for one parameter, accepted revision and order. | Never becomes a system instruction, command or privileged policy after substitution. |
| Model output | Model/runtime | Untrusted result content. | Not policy/code/action without separate validation and authorization. |
| Distributed intermediate | Assigned execution and compute node | Data required by that node's assigned computation. | Not hidden from the processing node merely by transport encryption; not authority to other orders. |

### Threat/control map

| Element | Threat / exposure | Required outcome | Owner/evidence |
|---|---|---|---|
| MAP-DT-SEC-001 — instruction precedence | Customer input or provider template attempts to override platform instructions/extract secrets. | Keep trust classes distinct; structured assembly; platform policy retains precedence. | OUT-002; source §6.2; WP-AI-TASK-005/012. |
| MAP-DT-SEC-002 — revision-scoped references | Unknown/ambiguous/deleted/renamed reference silently maps to another input/version. | Same-revision resolution; fail explicitly; no silent drop/empty-fill/remap. | OUT-001/002; WP-AI-TASK-004/010/011. |
| MAP-DT-SEC-003 — order isolation | Shared context or stale session leaks one order's values to another. | Per-order isolation and authorization at every data access. | OUT-002 SAFR-04; WP-AI-TASK-005/013 and order/security owners. |
| MAP-DT-SEC-004 — distributed visibility | Participating/compromised node sees assigned inputs/intermediate model state. | Minimize and disclose; restrict assignment scope; no stronger confidentiality claim without approved/testing mechanism. | Source §28.2; OUT-002 SAFR-05; network/security owners. |
| MAP-DT-SEC-005 — minimization/diagnostics | Unneeded values retained or copied into logs, traces and crash reports. | Only necessary input; no unnecessary temporary storage; approved redaction/access/retention. | Source §28.2; OUT-002 SAFR-06/09; WP-AI-TASK-013. |
| MAP-DT-SEC-006 — node identity/integrity | Impersonation, replay, collusion or tampering. | Approved identity, freshness/replay, integrity and isolation controls in owning network/security tasks. | OUT-002 SAFR-07; source §§28.1/28.5. |
| MAP-DT-SEC-007 — safe output | Customer/model content interpreted as markup/code or trusted instruction. | Untrusted handling, safe rendering and explicit authorization. | OUT-002 SAFR-08; WP-AI-TASK-005/013. |
| MAP-DT-SEC-008 — publication race | Revision changes between validation and order acceptance. | Bind publication and order to exact immutable revision. | OUT-002 SAFR-10; WP-AI-TASK-002/006/007. |

### Privacy and distributed-compute constraints

Source §28.2 states encrypted communication alone does not ensure that intermediate model data is invisible to the participating node. Therefore disclose material distributed processing; minimize submitted/intermediate data; avoid unnecessary temporary storage/raw payload logging; do not claim end-to-end confidentiality from transport encryption; keep AI-compute roles separate from blockchain validators.

### Implemented versus proposed

OUT-002 is threat analysis and proposed control guidance. No structured prompt assembly, cross-order isolation, node attestation, cryptographic profile, confidential compute, retention/deletion, redaction implementation, runtime sandbox or incident automation was evidenced as implemented or tested for this Task. No product security/penetration test or Windows runtime was executed. Threat likelihood/impact are qualitative, not empirical.

**Owner decisions open:** consent/disclosure text, data retention/residency, legal basis, cryptographic/key lifecycle, node identity/attestation, runtime isolation and confidential-compute guarantee. No selection is made here.

**Evidence:** `Production/Development/base-documents/safety-engineer/task-reports.md`; `Production/Development/Tasks/WP-AI-TASK-001/safety-engineer/work-log.md`; source §§6.2 and 28.1–28.5; WBS WP-AI-TASK-005/012/013.

## WP-IDENTITY-001 — Identity, ownership, role and credential trust boundaries — MAP-WP-IDENTITY-001-001 — 2026-12-09

**Evidence baseline:** main `1c9a173640e60bdd978c71ec5ae359459e146a3f`; OUT-001 checkpoints 1–2; source §§9.3, 10, 14.3, 15.2–15.3, 17–19 and 28.1–28.5. This section records specification-level threats and requirements, not implemented controls or an operational security assessment.

### Identity assets and trust boundaries

| Boundary ID | Assets / actors | Trust crossing and threat | Required outcome / owner |
|---|---|---|---|
| `MAP-WP-IDENTITY-001-TB-001` | Principal, Network Owner, Network Identity and management records | A user-controlled alias, device label or wallet address is treated as proof of owner/principal identity. | Require distinct principal/owner/network relationships and evidence; identity schema/proof details WP-IDENTITY-002 (007/008). |
| `MAP-WP-IDENTITY-001-TB-002` | Device/host, node instance and network membership | Host possession/identifier is treated as proof of a person, owner or admitted node role. | Separate host, node identity and network admission; unverified claims remain pending/rejected; WP-IDENTITY-002/005. |
| `MAP-WP-IDENTITY-001-TB-003` | Co-hosted Compute Node, Full Node, Validator, Task Verifier and wallet processes | One role credential or privilege is reused across co-located services. | Purpose-bound credentials and independent authorization/eligibility/accounting; WP-IDENTITY-003/004 (009–012). |
| `MAP-WP-IDENTITY-001-TB-004` | Blockchain consensus and AI Task Verification | A task-review signature is accepted as consensus authority or a validator identity is accepted as order-verification authority. | Preserve distinct roles, evidence and consumers; WP-IDENTITY-004/006 and relevant blockchain/verification tasks. |
| `MAP-WP-IDENTITY-001-TB-005` | Credential lifecycle authority and distributed consumers/caches | Stale consumer accepts a rotated, suspended or revoked credential, or recovery silently restores unrelated roles. | Effective state, propagation and fail-closed handling must be auditable; WP-IDENTITY-005 (013/014). |
| `MAP-WP-IDENTITY-001-TB-006` | Human/organization ownership proof, verifier committees and common-control evidence | Sybil/collusion, common ownership or conflict-of-interest enables disproportionate or conflicted verification/validator influence. | Record ownership/common-control constraints and committee independence; WP-IDENTITY-006 (015/016) and governance owners. |
| `MAP-WP-IDENTITY-001-TB-007` | Restricted identity evidence, role metadata, secrets and audit data | Excess identity data disclosed to peers/committees/logs, or secrets copied into telemetry/public ledger. | Purpose limitation, least disclosure, data-class separation and secret redaction; WP-IDENTITY-006/016 and privacy/operations tasks. |
| `MAP-WP-IDENTITY-001-TB-008` | Wallet/treasury and other role credentials | Wallet address or management credential is treated as universal identity or financial authority is inherited from node/owner status. | Keep wallet and treasury authority purpose-specific and separate; wallet/security owners. |

### Threat and residual-risk register

Likelihood and impact below are qualitative design-level assessments from OUT-001; confidence is lower where no proof, custody or enforcement method has been selected. These are not empirical frequencies or observed deployed vulnerabilities.

| Risk ID | Scenario | Likelihood | Potential impact | Map disposition / downstream |
|---|---|---|---|---|
| `ID-R01` | Alias, wallet address, device label or user-controlled identifier accepted as identity/ownership/authorization proof. | Medium | High | Denial and clear proof boundary required; WP-IDENTITY-002/004. |
| `ID-R02` | Cross-role credential/permission reuse on one host. | Medium | Critical | Separate role/key purpose and independent authorization required; WP-IDENTITY-003/004. |
| `ID-R03` | Common owner or coordinated operator controls multiple apparent nodes to gain excess validator/verifier influence. | High | Critical | Ownership/common-control and concentration assurance required; mechanism remains open; WP-IDENTITY-006. |
| `ID-R04` | Conflicted/colluding verifier participates or signs an outcome despite a prohibited relationship. | Medium | Critical | Independent committee/conflict checks required; selection and evidence controls remain open; WP-IDENTITY-006. |
| `ID-R05` | Stale consumer accepts a suspended/revoked credential after its effective point. | Medium | High | Revocation propagation, stale-state detection and fail-closed outcomes required; WP-IDENTITY-005. |
| `ID-R06` | Shared-host compromise crosses role boundaries and exposes several credentials/authorities. | Medium | Critical | Separate authority and containment/recovery per role; isolation mechanism unselected; WP-IDENTITY-003/004/005. |
| `ID-R07` | Excess identity/ownership/recovery information disclosed to peers, committees or logs. | Medium | High | Minimum-attribute disclosure, redaction and policy controls required; legal/retention decisions open; WP-IDENTITY-006. |
| `ID-R08` | Recovery, ownership transfer or device replacement hijacks a role or destroys historical attribution. | Medium | High | Re-establish evidence before authority restoration; preserve historical records; WP-IDENTITY-002/005/006. |

### Control requirements versus current implementation

**Required domain controls (proposed, not deployed):**
- Separate principal, owner, device, node and role concepts and verify the relevant relationship before privileged activation.
- Enforce least privilege per principal, role, resource, action and network context at the authoritative service boundary.
- Bind credentials/signatures to a single purpose and role; reject cross-role credential use and implicit privilege inheritance.
- Keep owner binding, node admission, Validator eligibility and Task Verification eligibility as separate decisions.
- Preserve the source-defined two 100-member non-overlapping verification committees, conflict/common-ownership constraints and Pending Verification if a complete set cannot be formed.
- Audit enrollment, owner/node binding, role grants/denials, rotation, suspension, revocation, recovery and committee decisions without logging raw credentials/private keys.
- Contain an affected role without silently mutating another role's authority/history; restore only after an authorized evidence review.
- Expose only minimum attributes to each consumer; keep private identity evidence, public role metadata, secrets and operational logs separate.

**Current observed implementation:** no identity provider, account service, node registry, auth middleware, credential issuer, key store/custody service, validator service, committee selector, revocation worker, redaction pipeline or runtime enforcement code was found in the inspected tracked tree at `1c9a173640e60bdd978c71ec5ae359459e146a3f`. No control effectiveness, Sybil resistance, independent committee operation or legal compliance is claimed.

### Privacy and data classification

| Data class | Examples | Boundary |
|---|---|---|
| Public/limited discovery | Public node ID, network membership/availability and explicitly exposed role metadata; display alias. | Expose only what the discovery/use case needs; alias is presentation only. |
| Restricted identity/ownership | Principal attributes, owner/network/node proof, device binding, recovery request and conflict evidence. | Limit to authorized owner/reviewer workflow; prefer minimum derived attributes; no raw proof on the public ledger without an approved requirement. |
| Secret authentication/signing material | Private keys, seed/recovery phrases, tokens and protected secrets. | Never in source control, ordinary forms, task logs, notifications, support messages or general telemetry. Custody remains undecided. |
| Security/operational audit | Grants/denials, ownership changes, credential lifecycle and committee selection evidence. | Restrict access, redact unnecessary identity attributes and preserve integrity/attribution. Retention and deletion remain open. |

**Owner-reserved privacy decisions:** legal basis, consent/disclosure language, retention/deletion period, data residency and cross-border transfer remain unresolved. No privacy policy or cryptographic mechanism is selected by this mapping.


## WP-NET-CREATE-001 — Distributed compute-network creation and ownership — MAP-WP-NET-CREATE-001-001 — 2026-12-09

**Evidence baseline:** main `f75d4d43fe755a560a01919f73e7d618fed09121`; domain baseline `Production/Development/Tasks/WP-NET-CREATE-001/network-creation-domain-baseline.md` §§4–7, 9–12, 14–17; Safety Engineer review §17 in that baseline; read-only product source §§9.3–9.4, 14.1–14.3 and 28.1–28.5. This is a task-scoped trust/privacy map and review oracle, not threat-model approval, implemented security control, legal opinion or security certification.

### Network-creation assets and authority boundaries

| Map ID | Asset / actor | Security property | Boundary / owner |
|---|---|---|---|
| MAP-WP-NET-CREATE-001-AST-001 | Network ID, creation operation and lifecycle evidence | Uniqueness, integrity, attributable allocation, duplicate/replay resistance and availability. | Owner-authorized management plane; transaction semantics WP-NET-CREATE-005. |
| MAP-WP-NET-CREATE-001-AST-002 | Network Owner principal and delegated authority | Authentic principal, least privilege, attributable management action and revocable delegation. | Principal authority is distinct from owner device and Compute Node identity; WP-NET-CREATE-004 and identity prerequisite. |
| MAP-WP-NET-CREATE-001-AST-003 | Owner device / setup host | Device binding, compromise containment and recovery without device-only authority. | Physical device is a setup/compute candidate, not proof of owner authority; WP-NET-CREATE-003/004/006. |
| MAP-WP-NET-CREATE-001-AST-004 | Compute Node membership and stage assignment | Verifiable node admission, exact network/model/partition binding and role-scoped access. | Network management/identity to admitted compute-node boundary; WP-NET-CREATE-004/005. |
| MAP-WP-NET-CREATE-001-AST-005 | Model Manifest and Partition Map references | Provenance, licence eligibility, exact revision consistency and integrity. | Trusted model/partition evidence versus untrusted peer/artifact; WP-NET-CREATE-002 and WP-MODEL-001. |
| MAP-WP-NET-CREATE-001-AST-006 | Prompts, inputs and intermediate activations | Confidentiality, integrity, purpose limitation and minimal disclosure/retention. | Each compute node can inspect the stage data it receives; transport encryption does not conceal plaintext from that recipient. |
| MAP-WP-NET-CREATE-001-AST-007 | Management configuration, secrets and recovery material | Confidentiality, integrity, version integrity, authorization, rotation and availability. | Protected owner/recovery control plane versus compute peers, public discovery, logs and blockchain records; WP-NET-CREATE-004/006. |
| MAP-WP-NET-CREATE-001-AST-008 | Management backup and audit history | Verifiable integrity, version attribution, authorized restoration and non-erasure of prior actions. | Recovery authority is not established by possession of a backup; WP-NET-CREATE-006. |
| MAP-WP-NET-CREATE-001-AST-009 | Blockchain, validator, verifier, wallet and treasury credentials | Purpose-specific authority and financial/consensus separation. | Separate Blockchain Network boundary; compute membership never implies chain, Validator, verifier, wallet or treasury rights. |

### Trust boundaries

| Boundary ID | Crossing | Main threat / failure | Required treatment and owner |
|---|---|---|---|
| MAP-WP-NET-CREATE-001-TB-001 | Owner principal → Network Management | Device possession, display alias or node identity is accepted as owner proof; unauthorized configuration or payout changes. | Verify owner authority independently; least-privilege delegated actions and attributable audit. WP-NET-CREATE-004. |
| MAP-WP-NET-CREATE-001-TB-002 | Creation request → identity/Network ID allocation | Replay, duplicate, concurrent or indeterminate creation allocates multiple Networks or changes a later revision. | Unique operation context, uniqueness and idempotent reconciliation; exact transaction details remain child-owned. WP-NET-CREATE-005 / child 013. |
| MAP-WP-NET-CREATE-001-TB-003 | Owner management → joining/first Compute Node | Admission is granted from owner status alone, or a node inherits management privilege. | Distinct node identity, explicit admission, stage-scoped capability and least privilege. WP-NET-CREATE-004/005 / child 014. |
| MAP-WP-NET-CREATE-001-TB-004 | Model/Partition evidence → stage assignment | Mutable model label, wrong revision, invalid licence or stale/cyclic partition plan is accepted. | Bind exact revision/provenance/licence and validate coherent ordered stages before assignment. WP-NET-CREATE-002/007/008. |
| MAP-WP-NET-CREATE-001-TB-005 | Capability evidence → scheduler/first-node | Estimated, stale, unavailable or user-declared resources are represented as measured compatibility. | Preserve source/type/time of evidence; unknown is not a pass; measure stage-specific suitability. WP-NET-CREATE-003/009/010. |
| MAP-WP-NET-CREATE-001-TB-006 | Compute node ↔ pipeline stage data | Node retains, exposes or alters input/intermediate activations; plaintext exposure is mistaken as prevented by transport encryption. | Disclose distributed processing; minimize and scope each payload; bind revision/stage context; do not claim confidentiality from the receiving node. Downstream compute/privacy/security owners. |
| MAP-WP-NET-CREATE-001-TB-007 | Management secrets/backup → storage, logs and recovery actors | Key or recovery material leaks to peers/logs/public metadata, or backup possession is treated as management authority. | Purpose-separated secrets, protected custody, redaction, integrity/version checks and explicit authorized recovery. WP-NET-CREATE-004/006; owner decision. |
| MAP-WP-NET-CREATE-001-TB-008 | AI Compute Network ↔ Blockchain Network | Compute membership is treated as Full Node, Validator, Task Verifier, wallet or treasury authority. | Separate identity, credentials, permissions and state machines; no implicit privilege inheritance. WP-ARCH-001 and blockchain/identity tasks. |
| MAP-WP-NET-CREATE-001-TB-009 | Owner-device replacement / backup restore → active management | Stale ownership, model/partition or membership state is silently restored; original device loss destroys the only management copy. | Version-aware integrity verification, authorized restore, reconciliation and old-device revocation where the approved identity mechanism supports it. WP-NET-CREATE-006 / children 015–016. |

### Network-creation risk traceability

These are design-level plausible threats derived from the accepted Safety review, not confirmed vulnerabilities or measured incident likelihoods.

| Risk ID | Scenario | Evidence / acceptance links | Downstream owner |
|---|---|---|---|
| MAP-WP-NET-CREATE-001-RISK-001 | Unauthorized owner or device impersonation changes Network configuration. | Safety SR-01; ACC-002/005; QA-T02/T07. | WP-NET-CREATE-004; identity/security children. |
| MAP-WP-NET-CREATE-001-RISK-002 | Replay, duplicate or concurrent creation/registration creates conflicting Network or first-node records. | Safety SR-02/SR-07; ACC-001/006; QA-T02/T05. | WP-NET-CREATE-005 / children 013–014. |
| MAP-WP-NET-CREATE-001-RISK-003 | Malicious or compromised compute node observes, retains or exfiltrates input/intermediate activations. | Safety SR-03/SR-10; ACC-008; QA-T07. | Compute execution and privacy/security tasks; owner disclosure/retention decision. |
| MAP-WP-NET-CREATE-001-RISK-004 | Tampered output, wrong model revision or stale stage assignment is accepted. | Safety SR-04/SR-12; ACC-003/004; QA-T03/T04. | WP-NET-CREATE-002/003 and later verification tasks. |
| MAP-WP-NET-CREATE-001-RISK-005 | Management secret or recovery credential is exposed or used for another role. | Safety SR-05/SR-09; ACC-005/008; QA-T07. | WP-NET-CREATE-004/006; owner custody decision. |
| MAP-WP-NET-CREATE-001-RISK-006 | Owner-device loss or stale/corrupt backup prevents safe recovery or restores obsolete authority. | Safety SR-06/SR-08/SR-11; ACC-007; QA-T06. | WP-NET-CREATE-006 / children 015–016. |
| MAP-WP-NET-CREATE-001-RISK-007 | Management, identity, prompt or payout data leaks into peers, logs or public-chain metadata. | Safety SR-03/SR-10; ACC-005/008; QA-T07. | Safety/privacy, owner legal and downstream operations decisions. |

### Required controls versus observed implementation

**Required design controls (not deployed):**
- Authenticate and authorize the Network Owner principal independently of the setup device, alias, node identity and wallet address.
- Keep owner management, Compute Node membership, blockchain, Validator, Task Verification, wallet and treasury permissions separate and purpose-scoped.
- Bind create/admission operations to unique operation context and exact Network/model/partition revisions; reconcile indeterminate outcomes before retry.
- Require explicit first-node admission and current stage-specific capability evidence; unknown or stale evidence is not a pass.
- Minimize the model input/intermediate data exposed to each stage recipient and state clearly that a recipient can inspect plaintext it receives.
- Keep private keys, credentials, recovery secrets and private prompts out of source, ordinary Work Logs, member-visible metadata, public-chain records and general telemetry.
- Require integrity/version validation and authorized owner/recovery authority before backup restoration; preserve attributable historical records.
- Treat partially initialized or indeterminate Network state as non-active until the downstream transaction contract proves required conditions.

**Observed implementation state:** the inspected repository contains the domain baseline, safety review, Task Status and mapping documents. No Network Management service, owner-authentication enforcement, node admission runtime, secret-custody provider, backup executor, key rotation/revocation worker, prompt redaction pipeline or deployed compute network was found in the tracked tree. These controls are requirements, not implemented or effectiveness-tested controls.

### Privacy and classification boundary

| Information class | Examples | Mapping rule |
|---|---|---|
| Public/limited discovery | Network ID, public node ID, availability and deliberately exposed role metadata. | Publish only the minimum fields required for discovery; aliases are presentation labels, not proof. |
| Restricted owner/identity evidence | Owner principal proof, device binding, node admission evidence, delegation and recovery request. | Restrict to authorized management/recovery flows; do not expose raw proof to compute peers or public ledger by default. |
| Secret-bearing | Private keys, tokens, recovery phrase/material, signing credentials and protected backup credentials. | Never place in source, Task logs, public manifests, ordinary notifications or compute payloads. Storage/custody remains undecided. |
| Customer/task data | Prompts, input, intermediate activations and output. | A receiving node may see the stage data assigned to it; minimize, disclose and establish approved consent/retention before production use. |
| Security/operational audit | Owner changes, admission/denial, assignment, recovery and integrity decisions. | Preserve attribution/integrity; limit identity details and redact secrets. Retention/deletion remains owner/legal decision. |

### Open owner decisions and residual risk

| Decision | Current state | Why it remains open |
|---|---|---|
| Owner identity provider, proof, device binding and recovery authority | Unapproved. | A technology/provider choice would alter a fundamental security/identity contract. |
| Cryptographic profile, key purpose separation and custody provider | Unapproved. | Algorithm, hardware protection, backup/recovery and rotation policy are not selected. |
| Management backup location, encryption, integrity and recovery quorum | Unapproved; detailed package owned by WP-NET-CREATE-006. | No provider, custody model, recovery authority or restore drill is approved. |
| Node admission proof, replay protection, transport and operation protocol | Child-owned and not selected by this parent. | Requires downstream identity/transaction contracts and architecture review. |
| Intermediate-data disclosure, consent, retention, residency and cross-border transfer | Owner/legal decision pending. | Mapping records risk and required disclosure only; it does not select a legal basis or retention period. |
| Validator/Sybil/wallet/payout authority | Separate governance/identity/economic decisions remain open. | Compute membership cannot grant these independent powers. |

### Acceptance and QA traceability

| Acceptance | Trust/privacy map evidence | QA review cases | Downstream proof not supplied by this document |
|---|---|---|---|
| ACC-002 — owner/device/node separation | AST-002/003; TB-001/003; RISK-001. | QA-T02/T07. | WP-NET-CREATE-004 owner proof and WP-NET-CREATE-005 admission tests. |
| ACC-005 — owner management authority and protected state | AST-002/007/008; TB-001/007; RISK-001/005/007. | QA-T02/T06/T07. | Owner permission, custody, persistence and recovery controls in WP-NET-CREATE-004/006. |
| ACC-007 — owner-device-independent recovery | AST-007/008; TB-007/009; RISK-006. | QA-T06. | WP-NET-CREATE-006 backup integrity, authorized restore, reconciliation and recovery drill. |
| ACC-008 — compute/blockchain and trust/privacy separation | AST-006/009; TB-006/008; RISK-003/005/007. | QA-T07. | Distinct role/credential enforcement, peer-data disclosure and owner/legal decisions. |

**Conclusion:** the network-creation trust and privacy boundaries are mapped at specification level. The unresolved owner/security/legal decisions remain open; the product is not approved for production security or privacy assurance. This map is not a penetration test, code audit, legal opinion, security certification or proof of a deployed control.


## WP-NET-JOIN-001 — Existing-network admission and resource allocation — final mapping hand-back (2026-12-10)

**Mapping baseline:** live main at the start of this mapping pass: 3ab8898eb7b98372174aec535e9e15eca5ef85e7.
**Parent deliverable:** Production/Development/Tasks/WP-NET-JOIN-001/network-join-domain-baseline.md (OUT-001).
**Parent Task Status:** Production/Development/Tasks/WP-NET-JOIN-001/task-status.md.
**Scope:** existing-network admission only. Network creation remains owned by WP-NET-CREATE-001; shared principal/node/role identity contracts remain owned by WP-IDENTITY-001. This hand-back does not create, rename, merge or move child Task workspaces.

### 1. Source-to-parent-output mapping

| Source requirement / domain | Parent baseline location | Acceptance criteria | Evidence / boundary |
|---|---|---|---|
| Existing network entry through Network ID or invitation; discovery; seven ordered join steps (main-document §10) | §§5–6; invitation and authorization boundaries in §§9, 11–12 | ACC-001, ACC-002, ACC-005, ACC-008 | OUT-001 §5 preserves the seven source-defined steps. Invitation/discovery mechanisms are delegated; no token format, transport or cryptography is chosen. |
| Model/runtime review, local hardware preflight, capacity and ordered Pipeline Parallelism stage fit (source §10; accepted network-creation baseline) | §§3, 5, 7 and 13 | ACC-003 | Evidence classes, exact revision binding, stage-suitability and unknown/stale behavior are specified; no benchmark or runtime is claimed. |
| User controls CPU, GPU, RAM, VRAM and bandwidth contribution (source §10) | §8; state/change implications in §§6 and 10 | ACC-004, ACC-007 | Effective limits must respect explicit owner consent; thresholds, units and enforcement technology remain with WP-NET-JOIN-004 and owner-approved policy. |
| Owner approval and registration under the target Network ID (source §10; accepted identity/network baselines) | §§4, 6 and 9 | ACC-002, ACC-005, ACC-006 | Owner/delegate decision and technical node registration are distinct; active membership requires both. Compute membership grants no blockchain or validator authority. |
| Pause, voluntary exit and outstanding-work handling (source §10 and compute-network lifecycle requirements) | §§6, 10 and 12 | ACC-007, ACC-008 | New work must stop before drain/handoff/cancel; recovery and timing remain owned by WP-NET-JOIN-005 / WP-NET-JOIN-013. |
| Security, trust, privacy and cross-role separation (source §§14, 17, 28; identity baseline; Safety review) | §§3–4, 11–12 and 17 | ACC-002, ACC-006, ACC-008 | Proposed controls are separated from implemented controls; qualitative threat register added; no product control or test effectiveness is claimed. |

### 2. Canonical parent/child/leaf ownership

| Level | Canonical Task | Exclusive detailed responsibility | Parent hand-off / interface |
|---|---|---|---|
| Parent | WP-NET-JOIN-001 | Integrated domain journey, invariants, lifecycle, acceptance and cross-child boundaries. | OUT-001 plus this mapping record; no child implementation is absorbed into the parent. |
| Child | WP-NET-JOIN-002 | Invitation token and network discovery contract. | Consumes the source entry flow; owns disclosure-safe discovery and invitation semantics. |
| Leaf | WP-NET-JOIN-006 | Invitation issuance, scope and expiry. | Owns detailed invitation lifecycle; token format, cryptography and expiry values remain open until approved. |
| Leaf | WP-NET-JOIN-007 | Network discovery and invitation redemption. | Owns privacy-safe lookup and redemption/replay behavior; no private-network enumeration. |
| Child | WP-NET-JOIN-003 | Join preflight and hardware capability report. | Consumes accepted model/runtime requirements and node identity; owns capability-evidence/report contract. |
| Leaf | WP-NET-JOIN-008 | Candidate node identity and runtime preflight. | Owns candidate identity evidence and runtime compatibility detail; no identity-provider selection is made here. |
| Leaf | WP-NET-JOIN-009 | Bandwidth, resource fit and stage suitability report. | Owns measured/estimated capability semantics and ordered Pipeline Parallelism suitability detail; no performance guarantee. |
| Child | WP-NET-JOIN-004 | Resource quota, user limits and admission policy. | Consumes user consent and capability evidence; owns effective quota and enforcement contract. |
| Leaf | WP-NET-JOIN-010 | Resource quota semantics and enforcement points. | Owns units, scope, effective limits, local enforcement vs advisory behavior, and failure handling. |
| Leaf | WP-NET-JOIN-011 | Admission policy, user consent and limit-change flow. | Owns user consent, change/pause interactions and constraints on new/existing assignments. |
| Child | WP-NET-JOIN-005 | Owner approval, registration and voluntary exit. | Consumes verified candidate identity, request, preflight and user limits; owns owner decision and member lifecycle. |
| Leaf | WP-NET-JOIN-012 | Admission decision, node registration and activation transitions. | Owns authorized decision, idempotent registration and active-state boundary. |
| Leaf | WP-NET-JOIN-013 | Voluntary exit, pause and outstanding-work handoff. | Owns pause/exit/drain/handoff/cancel and recovery contracts. |

### 3. Cross-task contract and dependency boundaries

- WP-NET-CREATE-001 remains the producer of the existing Network ID, Network Owner relationship, network/model context and management-plane versus execution-data-plane boundary. WP-NET-JOIN-001 consumes those contracts; it does not recreate a network or redefine its identity.
- WP-IDENTITY-001 remains the producer of principal, owner, host/device, technical node identity, role identity, authorization and credential-purpose boundaries. This parent consumes those definitions and does not create a parallel identity provider or merge aliases with technical identity.
- The AI Compute Network remains separate from the Blockchain Network. Compute membership does not automatically grant Full Node, Validator, AI Task Verification, owner-management, wallet-signing or financial permissions.
- Direct parent prerequisites remain WP-INIT-002, WP-NET-CREATE-001 and WP-IDENTITY-001; the Task Status records the three direct prerequisite edges as validated. No prerequisite edge was changed by this mapping pass.
- The existing WBS registers WP-NET-JOIN-002..005 and leaves WP-NET-JOIN-006..013. Their detailed execution stays with those canonical owners; no new Task ID, child folder or duplicate report path is created.
- Child dependency contracts shown in the WBS remain explicit; children depend on the accepted parent baseline and WP-INIT-003 where specified. Parent-to-child roll-up is a Catalog/WBS ownership relationship, not an invented graph edge.
- WP-ARCH-020 and the Windows Build Manifest remain unchanged and open. This domain mapping does not choose a UI framework, runtime, API, database, transport or installer.

### 4. Acceptance-criterion traceability

| Parent criterion | Parent output location | QA design cases | Canonical downstream owner(s) |
|---|---|---|---|
| ACC-001 — complete seven-step join journey | §§5–6 | JN-001, JN-002 | WP-NET-JOIN-002..005 |
| ACC-002 — distinct principal/owner/node/network/invitation/alias identities | §§4.1, 9 | JN-003, JN-004 | WP-IDENTITY-001; WP-NET-JOIN-003/005 |
| ACC-003 — evidence-based preflight, compatibility and stage fit | §7 | JN-006..JN-010 | WP-NET-JOIN-003, WP-NET-JOIN-008/009 |
| ACC-004 — user-controlled and enforceable resource limits | §8 | JN-011..JN-013 | WP-NET-JOIN-004, WP-NET-JOIN-010/011 |
| ACC-005 — owner approval before active registration | §§6, 9 | JN-002, JN-014..JN-018, JN-022 | WP-NET-JOIN-005, WP-NET-JOIN-012 |
| ACC-006 — compute/blockchain role separation | §§3, 4.1, 11.2 | JN-005 | WP-IDENTITY-001 and blockchain role owners |
| ACC-007 — pause, voluntary exit and outstanding-work safety | §10 | JN-013, JN-021, JN-022 | WP-NET-JOIN-005, WP-NET-JOIN-013 |
| ACC-008 — trust/security/privacy/recovery boundary | §§11–12, 17 | JN-018..JN-023 | WP-NET-JOIN-002..005 and Safety/security owners |
| ACC-009 — complete parent/child/leaf ownership traceability | §14 and this hand-back | JN-024 | Project Mapping Engineer; canonical owners in current Catalog/WBS |

**Execution state of QA cases:** all 24 JN-* rows remain NOT RUN. They are deterministic future test specifications only. Repository Quality CI is not evidence that these product cases ran.

### 5. Output and evidence disposition

- OUT-001 is the substantive technology-neutral domain baseline at the path above, with the seven-step flow, domain contracts, qualitative threat assessment, open decisions and a 24-case QA matrix.
- OUT-002 is this final mapping hand-back in the existing Project Mapping Engineer security/trust/privacy task-report partition; no duplicate mapping document or new role report index is introduced.
- Source document remains read-only. Dependency graph, Task Catalog, WBS, Manifest, workflow files and shared identity/network contracts were not changed.
- The current main Quality workflow run 48492595075 was successful on its exact source SHA e6a4cdff1eb89068dc2f2401eb7488ca4613689d (74 tests, compileall, Manifest schema and both Graph Guard stages, zero errors/warnings). It predates this mapping commit and is not the final post-mapping GATE-007 run.
- No Windows Build, Publish, artifact, Runtime Smoke Test, join-service runtime, security-control test or JN-* execution is claimed.

### 6. Open hand-offs and final acceptance conditions

1. Each child Task must produce its own detailed output and executable implementation/tests where its type requires them; do not copy this parent baseline as a substitute.
2. Before implementation, resolve the owner-reserved decisions listed in OUT-001 §17 through their designated approval paths. The current mapping does not select or approve them.
3. Implementations must preserve the identity, resource-consent, active-membership, stage-fit, disclosure and exit invariants traced here.
4. Senior Engineer must complete the parent final integration review against ACC-001..ACC-009, verify the Task Status/role/Work Log evidence and run the final post-mapping Quality workflow on the exact final main SHA.
5. Parent graph status remains in_progress until that final review and exact-SHA validation pass; this mapping hand-back alone does not close WP-NET-JOIN-001.