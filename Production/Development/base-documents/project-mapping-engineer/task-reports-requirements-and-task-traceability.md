# Requirements and Task Traceability — WP-ARCH-001

- **Mapping ID:** MAP-WP-ARCH-001-001 (final index entry is added after Senior Engineer hand-back).
- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts.
- **Evidence baseline:** main commit 8f0ae5ea4591d630a610a4aecc0fbd6a95b0f9bc; product source blob 5253d29bd2f70043719777d6335200b498c81ffb; Task Catalog and dependency graph read from the same main snapshot.
- **Scope:** source-to-requirement-to-task-to-map-output traceability. The product source remains read-only.
- **Status boundary:** this partition describes source-defined requirements and planned architecture. It does not claim that Windows UI, local inference, distributed compute, blockchain, wallet, marketplace, storage or settlement features have been implemented.

## 1. Traceability method

The authoritative product source is Production/task-decomposition/main-document.md, Sections 1–32. The Task Catalog supplies task identities, scope, ownership and intended outputs; dependency-graph.json supplies the only authoritative direct prerequisite edges and task statuses. The eight WP-ARCH-001 outputs supply the architecture-map evidence. These sources are cross-referenced, not copied or redefined.

A source requirement mapped to a task does not itself create a dependency edge. Parent/child package groupings are not executable prerequisites unless the graph explicitly records the edge. A proposed capability, source requirement or target component is not classified as implemented without a real product code path and executable evidence.

## 2. Source requirement to architecture output and task mapping

| Map ID | Authoritative source scope | Requirement / concern preserved | WP-ARCH-001 evidence | Existing task ownership / downstream work |
|---|---|---|---|---|
| REQ-01 | §1 | Product purpose; local and distributed AI; Pipeline Parallelism as the distributed model | OUT-001, OUT-002, OUT-006 | WP-ARCH-002–006; WP-NET-CREATE-001; WP-AI-LOCAL-001 |
| REQ-02 | §§2–3 | Windows-first desktop scope, English UI, application shell and user-facing areas | OUT-001, OUT-002, OUT-003 | WP-APP-001; WP-ARCH-020; WP-APP-020 and subsequent app tasks after approval |
| REQ-03 | §§4–5 | Model catalogue, provenance, exact version, licence, hardware assessment and local inference | OUT-003, OUT-004, OUT-005, OUT-006, OUT-007 | WP-MODEL-001 family; WP-AI-LOCAL-001; WP-SECURITY-004 |
| REQ-04 | §6 | Defined Task, up to 100 input parameters, unique Keywords up to 32 characters, four-choice inputs and prompt-variable handling | OUT-003, OUT-004, OUT-005, OUT-007 | WP-AI-TASK-001 family; WP-SECURITY-005 |
| REQ-05 | §§7–8 | Task/order history, reward categories and Reputation concepts | OUT-003, OUT-004, OUT-006, OUT-008 | WP-ORDER-001; WP-REWARD-001; WP-REPUTATION-001 |
| REQ-06 | §§9–11 | Network Owner, create/join flows, admission, node identity, resource contribution, stage coverage and recovery | OUT-002, OUT-003, OUT-005, OUT-006, OUT-007 | WP-NET-CREATE-001; WP-NET-JOIN-001; WP-NET-OPS-001; WP-IDENTITY-001 |
| REQ-07 | §§12–13 | Explore, accepted payment routes, order queue admission, execution, delivery and customer feedback | OUT-003, OUT-004, OUT-005, OUT-006, OUT-007 | WP-MARKET-001; WP-ORDER-001; WP-DELIVERY-001; WP-FEEDBACK-001 |
| REQ-08 | §§14–17 | Separate AI Compute Network, management plane and Blockchain Network; distinct full-node, validator and task-verifier roles | OUT-001, OUT-002, OUT-003, OUT-005, OUT-007 | WP-ARCH-002–006; WP-IDENTITY-001; WP-CHAIN-001; WP-VALIDATOR-001; WP-VERIFY-NODES-001 |
| REQ-09 | §§18–19 | Blockchain Validator lifecycle and two-stage task-verification committee workflow | OUT-003, OUT-005, OUT-006, OUT-007, OUT-008 | WP-VALIDATOR-001; WP-VERIFY-NODES-001; WP-IDENTITY-006 |
| REQ-10 | §§20–22 | Reputation inputs, feedback semantics and private delivery/download boundary | OUT-004, OUT-005, OUT-006, OUT-007 | WP-REPUTATION-001; WP-FEEDBACK-001; WP-DELIVERY-001; WP-SECURITY-007 |
| REQ-11 | §§23–26 | Project Settlement Record, versioned evidence, committee results, final settlement and no-double-payment invariant | OUT-004, OUT-005, OUT-006, OUT-007, OUT-008 | WP-SETTLEMENT-RECORD-001; WP-VERIFY-NODES-001; WP-SETTLEMENT-FINAL-001; WP-ORDER-001 |
| REQ-12 | §§27–28 | Blockchain rewards, wallet/key security, node safety, private data and trust boundaries | OUT-003, OUT-004, OUT-005, OUT-007, OUT-008 | WP-CHAIN-001; WP-WALLET-001; WP-IDENTITY-001; WP-SECURITY-001 |
| REQ-13 | §§29–31 | Latency, heterogeneous hardware, compute/control-plane failure, privacy and open decisions | OUT-002, OUT-006, OUT-007, OUT-008; OPS-01–OPS-08; IMPACT-01–IMPACT-06 | WP-ARCH-006; WP-NET-OPS-001; WP-SECURITY-001; WP-MAINNET-READINESS-001 |
| REQ-14 | §32 | Wider ecosystem and order-linked settlement integration | OUT-001–OUT-008; IMPACT-07 | WP-ARCH-001; WP-SETTLEMENT-RECORD-001; WP-SETTLEMENT-FINAL-001 |
| REQ-15 | Catalog WP-ARCH-001 entry | Domain architecture baseline must precede its five architecture work packages | OUT-001–OUT-008 and the twelve-partition index | WP-ARCH-002, WP-ARCH-003, WP-ARCH-004, WP-ARCH-005, WP-ARCH-006 |
| REQ-16 | Catalog WP-ARCH-002–006 and task breakdown | Architecture package children retain their documented ownership and graph-defined direct prerequisites | OUT-003, OUT-005, OUT-006, OUT-008 | WP-ARCH-007–020; see the parent/child matrix below. Graph edges remain the executable-order authority. |

## 3. Architecture work-package traceability

