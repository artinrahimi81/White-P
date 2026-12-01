# Task Status — WP-MODEL-001

## 1. Task identity and control

- Task ID: WP-MODEL-001
- Task title: Model catalogue, provenance and licence compliance
- Objective: Produce the pre-implementation model catalogue, provenance/integrity and per-version licence/deployment-eligibility baseline.
- Graph status: in_progress
- Selected by: senior-engineer
- Selection reason: Owner-authorized controlled parallel execution. WP-IDENTITY-001 (Team 03, order 5), WP-MODEL-001 (Team 02, order 4) and WP-SECURITY-001 (Team 04, order 6) all share WAVE-003; three active Tasks remain within the global limit of four. Each retains its separate immutable Batch/Base/Snapshot/Workspace. Six claimed Work Logs per Task are disjoint by Task directory; Workspaces are unique; no Contract IDs or exclusive resources are claimed. Coordinator integration remains serialized.
- Created at: 2026-12-01T17:59:05.578Z
- Last updated at: 2026-12-01T18:20:24.832Z
- Current normal specialist turn: none; Project Structure Engineer is queued and cannot activate before Bootstrap merge and exact-SHA Post-merge CI.
- Team: team-02-ai-compute
- Execution Batch: BATCH-20261201-002
- Workspace ID: WP-MODEL-001-ce661d5f-API-SNAPSHOT-001
- Immutable Base / Snapshot Commit: ce661d5f3a89cb40870348d7f009624994b311e3
- Snapshot Tree: 09989762a18a4603e664514367e92977abb24a0b

## 2. Source interpretation and task boundaries

- Authoritative source: Production/task-decomposition/main-document.md sections 2, 4, 5 and 9, source version 1.0; Production/Development/task-catalog.md WP-MODEL-001; Production/Development/execution-work-breakdown/01-architecture-desktop-and-ai.md.
- Catalog Type: Domain baseline / specification gate.
- Primary owner: feasibility-engineer.
- Catalog deliverables: Versioned model metadata schema; approved-source policy; provenance/integrity contract; per-version licence review; deployment-eligibility matrix.
- Scope: Domain model, data ownership, interfaces, states, failure cases, quality constraints, security/privacy boundaries and implementation acceptance. Preserve child Task ownership and existing implementation inputs.
- Exclusions: Product feature implementation, unapproved policy/technology decisions and duplicate child implementation ownership.
- Verified current state: No actual Model Loader, Runtime, Scheduler, artifact store, Compute Node execution service, Network implementation or product test target was observed in the pinned Tree. No registered Model/Runtime/Node/Network Contract with accountable owner, Provider, Consumer, version and schema was found.
- Assumptions: None are promoted to approved fact. No model is assumed licensed, compatible or safe because it is downloadable or described as open-weight.
- Open decisions: approved model sources; exact model/version/revision; code-versus-weights licence scope and commercial/redistribution/hosting rights; publisher-authenticity method; digest/signature procedure; format and quantization; runtime adapter; supported tasks/context; benchmarked hardware margin; distributed partition and activation transfer; network/resource thresholds; intermediate-data exposure; storage/retention/distribution; approval owner.
- Product implementation, downloads, hardware/network resource reservations and execution are outside this Task.

## 3. Direct prerequisite verification

| Prerequisite task ID | Graph status | Edge type / classification | Required artifact | Evidence | Ready |
|---|---|---|---|---|---|
| WP-INIT-002 | done | blocks / hard_dependency | Accepted project decomposition, source/domain map, ownership baseline and child work-package allocation. | Production/Development/Tasks/WP-INIT-002/task-status.md; task-catalog.md; dependency-graph.json at ce661d5f3a89cb40870348d7f009624994b311e3. | yes |

WP-INIT-002 is the only direct incoming Graph edge; no additional prerequisite is invented.

## 4. Deliverables and acceptance criteria

| ID | Criterion | Expected result | Expected output path (Coordinator-owned) | Verification method | Status |
|---|---|---|---|---|---|
| ACC-001 | Catalogue fields covered. | Versioned metadata schema covers source-defined identity, developer/source, architecture, size/parameter, task, context, quantization, runtime/engine, hardware, memory, storage, download and licence-reference fields; unapproved fields remain proposed/open. | Production/Development/base-documents/project-mapping-engineer/task-reports-domain-model-data-and-persistence.md | Documentary/static review against pinned source and exact Mapping path. | pending |
| ACC-002 | Exact sources and versions traceable. | Each future model entry is keyed to exact model/version/revision and authoritative source; code and weight artifacts are enumerated separately; no version is inferred from display name. | Production/Development/base-documents/project-mapping-engineer/task-reports-decisions-risks-and-open-questions.md | Documentary/static review against pinned source and exact Mapping path. | pending |
| ACC-003 | Integrity and licence separate. | Artifact provenance and digest/integrity are independent from publisher authenticity and per-version licence; each has separate evidence and unknown-state handling. | Production/Development/base-documents/project-mapping-engineer/task-reports-interfaces-contracts-and-dependencies.md | Documentary/static review against pinned source and exact Mapping path. | pending |
| ACC-004 | Local/distributed eligibility differ. | Matrix evaluates local and distributed use separately, including partitionability, runtime, quantization, hardware, memory and network constraints; unknown evidence remains unapproved. | Production/Development/base-documents/project-mapping-engineer/task-reports-security-trust-boundaries-and-privacy.md | Documentary/static review against pinned source and exact Mapping path. | pending |
| ACC-005 | Unknown/restricted models not silently approved. | Unknown provenance/revision, missing hash, ambiguous/restrictive licence or missing owner decision remains blocked/unapproved; downloadable/open-weight is not licence approval. | Production/Development/base-documents/project-mapping-engineer/task-reports-security-trust-boundaries-and-privacy.md | Documentary/static review against pinned source and exact Mapping path. | pending |

**Expected deliverables:**

| Output ID | Deliverable | Expected path | State |
|---|---|---|---|
| OUT-001 | Versioned Model Metadata schema. | Production/Development/base-documents/project-mapping-engineer/task-reports-domain-model-data-and-persistence.md | expected, not created |
| OUT-002 | Approved-source policy baseline. | Production/Development/base-documents/project-mapping-engineer/task-reports-decisions-risks-and-open-questions.md | expected, not created |
| OUT-003 | Provenance and artifact-integrity baseline. | Production/Development/base-documents/project-mapping-engineer/task-reports-interfaces-contracts-and-dependencies.md | expected, not created |
| OUT-004 | Per-version licence and local/distributed eligibility matrix. | Production/Development/base-documents/project-mapping-engineer/task-reports-security-trust-boundaries-and-privacy.md | expected, not created |

These are existing Coordinator-owned Project Mapping partitions. Team Work Logs are hand-offs, not actual deliverables. actual_output_paths is empty at Bootstrap.

## 5. Agent execution order

No specialist activates until Bootstrap merges and exact-SHA Post-merge CI passes. Project Structure is first. Roles then run sequentially after accepted hand-offs; Project Mapping is last and mandatory.

| Order | Fixed role ID | Assigned scope | Deliverable | Prompt path | Work-log path | Base-document destination | Initial state |
|---|---|---|---|---|---|---|---|
| 0 | senior-engineer | Coordinator only: preflight, Batch/Manifest, parallelism, integration and independent acceptance. | No normal specialist activation. | Production/Development/agents/senior-engineer.md | Production/Development/Tasks/WP-MODEL-001/senior-engineer/work-log.md | Production/Development/base-documents/project-mapping-engineer | not_scheduled |
| 1 | project-structure-engineer | First normal specialist. Validate exact existing paths, reuse/duplication, four Mapping destinations and Work Log claims. No Team writes to shared Base Documents. | Role-scoped review and hand-off. | Production/Development/agents/project-structure-engineer.md | Production/Development/Tasks/WP-MODEL-001/project-structure-engineer/work-log.md | Production/Development/base-documents/project-structure-engineer | queued |
| 2 | idea-alignment-engineer | Preserve source intent and distinguish source requirements, observations, approved decisions, proposals, assumptions and unknowns. | Role-scoped review and hand-off. | Production/Development/agents/idea-alignment-engineer.md | Production/Development/Tasks/WP-MODEL-001/idea-alignment-engineer/work-log.md | Production/Development/base-documents/project-mapping-engineer | queued |
| 3 | feasibility-engineer | Primary owner. Define model metadata, source/provenance/integrity, licence review and local/distributed eligibility without inventing model or runtime facts. | Role-scoped review and hand-off. | Production/Development/agents/feasibility-engineer.md | Production/Development/Tasks/WP-MODEL-001/feasibility-engineer/work-log.md | Production/Development/base-documents/project-structure-engineer | queued |
| 4 | safety-engineer | Review model supply-chain, integrity, licence/redistribution, distributed data exposure and trust boundaries; label proposed vs effective controls. | Role-scoped review and hand-off. | Production/Development/agents/safety-engineer.md | Production/Development/Tasks/WP-MODEL-001/safety-engineer/work-log.md | Production/Development/base-documents/safety-engineer | queued |
| 5 | qa-testing-engineer | Map acceptance criteria to documentary/static verification; verify metadata coverage, provenance/licence separation and local/distributed eligibility; distinguish CI from product tests. | Role-scoped review and hand-off. | Production/Development/agents/qa-testing-engineer.md | Production/Development/Tasks/WP-MODEL-001/qa-testing-engineer/work-log.md | Production/Development/base-documents/safety-engineer | queued |
| 6 | project-mapping-engineer | Mandatory final gate after substantive work and verification. Inspect all ten Work Logs, including N/A roles, reconcile claims and provide final traceability/change-impact hand-off. | Role-scoped review and hand-off. | Production/Development/agents/project-mapping-engineer.md | Production/Development/Tasks/WP-MODEL-001/project-mapping-engineer/work-log.md | Production/Development/base-documents/project-mapping-engineer | queued |
| N/A | execution-engineer | Domain baseline/specification gate; Catalog excludes product feature implementation and assigns no code or runtime deliverable. | No normal specialist deliverable. | Production/Development/agents/execution-engineer.md | Production/Development/Tasks/WP-MODEL-001/execution-engineer/work-log.md | Production/Development/base-documents/project-structure-engineer | not_applicable |
| N/A | design-engineer | Domain schema, provenance/licence policy and eligibility matrix only; no visual product design deliverable. | No normal specialist deliverable. | Production/Development/agents/design-engineer.md | Production/Development/Tasks/WP-MODEL-001/design-engineer/work-log.md | Production/Development/base-documents/design-engineer | not_applicable |
| N/A | ux-interaction-engineer | No UI or user-interaction deliverable in this Task; related model discovery/UI flows belong to other Catalog Tasks. | No normal specialist deliverable. | Production/Development/agents/ux-interaction-engineer.md | Production/Development/Tasks/WP-MODEL-001/ux-interaction-engineer/work-log.md | Production/Development/base-documents/ux-interaction-engineer | not_applicable |

Execution Engineer, Design Engineer and UX Interaction Engineer are not applicable because this specification gate assigns no implementation or UI/interaction output. Their reasons and all fixed checks remain in the canonical record.

## 6. Agent lifecycle and parameter registers

The live Senior Engineer fixed register contains 81 checks across ten roles. This Task adds 21 uniquely identified task-specific checks. Selected normal specialists begin queued with count 0. Only one normal specialist may be active at a time after the relevant Bootstrap/Coordinator gates. Execution, Design and UX are not_applicable because the Catalog scope excludes implementation and UI deliverables. Their Group 1 checks remain visible as not_applicable with role-specific rationale, consistent with the live Graph Guard.

