# Task Reports — Project Structure Engineer

Append one concise report for each completed task assigned to this baseline. Include task ID, paths inspected/created/changed, naming and structure decisions, reference checks, migration risks, evidence, and unresolved issues.

No task reports have been recorded yet.

## WP-INIT-001 — Feasibility Engineer report

- Scope: Windows/platform constraints, distributed compute, model licensing, node capacity, private storage, payments/FX and legal/external dependencies.
- Result: decomposition is technically bounded; however, performance, durations, costs and capacity are not estimated without benchmark/evidence.
- Dependency review: only required outputs/contracts/states are edges; proposed Section 30 phase order is explicitly advisory.
- Risks/open decisions: committee capacity, FX source, licence approvals, consensus, tokenomics, storage topology and legal reviews remain open.
- Evidence: source Sections 1–32, task catalog and dependency graph inspected.
- Acceptance: feasibility/uncertainty distinction preserved; no unsupported estimates presented as facts.
- Execution mode: same-assistant role-scoped pass; not independent agent execution.

## WP-INIT-001 — Project Structure Engineer report

- Paths inspected: recursive repository tree, Development prompts/templates/catalog/graph, source specification and role baselines.
- Paths created: Tasks/WP-INIT-001/task-status.md and ten fixed role work-log paths.
- Paths updated: task-catalog.md, dependency-graph.json and assigned baseline files under Production/Development/base-documents/.
- Structural decisions: fixed role IDs and filenames preserved; all changes remain under Production/Development.
- Preservation: source specification and collaboration rules remain unchanged; no future task workspace, duplicate source, README or unrelated file added.
- Evidence: exact path review and changed-path comparison.
- Acceptance: repository structure follows the task workflow.
- Execution mode: same-assistant role-scoped pass; not independent agent execution.


## WP-INIT-002 — Feasibility Engineer report

- Scope: assess technical/platform constraints, resources, third-party dependencies, licensing, external approvals and graph prerequisite semantics for the expanded work breakdown.
- Result: 27 domain baselines and 137 child tasks create smaller, verifiable outcomes without inventing implementation estimates.
- Dependency review: each child depends on its own domain baseline and only on additional upstream outputs/contracts that it actually consumes; the suggested development phase order remains advisory.
- Unknowns retained: runtime/model choices, benchmark thresholds, FX/payment source, consensus, Tokenomics, stake/penalty rules, committee randomness, custody and legal constraints.
- Evidence: complete source, prior catalog/graph, expanded catalog and graph reviewed; 166 nodes and 236 direct edges passed static integrity validation.
- Acceptance: feasibility, uncertainty and genuine prerequisite rules are explicit; no unsupported duration, cost or throughput estimates were added.
- Execution mode: same-assistant role-scoped pass; not independent agent execution.

## WP-INIT-002 — Project Structure Engineer report

- Paths created: Production/Development/Tasks/WP-INIT-002/task-status.md and ten fixed role work-log paths.
- Paths updated: Production/Development/task-catalog.md, dependency-graph.json and append-only baseline reports/vision notes in project-mapping-engineer, project-structure-engineer, ux-interaction-engineer and safety-engineer.
- Identifier decision: all 27 existing -001 domain IDs are preserved; new child tasks continue the matching WP-DOMAIN-NNN namespace with unique sequence numbers.
- Preservation: WP-INIT-001 status/history, source specification, role prompts and collaboration rules are not rewritten; no future child-task workspace, source copy, README, move or rename is introduced.
- Evidence: recursive online tree and exact changed-path review; all new paths remain within Production/Development.
- Acceptance: parent/child naming and selected-task workspace follow the existing Senior Engineer conventions.
- Execution mode: same-assistant role-scoped pass; not independent agent execution.


## WP-INIT-003 — Feasibility Engineer report
- Reviewed decomposition granularity, distinct outputs, prerequisites, external constraints and uncertainty.
- Each leaf has a bounded output and acceptance criterion. Cost, schedule, capacity and performance estimates were not invented.
- Runtime, licences, custody, FX/payments, consensus, tokenomics, committee selection, retention and legal questions remain decision gates.
- Acceptance: complete planning breakdown; all execution tasks remain not_started.
- Same-assistant sequential role-scoped review; not independent agent execution.

## WP-INIT-003 — Project Structure Engineer report
- Added four lowercase-kebab-case files under Production/Development/execution-work-breakdown/.
- Created only the selected WP-INIT-003 workspace and ten fixed role logs; no child task workspaces were pre-created.
- Preserved all IDs, source, prior initialization records and other project files.
- 447 unique graph/catalog IDs and 1,077 edges; no deletion or path outside Production/Development.
- Same-assistant sequential role-scoped review; not independent agent execution.


## WP-MODEL-001 — Model catalogue, provenance and licence domain baseline

**Baseline:** Model Catalogue Domain Baseline, version 0.1.0-draft  
**Date:** 2026-12-08  
**Primary owner:** Feasibility Engineer  
**Status:** Substantive domain draft produced; awaiting the assigned Safety Engineer review and final Project Mapping hand-back. This is a specification baseline, not an implemented catalogue, approved model list, legal clearance, source allowlist, cryptographic profile or runtime selection.

### 1. Purpose, scope and normative interpretation

This baseline defines the minimum domain information and evidence boundaries needed to catalogue an exact model revision and decide whether a particular operation may use it. It is derived from the read-only product source, Sections 2, 4, 4.1, 5, 9 and 31.1, and the WP-MODEL-001 catalog contract.

The catalogue must not treat a model name or family as a complete identity. The same family can contain revisions with different files, requirements, restrictions and licence terms. A catalogue entry therefore separates the logical model identity, the exact immutable revision and each distributable or executable artifact belonging to that revision.

The words **must**, **must not** and **should** describe this domain contract. A requirement in this report is not evidence that a corresponding control already exists in product code.

Included: model identity and metadata; publisher and repository provenance; exact revision pinning; artifact inventory and integrity evidence; exact-version licence review; context-specific deployment eligibility; hardware/runtime evidence boundaries; unknown-state and failure behavior; and downstream ownership.

Excluded: selecting initial model families or modalities; approving a specific model or licence; providing legal advice; choosing a cryptographic algorithm or trust root; choosing a Windows framework or inference runtime; specifying the detailed download/verifier implementation; and implementing any product behavior.

### 2. Catalogue domain objects and identity

The domain separates the following related records:

| Record | Purpose | Identity rule |
|---|---|---|
| Model | Logical publisher-described model or model line shown in the catalogue | Stable internal identity; not inferred solely from its display name |
| Model revision | One exact release/revision of a model | Bound to publisher, official repository and immutable revision reference |
| Artifact | One exact file or separately governed artifact associated with a revision | Unique within the revision; records its role, source and byte-level identity |
| Source record | Evidence that identifies the publisher-controlled or otherwise approved origin | Origin and approval evidence are explicit; redirects are retained |
| Provenance event | Evidence of a metadata observation or retrieval operation | Time, actor/tool, source, final location and exact revision are recorded |
| Integrity evidence | Evidence about the bytes of a particular artifact | Bound to the artifact identity and exact revision; separate from source trust |
| Licence assessment | Review of applicable licence evidence for the exact revision and artifact scope | Version-specific, dated and attributable to a reviewer |
| Usage eligibility assessment | Decision for one intended use context | One context never inherits permission from another |
| Compatibility evidence | Hardware, platform, format, quantization or runtime observation | Source claim, repository observation, local measurement and benchmark are distinguishable |

A model display name, publisher's version label, repository branch name or floating tag such as “latest” is not a unique immutable revision. A record is not considered revision-pinned until the exact immutable revision can be identified and independently re-observed. If the source offers no immutable identifier, the revision state remains unknown or pending; the catalogue must not silently convert a mutable label into a verified release.

Artifact identity must not be inferred from filenames alone. A revision may include multiple weight shards, configuration, tokenizer, code or other associated files. Each artifact is recorded separately where its content or licence scope can differ.

### 3. Metadata field contract

Every catalogue field has a declared type, unit where applicable, provenance class and unknown-value behavior. The final machine-readable field names and validation rules are owned by WP-MODEL-002; this section establishes the domain meaning and minimum coverage.

| Source-required field | Domain meaning and type/unit expectation | Provenance and unknown behavior |
|---|---|---|
| Model Name and Version | Display name and publisher version label; text fields, with exact revision stored separately | Publisher/repository evidence; unknown labels remain unknown and do not replace revision identity |
| Developer / Publisher | Publisher name and publisher identity evidence; text plus reference | Source evidence; unverified publisher claims are labelled as claims |
| Official Repository | Canonical repository URI and repository identity | Must be tied to the approved-source decision; unknown origin is not approved |
| Exact Revision | Immutable revision identifier for the selected release | Required before a revision is considered pinned; mutable branch/tag alone is insufficient |
| Model Architecture | Publisher/repository-described architecture identifier or description | Source and exact revision recorded; no architecture is inferred from a family name |
| Parameter Count | Non-negative integer count of model parameters | Unit is parameter count; source claim distinguished from independently verified metadata |
| Model Size | Stored artifact or package size, in bytes | Scope is explicit: individual artifact versus aggregate revision; no ambiguous “GB” value |
| Model Type | Publisher/repository model-type descriptor | Preserve source vocabulary; do not invent an approved category list in this parent task |
| Supported Tasks | Collection of task/capability descriptors | Each claim has a source and exact-revision scope; unsupported tasks are not inferred |
| Minimum Hardware Requirements | Structured CPU/GPU and memory/storage requirements | RAM, VRAM and storage quantities use explicit byte units; source and measurement class recorded |
| Recommended Hardware Requirements | Structured recommended CPU/GPU and memory/storage requirements | Distinct from minimum requirements and from observed local machine capability |
| RAM and VRAM Requirements | Separate memory quantities and applicable execution context | RAM and VRAM are not merged; unknown values are not defaulted to zero |
| Download Size | Aggregate transfer size for the exact artifact manifest, in bytes | Derived only from a complete, revision-bound artifact inventory; partial manifests remain incomplete |
| Supported Quantizations | Supported representation/quantization descriptors | Must be revision- and format-scoped; no universal support inferred |
| Supported Inference Engines | Engine names/versions reported or tested as compatible | Publisher claim and observed test evidence are distinct; no engine is selected here |
| Context Length | Context limit, in tokens, with applicable configuration | Source/version evidence required; absent values remain unknown |
| Licence | References to exact-version licence evidence by artifact scope | Not a family-wide string; weights, code and other artifacts can differ |
| Licence Restrictions | Explicit restrictions, attribution and intended-use conditions | Preserve source text/evidence and reviewer assessment; unknown terms are not treated as permissive |

Additional domain fields are needed to make the source-required information auditable: internal model/revision/artifact identifiers; artifact role and filename; immutable repository revision; publisher and repository references; source and retrieval timestamps; redirect history; byte size; digest evidence reference; signature/authenticity evidence reference where available; licence document references; assessment reviewer/date; usage context; compatibility evidence references; and current review/eligibility outcome.

The exact serialized field names, enum vocabulary and schema version are finalized in the child data-contract task WP-MODEL-002. This parent baseline intentionally does not pre-empt that child’s ownership.

### 4. Provenance and approved-source rules

Four different statements must remain distinguishable:

