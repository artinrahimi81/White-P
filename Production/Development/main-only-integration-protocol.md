# Main-only Four-Team Execution and Integration Protocol

## Source of truth

`Production/Development/dependency-graph.json` remains the only graph and the only authority for Task IDs, direct prerequisites and graph status. `task-catalog.md` remains the only Task catalogue. `team-registry.json` maps each current Task ID prefix to exactly one accountable team. Team assignment, workspace, claimed paths, contracts and integration evidence belong in the Task's `task-status.md`, never in graph nodes. Do not create team subgraphs or duplicate Task state.

The current project-level architecture authority is the Project Mapping root index and its twelve canonical partitions under `Production/Development/base-documents/project-mapping-engineer/`. This distributed map replaces any single project-wide architecture document or central architecture gate Task. Before selecting or executing a Task, inspect the root index and all existing partitions; read the complete partitions relevant to that Task. Domain-specific architecture packages remain ordinary catalogued Tasks. Mapping references do not constitute API contracts: real Provider/Consumer contracts must be owned, versioned and evidenced through the existing Task Status and dependency controls.

## Four teams

1. **Application & User Experience:** `WP-INIT-`, `WP-ARCH-`, `WP-APP-`.
2. **AI & Distributed Computing:** `WP-MODEL-`, `WP-AI-LOCAL-`, `WP-AI-TASK-`, `WP-AI-HISTORY-`, `WP-NET-CREATE-`, `WP-NET-JOIN-`, `WP-NET-OPS-`.
3. **Platform & Marketplace:** `WP-MARKET-`, `WP-ORDER-`, `WP-DELIVERY-`, `WP-FEEDBACK-`, `WP-IDENTITY-`, `WP-REPUTATION-`.
4. **Blockchain & Financial Infrastructure:** `WP-REWARD-`, `WP-CHAIN-`, `WP-WALLET-`, `WP-VALIDATOR-`, `WP-VERIFY-NODES-`, `WP-SETTLEMENT-RECORD-`, `WP-VERIFY-STAGE1-`, `WP-VERIFY-STAGE2-`, `WP-SETTLEMENT-FINAL-`, `WP-PROTOCOL-REWARDS-`, `WP-SECURITY-`, `WP-MAINNET-READINESS-`.

## Concurrency and independent Batch gates

Sequential execution remains the default. A Task is selected sequentially when no other active Task needs to overlap. Controlled parallelism is a separate, owner-authorized scheduling decision that may include multiple Tasks from the same Team; a common graph Wave establishes prerequisite readiness only and never grants concurrency by itself.

The project may have up to four active Tasks globally. There is no per-Team active-Task cap: multiple concurrently active Tasks may belong to the same registered Team or to different Teams. This is permitted only in owner-authorized controlled_parallel mode and only while every active Task remains in one shared graph-derived Wave and passes every prerequisite, path, contract, resource and workspace gate. Active Tasks may belong to one or more independent execution_batch_id values. Every Batch ID is unique and must have exactly one append-only NEW_BATCH Manifest in team-readiness-history.md. The Manifest identifies each selected Task/Team pair and the immutable Base SHA for that Batch. Graph Guard verifies that every active Task is named in exactly one matching Manifest and that the Manifest Base equals the Task's recorded base_main_sha.

The following constraints remain mandatory:

