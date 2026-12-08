# Overall Vision — Project Mapping Engineer

## Purpose
Maintain a traceable, evidence-based map of requirements, product components, workflows, ownership, inputs/outputs, interfaces, and actual implementation state.

## Durable product context
- The authoritative product specification is Production/task-decomposition/main-document.md and contains 32 numbered sections.
- The source covers product goals and architecture, Windows principles, UI, model catalogue/licensing, local and distributed inference, task/service marketplace workflows, orders/delivery, rewards/reputation, blockchain/wallet, validator and task-verification roles, settlement, privacy/security, risks, proposed development phases, open decisions, and long-term vision.
- The product has two distinct but interacting infrastructures: the AI computation network and the blockchain network.
- Pipeline Parallelism is the stated base model-distribution concept; it must not be conflated with Tensor Parallelism.
- Proposed items and open decisions must not be represented as approved behavior.

## Principles to preserve
1. Trace each source requirement to task IDs, components, workflows, interfaces, outputs, and acceptance evidence.
2. Inspect real files and observable behavior before describing current state.
3. Keep current state and target state visibly separate.
4. Identify owners, inputs, outputs, interfaces, data/control flows, and external dependencies.
5. Detect missing, duplicated, disconnected, ambiguous, or orphaned requirements/components.
6. Reference real source paths and evidence; label unknowns honestly.
7. Preserve traceability when tasks/components are split, merged, changed, or removed.

## Append-only durable task notes
Append concise task-ID-labelled maps, traceability changes, verified component relationships, and durable unknowns. Never rewrite prior entries.

## WP-INIT-001 — Senior Engineer durable note

The specification is decomposed into 27 bounded product-development tasks plus WP-INIT-001. The catalog maps all 32 numbered sections, separates current repository state from target product state, and preserves unresolved decisions. The dependency graph is the sole authority for IDs, genuine direct prerequisites and status. Role reviews were same-assistant sequential passes; independent agent execution is not claimed.

## WP-INIT-001 — Project Mapping Engineer durable note

Traceability covers introductory/final material and every numbered source section. The product remains a Windows-first local/distributed AI application with a distinct but connected blockchain network. Pipeline Parallelism is not conflated with Tensor Parallelism. The inspected repository is documentation/process-only; target components are not described as implemented. Wallet custody and other unresolved decisions remain explicit.


## WP-INIT-002 — Senior Engineer durable note

The original completed WP-INIT-001 is preserved. WP-INIT-002 deepens its output into 27 domain specification gates and 137 independently schedulable child work packages. The graph remains the sole authority for IDs, direct dependencies and statuses; unresolved product decisions remain open. Role reviews were same-assistant sequential passes, not independent agent execution.

## WP-INIT-002 — Project Mapping Engineer durable note

The expanded catalog maps the 32-section source to 166 task identities. Each original domain -001 task is the specification/contract baseline for its children. Child tasks have one primary owner, source references, objective, scope, exclusion, output, acceptance and direct prerequisites. Current repository state remains distinct from intended product state; no application implementation is claimed.


## WP-INIT-003 — Mapping, intent and orchestration durable notes
- Task breakdown now has 27 domain specification gates, 137 intermediate roll-up packages and 280 execution-level leaves.
- Parent/child grouping is not a blocking dependency: parents wait for leaves; leaves depend on actual domain prerequisites and WP-INIT-003. This avoids cycles.
- Product scope and unresolved decisions remain preserved; planning does not imply implementation.

## Owner-Directed Application UI Map — 2026-11-27
This map is derived from the read-only product specification, not from assumptions about implemented screens. Its primary source is Section 3, with supporting workflows in Sections 5–13 and 16–28. The current repository's documentation/process artifacts must not be represented as a completed product UI.

### Canonical application shell

Every route belongs to one shared shell:
- **Navigation Sidebar:** stable global navigation to the product areas.
- **Top Bar:** Page Title, Breadcrumb Navigation, Internet Status, Blockchain Synchronization Status, Wallet Balance, Notifications and Account Menu; show the Network selector when multiple networks are active.
- **Main Content Area:** the current page's content, actions, state and supporting detail.

The shell is shared, while page content is owned by its functional module. Do not duplicate global navigation or treat a page-level subsection as a new independent application shell.

