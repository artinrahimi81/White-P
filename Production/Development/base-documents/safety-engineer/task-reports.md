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


## WP-AI-LOCAL-001 — Local model execution security and safety review (OUT-002)

**Task:** WP-AI-LOCAL-001 — Local model compatibility, installation and inference  
**Role:** Safety Engineer — one normal role-scoped activation; same-assistant sequential review, not an independent Agent execution  
**Review baseline:** OUT-001 local execution domain baseline at main commit 0babc6517b5f58ba1e8ec1ed67c0e20969942445; accepted WP-MODEL-001 model provenance/licence boundary; source §§2, 5.1–5.3 and 29; current Windows Build Manifest  
**Status:** completed design-level risk assessment. This report does not claim that a security control is deployed, effective in a running application, penetration-tested, or legally approved.

### 1. Review scope and evidence limits

This review covers only the Windows-host-local model path: catalogue selection, source retrieval, artifact staging and verification, cache activation, hardware/runtime preflight, model loading, local inference, conversation/session handling, diagnostics, and failure recovery.

The review preserves the existing domain boundaries:

- Local inference is performed on the user's own Windows host. It does not need an AI Compute Network, volunteer compute nodes, or blockchain participation.
- The AI Compute Network and Blockchain Network remain distinct systems. A local inference failure must not silently route prompts, context, intermediate data or outputs to either network.
- Model source trust, exact-revision provenance, byte integrity, publisher authenticity, licence eligibility, host compatibility and runtime readiness are separate gates.
- The product source and current manifest do not establish an approved Windows target or runtime. The manifest remains pending decision under WP-ARCH-020.
- The product repository evidence reviewed for this task is specification, task records, role baselines and CI. No operational local inference service, downloader, verifier, runtime, executable or deployed isolation control has been demonstrated.

This is a threat and control-requirement assessment, not a vulnerability scan or penetration test. The likelihood and impact labels below are qualitative design-time judgments, not measured incident probabilities or an approved enterprise risk score. There is no observed product exploit to report. Proposed controls are expressly distinguished from implemented controls.

### 2. Assets, actors and trust boundaries

#### 2.1 Assets and security interests

| Asset ID | Asset | Security interest |
|---|---|---|
| LOC-A01 | Model identity, immutable revision and artifact manifest | Prevent substitution, ambiguity or accidental use of the wrong revision |
| LOC-A02 | Source identity, origin, redirect history and provenance evidence | Prevent unapproved origins from being treated as trusted |
| LOC-A03 | Retrieved model files, staging files and verified cache | Preserve integrity, authenticity evidence, availability and safe activation |
| LOC-A04 | Licence text and exact-revision usage assessment | Prevent unsupported permission or distribution claims |
| LOC-A05 | CPU/GPU, RAM/VRAM, storage, driver and runtime observations | Preserve correctness and freshness of compatibility decisions |
| LOC-A06 | Runtime process/state, loaded model and reserved resources | Contain crashes, untrusted artifact behavior and resource exhaustion |
| LOC-A07 | Prompts, messages, context, partial output and completed output | Preserve confidentiality, session isolation and accurate completion state |
| LOC-A08 | Local session identifiers, history and user-visible model configuration | Prevent cross-session/user access and unauthorized mutation |
| LOC-A09 | Diagnostics, crash details and operational metadata | Avoid disclosure of prompts, secrets, private paths or sensitive content |
| LOC-A10 | Application integrity and user control over local inference | Prevent silent remote fallback, unauthorized execution or misleading security state |

#### 2.2 Actors and trust assumptions

Relevant actors include the local application user; the application and its future local services; the Windows operating system and hardware/driver stack; the selected inference runtime and its dependencies; model publishers and repository operators; mirrors, redirects and network intermediaries; local processes or other accounts on the same host; and a potentially malicious, compromised or malformed model artifact.

The design must not assume that a publisher claim is independently verified, that a repository observation proves the bytes received, that a digest proves publisher identity, that a compatible hardware result proves model performance, or that a successful load proves licence eligibility.

The Windows host and a user's local administrator/operating-system environment are outside the protection guarantees established by this parent task. Their residual risks must be stated rather than hidden behind the term “local”.

#### 2.3 Trust boundaries and required data flows

1. **Public or approved model source → acquisition component:** repository metadata, revision references, redirects and artifact bytes are untrusted inputs until checked against an approved-source policy.
2. **Temporary staging → verified cache:** a strict promotion boundary. Partial, corrupt, incomplete, unauthenticated or revision-mismatched content must never become loadable.
3. **Application services → inference runtime:** model files and runtime inputs cross a software boundary. Provider-specific parsers, native libraries and runtime behavior are not trusted merely because the package is downloadable.
4. **Host probes → compatibility decision:** observed values must retain source, unit, time and confidence. Missing or stale measurements must not be silently converted into a pass.
5. **Local session store/runtime → UI and diagnostics:** private prompts, context, intermediate buffers and generated output must not leak into unrelated sessions, ordinary logs, telemetry or support records.
6. **Local inference → remote infrastructure:** there is no prompt/context/intermediate-data route to volunteer compute nodes or blockchain in local mode. Any separate network feature requires a separate, explicit and approved operation.
7. **Model licence evidence → intended operation:** local inference, commercial service, transfer to nodes, node caching, redistribution and user download are separate usage contexts. One permission cannot be inherited by another.

#### 2.4 Data classification

Prompts, messages, conversation context, private user inputs, generated private outputs and any user-supplied files used by a session should be treated as confidential local data. Session identifiers, local paths, filenames, account identifiers and detailed hardware fingerprints may also be sensitive metadata. Model weights may be public or access-restricted depending on the exact source and licence; they are not automatically public merely because they are downloadable. Provenance, licence and integrity evidence must be retained without exposing credentials or private keys.

### 3. Threat assessment

Likelihood and impact are assessed independently. “Confidence” describes the strength of the design-time assessment, not certainty that the event has occurred.

| ID | Threat scenario | Likelihood | Impact | Confidence | Required preventive and detective treatment |
|---|---|---|---|---|---|
| LOC-R01 | A source, mirror or redirect is substituted or leads to an unapproved origin | Medium | High | High | Require a versioned approved-origin policy; retain requested and final URIs and every redirect; reject an unknown origin; alert/audit source changes. The allowlist and adapter are child-owned; no approved list is claimed today. |
| LOC-R02 | A mutable tag, branch, display name or publisher label silently resolves to different model bytes | Medium | High | High | Bind catalogue, manifest, cache and session to an immutable revision and exact artifact inventory; recheck revision at retrieval and activation; reject unresolved mutable references. |
| LOC-R03 | An artifact is truncated, corrupted, incomplete, mismatched or replaced after verification | Medium | High | High | Verify each artifact against trusted revision-bound evidence; reconcile the complete manifest and byte sizes; separate staging from active cache; promote atomically; quarantine rejected material; detect mismatch before load. |
| LOC-R04 | A digest is treated as proof of publisher authenticity, or a compromised publisher/signing path supplies malicious but internally consistent content | Low–Medium | Critical | Medium | Keep provenance, integrity and authenticity as distinct acceptance gates; define trusted signer/source evidence, key lifecycle and revocation only through approved security decisions; fail closed when trust is unknown. A local hash alone is insufficient. |
| LOC-R05 | A malformed model/configuration or provider-specific parser triggers unsafe runtime behavior or code execution | Medium | Critical | Medium | Treat model files and metadata as untrusted; constrain parsing and runtime privileges; isolate the runtime where an approved platform permits it; restrict filesystem/network access; test malformed inputs and crash containment. Isolation technology remains undecided. |
| LOC-R06 | A runtime or native dependency is compromised, unpinned or incompatible with the selected model/driver | Medium | High | Medium | Select only after WP-ARCH-020 owner approval; pin and review runtime/dependency versions; verify the exact supported format and driver matrix; reject unsupported combinations; provide controlled update/rollback. No runtime is selected or validated here. |
| LOC-R07 | Prompts, context, generated output, secrets or private paths leak through logs, crash reports, telemetry or an implicit remote fallback | Medium | High | High | Keep local data on the host for local mode; do not silently fail over to network compute; redact prompts, context, secrets and private payloads from diagnostics; make any future telemetry an explicit approved policy. No deployed egress or redaction control is evidenced. |
| LOC-R08 | Another local process/account accesses cached models, session data or temporary files through weak storage permissions or predictable paths | Medium | High | Medium | Define user-scoped storage ownership and restrictive OS access controls; avoid shared writable cache locations; protect temporary files; review path/reparse-point handling; decide encryption-at-rest and recovery policy explicitly. These controls are not yet implemented or approved. |
| LOC-R09 | Large, malicious or misleading metadata causes disk exhaustion, memory exhaustion, excessive concurrency or unstable inference | Medium–High | High | High | Preflight available storage and memory against exact revision requirements; use bounded transfer and resource reservations; define quotas and concurrency limits; make unavailable/stale values explicit; cancel safely and release resources. Numerical limits remain child/benchmark decisions. |
| LOC-R10 | A time-of-check/time-of-use race, concurrent install, cleanup or unload changes an artifact while a session is using it | Medium | High | Medium | Pin immutable artifact identity per session; use atomic cache activation, explicit references/leases and guarded lifecycle transitions; never evict a model referenced by an active load/session; verify consistency before and after critical transitions. |
| LOC-R11 | Stale or inaccurate hardware/driver observations produce a false compatibility pass or a later load failure | Medium | High | High | Record probe method, value, unit, time and confidence; invalidate/recheck material changes; refuse a pass for mandatory unknown/stale data; separate minimum-resource compatibility from benchmarked performance. The source's 20% margin remains provisional. |
| LOC-R12 | A failed load, cancellation or runtime crash leaves partial artifacts, reserved memory, inconsistent session state or a misleading final response | Medium | High | High | Specify explicit state transitions and cancellation acknowledgement; release reservations; keep partial output distinct from completed output; preserve a verified prior version; provide safe retry and quarantine. These behaviors require later implementation tests. |
| LOC-R13 | Model or generated output is later treated as a trusted instruction by a future tool/file integration | Low–Medium | High | Medium | Treat model outputs and model-provided metadata as untrusted data; do not auto-execute generated commands/scripts or grant file/network actions without a separately designed authorization boundary and user confirmation. No tool-execution feature is claimed by this Task. |
| LOC-R14 | A local-use permission is incorrectly inferred from “open”, downloadable, or a different usage context | Medium | High | High | Require exact-version/artifact-scoped licence assessment for local inference; preserve unknown/restricted states; do not infer commercial, redistribution, node-transfer or caching rights. Legal interpretation remains with the owning review/approval process. |

