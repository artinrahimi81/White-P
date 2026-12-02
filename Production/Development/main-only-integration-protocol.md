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
- Keep the existing global Coordinator integration lock: at most one open Coordinator PR at a time. Only the Senior Engineer creates Bootstrap, Task-validation and governance branches/PRs targeting main. Team Candidate commits remain unreferenced and have their own Batch Task Base as their sole parent. If main has advanced, replay only the exact verified Candidate delta onto current main, then repeat changed-path, contract, ownership, prerequisite and CI checks before one serialized Squash merge.

A Batch may not accept new Tasks after one of its members has been integrated; any later work uses a new Batch ID and a new immutable snapshot. A failed or blocked Task blocks only its genuine dependants. Independent Batches continue only while every global concurrency and conflict-control gate remains valid.

If any gate fails, do not start the conflicting Task. Keep it not_started or record the real blocker. Never invent an edge, weaken a dependency or alter an existing active Task's snapshot to increase concurrency.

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
6. Create/append the Batch Manifest and readiness record in `Production/Development/team-readiness-history.md`; create selected Task Status record(s) from Schema 1.4; update selected graph nodes to `in_progress`; and prepare a Bootstrap Validation PR using `senior-validation/bootstrap/<BATCH_ID>/attempt-NNN`. It is Senior Engineer-only, targets `main`, uses Squash, obeys the one-open-PR limit and must pass exact PR CI before merge. It records only control-plane Batch/Task initialization, not product completion.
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

### Coordinator-owned task Validation PR and serialized merge

Only the Senior Engineer may create:
- Task validation: `senior-validation/<TASK_ID>/attempt-NNN`
- Batch bootstrap: `senior-validation/bootstrap/<BATCH_ID>/attempt-NNN`
- Explicit owner-authorized governance maintenance: `senior-validation/governance/<CHANGE_ID>/attempt-NNN`

All are Coordinator-owned, target `main`, use Squash and count against the single-open-PR limit. A team cannot create any of them.

For each accepted Task Candidate:
1. Verify its exact parent, Tree and diff. Re-read live `main` and all open PRs.
2. If Candidate parent is no longer current `main`, replay only the verified Candidate delta onto the latest main Tree using GitHub Blob/Tree/Commit APIs. Do not reuse a stale Candidate as a branch head. Re-check every changed file and claimed path after replay.
3. Create the Task validation branch from exact current `main`; construct a new commit on that branch with the replayed patch plus Coordinator-owned Task Status/graph updates, as appropriate.
4. Open exactly one PR into `main`. Record attempt, branch, PR number/URL, exact Head/Base SHA and CI metadata in Task Status and append the event to readiness history. If PR metadata changes the Head, the new Head must receive a new CI run.
5. Wait for successful CI on the latest PR Head. Verify PR Head, PR Base and tested Merge-Ref identity.
6. Immediately before merge, re-read live `main`, PR metadata and open PRs. PR Base must equal live `main`; PR Head must equal the tested Head; checks and Senior acceptance must be complete.
7. Merge only via Pull Request API with `merge_method=squash` and `expected_head_sha=<exact-tested-PR-head>`.
8. Re-read refs/heads/main and compare it with the returned merge SHA. Inspect Post-merge CI for that exact SHA. If pending or failing, do not mark Task done.
9. Delete the temporary branch only when a real delete-ref tool confirms success. Otherwise report `CLEANUP_PENDING` and its exact name. Never claim cleanup succeeded without evidence.

No direct write to `main`, force update, force push, history rewrite or unverified fast-forward is allowed.

## Shared files and agent hand-offs

The serialized paths in `team-registry.json` are coordinator-owned. Team `claimed_paths` must not include graph/catalog/template/registry/protocol, agent prompts, tools, tests, base documents, execution work breakdowns, task workspaces/status control records, source decomposition or GitHub workflows.

