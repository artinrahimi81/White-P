# Security, trust boundaries and privacy

- **Map element / partition:** MAP-SEC-001
- **Map update:** MAP-WP-ARCH-001-001
- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Revision:** baseline map revision 1
- **Evidence scope:** main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33; task working revision 6cec3513f713d73fd8ea3dc0af3e4f0e65a0bacf
- **Current-state summary:** repository inspection found no application source/project/solution or executable product artifact in the main tree; product capabilities below are source-defined unless explicitly labelled otherwise.
- **Status vocabulary:** verified_implemented, source_defined, approved_planned, proposed_unapproved, inferred_unverified, unknown, conflict.

## 1. Security scope

This partition maps assets, actors, privilege boundaries and source-identified risks. It distinguishes source-defined requirements from proposed/unverified controls. No operational control is considered effective merely because it appears in the source or a work log.

## 2. Protected assets

| Asset ID | Asset | Potential impact if compromised | Primary owner domain | Evidence status |
|---|---|---|---|---|
| MAP-SEC-A-001 | Model weights, source provenance and licence metadata | Tampered model, supply-chain compromise, prohibited use/redistribution | Model Catalogue | source_defined |
| MAP-SEC-A-002 | User prompts, customer inputs and intermediate activations | Confidentiality/privacy leakage across participating nodes | Customer / AI Compute | source_defined |
| MAP-SEC-A-003 | Compute network identity, owner state and membership | Unauthorized node admission/control, loss of network recovery | Network Management / Identity | source_defined |
| MAP-SEC-A-004 | Node identity, privileges, aliases and resource telemetry | Spoofing, privilege escalation, Sybil or misleading attribution | Identity / Network Ops | source_defined |
| MAP-SEC-A-005 | Order terms, payments and settlement evidence | Financial fraud, replay, inconsistent settlement or dispute evidence | Order / Settlement | source_defined |
| MAP-SEC-A-006 | Private delivery files and download authorization | Unauthorized disclosure or tampering of customer files | Delivery Storage | source_defined |
| MAP-SEC-A-007 | Wallet keys, validator credentials and role credentials | Asset theft, unauthorized signing or governance/role abuse | Wallet / Identity | source_defined |
| MAP-SEC-A-008 | Verification votes, signatures and record hashes | Collusion, forged audit or acceptance of modified records | Task Verification | source_defined |
| MAP-SEC-A-009 | Blockchain ledger and consensus state | Double spending, invalid ledger state or loss of finality | Blockchain Core | source_defined |

## 3. Trust boundaries and flows

1. Windows UI ↔ local model runtime: local user permissions and model file/runtime boundary.
2. Owner/control plane ↔ distributed compute peers: node admission, stage assignment, management commands and telemetry.
3. Compute node N ↔ node N+1: intermediate model data crosses machine and network boundaries; encryption in transit alone does not hide plaintext from a processing node.
4. Model repository ↔ application: untrusted downloaded artifacts must be checked against exact source/version, integrity and licence.
5. Provider ↔ private object storage ↔ customer: private file upload/download and per-order authorization.
6. Order/payment services ↔ external payment/FX providers: external evidence and conversion input.
7. AI Compute/business domains ↔ Blockchain Network: order/reward/settlement transactions and evidence; exact protocol boundary is unapproved.
8. User wallet ↔ signing/key boundary: private key lifecycle, backup and recovery.
9. Verification committee ↔ settlement record: committee identity, conflicts, signatures and exact record-version hashes.

## 4. Role separation and privilege boundaries

- Compute Node: executes assigned AI model stage.
- Blockchain Full Node: verifies protocol transactions and maintains ledger state.
- Blockchain Validator: participates in consensus duties.
- AI Task Verification Node: reviews order/settlement evidence and signs a verification decision.
- Network Owner: administers compute network state and node membership.
- Provider/Customer: distinct business permissions on services, orders and delivery.
A single machine may host multiple roles, but their identities, credentials, permissions, stake, keys, rewards and penalties must remain separate. Alias is not authority.

## 5. Source-defined controls and unverified control proposals

| Control / requirement | Source reference | State |
|---|---|---|
| Official model sources and exact version/integrity/licence review | §§2, 4 | source_defined |
| Verified node identity and role separation | §§10, 14, 17 | source_defined |
| Encrypt communications; prevent replay/tampering; sandbox untrusted workloads | §28 | source_defined requirement; not evidenced implemented |
| Minimize sensitive customer inputs and explain distributed processing exposure | §28 | source_defined |
| Do not execute arbitrary code supplied by peers | §28 | source_defined |
| Protect and back up critical management information | §29 | source_defined |
| Private delivery storage, per-order/customer access, file validation, hash and security scanning | §21 | source_defined |
| Committee independence, conflict checks, auditable selection and signed votes | §§19, 24–25 | source_defined |
| Key separation, custody, backup/recovery and rotation | §§15, 17, 28, 31 | requirements/open choices; implementation unknown |
| Detailed incident response, retention, privacy deletion, confidential computing | §28 and dedicated security tasks | proposed_unapproved / unknown |

## 6. Threat and residual-risk register

- Compromised/hostile compute peer could inspect or alter intermediate activations or return incorrect outputs.
- Network partition, replay or stale messages could create inconsistent stage execution or duplicate work.
- Owner-device concentration could make the network management plane unavailable or unrecoverable.
- Malicious or tampered model packages could compromise local or distributed execution.
- Weak identity separation could enable Sybil identities or unintended privilege sharing.
- Delivery storage misconfiguration could expose private customer files.
- Compromised keys could authorize fraudulent chain/validator/settlement actions.
- Committee collusion, identity concentration or selection bias could undermine two-stage verification.

Likelihood/severity scores are not fabricated here. Safety Engineer's task review is a source-based risk inventory, not evidence that any control works. Detailed threat modelling and validation belong to WP-SECURITY-001 and its child tasks.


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

- Production/task-decomposition/main-document.md §14, lines 642–683; §17, lines 871–913; §29, lines 1704–1725.
- Security and trust context: §2, lines 78–93; §19, lines 991–1035; §21, lines 1143–1202; §28, lines 1642–1703.
- Product source blob SHA: 5253d29bd2f70043719777d6335200b498c81ffb.
- Task catalog blob SHA: 34a8805d87fc47ec4d872f7002f62a33f236413c.
- Dependency graph blob SHA: 2a976a99d0f3d7ff369ac6690d012530f57bed09.
- Map update: MAP-WP-ARCH-001-001; Task working revision at mapping activation: 5615f20a12547d571cffb73c56b5e949aece60f2; artifact commit: 5615f20a12547d571cffb73c56b5e949aece60f2.
