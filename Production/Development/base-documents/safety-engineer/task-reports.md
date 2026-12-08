# Task Reports — Safety Engineer

Append one concise report for each completed task assigned to this baseline. Include task ID, review scope, assets/trust boundaries, scenarios, likelihood/impact, controls, evidence, residual risks, unresolved decisions, and acceptance result.

No task reports have been recorded yet.

## WP-INIT-001 — Safety Engineer report

- Scope: trust boundaries and sensitive assets across model acquisition, compute nodes, prompts/customer inputs, network management, wallet/key material, payment/escrow, private files, settlement and committee signatures.
- Threats mapped: Sybil, double-spending, impersonation, replay, malicious nodes, collusion, denial of service, network partition, conflicting transactions, invalid computation and owner-node failure.
- Control requirements: role identity separation, integrity checks, encrypted transport/storage, sandboxing, data minimization, server-side file authorization, backup/failover and auditable review.
- Evidence: source Sections 1.2, 6.2, 9, 14–19 and 21–29.
- Residual risks: compute nodes may observe intermediate model data; transport encryption alone is not end-to-end confidentiality; cryptography, custody, Sybil controls and retention remain open.
- Acceptance: proposed controls are not claimed implemented/effective; residual decisions are visible.
- Execution mode: same-assistant role-scoped pass; not independent agent execution.

## WP-INIT-001 — Quality and Testing Engineer report

- Scope: source coverage, acceptance traceability and static catalog/graph integrity.
- Evidence: 28 matching IDs (initial task plus 27 work packages); each graph object has exactly three required keys; all dependency refs resolve; no self-edge, duplicate edge or cycle; all 32 numbered sections are mapped.
- Test result: static structural validation passed. No app build, runtime suite or feature tests were available or claimed because WP-INIT-001 is planning-only and no app implementation was observed.
- Defects: no graph/catalog structural defect remained; source ambiguities are retained as open decisions.
- Acceptance: catalog and graph pass static criteria.
- Limitation: QA pass was done by the same assistant, not an independent agent instance.


## WP-INIT-002 — Safety Engineer report

- Scope: review the expanded task breakdown for asset ownership, role boundaries, trust transitions, privacy-sensitive data, security controls, abuse cases and recovery evidence.
- Assets/roles: model artifacts, prompts/customer inputs, intermediate distributed data, owner management state, node identities, role-specific keys, payments/escrow, private files, settlement records and committee evidence were considered.
- Threat/control work packages: identity and key separation; authorization; provenance/secure updates; sandboxing and prompt-injection boundaries; secure node communication; intermediate-data disclosure; private storage/download authorization; Sybil/conflict controls; signature/version binding; incident response and resilience exercises.
- Residual risks: transport encryption does not hide plaintext from participating compute nodes; storage/retention policy, cryptographic standards, key custody/recovery, randomness and Sybil mechanisms remain open pending approval.
- Evidence: source Sections 1.2, 6.2, 9–11, 14–19 and 21–29 cross-checked against the expanded work packages.
- Acceptance: proposed controls are not claimed implemented or effective; residual decisions and feature-specific security tests remain explicit.
- Execution mode: same-assistant role-scoped pass; not independent agent execution.

## WP-INIT-002 — Quality and Testing Engineer report

- Scope: static QA of the expanded catalog, graph, source traceability and task contract completeness.
- Results: 166 matching unique catalog/graph IDs; 27 domain baselines; 137 granular children; 236 valid direct edges; every graph object has exactly id/depends_on/status; every reference resolves; no self-dependency, duplicate edge or cycle; 166/166 nodes topologically visited; status vocabulary valid.
- Task-content review: child work packages include primary owner, task type, source, objective, scope, exclusions, required output, acceptance checks and direct prerequisites.
- Test result: static structure/traceability validation passed. No product build, UI test, runtime test or implementation test was run or claimed because WP-INIT-002 is planning-only.
- Defects/limitations: no graph structural defect remained; open source decisions are not accepted as resolved. QA was performed by the same assistant, not an independent agent instance.
- Acceptance: catalog and graph pass the defined static checks.


