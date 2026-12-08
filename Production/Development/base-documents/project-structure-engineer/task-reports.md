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