### senior-engineer

- State: not_scheduled
- Normal activation count: 0
- Execution mode: not_run
- Work log: Production/Development/Tasks/WP-MODEL-001/senior-engineer/work-log.md
- Base-document destination: Production/Development/base-documents/project-mapping-engineer
- Fixed parameter IDs: SE-01, SE-02, SE-03, SE-04, SE-05, SE-06, SE-07, SE-08, SE-09, SE-10, SE-11, SE-12, SE-13, SE-14, SE-15, SE-16
- Task-specific IDs: none

**Group 1 — fixed parameters**

| Parameter ID | Canonical fixed check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| SE-01 | Read graph, catalog, relevant complete source, existing task records, all role prompts and five overall-vision files. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SE-02 | Select or resume only a task whose genuine direct prerequisites are satisfied. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SE-03 | Keep graph nodes to exactly three keys and validate true direct acyclic dependencies. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SE-04 | Define complete scope, exclusions, outputs, interfaces and verifiable acceptance criteria. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SE-05 | Choose relevant roles and their order, task-specific parameters and baseline destinations before activation. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SE-06 | Enforce one normal activation per role and bounded consultation-only responses. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SE-07 | Verify real outputs, evidence, tests, integration and final acceptance. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SE-08 | Capture the exact read-only source version, current main commit, source blob, graph blob and catalog blob before creating or resuming a task record. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SE-09 | Derive a deterministic topological order and conservative execution waves from the complete current graph. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SE-10 | Record each selected task's derived topological position and wave in task-status.md without adding scheduling fields to graph nodes. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SE-11 | Distinguish wave readiness from concurrency authorization; preserve White-P's one-active-task and sequential-role rules by default. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SE-12 | Version each approved requirement or shared-contract change and record exact changed requirement IDs, before/after versions, reason and evidence. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SE-13 | Trace each change to directly and transitively affected tasks, interfaces, consumers and acceptance evidence. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SE-14 | Reconcile every affected historical task individually while preserving its baseline status and previous evidence. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SE-15 | Require evidence-backed contract and acceptance revalidation before relying on affected historical completion; document any justified status transition. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SE-16 | Derive impact counts and status summaries from canonical change/reconciliation records instead of manually maintained duplicate totals. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |

**Group 2 — task-specific checks**

| Parameter ID | Task-specific check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| none | No Group 2 check assigned. | No result claimed. | Not applicable to this role's current scope. | not_applicable |

### execution-engineer

- State: not_applicable
- Normal activation count: 0
- Execution mode: not_run
- Work log: Production/Development/Tasks/WP-MODEL-001/execution-engineer/work-log.md
- Base-document destination: Production/Development/base-documents/project-structure-engineer
- Fixed parameter IDs: EX-01, EX-02, EX-03, EX-04, EX-05, EX-06, EX-07
- Task-specific IDs: none
- Not-applicable reason: Domain baseline/specification gate; Catalog excludes product feature implementation and assigns no code or runtime deliverable.

**Group 1 — fixed parameters**

| Parameter ID | Canonical fixed check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| EX-01 | Conform to approved requirements and the exact task scope. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| EX-02 | Verify implementation logic and relevant state transitions. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| EX-03 | Create complete real outputs; plans, stubs, mocks and placeholders are not implementation. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| EX-04 | Respect approved APIs, contracts, data formats, persistence rules and interfaces. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| EX-05 | Keep changes within scope; avoid unrelated refactors and features. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| EX-06 | Follow existing project conventions and maintain readable, supportable code. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| EX-07 | Record exact changed paths and run appropriate initial checks; report only observed results. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |

**Group 2 — task-specific checks**

| Parameter ID | Task-specific check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| none | No Group 2 check assigned. | No result claimed. | Not applicable to this role's current scope. | not_applicable |

### qa-testing-engineer

- State: queued
- Normal activation count: 0
- Execution mode: not_run
- Work log: Production/Development/Tasks/WP-MODEL-001/qa-testing-engineer/work-log.md
- Base-document destination: Production/Development/base-documents/safety-engineer
- Fixed parameter IDs: QA-01, QA-02, QA-03, QA-04, QA-05, QA-06, QA-07, QA-08
- Task-specific IDs: QA-T01, QA-T02, QA-T03, QA-T04, QA-T05

**Group 1 — fixed parameters**

| Parameter ID | Canonical fixed check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| QA-01 | Map every acceptance criterion to a check. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| QA-02 | Verify valid and normal/positive workflows. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| QA-03 | Test invalid, malformed, missing or unauthorized inputs where relevant. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| QA-04 | Test boundary values and state transitions. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| QA-05 | Verify relevant component integration and contracts. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| QA-06 | Check for regressions in related existing behavior. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| QA-07 | Record reproducible commands, environment assumptions and actual results. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| QA-08 | Record defects, severity, evidence, and retest results. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |

**Group 2 — task-specific checks**

| Parameter ID | Task-specific check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| QA-T01 | Map every WP-MODEL-001 acceptance criterion to an explicit documentary/static verification method and evidence requirement; keep all criteria pending until reviewed. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |
| QA-T02 | Verify complete model metadata field coverage against the pinned source sections 2 and 4, including version/revision, architecture, task support, context, quantization, hardware and storage requirements. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |
| QA-T03 | Verify the provenance/integrity register is distinct from the per-version licence register and that both trace exact source and revision without conflating them. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |
| QA-T04 | Verify local and distributed eligibility are separate and unknown, unverified or restricted model versions remain unapproved. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |
| QA-T05 | Separate repository Graph Guard CI evidence from unavailable model-download, hash, runtime, GPU, Windows and multi-node product tests; record environmental limits, not inferred success. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |

### safety-engineer

- State: queued
- Normal activation count: 0
- Execution mode: not_run
- Work log: Production/Development/Tasks/WP-MODEL-001/safety-engineer/work-log.md
- Base-document destination: Production/Development/base-documents/safety-engineer
- Fixed parameter IDs: SAF-01, SAF-02, SAF-03, SAF-04, SAF-05, SAF-06, SAF-07
- Task-specific IDs: SAF-T01, SAF-T02, SAF-T03, SAF-T04, SAF-T05

**Group 1 — fixed parameters**

| Parameter ID | Canonical fixed check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| SAF-01 | Identify assets, actors, privileges, sensitive data and trust boundaries. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SAF-02 | Identify realistic threats, misuse, failures and harm scenarios. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SAF-03 | Assess likelihood and impact/severity separately and explain uncertainty. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SAF-04 | Identify preventive controls. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SAF-05 | Identify detection, containment, correction, rollback and recovery controls. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SAF-06 | Verify control effectiveness by inspection or tests; separate implemented from proposed controls. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| SAF-07 | Record residual risk, assumptions, owners and decisions requiring approval. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |

**Group 2 — task-specific checks**

| Parameter ID | Task-specific check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| SAF-T01 | Assess model-source and artifact-supply-chain risks, revision substitution, checksum mismatch, tampering and limits of trusting an official repository; distinguish provenance evidence from cryptographic authenticity. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |
| SAF-T02 | Assess per-version licence and redistribution risks independently for model code and weights, including commercial use, modification, hosting and execution across volunteer nodes; ambiguous rights remain unapproved. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |
| SAF-T03 | Define trust boundaries for model files, manifests, hashes and verification without claiming an unsigned hash proves publisher identity or an unverified artifact is authentic. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |
| SAF-T04 | Assess distributed-inference privacy exposure for prompts, inputs, activations, intermediate tensors and outputs visible to compute nodes; transport encryption does not establish confidentiality at the processing node. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |
| SAF-T05 | Classify each security, integrity, privacy and licence control as observed, source-required, proposed or unverified, and record residual risks without claiming operational effectiveness. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |

### project-structure-engineer

- State: queued
- Normal activation count: 0
- Execution mode: not_run
- Work log: Production/Development/Tasks/WP-MODEL-001/project-structure-engineer/work-log.md
- Base-document destination: Production/Development/base-documents/project-structure-engineer
- Fixed parameter IDs: PS-01, PS-02, PS-03, PS-04, PS-05, PS-06, PS-07
- Task-specific IDs: PS-T01

**Group 1 — fixed parameters**

| Parameter ID | Canonical fixed check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| PS-01 | Verify every path exists at the intended location and serves a defined purpose. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| PS-02 | Use lowercase-kebab-case for new paths unless a user-fixed name requires exact casing. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| PS-03 | Detect duplicate, ambiguous, shadow or misleading paths. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| PS-04 | Keep structure consistent with repository conventions and the Production/Development boundary. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| PS-05 | Verify links, imports, config paths and documentation references. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| PS-06 | Assess reference and migration risk before any authorized move or rename. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| PS-07 | Preserve existing files and verify final repository integrity. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |

**Group 2 — task-specific checks**

| Parameter ID | Task-specific check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| PS-T01 | Validate that the four expected deliverables map to the exact existing canonical Project Mapping partition paths after inspecting the pinned Tree; identify reuse and duplication; do not claim or write shared base-documents as a Team. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |

### design-engineer

- State: not_applicable
- Normal activation count: 0
- Execution mode: not_run
- Work log: Production/Development/Tasks/WP-MODEL-001/design-engineer/work-log.md
- Base-document destination: Production/Development/base-documents/design-engineer
- Fixed parameter IDs: DE-01, DE-02, DE-03, DE-04, DE-05, DE-06, DE-07, DE-08
- Task-specific IDs: none
- Not-applicable reason: Domain schema, provenance/licence policy and eligibility matrix only; no visual product design deliverable.

**Group 1 — fixed parameters**

| Parameter ID | Canonical fixed check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| DE-01 | Maintain coherent visual identity. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| DE-02 | Ensure shared components and patterns are consistent. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| DE-03 | Define consistent colors, tokens, contrast and semantic states. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| DE-04 | Specify readable typography and hierarchy. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| DE-05 | Check layout, spacing, alignment, density and content priority. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| DE-06 | Specify relevant loading, empty, success, warning, error, disabled, selected and focus states. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| DE-07 | Consider Windows desktop sizes, resizing and scaling. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| DE-08 | Provide measurable, implementation-ready specifications. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |

**Group 2 — task-specific checks**

| Parameter ID | Task-specific check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| none | No Group 2 check assigned. | No result claimed. | Not applicable to this role's current scope. | not_applicable |

### ux-interaction-engineer

- State: not_applicable
- Normal activation count: 0
- Execution mode: not_run
- Work log: Production/Development/Tasks/WP-MODEL-001/ux-interaction-engineer/work-log.md
- Base-document destination: Production/Development/base-documents/ux-interaction-engineer
- Fixed parameter IDs: UX-01, UX-02, UX-03, UX-04, UX-05, UX-06, UX-07, UX-08
- Task-specific IDs: none
- Not-applicable reason: No UI or user-interaction deliverable in this Task; related model discovery/UI flows belong to other Catalog Tasks.

**Group 1 — fixed parameters**

| Parameter ID | Canonical fixed check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| UX-01 | Map the user goal and complete interaction flow. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| UX-02 | Ensure controls, terms, decisions and feedback are understandable. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| UX-03 | Remove unnecessary steps and cognitive load without weakening safety. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| UX-04 | Prevent avoidable user errors through clear constraints and feedback. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| UX-05 | Address loading, empty, progress, success, error, cancellation and timeout states. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| UX-06 | Provide suitable retry, resume, undo and recovery paths. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| UX-07 | Consider keyboard use, focus, readability and accessibility. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |
| UX-08 | Preserve terminology, navigation and predictable state transitions. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | not_applicable |