The most consequential design risks are untrusted artifact/runtime handling, false source/authenticity assumptions, leakage of private local session data, and resource exhaustion. The risk ratings do not prove that these threats are present in an existing executable; they identify the controls that later implementation and acceptance must demonstrate.

### 4. Preventive, detective and recovery requirements

#### 4.1 Preventive requirements

- Approved-source identity and immutable revision must be established before retrieval can be accepted.
- The artifact manifest must be complete and tied to the exact revision. Every artifact requiring integrity/authenticity evidence must pass its own gate.
- No artifact may become active while transfer, verification, licence assessment or required compatibility evidence is incomplete.
- Staging and active cache must be separate. Activation must be atomic, and cache operations must not alter content pinned by a loaded model/session.
- Local prompts, context, intermediates and outputs must remain on the host in local mode. A resource/runtime failure must return a local failure state, not silently use remote compute.
- Diagnostic interfaces must use redacted, structured reasons. Prompts, private outputs, credentials, recovery material and sensitive file contents must not be copied into ordinary logs.
- The runtime must receive only the access and resources required by the approved execution design. Exact process isolation, filesystem permissions, network policy and resource quotas remain unselected.
- Compatibility decisions must be derived from an identified model revision and a sufficiently current host snapshot. Missing mandatory data must block a compatibility pass.
- Each session must bind to one exact revision and must not cross-read another session's state.
- Licence eligibility must be evaluated for the exact revision, artifact scope and intended use; it is not a side effect of a technical download or hash match.

#### 4.2 Detection and audit requirements

The implementation should create structured, inspectable events for origin/revision changes; manifest mismatches; failed or unavailable integrity/authenticity evidence; licence status changes; stale or unavailable hardware probes; compatibility outcome and reasons; transfer interruption/cancellation; cache promotion/quarantine/eviction; runtime load/unload/failure; cancellation acknowledgement; and session completion.

Audit records must be sufficient to correlate an event with the model revision, artifact, session or operation without storing prompt bodies, secrets or private output. A log entry is not itself proof that a security control worked.

#### 4.3 Containment, correction and recovery requirements

- Reject and quarantine untrusted, incomplete, mismatched or corrupt artifacts; never load them as a fallback.
- Preserve the last known verified revision while a new version is being acquired or reviewed.
- A failed or cancelled transfer must leave no loadable partial artifact.
- A failed load/runtime operation must release reservations and preserve unrelated application/session state.
- Runtime recovery must not reuse stale or corrupted buffers as if they were valid output.
- A failed or cancelled response must remain visibly distinct from a completed answer.
- Cache cleanup must protect active sessions and pinned revisions; eviction must be auditable.
- If trust evidence or compatibility data changes, invalidate the affected readiness result and require a new review/preflight.
- Recovery must not silently switch to another model revision, runtime provider, repository origin, remote service or compute network.

### 5. Control status: implemented versus proposed

| Control area | Evidence observed for this Task | Status |
|---|---|---|
| Host-local versus compute/blockchain boundary | Defined in the OUT-001 domain baseline and read-only source | Specified; not runtime-tested |
| Exact revision and origin evidence | Defined in accepted WP-MODEL-001 baseline and consumed by OUT-001 | Contract/design evidence; no live source allowlist demonstrated |
| Artifact integrity/authenticity separation | Required by WP-MODEL-001 and OUT-001 | Specified; no verifier or trust root demonstrated |
| Fail-closed installation/cache activation | Requirements and failure states documented in OUT-001 | Proposed; no installer/cache implementation demonstrated |
| Hardware inventory and compatibility evidence | Dimensions and decision semantics defined in OUT-001 | Specified; no Windows probes or hardware test performed |
| Runtime isolation and resource containment | Risk and required boundaries documented here | Proposed; no runtime or isolation control demonstrated |
| Prompt/session confidentiality and log redaction | Local-data boundary and requirements documented here | Proposed; no running product or telemetry test demonstrated |
| Session ordering, cancellation and output-state integrity | Lifecycle expectations documented in OUT-001 | Specified; no session service or inference runtime demonstrated |
| Repository integrity and task record quality | Exact-main CI run 48031881727 passed on OUT-001 commit; correction validation run 48032965947 passed on its exact commit | Repository-level CI evidence only; not application security validation |
| Windows executable, model download and inference runtime | Manifest is pending decision; no corresponding product runtime evidence was reviewed | Not demonstrated |

No implemented product security control is credited based solely on a design requirement, Work Log, static report or successful repository quality workflow.

### 6. Failure cases and safe outcomes

| Failure case | Required safe outcome | Evidence needed from implementation children |
|---|---|---|
| Unknown origin or unapproved redirect | Reject retrieval; preserve source/redirect evidence | Approved-origin decision, adapter tests, redirect rejection tests |
| Mutable or unresolved revision | Keep revision unverified; do not activate | Immutable revision and artifact identity tests |
| Missing/inconsistent manifest item | Do not promote the artifact set | Manifest completeness and consistency tests |
| Missing/untrusted digest or authenticity evidence | Keep artifact inactive and isolated | Exact-revision verifier tests and trust-source evidence |
| Local-use licence unknown/restricted | Prevent the affected operation; do not imply approval | Exact-version assessment and policy enforcement evidence |
| Missing/stale hardware input | Evaluation is incomplete; no compatibility pass | Probe freshness and unavailable-sensor tests |
| Mandatory resource below minimum | Not Compatible; block load | Deterministic threshold tests using versioned inputs |
| Minimum met but provisional headroom absent | Compatible with Performance Warning; no performance guarantee | Boundary tests and benchmark calibration evidence |
| Storage/memory exhausted | Stop safely; no partial activation; release acquired resources | Disk/memory pressure and cleanup/retry tests |
| Runtime unsupported or load fails | Fail closed; preserve session integrity and report an actionable reason | Adapter/lifecycle and failure-containment tests |
| Cancellation or runtime interruption | Acknowledge stop or report timeout/failure; partial output is not final | Cancellation, duplicate-retry and partial-response tests |
| Diagnostics generated after failure | Redact sensitive payloads and secrets | Automated redaction tests and reviewed crash/log examples |

### 7. Residual risk and owner/child dependencies

The following residual risks remain open. Their presence does not block this generic safety baseline, but they prevent a claim that the Windows product is secure or ready for release.