## WP-INIT-003 — Safety Engineer report
- Reviewed identity/key boundaries, node communications, intermediate AI data, prompt injection, private delivery, wallet, committee independence and settlement integrity.
- Cross-cutting and feature-specific security remain distinct; transport encryption is not described as hiding plaintext from compute nodes.
- Custody, Sybil mechanisms, cryptographic choices, retention and response authority remain open where unapproved.
- No control is claimed implemented/effective; this task decomposes requirements only.
- Same-assistant sequential role-scoped review; not independent agent execution.

## WP-INIT-003 — Quality and Testing Engineer report
- Static validation: 447 matching catalog/graph IDs; exact three-key task nodes; 1,077 edges; all refs/statuses valid; no self/duplicate edge or cycle; 447/447 topological traversal.
- 137/137 parents map to 280 leaves; every leaf has required contract fields; 3 init tasks done and 444 other tasks not_started.
- All changed paths remain under Production/Development; no deletions; source and prior task histories preserved.
- No product build/runtime/feature test or independent QA was performed or claimed.


## WP-MODEL-001 — Model source, artifact and licence trust-boundary safety review

**Review date:** 2026-12-08  
**Role:** Safety Engineer — single normal activation  
**Baseline reviewed:** Model Catalogue Domain Baseline v0.1.0-draft in the canonical Project Structure Engineer task report  
**Review status:** Design-level security assessment completed; no product security control is claimed implemented or tested. This review does not approve any model, source allowlist, cryptographic profile, licence, runtime or legal policy.

### 1. Scope and evidence basis

This review assesses the model catalogue's source trust, provenance, immutable revision, artifact integrity/authenticity, licence-use and distributed-node boundaries. It covers the threats and requirements relevant to WP-MODEL-001 and its direct children. It does not replace the implementation security work in child tasks or the broader compute-network security architecture.

Read-only source sections reviewed: main-document §§1.2, 4, 4.1, 5, 9.1–9.3, 10, 14.1–14.3, 17.1–17.3, 28.1–28.5, 29 and 31.1. Task evidence reviewed: WP-MODEL-001 Task Status and Feasibility report; Task Catalog entry; model EWB child boundaries WP-MODEL-002..006 and WP-MODEL-007..016; Windows product manifest; Senior Engineer fixed safety registry; Safety Engineer instruction; the five canonical overall-vision documents; existing Safety Engineer report history and this task's provisioned Safety Work Log.

Evidence limitations:
- The repository contains planning/specification material for this scope, not an implemented model acquisition or verification pipeline.
- No real model artifact, signed manifest, production source allowlist, key registry, inference runtime, node cache or production device was available for security testing.
- No penetration test, malicious-artifact test, fuzzing, malware scan, runtime sandbox test, cryptographic validation or legal review was run.
- Risks below are design-level attack scenarios and failure modes, not confirmed incidents or discovered product-code vulnerabilities.
- Controls are classified as required/proposed unless separately evidenced as implemented. A passing repository quality workflow validates repository records and tools; it is not evidence that product security controls work.

### 2. Assets, actors and privileges

**Security-relevant assets**

1. Model weights, shards, adapters and all other executable or runtime-consumed artifacts.
2. Model configuration, tokenizer files, custom operators, associated code and package metadata.
3. Model identity, publisher claims, official repository identity, immutable revision references and redirect history.
4. Artifact manifests, expected sizes, digests, signatures, signer identities and trust/key metadata.
5. Exact-version licence texts, notices, review records, usage restrictions and eligibility decisions.
6. Temporary download files, verified local artifacts, quarantine material, node caches and distributed copies.
7. Model manifests and partition maps controlled by the Network Owner, together with the provenance and audit records needed to reproduce a model selection.
8. Compute-node identities and authorization state relevant to accepting, retaining or executing transferred model artifacts.
9. Customer prompts and intermediate model data that may cross compute-node boundaries. This is an adjacent system privacy asset: it is not a model-artifact asset, but it affects the safety and eligibility claims displayed for distributed use.
10. Logs and diagnostics. They must preserve provenance and security decisions without unnecessarily recording customer prompts, private data, credentials, signing secrets or full model bytes.

**Actors and authority boundaries**