| Parent package | Catalogued child work packages | Concern connected to this baseline |
|---|---|---|
| WP-ARCH-002 — System context, actors and operating modes | WP-ARCH-007 actor catalogue; WP-ARCH-008 operating-mode capability matrix | REQ-01, REQ-02, REQ-08 |
| WP-ARCH-003 — Subsystem and responsibility decomposition | WP-ARCH-009 subsystem boundary catalogue; WP-ARCH-010 responsibility/shared-service matrix | REQ-03, REQ-06, REQ-08 |
| WP-ARCH-004 — End-to-end data and control-flow models | WP-ARCH-011 local inference/Defined Task; WP-ARCH-012 compute-network formation/recovery; WP-ARCH-013 marketplace/order/payment; WP-ARCH-014 delivery/feedback/settlement | REQ-03–REQ-07, REQ-09–REQ-11 |
| WP-ARCH-005 — Cross-domain interface and event contracts | WP-ARCH-015 request/response/error conventions; WP-ARCH-016 event envelope/compatibility; WP-ARCH-017 idempotency/correlation | REQ-04, REQ-07–REQ-12 |
| WP-ARCH-006 — Quality attributes, failure model and decision records | WP-ARCH-018 quality register; WP-ARCH-019 failure catalogue/ADR docket; WP-ARCH-020 Windows technology/product-build decision | REQ-02, REQ-03, REQ-06, REQ-09–REQ-13 |

The Catalog also identifies feature-domain baselines that directly depend on WP-ARCH-001 in the graph: WP-APP-001, WP-MODEL-001, WP-NET-CREATE-001, WP-IDENTITY-001, WP-CHAIN-001 and WP-SECURITY-001. The direct dependency list is read from the graph; this map does not add, remove or reinterpret edges.

## 4. Acceptance criteria to map evidence

| Acceptance | Canonical evidence | Verification boundary |
|---|---|---|
| ACC-001 — purpose, Windows-first scope and local/distributed modes | OUT-001 | Source mapping only; no application implementation claim |
| ACC-002 — AI Compute, management and blockchain boundaries | OUT-001 and OUT-002 | Logical responsibility separation; no selected physical topology |
| ACC-003 — components, actors, owners and consumers | OUT-003 | Logical owners only; no invented code owners |
| ACC-004 — domain/data/persistence boundaries | OUT-004 | Conceptual data map; no database or migration implementation |
| ACC-005 — interfaces, dependencies, state/failure contracts | OUT-005 and OUT-006 | Logical contracts; no unapproved wire/API protocol |
| ACC-006 — quality, security/privacy and failure cases | OUT-006 and OUT-007 | Source requirements and risks mapped; no security certification or deployed controls |
| ACC-007 — decisions and source-to-task traceability | OUT-008, this partition, the twelve-partition index and Senior Engineer hand-back | Pending until the completed index entry and independent Senior review are recorded |

The source-to-task links above are a traceability index, not a new task schedule. Each downstream task remains responsible for its own detailed design, implementation, tests and acceptance.

## 5. Current-state and decision safeguards

- The Windows build manifest is still pending_decision; owner approval is false; technology, product target and source roots are unset; build, test, publish and smoke-test commands are null.
- The repository quality workflow validates planning records, Python tools/tests and manifest/graph integrity. It is not a Windows product build or runtime test.
- All unspecified technology, runtime, hosting, identity, consensus, custody, economic, legal and retention choices remain open in OUT-008 and their assigned tasks.
- The read-only product source and graph dependency edges were not modified to manufacture traceability.
- A task grouping in the Catalog is not a graph prerequisite unless the graph explicitly contains that edge.

## 6. Limitations and hand-off

This file provides evidence-backed traceability across the 32-section source, the WP-ARCH-001 architecture outputs, the Catalog task identities and acceptance criteria. It does not prove that downstream work is implemented, that every source requirement has a finished executable test, or that any pending owner decision is approved.

**Related canonical partitions:** system context; system architecture/deployment; components/ownership; domain/data/persistence; interfaces/contracts/dependencies; workflows/state machines; security/trust/privacy; tests/acceptance evidence; operations/observability/recovery; decisions/risks/open questions; change impact/regression.

**Next authority:** the Senior Engineer retains graph/status ownership, acceptance and final closure authority.


## Final activation reconciliation — MAP-WP-ARCH-001-001 — 2026-12-07

The status statements above retain their original dated context. The consolidated Project Mapping activation now closes the earlier pending-partition references: all twelve canonical partitions are present with substantive, evidence-backed content; OUT-001 through OUT-008 remain verified; ACC-001 through ACC-007 are accepted in the final Task Status record. The root append-only index contains the MAP-WP-ARCH-001-001 record and the Senior Engineer coordinator hand-back is recorded in the Senior Engineer Work Log. The original Project Mapping activation was resumed and completed with `normal_activation_count = 1`; no additional specialist activation was created.

This acceptance is limited to the WP-ARCH-001 architecture-baseline and traceability scope. It does not approve any open product/technology decisions or claim a Windows application, executable, local model runtime, distributed network, blockchain service, wallet or production deployment exists. The Windows build manifest remains pending owner decision, and all downstream implementation/build/runtime tasks retain their own acceptance obligations.

## WP-APP-001 — Windows UI domain-baseline traceability — MAP-WP-APP-001-001 — 2026-12-07

Inspected main commit: 4cb75588f1a04056d781038629010a679a07ae97. Read-only product source: main-document.md version 1.0, Blob 5253d29bd2f70043719777d6335200b498c81ffb. Design output: Design Engineer overall-vision.md, Blob d1173fe86299a0caac30a9d6076133089b5a8774. WP-APP-001 remains in_progress at this mapping revision; its output is a domain/design specification, not product implementation.

### 1. Source requirement and destination traceability

Existing REQ-02 already covers Windows-first desktop scope, English UI, shell and user-facing areas. This mapping refines its Section 3 substructure; it creates no new source requirement or graph edge.