1. **Publisher-declared:** a statement made by the model publisher, such as a model name, architecture, parameter count, supported task or hardware recommendation.
2. **Repository-observed:** metadata and content observed at a repository location at a recorded time and exact revision.
3. **Retrieved-byte evidence:** what the client actually received, including byte count and artifact-level integrity evidence.
4. **Authenticity/reviewer assessment:** whether the source and artifact evidence is sufficient to trust the publisher/origin and approve the relevant operation.

These statements are related but not interchangeable. A publisher claim is not an independent measurement. A repository observation does not prove that the bytes later retrieved are identical. A digest match proves equality with the digest source used; it does not by itself prove who published the bytes.

An eligible source requires an explicit approved-origin record with publisher identity, canonical repository identity, allowed origin and the evidence supporting that approval. WP-MODEL-003 and WP-MODEL-009 own the detailed registry, allowlist and adapter rules. This parent does not create an initial allowlist or name an approved model host.

For each retrieval, the provenance record should capture the requested URI, final URI, every redirect, origin and host, retrieval time, requesting component, exact repository revision, artifact identity, observed size, transfer result and linked integrity evidence. A redirect or source-origin change must be visible and reviewed against the approved-origin rules. Redirects to an unknown or unapproved origin fail closed; an adapter must not silently fall back to another repository or revision.

A mutable branch, tag or “latest” pointer may be used for discovery only. It is not accepted as the exact revision for a verified catalogue entry until resolved to an immutable reference and rechecked. If an origin, publisher identity or revision cannot be established, the record remains unknown/pending and cannot be advertised as an approved source.

### 5. Artifact inventory, integrity and authenticity boundaries

An exact model revision is represented by an artifact manifest. Each manifest item identifies the artifact, its role, source URI, exact revision binding, expected size and any available integrity/authenticity evidence. The manifest must state whether its inventory is complete. Missing, extra, truncated, unexpected or revision-mismatched artifacts prevent the revision from passing the artifact gate.

Integrity and authenticity are separate:

- **Integrity/digest evidence** detects whether received bytes match a trusted expected digest for that exact artifact. It is bound to the exact revision and manifest item.
- **Authenticity/signature evidence** addresses whether the claimed publisher or trusted signer is entitled to assert that digest or artifact identity. A digest calculated locally, without a trusted comparison source, does not prove publisher authenticity.
- **Provenance evidence** describes where the metadata and bytes were observed or retrieved. It does not replace the integrity or authenticity checks.
- **Licence evidence** establishes the terms applicable to an exact revision/artifact scope. Passing integrity does not grant permission to execute, distribute or commercially use the artifact.

The digest algorithm, signature scheme, trusted key distribution, root-of-trust and rotation/revocation policy are not selected here. They require the appropriate security/cryptographic decision and implementation work. WP-MODEL-004 owns the verification module; WP-MODEL-011 owns the digest/signature verification contract; WP-MODEL-012 owns manifest consistency, interrupted-transfer recovery and quarantine behavior.

The required domain outcome is fail-closed: a mismatched, truncated, incomplete, untrusted or unverifiable artifact cannot be promoted to an active model. The rejected material remains identifiable for audit and is isolated from the verified cache. A retry must not silently replace a previously verified artifact with unverified partial data. These are required future behaviors, not claims of currently implemented controls.

### 6. Exact-version licence evidence and review

Licence review is performed for an exact model revision and its associated artifact scope. The review must not infer that all releases in a model family share the same terms. At minimum, it distinguishes model weights and code. Tokenizer, configuration, documentation, adapters or other bundled artifacts are included when they have separate licence or usage conditions.

A review record identifies:

- model identity, exact immutable revision and each artifact or artifact group in scope;
- licence name/identifier as stated by the primary source, without normalizing away additional terms;
- primary licence text URI, source/origin, retrieval date and a retained document or content digest reference;
- publisher-provided terms of use, acceptable-use policy and any separate restrictions;
- reviewer identity, review date and review scope;
- required attribution, notices and redistribution obligations;
- restrictions or conditions relevant to commercial service, transfer to other nodes, caching, redistribution and user download;
- unresolved, conflicting, missing or ambiguous terms and the person/authority needed to resolve them.

A licence label alone is insufficient when the publisher also imposes separate terms. The weights, code and related artifacts must be assessed within their actual scopes. A later revision requires a new assessment or an explicitly evidenced determination that the previous evidence still applies; a family-level decision must never be silently inherited.

This contract is an evidence and workflow requirement, not legal advice or legal clearance. Unknown, conflicting or ambiguous terms remain unresolved and block the affected use pending competent review. WP-MODEL-005 owns the licence decision and eligibility policy; WP-MODEL-013 owns the exact-version evidence register; WP-MODEL-014 owns the usage-context restrictions. No model is approved by this parent report.

### 7. Context-specific deployment eligibility

Eligibility is a decision per exact revision and intended use. The required contexts are independent:

| Usage context | Question to be answered | Default when required evidence is unknown |
|---|---|---|
| Local inference | May this exact revision be downloaded/loaded and used locally under its applicable terms? | Block the affected action pending review |
| Commercial service | May the operator provide inference as a paid or commercial service using this revision? | Block commercial service pending review |
| Redistribution | May the model artifacts be redistributed to other parties? | Block redistribution pending review |
| Transfer to compute nodes | May the exact required artifacts or weights be transferred to participating nodes for distributed execution? | Block node transfer pending review |
| Node caching | May a node retain/cache the artifacts, and under what limits or retention terms? | Block caching pending review |
| User download | May the application offer the artifact for direct user download? | Block user download pending review |

Each assessment records one of the domain outcomes allow, restrict, block or unknown, together with the evidence, scope, restrictions and reviewer. “Restrict” means the use is conditional and its conditions must be explicit and enforceable. “Unknown” is not equivalent to allow. A model permitted for local inference is not thereby approved for a commercial service, redistribution, transfer to nodes, node caching or user download. Likewise, a permission to download does not imply a permission to redistribute or execute commercially.

The catalogue must not advertise a context as eligible until its own evidence-backed decision exists. If a restriction cannot be enforced or the relevant condition is not understood, the affected operation remains blocked. The UI may display an unknown or pending review state, but it must not present that state as a successful approval.

### 8. Hardware and runtime compatibility evidence

Capability claims and machine measurements are separate evidence classes. The catalogue distinguishes publisher-supplied minimum/recommended requirements, repository-observed metadata, locally measured host capability, and benchmark-derived performance. Every numeric value records its unit, source, collection/test method, timestamp, exact-revision scope and confidence/limitations.

Memory quantities use explicit byte units. RAM and VRAM remain separate. CPU/GPU model and capability, storage capacity, download size, driver/runtime observations, context configuration and other relevant constraints are recorded only where evidence exists. “Unknown” must not be encoded as zero, a guessed default or an unqualified compatible result.

The source describes a preliminary 20% margin for the Hardware Compatibility Test and explicitly says this must be validated by real benchmarks. Therefore, 20% is a provisional source rule, not a validated universal performance or compatibility guarantee. The later compatibility work must benchmark representative hardware and workloads before treating a margin as normative. A minimum-resource pass, an additional margin and observed performance are three different statements.

Runtime and format compatibility are independent of licence eligibility. A model can be licensed for a context while not being executable on a particular host; a technically compatible model can remain legally or policy-ineligible for the intended context. WP-MODEL-006 owns the compatibility matrix, WP-MODEL-015 its versioned runtime/format/hardware mapping, and WP-MODEL-016 deterministic preflight outcomes. No inference engine, framework, quantization default or Windows runtime is selected by this parent task.

### 9. Distributed execution boundary

The product source identifies Pipeline Parallelism as the base distributed execution architecture: successive model layer/block segments are assigned to different computers and intermediate outputs flow to the next segment. This must not be re-described as Tensor Parallelism, which splits work within a layer and has different communication requirements.

The model catalogue can express the evidence needed to determine whether a revision is a candidate for distributed use, but it does not define the partitioning algorithm, a model-specific smallest executable unit, or a supported node count. Those remain open decisions in source §31.1 and must be resolved by their owning architecture/runtime tasks and owner decisions.

Distributed eligibility additionally requires the exact licence and policy decision for transfer to compute nodes and node caching. Local-inference eligibility is never a substitute. The compute-network management/ownership layer remains distinct from the model's internal architecture and from the separate blockchain network.

### 10. Unknown values, failure outcomes and safe fallbacks

The baseline requires explicit treatment of incomplete evidence:

| Condition | Required domain outcome | Safe fallback |
|---|---|---|
| Publisher or official origin not verified | Source remains unknown/unapproved | Do not offer the revision as approved; request source review |
| Revision is mutable or cannot be pinned | Revision remains unverified | Do not mark the revision as verified or activate it |
| Redirect leaves the approved-origin boundary | Retrieval is rejected pending review | Stop transfer; do not silently follow or switch sources |
| Artifact inventory is incomplete or revision binding differs | Manifest remains incomplete/invalid | Reject promotion; retain diagnostic evidence |
| Digest evidence is absent or mismatched | Integrity gate is not passed | Isolate/quarantine the artifact; do not load it |
| Digest matches but signer/source authenticity is unknown | Integrity evidence alone is insufficient | Keep authenticity pending; do not claim publisher verification |
| Licence terms are missing, ambiguous or conflict | Affected context is unknown/blocked | Request review; do not infer permission |
| Hardware/runtime information is missing or stale | Compatibility is unknown | Require updated preflight/measurement; do not assume compatible |
| A 20% margin has not been benchmark-validated | Margin remains provisional | Report the source rule as provisional, not as measured performance |

An unknown is a first-class evidence outcome. It is never silently converted into a permissive default. Retry, refresh, re-review and quarantine details are refined in the child implementation/security tasks; this parent defines the acceptance boundary only.

### 11. Feasibility, resources and sequencing

The domain baseline is technically feasible as a sequence of bounded contracts and review records. It does not require the project to select a concrete model, runtime or legal policy before defining generic identity and evidence structures.

Required resource categories are identifiable, but quantities and cost/time estimates are not evidence-backed at this stage:
- authoritative publisher/repository metadata and immutable revision references;
- artifact storage and transfer capacity, with per-file and aggregate byte accounting;
- hardware profiles and repeatable benchmark environments for CPU, GPU, RAM, VRAM, storage and network behavior;
- source/license document retention and reviewer/legal expertise for ambiguous terms;
- security expertise for artifact trust, signature/key lifecycle and quarantine design;
- engineering effort for schema, adapters, integrity checks, licence records and compatibility/preflight children;
- CI and reproducible validation infrastructure for the later implementation tasks.

No duration, budget, throughput, supported model count or operational capacity is estimated without benchmark, staffing, storage and workload evidence. The order is dependency-driven: this parent establishes the shared baseline; WP-MODEL-002..006 refine their assigned contracts/implementations; leaf tasks implement or specify the individual outputs. The sequence is not an approval to parallelize tasks or to bypass graph prerequisites.

### 12. Downstream output and ownership map