| Residual risk or decision | Required owner/evidence path |
|---|---|
| Windows target, framework and product/runtime approval | WP-ARCH-020 and explicit owner approval; preserve manifest pending_decision until approved |
| Exact source allowlist, publisher identity and acquisition adapter | WP-MODEL-003, WP-MODEL-009 and WP-MODEL-010 |
| Digest/signature choice, signer trust roots, key lifecycle and authenticity evidence | Security/cryptographic decision owner; WP-MODEL-004 and WP-MODEL-011/012 |
| Version-specific licence interpretation and local/commercial/distribution eligibility | WP-MODEL-005, WP-MODEL-013 and WP-MODEL-014 with competent reviewer/owner evidence |
| Hardware probe trust, normalization and snapshot freshness | WP-AI-LOCAL-002, WP-AI-LOCAL-007 and WP-AI-LOCAL-008 |
| Provisional 20% margin and benchmark-derived compatibility claims | WP-AI-LOCAL-003, WP-AI-LOCAL-009 and WP-AI-LOCAL-010 |
| Transfer, verification, atomic activation, cache quota and recovery | WP-AI-LOCAL-004 and WP-AI-LOCAL-011/012/013 |
| Runtime isolation, process permissions, memory reservation and failure containment | WP-AI-LOCAL-005 and WP-AI-LOCAL-014/015/016 |
| Session retention, encryption-at-rest, backup, synchronization and telemetry policy | Relevant privacy/security owner decisions and WP-AI-LOCAL-006/017/018 |
| Local administrator, compromised OS/driver or physically compromised host | Explicit residual host-trust boundary; no guarantee is claimed against a fully compromised host |

No cryptographic algorithm, key custody design, source allowlist, licence conclusion, telemetry policy, data-retention duration, storage-encryption technology, sandbox technology or supported runtime is approved by this review. A decision requiring owner approval must remain open until supported by its own evidence.

### 8. Task-specific safety parameter results

- **SAF-01 — PASS:** Assets, actors, privileges, sensitive data and host/source/cache/runtime/session/remote trust boundaries are listed in Sections 2 and 3.
- **SAF-02 — PASS:** Realistic source substitution, revision substitution, artifact corruption, parser/runtime, privacy leakage, local cache access, resource exhaustion, race conditions, stale hardware, failure and licence misuse scenarios are assessed in Section 3.
- **SAF-03 — PASS:** Likelihood and impact are separately classified; confidence and uncertainty are explicit. Ratings are qualitative, not measured probabilities.
- **SAF-04 — PASS:** Preventive requirements are identified in Section 4.1 and mapped to owning child tasks.
- **SAF-05 — PASS:** Detection, quarantine, containment, correction, rollback and recovery requirements are identified in Sections 4.2–4.3 and 6.
- **SAF-06 — PASS at the design-assessment boundary:** Current evidence was inspected and proposed controls were distinguished from implemented/effective controls in Section 5. No product implementation or security effectiveness is claimed; penetration tests and runtime tests were not performed.
- **SAF-07 — PASS:** Residual risks, uncertainty, child owners and owner decisions are recorded in Section 7.

Task-specific parameters:

- **SAF-T01 — PASS:** Prompts, messages, session context, outputs and local model data are treated as host-local assets; local mode has no silent transfer to compute nodes or blockchain.
- **SAF-T02 — PASS:** Approved source, immutable revision, provenance, digest/integrity and publisher authenticity are separate gates; unknown or partial artifacts fail closed and cannot be activated.
- **SAF-T03 — PASS:** Download, storage, driver, runtime, memory, cancellation and inference failure outcomes are specified; diagnostics must not expose prompts, secrets or sensitive payloads.

### 9. GATE-002 result and hand-off

**GATE-002: PASS** as the task-scoped Safety Engineer design review of OUT-001 and the local execution domain. This result means the required assets, trust boundaries, threat scenarios, preventive/detective/recovery requirements, residual risks and unapproved decisions have been documented and distinguished from existing controls. It does not mean the product has implemented, deployed or proven those controls.

The review supports the safety/security dimensions of ACC-001, ACC-004, ACC-006 and ACC-007, and informs ACC-008 downstream mapping. Exact-version model-specific legal clearance is not granted by this report. Senior Engineer must still independently accept the Task and verify all eight acceptance criteria; Project Mapping Engineer remains the final specialist stage for OUT-003. The Task Status must remain in_progress.

The output is appended to the existing canonical Safety Engineer task-reports file. The read-only product source, dependency graph, task catalog, Windows manifest and product source code are unchanged. No model was downloaded or executed, no physical hardware was probed, no runtime or Build was run, and no product security test was performed.


## WP-AI-TASK-001 — Defined Task prompt and distributed-input safety review (OUT-002)

**Task:** WP-AI-TASK-001 — Defined Tasks authoring and prompt templating  
**Output:** OUT-002 — Safety Engineer review  
**Pinned revision:** `main` at `5dcf0a599f1b95949f6624f7c7fbc4f70b2e81ee`  
**Review state:** Created; final Project Mapping and independent Senior Engineer acceptance remain pending  
**Authority:** Read-only product source §§3, 6.1–6.3, 28.2 and 28.5; Task Catalog WP-AI-TASK-001; Execution Work Breakdown WP-AI-TASK-008..013; accepted direct prerequisites; OUT-001 in `Production/Development/base-documents/project-structure-engineer/task-reports.md`.

### 1. Scope and evidence limits

This is a domain-level assessment of provider-authored Defined Task prompts, customer-supplied values, keyword substitution, order-version binding and distributed execution. It records threats, required design controls and unresolved decisions. It does not certify a running product or a deployed security control.

The current repository evidence is documentation and task-control material. `Production/Development/windows-product-build.json` remains `pending_decision`; WP-ARCH-020 approval is false, and no technology, product target, source root, Build command or executable artifact path is configured. No prompt parser, order service, database, model runtime or Windows executable was available for security testing.

Source §6.2 requires customer input to remain data separate from the main instruction so it cannot be treated as trusted system instruction. Source §28.2 states that transport encryption alone does not ensure intermediate model data is invisible to participating compute nodes. The source also requires input minimization, disclosure of distributed processing and avoidance of unnecessary temporary-data storage.

### 2. Assets, actors and trust boundaries

| Asset | Security interest | Principal risk |
|---|---|---|
| Platform/system instructions and policy constraints | Integrity and instruction precedence | Provider/customer text overriding platform restrictions. |
| Provider-authored Main Prompt and draft | Confidentiality where private; integrity; ownership | Prompt leakage, malicious or misleading templates, unauthorized changes. |
| Input Parameter definitions and Keyword mappings | Integrity and version consistency | Duplicate, ambiguous, stale or cross-version substitution. |
| Published Task Version and prompt/parameter snapshot | Integrity and immutability | New drafts rewriting the version accepted by an order. |
| Customer values and order context | Confidentiality, integrity and purpose limitation | Prompt injection, over-collection, cross-order exposure or excessive retention. |
| Model context, intermediate tensors/activations and partial results | Confidentiality and integrity | Processing nodes may see assigned data; a malicious/compromised node may disclose or tamper with it. |
| Model output and diagnostics | Safe handling and confidentiality | Hostile output treated as instruction/code; raw prompts or values leaking into logs. |
| Provider, customer, order and compute-node identities | Authenticity and authorization | Impersonation, replay, incorrect ownership and cross-tenant access. |

Relevant actors include the platform/system instruction owner, provider/task author, customer, order workflow, prompt/validation component, model runtime, participating AI-compute node and its operator, and platform operators. Blockchain nodes and validators remain distinct from AI-compute participants: compute participation does not imply blockchain-validator authority. No exact role/permission model, node-attestation technology or key scheme is assumed here.

Trust boundaries are: (1) platform policy versus provider-authored task instructions; (2) authored prompt versus untrusted customer values; (3) keyword resolution versus the exact Task Version; (4) customer/order context versus distributed processing nodes; (5) model output versus UI, storage or any future tool/action boundary; and (6) task payloads versus temporary storage, logs and diagnostics.

### 3. Threat assessment

Likelihood and impact are qualitative design-review judgements, not measured incident probabilities. “Not observed” means no executable implementation was available to test, not that the threat is absent.