| Source clause | Source-defined destination / element | Task/output trace | Evidence and state |
|---|---|---|---|
| §§2–3.1 | Windows-first application; Navigation Sidebar; Top Bar; Main Content Area; collapsible sidebar and resize adaptation | WP-APP-001 / ACC-002; lifecycle and reflow: WP-APP-002 | Design baseline §2; design_specified, not implemented |
| §3.2 | AI Workspace, Explore, Blockchain & Wallet, Settings as the four primary areas | WP-APP-001 / ACC-001; destination identities/access: WP-APP-003 | Design baseline §1; source_defined and design_specified |
| §3.2 | Dashboard and Orders & Deliveries as supplementary global operational views | WP-APP-001 / ACC-001; detailed page flows retain feature-task owners | Design baseline §1; source grouping preserved |
| §§3.2–3.3 | AI Workspace: Run Model Locally; Create a Network; Join an Existing Network; Defined Tasks; Completed Tasks History; Rewards | WP-APP-001 / ACC-001; capabilities remain in their feature tasks | Design baseline §1; no feature implementation claimed |
| §3.2 | Explore: Discover Services; Categories; Search and Filters | WP-APP-001 / ACC-001; service discovery remains in marketplace tasks | Design baseline §1; no live discovery claimed |
| §3.2 | Orders & Deliveries: My Orders; Incoming Orders; Deliveries; Disputes | WP-APP-001 / ACC-001; order/delivery semantics remain with their tasks | Design baseline §1; no workflow implemented here |
| §3.2 | Blockchain & Wallet: Overview; Wallet; Send; Receive; Transaction History; Reputation; Reputation Bonds; Validator Center; Task Verification Center; Coin Rules; Blockchain Explorer | WP-APP-001 / ACC-001; chain, wallet, verification and settlement contracts remain in their tasks | Design baseline §1; no chain or wallet behavior implemented |
| §3.2 | Settings: Account; Security; Wallet Security; Notifications; Privacy; Storage; Application Preferences | WP-APP-001 / ACC-005; schema/persistence: WP-APP-006 and WP-APP-016/017 | Design baseline §5; categories specified, persistence unresolved |
| §3.4 | Top Bar: Page Title, Breadcrumb Navigation, Internet Status, Blockchain Synchronization Status, Wallet Balance, Notifications, Account Menu; conditional Network selector | WP-APP-001 / ACC-002; route/access and interaction detail: WP-APP-003/004 | Design baseline §2; values/producers not fabricated |
| §3.5 | Account Overview: Available Balance, Locked Reputation, Locked Validator Stake, Pending Rewards | WP-APP-001 / ACC-004; Dashboard data dictionary/freshness: WP-APP-005 and WP-APP-014 | Design baseline §4; fields specified, data not implemented |
| §3.5 | AI Overview: Active Models, Active Networks, Active Tasks, Network Health | WP-APP-001 / ACC-004; data sources/freshness: WP-APP-005 and WP-APP-014 | Design baseline §4; fields specified, data not implemented |
| §3.5 | Orders Overview: Incoming Orders, Active Orders, Completed Orders, Orders Requiring Attention | WP-APP-001 / ACC-004; query/action/error behavior: WP-APP-005 and WP-APP-015 | Design baseline §4; fields specified, data not implemented |
| §3.5 | Recent Activity: Latest Transactions, Latest Rewards, Latest Orders, Latest Network Events | WP-APP-001 / ACC-004; activity producer/freshness: WP-APP-005 and WP-APP-014/015 | Design baseline §4; no events or feeds fabricated |
| §3.5 | Quick Actions: Run Model, Create Network, Join Network, Explore Services, Open Wallet | WP-APP-001 / ACC-004; action destinations and interaction/error semantics: WP-APP-005 and WP-APP-015 | Design baseline §4; destination map only |
| Design Engineer baseline | Five approved color tokens, typography, spacing, semantic states, Windows breakpoints/scaling | WP-APP-001 / ACC-003 and ACC-006; integrated accessibility: WP-APP-007 and WP-APP-018/019 | Design baseline §§3 and 6; existing visual decisions reused |

### 2. Acceptance-to-evidence chain

| Acceptance | Verified design statement | Canonical evidence | Verification limit |
|---|---|---|---|
| ACC-001 | Complete source-defined global/primary view inventory and destination hierarchy | Design Engineer overall-vision.md §1; source §3.2 | Manual source-to-design review only |
| ACC-002 | One shared Sidebar / Top Bar / Main Content shell; exact Top Bar fields and conditional Network selector | Same file §2; source §§3.1 and 3.4 | No running UI test |
| ACC-003 | Approved palette and shared visual/semantic conventions preserved | Same file §3; existing Design baseline | Not rendered contrast verification |
| ACC-004 | Dashboard fields, activity and actions enumerated; data ownership/freshness remain delegated | Same file §4; source §3.5; WP-APP-005/014/015 | No live metric or Dashboard API tested |
| ACC-005 | All seven Settings categories represented without inventing fields/defaults/persistence | Same file §5; source §3.2; WP-APP-006/016/017 | No settings store or save workflow |
| ACC-006 | Approved breakpoints, scaling, viewport sizes and keyboard/focus ownership traceable | Same file §6; Design baseline; WP-APP-007/018/019 | No executable accessibility test |
| ACC-007 | Child-task ownership and open technology, route, data, persistence and security decisions preserved | Same file §§7–8; Catalog and breakdown | Mapping does not approve open decisions |

### 3. Current-versus-target classification

- Source-defined: Windows-first target, English UI, the four primary areas, global Dashboard/Orders & Deliveries, named destinations, Top Bar fields, Dashboard groups and Settings categories.
- Design-specified: consolidated screen inventory, page grouping, shared shell, visual conventions, responsive layout, data-source boundaries and child-task hand-offs.
- Not verified implemented: no Windows app source path, executable target, rendered page, navigation runtime, Dashboard data feed or Settings persistence implementation was found in the inspected tracked tree. The design file is not a product source path.
- Open/unapproved: framework/runtime, target/source roots, route IDs, Dashboard producers/freshness, settings defaults/persistence, exact minimum window dimensions and sensitive wallet/security interactions.

A source requirement mapped to a task does not itself create a dependency edge. The graph remains the sole authority; this map adds no edge and changes no downstream status. Evidence includes source Blob 5253d29..., Design output Blob d1173fe..., current Task Status, Catalog and execution breakdown, and exact repository quality CI run 47894404891 on commit 4cb75588f1a04056d781038629010a679a07ae97. UI runtime acceptance remains downstream.

---

## WP-MODEL-001 — Model catalogue, provenance and licence compliance — MAP-WP-MODEL-001-001 — 2026-12-08

**Inspected main revision:** `1afe27ea76e6bf4754e7a502d1b11a9d7dc9891e` (Project Mapping activation checkpoint).  
**Read-only product source:** `Production/task-decomposition/main-document.md`, blob `5253d29bd2f70043719777d6335200b498c81ffb`; sections §§4, 4.1, 5, 9 and 31.1.  
**Task evidence:** WP-MODEL-001 Task Status; Catalog entry; `execution-work-breakdown/01-architecture-desktop-and-ai.md`; Feasibility baseline and Safety review.  
**Map status:** source-to-task traceability completed for the parent domain-baseline scope. This is not evidence that a catalogue/runtime has been implemented.

### 1. Requirement-to-output-to-consumer traceability

