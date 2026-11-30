# Security, Trust Boundaries and Privacy — WHITE-P

> Current authority: this file is one of the canonical Project Mapping partitions indexed by `task-reports.md`. Its stable MAP identifiers are documentation references. This partition is the current map view for its subject; no separate project-wide architecture document is required.


## Historical map update MAP-WP-ARCH-001-001 — stable origin identifier retained
- Historical provenance: initial project-wide mapping pass; see the append-only root report.
- Task Base: 01df7fc76be4bb6801b38649033830ee6a94ce48
- Current architecture authority: the twelve canonical Project Mapping partitions indexed by task-reports.md.
- Candidate: 4e56479a31a72becd2c1b6d747f9023b4c841b39

## Security posture

This is an architecture-level risk and trust-boundary map. It is not a security certification, penetration test, deployed vulnerability report or risk acceptance. The Safety Engineer's SAF-06 remains issue_found because no product implementation or security-test target was present.

## Trust boundary register

| Boundary | Protected asset / data | Main concern | Expected owner |
|---|---|---|---|
| Desktop ↔ Windows OS | Files, model files, processes, GPU/driver and settings | Least privilege and local isolation | Team 01 / Team 02 |
| Model supply ↔ local runtime | Weights, versions, provenance, licences | Malicious or unauthorized artifacts | Team 02 |
| Provider template ↔ customer input | Instructions and customer values | Prompt-injection and authority confusion | Team 03 / Team 02 |
| Network Owner ↔ member nodes | Settings, prompts, manifests and assignments | Owner privilege misuse / identity spoofing | Team 02 |
| Compute peer ↔ compute peer | Stage data, outputs and checkpoints | Impersonation, replay, tampering, plaintext visibility | Team 02 |
| App/runtime ↔ private storage | Files, manifests and order/customer links | Cross-customer access, link leakage, retention | Team 03 |
| Application ↔ wallet | Keys, backups, transaction intent | Unauthorized signing and custody ambiguity | Team 04 / owner |
| AI Compute ↔ Blockchain | Role identity, reward/verification references | Authority and consistency conflation | Teams 02–04 |
| Settlement ↔ committees | Private order evidence, signatures and votes | Collusion, Sybil, replay and false quorum | Teams 03 / 04 |
| Operations ↔ logs/backups | Secrets, customer data and incident evidence | Excessive collection and unauthorized access | Each domain owner |

## Potential risk register

| Risk ID | Scenario | Potential impact | Required decision/evidence |
|---|---|---|---|
| MAP-WP-ARCH-001-RSK-001 | A compute node sees intermediate plaintext for its assigned stage | Sensitive workload exposure | Data minimization, disclosure and confidential-compute decision |
| MAP-WP-ARCH-001-RSK-002 | Untrusted customer value changes instruction authority | Prompt injection / misuse | Separate templates and values; adversarial tests |
| MAP-WP-ARCH-001-RSK-003 | Malicious model or dependency enters runtime | Supply-chain compromise | Exact version provenance, licence and integrity validation |
| MAP-WP-ARCH-001-RSK-004 | Untrusted workload escapes runtime isolation | Potential critical impact | Least privilege, measurable isolation and independent tests |
| MAP-WP-ARCH-001-RSK-005 | Peer impersonation/replay or stage-result tampering | Execution integrity failure | Authenticated peers, context binding, anti-replay and key lifecycle |
| MAP-WP-ARCH-001-RSK-006 | Sybil identities or committee collusion | False verification outcome | Ownership/independence evidence, conflict checks and auditable selection |
| MAP-WP-ARCH-001-RSK-007 | Wallet key compromise or authority conflation | Potential critical financial impact | Custody, separate keys, backup/recovery and signing review |
| MAP-WP-ARCH-001-RSK-008 | Private file/customer data accessed without authorization | High privacy impact | Server-side authorization, revocable access, audit and retention |
| MAP-WP-ARCH-001-RSK-009 | Private customer content enters public chain data | Potentially irreversible exposure | Strict public/private field allowlist |
| MAP-WP-ARCH-001-RSK-010 | Settlement replay or duplicate payout | Potential critical financial impact | Exact-record signing, idempotency and reconciliation |
| MAP-WP-ARCH-001-RSK-011 | Owner/control-plane loss | Availability and recovery risk | Protected backups and recovery drills |
| MAP-WP-ARCH-001-RSK-012 | DoS, partition or node loss stalls pipeline | Availability/integrity risk | Checkpoints, safe hold/fail states and capacity limits |
| MAP-WP-ARCH-001-RSK-013 | Logs/backups expose secrets or customer data | Privacy/security exposure | Collection minimization, redaction and restricted access |
| MAP-WP-ARCH-001-RSK-014 | Legal, retention, custody or licensing decision remains unknown | Unquantified legal/operational risk | Qualified owner decision and approval evidence |

These are potential architecture risk families, not observed vulnerabilities. No residual risk is accepted by this map. The Safety Work Log's High/Critical labels describe potential impact, not measured probability.

## Privacy invariants

- Transport encryption alone does not hide plaintext from a compute node processing its stage.
- Private prompts, customer data, files and download links do not belong in public-chain payloads.
- Hidden URLs are not authorization; the responsible service must authorize the user/order.
- Private keys and recovery secrets must not appear in ordinary logs or user-support workflows.
- Retention periods are not invented. Deletion, replicas, caches, backups and legal hold require an owner decision.

## Verification status

No product security control was verified implemented or tested. Windows sandboxing, peer authentication/replay, storage ACL, key compromise, committee independence, Sybil resistance, settlement replay and incident recovery remain not executed in this environment. SAF-06 remains issue_found.

## Evidence

Safety Work Log Blob db69773e0f9b19d2a284c2f00a5db94d66c5b267; this current security/trust-boundary partition; source §§5–6, 9–11, 14–17, 21–29.