| ID | Scenario | Likelihood | Impact | Required outcome |
|---|---|---|---|---|
| SAFR-01 | Customer text attempts prompt injection, instruction override or data extraction. | Medium | High | Customer values remain untrusted data in a separately bounded input channel; they cannot override trusted instructions. Runtime resistance remains untested. |
| SAFR-02 | Provider template attempts to bypass platform policy, expose secrets or misuse customer data. | Medium | High | Provider-authored content is bounded task instruction, not platform policy; platform safety/security constraints retain precedence. |
| SAFR-03 | Unknown, ambiguous, malformed, renamed or deleted `/keyword` resolves silently or against another revision. | Medium | High | Fail closed, identify the unresolved reference and bind resolution to one exact revision; never silently drop, empty-fill or remap. |
| SAFR-04 | Stale context, shared session or incorrect order reference exposes one customer's values to another. | Low–Medium | Critical | Enforce per-order and per-version isolation and authorize each data access. This is a future acceptance risk, not an observed defect. |
| SAFR-05 | A participating, compromised or malicious node observes customer data/intermediate model state assigned to it. | Medium | High | Treat processing-node visibility as a real distributed-compute exposure; minimize and disclose data. Do not promise confidentiality from a node merely because transport is encrypted. |
| SAFR-06 | Unnecessary sensitive values are requested, transmitted, retained or copied into logs/crash reports. | Medium | High | Collect only task-required inputs, avoid unnecessary temporary storage and establish approved redaction/retention rules. |
| SAFR-07 | Node impersonation, replay, collusion or tampering alters task context, intermediate data or results. | Low–Medium | High | Require verified node identity, freshness/replay controls, integrity and accountable task-to-node records in the owning network/security tasks. |
| SAFR-08 | Customer/model output is rendered as markup/code or treated as an authorized action. | Medium | High | Treat user/model content as untrusted at display and downstream boundaries; safe rendering and explicit authorization are required. |
| SAFR-09 | Diagnostics expose private templates, customer values, intermediates or credentials. | Medium | High | Use structured, redacted, access-controlled diagnostics; do not log raw payloads by default. |
| SAFR-10 | A Task revision changes between validation and order acceptance (time-of-check/time-of-use mismatch). | Low–Medium | High | Bind validation/publication/order acceptance to an immutable revision identity and re-check the exact revision at the order boundary. |

These are threat conditions and acceptance needs; no exploitable defect in a running application is asserted.

### 4. Preventive requirements — proposed, not implemented

- Maintain distinct trust classes for platform/system policy, provider-authored task instructions, customer-supplied values and model-generated output. Customer data must never gain instruction privilege through string insertion, rendering or serialization.
- Use a structured prompt/input representation in the eventual implementation. The exact message format, parser, templating engine and runtime enforcement mechanism are not selected here; they belong to WP-AI-TASK-005/012 and the prompt-parser child tasks.
- Resolve each `/keyword` against one unique parameter definition in the same Task revision. Unknown, ambiguous, renamed or deleted references must block publication or the relevant validation step and identify the cause. Never silently substitute an empty value or similarly named field.
- Bind published prompts, parameter definitions and accepted orders to the exact immutable Task Version. A later provider edit produces a new revision and must not mutate a snapshot already accepted by an order.
- Validate customer input shape and ownership before use. Apply only bounds supported by an approved source or owning decision; do not invent maximum payload sizes or new field types in this parent.
- Request only information necessary for the defined service. Explain material distributed processing before customer submission/acceptance in the relevant workflow. Do not imply ordinary transport encryption hides intermediate plaintext from processing nodes.
- Keep each customer's order values and execution context isolated. Authorize access using the actual order/task ownership and role; obscurity of IDs or UI visibility is not access control.
- Treat provider templates, customer values and model output as untrusted at their respective boundaries. Render them safely; do not interpret them as HTML, scripts, shell commands or privileged instructions.
- Minimize retention of customer inputs, prompts and intermediates. Avoid raw payloads in general logs and diagnostics. Exact retention, deletion, backup, encryption-at-rest and redaction policy need explicit approval.
- Restrict compute-node execution to the data and operation required by the approved assignment. Runtime isolation, privilege model, filesystem/network access and confidential-compute mechanisms remain unselected.
- Keep AI-compute node identities and roles separate from blockchain nodes and validators.

### 5. Detection, containment and recovery — proposed requirements

Audit metadata may include Task Version ID, Order ID, parameter-definition revision, validation outcome, reference-resolution error, compute assignment/node identity, operation state, timestamp and correlation ID. Do not record raw prompts, customer values, secrets or intermediate tensors merely to make events diagnosable.

Implementation tests should detect invalid parameter data; unresolved/ambiguous/stale references; mismatched Task Version/order snapshots; unauthorized cross-order access; unexpected context reuse; node identity/freshness/integrity failures; excessive retention or sensitive diagnostic output; and interrupted/cancelled execution where partial output might be mistaken for final output.

Safe outcomes should include blocking publication/order progression when required validation fails, refusing unresolved or unauthorized data access, isolating a suspect execution/node, stopping affected processing, preventing partial output from being treated as final, and preserving sufficient redacted evidence for investigation. Rollback, deletion, node revocation and key rotation must follow approved operational/security policies; none is claimed to exist today.

### 6. Data classification for this domain

| Information class | Examples | Handling expectation |
|---|---|---|
| Published offering metadata | Approved Category, Specialty, USD price and listing fields | Expose only approved public fields; do not expose private prompt or customer content. |
| Provider-private configuration | Draft prompts, unpublished parameter definitions | Restrict to provider/authorized owner and services that need to validate or publish. |
| Customer/order data | Submitted values and order-specific context | Purpose-limit, isolate by order, minimize and disclose relevant distributed processing. |
| Distributed intermediate data | Model inputs, hidden/intermediate state, partial outputs | Assume a participating node may see material assigned to it; make no end-to-end confidentiality promise without an approved and tested mechanism. |
| Security/operational metadata | Validation errors, node identity, Task/Version/Order IDs | Minimize and redact; protect access and retention; avoid duplicating sensitive payloads. |

These labels are a design aid, not a completed legal or organizational data-classification policy.

### 7. Residual risks and decisions requiring owners

| Decision / residual risk | Owner/evidence path |
|---|---|
| Exact parser grammar, escaping, whitespace, token boundaries, case handling and Unicode rules | WP-AI-TASK-004, WP-AI-TASK-010 and WP-AI-TASK-011. |
| Structured prompt assembly, instruction precedence, safe substitution and execution boundary | WP-AI-TASK-005 / WP-AI-TASK-012; implementation and adversarial tests must prove behavior. |
| Payload bounds, safe rendering, redaction and input handling | WP-AI-TASK-005 / WP-AI-TASK-013 and approved field/policy owner. |
| Customer disclosure wording and any required consent/choice for distributed processing | Product/privacy/legal owner decision; the source disclosure requirement does not by itself settle consent policy. |
| Retention duration, deletion, backups, logs, telemetry and data residency | Explicit owner/privacy/legal decision and owning storage/operations tasks. |
| Cryptographic profile, key lifecycle, encryption at rest and confidential-compute claims | Explicit security/architecture owner approval; no algorithm or custody system is selected here. |
| Compute-node identity, authorization, attestation, replay protection, isolation and incident response | Owning AI-compute/network/security tasks; separate implementation and integration evidence required. |
| Windows runtime sandbox and privilege boundaries | WP-ARCH-020 owner-approved technology decision and relevant runtime/feasibility tasks. |
| Legal treatment of personal/sensitive data and cross-border processing | Competent legal/privacy review; this report is not a legal conclusion. |

These open decisions do not authorize bypassing the stated trust requirements and do not authorize the Safety Engineer to select cryptography, a retention period, a legal basis, a consent mechanism, runtime sandbox or node-trust policy.

### 8. Implemented versus specified status

| Area | Evidence observed | Status |
|---|---|---|
| Customer values separated from trusted instructions | Source §6.2 and OUT-001 domain invariant | Specified; no prompt assembler observed or tested. |
| Same-revision keyword/reference integrity | OUT-001 §§6 and 13–16 | Specified; parser implementation is downstream. |
| Published version and order snapshot binding | OUT-001 §§5 and 16 | Specified; no persistence/order runtime tested. |
| Input minimization and distributed processing disclosure | Source §28.2 and OUT-001 §9 | Required at design level; no user flow/distributed runtime verified. |
| Node identity, replay/integrity and isolation | Source §§28.1/28.5 and open downstream work | Required concerns; no mechanism or runtime evidence reviewed for this parent. |
| Logging, retention, redaction and deletion | Explicitly open in OUT-001 and this review | Not approved or demonstrated. |
| Windows executable/runtime | Manifest `pending_decision`, no target or source roots | Not demonstrated. |

A document, role log, Task Status declaration or passing repository-quality workflow is not evidence that a security control is deployed or effective.

### 9. Safety parameter results and acceptance boundary

- **SAF-01 — PASS (design-review boundary):** Assets, actors, privileges, sensitive information and trust boundaries are listed in Sections 2, 3 and 6.
- **SAF-02 — PASS (threat analysis):** Prompt injection, malicious templates, stale references, cross-order leakage, processing-node exposure, over-collection, logging leakage, node impersonation/replay/collusion and unsafe output handling are assessed in Section 3.
- **SAF-03 — PASS (qualitative assessment):** Likelihood and impact are recorded separately. Ratings are qualitative judgements with explicit uncertainty, not measured probabilities.
- **SAF-04 — PASS (proposed controls):** Preventive requirements are identified in Section 4 and linked to owning tasks; they are not represented as implemented.
- **SAF-05 — PASS (proposed requirements):** Detection, containment, correction, rollback and recovery expectations are set out in Section 5. Operational effectiveness is not claimed.
- **SAF-06 — PASS at evidence-separation boundary only:** Available source, domain output, Manifest and task artifacts were inspected; implemented controls were separated from design requirements. No product security control was tested, penetration-tested or proven effective.
- **SAF-07 — PASS:** Residual risks, uncertainty, downstream owners and decisions requiring approval are recorded in Section 7.