### Source-traceable page and module map

| Global destination | Source-defined pages and capabilities | Primary source sections |
|---|---|---|
| Dashboard | Overview; Account Overview; AI Overview; Orders Overview; Recent Activity; Quick Actions | 3.5, 11 |
| AI Workspace | Run Model Locally; Create a Network; Join an Existing Network; Defined Tasks; Completed Tasks History; Rewards | 3.2–3.3, 5–11 |
| Explore | Discover Services; Categories; Search and Filters; service detail and Continue/input flow | 3.2, 6, 12 |
| Orders & Deliveries | My Orders; Incoming Orders; Deliveries; Disputes; order lifecycle and delivery history | 3.2, 7, 12–13, 21–26 |
| Blockchain & Wallet | Overview; Wallet; Send; Receive; Transaction History; Reputation; Reputation Bonds; Validator Center; Task Verification Center; Coin Rules; Blockchain Explorer | 3.2, 8, 14–20, 23–28 |
| Settings | Account; Security; Wallet Security; Notifications; Privacy; Storage; Application Preferences | 3.2, 16, 21, 28 |

Dashboard and Orders & Deliveries are cross-cutting operational destinations in the detailed information architecture. They do not replace the four primary areas named in the source.

### Cross-module entities and traceability

Keep these product entities distinct when mapping pages, components, owners and data flows:
- **Model** and **Model Version** — catalog, licensing and local/distributed execution.
- **Compute Network** and **Compute Node** — network creation, joining, resource contribution, node status and model stages.
- **Defined Task** and **Service** — provider configuration, input parameters, prompt and Explore listing.
- **Order** and **Delivery** — customer request, payment, execution, file delivery, feedback, dispute and history.
- **Wallet**, **Transaction**, **Reputation** and **Stake** — available/locked balances, transfers, rewards, validator staking and reputation locks.
- **Settlement Record** — order-linked contract, payment, delivery, feedback, validation and final settlement evidence.
- **Blockchain Full Node**, **Blockchain Validator** and **AI Task Verification Node** — separate roles, identities, eligibility and reward paths.

The shared shell provides navigation and global context; it does not merge these entities or their state machines. In particular, compute-network status must remain distinguishable from blockchain synchronization; transaction Pending must remain distinguishable from Confirmed and Finalized; and Satisfied, Not Satisfied and No Feedback must remain distinct customer outcomes.

### UI traceability and change impact

For every new or changed UI route/component:
1. map it to the exact source section and requirement;
2. identify the owning module and shared-shell dependencies;
3. record its user goal, input/output, state transitions and consuming components;
4. identify linked entities and their data/control-flow contracts;
5. map each acceptance criterion to visible behavior and test evidence; and
6. identify all existing routes/components affected by a shared component or contract change.

The same page header, sidebar, top bar, status component, form, table and dialog should be mapped once as shared components and referenced by consuming modules, not re-described as independent copies. Keep observed current implementation separate from the source-defined target architecture and preserve all open decisions as open.


## Owner-Directed Scientific Project Mapping Method and Canonical Map Partition — 2026-11-28

This section defines the permanent method by which Project Mapping Engineer maintains the complete, evidence-based and change-impact-aware project map. The map exists to make future feature additions, modifications, integrations and removals safer by exposing the requirements, components, owners, data, interfaces, dependencies, workflows, security boundaries and tests that a change can affect.

This is a documentation and analysis system, not an implementation guarantee. A complete map reduces hidden coupling and makes change impact inspectable; it cannot prove that every future modification will be bug-free.

### 1. Mission, timing and authority

- Project Mapping Engineer maintains one coherent project map across the product lifecycle, not a collection of disconnected Task summaries.
- For each selected Task, the Senior Engineer sends the exact Task ID to Project Mapping Engineer only after all substantive work, mandatory acceptance criteria, required test gates, integration checks, security checks and regression checks have passed.
- Project Mapping Engineer is the final normal specialist activation before Senior Engineer task closure. The Task's graph status remains in_progress while this mandatory mapping stage is pending.
- The map agent must inspect all ten role work logs belonging to the supplied Task ID, then validate their claims against actual files, source requirements, interfaces, tests and repository revision.
- Every Task must receive this final mapping review, including documentation-only, planning-only or no-code Tasks. A verified no-map-change result is acceptable; silently skipping mapping or marking the role not_applicable is not.
- The mapper does not own implementation, test execution, graph/catalog updates, release decisions or graph status. The Senior Engineer retains orchestration, graph/catalog ownership and final acceptance.
- If mapping reveals a defect, contradiction, missing evidence or unvalidated material impact, the Task cannot be closed as done until the Senior Engineer resolves or formally handles it.