| Stable map ID | Source scope | Source-defined requirement / constraint | Parent output and acceptance | Downstream ownership |
|---|---|---|---|---|
| REQ-17 | §4 | Catalogue metadata must cover identity/version, developer, official repository, architecture, parameter count, size/type, supported tasks, minimum/recommended hardware, RAM/VRAM, download size, quantizations, inference engines, context length, licence and restrictions. | OUT-001; ACC-001/002/003 | WP-MODEL-002; schema children WP-MODEL-007 and WP-MODEL-008 |
| REQ-18 | §§4.1, 31.1 | Exact-version licence and artifact scope must be reviewed; downloadability is not commercial-use or redistribution permission; model families/modalities remain open. | OUT-001; ACC-005/006 | WP-MODEL-005; evidence child WP-MODEL-013; context policy child WP-MODEL-014 |
| REQ-19 | §§4, 4.1 | Official/approved source, exact immutable revision, retrieved-byte integrity and publisher authenticity are separate evidence concerns; source/redirect changes cannot silently change the selected revision. | OUT-001 and OUT-002; ACC-002/003/004 | WP-MODEL-003/-004; WP-MODEL-009/-010/-011/-012; security consumer WP-SECURITY-004 |
| REQ-20 | §5 | Local inference requires distinct hardware/runtime compatibility evidence; the source's 20% headroom is provisional until benchmark validation. | OUT-001; ACC-007 | WP-MODEL-006; WP-MODEL-015/-016; local execution consumer WP-AI-LOCAL-001 |
| REQ-21 | §§9.1–9.3 | Distributed execution uses model-compatible sequential stages; the Network Owner manages the Model Manifest and Model Partition Map in a separate management/ownership layer. | OUT-001; ACC-007/008 | Model/runtime/partition consumers within WP-MODEL-006 and WP-NET-CREATE-001; Network Owner control-plane ownership remains separate |
| REQ-22 | §31.1 | Initial model families, supported modalities, smallest independently assignable execution unit, future Tensor Parallelism, maximum node count and multi-network membership remain unresolved. | OUT-001; ACC-007/008; open-decision register OD-21..OD-27 | Design/approval responsibilities remain with the named architecture, network, model and owner-decision tasks; this map makes no selection |

REQ-17..REQ-22 are stable identifiers introduced by this mapping update; they are mapping identifiers, not graph Task IDs, requirement-change IDs or new prerequisites. Existing REQ-03 remains the broader WP-ARCH-001 traceability entry and is not replaced.

### 2. Acceptance-to-evidence chain

| Parent acceptance | Mapped evidence | Boundary |
|---|---|---|
| ACC-001 | Feasibility Model Catalogue Domain Baseline §3; source §4; WP-MODEL-002/-007/-008 ownership | Generic typed domain contract; the child schema task owns exact serialized field names/enums |
| ACC-002 | Baseline §§3–5; WP-MODEL-009/-010 source/revision boundaries; artifact manifest contract | Immutable revision and artifact binding are required; no repository allowlist is approved here |
| ACC-003 | Baseline §4; Safety review TB-01/TB-02; source §4.1 | Publisher claim, repository observation, retrieved bytes and authenticity/reviewer assessment remain distinct |
| ACC-004 | Baseline §5; Safety review TB-03/TB-04; WP-MODEL-011/-012 | Digest integrity is not publisher authenticity; quarantine/promotion controls are required future behavior, not implemented controls |
| ACC-005 | Baseline §6; exact-version evidence record; WP-MODEL-013/-014 | Passed only at parent evidence-contract scope; no exact model, licence clearance or legal conclusion exists |
| ACC-006 | Baseline §7; six-context eligibility matrix | Local inference, commercial service, redistribution, node transfer, node caching and user download are independent decisions |
| ACC-007 | Baseline §§8–10; source §§5, 9 and 31.1; Windows manifest | Hardware, runtime and licence gates are distinct; 20% headroom is provisional; open choices remain open |
| ACC-008 | This mapping update, the root index, canonical partitions, ten role logs and Senior Engineer hand-back | Mapper hand-back is complete only at the documentation level; Senior Engineer retains independent task-acceptance and graph-closure authority |

### 3. Parent/child and evidence ownership

The Task Catalog and execution breakdown assign the parent outputs as shared constraints, not as implementation deliverables. The five direct child work packages retain their own ownership and acceptance:

- WP-MODEL-002 — canonical model metadata schema; Project Mapping Engineer is the primary owner. Its schema-level children are WP-MODEL-007 (identity/version/provenance) and WP-MODEL-008 (hardware/task/quantization/licence metadata), also Project Mapping-owned.
- WP-MODEL-003 — official-source registry/acquisition adapters; Execution Engineer. WP-MODEL-009 (approved origin and immutable revision) and WP-MODEL-010 (adapter behavior/failure handling) retain that ownership.
- WP-MODEL-004 — artifact integrity/authenticity verification; Execution Engineer. WP-MODEL-011 (digest/signature verification contract) and WP-MODEL-012 (manifest consistency, interrupted transfer and quarantine) retain that ownership.
- WP-MODEL-005 — version-specific licence assessment/eligibility; Feasibility Engineer. WP-MODEL-013 (exact-version evidence register) and WP-MODEL-014 (usage-context restrictions) retain that ownership.
- WP-MODEL-006 — model/runtime compatibility and quantization matrix; Execution Engineer. WP-MODEL-015 (runtime/format/hardware grid) and WP-MODEL-016 (preflight outcomes) retain that ownership.

The parent-to-child grouping is not itself a dependency edge. The dependency graph remains the sole source of direct executable prerequisites. This map adds no edge, changes no classification and does not create child workspaces.

### 4. Mapping result and residual traceability

The parent baseline provides the cross-child vocabulary and evidence boundaries; each child must produce its own detailed contract, implementation, tests and acceptance. No child is accepted by this parent map. Current implementation evidence, exact open choices and the regression boundary are detailed in the canonical components, domain, interfaces, security, decision, test and change-impact partitions.


## WP-AI-LOCAL-001 — Local execution requirement traceability — MAP-WP-AI-LOCAL-001-001 — 2026-12-08