- All concurrently active Tasks, even across independent Batches, must be in the same graph-derived Wave. Each Task's hard and contract/interface prerequisites must be done; every direct prerequisite review must be present and valid.
- Tasks that share one execution_batch_id must share the same exact base_main_sha. Different Batch IDs may have different Base SHAs. Each Task's snapshot_commit_sha, base_main_sha and source_baseline.main_commit_sha remain identical within that Task's immutable snapshot. Never rebase or rewrite an active Task's snapshot because another Batch or PR advanced main.
- Every active Task must explicitly use controlled_parallel, set parallelism_authorized=true and provide non-empty collision/resource evidence. Whenever any additional Task is activated alongside already-active work, including another Task owned by the same Team, the Coordinator must update the scheduling decision of every active Task in one Coordinator control-plane PR, preserving each existing Batch ID, Base SHA, snapshot, workspace, task scope, dependency and historical selection reason. Append the authorization event to readiness history; do not rewrite old history.
- Resolve Task ownership only through this Registry; Team ownership does not limit the number of active Tasks. Every active Task needs its own unique workspace_id, including when several active Tasks belong to the same Team.
- Active Tasks must claim disjoint normalized product paths, avoid all serialized/shared paths, have globally unique contract owners and non-overlapping exclusive resources. A shared contract consumer requires its provider as a direct, validated contract_or_interface_dependency prerequisite. An independent Batch does not bypass a dependency.
- Use four independent Task Coordinator slots, COORD-01 through COORD-04, each owning exactly one Task at a time. Slot assignment is dynamic and Team-independent. The Global Controller performs only short CAS-protected admission/state transitions; it never holds one project-wide Task Lease for the duration of a Task.
- Each slot has its own Task Lease, Attempt, heartbeat, recovery state and PR identity. Expiry or a blocker in one slot must not pause or mutate the other three slots. A Task's Base/Snapshot/Batch and Candidate provenance remain immutable.
- Up to four Task Validation PRs may be open simultaneously, but every PR must belong to a different active Task and one of the four slots. All simultaneously active Tasks and their Task PRs must remain in one graph-derived Wave. Each Task can have only one open/pending integration PR. The four PRs still obey disjoint normalized changed paths, unique contract ownership and non-overlapping exclusive-resource claims.
- Bootstrap, Governance and Recovery are control-plane operations, not Task slots. A maximum of one control-plane PR may be open, and it is exclusive with all Task Validation PRs. A control-plane operation pauses new Task admissions and Task PR creation, but must not take ownership of or rewrite existing Task snapshots.
- The Integration Controller is the only writer of main and allows exactly one active merge at a time. It chooses one current-base PR, validates the exact Head/Base and CI, merges with Squash plus expected_head_sha, then verifies Post-merge CI on the exact returned main SHA. The corresponding Coordinator completion transition must also receive the SHA of that Task's Task Status blob from the exact merged main Commit, move only that slot's Task Status source/blob reference to the verified merge Commit, and remove only the integrated Candidate's paths from its current claims; it must never change the immutable Task Base/Snapshot or another slot. Every remaining open Task PR is immediately marked stale, loses merge-ready CI status, and must be replayed against the new main Tree with the exact Candidate delta, unchanged path set and a fresh exact-Head CI run before it can enter the next merge.
- Only the Senior Engineer role may create Coordinator validation branches/PRs targeting main. Team Candidate commits remain unreferenced and have their own immutable Task Base as their sole parent. Candidate replay never silently rebases or rewrites the Task Snapshot. Shared graph, catalog, registry, tools, tests, workflows, readiness history and base documents remain serialized control-plane paths.

A Batch may not accept new Tasks after one of its members has been integrated; any later work uses a new Batch ID and a new immutable snapshot. A failed or blocked Task blocks only its genuine dependants. Independent Batches continue only while every global concurrency and conflict-control gate remains valid.

If any gate fails, do not start the conflicting Task. Keep it not_started or record the real blocker. Never invent an edge, weaken a dependency or alter an existing active Task's snapshot to increase concurrency.

## Four Task Coordinators, Global Controller and Integration Controller

The lock document on senior-validation/coordinator-lock uses Coordinator Pool Schema 2.0. It has exactly four persistent slot records: COORD-01, COORD-02, COORD-03 and COORD-04. A slot is dynamically assigned to one Task regardless of which registered Team owns that Task; it never owns two Tasks simultaneously. An occupied adoption_required or adoption_blocked slot still consumes capacity, because its Task remains active in the canonical graph. A blocked adoption is not permission to create a replacement Task or overwrite its Task Status.

The Global Controller owns the priority/FIFO admission queue, validates the global four-Task/same-Wave/path/contract/resource/workspace constraints and serializes each lock-document transition with a short compare-and-swap update. The persistent admission_lock must be null between transitions. Do not retain a global lease while a specialist executes, a Candidate is reviewed or a Task PR waits for CI.

Each active slot has its own Task Lease, Attempt, heartbeat and recovery state. The default Lease duration is 30 minutes and the heartbeat interval is 5 minutes. An expired Lease moves only that slot to recovery_required; it never releases itself automatically and never locks another slot. A stale/expired peer Lease must not invalidate another slot's heartbeat, Candidate review or PR processing; the expired slot still consumes capacity and its own _lease check refuses further Task work until explicit recovery. Pool validation therefore permits an expired Lease to remain visible as active temporarily, while every operation on that slot is blocked and its heartbeat transitions it to recovery_required.

Task Lease recovery requires an exact observed Task ID, Task Status Git blob SHA and source Commit SHA equal to the immutable assignment record. Candidate evidence, when present, must provide the exact Candidate SHA and parent parsed from that same Task Status blob; its parent must equal the Task's immutable Base. A recorded validation branch must use the exact Task ID and Lease Attempt name and its live Head SHA must be verified. An open PR must match the Pool's exact PR number, branch, Head and Base, the branch Head must equal the PR Head, and CI must have succeeded for that exact Head/Base against current live main. An absent branch/PR may resume only with explicit negative-existence evidence and exact unchanged Task Status provenance; never infer that a missing PR or branch is safe. If evidence is insufficient or mismatched, keep only that slot blocked and preserve every existing reservation.