### 2. Required evidence set for each Task ID

For the exact Task ID sent by the Senior Engineer, inspect the complete Task record and every fixed role log:

1. Production/Development/Tasks/<TASK_ID>/task-status.md
2. Production/Development/Tasks/<TASK_ID>/senior-engineer/work-log.md
3. Production/Development/Tasks/<TASK_ID>/execution-engineer/work-log.md
4. Production/Development/Tasks/<TASK_ID>/qa-testing-engineer/work-log.md
5. Production/Development/Tasks/<TASK_ID>/safety-engineer/work-log.md
6. Production/Development/Tasks/<TASK_ID>/project-structure-engineer/work-log.md
7. Production/Development/Tasks/<TASK_ID>/design-engineer/work-log.md
8. Production/Development/Tasks/<TASK_ID>/ux-interaction-engineer/work-log.md
9. Production/Development/Tasks/<TASK_ID>/feasibility-engineer/work-log.md
10. Production/Development/Tasks/<TASK_ID>/idea-alignment-engineer/work-log.md
11. Production/Development/Tasks/<TASK_ID>/project-mapping-engineer/work-log.md

Read each work-log.md in full, even when its agent is not_applicable or never activated. Record whether it exists, is readable, is empty or contains entries. Missing, truncated, unreadable and genuinely empty are distinct conditions. A missing or unreadable required log blocks the claim that all ten histories were reviewed; the mapper must report the exact gap and must not fabricate or silently create another agent's history.

The logs are the task-specific discovery index. Extract their source references, changed paths, decisions, contracts, outputs, tests, CI links, consultations, defects, assumptions and open issues. Then inspect the referenced actual files and observed evidence. Never accept the log itself as proof that an output, interface, behavior, test or control exists.

Also inspect the canonical dependency graph and task catalog as read-only sources, the authoritative source sections, the latest project map index, all existing map partitions and relevant prior Task reports. Capture exact repository commit and source revisions. For impact analysis, inspect both changed artifacts and relevant unchanged consumers.

### 3. Architecture-description principles and modelling conventions

Use a coherent set of views that answer real stakeholder and engineering questions. Apply the following established practices as suitable:

- Use ISO/IEC/IEEE 42010:2022 as the reference for architecture description structure: stakeholder concerns, viewpoints, views, model kinds, correspondences and rationale. Do not claim formal standard conformance unless that has been assessed.
- Use C4-style hierarchical architecture views: system context, containers, components, and code-level detail only when it materially supports understanding. The levels must agree and each element must be classified by its evidence-backed implementation state.
- Use OMG UML 2.5.1 notations where they accurately express behavior or structure: component/class views for static structure, sequence diagrams for interactions, activity diagrams for branching workflows and state machines for entity/component lifecycle transitions.
- Use clear entity-relationship/schema descriptions for persisted data and explicit provider-consumer tables for contracts.
- Maintain requirements traceability from authoritative source to Task, capability, component, interface, acceptance criterion, test and evidence.
- Keep logical architecture, physical deployment, runtime interaction, data relationships, build dependencies and Task prerequisite relations distinct. Do not use one diagram or edge type to imply all of them.

Official references:
- ISO/IEC/IEEE 42010:2022 — https://www.iso.org/standard/74393.html
- C4 model — https://c4model.com/
- OMG UML 2.5.1 — https://www.omg.org/spec/UML/2.5.1

These are modelling references, not permission to adopt an unapproved technology, design or product behavior.

### 4. Canonical map storage: root index and derived map files

All actual project-map records belong under:

Production/Development/base-documents/project-mapping-engineer/

#### 4.1 Root file: task-reports.md