Task-specific parameters:
- **SAF-T01 — PASS:** Provider/system instruction, customer values, keyword substitution and immutable version boundaries are analysed. Customer values remain untrusted data; proposed assembly controls are separated from deployed controls.
- **SAF-T02 — PASS:** Data minimization and distributed-compute exposure are assessed. The report states that transport encryption alone does not hide intermediate plaintext from participating compute nodes and requires material processing disclosure.

**Safety hand-off:** OUT-002 is created at the assigned existing path. It supports the design/security dimensions of ACC-005 and ACC-007 and informs ACC-008; it does not complete those parent criteria alone. No product security test, code change, Build, runtime or privacy/legal approval is claimed. Project Mapping Engineer remains the final normal specialist activation, followed by independent Senior Engineer acceptance. `WP-AI-TASK-001` remains `in_progress`.


## WP-IDENTITY-001 — Identity principals, ownership and node-role boundaries (OUT-001, checkpoint 1)

**Task type:** domain-baseline / specification gate  
**Pinned repository revision:** `main` at `d5f32dbe23071212391781b7a0073685442fd284`  
**Authoritative source:** `Production/task-decomposition/main-document.md` §§9.3, 10, 14.1–14.3, 15.2–15.3, 17.1–17.3, 18.1–18.5, 19.1–19.3 and 28.1–28.5  
**Accepted prerequisites:** WP-INIT-002 and WP-ARCH-001 (both done in the pinned graph; their direct edge reviews are recorded in the canonical Task Status).

### 1. Purpose and evidence boundary

This checkpoint defines the principal, ownership and role separation model for WHITE-P. It is a logical domain contract, not an implemented identity provider, authentication service, authorization middleware, node-attestation system, wallet or cryptographic protocol.

The product source requires a Network Owner, a technically verifiable identity for each participating node, and separate identities/responsibilities for Blockchain Full Node, Blockchain Validator and AI Task Verification Node. It also permits one computer to host more than one role while requiring the identity, stake/collateral, eligibility, rewards and penalties for those roles to remain separately recorded and managed.

The accepted architecture boundary is preserved: AI Compute Network executes and coordinates distributed model work; Blockchain Network maintains ledger, transactions and consensus. Task verification of AI orders is a third, distinct responsibility. A compute participant is not automatically a blockchain node, validator, verifier or financial authority.

No account-provider, proof-of-ownership technology, identity protocol, public-key format, cryptographic algorithm, key custody model, database, API or Windows runtime is selected by this Task.

### 2. Logical identity and principal taxonomy

| Concept | Domain meaning and ownership | Required distinction / boundary |
|---|---|---|
| Human / operator principal | The person using WHITE-P and, where applicable, acting as a Network Owner or participant. | The source does not define an account provider, account ID format or legal-identity verification method. A login/account credential, display name and wallet address must not be conflated. |
| Network Owner | The user role responsible for creating and managing one compute network. The owner manages Network Identity, configuration, model manifest/partition map, Defined Tasks, reward settings, payout addresses and ownership/management records. | Owner authority is scoped to the network-management plane. It does not imply blockchain consensus, validator authority, unrestricted access to members' devices or ownership of their wallet keys. |
| Network identity | The identity of a particular created compute network, associated with its Network ID and ownership/management record. | Network ID identifies the network, not the human owner, a device or a node role. Its format, issuance authority and recovery mechanism remain unspecified. |
| Device / host | A physical or virtual computer on which one or more software roles may run. | A device is a hosting resource, not by itself a person, owner, node credential or proof of role eligibility. Device fingerprinting/attestation is not selected. |
| AI Compute Node | A technically identifiable participant registered to a compute network and assigned model execution resources/partitions. | Its authority is limited to accepted compute participation and assigned work. A compute identity does not grant ledger consensus, wallet signing, order verification or network-owner privileges. |
| Blockchain Full Node | A blockchain-network participant that receives blocks/transactions, checks them according to protocol rules, maintains ledger state and rejects invalid blocks. | Full-node operation is not the same as validator selection or consensus signing. |
| Blockchain Validator | A blockchain-network role participating in the selected consensus mechanism. The source names Validator ID, Wallet Address, Validator Identity, Consensus Key and stake as separate registration concepts. | Validator eligibility and consensus signing authority are role-specific. A full node or compute node does not become a validator merely by running on the same host. |
| AI Task Verification Node | A role reviewing order/contract, payment, delivery, customer feedback, Reputation and reward evidence and signing the review result. The source names Verification Node ID, Verification Identity, Wallet Address, verification stake and conflict-of-interest declaration. | Reviewing an AI order is not blockchain consensus and is not the same as executing the AI model. |
| Wallet / treasury identity | A financial/key-management context used for holding or authorizing assets and treasury operations. | A wallet address is not a universal person, owner, node or role identity. Wallet private keys, management credentials, validator signing and task-verifier signing must remain purpose-separated. |
| Display alias | Human-readable label for a network/member/node in the interface. | The source explicitly says a node nickname is for display only. Alias is never authentication, authorization, ownership proof, a unique credential or an eligibility signal. |

The terms “principal”, “account” and “device” above are conceptual categories to keep ownership and role boundaries understandable. They do not assert that a particular account schema or identity-provider implementation already exists.

### 3. Ownership and node-linkage invariants

The following logical relationships are required without deciding how cryptographic or external proof is implemented:

1. A Network Owner creates/manages a network identified by its Network ID. The ownership/management record must remain distinguishable from the node identities registered to that network.
2. A participating computer is registered as a node only through the network's admission process. For joining an existing network, the source requires an invitation/ID, resource review, a join request, owner approval and node registration. A user-provided alias or knowledge of a Network ID is not sufficient proof of ownership or authorization.
3. Each participating node needs a technically verifiable identity. The identity must be distinguishable from its human-readable alias and from the physical host on which the software runs.
4. An owner-to-network association and a node-to-network membership are separate relationships. The owner manages the network; the node is admitted to participate. Ownership of the network does not establish that the owner personally controls every node's private keys.
5. The same host may run several node roles, but each role must have its own attributable identity/eligibility and role records. Do not merge the host, node instance, owner and role into one identifier.
6. Evidence of ownership or common control may be needed for network management, validator eligibility, task-verification committee selection and Sybil/concentration controls. The source does not approve an identity provider, proof strength, document collection, biometric proof, hardware attestation or external registry; these remain open decisions.
7. Revocation or suspension of one role must not silently erase the historical identity/attribution of another role or rewrite previously signed evidence. Detailed lifecycle and signature-validity behavior is delegated to the identity child packages.

**Failure boundaries:** missing or ambiguous owner linkage; an alias used as an authenticator; a node registered to the wrong network; a device mistaken for a node identity; a node's role inferred from UI visibility; stale membership after suspension/revocation; and one owner controlling more committee seats than the approved policy permits.

### 4. Role responsibility and authority separation

| Role / identity | Source-defined responsibility | Authority that must not be inherited implicitly |
|---|---|---|
| Network Owner / management | Create and administer a compute network, its configuration, model manifest/partition map, settings and ownership records. | Does not automatically control blockchain consensus, validator signing, another user's wallet, or task-verifier decisions. |
| AI Compute Node | Execute assigned model partitions/work and participate in compute-network scheduling/coordination. | Does not automatically validate transactions, propose/approve blocks, review order settlement or sign verification outcomes. |
| Blockchain Full Node | Maintain/check ledger and transaction state according to blockchain protocol rules. | Does not automatically hold consensus voting/signing power or AI Task Verification authority. |
| Blockchain Validator | Participate in blockchain consensus, validator duties, block proposal/approval and protocol rewards/penalties. | Does not automatically control compute-network ownership or adjudicate an AI order's delivery/reputation. |
| AI Task Verification Node | Review the order evidence described by the source and digitally sign its verification result. | Does not automatically participate in blockchain consensus or execute assigned AI model stages. |
| Wallet / treasury authority | Authorize financial operations using its designated wallet/treasury key purpose. | Does not confer node admission, validator selection, task-verification eligibility or network ownership by possession of an address alone. |

The source requires Validator Center and Task Verification Center to remain separate. It also requires role independence even if one computer hosts multiple roles. Therefore, a single host must not collapse role permissions, credential purpose, stake/eligibility, reward attribution, penalty attribution or conflict-of-interest review into one “node” permission.

### 5. Source-defined eligibility and committee constraints

The source names validator registration inputs (Validator ID, Wallet Address, Validator Identity, Consensus Key, required stake, hardware/network requirements, software version and expected availability) and a validator lifecycle including pending registration, active/standby/inactive, exiting, unbonding, suspended and slashed states.