| Actor/component | Relevant authority or exposure | Security concern |
|---|---|---|
| Model publisher and maintainers | Publish metadata, revisions, artifacts and licence terms | Publisher claims may be stale, compromised, misleading or inconsistent across artifacts |
| Official repository or approved source host | Hosts metadata and model artifacts; may use mirrors/CDNs | Repository or delivery infrastructure can be compromised or redirected |
| Discovery/catalogue source | Supplies discovery metadata and links | Discovery is not equivalent to approval or authenticity |
| Application and acquisition adapter | Requests, downloads and stages artifacts | Can follow hostile redirects, accept mutable revisions or expose unsafe files to parsers |
| Integrity/authenticity verifier | Compares artifact evidence and trust statements | A weak or untrusted expected digest/key can create false assurance |
| Local user / Network Owner | Selects models, manages manifests and authorizes node participation | Owner authority must not silently override integrity, licence or security gates |
| Compute-node operator | Receives or caches artifacts and executes assigned model segments | May retain, inspect, replace or redistribute material outside the intended policy |
| Local or distributed inference runtime | Parses and loads model artifacts and configuration | Malformed files or untrusted custom code can attack the execution environment |
| Licence/security reviewer | Assesses evidence and records restrictions/residual risk | Review scope and approval must be explicit, attributable and revision-specific |
| Attacker or compromised intermediary | May control a repository, host, redirect, cache, node or dependency | Can substitute files/metadata, exploit parsers, replay stale material or exfiltrate data |

Approval to publish or host a model is not approval to use it. A compute node's participation in the AI compute network does not grant blockchain-validator privileges; the AI compute and blockchain networks and their roles remain separate.

### 3. Trust boundaries and data flow

| Boundary | Data/control crossing it | Required security meaning |
|---|---|---|
| TB-01 Publisher → discovery/approved-source registry | Publisher identity, repository identity, version claims, licence references | Discovery claims must be distinguished from explicit source approval |
| TB-02 Source host/CDN/redirect chain → acquisition adapter | Metadata, manifests, artifact bytes, redirect responses | The final origin and exact revision must remain inside the approved-source decision |
| TB-03 Download staging → verifier/quarantine → verified local store | Partial bytes, complete artifacts, manifest and integrity evidence | Incomplete or untrusted material must not become loadable or cache-approved |
| TB-04 Integrity evidence → authenticity/trust decision | Digest values, signature statements, signer identity and trust-root references | Byte equality is not publisher authenticity; signing-key trust is a separate decision |
| TB-05 Verified artifact store → parser/runtime | Model, configuration, tokenizer, custom operators and runtime inputs | A verified download is still untrusted input to a parser/runtime unless the relevant execution boundary is enforced |
| TB-06 Local owner → distributed compute nodes | Model manifest, partition assignment, artifacts/weights, update and cache instructions | Transfer, cache and execution require separate authorization and licence eligibility |
| TB-07 Licence evidence → eligibility gate → user/node operation | Exact-version terms and context-specific decisions | No permission is inferred from a different usage context or from mere download availability |
| TB-08 Compute node ↔ compute node / runtime data flow | Intermediate activations and other task data | Participating nodes may see intermediate plaintext; transport encryption alone does not remove this exposure |

The model catalogue must preserve these boundaries in its domain records and user-facing eligibility states. A single “verified” or “compatible” flag must not merge source approval, artifact integrity, publisher authenticity, licence permission and runtime compatibility into one assurance claim.

### 4. Threat scenarios and likelihood/impact assessment

Likelihood ratings are qualitative and deliberately not numerical. “Unknown” means this repository snapshot provides no field data or tested control from which to estimate frequency. “Plausible” means the attack path follows directly from mutable sources, distributed files or untrusted input handling; it does not assert an incident occurred. Impact is assessed separately and reflects the consequences if the scenario succeeds.