- **Task:** WP-AI-LOCAL-001 — Local model compatibility, installation and inference.
- **Map update:** MAP-WP-AI-LOCAL-001-001.
- **Inspected baseline:** eb029196804d250ceace247317ae2cd099032a47; final-mapping activation checkpoint e39495c8a557c792076b7f7dbf60ad7adac2d2ba.
- **Authoritative source:** Production/task-decomposition/main-document.md, blob 5253d29bd2f70043719777d6335200b498c81ffb, especially §§1–2, 4–5 (5.1–5.3), 28–29 and 31.1. The source does not assign stable REQ IDs; the existing map IDs REQ-01, REQ-03 and REQ-20 are reused rather than duplicated.
- **Task baseline:** Catalog Production/Development/task-catalog.md blob 34a8805d87fc47ec4d872f7002f62a33f236413c; local WBS Production/Development/execution-work-breakdown/01-architecture-desktop-and-ai.md blob db292a2cd63094fe0fe7fdacb3ae576696729235; graph blob fc8e49fd4c882ff539cee3dbcaa012f4242c9ad3.
- **Task evidence:** OUT-001 (including FE-001) at Production/Development/base-documents/project-structure-engineer/task-reports.md; OUT-002 at Production/Development/base-documents/safety-engineer/task-reports.md; Task Status at Production/Development/Tasks/WP-AI-LOCAL-001/task-status.md.

### 1. Source requirement to Task and output traceability

| Stable requirement | Source scope and approved meaning | Task/output mapping | Downstream ownership | Evidence state |
|---|---|---|---|---|
| REQ-01 (reused) | §1: support local model execution and a separate distributed AI operating mode; distributed execution uses Pipeline Parallelism, not an implicit substitution with Tensor Parallelism. §1.2 keeps AI Compute and Blockchain as separate infrastructures. | WP-AI-LOCAL-001 specifies the host-local path and prohibition on silent remote/network fallback; OUT-001 §§1–2, 8; OUT-002 §§2–4. | WP-AI-LOCAL-002..006 refine local execution; distributed compute and blockchain remain separately owned by their existing tasks. | source_defined; implementation unknown. |
| REQ-03 (reused) | §§4–5: model catalogue metadata, official/approved source, exact version, file integrity, version-specific licence, hardware assessment, local runtime and local conversation. | OUT-001 §§3–8; OUT-002 §§2–7; FE-001 §§14.1–14.8. | WP-MODEL-001 owns model identity/provenance/licence; local child packages WP-AI-LOCAL-002..006 refine local host, acquisition, runtime and session contracts. | source_defined; model/runtime implementation unknown. |
| REQ-20 (reused) | §5.1–5.2: CPU, GPU, RAM, VRAM, storage, GPU driver, runtime compatibility and context capacity; three compatibility outcomes; initial 20% headroom is provisional pending benchmark evidence. | OUT-001 §§3–4 and FE-001 §§14.2–14.3. | WP-AI-LOCAL-002 / 007–008 own probes/snapshot; WP-AI-LOCAL-003 / 009–010 own threshold and benchmark protocol. | source_defined; no host measurement or calibration observed. |
| MAP-WP-AI-LOCAL-001-REQ-001 | §§5.1–5.3 require sufficient, evidence-backed local hardware/runtime eligibility before model load; unknown mandatory measurements cannot be treated as compatible. This is a task-scoped traceability refinement of REQ-20, not a new source requirement. | ACC-002, ACC-003; OUT-001 §§3–4; FE-001 §14.2–14.3. | WP-AI-LOCAL-007/008/009/010. | source_defined refinement; field schema and executable evaluator unknown. |
| MAP-WP-AI-LOCAL-001-REQ-002 | §§4.1 and 5.3 require approved-source retrieval, exact-version integrity checking and local execution only after the required gates. §2 distinguishes downloadability from use/distribution permission. | ACC-004; OUT-001 §5; OUT-002 §§3–6. | WP-MODEL-001 model evidence and WP-AI-LOCAL-011/012/013 transfer, verification, activation and cache. | source_defined; downloader/verifier/cache implementation unknown. |
| MAP-WP-AI-LOCAL-001-REQ-003 | §5.3 requires local model preparation/load/use in the application; runtime lifecycle and host-specific support must be explicit without silently switching execution mode. | ACC-005 and ACC-007; OUT-001 §§6 and 9; OUT-002 §§3–6. | WP-ARCH-020 owns Windows target/runtime approval; WP-AI-LOCAL-014/015/016 own adapter, lifecycle and isolation detail. | Source-defined target; runtime/provider approval pending WP-ARCH-020. |
| MAP-WP-AI-LOCAL-001-REQ-004 | §§5–6 and 28–29 require local conversation/session behavior, context handling and protection/recovery of customer data. | ACC-006 and ACC-007; OUT-001 §§7–9; OUT-002 §§2–6. | WP-AI-LOCAL-017/018 own session identity/context/order/cancellation/retry; privacy/security policies retain their separate owners. | source_defined constraints plus task refinement; storage/retention policy unknown. |

No new authoritative source requirement or CHG-* requirement change is asserted by this mapping update. MAP-scoped refinements do not alter source meaning, the Catalog or the dependency graph.

### 2. Acceptance-to-evidence chain

| Criterion | Required mapped capability | Canonical evidence | Status at mapping baseline |
|---|---|---|---|
| ACC-001 | Host-local boundary, component responsibility and separation from AI Compute/Blockchain | OUT-001 §§1–2, 8; OUT-002 §§2–3; source §§1–2, 14 | passed at domain-specification scope |
| ACC-002 | CPU/GPU/RAM/VRAM/storage/driver/runtime/context inventory with units, provenance and unknown handling | OUT-001 §3; FE-001 §14.2 | passed at specification scope; no hardware probe |
| ACC-003 | Reproducible three-state compatibility decision and provisional 20% margin | OUT-001 §4; FE-001 §14.3 | passed at specification scope; benchmark calibration remains a child task |
| ACC-004 | Exact-revision source/provenance, integrity/authenticity and local-use eligibility gates | OUT-001 §5; OUT-002 §§3–6; accepted WP-MODEL-001 baseline | passed at specification scope; no selected model or live verifier |
| ACC-005 | Runtime adapter, model lifecycle and resource release with technology approval boundary preserved | OUT-001 §6; FE-001 §§14.1, 14.6; Manifest | passed at specification scope; runtime/Windows target pending WP-ARCH-020 |
| ACC-006 | Local session, model binding, context, message order, cancellation and output-state distinction | OUT-001 §7; OUT-002 §§2–6 | passed at specification scope; no session service |
| ACC-007 | Fail-closed failure/recovery and privacy/security expectations | OUT-001 §9; OUT-002 §§3–8 | passed at design-review scope; no deployed control effectiveness |
| ACC-008 | Final requirement/component/contract/child/current-target map and Senior Engineer hand-back | This map update, the ten-log audit, changed partitions and GATE-004 hand-back | pending until independent Senior Engineer review |

### 3. Task and child traceability

The graph node WP-AI-LOCAL-001 has exactly three direct prerequisites: WP-INIT-002, WP-APP-001 and WP-MODEL-001; all three are done in the inspected graph snapshot. The node remains in_progress. The graph continues to contain only id, depends_on and status per node.