For AI Task Verification, the source names Verification Node ID, Verification Identity, Wallet Address, required verification stake, software version, availability and conflict-of-interest declaration. It requires a first 100-member committee and a separate, non-overlapping second committee of 100 nodes; if a full set of 100/200 eligible nodes is unavailable, the order must remain Pending Verification rather than display an undersized committee as complete. Selection must be verifiably random, exclude conflicts of interest, account for common ownership to resist Sybil attacks and limit over-concentration by one owner.

These are source-defined requirements, not proof that the committee-selection, identity-proof or staking systems exist. The exact random-selection protocol, stake amount, ownership-proof mechanism, uniqueness assurance, concentration threshold and appeal process remain unapproved unless separately decided by the owner.

### 6. Initial trust boundaries and misuse cases

| Boundary / misuse | Required domain outcome | Current status |
|---|---|---|
| Alias or public label is treated as identity/authentication | Alias is display-only; access decisions use a separately authenticated principal and role-specific authorization evidence. | Specified; no authentication service inspected or tested. |
| Device identity is treated as human ownership | Device/host, person/owner, network and node identity remain separate entities with explicit relationships. | Specified; proof mechanism remains open. |
| Compute Node is treated as Validator or Full Node | Role participation and authority are explicit and separately recorded. | Specified; no role runtime inspected. |
| Task Verification Node is treated as blockchain consensus | Order-document verification and chain consensus remain different operations with separate identities and signing authority. | Specified; no verification runtime inspected. |
| One host runs several roles and permissions collapse | Role identity, credential purpose, eligibility, stake, rewards, penalties and audit attribution remain separate. | Specified; enforcement is a downstream requirement. |
| Multiple nodes under common control dominate selection | Ownership-link evidence, conflict declarations, verifiable selection, Sybil resistance and concentration limits are required. | Source-required outcome; mechanism remains open. |
| Wallet address is used as universal proof of owner/node/validator/verifier identity | Wallet/payment address is one attribute of the relevant role context, not a universal principal or credential. | Specified; wallet integration not implemented here. |

Likelihood and impact ratings, detailed credential lifecycle, revocation propagation, recovery, cryptographic misuse and privacy threat assessment are intentionally reserved for the next OUT-001 checkpoint. No deployed control or tested attack resistance is claimed in this first checkpoint.

### 7. Child-package ownership boundary

| Child task | Detailed responsibility retained by child |
|---|---|
| WP-IDENTITY-002 | Principal/account/device/node entity schema and identity-proof/binding/privacy classification (including WP-IDENTITY-007/008). |
| WP-IDENTITY-003 | Role-to-key purpose/signing authority, key generation/storage/recovery/revocation policy (WP-IDENTITY-009/010). |
| WP-IDENTITY-004 | Role/resource/action authorization matrix, server-side enforcement, step-up and denial audit (WP-IDENTITY-011/012). |
| WP-IDENTITY-005 | Enrollment/credential rotation/suspension lifecycle and revocation propagation/historical signature verification (WP-IDENTITY-013/014). |
| WP-IDENTITY-006 | Ownership-link evidence/conflict model and Sybil-resistance/privacy/appeal decision package (WP-IDENTITY-015/016). |

This parent sets shared identity/role invariants only. It does not mark child tasks done, create their workspaces, select their technologies or absorb their detailed outputs.

### 8. Decisions intentionally left open at checkpoint 1

- Identity provider/account model, principal/account identifier and account recovery.
- Node identity format, issuance authority, proof source/assurance, owner-to-device binding and hardware attestation.
- Cryptographic algorithm/profile, public-key format, signature domain separation, key generation/storage/custody, recovery quorum and rotation/revocation mechanism.
- Validator stake amount, validator eligibility and any penalty/slashing thresholds.
- Task-verifier stake, minimum operational eligibility, selection entropy source, owner-concentration threshold, Sybil resistance mechanism, appeal and conflict-of-interest evidence.
- Public versus private identity attributes, consent/disclosure language, retention/deletion, data residency and legal basis.
- Mapping of identities across network upgrades, device replacement, ownership transfer, role exit and historical evidence.

No owner-reserved decision is approved by this checkpoint. The next Safety checkpoint will expand credential-purpose separation, lifecycle/revocation, threat assessment, privacy and proposed controls before QA review.



### OUT-001 checkpoint 2 — credential purposes, lifecycle, threats and privacy

This checkpoint completes the Safety Engineer's domain-level review of credential separation, identity lifecycle, abuse scenarios, privacy boundaries and residual decisions. It extends checkpoint 1 without selecting an identity provider, proof technology, cryptographic profile, custody model, stake amount, Sybil mechanism or legal policy. All ratings below are qualitative, pre-control assessments for prioritization; they are not incident statistics, penetration-test findings or claims of deployed vulnerabilities.

#### 9. Credential-purpose and authority matrix

| Credential or identity purpose | Required authority boundary | Explicit non-inheritance rule | Downstream ownership |
|---|---|---|---|
| Account/principal authentication | Establishes the authenticated account/principal that initiates a request. | Authentication alone does not grant Network Owner, compute, full-node, validator, task-verifier, wallet or treasury authority. | WP-IDENTITY-002, WP-IDENTITY-004 |
| Network Owner / management | Authorizes administration of the owner's network, its configuration, membership and management records. | Does not confer blockchain consensus signing, another participant's wallet authority, task-verification authority or ownership of every member node's private keys. | WP-IDENTITY-004 |
| AI Compute Node | Identifies a compute participant for admission, scheduling and assigned AI work/partition execution. | Does not authorize ledger consensus, validator duties, wallet spending, order adjudication or verification signatures. | WP-IDENTITY-002, WP-IDENTITY-004 |
| Blockchain Full Node | Identifies a full-node participant for ledger synchronization and protocol-defined transaction/block validation. | Does not imply validator consensus signing, compute-network ownership or task-verifier authority. | WP-IDENTITY-002, WP-IDENTITY-004 |
| Blockchain Validator | Identifies the validator role for protocol-defined consensus duties and its own eligibility/lifecycle. | Does not imply compute-node privileges, network ownership, customer-order verification or wallet/treasury control. | WP-IDENTITY-003, WP-IDENTITY-004, WP-IDENTITY-005 |
| AI Task Verification Node | Identifies the verifier role for reviewing the source-defined order evidence and signing its verification result. | Does not imply blockchain consensus authority, compute execution authority or ownership of the order/customer data. | WP-IDENTITY-003, WP-IDENTITY-004, WP-IDENTITY-006 |
| Wallet transaction authority | Authorizes a wallet's specifically reviewed financial transaction. | A wallet address is not, by itself, proof of a human, network owner, device, node, validator or verifier identity. Wallet control does not grant node admission or consensus authority. | WP-WALLET work packages; WP-IDENTITY-003 |
| Treasury authority | Authorizes only the separately governed treasury operations assigned to that authority. | Must not be inherited from ordinary account, network-owner, compute, full-node, validator or task-verifier status. | Wallet/treasury and governance work packages |

A single person or physical host may be associated with multiple roles, but each role remains separately attributable. The domain contract requires distinct role identity, authorization scope, eligibility, stake/collateral attribution, reward/penalty attribution and audit history. Co-location is not a reason to share credentials or merge authorities.

Each credential/authorization assertion must be attributable to a subject, a specific role and purpose, an issuing/accepting authority, a validity/lifecycle state and the action/resource context in which it is used. These are domain requirements, not an approved wire schema. Exact fields, issuance protocol, cryptographic encoding and signature format remain with the identity child tasks and owner-approved architecture.

Key and signature use must be purpose-bound. A credential for one role must not be accepted as proof for another role; signatures must not be interpreted outside their intended role, network and operation context. Cross-role key reuse, implicit privilege inheritance, alias-based authorization and wallet-address-as-universal-identity are prohibited domain assumptions. The exact cryptographic domain-separation and replay-protection mechanisms remain unselected.

#### 10. Enrollment, rotation, suspension, revocation and recovery requirements