A control-plane operation (Bootstrap, Governance or Recovery) has its own exclusive reservation in global_controller.control_operation. It is not a fifth Task Coordinator. It may open at most one control-plane PR and cannot coexist with an open Task Validation PR. A Task PR and a control-plane PR must never be treated as interchangeable.

The control-plane operation has its own 30-minute Lease and five-minute heartbeat. heartbeat_control_operation renews only the exact operation/Lease pair; if expired, it records recovery_required and preserves the reservation and PR identity rather than releasing or recycling the operation. recover_control_operation requires the exact recorded branch name and previously Pool-pinned branch Head, current main equal to the immutable control Base, and exact open-PR inventory. If a control PR is open, its actual number, URL, branch, Head and Base must match the Pool and CI must be successful for that exact Head/Base; if no PR is recorded, the live inventory must confirm zero open Coordinator PRs. A control branch's exact Head must be recorded with record_control_branch_head before creating its Draft PR; record_control_pr rejects a Head that differs from that pinned value.

Once begin_control_merge acquires the only Integration Controller merge slot, the control operation enters merge_in_progress. Its preparation Lease no longer expires while the merge is in flight; only the Integration Controller merge state remains authoritative until the exact merge SHA and Post-merge CI are verified. It then transitions to merged_pending_post_ci and can be released only after exact-main CI success and zero open Coordinator PRs.

The Integration Controller records a merge queue and at most one active_merge. Four Task PRs may be open and under independent review/CI at once; only one merge can be in flight. Once one merge moves main, all other open Task PRs become stale until replay and new CI succeed. The integration queue is retained while an item waits for replay, but an item cannot acquire the merge slot while its PR Base differs from live main or its latest CI does not match the exact Head/Base.

A Task Coordinator may update only its own Production/Development/Tasks/<TASK_ID>/task-status.md in its Task PR. Its team Candidate paths must remain inside that Task's claimed_paths. It may not edit another Task Status, the dependency graph or any other shared/serialized control file. Graph-status finalization and other shared control-plane changes use an exclusive control-plane PR after Task Validation PRs are closed. The project still has a single authoritative dependency graph; four slots do not create four subgraphs or four independent sources of truth.

## GitHub API snapshot team workspaces; coordinator-only validation branches and PRs

The current ChatGPT GitHub Connector execution mode is an immutable, commit-pinned API snapshot, not a local checkout. Registry and Task Status must therefore use:

- `workspace_mode=github_api_snapshot`
- `workspace_provider=github_connector`
- `candidate_transport=github_git_database_api`
- `snapshot_commit_sha=base_main_sha`
- `snapshot_tree_sha=<tree SHA read from that exact commit>`
- `snapshot_captured_at=<timezone-aware UTC timestamp>`
- `main_target_branch=main`
- `branch_created=false`
- `branch_name=null`

Never claim that this is a Git clone, mutable filesystem, terminal, runner or Git Worktree. Do not invoke or assume `git worktree`, a local shell, GitHub CLI, SSH, local credentials or a local test runner. A Scratch or conversation file is not a repository checkout.

### Automatic Coordinator bootstrap when a team prompt is invoked

The Senior Engineer is always the Integration Coordinator. When the project owner invokes any one of the four team prompts, that invocation authorizes the Senior Engineer to perform the coordinator preflight and, when needed, one NEW_BATCH bootstrap for that same run. Do not ask the owner to separately nominate a Coordinator. The team specialist role itself still cannot change graph/control files, create branches or open PRs.

At startup, the Senior Engineer must:
1. Verify the actual GitHub login, repository owner, repository permissions, current `main` SHA, commit/tree metadata and all open PRs.
2. Read the full canonical graph, registry, catalog, Task Status template, Graph Guard, tests, protocol, source, role prompts, task histories and existing `team-readiness-history.md` from the same pinned SHA. Also read the Project Mapping root index and all twelve existing canonical partitions; use these as the current project-level architecture record.
3. Derive readiness and conservative execution waves using the exact algorithm in the checked-in `derive_execution_waves` function. In an API-only session, reproduce that pure algorithm over the fetched graph; do not report that a local function/command was executed. Bootstrap PR CI must independently run Graph Guard on the exact proposed commit.
4. Evaluate all four teams and every direct prerequisite, contract owner/provider, claimed path, serialized resource, role, structural gate and acceptance criterion. Use Registry as the sole team-ownership source.
5. For NEW_BATCH, select only eligible tasks. Sequential mode remains default and selects only the invoking team's next eligible Task; controlled parallel mode is allowed only when owner authorization and all recorded collision/resource/contract gates are satisfied. Never create tasks or weaken dependencies to fill capacity.
6. Create/append the Batch Manifest and readiness record in Production/Development/team-readiness-history.md; create selected Task Status record(s) from Schema 1.4; update selected graph nodes to in_progress; and prepare a Bootstrap control-plane PR using senior-validation/bootstrap/<BATCH_ID>/attempt-NNN. It is Senior Engineer-only, targets main, uses Squash, is the sole open control-plane PR and must not coexist with Task Validation PRs. It must pass exact-Head CI before merge. It records only control-plane Batch/Task initialization, not product completion.
7. After Bootstrap merge, read the actual returned merge SHA and current `main` again. Each Task's `base_main_sha` and immutable API snapshot remain the pre-bootstrap SHA captured in the Manifest; do not silently rebase it. A later Task Candidate must be replayed by the Coordinator onto the then-current `main` before its own validation PR.
8. For EXISTING_BATCH, resume its recorded Task/Batch only. Never generate a new Batch ID or reserve a second version for an existing attempt.