| Scenario | Likelihood / uncertainty | Impact if successful | Assessment |
|---|---|---|---|
| Malicious or substituted model artifact is accepted from a compromised or misleading source | Unknown; depends on source approval and independent artifact verification, neither implemented for this product scope | Critical: hostile weights, code or configuration may be loaded locally or copied to many nodes | Critical supply-chain risk; source identity and byte integrity alone are insufficient without trusted authenticity evidence |
| Mutable tag, branch or “latest” pointer resolves to a different revision between discovery, download and execution | Plausible when immutable revision pinning is absent | High: reproducibility, licence applicability and model behavior can change silently | Exact immutable revision must be bound to metadata, manifest, every artifact and node transfer |
| Redirect, mirror, DNS or repository-account compromise sends acquisition to an unapproved host | Unknown; depends on host and redirect behavior | High to critical: attacker-controlled files or metadata may enter the trusted catalogue | Redirect history and final origin need explicit validation; cross-origin fallback must not be silent |
| Expected digest is supplied by the same compromised channel as the artifact, or is not bound to a trusted publisher statement | Plausible as a design failure if digest presence is treated as authenticity | Critical: a malicious artifact can match an attacker-controlled digest | A locally calculated hash or same-channel checksum proves neither publisher identity nor authorization |
| Signing key is compromised, misbound, expired or accepted from an unapproved trust root | Unknown; signing architecture and key lifecycle have not been selected | Critical: false publisher-authenticity claims may pass a future verifier | Trust-root approval, key identity, lifecycle, revocation and signature policy remain owner/security decisions |
| Interrupted download, mixed shards, stale cache or replay produces an incomplete or revision-mixed model | Plausible under unreliable transfers or non-atomic caching | High: corrupted or substituted model may be loaded; failures can affect many nodes | Manifest completeness, per-artifact revision binding and atomic quarantine/promotion are required |
| Malformed model/configuration/package exploits parser, deserializer or custom operator loading | Unknown; runtime and supported formats are not selected | Critical: code execution, privilege abuse, data theft or host compromise are possible depending on loader behavior | A valid digest does not make a file safe; parser and runtime isolation are implementation requirements |
| Model metadata is poisoned (capability, size, context length, source or compatibility claims) | Unknown; publisher/repository data is not independently measured | Medium to high: resource exhaustion, failed jobs, misleading compatibility and unsafe scheduling | Publisher claims, repository observations, local measurements and benchmark results must remain separate |
| Licence terms apply differently to weights, code, adapters or deployment contexts, but a family-wide or download-only assumption is used | Unknown without an exact selected revision and competent review | High: unauthorized commercial service, redistribution, node transfer, caching or user download | Each artifact/version and each use context requires explicit evidence and review |
| Compute-node transfer or caching exceeds the exact licence or intended retention/authorization boundary | Unknown; no actual node-distribution policy or cache implementation was tested | High: unauthorized copies, persistent exposure, policy/legal breach or exfiltration | Node transfer and cache retention must be independent eligibility/authorization decisions |
| A node or cache changes an artifact after initial verification or replays an old approved revision | Plausible in a distributed environment if verification occurs only once | High: a node may execute a file different from the owner's approved manifest | Verification must be tied to the exact artifact at the point of use/transfer as well as acquisition |
| Model inputs or intermediate activations are exposed to participating nodes | Structurally possible by the source-defined distributed execution flow when plaintext intermediates are sent to nodes | High for sensitive prompts or customer data; impact depends on input sensitivity and node trust | The source explicitly says transport encryption does not hide plaintext from participating compute nodes |
| Source or network outage prevents retrieval/revocation/update | Unknown; availability evidence is absent | Medium to high: unavailable models, delayed updates or stale copies | Availability and revocation behavior need explicit status, audit and recovery decisions |

No likelihood claim above is based on measured incident frequency. The exact runtime, source host, storage, signature scheme, node trust model, retention policy and legal terms are not yet selected. Consequently, no residual risk can be closed by this report alone.

### 5. Required preventive controls (proposed, not implemented)