| Lifecycle stage | Required domain behavior | Safe-failure requirement | Unresolved implementation detail |
|---|---|---|---|
| Claim / enrollment pending | Record the proposed principal, owner relationship, device/node claim and requested role separately. | No privileged role action is available merely because a claim or alias exists. | Proof source, assurance level, issuer and enrollment protocol. |
| Binding/eligibility review | Check the required owner-to-network and node-to-network relationship and the eligibility conditions for the requested role. | Missing, ambiguous, conflicting or unverifiable evidence remains pending or is rejected; it is not silently treated as proof. | Verification method, evidence format, dispute and appeal process. |
| Active role | Admit only the specifically validated role and its explicitly assigned action/resource scope. | Other roles on the same host remain independently evaluated. | Exact credential format and authorization enforcement mechanism. |
| Rotation pending | Verify the replacement credential and its intended role/purpose before changing active authority. | No unbounded dual-credential window; overlap and cutover rules must be explicit and auditable. | Rotation protocol, timing, recovery authority and overlap policy. |
| Suspended | Deny new privileged actions for the affected identity/role while retaining attributable records. | Suspension of one role must not silently erase the identity history or automatically suspend unrelated roles; shared-owner impact must be evaluated separately. | Suspension triggers, authority, review period and reinstatement criteria. |
| Revoked | Reject new actions and signatures relying on the revoked credential after the applicable effective point. | Preserve historical identity, prior signed evidence and the reason/time of revocation; do not rewrite old records. | Propagation, cache invalidation, time semantics and historical signature verification. |
| Recovery pending | Require an independently reviewed recovery/ownership claim before restoring authority. | Recovery is not an automatic bypass of suspension, revocation, validator eligibility or verifier selection. | Recovery quorum, proof requirements, custody and appeal authority. |
| Recovered / re-enrolled | Restore only the explicitly re-approved account or role and its current eligibility. | A recovered account does not automatically regain every previous node role, stake, committee seat or wallet authority. | Rebinding and re-issuance procedure. |

The lifecycle of an identity credential, compute-network admission, validator participation and task-verifier eligibility are distinct state dimensions. A node may be admitted to a compute network without being a validator or a task verifier. Validator registration and stake/eligibility must follow the source-defined Validator Center lifecycle; the source names pending registration, active/standby/inactive, exiting, unbonding, suspended and slashed states. Those validator states must not be copied indiscriminately to ordinary account or compute-node identities.

For AI Task Verification, committee eligibility is a separate role decision. The source requires a first 100-member committee and a second separate, non-overlapping 100-member committee. When a full eligible set cannot be formed, the order remains Pending Verification; the system must not represent an undersized set as a complete committee. Selection must account for conflicts of interest and common ownership and must limit over-concentration, but the exact entropy source, proof method, concentration threshold and appeal mechanism remain unapproved.

Revocation must affect future authority without destroying attribution. A consumer must be able to distinguish (a) a signature created while a credential was valid, (b) a signature made after its effective revocation and (c) a signature whose validity cannot be established because required evidence is missing. Historical validation must not equate current revocation with automatic deletion or falsification of previously recorded events.

#### 11. Identity threat and misuse assessment

Likelihood and impact are rated separately. Likelihood is an initial qualitative estimate of plausibility given the documented trust boundaries and unresolved controls; it is not a measured frequency. Impact describes the potential consequence if the scenario succeeds. Confidence is lower where the identity proof, custody or enforcement mechanism has not been selected.

| Risk ID | Threat / failure scenario | Likelihood | Impact | Confidence and basis |
|---|---|---|---|---|
| ID-R01 | A display alias, wallet address, device label or user-controlled identifier is accepted as proof of owner/node identity or authorization. | Medium | High | Medium: the source distinguishes these concepts; enforcement is not implemented or inspected in this domain task. |
| ID-R02 | Credentials or permissions are reused across a compute node, full node, validator, task verifier, wallet or network owner role on one host. | Medium | Critical | Medium: multi-role co-location is explicitly allowed, so role-boundary failure has a credible path; no runtime enforcement has been tested. |
| ID-R03 | One owner or coordinated operator creates or controls multiple apparent nodes and gains disproportionate validator/verifier representation. | High | Critical | Low-to-medium: common-ownership/Sybil and concentration constraints are explicitly source-required, but proof and threshold mechanisms remain open. |
| ID-R04 | A conflicted or colluding verifier participates in a committee or signs an outcome despite a prohibited relationship. | Medium | Critical | Low-to-medium: source-defined conflict-of-interest and non-overlapping committee requirements exist; selection and evidence controls are not implemented here. |
| ID-R05 | A suspended, rotated or revoked credential remains usable by a node, service, committee or stale consumer. | Medium | High | Low-to-medium: revocation propagation, cache invalidation and historical-signature rules are delegated to child work packages. |
| ID-R06 | Compromise of a shared host or management context crosses role boundaries and exposes several role credentials or permits authority escalation. | Medium | Critical | Low: the same host may host multiple roles; actual isolation and key-storage controls are unselected and untested. |
| ID-R07 | Excessive identity, ownership-proof, device or recovery data is disclosed to network peers, committees, logs or unrelated consumers. | Medium | High | Low-to-medium: data categories and consumers are not yet bound to an approved privacy/legal policy. |
| ID-R08 | Identity recovery, ownership transfer or device replacement is used to take over an existing node/role or to invalidate legitimate historical attribution. | Medium | High | Low: recovery and transfer rules remain delegated; the source requires clear owner/node relationships and persistent attribution. |

These are design-level risk scenarios, not findings that an existing deployed service is exploitable. No identity service, role-credential runtime, committee selector, key store or wallet signing implementation was available in the inspected repository tree; therefore no operational vulnerability or control effectiveness is claimed.

#### 12. Required preventive, detective, containment and recovery controls

**Preventive requirements**
- Maintain separate principal, owner, device, network, node and role concepts with explicit relationship evidence. A display alias, wallet address, IP address or device identifier alone cannot satisfy an ownership or authorization decision.
- Apply least privilege to the combination of authenticated principal, role, resource, action and network context. Privileges must be checked at the authoritative service boundary, not inferred from UI visibility or a client-supplied role label.
- Bind every credential and signature to one intended purpose and role. Do not accept a credential issued for one role as authority for another. Do not silently share key material across roles hosted on the same device.
- Require explicit ownership/binding evidence and a defined role-eligibility decision before admission or privileged activation. Unverifiable or conflicting claims fail closed.
- For validator and verifier selection, preserve the source-defined independence, eligibility, conflict-of-interest, common-ownership and committee-size constraints. Do not weaken the 100 + 100 non-overlapping committee requirement or substitute an undersized committee.
- Minimize identity attributes disclosed to each consumer. Keep private identity/proof data, public role metadata and operational security records distinct.
- Require explicit lifecycle transitions for rotation, suspension, revocation and recovery. No transition may silently restore an unrelated role or erase prior identity attribution.

**Detection and audit requirements**
- Maintain attributable events for enrollment decisions, owner/network/node binding changes, role grants/denials, credential rotation, suspension/revocation, recovery, validator eligibility, verifier selection and committee conflict decisions.
- Detect duplicate or inconsistent owner/node bindings, concentration of roles under common control, repeated failed authorization, unexpected cross-role operations and continued use of a credential after its effective suspension/revocation.
- Record the evidence and decision basis for role admission and committee eligibility without logging private keys, recovery secrets, raw credentials or unnecessary private identity attributes.
- Monitor revocation propagation and stale-consumer state; an unknown or unconfirmed revocation result must not be represented as successfully propagated.
- Preserve enough event context to distinguish a current authorization failure from a historical signature whose validity is being checked.

**Containment and correction requirements**
- Suspend or revoke the affected credential/role and deny its future privileged actions when compromise, invalid ownership evidence or prohibited role use is confirmed or when a source-approved emergency condition applies.
- Remove an ineligible or conflicted participant from future selection and re-evaluate affected committee membership under the approved selection procedure. Keep the two committees separate and preserve the decision trail.
- Reconcile downstream consumers and caches after a role change. Where propagation is not confirmed, fail closed for the affected privileged operation rather than assume the update succeeded.
- Contain one role without silently changing another role's historical records or authority. If common ownership or shared-host compromise has broader implications, assess each affected role independently.

**Recovery and rollback requirements**
- Restore authority only after the relevant ownership, credential and role-eligibility evidence has been re-established and the authorized reviewer has accepted it.
- Reissue a purpose-specific credential; do not recover by copying a credential or key from another role.
- Preserve prior credential identifiers, effective times, revocation reasons and signatures for audit and historical verification. Do not rewrite or delete valid historical evidence as a substitute for correcting current authority.
- Make the state of any interrupted recovery or revocation explicit. Where the final state is unknown, block the sensitive action and require reconciliation before retry.
- Keep a documented path for ownership disputes, device replacement, ownership transfer and lost/compromised credentials; the authority, proof standard and appeal mechanism remain owner-reserved decisions.

All controls in this section are proposed domain requirements. They are not represented as implemented or effective controls. Enforcement, audit event schemas, cryptographic mechanisms, recovery procedures and operational tests belong to the relevant implementation child packages and approved architecture.

#### 13. Identity-data classification and disclosure boundaries