**Group 2 — task-specific checks**

| Parameter ID | Task-specific check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| none | No Group 2 check assigned. | No result claimed. | Not applicable to this role's current scope. | not_applicable |

### feasibility-engineer

- State: queued
- Normal activation count: 0
- Execution mode: not_run
- Work log: Production/Development/Tasks/WP-MODEL-001/feasibility-engineer/work-log.md
- Base-document destination: Production/Development/base-documents/project-structure-engineer
- Fixed parameter IDs: FE-01, FE-02, FE-03, FE-04, FE-05, FE-06, FE-07
- Task-specific IDs: FE-T01, FE-T02, FE-T03, FE-T04, FE-T05

**Group 1 — fixed parameters**

| Parameter ID | Canonical fixed check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| FE-01 | Assess technical feasibility and platform/architecture constraints. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| FE-02 | Assess effort, duration and sequencing realistically. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| FE-03 | Identify economic, hardware, service, skill and maintenance resources. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| FE-04 | Identify third-party, approval, licensing, infrastructure and availability dependencies. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| FE-05 | List assumptions and evidence required to validate them. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| FE-06 | State estimate confidence, uncertainty and missing information. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| FE-07 | Compare realistic alternatives and fallbacks. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |

**Group 2 — task-specific checks**

| Parameter ID | Task-specific check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| FE-T01 | Define a versioned model metadata schema covering all source-required catalogue fields, including exact model revision, architecture, size, supported tasks, context, quantization, runtime and hardware/storage needs. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |
| FE-T02 | Define provenance and artifact-integrity requirements separately from authenticity claims and licence review, including official source, immutable revision, artifact inventory, cryptographic digest and verification evidence without inventing a model or hash. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |
| FE-T03 | Define a per-model-version licence assessment and deployment-eligibility matrix for code and weights, including use, modification, redistribution, hosting and compute-node distribution; unknown or restrictive rights remain unapproved. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |
| FE-T04 | Separate local and distributed deployment eligibility using runtime, quantization, partitionability, hardware and network factors; label the source 20-percent resource margin as a heuristic, not measured capacity. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |
| FE-T05 | Preserve child Tasks WP-MODEL-002 through WP-MODEL-006 and existing implementation-input allocations; do not create Tasks, change dependencies, select technologies or implement product features. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |

### idea-alignment-engineer

- State: queued
- Normal activation count: 0
- Execution mode: not_run
- Work log: Production/Development/Tasks/WP-MODEL-001/idea-alignment-engineer/work-log.md
- Base-document destination: Production/Development/base-documents/project-mapping-engineer
- Fixed parameter IDs: IA-01, IA-02, IA-03, IA-04, IA-05, IA-06
- Task-specific IDs: IA-T01

**Group 1 — fixed parameters**

| Parameter ID | Canonical fixed check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| IA-01 | Check alignment with the approved product purpose. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| IA-02 | Preserve the intended value proposition. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| IA-03 | Check fit with target users and documented needs. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| IA-04 | Respect approved scope, exclusions and decisions. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| IA-05 | Detect feature creep, assumption-driven changes and goal substitution. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| IA-06 | Explain long-term impact and fidelity to user intent. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |

**Group 2 — task-specific checks**

| Parameter ID | Task-specific check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| IA-T01 | Preserve source-defined model requirements and distinguish observed evidence, owner-approved decisions, source requirements, proposals, assumptions and unknowns; do not invent model choices, runtime behavior, resource limits or licence approval. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |

### project-mapping-engineer

- State: queued
- Normal activation count: 0
- Execution mode: not_run
- Work log: Production/Development/Tasks/WP-MODEL-001/project-mapping-engineer/work-log.md
- Base-document destination: Production/Development/base-documents/project-mapping-engineer
- Fixed parameter IDs: PM-01, PM-02, PM-03, PM-04, PM-05, PM-06, PM-07
- Task-specific IDs: PM-T01, PM-T02, PM-T03, PM-T04

**Group 1 — fixed parameters**

| Parameter ID | Canonical fixed check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| PM-01 | Identify all relevant current and planned components. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| PM-02 | Inspect and state actual current status from real files, code or behavior. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| PM-03 | Trace inputs, outputs, owners and consumers. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| PM-04 | Map component links, contracts, data flows and control flows. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| PM-05 | Reference actual repository paths, source sections and evidence. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| PM-06 | Detect gaps, duplicates, orphans, ambiguity and unknowns. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |
| PM-07 | Preserve requirement-to-task-to-component-to-evidence traceability and separate current from target state. | A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found. | Pinned source section and exact repository path; use command/CI/runtime output only if actually executed. | pending |

**Group 2 — task-specific checks**

| Parameter ID | Task-specific check | Expected result | Evidence required | Status |
|---|---|---|---|---|
| PM-T01 | At the final Mapping Gate, inspect every canonical role Work Log for WP-MODEL-001, including not_applicable roles, and reconcile claims to the pinned source, paths and evidence. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |
| PM-T02 | Map the four Task Catalog deliverables into existing domain-model/data, decisions/risks, interfaces/contracts and security/privacy Project Mapping partitions without directly editing those Coordinator-owned files as a Team. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |
| PM-T03 | Record the absence of registered Model/Runtime/Node/Network Contract IDs and do not treat MAP documentation references as owned or consumed Contract IDs. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |
| PM-T04 | Preserve child Tasks WP-MODEL-002 through WP-MODEL-006 and existing implementation-input links; identify impacts only with Graph and Contract evidence. | Task-specific condition passes only after evidence review. | Exact pinned paths, source and role hand-off. | pending |


Consultation does not count as a normal activation. Completed roles are not reactivated.

## 7. Consultation register

No consultation is requested at Bootstrap creation. Owner questions about licence, source approval, resources or interfaces must be recorded with exact evidence; absence of a reply is not approval.

| ID | Requester | Recipient | Date/order | Question | Reason/context | Evidence | Requested answer | Actual response | Response evidence | Decision/use | Result | State |
|---|---|---|---|---|---|---|---|---|---|---|---|

## 8. Integration and hand-off

- Team Candidate must be a branchless Git object with sole Parent exactly ce661d5f3a89cb40870348d7f009624994b311e3. Teams create no Branch, Ref, PR or Merge.
- No Team Candidate exists at Bootstrap creation; Candidate SHA, Tree SHA and Parent SHA remain null.
- Team claims only six selected non-Coordinator Work Logs under Tasks/WP-MODEL-001. Task Status, Senior Work Log, unselected role logs, Graph, Catalog, Registry, Protocol, Template, Guard, Tests, Work Breakdown, Vision and Project Mapping files remain Coordinator-owned.
- Shared Base Documents are changed only by Coordinator after evidence-backed hand-off acceptance.
- owned_contract_ids and consumed_contract_ids are empty. No registered Model/Runtime/Node/Network Contract is present; MAP references are not Contract IDs.
- exclusive_resource_claims is empty. No CPU/GPU/VRAM/storage/port/bandwidth/service/network/secret is reserved.
- Handoff includes the four outputs, actual model/revision/hash/source only when real artifacts are selected, licence/provenance findings, local/distributed status, risks, evidence/test limitations, all Work Logs and Candidate SHA/Tree/Parent/Diff.
- At Team hand-off: integration_status=not_ready and main_integration_commit_sha=null.

## 9. Final acceptance and graph decision

Graph status is in_progress. No deliverable is created or verified; all five Acceptance criteria are pending; actual_output_paths is empty; no Task attempt or product test is recorded. This state only represents Task selection and initialization.

Before completion, all four deliverables must exist in Coordinator-owned expected paths, applicable parameters and Acceptance criteria need evidence, the final Project Mapping Gate must inspect all ten Work Logs, Safety/QA reviews must be accepted, the exact Team Candidate must be independently verified and integrated by Coordinator PR, exact-Head PR CI and exact-Merge-SHA Post-merge CI must pass, and Senior acceptance must be recorded. Unknown model provenance, integrity or licence remains unapproved.

## 10. Append-only change record

| Date/time | Author | Section | Change | Reason/evidence |
|---|---|---|---|---|
| 2026-12-01T17:59:05.578Z | senior-engineer | Task selection / Schema 1.4 / WAVE-003 Bootstrap | Selected WP-MODEL-001 for Team 02; initialized immutable API Snapshot, NEW_BATCH manifest and ten initialization-only Work Logs; set only the Model Graph node in_progress; coordinated controlled parallel with active WP-IDENTITY-001 without changing its existing Base, Snapshot, Batch, Workspace, claims or Feasibility activation. No product implementation is claimed. | Main ce661d5f3a89cb40870348d7f009624994b311e3; Tree 09989762a18a4603e664514367e92977abb24a0b; source/Graph/Catalog Blob SHAs recorded in source_baseline; WP-INIT-002 done; WAVE-003 order4; Identity Batch BATCH-20261201-001 retained at Base bc872004d93049c00417e5c26b9de74b3b84a25a; new Batch BATCH-20261201-002; reserved versions 0.1.53 / 0.1.54 / 0.1.55. |
| 2026-12-01T18:20:24.832Z | senior-engineer | Scheduling / Wave execution | Added WP-SECURITY-001 (Team 04, order 6) as third controlled-parallel Task; preserved this Task's immutable Base, Snapshot, Batch, Workspace, claimed paths, dependencies and role states. | Owner-authorized Schema 1.4 Registry; 3 active / 4 maximum; same WAVE-003; disjoint Task-specific Work Logs; unique Workspaces; no Contract/resource claims; pinned main 671be1b2722c991858196abf54eece0905b1f121. |

## 11. Dependency-edge review register

| Prerequisite | Edge type | Classification | Validation | Observed status | Required artifact | Consumer reason | Evidence | Reviewer/time | Scheduling effect |
|---|---|---|---|---|---|---|---|---|---|
| WP-INIT-002 | blocks | hard_dependency | validated | done | Accepted decomposition, source/domain map, ownership baseline and child allocation. | Required for model catalogue, metadata, provenance, integrity, licence and eligibility baseline. | WP-INIT-002 Task Status; Graph; ce661d5f3a89cb40870348d7f009624994b311e3 | senior-engineer / 2026-12-01T17:59:05.578Z | prerequisite satisfied |

## 12. Task-level execution attempt ledger

No WP-MODEL-001 Task execution attempt exists at Bootstrap creation. Coordinator Bootstrap/CI is control-plane evidence, not a product Task attempt or Model/runtime test. First specialist attempt is added only when a role actually begins, with timestamps, result, exact paths, commit SHA or explicit null/reason, related commits, tests, environment, failure/blocker and hash-chain evidence.

| Attempt ID | Start/end | Result/summary | Changed files | Commit SHA + reason | Related commits | Tests/checks and environment | Failure | Blocker/reopen | Contract changes | Device/host | Model revision/hash | Snapshot | Follow-up |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

## 13. Contract revalidation and external deferral

- Contract revalidation state: not_required for existing contracts; the pinned interface/contract map has no registered Model/Runtime/Node/Network Contract with a real ID, owner, Provider, Consumer, version and schema to revalidate.
- This does not mean a new provenance/integrity baseline or executable API Contract is approved. New interfaces remain gaps until real owners, Providers/Consumers, versions and schemas are decided and validated.
- No external deferral is created at Bootstrap. Unknown model/licence/resource states stay pending/unapproved.
- Evidence: Project Mapping interfaces/contracts and domain-model/data partitions at pinned Base.


## 14. Canonical machine-readable task-status record

