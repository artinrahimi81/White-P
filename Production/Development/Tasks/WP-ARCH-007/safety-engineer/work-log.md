# Work Log — WP-ARCH-007 — safety-engineer

- State: queued; no normal activation has occurred.
- Assigned base-document destination: Production/Development/base-documents/safety-engineer/.
- Assigned scope: review actor/principal classes, operator-versus-node distinction, human-account-versus-node-identity boundary, co-hosted role separation, lifecycle exit/revocation risks and residual decisions.
- Fixed checks: SAF-01 through SAF-07; task-specific checks SAF-T01 and SAF-T02 are pending.
- Required sources: task-status.md, this work log, safety-engineer prompt, Safety Engineer overall-vision.md and task-reports.md, actor catalogue and source §§1.2, 14.3 and 17.
- Sequence: second specialist, after Project Structure gate; Project Mapping is the final normal specialist activation.

## Normal activation — Safety Engineer — 2026-12-08

- Normal activation_count: 1.
- Execution mode: one sequential role-scoped pass by the same assistant; not an independent autonomous agent.
- Main snapshot inspected: fdefdbb20e45e5f10cca8292be985e5f1aa1a94a.
- Assigned base-document destination: Production/Development/base-documents/safety-engineer/.
- Read/reviewed: task-status.md; this role Work Log; agents/safety-engineer.md; all five overall-vision baselines (design, project-mapping, project-structure, safety and UX); Safety Engineer task-reports.md; the actor catalogue; source §§1.2, 2, 9.3, 12–14, 17, 29 and 32; and WP-ARCH-001 component/ownership baseline.
- Scope: identity/principal separation, operator-vs-node ownership, co-hosted roles, trust boundaries, lifecycle/exit risks and unresolved security decisions.

### Assets, actors and trust boundaries

- Human/organization account principals and session/account recovery material.
- Network ownership and membership state; coordinator/service identity and configuration authority.
- Compute-node identity, host/operator relationship, model stage assignments and intermediate activations.
- Model source/publisher provenance, exact revision metadata, model artifacts and licence evidence.
- Blockchain full-node state and peer messages; validator protocol identity and consensus authority.
- AI Task Verification identity, order/payment/delivery/feedback/reputation/reward evidence and signed review results.
- Private delivery files, object-storage access credentials and customer/provider data.
- Settlement references, wallet-facing authorization, stake/collateral and reward/penalty accounting.

Trust boundaries are human account ↔ business role; operator ↔ machine/node; desktop ↔ management/control plane; compute node ↔ other compute nodes; publisher/source registry ↔ retrieved model artifacts; private storage ↔ authorized recipients; and AI Task Verification ↔ Blockchain consensus/ledger. They remain distinct even if a single physical host runs several processes.

### Threat scenarios and separate likelihood / impact assessment

| Scenario | Likelihood | Potential impact | Evidence-based assessment |
|---|---|---|---|
| Human account credential reused as a node or protocol identity | Unassessed; no credential implementation exists to measure | High — account compromise could cross into compute or ledger authority | The catalogue prohibits identity equivalence; credential design remains open |
| Operator identity conflated with a node identity | Unassessed | High — ownership changes or operator compromise could leave an orphaned or misattributed node active | Operator and machine identities are separate conceptual principals |
| One host co-locates Compute Node, Full Node, Validator or Task Verifier roles and their credentials/permissions are merged | Unassessed | High — cross-role privilege escalation and false independence | Source permits physical co-location but requires role identities, eligibility, stake, rewards and penalties to remain separate |
| Former member/operator or compromised node retains stale credentials after removal, transfer or quarantine | Unassessed | High — unauthorized node participation or continued protocol signing | Lifecycle exit/revocation triggers and recovery are not defined by the source |
| Multiple node identities on one host are counted as independent participants | Unassessed | High — Sybil/collusion assumptions or committee independence may be invalid | Host correlation and Sybil-resistance policy remain open |
| Publisher/source identity is treated as blanket approval of all revisions or uses | Unassessed | High — malicious or mislicensed model artifacts may enter execution/distribution | Provenance, integrity and licence eligibility must be version- and context-specific |
| Verifier identity or committee authority is confused with model execution or blockchain consensus | Unassessed | High — incorrect settlement/reputation decisions or invalid trust claims | Source §§14.3 and 17 distinguish the three functions |
| Private-storage operator access or credentials are conflated with user/operator accounts | Unassessed | High — private delivery/customer data exposure or unauthorized persistence | Storage provider, access revocation, retention and key ownership remain open |

Likelihood is deliberately **unassessed**, not low: the repository snapshot has no runtime identity implementation, telemetry, threat frequency or deployed topology from which to estimate it. Potential impact is assessed separately at the logical consequence level.

### Proposed preventive, detection and recovery requirements (not implemented controls)

- Keep separate principal, operator, machine, service and protocol-role identifiers and credentials; enforce least-privilege role grants.
- Bind each node/service/protocol identity to its own lifecycle and accountable owner; do not derive it from a human account key.
- Record explicit host co-location so threat analysis and any later committee-independence rule can account for correlated machines.
- Define admission, suspension, revocation, transfer, rotation and retirement workflows before runtime implementation.
- Audit role grants, identity issuance/revocation, node enrollment and signed protocol actions; detect stale identities, unexpected role changes and cross-role credential reuse.
- On suspected compromise, isolate/quarantine the affected host or service, revoke affected role credentials individually, preserve audit evidence, assess signatures/events created during the exposure window, and restore only through an approved re-enrolment/recovery procedure.
- Keep model publisher provenance, artifact integrity and licence eligibility as independent gates; keep private storage authorization and retention separate from public ledger records.

These are design requirements and proposed controls only. No source code, deployed control, security test or operational recovery drill was observed or executed.

### Residual decisions and handoff

- Account and organization principal model; identity provider and delegated authority.
- Node/service/protocol credential issuance, algorithm, trust root, attestation, key storage, rotation, custody and recovery.
- Role-grant policy, admission criteria, offboarding/revocation timing and owner succession.
- Sybil resistance and host-correlation handling.
- Validator selection, consensus protocol, stake/collateral/slashing and finality.
- Task-verifier eligibility, selection, committee independence, quorum, conflict handling and signature contract.
- External storage provider, data jurisdiction, retention and deletion proof.

Result: SAF-01 through SAF-07 and SAF-T01/SAF-T02 are passed for the documentation review. This pass does not mean any preventive control is implemented or effective. The role is completed and must not be reactivated normally. Project Mapping remains the final normal specialist activation.