If the Bootstrap PR cannot be created, validated or merged with the available GitHub APIs, stop before task execution. Do not write protected control files directly to `main` as a workaround.

### Reading and changing a team snapshot

Every repository read for a Task must be pinned to the exact `base_main_sha`, never the moving name `main`. Read the source Commit and its Tree first; record full Commit SHA, Tree SHA, graph/catalog/source blob SHAs and capture time. Fetch task inputs, code, configuration, tests and relevant history at that SHA. A later main change does not mutate this snapshot.

Team-owned product files and selected specialist work logs are prepared as a proposed file map in the assistant's execution context. During Bootstrap, the Coordinator creates task-status.md and all ten canonical role work-log paths that are missing, each with a truthful initialization-only note (Task ID, role ID, UTC time, not yet activated; no execution claim). After Bootstrap, a team may claim exact product output paths within `Production/Development/` and only the work-log paths of its selected non-coordinator roles: `Production/Development/Tasks/<TASK_ID>/<selected-role-id>/work-log.md`.

The team may not claim `task-status.md`, another Task's work log, an unselected role's work log, the Senior Engineer work log or any other serialized path. The Senior Engineer alone writes Task Status, graph, catalog, Registry, readiness history and shared base documents.

### Candidate Commit construction — no team branch or PR

After specialist work and path/diff review, construct the Candidate with GitHub Git Database APIs:
1. Create one Blob for each changed UTF-8 text file (use base64 only when actual content bytes are available and verified).
2. Create a Tree based on the Tree of the exact `base_main_sha`, with only claimed path additions/updates/deletions. Preserve existing modes and do not modify unreadable binary, symlink, submodule or permission entries.
3. Create a Commit whose sole parent is exactly `base_main_sha`. Record `patch_commit_sha`, `candidate_parent_sha` and `candidate_tree_sha`.
4. Re-fetch the Candidate Commit and compare `base_main_sha...candidate_sha`. Independently verify Parent, Tree, full changed-path set and exact correspondence to claims.
5. Do not create a Ref, Branch or PR for a team. Do not move `main`. A Candidate Commit object without a Ref is the team's handoff; it is not merged or accepted.

This allows multiple assistants to prepare independent Candidate objects from the same immutable base without shared writable worktrees. Claimed paths, contracts and resources must still be disjoint; default scheduling remains sequential. Distinct snapshot IDs do not prove concurrency safety.

### Test and verification boundary in this ChatGPT session

There is no local shell or local test runner in this execution mode. Do not claim a test command ran locally, and do not mark static reasoning, code review or file inspection as an executed test. Team QA records actual tool-backed checks or `not_executed_environment_limit` with the missing environment and reason.

The Senior Engineer's validation PR triggers GitHub Actions. Only a completed run for the exact latest PR Head (with PR Head SHA, PR Base SHA and tested Merge-Ref SHA checked) counts as PR CI evidence. After merge, independently inspect the push workflow for the exact merge SHA. Required Windows/GPU/network/database/service/runtime checks that the current workflow does not run remain unexecuted and block acceptance when material.

### Coordinator-owned Task Validation PRs and serialized main integration

Only a Task Coordinator running under the Senior Engineer role may create the validation branch for its assigned Task:
- Task validation: senior-validation/<TASK_ID>/attempt-NNN
- Bootstrap: senior-validation/bootstrap/<BATCH_ID>/attempt-NNN
- Governance: senior-validation/governance/<CHANGE_ID>/attempt-NNN

A Task Validation PR contains exactly one Task ID and is owned by exactly one Coordinator slot. Up to four such PRs may be open simultaneously, only for four distinct active Tasks in one shared graph-derived Wave. A Task may never have two open/pending integration PRs. A control-plane PR is exclusive with all Task PRs and has a separate reservation/state record.