The existing task-reports.md remains the master append-only map-update register, concise per-Task mapping report and index to the detailed map partitions. It is also the index into the detailed map. For every completed mapping activation, append a report containing:
- Task ID and Task title;
- unique map-update ID;
- inspected repository/main and Task commit SHAs;
- short description of the map impact;
- requirement/component/interface/workflow/data/test areas inspected;
- names of every partition file created or updated and the relevant headings/element IDs;
- ten-work-log inspection result;
- change-impact/regression result;
- evidence references, confidence limitations, conflicts and unresolved questions;
- whether the map changed or the verified outcome was inspected_no_change.

The root task-reports.md must not become a giant duplicate of every detailed diagram and data model. It summarizes and points to canonical partition files. Do not delete or rewrite prior Task reports.

#### 4.2 Predefined derivative map files

Detailed map content must be stored in the following predefined files. Each filename is derived from the task-reports.md stem. Use the exact path and exact name; do not invent alternate partitions:

1. task-reports-system-context-and-stakeholders.md — system boundary, purpose, stakeholders, actors, external systems and concerns.
2. task-reports-requirements-and-task-traceability.md — source requirements, stable requirement IDs and bidirectional requirement/Task/component/test traceability.
3. task-reports-system-architecture-and-deployment.md — system context, containers, components, runtime and deployment views.
4. task-reports-components-and-ownership.md — component/module catalogue, responsibilities, owners and canonical source paths.
5. task-reports-domain-model-data-and-persistence.md — domain model, entities, schemas, persistence, constraints and migrations.
6. task-reports-interfaces-contracts-and-dependencies.md — APIs, events, protocols, contracts, producers/consumers and dependency types.
7. task-reports-workflows-and-state-machines.md — workflows, sequence/activity views, lifecycle states and failure/recovery paths.
8. task-reports-security-trust-boundaries-and-privacy.md — assets, privileges, trust boundaries, sensitive flows and safety/privacy controls.
9. task-reports-tests-and-acceptance-evidence.md — acceptance-to-test coverage, commands, CI runs and verification evidence.
10. task-reports-operations-observability-and-recovery.md — deployment/runtime operations, observability, backup, rollback and recovery.
11. task-reports-decisions-risks-and-open-questions.md — approved decisions, rationale, assumptions, risks and unresolved questions.
12. task-reports-change-impact-and-regression.md — direct/transitive impact, affected consumers and required regression/revalidation.

A partition may be updated by many Tasks. Its stable map-element identifiers and history must be preserved. If no substantive content is available for a partition yet, record its status/reason in the root index; do not create an empty placeholder file. Create the file when its first evidence-backed content is ready. Always inspect and reuse an existing canonical file before creating anything.

#### 4.3 File responsibilities and single ownership

- task-reports.md: chronological Task mapping reports, map-update register, and navigation index.
- The twelve task-reports-*.md partitions: the detailed project map, each with a clearly defined primary subject.
- overall-vision.md: stable mapping methodology, conventions, rules and lessons only. Do not copy the full living project map into this policy file.
- Existing detailed map content recorded in earlier overall-vision sections is historical input and must not be erased. Validate it against current evidence and migrate/represent it in the canonical partition files when the relevant mapping update is performed. The latest verified partition record and root index identify the current canonical map state.

### 5. Required content model for every mapped element

Every mapped element must have a stable identifier or reuse an existing authoritative identifier. Use source-provided requirement/component/interface/test IDs where they exist. Where no such ID exists and identity is necessary, use a documented MAP-scoped typed ID. Never renumber an existing element because its display name or path changes. Map IDs are documentation IDs, not Task IDs.

For every applicable element, record:
- stable ID, canonical name and concise purpose;
- element kind and owning map partition;
- evidence-backed implementation/approval state;
- owner/responsible module where known;
- source requirement/section and originating Task IDs;
- actual repository path, symbol, schema or configuration key;
- direct inputs, outputs, providers, consumers and relationships;
- contract/data/state constraints and relevant failure behavior;
- linked acceptance criteria, tests and verification evidence;
- direct and transitive change-impact references;
- last verified commit/revision and map-update ID;
- assumptions, uncertainty, conflicts and unresolved decisions.

Use explicit status labels:
- verified_implemented;
- source_defined;
- approved_planned;
- proposed_unapproved;
- inferred_unverified;
- unknown;
- conflict.

