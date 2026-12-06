# Decisions, risks and open questions

- **Map element / partition:** MAP-DEC-001
- **Map update:** MAP-WP-ARCH-001-001
- **Task:** WP-ARCH-001 — Product architecture boundaries and shared contracts
- **Revision:** baseline map revision 1
- **Evidence scope:** main 17da7e9bdbd33f7db1b7f249bcbed7056690ec33; task working revision 6cec3513f713d73fd8ea3dc0af3e4f0e65a0bacf
- **Current-state summary:** repository inspection found no application source/project/solution or executable product artifact in the main tree; product capabilities below are source-defined unless explicitly labelled otherwise.
- **Status vocabulary:** verified_implemented, source_defined, approved_planned, proposed_unapproved, inferred_unverified, unknown, conflict.

## 1. Decision register semantics

A source-defined product requirement is not the same as an approved technical design. This register distinguishes explicit source requirements, proposals and unresolved choices. No decision is marked approved merely because a Task exists, an option is familiar or one implementation would be convenient.

## 2. Open decisions and evidence owners

| Decision ID | Decision / question | Current status | Accountable Task / owner | Evidence needed before resolution |
|---|---|---|---|---|
| MAP-DEC-001 | Windows UI/runtime technology, product target and installer | open; explicit owner approval required | WP-ARCH-020 | Compare supported Windows frameworks/runtimes, licensing, maintenance, build/test/publish/install/smoke evidence; owner decision record |
| MAP-DEC-002 | Local and distributed model runtime(s), supported model formats and quantization | open | WP-AI-LOCAL-001 / WP-MODEL-001 | Compatibility matrix, supported model versions, real runtime spike and benchmarks |
| MAP-DEC-003 | Per-model/version licence, weights/code terms and redistribution permission | version-specific review required | WP-MODEL-001 | Official source and exact version terms; separate weights, code, commercial use and distributed-weight permission |
| MAP-DEC-004 | Minimum executable stage/partition granularity; model-family support | open | WP-NET-CREATE-001 | Model-specific partition proof and runtime benchmark; preserve Pipeline Parallelism |
| MAP-DEC-005 | Whether Tensor Parallelism is ever supported in addition to the base Pipeline Parallelism | future/open question | WP-ARCH-004 / relevant future Task | Separate model/runtime feasibility, communication cost and owner approval |
| MAP-DEC-006 | Network maximum size, simultaneous memberships and admission rules | open | WP-NET-JOIN-001 / WP-NET-CREATE-001 | Capacity, abuse, admission and resource-allocation evidence |
| MAP-DEC-007 | Compute-network discovery/registry topology (distributed versus centralized initial registry) | open | WP-MARKET-001 / WP-NET-JOIN-001 | Trade-off and availability/security analysis; owner decision if policy-affecting |
| MAP-DEC-008 | Coordinator/control-plane placement, management-state replication and recovery authority | open | WP-NET-CREATE-001 / WP-NET-OPS-001 | Failure/recovery design, backup proof and multi-owner operational review |
| MAP-DEC-009 | Peer protocol, authentication handshake, transport and compatibility versions | open | WP-ARCH-015–017 / WP-CHAIN-003 / WP-SECURITY-001 | Versioned contract, threat model, interoperability tests and recovery semantics |
| MAP-DEC-010 | Blockchain consensus mechanism, finality, peer network and emergency governance | open; owner decision required | WP-CHAIN-001 / WP-ARCH-020? No: chain decision belongs WP-CHAIN-001 | Threat model, alternatives, performance/security/economic analysis and explicit decision record |
| MAP-DEC-011 | Wallet custody, key generation, storage, signing, backup, recovery and separation from node roles | open; blocking for wallet production use | WP-WALLET-001 / WP-IDENTITY-001 | Threat model, custody alternatives, recovery tests, role/key separation and owner approval |
| MAP-DEC-012 | Native-coin initial supply/base reward, transaction fees, treasury/platform fee and exchange policy | open / source proposals remain proposals | WP-CHAIN-001 / WP-PROTOCOL-REWARDS-001 / WP-REWARD-001 | Economic simulation, accounting conservation, legal/tax review and owner decision |
| MAP-DEC-013 | Selection/randomness and independence proof for two verification committees | open | WP-VERIFY-NODES-001 | Verifiable selection protocol, Sybil resistance, conflict handling and 200 independent eligible-node capacity evidence |
| MAP-DEC-014 | External-payment reviewer authority, FX source/expiry, refunds and escrow treatment | open | WP-ORDER-001 | Provider/legal requirements, evidence controls, immutable accepted terms and failure/reversal tests |
| MAP-DEC-015 | Private storage provider, access control, retention, deletion and recovery | open | WP-DELIVERY-001 / WP-SECURITY-001 | Data-flow threat model, access/revocation tests, retention and restore evidence |
| MAP-DEC-016 | Numeric performance, availability, latency, recovery and scale objectives | unknown / not approved | WP-ARCH-018 / WP-ARCH-019 | Repeatable benchmarks and owner-approved targets |
| MAP-DEC-017 | Legal, regulatory, open-source distribution and mainnet readiness gate | open | WP-MAINNET-READINESS-001 | Jurisdictional legal/security/economic review, risk acceptance and go/no-go/rollback evidence |

## 3. Proposal and non-decision register

- The source includes examples and proposals for models and licences; they do not automatically approve every version or model family.
- The 20-year decreasing protocol reward schedule is described as a proposed model; base reward and economic parameters are not thereby finalized.
- A distributed provider registry is an architectural option; centralization consequences must be assessed before choosing.
- Advanced confidential-compute techniques are future considerations, not implemented controls.
- No numeric SLO, network capacity, model size, throughput or latency estimate is introduced in this map.

## 4. Principal risks

1. Network latency and heterogeneous hardware may make distributed Pipeline Parallelism slower or unreliable without benchmark-driven scheduling.
2. Node loss and owner-device concentration may interrupt execution or network management unless recovery is tested.
3. Intermediate model data may be visible to processing peers; encryption in transit is not proof of confidentiality at the compute endpoint.
4. Model distribution may violate version-specific licence or redistribution terms if provenance checks are incomplete.
5. A single physical machine may host several roles; privilege/identity/key separation is a critical invariant.
6. Private storage can become a central dependency and must be designed with per-order access and recovery evidence.
7. The two-committee requirement may be unavailable in small networks; capacity failure must remain Pending Verification.
8. Consensus, custody, tokenomics, payments and legal decisions can create critical risks if treated as approved without evidence.

## 5. Decision closure rule

Each decision requires evidence, owner/responsible role, options, constraints, consequences, status, approval record and downstream affected Tasks before it may be considered resolved. WP-ARCH-001 does not close these decisions; it preserves them for their designated Tasks.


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

- Production/task-decomposition/main-document.md §§1–2, lines 54–93; §14, lines 642–683; §17, lines 871–913; §29, lines 1704–1725; §32, lines 1818–1853.
- Explicit unresolved decisions and proposals: §31, lines 1745–1817; supporting proposals/constraints in §§4–5, 221–289; §§9–13, 424–641; §§15–28, 684–1703.
- Product source blob SHA: 5253d29bd2f70043719777d6335200b498c81ffb.
- Task catalog blob SHA: 34a8805d87fc47ec4d872f7002f62a33f236413c.
- Dependency graph blob SHA: 2a976a99d0f3d7ff369ac6690d012530f57bed09.
- Map update: MAP-WP-ARCH-001-001; Task working revision at mapping activation: 5615f20a12547d571cffb73c56b5e949aece60f2; artifact commit: 5615f20a12547d571cffb73c56b5e949aece60f2.
