# Domain Model, Data and Persistence — WHITE-P

> Current authority: this file is one of the canonical Project Mapping partitions indexed by `task-reports.md`. Its stable MAP identifiers are documentation references. This partition is the current map view for its subject; no separate project-wide architecture document is required.


## Historical map update MAP-WP-ARCH-001-001 — stable origin identifier retained
- Historical provenance: initial project-wide mapping pass; see the append-only root report.
- Task Base: 01df7fc76be4bb6801b38649033830ee6a94ce48
- Current architecture authority: the twelve canonical Project Mapping partitions indexed by task-reports.md.
- Candidate: 4e56479a31a72becd2c1b6d747f9023b4c841b39

## Data model status

The source describes domain concepts and relationships, but this conceptual map does not establish database tables, ORM entities, wire schemas, migration files, field-level API payloads or an authoritative data store. The following registry is conceptual and source-derived.

## Conceptual entity catalogue

| Map ID | Concept | Important relationships | Expected owner / actual schema |
|---|---|---|---|
| MAP-WP-ARCH-001-DAT-001 | User / Account | Customer, Provider and Network Owner roles | Team 03 expected; schema unknown |
| MAP-WP-ARCH-001-DAT-002 | Model / Model Version | Weights, metadata, runtime compatibility, licence and provenance | Team 02 expected; schema unknown |
| MAP-WP-ARCH-001-DAT-003 | Compute Network | Owner/configuration, members, node identities and partition mapping | Team 02 expected; schema unknown |
| MAP-WP-ARCH-001-DAT-004 | Compute Node / Node Role | Network participation, capability, identity and lifecycle | Team 02 expected; schema unknown |
| MAP-WP-ARCH-001-DAT-005 | Model Partition / Pipeline Stage | Ordered layers/blocks, assigned node and stage handoff | Team 02 expected; schema unknown |
| MAP-WP-ARCH-001-DAT-006 | Defined Task / Service | Provider-defined parameters, category and prompt/template | Team 03 expected; schema unknown |
| MAP-WP-ARCH-001-DAT-007 | Order | Customer request, provider service, payment, execution, delivery and feedback | Team 03 expected; schema unknown |
| MAP-WP-ARCH-001-DAT-008 | Payment / Escrow Reference | Amount/asset, payment evidence and order settlement | Team 03 expected; chain-specific part Team 04 |
| MAP-WP-ARCH-001-DAT-009 | Delivery / File Manifest | File name, hash, size, scan state and private storage reference | Team 03 expected; schema unknown |
| MAP-WP-ARCH-001-DAT-010 | Customer Feedback | Satisfied, Not Satisfied or No Feedback | Team 03 expected; schema unknown |
| MAP-WP-ARCH-001-DAT-011 | Reputation Record | Good/Bad allocation, locks and release state | Cross-domain ownership unresolved |
| MAP-WP-ARCH-001-DAT-012 | Wallet / Transaction | Address, asset, balances, signed transaction and history | Team 04 expected; schema unknown |
| MAP-WP-ARCH-001-DAT-013 | Validator / Stake Record | Validator identity, keys, eligibility, stake and rewards | Team 04 expected; schema unknown |
| MAP-WP-ARCH-001-DAT-014 | Committee / Verification Vote | Eligible set, conflict checks, votes, evidence hashes and signatures | Team 04 expected; schema unknown |
| MAP-WP-ARCH-001-DAT-015 | Project Settlement Record | Order/payment/delivery/feedback/committee/reward/finality evidence | Team 03 / Team 04 boundary unresolved |

## Information classes and data boundaries

| Information class | Examples | Required boundary |
|---|---|---|
| Public product metadata | Approved model/service descriptions and categories | Publication and provenance rules required |
| Account/identity | Account identifiers, role links and permissions | Access-controlled identity domain |
| Prompts and customer inputs | Provider instructions and customer values | Keep instruction authority separate; minimize exposure |
| Intermediate inference data | Pipeline-stage input/output | A participating stage may see plaintext it processes; disclose this |
| Model files/provenance | Weights, version, licence and source | Exact source/version and permitted use need validation |
| Private deliverables | File contents, manifests and storage reference | Private storage and server-side authorization required |
| Wallet/key material | Private keys and recovery material | Protected wallet boundary; never ordinary logs |
| Financial/settlement evidence | Payment refs, hashes, votes and finality | Full record private; only approved commitments may be public |
| Operational evidence | Logs, telemetry, backups and incidents | Minimize and redact sensitive fields |

## Persistence ownership rules to be resolved by downstream owners

Before an implementation relies on a data concept, the owning Task must define:
- authoritative writer/readers and source of truth;
- stable identifiers, versioning and field ownership;
- sensitivity classification and access rights;
- consistency, freshness and conflict resolution;
- history/event requirements;
- retention, deletion, backup and recovery;
- migration and compatibility behavior;
- auditability and verification evidence.

A shared physical store must not be interpreted as shared domain ownership. No database or persistence technology is selected by this conceptual map.

## Privacy invariants

Private prompts, customer data, files, download URLs, private keys and recovery secrets must not be placed in public-chain payloads. Transport encryption does not conceal plaintext from a compute node that processes it. Hidden URLs alone are not authorization.

## Evidence and limits

This partition; [Security, Trust Boundaries and Privacy](task-reports-security-trust-boundaries-and-privacy.md); authoritative source §§9–11, 14–17, 21–29. No database, migration, schema or persistence implementation was present in the inspected Tree. All entities remain conceptual source-defined items, not verified persistence objects.