Specialists append their own work logs and place exact proposed shared-document reports, notes and mapping deltas there. They do not concurrently edit shared `base-documents/**` files. The Senior Engineer reviews and appends accepted updates serially on main. Project Mapping Engineer hands over evidence-backed partition deltas; the coordinator applies them.

### Project Mapping ownership and final-stage sequencing

Project Mapping Engineer is the final normal specialist by default. In the default `final_mapping_only` mode, it starts only after all substantive outputs, applicable acceptance criteria and required verification gates are complete and independently evidenced.

A narrowly scoped `primary_owner_authoring_and_mapping` mode is permitted only when the canonical Task Catalog names `project-mapping-engineer` as the Task's primary owner, assigns that role the exact missing substantive output, and that output itself causes the otherwise circular final-mapping readiness condition. The Senior Engineer must record the mode, Catalog evidence, exact output IDs/approved paths, Project Structure gate evidence, dependent acceptance-criterion IDs and all independent pre-activation checks in the existing Task Status role assignment. The label is descriptive prose, not a new schema field or Enum.

In that mode, the one normal Project Mapping activation performs two ordered duties: (1) author only the exact owned output(s) at approved `claimed_paths`; then (2) perform the final mapping/traceability review against the authored artifact and all required evidence. The hard prerequisites, earlier specialist hand-offs, all non-Mapping outputs, independent acceptance criteria, mandatory QA/safety/security checks and tests must still be complete before activation. Only acceptance criteria that directly depend on the missing Mapper-owned output may be evaluated after authorship. This is not permission to bypass a failed check, unrelated blocker, existing-contract revalidation or critical/high risk.

If the Task is creating a previously unregistered baseline, missing contract IDs, versions, schemas or owner decisions may be recorded as explicit open decisions only when no existing registered contract is awaiting revalidation. The Mapper must not invent or imply these facts, and the affected acceptance criteria remain pending/issue_found until evidence and owner decisions exist. Completing the Mapper's one role activation does not mean the Task is accepted or done. The Senior Engineer independently reviews the output and all criteria; the Graph remains `in_progress` (or `blocked` for a genuine blocker) until every required gate passes. Do not reactivate the Mapper: further work requires a separately approved, bounded follow-up Task/change-control entry.


A consumed contract must have one owning Task. Its provider must be a direct graph prerequisite and the consumer's prerequisite review must classify the edge as `contract_or_interface_dependency` and mark it validated. Contract text in an unaccepted work log is not an approved interface.

A team failure blocks only that Task and its actual dependants; independent teams continue only while all batch gates remain valid. Record attempts, conflicts, revalidation and main integration evidence append-only.


## Specialist Activation, Candidate provenance and write authorization

The claimed_paths field is the current write-authorization set, not a list of future Work Logs. A queued role may be listed in the Task execution sequence, but its Work Log must not appear in team_execution.claimed_paths until a separate Coordinator activation transition is merged and its exact-Merge-SHA Post-merge CI succeeds.

Before constructing any NEW Candidate, the Coordinator must execute the dedicated .github/workflows/candidate-activation-gate.yml on main and verify a completed successful run for the exact inputs. The workflow pins all five identities: Task ID, Role ID, Task Status source Commit SHA, Task Status Git blob SHA, and the Task's immutable base_main_sha. It fetches the exact source Commit, requires it to be an ancestor of the selected main run Commit, recomputes the Task Status blob SHA from that Commit, and runs candidate_guard.py on those exact bytes. The Guard independently checks the Git blob SHA, Task ID, base_main_sha, snapshot_commit_sha, source_baseline.main_commit_sha, unique Role record, state=active, normal_activation_count=1, and a supported real execution_mode. A missing, stale, malformed, mismatched or unverified input fails closed.

A successful Candidate Activation Gate proves only that the requested Role is formally activated in the exact Task Status record. It does not prove that the specialist performed its work, completed its Work Log, satisfied QA or acceptance criteria, or produced a correct Candidate. Those remain separate Coordinator diff, evidence, replay and CI checks. The workflow run ID, attempt, workflow Commit SHA, Task Status source Commit SHA, Task Status blob SHA, immutable Task Base SHA, Role ID and Guard exit code must be retained as execution evidence before Candidate construction.

