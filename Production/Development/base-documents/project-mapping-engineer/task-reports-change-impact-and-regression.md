# Change impact and regression

- **Map element / partition:** MAP-IMPACT-001
- **Map update:** MAP-WP-ARCH-001-001
- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Revision:** baseline map revision 1
- **Evidence scope:** main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33; task working revision 6cec3513f713d73fd8ea3dc0af3e4f0e65a0bacf
- **Current-state summary:** repository inspection found no application source/project/solution or executable product artifact in the main tree; product capabilities below are source-defined unless explicitly labelled otherwise.
- **Status vocabulary:** verified_implemented, source_defined, approved_planned, proposed_unapproved, inferred_unverified, unknown, conflict.

## 1. Purpose

This partition maps how changes to requirements, components, interfaces, data, workflows, roles, storage, deployment or security affect other domains and their regression obligations. The table is a high-level reverse-impact starting point; implementation-level impact must be re-derived from actual code, schemas and tests when those artifacts exist.

## 2. WP-ARCH-001 change scope

- Change type: initial high-level domain map establishment.
- Product source, dependency graph, task catalog, application code, tests, build configuration and Windows manifest: inspected but unchanged.
- Application implementation components created/modified/removed by this Task: none.
- Mapping artefacts created: the twelve canonical Project Mapping partitions; root index entry; one concise overall-vision Task note; Task Status and Project Mapping work-log evidence.
- Graph: no main-branch status/dependency edit. The active work branch carries WP-ARCH-001 in_progress; main baseline retains not_started.
- Contract changes approved: none. Therefore no CHG record is created and no consumer Task completion status is reopened by this map update.

## 3. Requirement/component reverse impact

| Change origin | Direct map elements | Likely direct/transitive consumers | Required review / regression scope |
|---|---|---|---|
| MAP-REQ-001 / Windows app boundary | MAP-SYS-001, MAP-ARCH-C-001 | WP-APP-001, WP-ARCH-020, all app feature Tasks | Windows build/installer, startup, navigation, settings and accessibility once product exists |
| MAP-REQ-002 / Pipeline Parallelism | MAP-ARCH-C-004, MAP-COMP-006/007, MAP-IFC-004 | WP-NET-CREATE-001, WP-NET-OPS-001, WP-AI-LOCAL-001 | Stage-order, tensor transfer, compatibility, failover, stale-output prevention and end-to-end inference |
| MAP-REQ-003 / two network boundary | MAP-ARCH-C-003/009, MAP-IFC-015 | WP-CHAIN-001, WP-IDENTITY-001, WP-ORDER-001, WP-SETTLEMENT-FINAL-001 | Network isolation, signed adapters/events, distinct identity and financial/compute state consistency |
| MAP-REQ-005 / model provenance | MAP-COMP-002/003, MAP-DOM-001/002 | WP-MODEL-001, WP-AI-LOCAL-001, WP-NET-CREATE-001 | Per-version checksum, source/metadata matching, licence eligibility and rollback to approved version |
| MAP-REQ-008 / node membership/recovery | MAP-COMP-006–010, MAP-WF-002/003 | WP-NET-CREATE-001, WP-NET-JOIN-001, WP-NET-OPS-001, WP-IDENTITY-001 | Admission/exit, capacity, network loss, backup coverage, reassignments and owner-state restore |
| MAP-REQ-009 / order/payment | MAP-COMP-012/013, MAP-IFC-007–009 | WP-MARKET-001, WP-ORDER-001, WP-DELIVERY-001, settlement children | Payment-gate, immutable price/input snapshots, idempotency, external evidence and refund/reversal |
| MAP-REQ-012 / private delivery | MAP-COMP-014, MAP-IFC-010/011, MAP-SEC-A-006 | WP-DELIVERY-001, WP-SECURITY-001, WP-SETTLEMENT-RECORD-001 | File hash, access control, malware scanning, revocation, retention and audit |
| MAP-REQ-010/011 / identity and chain roles | MAP-COMP-017–022, MAP-SEC-A-007/008/009 | WP-IDENTITY-001, WP-CHAIN-001, WP-WALLET-001, WP-VALIDATOR-001, WP-VERIFY-NODES-001 | Separate keys/roles, Sybil resistance, validator lifecycle, committee selection, signature and ledger integrity |
| MAP-REQ-013 / security/privacy | MAP-SEC-001 and all trust-boundary elements | WP-SECURITY-001 and all security-sensitive implementation Tasks | Threat-model updates, data minimization, peer trust, permissions, secrets, audit and recovery regression |

