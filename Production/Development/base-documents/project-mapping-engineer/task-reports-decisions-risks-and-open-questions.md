# Decisions, Risks and Open Questions — WHITE-P

> Current authority: this file is one of the canonical Project Mapping partitions indexed by `task-reports.md`. Its stable MAP identifiers are documentation references. This partition is the current map view for its subject; no separate project-wide architecture document is required.


## Historical map update MAP-WP-ARCH-001-001 — stable origin identifier retained
- Historical provenance: initial project-wide mapping pass; see the append-only root report.
- Task Base: 01df7fc76be4bb6801b38649033830ee6a94ce48
- Current architecture authority: the twelve canonical Project Mapping partitions indexed by task-reports.md.
- Candidate: 4e56479a31a72becd2c1b6d747f9023b4c841b39

## Decision discipline

A source-defined requirement is not the same as an approved technical choice. Each entry below remains open until the accountable owner provides evidence and an explicit approval. The expected Team is a domain ownership inference, not an already registered Contract owner.

## Open decision register

| Decision ID | Open decision | Expected owner(s) | Evidence needed |
|---|---|---|---|
| MAP-WP-ARCH-001-DEC-001 | Approved personas, user needs and success criteria | Project owner / Team 01 | Approved user groups, needs and measurable outcomes; IA-03 remains issue_found |
| MAP-WP-ARCH-001-DEC-002 | Actual cross-domain Provider/Consumer contracts | Teams 01–04 by interface | Contract IDs, Provider/Consumer Tasks, owners, versions, schemas, errors and tests; FE-T02/QA-T02 remain issue_found |
| MAP-WP-ARCH-001-DEC-003 | Model catalogue, provenance and licence validation | Team 02 / qualified licensing owner | Exact model/version source, licence and permitted-use evidence |
| MAP-WP-ARCH-001-DEC-004 | Local runtime, model format, Windows/GPU compatibility | Team 02 | Technical selection, supported matrix, security review and reproducible tests |
| MAP-WP-ARCH-001-DEC-005 | Pipeline partition manifest, scheduler and stage compatibility | Team 02 | Versioned manifest/schema, stage contract, capacity measurement and recovery tests |
| MAP-WP-ARCH-001-DEC-006 | Compute-node identity, peer authentication, transport and key lifecycle | Team 02 / Safety | Threat review, protocol contract and key lifecycle evidence |
| MAP-WP-ARCH-001-DEC-007 | Compute control-plane topology, redundancy and owner-device recovery | Team 02 / owner | Availability/recovery design, backup ownership and drill |
| MAP-WP-ARCH-001-DEC-008 | Private storage provider, ACL, retention, deletion, scanning and link revocation | Team 03 / privacy owner | Storage contract, authorization tests and approved lifecycle |
| MAP-WP-ARCH-001-DEC-009 | Blockchain protocol, consensus, finality and upgrade/governance | Team 04 / owner | Protocol design, safety analysis, simulation and owner approval |
| MAP-WP-ARCH-001-DEC-010 | Wallet custody, key storage, backup, recovery and signing authority | Team 04 / owner | Self-Custody vs Managed decision, threat model and independent review |
| MAP-WP-ARCH-001-DEC-011 | Native coin supply, issuance, fee/reward allocation and 20-year proposal | Team 04 / economic owner | Tokenomics simulation, issuance model and approval |
| MAP-WP-ARCH-001-DEC-012 | Stake, lock-up, validator eligibility, penalty and unbonding rules | Team 04 | Protocol rules, failure/appeal policy and simulation |
| MAP-WP-ARCH-001-DEC-013 | Committee selection, randomness, ownership independence and conflicts | Team 04 / Team 03 identity evidence / governance | Auditable selection, Sybil analysis and two-committee independence evidence |
| MAP-WP-ARCH-001-DEC-014 | Good/Bad Reputation, Popularity Percentage and No Feedback policy | Team 03 / Team 04 where ledger-side | Exact formulas, rounding and dispute/appeal policy |
| MAP-WP-ARCH-001-DEC-015 | Payment rails, external-payment evidence, fees, FX, escrow and refund rules | Team 03 / owner | Provider contract, jurisdiction and reconciliation |
| MAP-WP-ARCH-001-DEC-016 | Dispute, Frozen, re-review and final-settlement authority | Teams 03 / 04 / owner | State-transition authority, evidence ownership and non-duplication tests |
| MAP-WP-ARCH-001-DEC-017 | Data retention, deletion, privacy jurisdiction and legal obligations | Owner / qualified legal and privacy owners | Jurisdiction-specific analysis and approved policy |
| MAP-WP-ARCH-001-DEC-018 | Numeric latency, throughput, availability, resource and recovery targets | Each owning Team / owner | Representative workloads, test environments and approved thresholds |
| MAP-WP-ARCH-001-DEC-019 | Monitoring, incident command, emergency powers and operational ownership | Each service owner / owner | Named authority, escalation, audit and recovery procedure |

## Risk posture

Safety's High/Critical items are potential architecture risk families, not observed product vulnerabilities. No residual risk is accepted by this map. The risks include intermediate-data visibility, prompt injection, supply-chain compromise, runtime isolation failure, peer spoof/replay, Sybil/collusion, wallet/key compromise, private-file cross-access, public-chain privacy leak, settlement replay/duplicate payout, owner-control-plane loss, DoS/partition/node loss and logs/backups exposure.

Each risk must retain an accountable owner, source/evidence, impact and likelihood uncertainty, proposed controls, implemented-control evidence and residual-risk acceptance where applicable. Do not equate proposed controls with implemented ones.

## Explicit unresolved findings

- IA-03: approved personas and validated user-success evidence are missing.
- FE-T02 and QA-T02: actual Provider/Consumer contracts, owners, versions and schemas are not registered.
- SAF-06: security control effectiveness is not testable without product implementation and runtime.
- ACC-003 remains issue_found because real versioned contracts are absent.
- No product runtime, performance benchmark, platform integration or independent security audit was executed.

## Evidence

Current risk and security view: [security-trust-boundaries-and-privacy](task-reports-security-trust-boundaries-and-privacy.md); quality/operational view: [operations-observability-and-recovery](task-reports-operations-observability-and-recovery.md); decision view: this partition; acceptance limitations: [tests-and-acceptance-evidence](task-reports-tests-and-acceptance-evidence.md). Feasibility, QA, Idea Alignment and Safety Work Logs remain historical evidence. Owner approval is absent; these items remain open.