| Parent work package | Granular children | Mapped output / capability | Owner |
|---|---|---|---|
| WP-AI-LOCAL-002 — Windows hardware and runtime inventory | WP-AI-LOCAL-007, WP-AI-LOCAL-008 | Probe evidence and normalized host snapshot | Execution Engineer |
| WP-AI-LOCAL-003 — Compatibility thresholds and benchmark calibration | WP-AI-LOCAL-009, WP-AI-LOCAL-010 | Deterministic threshold policy and reproducible benchmark protocol | Feasibility Engineer |
| WP-AI-LOCAL-004 — Model download, install and verified cache lifecycle | WP-AI-LOCAL-011, WP-AI-LOCAL-012, WP-AI-LOCAL-013 | Transfer, verified atomic activation and cache retention contracts | Execution Engineer |
| WP-AI-LOCAL-005 — Inference runtime adapter and model lifecycle | WP-AI-LOCAL-014, WP-AI-LOCAL-015, WP-AI-LOCAL-016 | Runtime adapter, model load/unload, resource reservation and isolation | Execution Engineer |
| WP-AI-LOCAL-006 — Local conversation sessions, context and cancellation | WP-AI-LOCAL-017, WP-AI-LOCAL-018 | Session identity/context/order and cancellation/retry/response contract | Execution Engineer |

The parent-child relationships are work-package roll-ups. Direct task prerequisites are read only from dependency-graph.json; this map does not add or reinterpret graph edges. The granular child nodes list WP-AI-LOCAL-001 and WP-INIT-003 as direct prerequisites in the graph/WBS.

### 4. Source coverage and evidence limitations

- Source clauses covered for this Task: §§1–2, 4–5.3, 28–29 and 31.1; the relevant product source remains read-only.
- WP-APP-001 supplies the existing AI Workspace / Run Model Locally application-shell entry boundary; this Task does not create a new page or navigation system.
- WP-MODEL-001 supplies model identity, exact revision, provenance and version-specific licence boundaries; this Task does not approve any model or licence.
- WP-ARCH-020 remains a pending owner decision. The Windows Manifest has status=pending_decision, approval.approved=false, technology=null, product_target=null, and empty product source roots/build/publish/smoke commands.
- The inspected recursive Git tree contains no application source/project files under Production/Development outside repository validation tools/tests. No model catalogue service, downloader, verifier, local runtime, session service, executable or hardware probe is evidenced.
- Repository CI evidence indexes documentation/task-record quality only. It does not prove a product Build, Windows runtime, local inference, benchmark, penetration test or legal clearance.

The map record is current for the inspected baseline only. Later child implementation, approved technology decisions, source changes or actual host/runtime evidence must create a new map update or superseding element history rather than silently changing this record.

## WP-AI-TASK-001 — Defined Task requirement traceability — MAP-WP-AI-TASK-001-001

**Pinned source:** `main` 47a2f04503319f0646c34b0350cab2a097d07a0c; source blob `5253d29bd2f70043719777d6335200b498c81ffb`; Catalog blob `34a8805d87fc47ec4d872f7002f62a33f236413c`; WBS blob `db292a2cd63094fe0fe7fdacb3ae576696729235`.

| Requirement ID | Source | Required domain outcome | Deliverable / ACC | Downstream owner |
|---|---|---|---|---|
| MAP-DT-REQ-001 — provider-defined reusable task | §6 | Provider-owned task identity/name and authoring scope. | OUT-001; ACC-001 | WP-AI-TASK-002 / 006. |
| MAP-DT-REQ-002 — Input Parameters | §6.1 | Max 100; long-form response or single-choice with exactly four options; required/optional; unique keyword, max 32 chars; required values gate progression. Zero-field minimum not specified. | OUT-001 + QA matrix; ACC-003 | WP-AI-TASK-003 / 008 / 009. |
| MAP-DT-REQ-003 — Main Prompt references | §6.2 | Provider prompt uses `/keyword`; editor target distinguishes tokens/suggests keywords and reports rename/delete impact; invalid refs never silently remap. | OUT-001 + QA matrix; ACC-004 | WP-AI-TASK-004 / 010 / 011. |
| MAP-DT-REQ-004 — customer input trust | §§6.2, 28.2 | Customer values remain untrusted data and separate from trusted/system instructions. | OUT-001, OUT-002; ACC-005/007 | WP-AI-TASK-005 / 012 / 013. |
| MAP-DT-REQ-005 — General Information | §6.3 | Category, Specialty, Expected Response Time, Contact Method, USD Service Price, Accepts External Payment Yes/No; response time is estimate and external-payment is a declaration. | OUT-001; ACC-006 | WP-AI-TASK-002 domain package; no separate field child assigned here. |
| MAP-DT-REQ-006 — immutable version/order binding | OUT-001 §§5/16; WBS WP-AI-TASK-002 | Publish validated immutable revision; edits create new version; accepted order retains exact version. | OUT-001; ACC-002 | WP-AI-TASK-002 / 006 / 007. |
| MAP-DT-REQ-007 — distributed-input privacy | §28.2 and OUT-002 | Minimize customer data, disclose material distributed processing, avoid unnecessary temporary storage; transport encryption does not conceal processing data from the node. | OUT-002; ACC-007 | WP-AI-TASK-005 / 012 / 013 and network/security owners. |
| MAP-DT-REQ-008 — ownership and target separation | Catalog/WBS WP-AI-TASK-001 | Preserve separate work-package ownership and distinguish current evidence from target behavior. | OUT-001..003; ACC-008 | WP-AI-TASK-002..005 and child packages 006..013. |

### Acceptance trace

- ACC-001 → OUT-001, MAP-DT-REQ-001, WP-AI-TASK-002/006.
- ACC-002 → OUT-001, MAP-DT-REQ-006, WP-AI-TASK-002/006/007.
- ACC-003 → OUT-001 + QA bounds, MAP-DT-REQ-002, WP-AI-TASK-003/008/009.
- ACC-004 → OUT-001 + QA reference cases, MAP-DT-REQ-003, WP-AI-TASK-004/010/011.
- ACC-005 → OUT-001 + OUT-002, MAP-DT-REQ-004, WP-AI-TASK-005/012.
- ACC-006 → OUT-001, MAP-DT-REQ-005; FX and settlement policy remain unapproved.
- ACC-007 → OUT-002 + source §28.2, MAP-DT-REQ-007, WP-AI-TASK-005/013.
- ACC-008 → WBS, this OUT-003 and all role records, MAP-DT-REQ-008, WP-AI-TASK-002..005/006..013.

### Downstream scope boundaries