## 4. Direct Architecture Task follow-on map

| Existing Task ID | Title / responsibility | Depends on WP-ARCH-001? | Relationship to this map |
|---|---|---:|---|
| WP-ARCH-002 | System context, actors and operating modes | yes | Elaborates MAP-SYS and MAP-REQ views |
| WP-ARCH-003 | Subsystem and responsibility decomposition | yes | Elaborates MAP-ARCH and MAP-COMP |
| WP-ARCH-004 | End-to-end data and control-flow models | yes | Elaborates MAP-DOM and MAP-WF |
| WP-ARCH-005 | Cross-domain interface and event contracts | yes | Elaborates MAP-IFC |
| WP-ARCH-006 | Quality attributes, failure model and decision records | yes | Elaborates MAP-OPS and MAP-DEC |
| WP-ARCH-007–020 | Actor, mode, subsystem, responsibility, workflow, recovery, marketplace/payment, delivery/settlement, interface/event/idempotency, quality/failure and Windows decision leaf work | each directly depends on WP-ARCH-001 per graph | Elaborates specific subviews; WP-ARCH-020 retains owner approval boundary |

## 5. Change-to-test/revalidation rules

- Any producer/consumer contract change: update both ends, version/compatibility and consumers; run contract tests and dependent integration tests.
- Any data owner/schema/invariant change: update the owning data view and all readers/writers; run migration, validation, consistency and rollback tests.
- Any state transition/settlement change: update state/workflow view; run positive, negative, retry, timeout, cancellation, dispute, concurrency and duplicate-payment tests as applicable.
- Any peer/security boundary change: update MAP-SEC and trust boundaries; run identity, authorization, replay/tampering, isolation, privacy and recovery tests.
- Any deployment/runtime/build target change: update MAP-ARCH/MAP-OPS; run exact Windows restore/build/test/publish/install/smoke and artifact verification.
- Any model/version/licence change: update MAP-DOM/MAP-DEC; revalidate provenance, integrity, hardware/runtime compatibility and redistribution permissions.

## 6. Current map change result

For MAP-WP-ARCH-001-001, the map itself changes from having only its root methodology/index to having twelve source-backed partition views. No product component, API, schema, runtime behavior, dependency edge or approved architectural contract changes. The next Task selected after WP-ARCH-001 should be derived from the then-current main graph, not inferred from this relationship table.


## Evidence and revision

- **Map update:** MAP-WP-ARCH-001-001
- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Inspected main commit:** 17da7e9bdbd33f7db1b7f249bcbed7056690ec33
- **Task working baseline commit:** 6cec3513f713d73fd8ea3dc0af3e4f0e65a0bacf
- **Authoritative source blob:** 5253d29bd2f70043719777d6335200b498c81ffb
- **Graph blob:** 2a976a99d0f3d7ff369ac6690d012530f57bed09
- **Catalog blob:** 34a8805d87fc47ec4d872f7002f62a33f236413c
- **Mapping method:** source-to-task-to-capability/component-to-interface/data/workflow-to-acceptance/evidence traceability; current observed repository state is separated from source-defined target state.
- **Confidence rule:** no source requirement, plan, prompt or work-log statement is treated as proof of implemented behavior.


## Source references and evidence — main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33

- Production/Development/dependency-graph.json at main (blob 2a976a99d0f3d7ff369ac6690d012530f57bed09): task prerequisite relationships and status only.
- Production/Development/task-catalog.md at main (blob 34a8805d87fc47ec4d872f7002f62a33f236413c) and four execution-work-breakdown files: task ownership, parent/child work boundaries and acceptance context.
- Production/task-decomposition/main-document.md §§1–2, 14, 17, 29 and 32; source blob 5253d29bd2f70043719777d6335200b498c81ffb.
- Product source blob SHA: 5253d29bd2f70043719777d6335200b498c81ffb.
- Task catalog blob SHA: 34a8805d87fc47ec4d872f7002f62a33f236413c.
- Dependency graph blob SHA: 2a976a99d0f3d7ff369ac6690d012530f57bed09.
- Map update: MAP-WP-ARCH-001-001; Task working revision at mapping activation: 5615f20a12547d571cffb73c56b5e949aece60f2; artifact commit: 5615f20a12547d571cffb73c56b5e949aece60f2.