For each Task Candidate:
1. Verify the Candidate's exact sole parent, Tree, SHA, complete changed-path set, Role provenance, Task Status source Commit/blob SHA, immutable Task Base/Snapshot, claimed paths and prerequisite/contract/resource evidence.
2. Re-read live main, all four slot records, the Global Controller queue and the actual GitHub open-PR inventory. The active Task and all existing active Tasks must still be in the same graph-derived Wave; the PR must not exceed the four-Task/four-PR capacity.
3. If Candidate parent is not current main, replay only the verified Candidate delta onto the latest main Tree. Preserve all unrelated changes, do not rewrite the Task's immutable Snapshot and do not widen the Candidate's changed-path set.
4. Create only the assigned Task's validation branch from exact current main. The branch commit may contain the replayed Candidate changes plus a Coordinator-owned update to this exact Task's Production/Development/Tasks/<TASK_ID>/task-status.md. It may not change another Task Status, the dependency graph or any other serialized/shared control path. Shared graph status finalization is a separate exclusive control-plane operation after Task Validation PRs are closed.
5. The PR's Candidate paths must be within that Task's exact claims. The optional Coordinator-owned path is limited to that Task's exact task-status.md. The full changed-path set must not overlap any other open Task PR's changed paths. Verify unique Task ID, Coordinator slot, PR number, branch, Head and Base.
6. Create the Task PR as a draft, record its exact PR number/URL/Head/Base and reservation in the Coordinator Pool using a short CAS update, then mark the PR ready for review. The live PR inventory check must compare all open GitHub PRs against the pool's recorded number, branch, Head and Base. No untracked or mismatched Coordinator PR is accepted.
7. Run and inspect CI for the exact latest PR Head and Base, including the tested merge-ref identity. Record the run ID/conclusion against that PR. A green run for an earlier Head or Base is not valid.
8. Add a successful, current-base PR to the Integration Controller queue. The controller admits only one merge at a time and re-reads live main, PR identity and actual open-PR inventory immediately before merge.
9. Merge only through the Pull Request API using merge_method=squash and expected_head_sha=<exact-tested-PR-head>. Record the returned merge SHA, then verify the exact main ref and successful Post-merge CI for that SHA before releasing the active merge slot and consuming the version reservation.
10. After main advances, mark every other open Task PR as requiring revalidation and clear its merge-ready CI evidence. Replay each remaining Candidate delta against current main, preserve the exact Candidate changed-path set, update only its own Task Status, obtain a new PR Head and rerun CI. Do not merge a stale PR.
11. Delete a temporary branch only if an exposed delete-ref action confirms success. Otherwise record CLEANUP_PENDING and the exact branch name. Never claim cleanup succeeded without evidence.


A control PR may be corrected after a failed exact-Head CI without changing its Task/Batch or opening a second PR. The refresh is permitted only as a direct-child commit of the previously Pool-pinned PR Head, with the same unchanged current-main Base, same branch/PR number, a non-empty reason and an observed changed-path set exactly equal to the pre-authorized path allowlist. The Coordinator records the new Head and clears all prior PR CI evidence in one CAS transition before relying on new CI. A stale green result is never reused; a changed Base or a changed path set requires stopping and reconciling, not a blind retry.

The Coordinator Pool's CAS ref update must use the exact observed prior lock-ref SHA and a non-forced fast-forward update. A rejected CAS is a stop-and-re-read event; never retry against a stale lock SHA. No direct write to main, force update, force push, history rewrite or unverified fast-forward is allowed.

## Shared files and agent hand-offs

The serialized paths in team-registry.json are Coordinator-owned. Team claimed_paths must not include graph/catalog/template/registry/protocol, agent prompts, tools, tests, base documents, execution work breakdowns, task workspaces/status control records, source decomposition or GitHub workflows. Every Task Coordinator may update only its own exact Task Status file in that Task's validation PR; this does not authorize a Team specialist to edit Task Status or any Coordinator to edit another Task's record.