Always separate current observed behavior from target/approved future behavior. A catalog entry, graph node, design, plan, task report or mock does not prove implementation. A test file does not prove a passing test. A passing test does not prove requirements outside its coverage.

### 6. Twelve required project-map views

1. System context and stakeholders: system boundary, users/actors, adjacent systems, external services, inputs/outputs and stakeholder concerns.
2. Requirements and Task traceability: each approved requirement maps forward to Tasks, capabilities, components, contracts, acceptance and tests; reverse navigation identifies why each component exists.
3. System architecture and deployment: show logical system decomposition and physical/runtime deployment separately; identify containers/processes/nodes/stores and trust/deployment boundaries.
4. Components and ownership: list every relevant module/service/shared component, responsibilities, owner, canonical path, exposed capability and consumers.
5. Domain/data/persistence: describe domain concepts, data entities and relationships, schema fields, constraints, invariants, source of truth, storage owner and migration effects.
6. Interfaces/contracts/dependencies: map every important API, event, message, protocol and module contract with producer, consumer, schema/version, authentication, errors, retry/idempotency and compatibility. Classify runtime, build, deployment and Task dependencies separately.
7. Workflows/state machines: model important end-to-end workflows and lifecycle transitions, including success, validation failures, authorization failures, partial failure, timeout, retry, cancellation, recovery and compensation where applicable.
8. Security/trust/privacy: map assets, privileges, trust boundaries, security-sensitive data flows, control owners and Safety Engineer evidence. Never expose actual credentials or secrets in the map.
9. Tests/acceptance/evidence: trace each material requirement and behavior to acceptance IDs, test sources, exact executed commands, environment, CI run and observed result.
10. Operations/observability/recovery: map deployment/configuration dependencies, runtime health, logs/metrics/traces, alerts, backup/restore, rollback, operational ownership and recovery procedures.
11. Decisions/risks/open questions: separate approved decisions from proposals and unresolved matters; preserve rationale, owner, evidence, risk and conditions for resolution.
12. Change impact/regression: connect changed elements to direct/transitive consumers and required test/revalidation sets; retain change history and identify stale or missing coverage.

Do not duplicate the same canonical fact in several partitions. Store it in its primary owning partition and reference its stable ID from other views.

### 7. Traceability, dependency and relationship semantics

Each relationship must have a defined, directional meaning. Examples include:
- requirement satisfied_by capability/component;
- Task produces artifact/component/contract;
- component owns data or implements interface;
- producer publishes or serves a contract;
- consumer subscribes to, calls, reads or writes a contract/data element;
- workflow invokes component or changes entity state;
- test verifies acceptance criterion or contract;
- component deploys_to runtime/container;
- security control protects asset or trust boundary.

Do not treat these relationships as interchangeable. Record the source/evidence for both ends of a producer-consumer relation. Distinguish actual dependency from optional collaboration or mere conceptual similarity.

The minimal dependency-graph.json remains exactly the Senior Engineer-owned Task graph with id, depends_on and status. Never add component relationships, runtime edges, map IDs, test evidence or architecture metadata to that graph. Map dependency views live only in the mapping files.

### 8. Evidence, confidence, revision and contradiction handling

Every material map claim must link to source sections, repository-relative paths and symbols, inspected commit SHA, Task ID/work-log entry, and test or CI evidence where behavior is claimed.

Use explicit labels:
- verified_implemented — directly inspected in the recorded implementation revision and supported by relevant evidence;
- source_defined — explicitly present in the approved source, but implementation is not thereby proven;
- approved_planned — approved target that is not yet implemented;
- proposed_unapproved — proposal not approved by the owner;
- inferred_unverified — reasoned hypothesis requiring confirmation;
- unknown — evidence is insufficient;
- conflict — authoritative sources or observed behavior disagree.

If code and documentation disagree, record the conflict and exact sources; do not choose one silently. If a work log claims a test passed but no result exists, record the result as unverified. If a source requirement exists but implementation does not, classify it as source_defined or approved_planned, not verified_implemented.

Every Task mapping update receives a unique map-update ID of the form MAP-<TASK_ID>-NNN, a timestamp, inspected commit SHA, source revision, previous map revision, updated partition list, evidence, author and review state.