<!-- WHITEP_TASK_STATUS_RECORD_START -->
```json
{
  "schema_version": "1.4",
  "task_id": "WP-MODEL-001",
  "graph_status": "in_progress",
  "source_baseline": {
    "source_path": "Production/task-decomposition/main-document.md",
    "source_version": "1.0",
    "main_commit_sha": "ce661d5f3a89cb40870348d7f009624994b311e3",
    "source_blob_sha": "5253d29bd2f70043719777d6335200b498c81ffb",
    "graph_blob_sha": "4e1602a24e816d476902bc453126ce86d3e0d08c",
    "catalog_blob_sha": "1674819ac024f152cf9a538db989b859501de550",
    "captured_at": "2026-12-01T17:59:05.578Z"
  },
  "execution_plan": {
    "topological_order": 4,
    "wave_id": "WAVE-003",
    "wave_index": 3,
    "scheduling_mode": "controlled_parallel",
    "parallelism_authorized": true,
    "parallelism_reason": "Owner-authorized controlled parallel execution under live Team Registry Schema 1.4. WP-MODEL-001 (Team 02, order 4, Batch BATCH-20261201-002, immutable Base ce661d5f3a89cb40870348d7f009624994b311e3), WP-IDENTITY-001 (Team 03, order 5, Batch BATCH-20261201-001, immutable Base bc872004d93049c00417e5c26b9de74b3b84a25a) and WP-SECURITY-001 (Team 04, order 6, Batch BATCH-20261201-003, immutable Base 671be1b2722c991858196abf54eece0905b1f121) all derive WAVE-003; exactly three Tasks are active (within global cap four). Each Task retains its own Batch/Base/Snapshot/Workspace. Six claimed specialist Work Logs per Task are disjoint by Task directory; Workspaces are unique; no active Task claims owned/consumed Contract IDs or exclusive resources. Coordinator integration remains globally serialized to one open PR.",
    "parallelism_evidence": [
      "Production/Development/dependency-graph.json",
      "Production/Development/Tasks/WP-IDENTITY-001/task-status.md",
      "Production/Development/Tasks/WP-MODEL-001/task-status.md",
      "Production/Development/Tasks/WP-SECURITY-001/task-status.md",
      "Production/Development/team-readiness-history.md",
      "Production/Development/team-registry.json",
      "Production/Development/main-only-integration-protocol.md",
      "https://github.com/artinrahimi81/White-P/commit/671be1b2722c991858196abf54eece0905b1f121"
    ],
    "team_execution": {
      "team_id": "team-02-ai-compute",
      "execution_batch_id": "BATCH-20261201-002",
      "workspace_id": "WP-MODEL-001-ce661d5f-API-SNAPSHOT-001",
      "workspace_mode": "github_api_snapshot",
      "workspace_provider": "github_connector",
      "snapshot_commit_sha": "ce661d5f3a89cb40870348d7f009624994b311e3",
      "snapshot_tree_sha": "09989762a18a4603e664514367e92977abb24a0b",
      "snapshot_captured_at": "2026-12-01T17:59:05.578Z",
      "candidate_transport": "github_git_database_api",
      "base_main_sha": "ce661d5f3a89cb40870348d7f009624994b311e3",
      "main_target_branch": "main",
      "branch_created": false,
      "branch_name": null,
      "claimed_paths": [
        "Production/Development/Tasks/WP-MODEL-001/project-structure-engineer/work-log.md",
        "Production/Development/Tasks/WP-MODEL-001/idea-alignment-engineer/work-log.md",
        "Production/Development/Tasks/WP-MODEL-001/feasibility-engineer/work-log.md",
        "Production/Development/Tasks/WP-MODEL-001/safety-engineer/work-log.md",
        "Production/Development/Tasks/WP-MODEL-001/qa-testing-engineer/work-log.md",
        "Production/Development/Tasks/WP-MODEL-001/project-mapping-engineer/work-log.md"
      ],
      "owned_contract_ids": [],
      "consumed_contract_ids": [],
      "exclusive_resource_claims": [],
      "patch_commit_sha": null,
      "candidate_parent_sha": null,
      "candidate_tree_sha": null,
      "main_integration_commit_sha": null,
      "integration_status": "not_ready",
      "coordinator_validation": {
        "created_by_role": "senior-engineer",
        "branch_name": null,
        "base_branch": "main",
        "pull_request_number": null,
        "pull_request_url": null,
        "pull_request_state": "not_created",
        "head_sha": null,
        "base_sha": null,
        "ci_status": "not_run",
        "ci_run_id": null,
        "ci_url": null,
        "merge_commit_sha": null,
        "merged_at": null
      }
    }
  },
  "prerequisite_reviews": [
    {
      "task_id": "WP-INIT-002",
      "edge_type": "blocks",
      "classification": "hard_dependency",
      "validation_status": "validated",
      "observed_predecessor_status": "done",
      "required_artifact": "Accepted project decomposition, source/domain map, ownership baseline and child work-package allocation.",
      "consumer_reason": "WP-MODEL-001 requires the completed canonical decomposition and ownership baseline before defining model catalogue, provenance, licensing and deployment-eligibility constraints.",
      "rationale": "WP-INIT-002 is the sole direct incoming Graph dependency at the pinned Base; it is a hard output dependency and its provider is done.",
      "evidence": [
        "Production/Development/Tasks/WP-INIT-002/task-status.md",
        "Production/Development/task-catalog.md",
        "Production/Development/dependency-graph.json"
      ],
      "reviewed_by": "senior-engineer",
      "reviewed_at": "2026-12-01T17:59:05.578Z"
    }
  ],
  "acceptance_criteria": [
    {
      "id": "ACC-001",
      "description": "Catalogue fields are covered.",
      "expected_result": "The versioned model metadata schema accounts for the source-defined identity, developer/source, architecture, size/parameter, task, context, quantization, runtime/engine, hardware, memory, storage, download and licence-reference fields. Unapproved fields remain proposed or open.",
      "verification_method": "Cross-check every schema field against pinned source sections 2 and 4 and the Catalog deliverable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "id": "ACC-002",
      "description": "Exact versions and sources are traceable.",
      "expected_result": "Each future model entry is keyed to an exact model/version/revision and authoritative source; code and weight artifacts are separately enumerated; no version is inferred from a display name or family label.",
      "verification_method": "Review source/revision fields and evidence requirements; do not claim a concrete model review where no model is selected.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "id": "ACC-003",
      "description": "Integrity and licence reviews are separate.",
      "expected_result": "Artifact provenance and digest/integrity checks are defined independently from publisher authenticity and per-version licence assessment; each has separate evidence and unknown-state handling.",
      "verification_method": "Inspect provenance/integrity and per-version licence deliverables as separate items.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "id": "ACC-004",
      "description": "Local and distributed deployment eligibility differ.",
      "expected_result": "The matrix evaluates local and distributed use separately, including partitionability, runtime, quantization, hardware, memory and network constraints; missing evidence remains unknown/unapproved.",
      "verification_method": "Review local/distributed eligibility against pinned source sections 5 and 9; verify no unmeasured capacity is asserted.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "id": "ACC-005",
      "description": "Restricted or unknown models are not silently approved.",
      "expected_result": "Unknown provenance, unknown exact revision, missing hash verification, ambiguous/restrictive licence or missing owner decision remain blocked or unapproved; downloadable/open-weight status is not treated as licence approval.",
      "verification_method": "Review negative/unknown-state handling and confirm unknown entries never default to approved.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    }
  ],
  "actual_output_paths": [],
  "evidence": [
    "Production/task-decomposition/main-document.md",
    "Production/Development/task-catalog.md",
    "Production/Development/dependency-graph.json",
    "Production/Development/team-registry.json",
    "Production/Development/main-only-integration-protocol.md",
    "Production/Development/Tasks/WP-INIT-002/task-status.md",
    "Production/Development/base-documents/project-mapping-engineer/task-reports-domain-model-data-and-persistence.md",
    "Production/Development/base-documents/project-mapping-engineer/task-reports-interfaces-contracts-and-dependencies.md",
    "https://github.com/artinrahimi81/White-P/commit/ce661d5f3a89cb40870348d7f009624994b311e3"
  ],
  "execution_history": [],
  "execution_summary": {
    "attempt_count": 0,
    "failed_attempt_count": 0,
    "last_attempt_id": null,
    "last_attempt_result": null,
    "changed_files": [],
    "related_commits": [],
    "tests_passed": [],
    "tests_failed": [],
    "blocked_reason": null,
    "reopened_reason": null
  },
  "agent_reviews": [
    {
      "role_id": "senior-engineer",
      "state": "not_scheduled",
      "normal_activation_count": 0,
      "execution_mode": "not_run",
      "work_log_path": "Production/Development/Tasks/WP-MODEL-001/senior-engineer/work-log.md",
      "base_document_destination": "Production/Development/base-documents/project-mapping-engineer",
      "fixed_parameter_ids": [
        "SE-01",
        "SE-02",
        "SE-03",
        "SE-04",
        "SE-05",
        "SE-06",
        "SE-07",
        "SE-08",
        "SE-09",
        "SE-10",
        "SE-11",
        "SE-12",
        "SE-13",
        "SE-14",
        "SE-15",
        "SE-16"
      ],
      "task_specific_parameter_ids": [],
      "not_applicable_reason": null
    },
    {
      "role_id": "execution-engineer",
      "state": "not_applicable",
      "normal_activation_count": 0,
      "execution_mode": "not_run",
      "work_log_path": "Production/Development/Tasks/WP-MODEL-001/execution-engineer/work-log.md",
      "base_document_destination": "Production/Development/base-documents/project-structure-engineer",
      "fixed_parameter_ids": [
        "EX-01",
        "EX-02",
        "EX-03",
        "EX-04",
        "EX-05",
        "EX-06",
        "EX-07"
      ],
      "task_specific_parameter_ids": [],
      "not_applicable_reason": "Domain baseline/specification gate; Catalog excludes product feature implementation and assigns no code or runtime deliverable."
    },
    {
      "role_id": "qa-testing-engineer",
      "state": "queued",
      "normal_activation_count": 0,
      "execution_mode": "not_run",
      "work_log_path": "Production/Development/Tasks/WP-MODEL-001/qa-testing-engineer/work-log.md",
      "base_document_destination": "Production/Development/base-documents/safety-engineer",
      "fixed_parameter_ids": [
        "QA-01",
        "QA-02",
        "QA-03",
        "QA-04",
        "QA-05",
        "QA-06",
        "QA-07",
        "QA-08"
      ],
      "task_specific_parameter_ids": [
        "QA-T01",
        "QA-T02",
        "QA-T03",
        "QA-T04",
        "QA-T05"
      ],
      "not_applicable_reason": null
    },
    {
      "role_id": "safety-engineer",
      "state": "queued",
      "normal_activation_count": 0,
      "execution_mode": "not_run",
      "work_log_path": "Production/Development/Tasks/WP-MODEL-001/safety-engineer/work-log.md",
      "base_document_destination": "Production/Development/base-documents/safety-engineer",
      "fixed_parameter_ids": [
        "SAF-01",
        "SAF-02",
        "SAF-03",
        "SAF-04",
        "SAF-05",
        "SAF-06",
        "SAF-07"
      ],
      "task_specific_parameter_ids": [
        "SAF-T01",
        "SAF-T02",
        "SAF-T03",
        "SAF-T04",
        "SAF-T05"
      ],
      "not_applicable_reason": null
    },
    {
      "role_id": "project-structure-engineer",
      "state": "queued",
      "normal_activation_count": 0,
      "execution_mode": "not_run",
      "work_log_path": "Production/Development/Tasks/WP-MODEL-001/project-structure-engineer/work-log.md",
      "base_document_destination": "Production/Development/base-documents/project-structure-engineer",
      "fixed_parameter_ids": [
        "PS-01",
        "PS-02",
        "PS-03",
        "PS-04",
        "PS-05",
        "PS-06",
        "PS-07"
      ],
      "task_specific_parameter_ids": [
        "PS-T01"
      ],
      "not_applicable_reason": null
    },
    {
      "role_id": "design-engineer",
      "state": "not_applicable",
      "normal_activation_count": 0,
      "execution_mode": "not_run",
      "work_log_path": "Production/Development/Tasks/WP-MODEL-001/design-engineer/work-log.md",
      "base_document_destination": "Production/Development/base-documents/design-engineer",
      "fixed_parameter_ids": [
        "DE-01",
        "DE-02",
        "DE-03",
        "DE-04",
        "DE-05",
        "DE-06",
        "DE-07",
        "DE-08"
      ],
      "task_specific_parameter_ids": [],
      "not_applicable_reason": "Domain schema, provenance/licence policy and eligibility matrix only; no visual product design deliverable."
    },
    {
      "role_id": "ux-interaction-engineer",
      "state": "not_applicable",
      "normal_activation_count": 0,
      "execution_mode": "not_run",
      "work_log_path": "Production/Development/Tasks/WP-MODEL-001/ux-interaction-engineer/work-log.md",
      "base_document_destination": "Production/Development/base-documents/ux-interaction-engineer",
      "fixed_parameter_ids": [
        "UX-01",
        "UX-02",
        "UX-03",
        "UX-04",
        "UX-05",
        "UX-06",
        "UX-07",
        "UX-08"
      ],
      "task_specific_parameter_ids": [],
      "not_applicable_reason": "No UI or user-interaction deliverable in this Task; related model discovery/UI flows belong to other Catalog Tasks."
    },
    {
      "role_id": "feasibility-engineer",
      "state": "queued",
      "normal_activation_count": 0,
      "execution_mode": "not_run",
      "work_log_path": "Production/Development/Tasks/WP-MODEL-001/feasibility-engineer/work-log.md",
      "base_document_destination": "Production/Development/base-documents/project-structure-engineer",
      "fixed_parameter_ids": [
        "FE-01",
        "FE-02",
        "FE-03",
        "FE-04",
        "FE-05",
        "FE-06",
        "FE-07"
      ],
      "task_specific_parameter_ids": [
        "FE-T01",
        "FE-T02",
        "FE-T03",
        "FE-T04",
        "FE-T05"
      ],
      "not_applicable_reason": null
    },
    {
      "role_id": "idea-alignment-engineer",
      "state": "queued",
      "normal_activation_count": 0,
      "execution_mode": "not_run",
      "work_log_path": "Production/Development/Tasks/WP-MODEL-001/idea-alignment-engineer/work-log.md",
      "base_document_destination": "Production/Development/base-documents/project-mapping-engineer",
      "fixed_parameter_ids": [
        "IA-01",
        "IA-02",
        "IA-03",
        "IA-04",
        "IA-05",
        "IA-06"
      ],
      "task_specific_parameter_ids": [
        "IA-T01"
      ],
      "not_applicable_reason": null
    },
    {
      "role_id": "project-mapping-engineer",
      "state": "queued",
      "normal_activation_count": 0,
      "execution_mode": "not_run",
      "work_log_path": "Production/Development/Tasks/WP-MODEL-001/project-mapping-engineer/work-log.md",
      "base_document_destination": "Production/Development/base-documents/project-mapping-engineer",
      "fixed_parameter_ids": [
        "PM-01",
        "PM-02",
        "PM-03",
        "PM-04",
        "PM-05",
        "PM-06",
        "PM-07"
      ],
      "task_specific_parameter_ids": [
        "PM-T01",
        "PM-T02",
        "PM-T03",
        "PM-T04"
      ],
      "not_applicable_reason": null
    }
  ],
  "consultations": [],
  "requirement_change_register": [],
  "affected_task_reconciliation": [],
  "edge_change_log": [],
  "contract_revalidation": {
    "state": "not_required",
    "triggering_contracts": [],
    "affected_task_ids": [],
    "reason": "The pinned canonical interface/contract map contains no registered Model, Model Runtime, Compute Node or Network Contract with a real ID, owner, Provider, Consumer, version and schema to revalidate. These unregistered interfaces remain gaps; no Contract ID, owner, Provider/Consumer or version is invented.",
    "evidence": [
      "Production/Development/base-documents/project-mapping-engineer/task-reports-interfaces-contracts-and-dependencies.md",
      "Production/Development/base-documents/project-mapping-engineer/task-reports-domain-model-data-and-persistence.md"
    ]
  },
  "blocked_reason": null,
  "deferral": null,
  "task_definition": {
    "title": "Model catalogue, provenance and licence compliance",
    "section": "Production/task-decomposition/main-document.md sections 2, 4, 5 and 9; Production/Development/task-catalog.md WP-MODEL-001; Production/Development/execution-work-breakdown/01-architecture-desktop-and-ai.md",
    "source_task_id": null,
    "source_change_operation": null,
    "affected_task_ids": [],
    "description": "Produce the approved domain architecture, contract and acceptance baseline required before implementation. Define the versioned model metadata schema, approved-source policy, provenance/integrity baseline, per-version licence review and deployment-eligibility matrix. Preserve child Tasks WP-MODEL-002 through WP-MODEL-006 and existing implementation-input allocations.",
    "implementation_focus": "Domain baseline/specification only. No model selection, download, weight distribution, product code, runtime, scheduler, node/network service, database, GPU allocation or unapproved legal/technical decision is authorized. Separate observed repository state from source requirements, proposals and unknowns.",
    "inputs": [
      {
        "input_id": "IN-001",
        "description": "Owner-authored requirements for model catalogue fields, official sources, model revision, quantization, hardware compatibility, local inference and distributed layer/block partitioning.",
        "source_refs": [
          "Production/task-decomposition/main-document.md sections 2, 4, 5 and 9"
        ],
        "provider_task_ids": [],
        "required_artifact": "Complete owner-authored source specification pinned at the immutable Task Base.",
        "availability": "available",
        "evidence": [
          "Production/task-decomposition/main-document.md"
        ],
        "notes": "Source Blob 5253d29bd2f70043719777d6335200b498c81ffb; source version 1.0; requirements only, no selected model/revision."
      },
      {
        "input_id": "IN-002",
        "description": "Completed project decomposition, source/domain map, ownership baseline and existing child work-package allocation.",
        "source_refs": [
          "Production/Development/Tasks/WP-INIT-002/task-status.md",
          "Production/Development/task-catalog.md",
          "Production/Development/dependency-graph.json"
        ],
        "provider_task_ids": [
          "WP-INIT-002"
        ],
        "required_artifact": "Accepted WP-INIT-002 Task Status and canonical dependency/Catalog baseline.",
        "availability": "available",
        "evidence": [
          "Production/Development/Tasks/WP-INIT-002/task-status.md",
          "Production/Development/dependency-graph.json"
        ],
        "notes": "WP-INIT-002 is the sole direct Graph prerequisite, observed done."
      },
      {
        "input_id": "IN-003",
        "description": "Canonical Project Mapping evidence on system context, architecture, domain data/persistence, interface/contract ownership and security/privacy boundaries, plus the five overall-vision baselines.",
        "source_refs": [
          "Production/Development/base-documents/project-mapping-engineer/",
          "Production/Development/base-documents/safety-engineer/overall-vision.md",
          "Production/Development/base-documents/project-structure-engineer/overall-vision.md",
          "Production/Development/base-documents/design-engineer/overall-vision.md",
          "Production/Development/base-documents/ux-interaction-engineer/overall-vision.md"
        ],
        "provider_task_ids": [],
        "required_artifact": "Existing owner-approved Mapping partitions and Vision documents at the immutable Task Base.",
        "availability": "available",
        "evidence": [
          "Production/Development/base-documents/project-mapping-engineer/task-reports-domain-model-data-and-persistence.md",
          "Production/Development/base-documents/project-mapping-engineer/task-reports-interfaces-contracts-and-dependencies.md"
        ],
        "notes": "The pinned map records conceptual Model/Model Version and Compute Node/Network concepts but no real Loader, Runtime, Scheduler, artifact store or node execution service."
      },
      {
        "input_id": "IN-004",
        "description": "Canonical delivery constraints and existing Model child decomposition for later implementation Tasks.",
        "source_refs": [
          "Production/Development/product-delivery-contract.json",
          "Production/Development/execution-work-breakdown/01-architecture-desktop-and-ai.md"
        ],
        "provider_task_ids": [],
        "required_artifact": "Current product-delivery rules and existing WP-MODEL child work breakdown.",
        "availability": "available",
        "evidence": [
          "Production/Development/product-delivery-contract.json",
          "Production/Development/execution-work-breakdown/01-architecture-desktop-and-ai.md"
        ],
        "notes": "Existing implementation-input records for child tasks are preserved; no new child Task or provider Contract is invented."
      }
    ],
    "outputs": [
      {
        "output_id": "OUT-001",
        "description": "Versioned Model Metadata domain schema, including exact identity/revision, provenance references, architecture, task support, context, quantization, runtime/engine and hardware/storage requirements.",
        "output_type": "document",
        "expected_path": "Production/Development/base-documents/project-mapping-engineer/task-reports-domain-model-data-and-persistence.md",
        "acceptance_criteria_ids": [
          "ACC-001",
          "ACC-002",
          "ACC-004"
        ],
        "status": "pending",
        "actual_paths": [],
        "evidence": [],
        "not_applicable_reason": null
      },
      {
        "output_id": "OUT-002",
        "description": "Approved-source policy baseline and source/revision admission decision fields; actual source/model approvals remain open until exact versions are reviewed.",
        "output_type": "document",
        "expected_path": "Production/Development/base-documents/project-mapping-engineer/task-reports-decisions-risks-and-open-questions.md",
        "acceptance_criteria_ids": [
          "ACC-002",
          "ACC-005"
        ],
        "status": "pending",
        "actual_paths": [],
        "evidence": [],
        "not_applicable_reason": null
      },
      {
        "output_id": "OUT-003",
        "description": "Provenance and artifact-integrity baseline, including exact source/revision, artifact inventory, digest verification evidence and authenticity limitations; no unregistered executable Contract is claimed.",
        "output_type": "document",
        "expected_path": "Production/Development/base-documents/project-mapping-engineer/task-reports-interfaces-contracts-and-dependencies.md",
        "acceptance_criteria_ids": [
          "ACC-002",
          "ACC-003",
          "ACC-005"
        ],
        "status": "pending",
        "actual_paths": [],
        "evidence": [],
        "not_applicable_reason": null
      },
      {
        "output_id": "OUT-004",
        "description": "Per-model-version licence review and local-versus-distributed deployment-eligibility matrix; unknown rights remain unapproved.",
        "output_type": "document",
        "expected_path": "Production/Development/base-documents/project-mapping-engineer/task-reports-security-trust-boundaries-and-privacy.md",
        "acceptance_criteria_ids": [
          "ACC-003",
          "ACC-004",
          "ACC-005"
        ],
        "status": "pending",
        "actual_paths": [],
        "evidence": [],
        "not_applicable_reason": null
      }
    ],
    "required_verification_gates": [
      {
        "gate_id": "GATE-001",
        "kind": "documentation",
        "description": "Verify that catalogue fields, source/revision traceability, provenance/integrity, per-version licence review and local/distributed eligibility are separately defined and traceable to pinned source, Catalog and existing mapping partitions.",
        "ci_required": false
      },
      {
        "gate_id": "GATE-002",
        "kind": "static_analysis",
        "description": "Validate complete Schema 1.4 Task Status, exact fixed/task-specific registers, Graph/prerequisite/manifest/team/role/path/contract/resource contracts and repository planning/product-delivery integrity on exact Coordinator Task Validation PR Head.",
        "ci_required": true
      },
      {
        "gate_id": "GATE-003",
        "kind": "security",
        "description": "Complete independent Safety review of model supply-chain provenance, artifact tampering, licence/redistribution boundaries and distributed-inference privacy exposure.",
        "ci_required": false
      },
      {
        "gate_id": "GATE-004",
        "kind": "manual_acceptance",
        "description": "Senior Engineer independently verifies all four outputs, five acceptance criteria, ten Work Logs including not_applicable roles, open decisions and final Project Mapping hand-back.",
        "ci_required": false
      }
    ],
    "start_condition": "The separate WAVE-003 Bootstrap must merge and pass exact-SHA Post-merge CI before any specialist activation. Project Structure Engineer is the first queued normal specialist and must complete its path/ownership gate before any content-producing role begins. Subsequent specialists run sequentially after each accepted hand-off; Project Mapping is the final mandatory gate.",
    "acceptance_summary": "A source-traceable model catalogue and per-version governance baseline is handed off for implementation. Catalogue fields are covered; exact model/source revisions are traceable; artifact integrity/provenance is distinct from licence review; local/distributed eligibility differ; unknown or restricted model versions remain unapproved. No model, revision, licence decision, resource capacity, runtime or distributed production behavior is invented.",
    "status_label_fa": "در حال انجام",
    "notes": [
      "Catalog classification is Domain baseline / specification gate; Primary owner is feasibility-engineer. Product implementation and duplicate child ownership are excluded.",
      "The pinned Tree contains planning/process artifacts and Project Mapping partitions, but no actual Model Loader, Runtime, Scheduler, model artifact store, Compute Node execution service, Network implementation, database schema or product test target.",
      "No concrete model name, publisher revision, weight file, source URL, file hash, quantization, licence text or runtime has been selected.",
      "Open decisions include approved model sources; exact model/version/revision; code/weights licence scope and commercial/redistribution/hosting rights; publisher authenticity method; approved digest/signature procedure; permitted file formats and quantization; runtime adapter; supported task/context limits; benchmarked hardware margins; distributed partition unit and activation transfer; resource reservations/network thresholds; intermediate-data exposure; storage/retention/distribution policy; responsible approval owner.",
      "Source 20-percent resource margin is a heuristic, not benchmarked headroom or verified capacity. No CPU/RAM/GPU/VRAM/storage/network values are measured.",
      "Distributed inference remains distinct from local inference. Pipeline/Layer/Block partitioning follows the source baseline; Tensor Parallelism is not introduced without approval.",
      "No model, binary artifact, prompt, activation, result, credential or secret is written to Work Logs.",
      "No registered Model/Runtime/Node/Network Contract with Contract ID, owner, Provider, Consumer, version and schema exists in the pinned interface map. MAP references are not Contract IDs.",
      "Model downloads, hash checks, specific licence-file inspection, local inference, Windows runtime, GPU/VRAM, network, multi-node partitioning, failure recovery and end-to-end execution tests have not been executed. Repository control-plane CI cannot prove them.",
      "Project Structure Engineer must validate the four existing Project Mapping destinations; only selected Team Work Logs are claimed."
    ]
  },
  "expected_output_paths": [
    "Production/Development/base-documents/project-mapping-engineer/task-reports-domain-model-data-and-persistence.md",
    "Production/Development/base-documents/project-mapping-engineer/task-reports-decisions-risks-and-open-questions.md",
    "Production/Development/base-documents/project-mapping-engineer/task-reports-interfaces-contracts-and-dependencies.md",
    "Production/Development/base-documents/project-mapping-engineer/task-reports-security-trust-boundaries-and-privacy.md"
  ],
  "parameter_reviews": [
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-01",
      "group": "fixed",
      "check": "Read graph, catalog, relevant complete source, existing task records, all role prompts and five overall-vision files.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-02",
      "group": "fixed",
      "check": "Select or resume only a task whose genuine direct prerequisites are satisfied.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-03",
      "group": "fixed",
      "check": "Keep graph nodes to exactly three keys and validate true direct acyclic dependencies.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-04",
      "group": "fixed",
      "check": "Define complete scope, exclusions, outputs, interfaces and verifiable acceptance criteria.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-05",
      "group": "fixed",
      "check": "Choose relevant roles and their order, task-specific parameters and baseline destinations before activation.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-06",
      "group": "fixed",
      "check": "Enforce one normal activation per role and bounded consultation-only responses.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-07",
      "group": "fixed",
      "check": "Verify real outputs, evidence, tests, integration and final acceptance.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-08",
      "group": "fixed",
      "check": "Capture the exact read-only source version, current main commit, source blob, graph blob and catalog blob before creating or resuming a task record.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-09",
      "group": "fixed",
      "check": "Derive a deterministic topological order and conservative execution waves from the complete current graph.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-10",
      "group": "fixed",
      "check": "Record each selected task's derived topological position and wave in task-status.md without adding scheduling fields to graph nodes.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-11",
      "group": "fixed",
      "check": "Distinguish wave readiness from concurrency authorization; preserve White-P's one-active-task and sequential-role rules by default.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-12",
      "group": "fixed",
      "check": "Version each approved requirement or shared-contract change and record exact changed requirement IDs, before/after versions, reason and evidence.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-13",
      "group": "fixed",
      "check": "Trace each change to directly and transitively affected tasks, interfaces, consumers and acceptance evidence.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-14",
      "group": "fixed",
      "check": "Reconcile every affected historical task individually while preserving its baseline status and previous evidence.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-15",
      "group": "fixed",
      "check": "Require evidence-backed contract and acceptance revalidation before relying on affected historical completion; document any justified status transition.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "senior-engineer",
      "parameter_id": "SE-16",
      "group": "fixed",
      "check": "Derive impact counts and status summaries from canonical change/reconciliation records instead of manually maintained duplicate totals.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "execution-engineer",
      "parameter_id": "EX-01",
      "group": "fixed",
      "check": "Conform to approved requirements and the exact task scope.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "Domain baseline/specification gate; Catalog excludes product feature implementation and assigns no code or runtime deliverable."
    },
    {
      "role_id": "execution-engineer",
      "parameter_id": "EX-02",
      "group": "fixed",
      "check": "Verify implementation logic and relevant state transitions.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "Domain baseline/specification gate; Catalog excludes product feature implementation and assigns no code or runtime deliverable."
    },
    {
      "role_id": "execution-engineer",
      "parameter_id": "EX-03",
      "group": "fixed",
      "check": "Create complete real outputs; plans, stubs, mocks and placeholders are not implementation.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "Domain baseline/specification gate; Catalog excludes product feature implementation and assigns no code or runtime deliverable."
    },
    {
      "role_id": "execution-engineer",
      "parameter_id": "EX-04",
      "group": "fixed",
      "check": "Respect approved APIs, contracts, data formats, persistence rules and interfaces.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "Domain baseline/specification gate; Catalog excludes product feature implementation and assigns no code or runtime deliverable."
    },
    {
      "role_id": "execution-engineer",
      "parameter_id": "EX-05",
      "group": "fixed",
      "check": "Keep changes within scope; avoid unrelated refactors and features.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "Domain baseline/specification gate; Catalog excludes product feature implementation and assigns no code or runtime deliverable."
    },
    {
      "role_id": "execution-engineer",
      "parameter_id": "EX-06",
      "group": "fixed",
      "check": "Follow existing project conventions and maintain readable, supportable code.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "Domain baseline/specification gate; Catalog excludes product feature implementation and assigns no code or runtime deliverable."
    },
    {
      "role_id": "execution-engineer",
      "parameter_id": "EX-07",
      "group": "fixed",
      "check": "Record exact changed paths and run appropriate initial checks; report only observed results.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "Domain baseline/specification gate; Catalog excludes product feature implementation and assigns no code or runtime deliverable."
    },
    {
      "role_id": "qa-testing-engineer",
      "parameter_id": "QA-01",
      "group": "fixed",
      "check": "Map every acceptance criterion to a check.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "qa-testing-engineer",
      "parameter_id": "QA-02",
      "group": "fixed",
      "check": "Verify valid and normal/positive workflows.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "qa-testing-engineer",
      "parameter_id": "QA-03",
      "group": "fixed",
      "check": "Test invalid, malformed, missing or unauthorized inputs where relevant.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "qa-testing-engineer",
      "parameter_id": "QA-04",
      "group": "fixed",
      "check": "Test boundary values and state transitions.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "qa-testing-engineer",
      "parameter_id": "QA-05",
      "group": "fixed",
      "check": "Verify relevant component integration and contracts.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "qa-testing-engineer",
      "parameter_id": "QA-06",
      "group": "fixed",
      "check": "Check for regressions in related existing behavior.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "qa-testing-engineer",
      "parameter_id": "QA-07",
      "group": "fixed",
      "check": "Record reproducible commands, environment assumptions and actual results.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "qa-testing-engineer",
      "parameter_id": "QA-08",
      "group": "fixed",
      "check": "Record defects, severity, evidence, and retest results.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "qa-testing-engineer",
      "parameter_id": "QA-T01",
      "group": "task_specific",
      "check": "Map every WP-MODEL-001 acceptance criterion to an explicit documentary/static verification method and evidence requirement; keep all criteria pending until reviewed.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "qa-testing-engineer",
      "parameter_id": "QA-T02",
      "group": "task_specific",
      "check": "Verify complete model metadata field coverage against the pinned source sections 2 and 4, including version/revision, architecture, task support, context, quantization, hardware and storage requirements.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "qa-testing-engineer",
      "parameter_id": "QA-T03",
      "group": "task_specific",
      "check": "Verify the provenance/integrity register is distinct from the per-version licence register and that both trace exact source and revision without conflating them.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "qa-testing-engineer",
      "parameter_id": "QA-T04",
      "group": "task_specific",
      "check": "Verify local and distributed eligibility are separate and unknown, unverified or restricted model versions remain unapproved.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "qa-testing-engineer",
      "parameter_id": "QA-T05",
      "group": "task_specific",
      "check": "Separate repository Graph Guard CI evidence from unavailable model-download, hash, runtime, GPU, Windows and multi-node product tests; record environmental limits, not inferred success.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "safety-engineer",
      "parameter_id": "SAF-01",
      "group": "fixed",
      "check": "Identify assets, actors, privileges, sensitive data and trust boundaries.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "safety-engineer",
      "parameter_id": "SAF-02",
      "group": "fixed",
      "check": "Identify realistic threats, misuse, failures and harm scenarios.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "safety-engineer",
      "parameter_id": "SAF-03",
      "group": "fixed",
      "check": "Assess likelihood and impact/severity separately and explain uncertainty.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "safety-engineer",
      "parameter_id": "SAF-04",
      "group": "fixed",
      "check": "Identify preventive controls.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "safety-engineer",
      "parameter_id": "SAF-05",
      "group": "fixed",
      "check": "Identify detection, containment, correction, rollback and recovery controls.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "safety-engineer",
      "parameter_id": "SAF-06",
      "group": "fixed",
      "check": "Verify control effectiveness by inspection or tests; separate implemented from proposed controls.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "safety-engineer",
      "parameter_id": "SAF-07",
      "group": "fixed",
      "check": "Record residual risk, assumptions, owners and decisions requiring approval.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "safety-engineer",
      "parameter_id": "SAF-T01",
      "group": "task_specific",
      "check": "Assess model-source and artifact-supply-chain risks, revision substitution, checksum mismatch, tampering and limits of trusting an official repository; distinguish provenance evidence from cryptographic authenticity.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "safety-engineer",
      "parameter_id": "SAF-T02",
      "group": "task_specific",
      "check": "Assess per-version licence and redistribution risks independently for model code and weights, including commercial use, modification, hosting and execution across volunteer nodes; ambiguous rights remain unapproved.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "safety-engineer",
      "parameter_id": "SAF-T03",
      "group": "task_specific",
      "check": "Define trust boundaries for model files, manifests, hashes and verification without claiming an unsigned hash proves publisher identity or an unverified artifact is authentic.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "safety-engineer",
      "parameter_id": "SAF-T04",
      "group": "task_specific",
      "check": "Assess distributed-inference privacy exposure for prompts, inputs, activations, intermediate tensors and outputs visible to compute nodes; transport encryption does not establish confidentiality at the processing node.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "safety-engineer",
      "parameter_id": "SAF-T05",
      "group": "task_specific",
      "check": "Classify each security, integrity, privacy and licence control as observed, source-required, proposed or unverified, and record residual risks without claiming operational effectiveness.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-structure-engineer",
      "parameter_id": "PS-01",
      "group": "fixed",
      "check": "Verify every path exists at the intended location and serves a defined purpose.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-structure-engineer",
      "parameter_id": "PS-02",
      "group": "fixed",
      "check": "Use lowercase-kebab-case for new paths unless a user-fixed name requires exact casing.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-structure-engineer",
      "parameter_id": "PS-03",
      "group": "fixed",
      "check": "Detect duplicate, ambiguous, shadow or misleading paths.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-structure-engineer",
      "parameter_id": "PS-04",
      "group": "fixed",
      "check": "Keep structure consistent with repository conventions and the Production/Development boundary.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-structure-engineer",
      "parameter_id": "PS-05",
      "group": "fixed",
      "check": "Verify links, imports, config paths and documentation references.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-structure-engineer",
      "parameter_id": "PS-06",
      "group": "fixed",
      "check": "Assess reference and migration risk before any authorized move or rename.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-structure-engineer",
      "parameter_id": "PS-07",
      "group": "fixed",
      "check": "Preserve existing files and verify final repository integrity.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-structure-engineer",
      "parameter_id": "PS-T01",
      "group": "task_specific",
      "check": "Validate that the four expected deliverables map to the exact existing canonical Project Mapping partition paths after inspecting the pinned Tree; identify reuse and duplication; do not claim or write shared base-documents as a Team.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "design-engineer",
      "parameter_id": "DE-01",
      "group": "fixed",
      "check": "Maintain coherent visual identity.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "Domain schema, provenance/licence policy and eligibility matrix only; no visual product design deliverable."
    },
    {
      "role_id": "design-engineer",
      "parameter_id": "DE-02",
      "group": "fixed",
      "check": "Ensure shared components and patterns are consistent.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "Domain schema, provenance/licence policy and eligibility matrix only; no visual product design deliverable."
    },
    {
      "role_id": "design-engineer",
      "parameter_id": "DE-03",
      "group": "fixed",
      "check": "Define consistent colors, tokens, contrast and semantic states.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "Domain schema, provenance/licence policy and eligibility matrix only; no visual product design deliverable."
    },
    {
      "role_id": "design-engineer",
      "parameter_id": "DE-04",
      "group": "fixed",
      "check": "Specify readable typography and hierarchy.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "Domain schema, provenance/licence policy and eligibility matrix only; no visual product design deliverable."
    },
    {
      "role_id": "design-engineer",
      "parameter_id": "DE-05",
      "group": "fixed",
      "check": "Check layout, spacing, alignment, density and content priority.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "Domain schema, provenance/licence policy and eligibility matrix only; no visual product design deliverable."
    },
    {
      "role_id": "design-engineer",
      "parameter_id": "DE-06",
      "group": "fixed",
      "check": "Specify relevant loading, empty, success, warning, error, disabled, selected and focus states.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "Domain schema, provenance/licence policy and eligibility matrix only; no visual product design deliverable."
    },
    {
      "role_id": "design-engineer",
      "parameter_id": "DE-07",
      "group": "fixed",
      "check": "Consider Windows desktop sizes, resizing and scaling.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "Domain schema, provenance/licence policy and eligibility matrix only; no visual product design deliverable."
    },
    {
      "role_id": "design-engineer",
      "parameter_id": "DE-08",
      "group": "fixed",
      "check": "Provide measurable, implementation-ready specifications.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "Domain schema, provenance/licence policy and eligibility matrix only; no visual product design deliverable."
    },
    {
      "role_id": "ux-interaction-engineer",
      "parameter_id": "UX-01",
      "group": "fixed",
      "check": "Map the user goal and complete interaction flow.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "No UI or user-interaction deliverable in this Task; related model discovery/UI flows belong to other Catalog Tasks."
    },
    {
      "role_id": "ux-interaction-engineer",
      "parameter_id": "UX-02",
      "group": "fixed",
      "check": "Ensure controls, terms, decisions and feedback are understandable.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "No UI or user-interaction deliverable in this Task; related model discovery/UI flows belong to other Catalog Tasks."
    },
    {
      "role_id": "ux-interaction-engineer",
      "parameter_id": "UX-03",
      "group": "fixed",
      "check": "Remove unnecessary steps and cognitive load without weakening safety.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "No UI or user-interaction deliverable in this Task; related model discovery/UI flows belong to other Catalog Tasks."
    },
    {
      "role_id": "ux-interaction-engineer",
      "parameter_id": "UX-04",
      "group": "fixed",
      "check": "Prevent avoidable user errors through clear constraints and feedback.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "No UI or user-interaction deliverable in this Task; related model discovery/UI flows belong to other Catalog Tasks."
    },
    {
      "role_id": "ux-interaction-engineer",
      "parameter_id": "UX-05",
      "group": "fixed",
      "check": "Address loading, empty, progress, success, error, cancellation and timeout states.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "No UI or user-interaction deliverable in this Task; related model discovery/UI flows belong to other Catalog Tasks."
    },
    {
      "role_id": "ux-interaction-engineer",
      "parameter_id": "UX-06",
      "group": "fixed",
      "check": "Provide suitable retry, resume, undo and recovery paths.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "No UI or user-interaction deliverable in this Task; related model discovery/UI flows belong to other Catalog Tasks."
    },
    {
      "role_id": "ux-interaction-engineer",
      "parameter_id": "UX-07",
      "group": "fixed",
      "check": "Consider keyboard use, focus, readability and accessibility.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "No UI or user-interaction deliverable in this Task; related model discovery/UI flows belong to other Catalog Tasks."
    },
    {
      "role_id": "ux-interaction-engineer",
      "parameter_id": "UX-08",
      "group": "fixed",
      "check": "Preserve terminology, navigation and predictable state transitions.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "not_applicable",
      "evidence": [],
      "rationale": "No UI or user-interaction deliverable in this Task; related model discovery/UI flows belong to other Catalog Tasks."
    },
    {
      "role_id": "feasibility-engineer",
      "parameter_id": "FE-01",
      "group": "fixed",
      "check": "Assess technical feasibility and platform/architecture constraints.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "feasibility-engineer",
      "parameter_id": "FE-02",
      "group": "fixed",
      "check": "Assess effort, duration and sequencing realistically.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "feasibility-engineer",
      "parameter_id": "FE-03",
      "group": "fixed",
      "check": "Identify economic, hardware, service, skill and maintenance resources.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "feasibility-engineer",
      "parameter_id": "FE-04",
      "group": "fixed",
      "check": "Identify third-party, approval, licensing, infrastructure and availability dependencies.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "feasibility-engineer",
      "parameter_id": "FE-05",
      "group": "fixed",
      "check": "List assumptions and evidence required to validate them.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "feasibility-engineer",
      "parameter_id": "FE-06",
      "group": "fixed",
      "check": "State estimate confidence, uncertainty and missing information.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "feasibility-engineer",
      "parameter_id": "FE-07",
      "group": "fixed",
      "check": "Compare realistic alternatives and fallbacks.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "feasibility-engineer",
      "parameter_id": "FE-T01",
      "group": "task_specific",
      "check": "Define a versioned model metadata schema covering all source-required catalogue fields, including exact model revision, architecture, size, supported tasks, context, quantization, runtime and hardware/storage needs.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "feasibility-engineer",
      "parameter_id": "FE-T02",
      "group": "task_specific",
      "check": "Define provenance and artifact-integrity requirements separately from authenticity claims and licence review, including official source, immutable revision, artifact inventory, cryptographic digest and verification evidence without inventing a model or hash.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "feasibility-engineer",
      "parameter_id": "FE-T03",
      "group": "task_specific",
      "check": "Define a per-model-version licence assessment and deployment-eligibility matrix for code and weights, including use, modification, redistribution, hosting and compute-node distribution; unknown or restrictive rights remain unapproved.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "feasibility-engineer",
      "parameter_id": "FE-T04",
      "group": "task_specific",
      "check": "Separate local and distributed deployment eligibility using runtime, quantization, partitionability, hardware and network factors; label the source 20-percent resource margin as a heuristic, not measured capacity.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "feasibility-engineer",
      "parameter_id": "FE-T05",
      "group": "task_specific",
      "check": "Preserve child Tasks WP-MODEL-002 through WP-MODEL-006 and existing implementation-input allocations; do not create Tasks, change dependencies, select technologies or implement product features.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "idea-alignment-engineer",
      "parameter_id": "IA-01",
      "group": "fixed",
      "check": "Check alignment with the approved product purpose.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "idea-alignment-engineer",
      "parameter_id": "IA-02",
      "group": "fixed",
      "check": "Preserve the intended value proposition.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "idea-alignment-engineer",
      "parameter_id": "IA-03",
      "group": "fixed",
      "check": "Check fit with target users and documented needs.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "idea-alignment-engineer",
      "parameter_id": "IA-04",
      "group": "fixed",
      "check": "Respect approved scope, exclusions and decisions.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "idea-alignment-engineer",
      "parameter_id": "IA-05",
      "group": "fixed",
      "check": "Detect feature creep, assumption-driven changes and goal substitution.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "idea-alignment-engineer",
      "parameter_id": "IA-06",
      "group": "fixed",
      "check": "Explain long-term impact and fidelity to user intent.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "idea-alignment-engineer",
      "parameter_id": "IA-T01",
      "group": "task_specific",
      "check": "Preserve source-defined model requirements and distinguish observed evidence, owner-approved decisions, source requirements, proposals, assumptions and unknowns; do not invent model choices, runtime behavior, resource limits or licence approval.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-mapping-engineer",
      "parameter_id": "PM-01",
      "group": "fixed",
      "check": "Identify all relevant current and planned components.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-mapping-engineer",
      "parameter_id": "PM-02",
      "group": "fixed",
      "check": "Inspect and state actual current status from real files, code or behavior.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-mapping-engineer",
      "parameter_id": "PM-03",
      "group": "fixed",
      "check": "Trace inputs, outputs, owners and consumers.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-mapping-engineer",
      "parameter_id": "PM-04",
      "group": "fixed",
      "check": "Map component links, contracts, data flows and control flows.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-mapping-engineer",
      "parameter_id": "PM-05",
      "group": "fixed",
      "check": "Reference actual repository paths, source sections and evidence.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-mapping-engineer",
      "parameter_id": "PM-06",
      "group": "fixed",
      "check": "Detect gaps, duplicates, orphans, ambiguity and unknowns.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-mapping-engineer",
      "parameter_id": "PM-07",
      "group": "fixed",
      "check": "Preserve requirement-to-task-to-component-to-evidence traceability and separate current from target state.",
      "expected_result": "A check is satisfied only when exact evidence demonstrates it; otherwise it remains pending or issue_found.",
      "evidence_required": "Pinned source section and exact repository path; use command/CI/runtime output only if actually executed.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-mapping-engineer",
      "parameter_id": "PM-T01",
      "group": "task_specific",
      "check": "At the final Mapping Gate, inspect every canonical role Work Log for WP-MODEL-001, including not_applicable roles, and reconcile claims to the pinned source, paths and evidence.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-mapping-engineer",
      "parameter_id": "PM-T02",
      "group": "task_specific",
      "check": "Map the four Task Catalog deliverables into existing domain-model/data, decisions/risks, interfaces/contracts and security/privacy Project Mapping partitions without directly editing those Coordinator-owned files as a Team.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-mapping-engineer",
      "parameter_id": "PM-T03",
      "group": "task_specific",
      "check": "Record the absence of registered Model/Runtime/Node/Network Contract IDs and do not treat MAP documentation references as owned or consumed Contract IDs.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    },
    {
      "role_id": "project-mapping-engineer",
      "parameter_id": "PM-T04",
      "group": "task_specific",
      "check": "Preserve child Tasks WP-MODEL-002 through WP-MODEL-006 and existing implementation-input links; identify impacts only with Graph and Contract evidence.",
      "expected_result": "The Task-specific condition is satisfied only when its required evidence is reviewed and accepted; otherwise retain pending or issue_found.",
      "evidence_required": "Exact pinned repository paths, source sections, role hand-off and verification evidence as applicable.",
      "status": "pending",
      "evidence": [],
      "rationale": null
    }
  ],
  "last_updated_at": "2026-12-01T18:20:24.832Z"
}
```
<!-- WHITEP_TASK_STATUS_RECORD_END -->