1. **Explicit source approval:** Maintain a reviewed allowlist/registry entry for publisher identity, canonical origin and permitted repository. Discovery metadata alone cannot approve a source.
2. **Immutable revision binding:** Resolve mutable references to an immutable revision and bind that identifier to catalogue data, manifest, artefact records, licence evidence, cache keys and distributed-node assignment.
3. **Redirect enforcement:** Record requested and final URIs and every redirect. Reject a redirect that leaves the approved-origin boundary unless the destination has an explicit, reviewed approval. No silent mirror or host fallback.
4. **Independent integrity/authenticity evidence:** Bind each expected digest to the exact artifact and revision. Establish the trust source for that digest separately. If signatures are used, signer identity and trust root must be approved; no algorithm or key policy is selected by this review.
5. **Complete artifact manifest:** Record every required shard/file, role and expected size. Do not mix artifacts from different revisions. Reject unexpected, missing, truncated or extra content.
6. **Quarantine before promotion:** Download into a non-executable staging/quarantine area. Only a fully received and verified artifact can be promoted to the approved model store. Verification failure must not leave a loadable cache entry.
7. **Safe parsing and execution:** Treat model files, metadata, archives, tokenizers and custom operators as untrusted input. Validate paths/types/sizes, prevent archive/path traversal, apply resource limits and isolate parsing/loading. Do not automatically execute unapproved model-provided code.
8. **Separate node authorization:** Before transfer/cache/load on a node, verify the exact revision and node's authorization and the relevant context-specific licence/eligibility decision. Do not assume owner's local permission covers node copies.
9. **Least privilege and secret separation:** Acquisition, verification, storage, model loading and network management should not share unnecessary privileges. Public verification keys and private signing/owner secrets must not be confused or logged.
10. **Evidence-based licence gating:** Unknown or conflicting licence terms block only the affected usage context but must never become allow by default. Display the exact restrictions and provenance of the decision.
11. **No unsupported privacy claim:** Explain that participating compute nodes may observe plaintext intermediate model data unless a separately approved and evidenced privacy technology changes that property.
12. **No implicit cache retention or export:** Node cache, user download, redistribution and commercial-service eligibility require distinct decisions. Retention period, deletion semantics and export authority remain open and must not be invented here.

Transport security remains necessary but cannot prove publisher authenticity, validate the artifact itself or hide plaintext from a node that legitimately receives it.

### 6. Detection and audit requirements (proposed)

- Record model/revision/artifact IDs, requested and final source, redirect chain, observed revision, manifest completeness, size, digest/signature evidence references, validation outcome and timestamp.
- Preserve the exact failure reason for source mismatch, revision substitution, digest failure, untrusted signature/key, incomplete transfer, malformed artifact and licence/eligibility denial.
- Detect when a cached artifact's identity or bytes differ from the approved manifest; revalidate before use and after transfer to another node.
- Record approval, revocation and licence-review changes with actor, scope, timestamp and supporting evidence.
- Monitor repeated failures, unexpected origin changes, repeated hash/signature mismatches, abnormal artifact sizes, repeated retries and unexpected cache promotion.
- Avoid putting private prompts, intermediate activations, access tokens, private keys or full model files into routine logs. Diagnostic records should use bounded, access-controlled metadata.

These are future acceptance requirements. No monitoring pipeline or production audit coverage was inspected or claimed.

### 7. Containment, correction, rollback and recovery (proposed)

On an integrity/authenticity failure, source-origin violation, revision mismatch, malicious-file suspicion or licence-policy contradiction:

1. Stop promotion and execution of the affected artifact/revision.
2. Keep the failed material isolated in quarantine with a bounded diagnostic record; do not make it available to model loaders or node caches.
3. Stop additional transfers and mark the affected revision/context as blocked pending review.
4. Identify nodes and caches that received the same artifact/revision; request containment and re-verification under the approved incident authority.
5. Revoke or suspend the implicated source/revision approval when evidence supports doing so; do not revoke an entire publisher family without scope evidence.
6. Remove or isolate affected cache copies according to an approved retention and evidence-preservation policy.
7. Roll back only to a separately verified, immutable, still-eligible prior revision. Never fall back to a floating “latest” reference or an unverified local cache.
8. Record scope, affected nodes, evidence, decisions, recovery actions and residual risk. Re-enable only after the relevant owner/security/legal approval and verification gates pass.

Incident command authority, user notification, evidence retention, cache purge semantics and key-revocation procedures remain unresolved approvals. The steps above state the required safe direction, not an implemented incident-response capability.

### 8. Separate licence and privacy risks

A source-verified artifact may still be prohibited for one or more use contexts. The security review therefore preserves separate outcomes for local inference, commercial service, redistribution, transfer to compute nodes, node caching and user download. A local-use permission does not imply network distribution permission; a download permission does not imply commercial or redistribution permission.