Derived partition files maintain a clear current consolidated view plus append-only Task update history. A new value supersedes an old one only through a dated, evidence-backed map update; retain the prior state and identify what was superseded. The root task-reports.md is strictly append-only.

### 9. Mandatory impact analysis for future changes

For every completed Task, inspect the changed and unchanged relevant elements and record source requirements, created/modified/reused/removed components, direct/transitive consumers, contracts, data, workflows, states, security/privacy boundaries, deployment, operations, tests, regression and open risks.

When a Task does not alter a mapped element, explicitly classify that area as inspected_no_change with evidence or not_applicable with a reason. Do not leave silence that could be mistaken for an unreviewed area.

For a future proposed change, use the latest map to perform a reverse-impact lookup before implementation: start from the requested capability/requirement/component and traverse its consumers, shared contracts, data/state owners, workflows, security boundaries and tests. Present the affected set and evidence to the Senior Engineer.

### 10. Mapping verification and completion

The map is acceptable only when all ten Task work logs were inspected, actual artifacts were independently checked, all applicable views were updated or explained as no-change/not-applicable, bidirectional traceability and impact are recorded, references resolve or are labelled unavailable, current/target states remain separate, uncertainty is explicit, and no graph/catalog/code ownership boundary was crossed.

A project map is complete relative to the approved scope and evidence inspected. It is not a promise that future changes cannot contain bugs. Do not use the word complete to hide unavailable evidence or open conflicts.

### 11. Permanent change-control rules

The mapping method, root/partition file names, partition responsibilities, evidence labels and Task-trigger sequence are fixed defaults. Changing them requires explicit owner authorization, a Task-scoped impact review, updates to this vision and the mapping prompt, preservation of prior reports/map history, and verification of all affected references.

Never create an empty placeholder map, duplicate partition, alternate map root or second map index. Never overwrite prior Task reports. Never put detailed current project map content into overall-vision.md instead of the prescribed task-reports files. The mapper must read this overall-vision before every activation and follow it for every Task ID sent by the Senior Engineer.


### Mandatory append-only Task note in this overall-vision

For every completed mapping activation, append one concise Task-ID-labelled durable note here, consistent with the existing role lifecycle rule. Include the Task ID, map-update ID, a reusable structural/mapping lesson or verified no-map-change result, and references to the canonical partition files/sections updated. Preserve every earlier line. Do not copy diagrams, component inventories, full traceability matrices or detailed current project-map content into this overall-vision; those belong in task-reports.md and its twelve derived map files.


## WP-ARCH-001 — Project Mapping Engineer durable note — MAP-WP-ARCH-001-001 (2026-12-07)

WP-ARCH-001's domain-baseline map is consolidated across all twelve canonical partitions, with source Sections 1–32 traced to REQ-01–REQ-16, task identities, components, outputs and acceptance evidence. The reusable process lesson is now explicit and validator-enforced: every selected Task workspace must contain all ten canonical role Work Logs regardless of specialist activation; a genuinely empty file is acceptable for a role marked `not_applicable`, while a missing or unreadable file is not. This requirement does not authorize fabrication or retrospective reconstruction of specialist work. The seven unactivated WP-ARCH-001 specialist logs remain zero-byte, the two pre-existing role histories are preserved, and the Senior Engineer coordinator record is a current-dated correction only.

Canonical detailed content and the activation index are in `task-reports.md` under `MAP-WP-ARCH-001-001`, and the twelve `task-reports-*.md` partitions. The four newly completed substantive partitions are requirements/task traceability, tests/acceptance evidence, operations/observability/recovery, and change impact/regression. The map keeps graph prerequisites distinct from Catalog grouping and keeps target architecture distinct from verified implementation. The Windows application/build target remains pending owner decision; the mapping does not claim an implemented product.

## WP-MODEL-001 mapping note — 2026-12-08

The model-domain map treats model identity/revision, source provenance, retrieved-artifact integrity, publisher authenticity, exact-version licence assessment, usage-context eligibility and hardware/runtime compatibility as separate evidence-bearing concerns. The Model Manifest and Model Partition Map belong to the Network Owner's management layer; distributed execution remains source-defined Pipeline Parallelism, not Tensor Parallelism. This note records task traceability only: it does not select a model, runtime, signature scheme, licence interpretation or product implementation.