## 15. Completion and preservation rules

- The canonical record and Markdown tables must agree; the graph guard rejects mismatched graph/task status, missing incoming-edge reviews, missing role records, invalid activation counts, incomplete acceptance, missing outputs/evidence, inconsistent attempt summaries and invalid deferral metadata.
- Completed tasks need actual existing output files, passing acceptance criteria, reviewable evidence, a succeeded attempt, and at least one recorded passing verification.
- A completed role must have exactly one normal activation and an existing work log; a not_applicable role must have zero activations and an explicit reason. Do not describe sequential same-assistant passes as independent agents.
- For code outputs, evidence must include test source under tests/ or test/. Known TODO, NotImplemented, mock, placeholder and simulated-response markers are rejected from code files claimed as actual outputs.
- Keep task-status history append-only. Correct earlier information by adding a dated clarification or a new attempt; never silently erase it.


## 16. Immutable planning baseline

At task creation, capture the live `main` commit SHA, source document version/revision, source blob SHA, graph blob SHA, catalog blob SHA and UTC timestamp. Never use a remembered revision. Do not change the initial baseline when a later requirement or contract changes; append a new change record instead. Use `not_versioned` only when the source has no declared version.

## 17. Derived topological order, execution wave and team execution

The Senior Engineer derives the stable topological position and wave ID from the complete graph. The graph guard derives the same result independently and rejects mismatches. Use graph array order as the tie-breaker. All graph edges are included conservatively in the baseline wave calculation.