| Data class | Examples in this domain | Disclosure and handling requirement |
|---|---|---|
| Public / intentionally discoverable | Public node identifier, network membership/availability and role status where the product explicitly exposes them; a display alias. | Expose only what the relevant network function needs. A public alias is display-only and is never a credential or ownership proof. |
| Restricted identity and ownership evidence | Account/person attributes, owner-to-network or owner-to-node proof, device binding evidence, recovery requests, private contact details and conflict-of-interest evidence. | Limit to the authorized verifier/owner workflow; disclose derived minimum attributes where possible; do not publish raw evidence to the blockchain or general network peers without an approved requirement. |
| Secret authentication and signing material | Private keys, seed/recovery phrases, secret tokens, authentication secrets and protected recovery material. | Never place in source control, ordinary forms, task logs, notifications, support messages or general application telemetry. The storage and custody design remains unapproved. |
| Security and operational audit data | Credential issuance/rotation/revocation events, authorization denials, ownership changes, committee selection evidence and recovery decisions. | Restrict access, redact unnecessary identity attributes and preserve integrity/attribution. Retention period, deletion, residency and legal basis require an approved decision. |

Consumers must receive only the attributes needed for their role. A validator does not need general access to a participant's private identity proof merely because it validates blocks; a task verifier must receive only the evidence needed for its defined task-verification decision; a network owner does not automatically receive another node's private signing material. Public-chain records must not be used as a repository for private identity documents or customer data.

Privacy requirements include purpose limitation, least disclosure, separation of public role metadata from private identity proof, redaction of secrets in audit records, and explicit handling of ownership/recovery disputes. The applicable legal basis, consent language, retention/deletion period, data residency and cross-border transfer policy remain open and must not be inferred in this domain baseline.

#### 14. Owner-reserved decisions and residual risk register

| Decision ID | Decision still open | Why it cannot be inferred here | Required owner decision / downstream package |
|---|---|---|---|
| ID-DEC-01 | Account/principal model, identity provider, stable identifier and account recovery authority. | The source establishes distinct principals and roles but does not approve an identity provider or account-recovery model. | Owner decision; WP-IDENTITY-002. |
| ID-DEC-02 | Node identity format, issuance authority, ownership-proof source/assurance and owner-to-device binding. | No proof technology, hardware attestation or external registry is approved. | Owner decision; WP-IDENTITY-002. |
| ID-DEC-03 | Cryptographic algorithms/profile, public-key formats, signing context and key domain-separation mechanism. | Selecting a cryptographic profile changes a security-critical cross-component contract. | Owner decision through approved architecture; WP-IDENTITY-003. |
| ID-DEC-04 | Key generation, storage/custody, hardware protection, backup, recovery quorum, rotation and compromise authority. | No custody or hardware-protection decision is approved. | Owner decision; WP-IDENTITY-003. |
| ID-DEC-05 | Validator stake amount, entry/exit thresholds, unbonding and slashing/penalty thresholds. | The source requires role eligibility and lifecycle but does not authorize numerical economic parameters in this task. | Owner decision; validator/reward work packages. |
| ID-DEC-06 | Task-verifier stake/eligibility threshold, selection entropy source, common-owner concentration limit, Sybil-control mechanism and appeal procedure. | The source specifies the required independent committees and outcomes but not the implementation algorithm or numeric thresholds. | Owner decision; WP-IDENTITY-006 and verification work packages. |
| ID-DEC-07 | Conflict-of-interest evidence standard and permissible identity attributes for each consumer. | The domain requires conflict checks and privacy boundaries but does not define the legal/policy basis or accepted evidence standard. | Owner decision; WP-IDENTITY-006 and relevant verification tasks. |
| ID-DEC-08 | Privacy legal basis, consent, retention/deletion, data residency and cross-border disclosure. | These are jurisdiction- and product-policy decisions not approved by the source sections reviewed. | Explicit owner/legal decision before production collection; privacy/security work packages. |
| ID-DEC-09 | Identity continuity across ownership transfer, device replacement, network upgrades, role exit and historical evidence validation. | The domain must preserve attribution, but exact transfer and continuity policy is delegated. | Owner decision where policy is material; WP-IDENTITY-002 and WP-IDENTITY-005. |

**Residual risks:** Until the owner-reserved decisions are resolved and implementation evidence exists, WHITE-P cannot claim verified human ownership, Sybil resistance, committee independence, protected key custody, complete revocation propagation, legally compliant identity-data processing or effective cross-role authorization. The current mitigation is to keep these capabilities as explicit requirements and gates, keep affected implementation decisions open, and prevent downstream work from treating an unapproved mechanism as selected.

#### 15. Child-task boundary and specialist hand-off

| Child package | Retained detailed responsibility | Parent output provided |
|---|---|---|
| WP-IDENTITY-002 (WP-IDENTITY-007/008) | Principal/account/device/node entity schema; identity-proof/binding and privacy classification. | Distinct entity/relationship taxonomy, non-universal alias/wallet boundary and unresolved proof decisions. |
| WP-IDENTITY-003 (WP-IDENTITY-009/010) | Role-to-key purpose/signing authority; key generation, storage, recovery, rotation and revocation policy. | Credential-purpose matrix and key/role separation invariants without a cryptographic/custody selection. |
| WP-IDENTITY-004 (WP-IDENTITY-011/012) | Resource/action authorization matrix and authoritative enforcement/denial audit. | Least-privilege and non-inherited role authority requirements. |
| WP-IDENTITY-005 (WP-IDENTITY-013/014) | Enrollment, credential rotation/suspension lifecycle, revocation propagation and historical signature verification. | Lifecycle and safe-failure outcomes, including the distinction between current role authority and historical attribution. |
| WP-IDENTITY-006 (WP-IDENTITY-015/016) | Ownership-link evidence, conflict model, Sybil resistance, privacy and appeal decision package. | Threat/risk scenarios, common-control and committee-independence requirements, and owner-reserved decisions. |

No child workspace is created by this checkpoint. The parent remains a domain-baseline task and does not absorb child implementation ownership.

#### 16. Safety Engineer conclusion and evidence boundary

The one normal Safety Engineer activation is complete at the domain-specification scope after checkpoints 1 and 2. The output now covers principal/role distinction, ownership and node membership, purpose-separated credential authority, lifecycle/revocation/recovery requirements, qualitative threat and impact assessment, preventive/detective/containment/recovery requirements, privacy classification, downstream ownership and explicit unresolved decisions.

Safety fixed checks SAF-01 through SAF-07 and task-specific checks SAF-T01 through SAF-T03 are addressed at this specification scope. This does not mean that identity, cryptography, authorization, Sybil prevention, wallet custody or privacy controls are implemented or operationally tested. No product source code, identity runtime, executable test, key-management implementation, Windows Build, Publish or runtime smoke test is claimed. QA Testing Engineer must next review the eight Task acceptance criteria and map positive, negative and boundary verification requirements; Project Mapping Engineer remains the final post-verification specialist activation.


## WP-NET-CREATE-001 — Network management, owner recovery and distributed-compute safety review

- **Scope:** design-level risk assessment of network creation, owner management, first-node admission, management secrets/backups and the compute-versus-blockchain boundary.
- **Assets/trust boundaries:** Network ID/configuration, owner principal/device, node identity/stage assignment, model/partition provenance, prompts/intermediate activations, management secrets/recovery material, backups/logs and separate chain/wallet/payout references.
- **Threats:** owner takeover/device compromise; node impersonation/replay; malicious node and intermediate-data disclosure/tampering; secret/backup compromise; owner-device single point of failure; duplicate/partial creation; stale/corrupt restore; role confusion; privacy/retention leakage; network partition/stale state; invalid model provenance.
- **Risk method:** qualitative likelihood, impact and uncertainty are recorded separately in the Task domain baseline. These are design assessments, not incident frequencies or confirmed code vulnerabilities.
- **Required controls:** separate principal/device/node identities and credential purposes; least privilege; exact model/partition revision binding; idempotency and stale-state rejection; attributable management audit; secret redaction; minimized stage data; versioned, integrity-checked backup and authorized restore; containment/revocation and post-recovery reconciliation.
- **Critical privacy finding:** participating compute nodes may observe plaintext intermediate data they process; encrypted transport alone is not protection from the receiving node. Data minimization and distributed-processing disclosure are required; confidential-compute mechanisms remain unselected.
- **Residual decisions:** identity proof/provider, cryptographic profile, key custody/rotation/recovery, backup topology/provider, node admission/transport, privacy legal basis/consent/retention/residency and economic/role policy remain open or downstream-owned.
- **Evidence boundary:** source §§1, 9, 14, 28–29, accepted architecture/model/identity prerequisites and Task baseline reviewed. No application security implementation, penetration test, cryptographic validation, live key test, Windows Build or runtime test was available or claimed.
- **Acceptance:** design-level safety review complete; not security approval for implementation/production. Safety Engineer fixed and task-specific checks are passed at specification scope.
- **Execution mode:** same-assistant sequential role-scoped pass; not independent agent execution.