The Gate is distinct from Role Activation Gate: Role Activation is a Coordinator-owned control-plane transition that authorizes a Role to start; Candidate Activation is a read-only execution check after activation and before a new Candidate. A queued role must first be formally activated and merged, with exact-Merge-SHA Post-merge CI, before this workflow can pass. candidate_role_id records which activated specialist authored an existing Candidate. A completed role may be referenced for replay only when that exact Candidate SHA, role ID and pending integration state are already recorded; this is not a new activation or permission to create another Candidate. Once integration is recorded, remove that role's Work Log from the current claimed_paths set.

The Graph Guard validates Candidate role provenance and the current claim set. Coordinator validation must verify the same successful exact-input Candidate Activation Gate run before accepting a new Team Candidate; role prompts and a non-empty path declaration are not substitutes for this gate. A replay of an already-created Candidate does not create a new Candidate and must use the existing Candidate replay gate, not rerun or simulate a new activation.

## Coordinator lease, queue, version-reservation and recovery protocol

The single-open-Coordinator-PR limit remains one. It is an integration-capacity constraint, not a task-execution concurrency constraint. Do not raise it as a shortcut. All coordinator operations are serialized by the CAS ref senior-validation/coordinator-lock, whose lock document is Production/Development/coordinator-lock.json on that dedicated ref (not on main).

The queue contract is:

- Every requested operation has a stable unique operation_id, requester, owner role/account, priority (critical, high, normal, low), requested-at timestamp and monotonic FIFO sequence. Ordering is priority first, then ascending sequence within a priority. Active leases are never pre-empted by a newly arriving higher-priority request.
- A queued operation has no reserved PATCH version yet. On successful lease acquisition, reserve the next unused version exactly once and append a reservation-ledger entry. A retry of the same operation_id and attempt_id reuses the same reservation; it never allocates a second PATCH. A different operation must receive a strictly new version. Reserved or consumed versions are never recycled.
- Only one operation may hold a lease and only one Coordinator PR may be open. Opening a PR is recorded against the active lease with its exact PR number, URL, Head SHA and Base SHA. The active lease records its branch and immutable operation Base.
- Lease duration is 30 minutes with a five-minute heartbeat. Heartbeat and every lease/queue/reservation mutation are separate child commits of the exact observed lock-ref head. Move the ref only with a non-forced fast-forward update and expected_sha equal to that exact prior head. If CAS rejects the update, stop, re-fetch the lock ref and reconcile; never blindly retry with a stale expected SHA.
- Expiry does not release a lease automatically. It transitions to recovery_required. The operation remains reserved and blocks a new lease until the Coordinator verifies live main, zero open Coordinator PRs, branch/PR/Candidate state, the reservation ledger and lock-ref head; then it appends a recovery event and updates the ref using CAS. If the operation cannot be safely resumed, record an explicit cancelled/abandoned disposition and preserve its version forever.
- A queued operation may be cancelled only by its requester or the project owner before lease acquisition. After acquisition, cancellation is forbidden; finish or perform the explicit recovery procedure. Cancellation leaves an audit event and does not create/recycle a version.
- Every release records the completed operation, exact PR Head/Base, merge SHA, PR-CI run, Post-merge-CI run, verified live main SHA and open-PR count. Release is allowed only after successful exact-Head PR CI, Squash merge, live-main equality and successful Post-merge CI for that exact SHA.

The checked-in coordinator_guard.py validates lock shape, CAS/lease policy, timestamps, queue priority/FIFO ordering, operation uniqueness, reservation uniqueness/high-watermark, active-lease ownership and contiguous audit history. The quality workflow fetches the dedicated lock ref and validates the exact fetched lock snapshot on every PR and main run. The workflow summary records the lock-ref SHA and lock-file SHA-256 used by that run.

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