| Topological position | Wave ID | Wave number | Scheduling mode | Parallel execution authorized? | Collision/resource assessment and evidence |
|---:|---|---:|---|---|---|
| 4 | WAVE-003 | 3 | controlled_parallel | true | Owner-authorized controlled parallel execution under live Team Registry Schema 1.4. WP-MODEL-001 (Team 02, order 4, Batch BATCH-20261201-002, immutable Base ce661d5f3a89cb40870348d7f009624994b311e3), WP-IDENTITY-001 (Team 03, order 5, Batch BATCH-20261201-001, immutable Base bc872004d93049c00417e5c26b9de74b3b84a25a) and WP-SECURITY-001 (Team 04, order 6, Batch BATCH-20261201-003, immutable Base 671be1b2722c991858196abf54eece0905b1f121) all derive WAVE-003; exactly three Tasks are active (within global cap four). Each Task retains its own Batch/Base/Snapshot/Workspace. Six claimed specialist Work Logs per Task are disjoint by Task directory; Workspaces are unique; no active Task claims owned/consumed Contract IDs or exclusive resources. Coordinator integration remains globally serialized to one open PR. Evidence: Graph, the three Task Status records, Readiness History, Registry, Protocol and pinned main 671be1b2722c991858196abf54eece0905b1f121. |