Specialists append their own work logs and place exact proposed shared-document reports, notes and mapping deltas there. They do not concurrently edit shared base-documents/** files. The Senior Engineer reviews and appends accepted updates serially on main. Project Mapping Engineer hands over evidence-backed partition deltas; the coordinator applies them.

### Project Mapping ownership and final-stage sequencing

Project Mapping Engineer is the final normal specialist by default. In the default `final_mapping_only` mode, it starts only after all substantive outputs, applicable acceptance criteria and required verification gates are complete and independently evidenced.

A narrowly scoped `primary_owner_authoring_and_mapping` mode is permitted only when the canonical Task Catalog names `project-mapping-engineer` as the Task's primary owner, assigns that role the exact missing substantive output, and that output itself causes the otherwise circular final-mapping readiness condition. The Senior Engineer must record the mode, Catalog evidence, exact output IDs/approved paths, Project Structure gate evidence, dependent acceptance-criterion IDs and all independent pre-activation checks in the existing Task Status role assignment. The label is descriptive prose, not a new schema field or Enum.

In that mode, the one normal Project Mapping activation performs two ordered duties: (1) author only the exact owned output(s) at approved `claimed_paths`; then (2) perform the final mapping/traceability review against the authored artifact and all required evidence. The hard prerequisites, earlier specialist hand-offs, all non-Mapping outputs, independent acceptance criteria, mandatory QA/safety/security checks and tests must still be complete before activation. Only acceptance criteria that directly depend on the missing Mapper-owned output may be evaluated after authorship. This is not permission to bypass a failed check, unrelated blocker, existing-contract revalidation or critical/high risk.

If the Task is creating a previously unregistered baseline, missing contract IDs, versions, schemas or owner decisions may be recorded as explicit open decisions only when no existing registered contract is awaiting revalidation. The Mapper must not invent or imply these facts, and the affected acceptance criteria remain pending/issue_found until evidence and owner decisions exist. Completing the Mapper's one role activation does not mean the Task is accepted or done. The Senior Engineer independently reviews the output and all criteria; the Graph remains `in_progress` (or `blocked` for a genuine blocker) until every required gate passes. Do not reactivate the Mapper: further work requires a separately approved, bounded follow-up Task/change-control entry.


A Contract ID has one authoritative owning Task; two active Tasks cannot own the same ID. Consumption is separate from ownership: one or more Tasks may consume the same already-registered Contract only when each consumer provides its own evidence record naming the same unique provider Task, the provider is graph-done and integrated into main, ownership of that Contract is verified, and the provider is a direct Graph prerequisite whose edge is validated as `contract_or_interface_dependency`. Every consumed Contract ID requires exact provider Task Status blob SHA, provider main-integration Commit SHA and non-empty evidence references. A provider Task that is still active cannot be treated as a completed/integrated provider. A Task cannot both own and consume the same Contract ID. Contract text in an unaccepted work log is not an approved interface.

A team failure blocks only that Task and its actual dependants; independent teams continue only while all batch gates remain valid. Record attempts, conflicts, revalidation and main integration evidence append-only.


## Specialist Activation, Candidate provenance and write authorization

The claimed_paths field is the current write-authorization set, not a list of future Work Logs. A queued role may be listed in the Task execution sequence, but its Work Log must not appear in team_execution.claimed_paths until a separate Coordinator activation transition is merged and its exact-Merge-SHA Post-merge CI succeeds.

Before constructing any NEW Candidate, the Coordinator must verify a successful run of .github/workflows/candidate-activation-gate.yml for that exact active Role and current main Commit. The canonical workflow runs automatically on every push to main, regardless of changed paths. On each such push it inventories every canonical Tasks/*/task-status.md file and validates every currently active normal specialist role; this makes the check common to all four registered Teams and does not depend on the caller having workflow_dispatch access. The automatic job binds each result to the exact event Commit SHA, recomputed Task Status Git blob SHA, immutable base_main_sha, Task ID and Role ID, then invokes the existing candidate_guard.py on the exact checked-out bytes. The Guard independently checks the Git blob SHA, Task ID, base_main_sha, snapshot_commit_sha, source_baseline.main_commit_sha, unique Role record, state=active, normal_activation_count=1 and a supported real execution_mode. A malformed Task Status, multiple active specialist roles, missing exact Blob, mismatched checkout or failed Guard fails the whole automatic gate closed. A verified run with no active specialist roles is a no-op and authorizes no Candidate.

The manual workflow_dispatch interface remains available as a targeted diagnostic/fallback and retains all five exact inputs: Task ID, Role ID, Task Status source Commit SHA, Task Status Git blob SHA and immutable base_main_sha. Manual dispatch does not activate a Role and does not replace the automatic main-push gate. The Coordinator must inspect the completed successful run for the exact main Commit and exact target identities before Candidate construction; a green quality.yml run alone is never a substitute.

A successful Candidate Activation Gate proves only that the requested Role is formally activated in the exact Task Status record. It does not prove that the specialist performed its work, completed its Work Log, satisfied QA or acceptance criteria, or produced a correct Candidate. Those remain separate Coordinator diff, evidence, replay and CI checks. The workflow run ID, attempt, workflow Commit SHA, Task Status source Commit SHA, Task Status blob SHA, immutable Task Base SHA, Role ID and Guard exit code must be retained as execution evidence before Candidate construction.

