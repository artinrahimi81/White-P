# Interfaces, Contracts and Dependencies — WHITE-P

> Current authority: this file is one of the canonical Project Mapping partitions indexed by `task-reports.md`. Its stable MAP identifiers are documentation references. This partition is the current map view for its subject; no separate project-wide architecture document is required.


## Historical map update MAP-WP-ARCH-001-001 — stable origin identifier retained
- Historical provenance: initial project-wide mapping pass; see the append-only root report.
- Task Base: 01df7fc76be4bb6801b38649033830ee6a94ce48
- Current architecture authority: the twelve canonical Project Mapping partitions indexed by task-reports.md.
- Candidate: 4e56479a31a72becd2c1b6d747f9023b4c841b39

## Canonical contract status

At the original mapping snapshot, owned_contract_ids and consumed_contract_ids are both empty. No Provider/Consumer contract artifact with a real Contract ID, accountable owner, version and schema is registered. No contract is awaiting revalidation. FE-T02 and QA-T02 remain issue_found.

The MAP identifiers below identify documentation-only boundary candidates. They are not Contract IDs, API endpoints, event names, protocol identifiers or executable schemas.

## Interface boundary register

| Map reference | Logical interaction | Expected provider domain | Expected consumer domain | Contract ID/version/schema | Disposition |
|---|---|---|---|---|---|
| MAP-WP-ARCH-001-IF-001 | Model catalogue metadata and exact-version/licence info | Team 02 expected | Desktop / AI Workspace | Not registered | Open |
| MAP-WP-ARCH-001-IF-002 | Local model load, inference and runtime failure result | Team 02 expected | Desktop / AI Workspace | Not registered | Open |
| MAP-WP-ARCH-001-IF-003 | Compute network create/join, node admission and status | Team 02 expected | Desktop / AI Workspace | Not registered | Open |
| MAP-WP-ARCH-001-IF-004 | Pipeline manifest, stage assignment, I/O and recovery correlation | Team 02 expected | Compute nodes / scheduler / status view | Not registered | Open |
| MAP-WP-ARCH-001-IF-005 | Service listing, detail and customer input definition | Team 03 expected | Explore UI | Not registered | Open |
| MAP-WP-ARCH-001-IF-006 | Order creation, order status and payment evidence | Team 03 expected | Orders UI | Not registered | Open |
| MAP-WP-ARCH-001-IF-007 | Accepted order to compute request and result | Teams 03 / 02 boundary | Platform order / AI Compute | Not registered | Open |
| MAP-WP-ARCH-001-IF-008 | Delivery manifest, storage reference, authorization and download | Team 03 expected | Orders & Deliveries UI | Not registered | Open |
| MAP-WP-ARCH-001-IF-009 | Wallet balance/address/transaction submission/finality | Team 04 expected | Blockchain & Wallet UI | Not registered | Open |
| MAP-WP-ARCH-001-IF-010 | Settlement evidence, committee result and chain commitment | Teams 03 / 04 boundary | Settlement / Verification / Chain | Not registered | Open |
| MAP-WP-ARCH-001-IF-011 | Validator registration, stake, consensus and reward history | Team 04 expected | Validator Center UI | Not registered | Open |
| MAP-WP-ARCH-001-IF-012 | Order/execution/delivery/transaction/verification notifications | Domain owner unassigned | Shared application shell | Not registered | Open |

## Required shape of a real contract

A future real contract must identify:
1. canonical Contract ID and accountable owner;
2. Provider Task/component and Consumer Task/component;
3. contract version and compatibility policy;
4. request/response, event or message schema and field ownership;
5. authentication/authorization boundary;
6. success, validation, authorization and partial-failure semantics;
7. timeout, retry, cancellation and idempotency behavior;
8. freshness, ordering, correlation and consistency behavior;
9. source artifact and test/acceptance evidence;
10. Graph dependency only if the consumer cannot be accepted without the provider's output or contract.

## Dependency relationship semantics

Runtime calls, data dependencies, build/module imports, deployment dependencies, event relationships and Task prerequisites are distinct relation types. Only true direct Task prerequisites belong in dependency-graph.json, whose nodes remain exactly id, depends_on and status. An unregistered interface is not a valid reason to invent a Graph edge.

## Contract conclusion

ACC-003 and PM-T02 remain issue_found. The absence of concrete contract artifacts is visible, not hidden by placeholder schemas. Affected implementation work must obtain owner-backed contracts before relying on these boundaries.

## Evidence

Historical Task Status snapshot at main e0e3cbed1a713b0e9696aa586fd0d5e21d103cca; original Task Base Graph and Catalog; this current contract-boundary partition; FE-T02 and QA-T02 role Work Logs.