A Wave indicates prerequisite readiness, not concurrency permission. Sequential_default remains the default. Controlled parallel execution may include up to four active Tasks globally, with no per-Team active-Task cap; multiple active Tasks may belong to the same registered Team or to different Teams. This is explicitly represented in team-registry.json by max_active_tasks_per_team=null. All concurrently active Tasks must share one graph-derived Wave. Tasks belonging to the same Batch must share one exact immutable base_main_sha; separate Batch IDs may use different Base SHAs. Each Task's snapshot_commit_sha, base_main_sha and source_baseline.main_commit_sha remain identical, and snapshots are never silently rebased. Every active Batch has one unique execution_batch_id and exactly one matching append-only NEW_BATCH Manifest listing its Task/Team members and Base SHA. Every concurrently active Task must explicitly use controlled_parallel with parallelism_authorized=true and evidence. Keep claimed_paths disjoint, shared/serialized paths protected, contract owners unique, exclusive resources non-overlapping, workspaces unique per Task and cross-team contract providers as direct validated prerequisites. Only the Senior Engineer creates Coordinator Bootstrap/Validation PRs and integrates them serially onto main, with at most one open Coordinator PR globally. Team Candidate commits remain unreferenced and use the exact Task Base as sole parent; stale Candidates are replayed and revalidated against current main before PR. A Task is not done until its Candidate is integrated, its main integration commit SHA and integrated state are recorded, and all required CI/evidence gates pass. Never add scheduling/team metadata to dependency-graph.json.