| Child work package | Owner | Consumed parent boundary / child-owned output |
|---|---|---|
| WP-MODEL-002 | Project Mapping Engineer | Canonical model metadata schema and field dictionary |
| WP-MODEL-003 | Execution Engineer | Approved-source registry and acquisition adapters |
| WP-MODEL-004 | Execution Engineer | Model-file integrity verification implementation |
| WP-MODEL-005 | Feasibility Engineer | Version-specific licence assessment and eligibility policy |
| WP-MODEL-006 | Execution Engineer | Model/runtime/quantization compatibility matrix |
| WP-MODEL-007 | Project Mapping Engineer | Model identity, exact version and provenance schema |
| WP-MODEL-008 | Project Mapping Engineer | Hardware, task, quantization and licence metadata fields |
| WP-MODEL-009 | Execution Engineer | Approved origin and immutable revision policy |
| WP-MODEL-010 | Execution Engineer | Acquisition adapter behavior and failure handling |
| WP-MODEL-011 | Execution Engineer | Streaming artifact digest/signature verification contract |
| WP-MODEL-012 | Execution Engineer | Manifest consistency, interrupted-download and quarantine rules |
| WP-MODEL-013 | Feasibility Engineer | Exact-version licence evidence register |
| WP-MODEL-014 | Feasibility Engineer | Usage-context eligibility and distribution restrictions |
| WP-MODEL-015 | Execution Engineer | Runtime, format and hardware compatibility grid |
| WP-MODEL-016 | Execution Engineer | Preflight rejection and compatibility evidence |

WP-MODEL-001 defines shared vocabulary, invariants, evidence requirements and acceptance boundaries. It does not absorb child ownership, implement adapters/verifiers, approve model-specific legal rights or duplicate child deliverables. The child task definitions remain authoritative for their own detailed outputs and acceptance checks.

### 13. Explicitly open decisions and approval dependencies

The following remain open and are not decided by this draft:

- initial model families, exact model versions and supported modalities;
- model-specific smallest pipeline execution unit and future Tensor Parallelism support;
- maximum nodes per network and multi-network membership behavior;
- Windows product framework, product target and inference runtime; the current Windows Build manifest remains pending decision and owner approval under WP-ARCH-020;
- digest/signature algorithms, signer trust roots, key lifecycle and source allowlist approval;
- legal interpretation, model-specific licence clearance and any disputed or conflicting usage terms;
- benchmark-derived compatibility margins and supported hardware profiles.

A later task must provide evidence and, where required, an owner decision before any of these become approved. This draft does not change the read-only source, dependency graph, task catalog, Windows manifest or product implementation.

### 14. Feasibility Engineer review result and hand-off

The first domain baseline covers the source-required catalogue fields, exact revision identity, evidence/provenance separation, artifact integrity versus authenticity, exact-version licence evidence, context-specific eligibility, capability/measurement distinctions, provisional hardware margin, distributed Pipeline Parallelism boundary and explicit open decisions.

The following role outcomes are recorded as evidence-backed findings:
- **FE-01:** Windows-first and source/architecture constraints are explicit; no unapproved runtime or model choice is required for the generic baseline.
- **FE-02:** Task sequencing is dependency-driven. Numerical effort/duration estimates are deliberately withheld because no validated staffing, benchmark, storage or workload data supports them.
- **FE-03:** Required resource categories are identified; numerical capacities and cost estimates remain unknown.
- **FE-04:** Official-source, immutable revision, legal review, Windows owner approval, security and benchmark dependencies are identified.
- **FE-05:** Assumptions are separated from observations; each open value is paired with the evidence needed to close it.
- **FE-06:** Missing information and uncertainty are explicit; unsupported estimates and approvals are not asserted.
- **FE-07:** Safe fallbacks are defined for unapproved sources, mutable revisions, unknown licence terms, missing integrity evidence and stale hardware/runtime evidence.

This is a draft hand-off, not final Task acceptance. Safety Engineer must review supply-chain threats, artifact tampering, trust boundaries, quarantine/fail-closed behavior and licence-use risk. Project Mapping Engineer remains the final role and must reconcile all role work logs, map partitions and source-to-task traceability. The overall WP-MODEL-001 status remains in_progress until all acceptance criteria and required verification gates are independently checked.


## WP-AI-LOCAL-001 — Local execution domain baseline (OUT-001, Execution Engineer draft)