| Package | Parent responsibility | Decomposed child scope |
|---|---|---|
| WP-AI-TASK-002 | Defined Task entity/version/publication | WP-AI-TASK-006 identity/owner/version; WP-AI-TASK-007 publication/pause/retire/history. |
| WP-AI-TASK-003 | Input parameter editor and validation | WP-AI-TASK-008 field type/bounds/required; WP-AI-TASK-009 choices/keyword uniqueness. |
| WP-AI-TASK-004 | Prompt template and reference integrity | WP-AI-TASK-010 token grammar; WP-AI-TASK-011 exact-revision resolution. |
| WP-AI-TASK-005 | Customer input and trust assembly | WP-AI-TASK-012 instruction/data separation; WP-AI-TASK-013 input bounds/redaction/safe display. |

The WBS identifies these as distinct grouped work packages and their own decomposed children. The dependency graph remains the authority for executable readiness.

### Gaps and limits

The source sets no minimum parameter count; token escaping, whitespace, case and Unicode rules are not defined; external payment is not proof of receipt/settlement; USD→token conversion needs a trusted FX source. No source-code component, API/schema, database, test module or runtime behavior is traced as existing for this Task. These are target requirements and ownership mappings, not implementation claims.

## WP-IDENTITY-001 — Identity requirement and acceptance traceability — MAP-WP-IDENTITY-001-001 — 2026-12-09

**Baseline:** main `1c9a173640e60bdd978c71ec5ae359459e146a3f`; source blob `5253d29bd2f70043719777d6335200b498c81ffb`; Task Catalog blob `34a8805d87fc47ec4d872f7002f62a33f236413c`; identity WBS blob `c10c3ffe7c035dd24365b4121000d0b802b57390`; canonical Task Status blob before Mapping activation `59583c1fcb1e1b4551c01e849bf62bec6ee8fe0e`.

### Requirement-to-task-to-output-to-acceptance-to-evidence register

| Map requirement | Authoritative source | Required domain result | Task/output ownership | Acceptance/evidence trace |
|---|---|---|---|---|
| `MAP-WP-IDENTITY-001-REQ-001` — principal, owner and network identity | §9.3 | Network Owner, Network Identity/ID and owner-managed records remain separate from account/person, device and node identity. | WP-IDENTITY-001 OUT-001; schema/binding detail WP-IDENTITY-002 (children 007/008). | ACC-001/002; OUT-001 §§2–3; QA cases QA-P01, QA-P02, QA-N02, QA-N03. |
| `MAP-WP-IDENTITY-001-REQ-002` — network join and owner approval | §10 | Invitation/network identity, resource/hardware review, join request, owner approval, node registration and technically verifiable node identity remain separate admission steps. | WP-IDENTITY-001 OUT-001; network-join and identity-binding child tasks retain the detailed flow. | ACC-002; OUT-001 §3; QA-P02 and QA-N07. |
| `MAP-WP-IDENTITY-001-REQ-003` — distinct compute, ledger and verification roles | §§14.1–14.3, 17.1–17.3 | AI Compute Node, Blockchain Full Node, Validator and AI Task Verification Node have distinct duties; co-location does not merge roles, privileges or accounting. | WP-IDENTITY-001 OUT-001; WP-IDENTITY-004 (children 011/012) owns detailed authorization. | ACC-001/003; OUT-001 §§4–5; QA-P03..QA-P06, QA-N04..QA-N06, QA-B01. |
| `MAP-WP-IDENTITY-001-REQ-004` — credential/key purpose separation | §§15.2–15.3, 18–19, 28.3 | Management, compute, full-node, validator, task-verifier, wallet and treasury credential purposes remain distinct; no unapproved cryptographic mechanism is inferred. | WP-IDENTITY-001 OUT-001; WP-IDENTITY-003 (children 009/010). | ACC-004; OUT-001 §9; QA-N04..QA-N06, QA-B01. |
| `MAP-WP-IDENTITY-001-REQ-005` — enrollment and identity lifecycle | §§10, 18.1–18.5, 19.1–19.3 | Enrollment, activation, rotation, suspension, revocation and recovery have explicit preconditions and safe-failure outcomes; node admission, validator participation and verifier eligibility remain different state dimensions. | WP-IDENTITY-001 OUT-001; WP-IDENTITY-005 (children 013/014). | ACC-005; OUT-001 §10; QA-N08, QA-B04..QA-B07. |
| `MAP-WP-IDENTITY-001-REQ-006` — ownership, Sybil, concentration and committee independence | §§18, 19.1–19.3, 28.5 | Ownership/common-control, conflict-of-interest and concentration threats are explicit; the two 100-member verification committees remain distinct/non-overlapping, with Pending Verification when a complete set cannot be formed. | WP-IDENTITY-001 OUT-001; WP-IDENTITY-006 (children 015/016). | ACC-006; OUT-001 §§5–6, 11–14; QA-B02/QA-B03. |
| `MAP-WP-IDENTITY-001-REQ-007` — identity-data minimization and privacy | §§28.1–28.5 | Public role metadata, restricted identity/ownership evidence, secret credentials and operational security records have distinct disclosure and handling boundaries. | WP-IDENTITY-001 OUT-001; identity/privacy child WP-IDENTITY-008 and WP-IDENTITY-006/016. | ACC-007; OUT-001 §§12–13; QA-B08. |
| `MAP-WP-IDENTITY-001-REQ-008` — preserve downstream package ownership and current/target status | Catalog WP-IDENTITY-001..006; WBS identity children | The parent provides a domain baseline; schema, key, authorization, lifecycle and ownership/Sybil implementation detail remains with the assigned child packages. | WP-IDENTITY-001 OUT-001; final map output OUT-002. | ACC-008; Catalog, WBS, all ten Task Work Logs, all twelve mapping partitions and OUT-002 hand-back. |

### Source coverage and evidence classification

- **Source-defined constraints:** network ownership/management boundary (§9.3); node join/admission sequence (§10); separate AI compute and blockchain responsibilities and node-role duties (§§14, 17); validator lifecycle (§18); verification-node/committee rules (§19); security/privacy requirements (§28).
- **Derived domain constraints:** role-purpose non-inheritance on a co-hosted device; preserve historical attribution when current credentials are revoked; separate node membership from validator/verifier eligibility; fail closed when owner or role evidence is missing/ambiguous. These are explicit OUT-001 domain requirements and must not be re-labelled as source field schemas.
- **Owner-reserved/open:** identity provider, account schema, node ID/issuer, proof source/assurance, cryptographic algorithms/formats, key storage/custody, staking thresholds, Sybil/selection mechanism, conflict evidence standard, legal basis, consent, retention, residency and cross-border transfer.
- **Observed implementation:** no product identity schema, account service, API, authentication/authorization middleware, credential store or node registry exists in the inspected tracked tree. Documentation presence is not implementation proof.