The Gate is distinct from Role Activation Gate: Role Activation is a Coordinator-owned control-plane transition that authorizes a Role to start; Candidate Activation is a read-only execution check after activation and before a new Candidate. A queued role must first be formally activated and merged, with exact-Merge-SHA Post-merge CI, before this workflow can pass. candidate_role_id records which activated specialist authored an existing Candidate. A completed role may be referenced for replay only when that exact Candidate SHA, role ID and pending integration state are already recorded; this is not a new activation or permission to create another Candidate. Once integration is recorded, remove that role's Work Log from the current claimed_paths set.

The Graph Guard validates Candidate role provenance and the current claim set. Coordinator validation must verify the successful automatic Candidate Activation Gate result for the exact main Commit, Task ID, Role ID, Task Status Blob and immutable Base before accepting a new Team Candidate; role prompts and a non-empty path declaration are not substitutes for this gate. A replay of an already-created Candidate does not create a new Candidate and must use the existing Candidate replay gate, not rerun or simulate a new activation.

## Coordinator Pool, independent Task Leases, queue, version reservation and recovery

The authoritative lock document on senior-validation/coordinator-lock is Coordinator Pool Schema 2.0 at Production/Development/coordinator-lock.json. It holds exactly four Task Coordinator slots and one separate Global Controller/Integration Controller state. The previous schema 1.0 single-active_lease queue is legacy-only and must fail closed on schema 2.0; it must never mutate the new pool.

The four slots are COORD-01 through COORD-04. Each has one dynamic Task assignment, one independent Task Lease, zero or one Task Validation PR, append-only completion history and an explicit adoption/recovery state. One expired/blocked slot does not release or mutate another slot. An occupied adoption_required or adoption_blocked slot still consumes capacity until its exact Task Status provenance is verified or its existing Task is safely reconciled.

The Global Controller:
- Keeps a priority/FIFO queue with stable unique request and operation IDs, requester/owner, priority, UTC request timestamp and monotonically increasing sequence.
- Grants admission only when an idle slot exists, capacity remains below four, all active Tasks share one graph-derived Wave and all Task prerequisites, Batch manifests, paths, workspace IDs, contract owners and exclusive resources pass their guards.
- Uses a short CAS-protected lock-ref update only for each state transition. The persistent admission_lock must be null between transitions; no global Lease is held while a Task is executing or waiting for CI.
- Reserves a unique monotonically increasing version per Coordinator/control operation. A retry of the same operation/attempt reuses its reservation; cancelled, reserved or consumed versions are never recycled.
- Treats Bootstrap/Governance/Recovery as one exclusive control-plane operation. It may reserve/open at most one control PR, only when no Task Validation PR is open and no main merge is active. It pauses new admissions and new Task PR creation while active.

Each Task Coordinator has an independent 30-minute Lease and five-minute heartbeat by default. Every Lease has a slot-scoped ID, Task/operation ID, Attempt ID, owner, acquisition, heartbeat and expiry. Expiry is never automatic: only that slot moves to recovery_required. Recovery verifies exact Task Status source Commit/blob, immutable Task Base/Snapshot, any branch and PR identity, actual PR inventory and CI. If evidence is insufficient, keep only that slot blocked and preserve all versions and history.

The Integration Controller has a queue and exactly one active_merge. Up to four Task Validation PRs may be open, but only one merge can be in flight. Before acquiring the merge slot, PR Base must equal live main, exact Head/Base CI must be successful and the PR inventory must match all pool records. After a successful merge and exact-SHA Post-merge CI, every other open Task PR is marked stale and must be replayed/revalidated before the next merge. The merge slot is not released before Post-merge CI succeeds.

Every lock transition is a child Commit of the exact observed lock-ref head. Update senior-validation/coordinator-lock with force=false and expected_sha equal to that head. A rejected CAS requires a fresh read and reconciliation; do not retry stale state.

The Coordinator Guard validates Pool Schema 2.0, four slots, leases, queue order, version reservations, PR uniqueness, Task/slot ownership, shared-Wave/path/contract/resource rules, exclusive control-plane operations, single main merge and contiguous append-only audit history. On pull-request validation events, CI also fetches the complete live open-PR inventory from GitHub and verifies its actual PR number/branch/Head/Base against the lock. The ordinary main push validates the pool schema and the exact main CI workflow without racing a PR-close event.

The executable state-transition library is Production/Development/tools/coordinator_pool.py. The legacy coordinator_queue.py remains only for validating/historically recovering old Schema 1.0 documents; it must refuse Schema 2.0 mutations.


### One-time specialist Role Activation before Candidate construction