**Task:** WP-AI-LOCAL-001 — Local model compatibility, installation and inference  
**Authoring role:** Execution Engineer, normal activation 1/1; same-assistant, role-scoped execution (not an independent Agent run)  
**Baseline revision:** source and task inputs inspected at main commit \`c2415e17c73dc1ca86275e8435c1fced7b3865d6\`  
**Date:** 2026-12-08  
**Status:** substantive domain draft for Safety Engineer review and final Project Mapping hand-back. This is a target specification, not evidence of implemented product behavior, a selected runtime, a completed benchmark, or final Task acceptance.

### 1. Scope and governing invariants

This baseline defines the local model execution boundary and the contracts that the child work packages refine. It is derived from the read-only product source, Sections 2, 5.1–5.3 and 29; the accepted application-shell baseline (WP-APP-001); the accepted model identity/provenance/licence baseline (WP-MODEL-001); the selected Catalog entry; the local execution work breakdown; and the current Windows Build Manifest.

The following invariants govern every local execution path:

1. **Host-local inference:** after a model is available and verified, inference runs on the user's own Windows host. It does not require joining or creating an AI Compute Network, using volunteer compute nodes, or participating in the Blockchain Network.
2. **Infrastructure separation:** local inference, distributed Pipeline Parallelism, and blockchain/ownership operations remain distinct domains. Local inference must not silently become distributed inference or blockchain-dependent because of a missing local resource or runtime failure.
3. **Exact model identity:** every local session is bound to an exact model revision and the exact artifact set made available to the runtime. A display name, mutable tag, or model-family name is not a sufficient identity.
4. **Separate eligibility gates:** source/provenance, artifact integrity, publisher authenticity, licence/usage eligibility, host compatibility, and runtime readiness are separate checks. Passing one does not imply another.
5. **Evidence before activation:** incomplete, corrupted, unauthenticated, unpinned, or locally ineligible artifacts cannot be activated. Unknown mandatory hardware/runtime evidence cannot be treated as a successful compatibility result.
6. **No technology assumption:** no Windows UI framework, inference engine, driver stack, runtime, cryptographic algorithm, trusted signer, or product target is selected here. The Windows Manifest remains \`pending_decision\` pending WP-ARCH-020 and owner approval.
7. **Specification versus implementation:** the components, states, rules, and controls below describe the required target behavior. They are not claims that product source code, a Windows executable, a runtime, a downloader, a verifier, or an operational security control currently exists.

### 2. Logical boundary and responsibility model

The local execution path is entered through the existing **AI Workspace → Run Model Locally** destination. WP-APP-001 owns the accepted application shell and navigation baseline; this Task does not redesign screens or add a competing entry point.

The following are logical responsibilities, not approved source-module names or a mandated process topology:

| Responsibility | Required behavior and ownership boundary |
|---|---|
| Local model selection | Present only model revisions whose catalogue identity and local-use eligibility can be inspected. Consume the model-domain contract from WP-MODEL-001; do not make a model-family or licence decision here. |
| Host capability inventory | Collect and normalize CPU, GPU, RAM, VRAM, storage, driver and runtime observations with provenance, units, timestamps and explicit unavailable values. Detailed probe and snapshot contracts belong to WP-AI-LOCAL-002 / WP-AI-LOCAL-007 / WP-AI-LOCAL-008. |
| Compatibility evaluation | Compare the exact revision's required resources and runtime constraints with a time-bound host snapshot. Apply the source-defined three outcomes deterministically. Detailed thresholds and benchmark calibration belong to WP-AI-LOCAL-003 / WP-AI-LOCAL-009 / WP-AI-LOCAL-010. |
| Acquisition and verified cache | Retrieve the exact approved revision and its complete artifact manifest; track transfer, resume and cancellation; verify before atomic activation; protect active/pinned artifacts from unsafe cleanup. Detailed contracts belong to WP-AI-LOCAL-004 / WP-AI-LOCAL-011 / WP-AI-LOCAL-012 / WP-AI-LOCAL-013. |
| Runtime adapter and lifecycle | Isolate application-facing model operations from provider-specific runtime details. Bind load/run/stream/stop/close to the verified revision and manage memory reservation and release. Detailed contracts belong to WP-AI-LOCAL-005 / WP-AI-LOCAL-014 / WP-AI-LOCAL-015 / WP-AI-LOCAL-016. |
| Local session and context | Keep session identity, ordered messages, context capacity, cancellation and response state bound to the selected model revision and local runtime. Detailed contracts belong to WP-AI-LOCAL-006 / WP-AI-LOCAL-017 / WP-AI-LOCAL-018. |
| Safety and final traceability | Review local-data trust boundaries, supply-chain threats, fail-closed behavior and diagnostic exposure; then map source requirements to components, child tasks and acceptance evidence. Safety Engineer owns OUT-002; Project Mapping Engineer owns OUT-003 and the final mapping gate. |

These responsibilities may be realized by more than one implementation component later. The exact module boundaries, public interfaces, process placement and technology selection remain subject to the owning child tasks and the approved product architecture.

### 3. Host hardware and runtime inventory contract

A compatibility decision must use a normalized, revision-bound host snapshot. At minimum the inventory covers every source-required dimension:

| Dimension | Required observation | Evidence and unknown handling |
|---|---|---|
| CPU | Detected processor identity and the capabilities relevant to the selected model/runtime requirement | Distinguish directly detected facts from inferred or publisher-declared support. Do not invent a CPU capability when a probe is unavailable. |
| GPU | Each detected accelerator, device identity and only those capabilities required by the exact model/runtime combination | Represent multiple devices independently. Do not assume that memory or compute capacity can be pooled across devices unless the approved runtime and measured behavior establish that capability. |
| RAM | Total and currently available host memory, with explicit byte units | Keep capacity and current availability distinct. Missing telemetry is unavailable, not zero. |
| VRAM | Per-device total and currently available accelerator memory, with explicit byte units | Do not merge VRAM with RAM or silently sum devices. Record the device to which each value belongs. |
| Storage | Available capacity at the target model/cache location and the required space for the exact artifact set and installation operation | Storage requirement must be tied to the exact artifact manifest and operation; partial download size is not the final installed footprint. |
| GPU driver | Observed provider/device driver identity and version, when applicable | Compare against explicit compatibility evidence for the selected runtime/model. Do not assume a universal vendor or driver minimum. |
| Runtime compatibility | Whether the selected, owner-approved runtime supports the exact host/device/model format and required operations | A missing runtime, unknown compatibility, or unapproved runtime is not a pass. WP-ARCH-020 controls the Windows technology decision; WP-AI-LOCAL-005 refines the adapter contract. |
| Model/context capacity | Required model working memory and context-related execution capacity for the exact revision, format/quantization and requested context configuration | Separate publisher claims, repository observations, estimates and measured values. Do not invent a context limit or treat a model's advertised maximum as proof that the host can execute it. |

Each collected value must retain, as applicable: value; canonical unit; device/resource identity; collection method or probe; observed time; source/provenance class; confidence or limitation; and whether it is measured, detected, publisher-declared, inferred, estimated or benchmark-derived. Unavailable and stale data must remain explicit. Child work packages own exact field names, normalization rules, probe APIs, permission behavior and snapshot invalidation.

A compatibility snapshot is time-bound. Material host changes (for example, driver/runtime changes, device availability changes, or a substantial reduction in free memory/storage) require re-evaluation before a new load or other affected operation. The invalidation policy and exact trigger list are refined by the inventory and preflight children; this parent does not select operating-system APIs.

### 4. Deterministic compatibility outcome

The source defines exactly three compatibility outcomes. The provisional headroom rule is 20%; it is not a benchmark-validated guarantee.

Let each mandatory numeric resource \(r\) have a model/runtime requirement \(M_r\) and a host observation \(H_r\), expressed in the same canonical unit and tied to the same revision, configuration and host snapshot. Let \(Q\) be the set of mandatory non-numeric compatibility predicates, such as required driver/runtime support.

Before issuing an outcome, the evaluator must establish that every mandatory requirement and observation is available and current. If a mandatory input is missing, stale, incomparable or untrusted, the evaluation is **incomplete**: do not emit any of the three compatibility outcomes and do not load the model. Incomplete is an evidence/evaluation condition, not a fourth compatibility class.

When the evidence is complete:

- **Not Compatible:** at least one mandatory minimum is not met (\(H_r < M_r\)), or a required driver/runtime/model capability is explicitly unsupported.
- **Compatible:** every mandatory minimum and non-numeric predicate passes, and every mandatory numeric resource has at least 20% headroom (\(H_r \geq 1.20 \times M_r\)).
- **Compatible with Performance Warning:** every mandatory minimum and non-numeric predicate passes, but at least one mandatory numeric resource is below the provisional 20% headroom (\(M_r \leq H_r < 1.20 \times M_r\)).

Equality at the 1.20 boundary satisfies the source's 20% rule. A warning is not an incompatible result, but neither result predicts latency, tokens per second or sustained performance. The source explicitly requires real benchmarking before treating the margin as calibrated. WP-AI-LOCAL-009 owns the decision parameter register and WP-AI-LOCAL-010 owns the repeatable benchmark protocol and calibration evidence.

The evaluator must return the outcome together with the exact model revision, requirement profile, host snapshot reference, failed/marginal dimensions and actionable reasons. It must not collapse missing telemetry into a compatible state or hide the resource that caused a warning.

### 5. Exact-revision acquisition, verification and activation

The local acquisition flow consumes WP-MODEL-001's exact-version identity, provenance, artifact-integrity/authenticity and context-specific usage-eligibility evidence. The required sequence is:

1. Resolve a model to an immutable revision and a complete revision-bound artifact manifest. A mutable branch, floating tag or display label may assist discovery but cannot identify the revision to be activated.
2. Confirm that the source/origin is approved for the exact operation and that local-inference usage eligibility is separately evidenced for the relevant revision and artifact scope. Eligibility for local inference does not imply permission for commercial service, transfer to compute nodes, node caching, redistribution or user download.
3. Preflight target storage and the exact artifact set before transfer. Report expected total bytes and available capacity using the same units; an incomplete manifest is not a complete storage estimate.
4. Acquire artifacts from the approved source while retaining requested/final locations, redirects, exact revision binding, observed byte counts and transfer results. A redirect to an unknown/unapproved origin or a revision change must fail closed.
5. Permit resume only for the same immutable revision and artifact identity. A partial, interrupted or cancelled transfer is never a loadable or active model.
6. Verify completeness and exact manifest consistency. Keep byte-integrity evidence separate from publisher/source authenticity and licence eligibility. A locally calculated digest without a trusted expected value does not establish publisher authenticity. This Task does not choose a digest/signature algorithm or trust root.
7. Stage verified artifacts separately from the active cache and promote them atomically only after every required gate passes. A partially verified set must not become visible to the runtime as an available model.
8. Preserve a clear failure/quarantine and retry path. A retry must not silently overwrite a previously verified artifact with partial or revision-mismatched bytes.

The acquisition path may need network access to retrieve approved model artifacts or current catalogue evidence. That does not change the execution boundary: prompts, conversation context and inference intermediates are not sent to volunteer compute nodes or the blockchain for local inference. Detailed transfer states, atomic installation, cache references, cleanup and retention behavior belong to WP-AI-LOCAL-004 and its children.

### 6. Runtime and model lifecycle contract

No runtime provider or Windows framework is selected by this parent. Once WP-ARCH-020 has an owner-approved decision and the relevant child contracts are complete, the application-facing adapter must expose the required operations without coupling application services to provider-specific internals: open/load a verified revision, execute inference, stream or return output as supported, stop/cancel work, and close/unload the model.

The minimum lifecycle vocabulary is aligned with the assigned runtime child: \`unloaded\`, \`loading\`, \`ready\`, \`running\`, \`unloading\` and \`failed\`. Guarded transitions must preserve these invariants:

- Loading is permitted only for an available, verified, locally eligible exact revision after a complete compatibility preflight.
- A session is pinned to the same revision and runtime instance used to load it; a model update cannot silently replace the revision during an active session.
- The runtime reports whether memory/resource reservation succeeded before declaring the model ready.
- Only a ready model may accept inference work. Concurrent operations must follow an explicit runtime capability/serialization contract; unsupported concurrency is rejected rather than assumed.
- Stop/cancel must have an observable acknowledgement or an explicit failure/timeout result. A cancelled or failed response must not be represented as a complete answer.
- Unload and every failure path release resources that were reserved by the operation. Cleanup must not delete an artifact referenced by an active session.
- A runtime crash or unsupported operation must be contained and reported without corrupting unrelated application state or leaking sensitive prompt/model data through diagnostics.

Exact process isolation, filesystem/network permissions, concurrency policy, resource limits, error codes, retry rules and provider capability declarations are child-owned contracts. No sandbox technology or host API is selected here.

### 7. Local session, context and response behavior

A local conversation session must bind at least to a stable session identity, one exact model revision, the local runtime/model instance, ordered message history and the effective context configuration. The actual field schema and persistence policy belong to WP-AI-LOCAL-006 / WP-AI-LOCAL-017.

The session contract must make these cases explicit:

- Context capacity is derived from the exact model/runtime/configuration and actual host constraints; it is not a fixed global assumption.
- Context overflow or truncation is explicit and reviewable. The implementation must not silently discard or reorder messages while presenting the result as complete.
- Separate sessions cannot read or mutate each other's messages, context, cancellation state or intermediate output.
- A model revision change creates an explicit new binding/transition; it must not rewrite the identity of an existing session.
- Cancellation identifies the affected request/turn and has a defined acknowledgement/failure result. A retry must not duplicate a completed turn or silently reuse a cancelled request.
- Partial streamed output, a stopped response, and a completed response are distinct states. Only a completed response may be presented as final.
- Resource release after completion, cancellation, failure or session closure must be coordinated with the runtime lifecycle and active-session references.

The precise session retention, persistence, synchronization and backup policy remains open unless an authoritative source or an owner-approved decision specifies it. This parent does not invent cloud synchronization or a retention period.

### 8. Local-data and trust boundaries

For local inference, the following data remains within the host's local application/runtime boundary unless a separate, explicit and approved operation establishes another destination:

- user prompts, conversation messages and session context;
- local model artifacts and verified cache content;
- runtime inputs, local intermediate buffers and generated outputs;
- local diagnostics and metadata that could reveal prompts, filenames or private model information.

The local inference path must not forward those data to volunteer compute nodes, the AI Compute Network, or the Blockchain Network. Blockchain records are not a storage destination for prompts, model weights, private files or conversation context. Creating/joining a compute network is a separate user action and does not authorize local-session data transfer.

Acquisition of public/approved model artifacts and refresh of public catalogue metadata are separate network operations. Their network use does not authorize prompt upload, cloud inference, telemetry of sensitive payloads or remote failover. A local resource or runtime failure must return a local error/recovery state; it must not silently switch to distributed execution.

Diagnostics should expose actionable error codes and resource facts while redacting prompts, message content, secrets, private file contents and other sensitive payloads. Real credentials, private keys, recovery material and tokens must not be written to repository files or ordinary logs. The exact isolation controls, retention, encryption, consent and telemetry policy remain subject to Safety Engineer review and their owning security/privacy tasks. Requirements described here are not evidence of deployed enforcement.

### 9. Failure and recovery requirements

| Condition | Required outcome | Recovery boundary |
|---|---|---|
| Required hardware measurement is unavailable or stale | Compatibility evaluation remains incomplete; no compatibility pass and no load | Refresh/repair the relevant probe or request the missing measurement; never substitute zero or a guessed value |
| Critical CPU/GPU/memory/storage minimum is unmet | Not Compatible; block model load | Explain the failed dimension and identify the requirement/observation used |
| Driver or approved-runtime capability is explicitly unsupported | Not Compatible; reject preflight | Update only through an approved compatibility path; do not install or select an unapproved runtime |
| Insufficient storage before/during transfer | Do not activate; stop or reject transfer safely | Recalculate from the exact manifest; cleanup only artifacts proven unused and eligible for eviction |
| Transfer interruption or cancellation | Keep partial content non-loadable and non-active | Resume only the identical immutable artifact or discard/quarantine according to the child policy |
| Redirect, source or revision changes unexpectedly | Reject the affected acquisition | Preserve diagnostic provenance; require approved-origin/revision review |
| Artifact manifest is incomplete or inconsistent | Verification fails; no promotion | Re-fetch/reconcile the exact manifest; do not fill missing entries by assumption |
| Digest mismatch or missing trusted integrity evidence | Integrity gate fails; isolate/quarantine artifact | Reacquire from the approved source and verify again; never load the rejected bytes |
| Integrity passes but authenticity is unknown | Artifact is not eligible for activation | Obtain the required publisher/signer trust evidence; digest equality alone is insufficient |
| Local-use licence evidence is missing, ambiguous or restrictive | Local-use eligibility remains unknown/blocked | Refer to the exact-version assessment/owner review; do not infer permission from another use context |
| Runtime load fails or memory reservation is insufficient | Enter failed/recoverable state; release acquired reservations | Report the exact failure dimension, preserve session integrity and allow a controlled retry after preflight |
| Runtime crashes or returns an unsupported operation | Contain the failure; do not corrupt unrelated application state | Close/reinitialize only through the defined runtime recovery path; retain redacted diagnostics |
| User cancels inference | Stop or explicitly report inability/timeout; partial output is not final | Release operation resources and permit retry without duplicating a turn |
| Session/context limit is exceeded | Do not silently drop or reorder context | Return an explicit capacity/overflow result and apply only an approved context policy |

The exact timeout values, retry counts, backoff, quarantine retention, cache eviction policy and recovery UI are not selected here. The owning child tasks must define measurable behavior and tests before implementation acceptance.

### 10. Child ownership and hand-off map

| Child work package | Parent responsibility delegated to the child |
|---|---|
| WP-AI-LOCAL-002 | Hardware/runtime inventory boundary; WP-AI-LOCAL-007 probes and WP-AI-LOCAL-008 normalized snapshot/provenance |
| WP-AI-LOCAL-003 | Deterministic compatibility parameters and benchmark calibration; WP-AI-LOCAL-009 thresholds and WP-AI-LOCAL-010 benchmark protocol |
| WP-AI-LOCAL-004 | Transfer, install and verified-cache lifecycle; WP-AI-LOCAL-011 progress/resume/cancel, WP-AI-LOCAL-012 atomic activation and WP-AI-LOCAL-013 safe cache cleanup |
| WP-AI-LOCAL-005 | Runtime adapter and model lifecycle; WP-AI-LOCAL-014 adapter, WP-AI-LOCAL-015 load/unload/memory state machine and WP-AI-LOCAL-016 isolation/failure containment |
| WP-AI-LOCAL-006 | Local session/context/cancellation; WP-AI-LOCAL-017 identity/order/context and WP-AI-LOCAL-018 cancellation/retry/response presentation |

The parent establishes shared invariants and interfaces; it does not absorb child deliverables, implement their behavior, or change their ownership. WP-MODEL-001 remains the provider of model identity/provenance/licence evidence. WP-APP-001 remains the accepted shell/navigation baseline. Safety Engineer owns the separate safety review (OUT-002); Project Mapping Engineer owns final requirement/component/interface/child traceability (OUT-003).

### 11. Source risks and operational implications

The source's technical risk section (Section 29) identifies network latency and heterogeneous hardware as constraints on distributed Pipeline Parallelism; node disconnection as a recovery concern; management-data centralization as a potential single point of failure; and the need for real benchmarks rather than assuming that pooled commodity computers behave like a datacenter.

For this local execution baseline, these risks are applied without mixing domains:

- Network latency and remote-node availability affect distributed execution, not the local inference path defined here. A local session does not depend on remote-node liveness.
- Local hardware heterogeneity is addressed through measured host inventory and exact-revision preflight; it is not solved by assuming one universal CPU/GPU profile.
- Benchmarks are required to calibrate performance and the provisional 20% margin. A compatibility label alone is not a performance guarantee.
- Management data protection/backup remains a separate application-level concern. This Task does not decide a central-management replication or backup architecture.
- Correctness of complex model output is not established by a successful load or hardware preflight; output validation and model-specific evaluation remain separate concerns.

### 12. Open decisions deliberately preserved

The following decisions remain open and must be resolved only by their owning task or the required owner approval:

- Windows product framework, product target, Source Root and Windows build commands: WP-ARCH-020 and explicit owner approval.
- Inference runtime/engine, provider, supported model formats and any GPU-specific runtime requirements: the approved architecture and runtime child tasks; no provider is selected here.
- Exact probe APIs, supported device matrix, driver compatibility registry, resource reservation policy and concurrency guarantees: the relevant inventory/runtime children.
- Benchmark workloads, representative host matrix, calibrated margin and performance service levels: WP-AI-LOCAL-010 and the required evidence/approval.
- Digest/signature algorithms, signer trust roots, key distribution/rotation and approved-source policy: the model/security owners.
- Model-specific legal interpretation and local/commercial/distribution eligibility: exact-version licence review and competent owner/reviewer.
- Session persistence, retention, backup, synchronization, telemetry and local encryption policy: authoritative source and security/privacy decision owners.
- Runtime isolation technology, filesystem/network policy, diagnostic retention and crash reporting: Safety Engineer review and the owning implementation tasks.

No open decision is silently converted into a product requirement that selects a technology or grants permission.

### 13. Acceptance trace for OUT-001

| Parent acceptance | Evidence provided by this draft |
|---|---|
| ACC-001 — Local execution boundary and ownership | Sections 1–2 and 8 distinguish host-local inference from compute-network and blockchain operation and identify logical responsibilities |
| ACC-002 — Complete hardware inventory | Section 3 covers CPU, GPU, RAM, VRAM, storage, drivers, runtime and model/context capacity with measurement/provenance expectations |
| ACC-003 — Three compatibility outcomes | Section 4 defines the source's three outcomes, deterministic boundaries, provisional 20% margin and incomplete-evidence handling |
| ACC-004 — Exact-revision acquisition and fail-closed verification | Section 5 separates source, revision, integrity, authenticity, licence and atomic activation |
| ACC-005 — Runtime lifecycle without technology selection | Section 6 defines the adapter boundary and lifecycle while preserving WP-ARCH-020 approval |
| ACC-006 — Session/context behavior | Section 7 defines model binding, ordering, context, isolation, cancellation and response state |
| ACC-007 — Failure/recovery requirements | Sections 8–9 define local-data boundaries and explicit failure/recovery outcomes |
| ACC-008 — Child ownership and open decisions | Sections 10–12 preserve child scope and enumerate unresolved decisions |

**OUT-001 state:** substantive draft created in this existing canonical destination. Safety review, independent Senior Engineer acceptance, the exact-main repository quality gate, and final Project Mapping hand-back remain pending. The Task remains \`in_progress\`. No Windows source code, executable, runtime, model download, hardware benchmark, product Build, Publish or Smoke Test is claimed.



## WP-AI-LOCAL-001 — Feasibility Engineer assessment addendum (FE-001)

**Role:** Feasibility Engineer — the single normal activation for this Task  
**Task type:** Domain baseline / specification gate; no product feature implementation  
**Review basis:** accepted OUT-001; read-only source §§2, 5 and 29; Task Catalog entry; 01-architecture-desktop-and-ai.md; current dependency graph; accepted WP-APP-001 and WP-MODEL-001 records; current Windows Build Manifest; recursive Git tree  
**Assessment date:** 2026-12-08  
**Classification:** Observed facts, source constraints, qualitative estimates and unresolved assumptions are separated below. No numerical duration, price, hardware performance or benchmark result is invented.

### 14. Feasibility assessment and implementation-readiness boundary

#### 14.1 Executive feasibility conclusion

The **domain-baseline task is feasible as a specification activity**: the source supplies the functional constraints; WP-INIT-002, WP-APP-001 and WP-MODEL-001 are accepted direct prerequisites; the work is decomposed into bounded child packages; and canonical destinations plus repository quality CI exist.

The **Windows local-inference product capability is not yet demonstrated as executable**. The current Build Manifest is **pending_decision**, with approval false, no technology, no product target, no source roots, no Restore/Build/Test/Publish/Smoke Test commands, and no executable or installer paths. The complete inspected Git tree contains no application source or project files under Production/Development (no .cs, .xaml, .csproj, .sln, .cpp, .h, .js, .ts, .html, .css, or product Python module outside repository validation tools/tests). This is an observed absence in the inspected repository snapshot, not a claim about code on other developers' machines.

Therefore it is feasible to specify host inventory, deterministic compatibility, artifact acquisition, verified installation/cache, a runtime-adapter boundary, local sessions, failure behavior and privacy boundaries without choosing a technology. It is not yet possible to claim that a particular Windows host can load a selected model, that a GPU/driver/runtime combination is supported, or that the provisional 20% reserve predicts stable performance. Product implementation remains dependent on WP-ARCH-020 approval and exact-version model/source/licence evidence.

#### 14.2 Resource and measurement feasibility register

No physical Windows host was available for a controlled hardware probe. Actual measured values are therefore **not observed**; each row specifies evidence that later child tasks must produce.

| Resource | Required observation and unit | Feasibility / evidence requirement | Current evidence |
|---|---|---|---|
| CPU | Processor/device identity, architecture and required runtime capabilities; core/thread data only where required | Approved host probe; record method, time, source and unavailable state. Processor name alone is not model compatibility evidence. | Not measured; exact model/runtime requirement unselected |
| GPU | Each accelerator separately, device identity and required supported capabilities | Preserve per-device results; establish capability from an approved probe and runtime matrix. Do not pool device compute/memory without evidence. | No device inventory or supported-device matrix |
| RAM | Total and currently available physical memory in bytes | Distinguish total from current availability and reserve OS/application/runtime needs. | Not measured |
| VRAM | Total and currently available memory per GPU in bytes | Separate from RAM and other GPUs; record direct/runtime-reported/unavailable provenance. | Not measured |
| Storage | Available bytes at target model/cache volume and exact bytes for artifacts, staging, verification and activation | Calculate from the immutable artifact manifest, not display name or partial transfer size; staging/retained versions depend on cache policy. | No selected model manifest, installation path or storage probe |
| Driver | Exact device driver identity/version and required capability | Compare with an approved model/runtime compatibility matrix; version text alone is not approval. | Not measured; no driver compatibility registry |
| Runtime/model format | Exact owner-approved runtime/provider/version, supported artifact/quantization format, device backend and required operations | Selection through WP-ARCH-020 and runtime child; unknown/unsupported combinations remain ineligible. | No runtime/provider selected or installed |
| Model/context capacity | Exact revision, model format/quantization, required model memory and context configuration | Separate publisher claim, repository observation, estimate and measured peak memory; advertised context is not host capacity evidence. | No exact model revision or local runtime execution selected |
| Host availability | Availability, throttling or sustained-run evidence only where required by approved benchmark | Record environment and measurement duration; distinguish short warm-load from sustained inference. | No runtime benchmark or physical host run |

All numeric values require canonical units, resource/device identity, observation time, collection method, provenance class and explicit confidence/availability. Missing sensors are unavailable, not zero. Detected facts, publisher declarations, estimates and benchmark observations must remain distinct.

#### 14.3 Compatibility reserve and benchmark feasibility

The source-defined 20% headroom is a **provisional margin**, not a performance guarantee or calibrated safety factor. With \(M_r\) as the exact model/runtime requirement and \(H_r\) as a current, comparable host observation:

- Not Compatible: any mandatory minimum is not met, or a required driver/runtime predicate is explicitly unsupported.
- Compatible with Performance Warning: all minimums pass, but at least one resource has \(M_r \le H_r < 1.20M_r\).
- Compatible: every mandatory numeric resource has \(H_r \ge 1.20M_r\) and all non-numeric predicates pass.
- Incomplete evidence: a required value is absent, stale, untrusted or incomparable. This is not a fourth compatibility class and cannot pass.

Exactly \(1.20M_r\) satisfies the provisional margin. Calibration requires repeatable measurements on representative Windows hardware with fixed model revision, format/quantization, runtime and driver, context configuration, workload, warm-up, repetition count and concurrency. The benchmark protocol should separately record model-load time, time-to-first-token, generation throughput, peak RAM/VRAM usage, sustained behavior and failure/resource-release outcomes where supported. Results from dissimilar revisions, quantization or host/runtime configurations are not comparable as if equivalent.

WP-AI-LOCAL-009 owns the versioned threshold policy; WP-AI-LOCAL-010 owns the repeatable benchmark methodology. No margin has been calibrated here and no performance claim is made.

#### 14.4 Effort, sequencing and work-size estimate

A numeric elapsed-time estimate is **not defensible** because the approved Windows target, runtime/provider, exact model set, supported device matrix, team capacity, benchmark hardware availability and external-source constraints are not fixed. A calendar estimate would create false precision. The following relative sizes are qualitative planning estimates, not measured durations.

| Work package | Relative work size | Main effort driver | Entry condition / sequencing consequence |
|---|---|---|---|
| WP-AI-LOCAL-002 — hardware/runtime inventory | Medium–Large | Windows probe coverage, permissions, per-device normalization, missing/stale sensor behavior and versioned capability data | Depends on this parent plus granular WP-AI-LOCAL-007/008; runtime-specific fields depend on WP-ARCH-020 |
| WP-AI-LOCAL-003 — compatibility thresholds and benchmark calibration | Large | Representative hardware matrix, repeatable workloads, model/runtime combinations and calibration review | WP-AI-LOCAL-009 defines threshold policy; WP-AI-LOCAL-010 defines methodology; do not promote 20% early |
| WP-AI-LOCAL-004 — download, install and verified cache | Large | Large-file transfer/resume, immutable revision binding, authenticity/integrity gates, atomic activation and safe eviction | Requires exact-version source/manifest and licence inputs from WP-MODEL-001 plus WP-AI-LOCAL-011/012/013 |
| WP-AI-LOCAL-005 — runtime adapter and load/unload lifecycle | Large–Very Large | Approved runtime/provider, native dependencies, model-format support, resource reservation, isolation, crash containment and device matrix | No provider-specific implementation before WP-ARCH-020 and WP-AI-LOCAL-014/015/016 contracts |
| WP-AI-LOCAL-006 — local sessions, context and cancellation | Medium–Large | Session isolation, context accounting, persistence/retention decisions, ordered messages, streaming and cancellation/retry | Depends on approved runtime contract plus WP-AI-LOCAL-017/018 |

The parent Task is a domain-baseline/specification gate, not a request to implement these packages. These relative estimates do not substitute for child deliverables, and they do not justify opening child workspaces or marking children complete.

#### 14.5 Resource, economic, skill and maintenance requirements

**Hardware resources:** a representative test matrix should include CPU-only and supported accelerator paths only where exact model/runtime requirements make them eligible; different RAM/VRAM capacities; storage pressure; driver/runtime combinations; unavailable telemetry; and single-/multi-device configurations only where the approved runtime supports them. Specific machine count/models cannot be justified until the target model and runtime are approved.

**Engineering skills:** Windows platform integration and diagnostics; model catalogue/provenance/licence handling; device and memory telemetry; runtime adapter/native dependency integration; secure artifact acquisition/cache; state-machine/session design; privacy/security review; reproducible benchmark engineering; Windows CI/packaging and runtime test automation. The in-house versus third-party skill split remains open.

**Economic and operational cost drivers:** model-download bandwidth and storage footprint; local CPU/GPU power and thermal load; test-device acquisition/availability; Windows CI execution and artifact retention; runtime/provider support or commercial licensing if applicable; model-specific licence restrictions; driver/runtime maintenance; security review and update response. No prices, licence fees, support contracts or energy estimates are available from the repository evidence, so no cost total is presented. Local execution avoids a mandatory volunteer-compute transaction path, but it is not cost-free.

**Maintenance:** exact model revision and artifact-manifest tracking; source/provenance and licence re-review on revision changes; driver/runtime support matrix maintenance; invalidation of stale hardware snapshots; benchmark refresh after material model/runtime/driver changes; cache cleanup that protects active/pinned models; and security/diagnostic policy review after changes in the approved runtime or data boundary.

#### 14.6 External approvals and dependencies

| Dependency or approval | Why it matters | Owner / evidence route | Current status observed |
|---|---|---|---|
| WP-ARCH-020 and explicit owner approval | Selects Windows technology/product target and permits a configured Windows build; runtime selection follows the approved architecture | Owner decision recorded by WP-ARCH-020 and approved windows-product-build.json | Manifest pending_decision; approval false |
| WP-MODEL-001 exact-version identity/provenance/licence baseline | Supplies model identity, source and intended-use evidence; technical download does not grant legal permission | Model domain and exact-version review; separate local/commercial/distribution/caching contexts | Parent baseline accepted; no model-specific revision/licence selected or cleared by this Task |
| Approved model publisher/source and artifact evidence | Required for reproducible retrieval and trusted expected integrity/authenticity evidence | Model-source child tasks and Security owner | No selected artifact manifest, source allowlist or signer trust root |
| Windows host, OS permissions and device drivers | Determines what can be detected and which devices/runtime operations are possible | WP-AI-LOCAL-007/008 and approved platform work | No probe or supported driver matrix |
| Runtime/provider and dependencies | Determines model-format, device backend, lifecycle, concurrency, error and isolation capabilities | WP-ARCH-020 and WP-AI-LOCAL-014/015/016 | Unselected |
| Benchmark hardware and representative model revisions | Required to calibrate resource margin and performance statements | WP-AI-LOCAL-010 | Not available/selected in this task |
| CI and release infrastructure | Required for reproducible Windows Restore/Build/Test/Publish/Smoke Test and installer verification | Approved Manifest and windows-product-build workflow | Workflow exists, but no product target or commands are configured |

Direct prerequisites of WP-AI-LOCAL-001 remain WP-INIT-002, WP-APP-001 and WP-MODEL-001. The granular child tasks WP-AI-LOCAL-007..018 also list WP-INIT-003 alongside this parent as a prerequisite in the graph/work breakdown. Child-parent relationships are roll-up relationships; they do not change the minimal three-field graph edges. The local execution parent groups WP-AI-LOCAL-002..006, whose parent graph nodes wait for their own granular children. No graph edge is changed by this assessment.

#### 14.7 Assumptions, uncertainty and evidence required

| Item | Classification | Confidence | Required evidence before dependent decision or claim |
|---|---|---|---|
| Windows is the initial host platform | Source-defined constraint | High | Retain in platform acceptance; selected UI/runtime technology still requires WP-ARCH-020 |
| 20% reserve is provisional | Source-defined constraint | High | WP-AI-LOCAL-010 benchmark evidence and WP-AI-LOCAL-009 approved threshold calibration |
| Current host has compatible GPU/driver/runtime | Unknown | None | Actual host probe, exact model revision requirement, approved runtime matrix and compatibility result |
| A specific model fits host memory/context capacity | Unknown | None | Exact model/quantization/context requirement and reproducible per-device memory observations |
| Local download and activation can be performed securely | Target requirement, not current fact | Low until implementation | Approved source/revision, trusted manifest, integrity/authenticity checks, licence eligibility, atomic install and negative tests |
| Local inference meets a response-time/throughput target | Unknown; no target or benchmark basis | None | Owner-approved service level and repeatable benchmark matrix |
| Numeric development duration or total cost can be forecast | Unknown | None | Approved target/runtime, test matrix, named delivery capacity, vendor/maintenance/licence prices and CI/release plan |

The assessment does not convert an unmeasured resource, unspecified model or unselected runtime into an estimated fact.

#### 14.8 Alternatives and fallback assessment

1. **Hardware evidence collection**
   - Layered host/system probe plus runtime capability report may cross-check device presence and runtime support, but requires conflict-resolution and provenance rules.
   - Runtime-only capability discovery may reflect the selected backend's actual support, but cannot alone prove current free RAM/storage or explain unavailable OS telemetry.
   - Vendor-specific probes may expose additional device data but increase vendor coupling and maintenance scope.
   
   **Conclusion:** define a normalized provider-neutral snapshot and preserve probe provenance first; exact Windows APIs and vendor adapters remain a child/architecture decision. No probe technology is selected here.

2. **Unknown mandatory measurement**
   - Assumption-based pass is faster but can create an unsafe false compatibility result.
   - Fail-closed incomplete evaluation preserves the evidence boundary and source-defined safety intent.
   
   **Recommendation within the approved source:** keep missing/stale mandatory measurements incomplete; never count them as compatible.

3. **Insufficient local resources**
   - Reject the selected revision as Not Compatible and explain the limiting dimension.
   - Permit a different exact model revision/format only after separate source, licence, integrity and compatibility checks.
   - A CPU-only or alternate-device path may be considered only when the exact model/runtime explicitly supports it and its requirements pass.
   - Do not silently route a local session to the AI Compute Network or Blockchain Network. Joining/creating a network and distributed execution remain separate explicit operations.

4. **20% headroom**
   - Keep the source-defined initial margin testable and provisional.
   - Do not replace it with an invented universal threshold or promote it to a calibrated guarantee without representative benchmark evidence.
   - If later evidence shows an inadequate margin, the owning threshold task must document a change and assess affected consumers; this review does not modify the approved source.

#### 14.9 Feasibility parameter results and hand-off

- **FE-01 — PASS:** The domain is technically specifiable and can be implemented in bounded stages, but executable feasibility depends on WP-ARCH-020, exact model/runtime support and Windows/device evidence. No runtime is chosen.
- **FE-02 — PASS:** Relative work size and dependency order are assessed in §14.4. No numeric duration is defensible without approved technology, model matrix, delivery capacity and hardware access; uncertainty is explicit.
- **FE-03 — PASS:** Hardware, engineering skill, test-device, bandwidth/storage, CI, maintenance and potential licensing/cost drivers are listed in §14.5. No unsupported price or measured resource value is claimed.
- **FE-04 — PASS:** Owner approval, model-source/licence, Windows host/driver, runtime/provider, benchmark hardware and CI dependencies are listed with current evidence and owners in §14.6.
- **FE-05 — PASS:** Assumptions and the evidence required to validate each are listed in §14.7.
- **FE-06 — PASS:** Confidence is high only for source-defined constraints; relative sizing is qualitative; hardware, runtime performance, calendar duration and cost remain unknown without measurements/approval.
- **FE-07 — PASS:** Provider-neutral versus vendor-specific evidence, strict incomplete-state handling, local compatible-model fallback versus prohibited silent remote fallback, and provisional versus benchmark-calibrated headroom are compared in §14.8.
- **FE-T01 — PASS:** CPU/GPU/RAM/VRAM/storage/driver/runtime/context inputs have explicit unit/provenance/measurement expectations and no fabricated measurements (§14.2).
- **FE-T02 — PASS:** The 20% reserve remains provisional; deterministic boundaries and benchmark dependency are explicit (§14.3).
- **FE-T03 — PASS:** Resource, platform, source, licensing, runtime, availability and maintenance unknowns and their decision owners are explicit (§14.5–14.7).

**Feasibility conclusion:** the parent domain-baseline specification is sufficiently feasible for Senior Engineer acceptance at specification level after this addendum. Downstream implementation readiness remains conditional; WP-ARCH-020 approval, child contracts, exact model evidence, representative hardware measurements and benchmark calibration are not claimed complete. This role has not run product code, a Windows Build, a model download, an inference runtime or a physical-device benchmark.



## WP-AI-TASK-001 — Defined Task domain baseline (OUT-001, Execution Engineer draft — checkpoint 1)

**Task:** WP-AI-TASK-001 — Defined Tasks authoring and prompt templating  
**Document state:** First substantive domain-baseline draft. It is an actual task output, but remains unaccepted and will be refined through the remaining Execution Engineer activation, QA/Safety review and final Project Mapping hand-back.  
**Authority:** Read-only product specification §§3, 6 and 28; Task Catalog WP-AI-TASK-001; Execution Work Breakdown WP-AI-TASK-002..005; accepted prerequisite baselines WP-INIT-002, WP-APP-001 and WP-MODEL-001.  
**Current implementation state:** This document specifies target domain behavior. It does not evidence an implemented editor, database, API, runtime, prompt assembly control or Windows executable.

### 1. Purpose and bounded context

A **Defined Task** is a reusable provider-authored service/task definition associated with the provider's model offering and exposed through the existing AI Workspace / Defined Tasks and Explore workflows. It describes what a provider offers, which customer values are requested, how the provider's main prompt refers to those values, and the general information presented to a prospective customer.

A Defined Task is not:
- an execution instance or completed-task history record;
- a customer order;
- a model catalogue record or licence grant;
- a wallet/payment/settlement record; or
- a new application shell or top-level navigation destination.

The Defined Tasks destination remains within the existing **AI Workspace** information architecture. Section 3 names AI Workspace, Explore, Blockchain & Wallet and Settings as the four base navigation areas; Dashboard and Orders & Deliveries are additional operational views. This task does not add a new top-level navigation area or alter the accepted application shell.

### 2. Domain concepts and logical ownership

The following are conceptual domain boundaries, not a selection of database tables, API resources, programming-language classes or serialization formats.

| Concept | Meaning and responsibility | Logical owner / writer | Principal consumers |
|---|---|---|---|
| Defined Task | Stable logical identity of a reusable provider offering; groups its authored definition and published revisions. | Provider/owner controls the offering; the platform validates and exposes it. | AI Workspace, Explore, order creation and provider management. |
| Task Definition Draft | Mutable provider-authored working definition before publication. | Provider/authorized task owner. | Defined Tasks authoring and validation. |
| Published Task Version | Immutable accepted snapshot of the definition used by a customer order. A published revision is not edited in place. | Platform records the published snapshot from a validated provider draft; provider initiates a later revision. | Explore listing, order creation, prompt assembly, order history and audit/traceability. |
| Input Parameter Definition | One named customer-input field, including its type, required/optional behavior and unique keyword. | Provider authors it within the task draft; validation checks it before publication. | Task editor, customer input flow and prompt-reference resolution. |
| Main Prompt Template | Provider-authored prompt text containing references to defined input keywords. | Provider authors it; the platform validates its references. | Prompt-template editor, prompt assembly and execution workflow. |
| General Information | The six source-defined descriptive/commercial fields displayed for the offering. | Provider authors values; the platform applies field validation and display rules. | Defined Tasks details, Explore and customer review. |
| Customer Input Values | Values supplied by a customer for one order or request. They are data, not provider instructions or trusted system policy. | Customer supplies the values; the platform validates their shape and association with the selected task version. | Order flow and later prompt assembly. |
| Model Reference | A link to the model identity/revision and provenance maintained by the model catalogue. The Defined Task consumes a reference; it does not become the owner of model metadata or licensing evidence. | Model catalogue remains authoritative for model identity, version and provenance; provider selects from eligible catalogue entries. | Task validation, model selection and execution eligibility checks. |
| Order Version Reference | The exact published Task Version accepted for an order, distinct from the current/latest provider draft. | Order workflow records the reference at acceptance. | Order processing, historical review, delivery and dispute/settlement workflows. |

The provider owns the semantics and authored content of the reusable offering. The customer owns the values they submit for a particular request. The model catalogue remains authoritative for model identity, exact revision and provenance. The order lifecycle owns the accepted-order reference and customer submission context. The platform is responsible for validation and preservation of the accepted snapshot, but the storage and service implementation mechanism is deliberately unspecified here.

### 3. Definition fields and ownership boundaries

The shared definition is logically composed of:
- a stable Defined Task identity and its accountable provider/owner;
- the task name/title;
- a reference to the selected model offering/revision, resolved through the model catalogue;
- an ordered collection of Input Parameter Definitions;
- the Main Prompt Template and its parameter references;
- General Information; and
- a publication/version reference identifying which revision is available for new orders.

The exact identifier format, version-number format, database schema, API shape, serialization contract and persistence technology are not decided by this parent task. The model reference must not duplicate model publisher, licence, artifact or provenance data that WP-MODEL-001 and its downstream work own.

Customer values are not stored as edits to the provider's definition. An order/request consumes an accepted published revision and carries its own customer-supplied values. A later provider edit cannot rewrite either the already-published version or the version reference of an accepted order.

### 4. Input Parameters contract — source-defined invariants

The provider defines the information a customer must supply. Section 6.1 imposes these invariants:

1. No more than **100 Input Parameters** may belong to one Defined Task.
2. The source-defined parameter types are:
   - open-ended / descriptive response; and
   - a four-choice question with **exactly four** defined options.
3. Every parameter has a **unique Keyword** whose length is at most **32 characters**.
4. Every parameter is marked required or optional.
5. The customer cannot proceed to the next order step while a required parameter is missing.

The domain contract therefore requires the validator to reject a 101st parameter, an unsupported parameter type, a four-choice field with a number of options other than four, a duplicate keyword, an overlength keyword, or a request that omits a required value. Optional values may be absent without being fabricated or substituted with an invented default.

Boundary cases to carry into the downstream validation work include 0, 1, 100 and 101 parameters; missing required versus absent optional values; and 3, 4 or 5 choice options. The source sets an upper bound but does not state a minimum number of parameters, so the 0-parameter outcome remains an explicit boundary decision for WP-AI-TASK-003 / WP-AI-TASK-008 rather than an assumed acceptance. The source also does not define the exact allowed character set, Unicode length-counting rule, case-folding rule for uniqueness, label uniqueness or ordering of choice options; these must be settled in the child specification without changing the source's 32-character and unique-keyword invariants.

### 5. Version and publication invariants

The domain distinguishes a mutable draft from a published revision:

- A provider may edit its draft before publication.
- A draft must pass its applicable definition, parameter and prompt-reference validation before it can be published.
- Publishing produces a specific revision that can be referenced by an order.
- A published revision is immutable for order-consumption purposes. A provider change to the offering produces a new revision; it does not silently mutate the revision already accepted by an order.
- An accepted order remains bound to the exact published revision it accepted, even when the provider later publishes a newer revision or changes the current availability of the offering.
- Pausing an offering prevents new orders while preserving the meaning of already accepted orders.
- Retiring an offering prevents new orders; historical references and accepted orders must remain resolvable. Exact retention, deletion and legal-retention behavior remain open where not approved.

The conceptual lifecycle vocabulary is **Draft**, **Published**, **Paused** and **Retired**. These are domain states for specification and hand-off, not approved database enum strings or API values. The detailed validation-before-publish rules, pause/resume permissions, retire behavior, version replacement and historical-version access are owned by WP-AI-TASK-002 and its children; the input editor and parser details remain with WP-AI-TASK-003 and WP-AI-TASK-004.

### 6. Main Prompt and parameter-reference boundary

The provider writes the Main Prompt and may reference customer inputs using the source-defined `/keyword` form. The source also requires the editor to distinguish keywords visually, display available keywords when the provider types `/`, allow insertion of a selected variable, and detect when a keyword used in the prompt is deleted or renamed.

At the domain boundary:
- every reference must resolve to a parameter definition belonging to the relevant Defined Task revision;
- unresolved, ambiguous, deleted or renamed references must be surfaced rather than silently dropped, remapped or rewritten;
- a published prompt snapshot must stay associated with the same parameter definitions and exact task version that an order accepted; and
- a customer value is substituted as untrusted data, never elevated to a system or provider instruction.

The exact token grammar, escaping, whitespace handling, duplicate-reference behavior, case sensitivity, autocomplete insertion semantics and immutable prompt snapshot representation are delegated to WP-AI-TASK-004 / WP-AI-TASK-010 / WP-AI-TASK-011. The domain baseline does not select a parser implementation or prompt-engine technology.

### 7. General Information and commercial metadata

Section 6.3 names these fields:
- **Category**
- **Specialty**
- **Expected Response Time**
- **Contact Method**
- **Service Price (USD)**
- **Accepts External Payment (Yes / No)**

Expected Response Time is an estimate, not a guaranteed service-level commitment. Service Price is expressed in USD as the source's stated reference amount. A USD amount must not be presented as a fixed equivalent in the network's native token: the source requires a trusted exchange-rate source before such a conversion can be treated as valid. The Yes/No external-payment field records whether the provider says it accepts that route; it does not itself verify receipt, authorize settlement, define a payment processor or approve a legal/payment policy.

The source does not define requiredness, normalization, allowed values, update permissions or display ordering for every General Information field. Those details remain for the downstream contract/editor work and any required owner decision.

### 8. Authoring-to-order data and control flow

The source-supported conceptual flow is:

1. Provider opens the existing AI Workspace / Defined Tasks destination and chooses Add New Task.
2. Provider supplies the task name and authors its input definitions, Main Prompt and General Information.
3. The platform validates the definition, parameter limits and prompt-reference integrity before publication.
4. A published revision can be represented in the existing Explore / service-discovery experience using its defined general information.
5. A customer selects the offering, supplies the required parameter values and proceeds through the order flow.
6. The accepted order references the exact published Task Version and its parameter schema; later provider revisions do not rewrite that historical reference.
7. A later execution workflow assembles the provider-authored prompt with the customer's actual values while preserving the trusted-instruction boundary.

Detailed screen layout and interaction behavior belong to the relevant UX/design children. Order payment, delivery, feedback, dispute and settlement state machines remain in their own marketplace/order work packages.

### 9. Trust, privacy and failure invariants

Section 6.2 explicitly requires customer input to remain data separate from the main instruction so that prompt injection is reduced. Section 28.2 additionally requires minimum necessary inputs, disclosure of distributed processing, avoidance of unnecessary sensitive information, and avoidance of needless temporary-data storage. It expressly warns that transport encryption alone does not ensure that intermediate model data is invisible to participating compute nodes.

Accordingly, this domain contract does not:
- treat a customer value as trusted system/provider instruction;
- claim that simple string insertion is a safe prompt-assembly control;
- promise end-to-end confidentiality of intermediate values from compute nodes;
- approve a data-retention duration, encryption algorithm, isolation mechanism, storage provider or confidential-compute technology; or
- represent any proposed mitigation as an implemented or tested product control.

Relevant failure cases include invalid parameter count/type, invalid choice cardinality, duplicate or overlength keyword, a missing required value, unresolved prompt reference, an edit that would alter an already-published version, a paused/retired offering receiving a new order, and a customer value attempting to override trusted instructions. The later Safety hand-back must assess these boundaries against the broader source threat list, including malicious-node, node-impersonation, replay and owner-node failure risks where they affect the task/order workflow.

### 10. Downstream work-package ownership

| Downstream work package | Responsibility retained by the child package |
|---|---|
| WP-AI-TASK-002 — Defined Task entity, version and publication lifecycle | Detailed identity/version fields, field mutation ownership, publication validation, pause/retire transitions and historical-order binding. |
| WP-AI-TASK-003 — Input parameter editor and field validation | Editor fields, allowed types, bounds, required/optional behavior, choice and keyword validation, boundary/error behavior. |
| WP-AI-TASK-004 — Prompt-template parser and keyword reference integrity | Exact `/keyword` grammar, tokenization, escaping, autocomplete insertion, reference lifecycle and immutable prompt snapshot format. |
| WP-AI-TASK-005 — Customer input validation and trusted/untrusted prompt assembly | Customer value validation, prompt-injection boundary, structured trust separation, safe rendering/logging and data-minimization rules. |

This parent establishes shared domain invariants and acceptance boundaries only. It does not complete or absorb any of the four child work packages or their granular children.

### 11. Open decisions and specification boundaries

The following remain unresolved rather than being silently selected here:
- minimum number of parameters and the exact behavior of a definition with zero parameters;
- keyword allowed characters, Unicode length-counting, case sensitivity and uniqueness normalization;
- exact four-choice option label uniqueness/order rules;
- token grammar details for whitespace, escaping and repeated references;
- stable ID and version-number format, draft concurrency, history retention and retirement/deletion policy;
- exact model-revision eligibility checks and commercial-use/licence decisions, which remain with the model catalogue and authorized approval process;
- payment verification, external-payment evidence, FX source and USD-to-token conversion policy;
- input size limits, retention duration, redaction/logging policy, cryptographic profile and execution isolation;
- any API, database, persistence or runtime technology; and
- developer/open-source distribution track and public-release classification for this artifact.

The Windows technology decision remains governed by WP-ARCH-020 and its owner-approval requirement. This specification does not change the Windows Build Manifest or claim a configured product target.

### 12. Initial acceptance-to-evidence alignment

| Task criterion | Domain-baseline evidence section | Further required hand-off |
|---|---|---|
| ACC-001 — Defined Task entity and owners/consumers | §§2–3 | Senior Engineer and final Project Mapping review against prerequisite task records. |
| ACC-002 — Immutable version/publication invariants | §5 | Detailed lifecycle and historical-order rules from WP-AI-TASK-002/006/007. |
| ACC-003 — Input Parameters constraints | §4 | QA boundary matrix and WP-AI-TASK-003/008/009 details. |
| ACC-004 — Main Prompt references | §6 | WP-AI-TASK-004/010/011 grammar and reference-integrity hand-off. |
| ACC-005 — Trusted instructions versus customer values | §§6 and 9 | Safety Engineer review of prompt-injection/instruction-precedence boundary. |
| ACC-006 — General Information/commercial metadata | §7 | Field validation and explicit open FX/payment decisions. |
| ACC-007 — Input minimization and distributed privacy disclosure | §9 | Safety Engineer hand-back against source §28.2 and residual risks. |
| ACC-008 — Child ownership and current/target separation | §§1, 8, 10 and 11 | Final Project Mapping traceability; no child implementation or product behavior is claimed. |

**Checkpoint 1 completion:** the shared concepts, field ownership, parameter invariants, version immutability and parent/child boundaries have been drafted as substantive content. The Prompt grammar detail, General Information field-level validation, complete failure/edge-case matrix and cross-role refinements remain open for the next Execution Engineer checkpoint. All acceptance criteria remain pending until the full baseline and required reviews are complete.

## WP-AI-TASK-001 — Defined Task domain baseline (OUT-001, checkpoint 2)

### 13. Main Prompt reference integrity — domain-level rules

The source-defined reference form is /keyword. The reference is meaningful only in the context of one Defined Task version and its parameter definitions.

Domain-level invariants:
- A reference resolves to one and only one Input Parameter Keyword in the same definition revision.
- Every resolved reference is bound to the parameter definition from the exact published revision used by the order; it must not be resolved against a newer provider draft after order acceptance.
- A missing, unknown or ambiguous reference is a validation issue. It must not be ignored, replaced with an empty value, rebound to a similarly named field, or silently rewritten.
- When the provider types /, the authoring experience offers the available keywords for the current draft. Selecting one inserts that reference; autocomplete is a convenience for creating a valid reference, not a bypass around publication validation.
- Renaming or deleting a keyword that is referenced by the draft is a reference-integrity event. The editor must identify affected references and the draft must be repaired or explicitly remapped before it can be published.
- A published version and its accepted-order prompt/parameter snapshot are immutable. Renaming or deleting a keyword in a newer draft cannot rewrite an older published version or an order already bound to it.
- Repeated use of the same valid keyword in different prompt locations may resolve to the same parameter definition; it does not create multiple customer-input fields. The exact parser behavior and allowed duplicate-token policy must be made explicit in WP-AI-TASK-004/010.
- Provider-authored prompt text and substituted customer values remain separate trust classes. A valid reference does not make the inserted customer value trusted instruction text.

The following lexical rules are deliberately left to the child parser contract rather than guessed here: whether keyword matching is case-sensitive; permitted characters and whitespace; token start/end boundaries; escaping a literal slash; behavior for malformed slash sequences; Unicode length counting; and whether a token can contain punctuation. The child contract must produce deterministic answers and test cases for each.

### 14. General Information — field semantics and validation boundaries

| Field | Domain meaning | Source-backed constraint | Unspecified detail that must not be assumed |
|---|---|---|---|
| Category | Broad classification of the provider's offering. | The field exists in General Information. | Canonical taxonomy, hierarchy, multi-select rules, requiredness and normalization. |
| Specialty | More specific description of the service's subject or specialization. | The field exists in General Information. | Allowed vocabulary, relation to Category, uniqueness and requiredness. |
| Expected Response Time | Provider's estimate of expected service response/delivery time. | It is an estimate, not a guaranteed commitment. | Unit, precision, maximum, calendar basis, start event and enforcement/SLA policy. |
| Contact Method | Provider-declared way to contact or coordinate about the service. | The field exists in General Information. | Supported values, whether a contact detail is collected, visibility and privacy rules. |
| Service Price (USD) | Provider's stated service price in USD. | Source states USD as the price denomination. | Precision, minimum/maximum, tax/fee treatment, rounding and commercial-policy approvals. |
| Accepts External Payment | Provider's Yes/No declaration that an external-payment route is accepted. | Source explicitly defines Yes / No. | Supported payment rails, evidence, reconciliation, dispute handling and verification authority. A Yes value is not proof that payment was received. |

These fields are descriptive/commercial metadata, not substitutes for the order, payment, delivery or settlement records. In particular:
- Expected Response Time must be shown as an estimate; the domain must not turn it into an automatic guarantee.
- Service Price (USD) is not a native-token amount. No USD/token conversion is authoritative until an approved trusted FX source and conversion rule exist.
- Accepts External Payment = Yes records provider preference/acceptance only. Order/payment services separately determine whether an order is paid, verified, payable or settled.
- Updating draft metadata does not change the metadata snapshot already accepted by an order if that field is part of the published revision/order terms. The detailed freeze list belongs to WP-AI-TASK-002/006.

Requiredness, default values, allowed field formats, sanitization, maximum lengths, category/specialty taxonomy, contact disclosure rules, price precision, currency rounding and external-payment verification remain open for the appropriate child task and approved policy owner.

### 15. Validation and failure matrix for downstream acceptance

This matrix states expected domain outcomes, not executed product tests. It is an input to QA and the child implementation/testing tasks.

| Scenario | Expected domain outcome | Owner / downstream hand-off |
|---|---|---|
| Add the 101st parameter | Reject the draft/publication; the source maximum is 100. | WP-AI-TASK-003 / WP-AI-TASK-008 |
| Use an unsupported parameter type | Reject validation; only open-ended response and exactly-four-choice question are source-defined. | WP-AI-TASK-003 / WP-AI-TASK-008 |
| Define a four-choice question with 3 or 5 choices | Reject validation; exactly four choices are required. | WP-AI-TASK-003 / WP-AI-TASK-009 |
| Reuse a keyword within one definition | Reject duplicate keyword identity; references must resolve uniquely. | WP-AI-TASK-003 / WP-AI-TASK-009 |
| Keyword exceeds 32 characters | Reject validation. The exact Unicode counting method is still a child-level rule. | WP-AI-TASK-003 / WP-AI-TASK-009 |
| Omit a required customer value | Prevent progression to the next order step. | WP-AI-TASK-003 / WP-AI-TASK-008 |
| Omit an optional customer value | Permit absence; do not fabricate an input or value. | WP-AI-TASK-003 / WP-AI-TASK-008 |
| Prompt contains a keyword with no matching parameter | Block publication or prompt validation and identify the unresolved reference. | WP-AI-TASK-004 / WP-AI-TASK-011 |
| Prompt reference matches more than one parameter | Treat as ambiguous and block publication; do not choose one implicitly. | WP-AI-TASK-004 / WP-AI-TASK-010/011 |
| Rename/delete a keyword currently used in a draft prompt | Identify every affected reference and require deliberate repair/remapping before publish. | WP-AI-TASK-003 / WP-AI-TASK-009 and WP-AI-TASK-004 / WP-AI-TASK-011 |
| Provider edits a definition after publication | Create a new candidate revision; do not mutate a published revision in place. | WP-AI-TASK-002 / WP-AI-TASK-006/007 |
| New order targets a paused or retired offering | Do not accept a new order against a non-orderable state. | WP-AI-TASK-002 / WP-AI-TASK-007 |
| Existing order references an older published version after provider edits/pauses/retires | Preserve the exact accepted-version reference; later provider changes must not rewrite the order's historical version. | WP-AI-TASK-002 / WP-AI-TASK-006/007 |
| Customer text attempts to override provider/system instructions | Keep the value in the untrusted customer-data role; do not elevate it to trusted instruction. | WP-AI-TASK-005 / WP-AI-TASK-012; Safety review |
| Customer input includes unnecessary sensitive data | Request/transmit only necessary information and disclose relevant distributed processing; retention/logging controls remain for Safety/child definition. | WP-AI-TASK-005 / WP-AI-TASK-013; Safety review |
| Provider enables external payment | Display/record only the declared preference; do not infer payment receipt or settlement. | Order/payment work packages and relevant owner policy |
| USD price is displayed without a trusted FX source | Preserve USD denomination; do not display a claimed native-token equivalent. | Marketplace/payment/FX policy owners |

The zero-parameter case is deliberately not assigned an assumed pass or fail outcome: Section 6 sets a maximum, not a minimum. WP-AI-TASK-003/008 must resolve the 0-field boundary explicitly and retain its evidence. Other unspecified payload-size, character, format and commercial constraints remain pending rather than being invented here.

### 16. Version-bound data flow and child package hand-off

The domain flow is version-bound:
1. Provider authors a mutable draft definition.
2. Validation checks its owned fields, parameters and prompt references.
3. Publication establishes a specific immutable revision.
4. Explore exposes the current orderable published revision and its General Information.
5. The customer selects the offering and supplies values for that revision's parameter schema.
6. The order binds to the accepted published revision and its relevant terms/schema/prompt snapshot.
7. The execution workflow later assembles the provider-authored prompt with the order's customer values while preserving the trusted/untrusted boundary.

Child ownership remains bounded as follows:

| Child package | Owns detailed output | Parent baseline handed down |
|---|---|---|
| WP-AI-TASK-002 | Task identity/version fields, field mutation ownership, publication validation and lifecycle, accepted-order version retention. | Entity boundaries, owner/provider, immutable revision and order-version invariants. |
| WP-AI-TASK-003 | Input parameter editor, field type/bounds/required validation, exact four-choice behavior, keyword uniqueness and rename/delete validation. | Maximum100/type/required/keyword constraints and failure outcomes; open field/keyword conventions. |
| WP-AI-TASK-004 | Prompt grammar/tokenization, slash autocomplete, escaping/whitespace, reference integrity and immutable prompt snapshot. | /keyword form, same-revision reference binding, no silent invalid-reference handling. |
| WP-AI-TASK-005 | Customer-value validation, trusted/untrusted assembly contract, safe rendering/logging, data minimization and security/privacy boundaries. | Customer values remain data; provider/system instructions remain trusted separately; distributed processing implications must be disclosed. |

This parent is a shared domain baseline only. It does not mark child tasks done, specify their full acceptance evidence, or absorb their implementation. Cross-task interfaces should be versioned and reconciled by the Senior Engineer only if a later child proposes an actual shared-contract change.

**Checkpoint 2 completion:** OUT-001 now includes field-level General Information boundaries, prompt-reference integrity rules, a domain validation/failure matrix and more precise child hand-off. This completes the Execution Engineer's assigned domain-baseline content for the parent scope; the role's final hand-off and parameter review are recorded in the accompanying Task Status/work-log checkpoint. QA, Safety and final Project Mapping remain separate, not-yet-executed reviews. No implementation or tests are claimed.