**Traceability outcome:** ACC-001..ACC-007 are accepted by Senior Engineer GATE-001 at domain-specification scope. ACC-008 is accepted through this final Mapping hand-back. The graph remains in_progress until Senior Engineer independently accepts GATE-004 and final exact-SHA GATE-002.


## WP-NET-CREATE-001 — Distributed compute-network creation and ownership — MAP-WP-NET-CREATE-001-001 — 2026-12-09

**Snapshot origin:** `db3a59accd3ebee6f8e58dd6647cf5fd88e58c07`, continued through `ad76c46b95e3d815d431be894f8bf17525e0dece`. **Domain artifact:** `Production/Development/Tasks/WP-NET-CREATE-001/network-creation-domain-baseline.md`. This is a specification/domain map, not a code or runtime claim.

### Requirement-to-task-to-component-to-acceptance register

| Stable requirement | Source and OUT-001 rule | Owner / downstream tasks | Map outputs and components | Acceptance / QA | Evidence class / current state |
|---|---|---|---|---|---|
| MAP-WP-NET-CREATE-001-REQ-001 — unique Network identity | Source §§9.3–9.4, 28; OUT-001 §§4–5, 7–9, 12. Network is one aggregate; concurrent/replayed creation must reconcile identity allocation. | WP-NET-CREATE-005; transaction uniqueness child WP-NET-CREATE-013; owner authority WP-NET-CREATE-004. | OUT-001/004/006/007/008/009; CMP-003, DOM-001, IF-006, WF-001/002. | ACC-001; QA-T01/T02/T05. | Source-defined invariant; allocator/persistent uniqueness not implemented or specified in this parent. |
| MAP-WP-NET-CREATE-001-REQ-002 — principal/device/node separation | Source §§9.3–9.4, 14.1, 28; OUT-001 §§4–5, 9, 11, 17. | WP-NET-CREATE-004 / children 011–012; first-node consumer WP-NET-CREATE-005/014. | ACT-001..004; CMP-001/002/007; DOM-002..004; IF-001/002/007. | ACC-002; QA-T01/T02/T05/T07. | Domain-derived least privilege; provider/proof/credential mechanism remains open. |
| MAP-WP-NET-CREATE-001-REQ-003 — exact revision and Pipeline Parallelism stage graph | Source §§1.1, 9.1; OUT-001 §6. Bind the stage map to one exact Model Revision; stages ordered, connected, acyclic, unique and expose logical I/O boundaries; no Tensor Parallelism inference. | WP-NET-CREATE-002 / children 007–008; prerequisite WP-MODEL-001. | CMP-005; DOM-005/006; IF-003/004; ARC-004. | ACC-003; QA-T03. | Domain contract; serialized schema, executable validator and runtime remain child-owned. |
| MAP-WP-NET-CREATE-001-REQ-004 — capability evidence before stage assignment | Source §§9.1–9.2, 29; OUT-001 §6. Require stage-specific resource, runtime/operator and network evidence; unknown is not pass; measured/estimated/declarative values are distinct. | WP-NET-CREATE-003 / children 009–010. | ACT-007; CMP-006; DOM-007; IF-005; ARC-005. | ACC-004; QA-T04. | Source requirement; no benchmark or approved headroom value supplied by this parent. |
| MAP-WP-NET-CREATE-001-REQ-005 — owner management authority and protected state | Source §§9.3, 28; OUT-001 §§5, 11, 17. Management assets belong to owner control plane; secrets and private keys excluded from public/member-visible records. | WP-NET-CREATE-004 / children 011–012. | ACT-001/008; CMP-001/004/009; DOM-002/008/010; IF-001/002/008. | ACC-005; QA-T02/T07. | Domain rule; exact permissions, custody, storage and legal policy unapproved. |
| MAP-WP-NET-CREATE-001-REQ-006 — safe creation and first-node Active gate | Source §9.4; OUT-001 §§7–9, 12. Preflight owner/model/partition/capability/config; explicit first node; Active withheld while initialization or membership is incomplete; retry reconciles indeterminate outcomes. | WP-NET-CREATE-005 / children 013–014. | CMP-003/007/008; DOM-001/009/011; IF-006/007; WF-001/002/004. | ACC-006; QA-T01/T02/T05. | Domain lifecycle; transaction/persistence/rollback and registration protocol child-owned. |
| MAP-WP-NET-CREATE-001-REQ-007 — recover owner management state without original device | Source §§9.3, 28–29; OUT-001 §10. Integrity/version/authorization checks and reconciliation before restore/activation. | WP-NET-CREATE-006 / children 015–016; owner authority WP-NET-CREATE-004. | CMP-009; DOM-010; IF-008; WF-005. | ACC-007; QA-T06. | Source-defined recovery requirement; format, cryptography/provider and restore drill not chosen or executed. |
| MAP-WP-NET-CREATE-001-REQ-008 — separate compute and blockchain authority | Source §§1.2, 14.1–14.3, 28; OUT-001 §§11, 17. Compute membership does not grant chain/validator/verifier/wallet/treasury authority; receiving node may see plaintext intermediate data. | WP-ARCH-001 boundary; network identity/security children and later chain/verification families. | ACT-009; CMP-010; DOM-012; IF-009/010; ARC-007. | ACC-008; QA-T07. | Source-defined separation plus privacy boundary; no shared API or credential assumed. |
| MAP-WP-NET-CREATE-001-REQ-009 — non-duplicative parent/child ownership | Catalog/WBS; source §§9.1–9.4, 28–29; OUT-001 §13. Five child packages retain distinct outputs, consumers and acceptance boundaries. | WP-NET-CREATE-002..006; detailed children 007..016. | OUT-002/004/006/008/009/011/012/013/014; all five child groups. | ACC-009; QA-T08; GATE-005. | Catalog/WBS and domain scope reviewed; mapping does not complete or pre-accept child Tasks. |

### Source coverage and evidence disposition

Source-defined requirements include AI Compute/Blockchain separation; Pipeline Parallelism; model revision/partition boundaries; owner/device context; capability evidence; creation sequence; node role and security requirements (source §§1.1–1.2, 9.1–9.4, 14.1–14.3, 28.1–28.5, 29). OUT-001 derives fail-closed treatment of unknown evidence, first-node admission, Active gating, idempotent retry reconciliation and owner-device-independent recovery. No application source/API/schema/identity service/node registry/model runner/transaction store/backup service was present in the pinned 173-entry tree. Owner-reserved identity proof, ID issuer, model runtime/schema, capacity reserve, keys/custody, persistence, backup provider, privacy/legal and economic policy remain open.