Role activation is a separate Coordinator control operation; it is not a Team Candidate and does not create a Task Validation PR. The Senior Engineer may activate exactly one normal specialist for an active Task only when that Task has an unexpired slot Lease, the recorded Task Status source Commit/blob exactly match the slot assignment, the selected role is `queued` with `normal_activation_count=0`, no control operation or Task Validation PR is open, and no main merge is in flight.

Use `reserve_task_role_activation` in `Production/Development/tools/coordinator_pool.py`. It reserves the global exclusive control operation and a unique version, bound to the exact Task ID, Coordinator slot, role ID, Task Status source Commit/blob, role Work Log path and Attempt. The Coordinator branch is `senior-validation/governance/ROLE-ACTIVATION-<TASK_ID>-<ROLE_ID>/attempt-NNN`; only the Senior Engineer creates it. The PR changes exactly two files: that Task's `task-status.md` and the append-only `team-readiness-history.md`. It does not change the Graph, Batch, immutable Task Base/Snapshot, any other Task, product output, specialist Work Log or Candidate SHA.

The Task Status transition must set only the selected role to `active`, `normal_activation_count=1`, and the approved execution mode; keep all unperformed parameter reviews `pending`; set `team_execution.claimed_paths` to include the exact selected role Work Log; update the human-readable lifecycle section; and append one timestamped activation event to readiness history. The Work Log remains its truthful initialization record until the specialist begins its own work after merge and Post-merge CI.

The PR is a Draft until its exact branch Head is pinned with a Pool CAS update and its exact PR number/URL/Head/Base are recorded. Then mark it Ready for Review, verify actual open-PR inventory and exact-Head/Base CI, merge Squash with the expected Head SHA, and verify Post-merge CI on the exact returned main SHA. Call `release_control_operation` with the merged Task Status Blob SHA. That release updates the same Task slot's Task Status source Commit/blob and claims the exact Work Log; it does not release the active Task Coordinator or change its immutable Task Base/Snapshot.

Only after that successful release may the specialist begin its normal one-time work. The required Candidate Activation proof is a successful automatic `push`-triggered run of `.github/workflows/candidate-activation-gate.yml` for the exact current `main` Commit. The Coordinator must verify that the workflow Commit SHA is still the exact current `main` SHA and that the run contains a PASS entry pinning the exact Task ID, Role ID, Task Status Blob SHA and immutable Task Base SHA. The manual `workflow_dispatch` interface is optional and used only for targeted diagnostics/fallback; it is not a prerequisite for Candidate construction. The manual path does not activate a Role and cannot bypass exact-source validation. A green `quality.yml` run alone is not a substitute. Retain the successful Gate Run ID, attempt, workflow Commit SHA, exact Task/Role/Blob/Base pins and Guard result; never invent or reuse a Run ID.

## Semantic Replay and concurrent metadata reconciliation

Replay is not a blind file overwrite and is not equivalent to rerunning the whole Task. Before replay, fetch and pin the exact Base, current main and Candidate Tree/Commit. Compute the Candidate delta as Candidate minus Base; reject every changed path outside that Candidate's claimed_paths.

Use the deterministic offline semantic_replay.py helper on exact exported snapshots before constructing the Coordinator replay Tree:

- Unchanged current-main files are preserved.
- A candidate-only change applies when current main still equals Base for that path.
- Append-only Work Logs and readiness-history files merge only when both sides preserve the exact Base prefix; the current-main suffix is retained first and the Candidate suffix is appended once. Any rewrite/deletion of a prior prefix is a hard conflict.
- Canonical task-status.md records use a three-way merge of their JSON execution records. Independent changed fields and independently appended keyed history/review entries are reconciled; incompatible changes to the same field or delete-versus-edit conflicts stop replay.
- A concurrently changed non-append-only file is never silently resolved. The Coordinator must obtain a scoped decision or stop.
- The helper returns the merged file map; re-fetch each resulting blob and verify exact changed-path set, current-main preservation, Task ID, Base/Snapshot immutability, Candidate role provenance, claim set and hashes before opening the one allowed PR.

The helper is a reconciliation tool, not proof that product behavior is correct. Its regression tests cover independent Task Status edits, append-only suffixes, prefix rewrites, same-field conflicts, unclaimed paths and preservation of unrelated current-main changes.

## Executable Coordinator state transitions

Production/Development/tools/coordinator_queue.py implements enqueue, requester/owner cancellation, priority/FIFO acquisition, idempotent same-attempt retries, version reservation, heartbeat, PR-head tracking, exact-head PR-CI recording, merge recording, post-merge release and explicit expired-lease recovery/abandonment. Each transition validates the resulting lock and writes a proposed JSON document only; it never writes remotely. Apply a proposal as a child commit of the exact observed lock-ref head, then update senior-validation/coordinator-lock with force=false and expected_sha equal to that observed head. A rejected CAS must be reconciled from a fresh read.