## 18. Versioned requirement changes and affected-task reconciliation

Append every approved source/contract change to `requirement_change_register`. Each entry has a unique change ID, before/after source versions, exact changed requirement/section IDs, summary, reason, evidence, affected task IDs, author, timestamp and state.

For every affected task, append exactly one `affected_task_reconciliation` entry for that change. Preserve its baseline status and prior acceptance evidence; record impact classification, decision, impact-review state, implementation-revalidation state and any justified status transition. Impact mapping marked reviewed does not mean implementation revalidation passed.

A task status must never change merely because the task was listed as affected. A transition requires explicit from/to status, reason, evidence, Senior Engineer reviewer and timestamp. Do not create future task workspaces only to hold impact markers. Record whether an affected task-status.md exists and carry the reference into that task when it is selected.

All impact totals and status counts are derived from the arrays in this task-status record. Do not manually maintain a second summary counter or duplicate global change map.

The machine-readable field contracts are:

- `requirement_change_register[]`: `change_id`, `recorded_at`, `source_version_before`, `source_version_after`, `changed_requirement_ids[]`, `change_summary`, `reason`, `evidence[]`, `affected_task_ids[]`, `recorded_by`, `status`.
- `affected_task_reconciliation[]`: `change_id`, `task_id`, `baseline_status`, `current_status`, `impact_classification`, `decision`, `review_status`, `revalidation_status`, `status_changed`, `status_transition`, `task_status_path_exists`, `update_task_ids[]`, `evidence[]`, `reviewed_by`, `reviewed_at`.

Schema 1.0, 1.1 and 1.2 records remain immutable historical snapshots. New task-status documents use schema 1.4; never backfill historical facts that were not captured at the time.


## 19. Complete task contract — project-equivalent fields outside the graph

Every newly selected task must have a complete `task_definition` in the canonical JSON record. Detailed task fields belong in this task's `task-status.md`, populated by the Senior Engineer from the authoritative task catalog/source; they must never be copied into dependency-graph.json.

| Project task-node field | White-P task-status location |
|---|---|
| `id` / `title` / `section` | `task_id`, `task_definition.title` and `task_definition.section` |
| `source_task_id` / `source_change_operation` / `affected_task_ids` | Matching fields in `task_definition` |
| `description` / `implementation_focus` / `start_condition` | Matching fields in `task_definition` |
| `inputs` / `outputs` | Structured `task_definition.inputs[]` and `task_definition.outputs[]` |
| `acceptance` / `acceptance_criteria` | `task_definition.acceptance_summary` and detailed `acceptance_criteria[]` |
| `status` / `status_fa` | `graph_status` plus `task_definition.status_label_fa` |
| `expected_output_paths` / `actual_output_paths` | Separate arrays; expected paths never prove that files exist |
| `evidence` / `notes` | Canonical `evidence[]` and `task_definition.notes[]` |
| `execution_summary` / `execution_history` | Derived summary plus append-only attempt ledger |

Inputs identify their source/reference, provider task (when applicable), exact required artifact, availability state and evidence. Outputs identify type, expected path, linked acceptance IDs, creation/verification state, actual paths and evidence. Every actual path must exist at the captured commit; an expected path is never evidence.

## 20. Machine-readable parameter audit

The canonical `parameter_reviews[]` array contains one record for every fixed parameter in all ten roles (81 records), using the exact check text from agents/senior-engineer.md. It also contains each task-specific parameter defined for a selected role. Every record has role, parameter ID, group, exact check/action, expected result, evidence required, review status, evidence and rationale.

The Markdown role tables and `parameter_reviews[]` are two representations of the same register and must agree. Every fixed ID appears exactly once. A passed parameter requires evidence; not_applicable requires a task-specific reason; pending or needs_consultation must never be presented as passed. A not-applicable role has zero activations and all its fixed checks visibly marked not_applicable. The graph guard validates this register against the canonical Senior Engineer prompt and the human-readable table.

## 21. Reproducible attempt and verification record

Every attempt, including implementation, local verification, CI, device testing, failure, partial work, skip, pending workflow, blocked work, correction or reopening, is append-only. Each schema 1.2 attempt records:
- unique attempt ID, start/end timestamps, result, summary, exact changed files;
- commit SHA or explicit null plus reason, related commit SHAs;
- each test/check name, exact command, result (`passed`, `failed`, `not_run`, `skipped`, `pending`), environment, run ID, HTTPS URL, summary/note and failure/skip details;
- failure, blocker, reopening, contract changes and next action;
- redacted device/host information, model revision/hash and pre/post-upgrade snapshot where relevant.

The execution summary is derived from attempt history: attempt counts, last attempt ID/result, changed files, related commits, passed/failed test commands, blocker and reopening reason. Do not manually change counters. A task cannot be done while its latest attempt is not succeeded, an applicable required check remains pending/skipped without an accepted scope reason, an output is missing, evidence is absent or material contract revalidation is unresolved.


### Schema 1.4 fixed-register preservation note

The live Graph Guard requires each role fixed_parameter_ids array to match the complete canonical fixed register, including not_applicable roles. For those roles, every Group 1 review is not_applicable with a Task-specific rationale and activation count remains 0.