For distributed execution, participating nodes receive model segments and may also receive intermediate activations. The product source explicitly warns that transport encryption alone does not prevent participating nodes from seeing plaintext intermediate data. Users must not be shown a stronger confidentiality guarantee than the system has evidence to provide. Advanced confidential-computing options remain future research/open decisions, not current guarantees.

The present task does not decide the legality of any particular model or the permitted retention period for node copies. These require the exact model/version, artifact-specific licence text, applicable terms, review authority and explicit ownership in WP-MODEL-005, WP-MODEL-013 and WP-MODEL-014.

### 9. Residual risks, owners and closure evidence

| Residual risk / open decision | Current owner boundary | Evidence required for closure |
|---|---|---|
| Which publishers/origins are approved and how redirects/mirrors are governed | WP-MODEL-003 / WP-MODEL-009 and explicit source-approval owner | Approved origin record, review evidence, redirect policy and negative tests |
| Digest/signature scheme, trusted key roots, key lifecycle/revocation | Security/owner decision; WP-MODEL-011 / WP-MODEL-012 | Approved cryptographic profile, trust-root/key lifecycle record, test vectors and tamper/replay tests |
| Artifact parser/runtime isolation and custom-code handling | Runtime/security implementation tasks following WP-ARCH-020 | Selected runtime, sandbox/least-privilege design, malformed-file tests, execution isolation evidence |
| Manifest completeness, interrupted downloads and quarantine implementation | WP-MODEL-004 / WP-MODEL-012 | Per-artifact manifest validation, partial-transfer, corruption, shard-mix and recovery tests |
| Exact-version licence and separate usage permissions | WP-MODEL-005 / WP-MODEL-013 / WP-MODEL-014 with competent legal/owner review | Exact version/artifact licence source, dated review, written usage-context decision and negative eligibility tests |
| Node-transfer authorization and cache retention/deletion policy | Compute-network ownership/security tasks and WP-MODEL-014 | Node-specific authorization, retention/deletion policy, audit evidence and cache purge/revocation tests |
| Prompt/intermediate-data confidentiality in distributed Pipeline Parallelism | Compute-network security/privacy tasks, not the model catalogue alone | Data-flow review, user disclosure, data minimization and any separately approved confidential-compute evidence |
| Incident response, revocation and recovery authority | Safety/security governance and explicit owner decision | Named authority, documented response process, exercise, rollback and recovery evidence |
| Supported model families, modalities, smallest partition unit and maximum nodes | WP-ARCH-020 and the open AI-architecture decisions in source §31.1 | Owner-approved decision record and representative runtime/benchmark evidence |

### 10. Safety Engineer acceptance and hand-off

**SAF-01..SAF-07: PASS** for the design-level assessment scope:
- assets, actors, privileges and trust/data boundaries are identified;
- realistic source, redirect, revision, artifact, parser, cache, licence and distributed-data scenarios are recorded;
- likelihood and impact are assessed separately with uncertainty made explicit;
- preventive requirements are distinguished from existing controls;
- detection, containment, quarantine, rollback and recovery requirements are stated;
- control effectiveness is not claimed without implementation evidence;
- residual risks, open decisions and owning tasks are recorded.

**SAF-T01..SAF-T05: PASS**:
- source and acquisition trust boundaries are mapped;
- artifact tampering, redirect abuse, interrupted download, revision substitution and parser/runtime risks are assessed;
- provenance, digest and authenticity evidence are distinguished;
- licence risk is evaluated separately for all six usage contexts;
- cryptographic, source-approval, model-selection and legal decisions remain open with owners/evidence.

**GATE-002 PASS** as a task-scoped, evidence-based security review of the proposed domain contract. It does not mean that security controls are implemented, penetration-tested or effective in a running product.

The review supports ACC-003, ACC-004 and the security/privacy aspects of ACC-006. ACC-005 remains pending for concrete exact-version legal/governance evidence; no model has been selected. Final Project Mapping and overall acceptance remain outstanding. The Task Status must remain in_progress.

The Project Mapping Engineer is the next and final normal specialist role. The Safety report and this role's Work Log are append-only task evidence; the read-only product source, dependency graph, task catalog, Windows manifest and product source code are unchanged.
