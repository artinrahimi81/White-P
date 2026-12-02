# ChatGPT GitHub API Snapshot Execution Runbook

**Canonical environment:** GitHub repository `artinrahimi81/White-P`, destination `main`. This runbook describes only capabilities exposed by the connected GitHub tools. It does not assume a local checkout, shell, Git Worktree, GitHub CLI, SSH, custom Runner or remote test service.

## 1. Supported workspace model

```json
{
  "workspace_mode": "github_api_snapshot",
  "workspace_provider": "github_connector",
  "snapshot_commit_sha": "<base_main_sha>",
  "snapshot_tree_sha": "<tree SHA from that commit>",
  "snapshot_captured_at": "<timezone-aware UTC timestamp>",
  "candidate_transport": "github_git_database_api",
  "base_main_sha": "<same exact commit SHA>",
  "main_target_branch": "main",
  "branch_created": false,
  "branch_name": null
}
```

This is a logical immutable snapshot, not a writable folder. `workspace_id` identifies the Task's isolated assistant-side change set. Every read contributing to the Task must be pinned to `snapshot_commit_sha`. A moving `main` read is reserved for Coordinator integration/race checks.

## 2. Tool capability discovery

At the beginning of each run, discover the connected GitHub tools and verify actual repository identity and permissions. The current connector may expose repository/ref reads, pinned file/tree reads, Git Blob/Tree/Commit creation, Candidate comparison/fetch, Coordinator-only branch/PR creation, PR/CI inspection, Squash merge with expected Head SHA and Post-merge workflow inspection. Discover exact actions and schemas in the current session; never invent an operation or use a repository other than `artinrahimi81/White-P`. Never ask the owner for credentials.

If a required read/write/Git-object/PR/CI operation is unavailable, stop with `STOP — REQUIRED_CHATGPT_TOOL_UNAVAILABLE`. Do not fall back to Scratch files, local Git or a made-up runner.

## 3. Senior Engineer auto-bootstrap

The Senior Engineer is always the Coordinator. Invoking any Team 01–04 prompt by the project owner authorizes the Senior Engineer to perform preflight and required Bootstrap for that same run; no separate Coordinator nomination is required.

For every run:
1. Read `refs/heads/main`, its full Commit object, parent, Tree, message, author/committer and timestamps.
2. Read every open PR and stop to reconcile any unknown or unauthorized PR before writing.
3. Fetch Registry, graph, catalog, Template, Graph Guard, tests, protocol, source, role prompts, task histories and previous readiness history at the same baseline SHA.
4. Reproduce the exact deterministic `derive_execution_waves` algorithm from the checked-in implementation over the fetched graph. Do not claim a shell command ran. The Bootstrap and Task PR CI runs will execute the actual Graph Guard.
5. Evaluate every active Task and all four Teams. Resume each existing active Task only from its recorded Batch. Select the invoking Team's next genuinely eligible Task even when that Team already owns active work; a same-Team overlap is permitted under the same controlled-parallel gates as any other overlap. Keep sequential_default when no overlap is authorized. If any Task is already active, another eligible Task may start only under explicit owner-authorized controlled_parallel mode, within the four-Task global cap (there is no per-Team active-Task cap), and only when it shares the same graph-derived Wave with every active Task. Tasks in one Batch must share one exact Base SHA; separate Batches may have separate IDs and immutable Base SHAs. Preserve every active Task's existing snapshot and historical selection record. The Coordinator must set controlled_parallel/parallelism_authorized plus evidence on every concurrently active Task in the same control-plane PR.
6. Construct a distinct Batch Manifest and Task Status record(s). Each Manifest must list every selected Task ID and Team ID and exactly one Base SHA for its Batch. Use Schema 1.4 for new Task records. Create `team-readiness-history.md` if absent and append new events only; never rewrite or duplicate an existing Batch Manifest.
7. The Bootstrap commit may change only Coordinator-owned control files: graph status, selected Task Status records and readiness history. Integrate it through `senior-validation/bootstrap/<BATCH_ID>/attempt-NNN` to `main`. It must pass PR CI on its exact Head and have a current Base before Squash merge.
8. Verify the returned merge SHA against the new `main` Head. Keep each Task's snapshot pinned to its original `base_main_sha`; Bootstrap merge does not silently rebase it.

Bootstrap is an exclusive control-plane PR. It may open only when no Task Validation PR is open, and no new Task Validation PR may open until the control operation is merged, exact-main Post-merge CI succeeds and the control reservation is released. Do not start a Task Candidate until Bootstrap has passed CI and merged.

## 4. Reading the immutable snapshot

Fetch the Commit and Tree for the Task's exact baseline. For every file, use that Commit SHA as the ref. Record blob SHA and path. Check graph/Catalog parity, exact three-key nodes, prerequisite references, cycles and waves. Read full role prompts, relevant source, visions, task reports, implementation, contracts, tests and histories at that SHA. Do not treat an LFS pointer as data bytes. Do not modify unreadable binary, symlink, submodule or permission-sensitive content.

## 5. Specialist edits and allowed work-log writes

During Coordinator Bootstrap, create all ten canonical role work-log files that do not yet exist. Each starts with a factual initialization note only (Task ID, role ID, UTC time, not yet activated) and is not evidence that the role ran. After Bootstrap, the Task's `claimed_paths` lists exact product output paths plus only selected non-coordinator role log paths:

`Production/Development/Tasks/<TASK_ID>/<selected-role-id>/work-log.md`

A role log can be claimed only when the same role exists in Task Status `agent_reviews` and is selected. The entire `Tasks` directory is not team-writable: `task-status.md`, the Senior Engineer log, another Task's log and unselected role logs remain Coordinator-only. Specialists append to prior log content; they never truncate prior entries. Shared `base-documents/**`, Graph, Catalog, Registry, Template, Protocol, Tools, Tests, Workflow and readiness history are Coordinator-only.

## 6. Candidate construction without a branch

For each changed file:
1. Fetch/preserve old file content and metadata from the exact base snapshot.
2. Create a Git Blob containing the complete new UTF-8 text. Use base64 only when actual content bytes are available and verified.
3. Create a Tree based on the base Commit's Tree, with only exact claimed additions/updates/deletions. Preserve modes.
4. Create a Commit with the new Tree and exactly one Parent: the Task's `base_main_sha`.
5. Re-fetch the Commit. Verify its Parent, Tree and SHA. Compare `base_main_sha...candidate_sha`; check the complete path set and each patch against `claimed_paths`.
6. Record `patch_commit_sha`, `candidate_parent_sha` and `candidate_tree_sha`. The Candidate is an unreferenced Git object; it does not create a team Branch or PR.

Never use the Contents API to write directly to main. Never create or move a team Ref.

## 7. Execution and test evidence

This ChatGPT session has no local shell/test runner by default. A command written in a report is not evidence that it executed. Distinguish actual tool-backed verification, actual PR CI for the exact latest Head, actual Post-merge CI for the exact merge SHA, review/analysis only, and `not_executed_environment_limit` for tests requiring an unavailable OS, GPU, service, network, database, secret or local runner.

The Senior Engineer must verify PR Head SHA, Base SHA and tested Merge-Ref SHA in the actual workflow run, then inspect the push run for the exact merge SHA. A green run on an old Head does not validate a later Head. Graph/record CI does not prove a product runtime feature works.

## 7A. Candidate Activation Gate execution

The canonical pre-Candidate gate is .github/workflows/candidate-activation-gate.yml. It retains a read-only manual workflow_dispatch interface, but the normal path is automatic: every push to main, regardless of changed paths, runs the automatic inventory job. That job scans every canonical Production/Development/Tasks/<TASK_ID>/task-status.md on the exact event Commit and checks each currently active normal specialist role across all registered Teams. No caller needs workflow_dispatch capability to pass the normal gate.

For each active role, the automatic job pins:
- task_id: canonical Task ID resolved from both the Task Status record and directory.
- role_id: the one exact active normal specialist role.
- task_status_source_commit_sha: exact workflow event Commit SHA.
- task_status_blob_sha: recomputed Git blob SHA, compared with the same path at that exact event Commit.
- immutable_base_sha: exact team_execution.base_main_sha from that Task Status.

It requires the checked-out HEAD to equal the event Commit, requires the Task Status Blob to match that Commit, and invokes candidate_guard.py on those exact bytes. The existing Guard remains authoritative for Task ID, Blob SHA, immutable Base, snapshot Commit, source_baseline.main_commit_sha, unique active Role record, activation count one and a supported real execution mode. Malformed Task Status, multiple active roles, absent or mismatched Blobs, invalid immutable Base or a Guard failure fail the entire automatic gate closed. If no active specialist role exists, the workflow reports a verified no-op and authorizes no Candidate.

The manual workflow_dispatch remains available for targeted diagnostics and retains all five original exact inputs (task_id, role_id, task_status_source_commit_sha, task_status_blob_sha and immutable_base_sha). It does not activate a Role and cannot bypass the automatic gate. The Coordinator must preserve the successful exact-main run ID, attempt, workflow Commit SHA, Task ID, Role ID, Task Status Blob SHA, immutable Base and Guard exit code before constructing a new Candidate. A manual run or ordinary quality.yml success alone is not sufficient.



### Task Status provenance after Task integration and Recovery reconciliation

After a Task Validation PR is merged and exact-main Post-merge CI succeeds, call complete_integration with task_status_blob_sha fetched from that exact verified main Commit. The transition records the new Task Status source Commit/blob in only the completed slot, adds its exact Task Status evidence reference and removes only the integrated Candidate paths from the slot's current claims. The Task's immutable Base, Snapshot, Batch and other Task slots remain unchanged.

For an already integrated Task whose historic Coordinator slot still points to an earlier Task Status source/blob, first recover the expired slot with recover_task_coordinator using the exact old Task ID, source Commit/blob and Candidate SHA/parent parsed from those exact old bytes, plus positive evidence that the current Lease-attempt branch and Task PR are absent. Then call reconcile_task_status_provenance inside an exclusive Recovery control operation. It accepts only the exact current-main Task Status Commit/blob, verified ancestry and Blob, unchanged Task ID/graph state/Team/Batch/Base/Snapshot, no branch or open PR, a unique subset of the previous claimed paths, and Candidate/integration evidence consistent with either an absent Candidate or an already merged Candidate whose parent equals the immutable Task Base. It may update only that slot's Status source/blob, evidence reference and claims; it cannot rebase or rewrite a Task Snapshot, change Graph status, invent acceptance or create a Candidate.

## 7B. Legacy Schema 1.0 Recovery when no branch was created

This section applies only to archived Schema 1.0 single-Lease records. Do not use it to recover or mutate a current Schema 2.0 Coordinator Pool.

An expired Lease may be abandoned without a branch only when the exact recorded Coordinator branch is positively confirmed absent, no Coordinator PR is open, no Candidate exists, no Task Status is present on live main, the live main and lock-ref heads have been re-read, and the owner-authorized recovery decision is recorded. In that case call recover_expired_lease with decision=abandon, branch_exists=False, branch_head_sha=None, candidate_exists=False, candidate_sha=None, task_status_exists=False, and candidate_disposition=abandoned. The helper records branch-absence evidence, cancels the existing reservation permanently and releases the Lease. It must not synthesize a branch SHA or recycle the reserved version. decision=resume still requires the exact recorded branch to exist and a valid full branch-head SHA. If a Candidate or Task Status exists while the branch is absent, fail closed. Every recovery transition remains a child Commit of the exact observed lock-ref head and updates the ref only with force=false and expected_sha equal to that head.

## 7C. Legacy Schema 1.0 Recovery when the exact PR is still open

This section applies only to archived Schema 1.0 single-Lease records. Current Schema 2.0 Task leases must use the slot-scoped `recover_task_coordinator` transition.

An expired Lease may be resumed while one Coordinator PR remains open only when the exact recorded branch and its current head are positively verified, that PR is the only open Coordinator PR, its Head equals the branch head, its Base equals both the Lease's immutable Base and the current live main SHA, and a completed successful CI run is tied to that exact PR Head and Base. Call recover_expired_lease with decision=resume, open_coordinator_pr_count=1 and the exact open_pr_number, open_pr_head_sha, open_pr_base_sha, open_pr_ci_run_id and open_pr_ci_conclusion=success. The helper reconciles the PR identity into the active Lease and its existing reservation, records an append-only recovery event and renews only that Lease. It must not allocate another version, create another branch/PR, replace the PR identity or abandon the reserved operation. If main has advanced, the PR Base differs, the branch Head differs, CI is not successful for the exact Head/Base, or more than one Coordinator PR is open, recovery fails closed and the existing PR must be handled through the explicit replay/revalidation process. Abandonment is forbidden while any Coordinator PR is open. All changes remain child commits of the exact observed lock-ref head and update the ref with force=false and expected_sha equal to that head.

## 8. Current Coordinator Pool Schema 2.0 — four independent Task slots

The current canonical Coordinator state is `Production/Development/coordinator-lock.json` on `senior-validation/coordinator-lock`, using schema 2.0. Do not use the legacy `active_lease` queue helpers to mutate it; `coordinator_queue.py` must fail closed for schema 2.0. Use the pure state-transition functions in `Production/Development/tools/coordinator_pool.py`, followed by one short child-Commit/CAS update to the lock ref.

The four dynamic slots are `COORD-01` through `COORD-04`. Each can own one Task at a time, independent of Team. Up to four active Task assignments and up to four open Task Validation PRs are permitted only when all active Tasks share one graph-derived Wave and pass dependency, Batch Manifest, immutable Base/Snapshot, workspace, claimed-path, contract-owner and exclusive-resource checks. Every Task ID and slot assignment is unique. An occupied `adoption_required` or `adoption_blocked` slot still consumes one of the four positions.

The Global Controller maintains the priority/FIFO queue and performs short CAS-protected admissions/state transitions only. `admission_lock` must be null between transitions. It must not hold one global Lease while any Task is executing. Every Task Coordinator has its own slot-scoped 30-minute Lease and five-minute heartbeat. Lease expiry affects only its own slot and requires explicit evidence-based recovery; no automatic expiry/release is permitted. Preserve the existing Task Status, Batch, Candidate and Snapshot on adoption. Recovery must verify exact Task ID, Task Status Git blob SHA and source Commit SHA against the immutable slot assignment. Any Candidate SHA and parent must match the Candidate record parsed from those exact Task Status bytes, and the parent must equal the immutable Task Base. A recorded branch must match the exact Task ID and Lease Attempt; an open PR must match the exact Pool PR number/branch/Head/Base and have successful CI for that exact Head/Base against current main. Explicitly confirm absent PR/branch states rather than inferring them. Expiry of a peer Lease must not block other slots; it remains capacity-consuming and is recovered independently. If evidence does not reconcile, block only that slot.

Task PRs are limited to one open/pending integration PR per Task and four Task PRs across the pool. Each Task PR contains only its Candidate's claimed product paths plus, when required, the exact `Production/Development/Tasks/<TASK_ID>/task-status.md` path for that same Task. Candidate paths must be within `claimed_paths`; the Coordinator may never update another Task Status or the shared graph in a Task PR. PR changed-path sets must be pairwise disjoint and avoid every serialized/shared path.

A control-plane operation (Bootstrap, Governance or Recovery) has a separate reservation under `global_controller.control_operation`; it is not a fifth Coordinator slot. At most one control-plane PR may be open, and it is exclusive with all Task Validation PRs. It pauses new admissions and new Task PR creation. Control-plane work must not rewrite existing Task snapshots.

Control operations have an independent 30-minute Lease and five-minute heartbeat. `heartbeat_control_operation` renews only the exact operation/Lease pair and moves an expired control operation to `recovery_required` without releasing its version or changing PR identity. Before any control Draft PR is created, pin the exact branch Head with `record_control_branch_head`; `record_control_pr` accepts only that exact Head. `recover_control_operation` requires the exact branch name and recorded Head, current main equal to the immutable operation Base, and exact actual PR inventory. If the operation has an open PR, its number/URL/branch/Head/Base and successful exact-Head/Base CI must match the Pool; otherwise the live inventory must prove that no Coordinator PR is open.

After `begin_control_merge`, the operation is marked `merge_in_progress`; its preparation Lease is no longer the active control. The Integration Controller merge record remains active until the exact returned main SHA has successful Post-merge CI. Only then can the operation be released.

Contract ownership and consumption are distinct. An active Task may claim an `owned_contract_id` only if no other active Task owns that ID. A Task's `consumed_contract_ids` do not create new ownership and may be shared by multiple consumers only when each consumer supplies a separate validated direct-prerequisite record pointing to the same unique provider Task. The provider must be graph-done and integrated into main; its Task Status blob SHA, main-integration Commit SHA and evidence references are mandatory. A provider Task that is still active cannot be consumed as an integrated Contract. A Task cannot both own and consume the same Contract ID.

The Integration Controller keeps a merge queue and exactly one `active_merge`. Task PR review, preparation and exact-Head CI may proceed in parallel, but only one PR may merge into `main` at a time. Before merge, verify the live open-PR inventory and exact PR number/branch/Head/Base against the pool. The selected PR Base must equal live `main`, and its latest CI must pass for that exact Head and Base. Merge only with Squash plus `expected_head_sha`; then verify that live `main` equals the returned merge SHA and Post-merge CI succeeds for that exact SHA.

When one Task PR merges, every remaining open Task PR immediately loses merge-ready status. Record its prior Head/Base/CI in revision history, mark it as requiring revalidation and clear the old CI evidence. Replay only its exact Candidate delta onto the new main Tree, preserve the complete changed-path set and own-Task Status restriction, record the new Head/Base by CAS, then run a new exact-Head CI. No stale PR can acquire the Integration Controller merge slot.

For GitHub PR inventory validation, open Task PRs are created as Draft first. Record the exact PR number, URL, branch, Head and Base in the Pool with CAS; only after the Pool matches the draft PR may it be marked Ready for Review. CI on the `ready_for_review` event compares GitHub's actual paginated open-PR inventory and live main ref to the Pool. If an already-ready PR must receive a new Head, convert it to Draft before pushing/replaying, update the Pool to the new exact Head/Base, then mark it Ready again. This avoids an inventory race on the `synchronize` event. Control-plane PRs follow the same reservation-first and inventory-verified sequence.

The quality workflow validates the Pool schema on PR and main CI. On a non-draft PR Ready-for-Review event it also fetches the complete live open-PR inventory from GitHub and calls `coordinator_guard.py --pr-inventory-file ... --live-main-sha ...`. Do not skip inventory validation when a PR is ready for review, and do not infer PR status from the lock file alone.

Every Pool transition is a child Commit of the exact observed lock-ref head, updated with `force=false` and `expected_sha` equal to that exact head. On CAS rejection, re-read the ref and reconcile; never retry a stale document. Versions are globally monotonic and are never recycled.


## 8A. Formal specialist Role Activation

Before a specialist creates any new Candidate, the Senior Engineer must perform a separate one-time Role Activation control operation through Coordinator Pool Schema 2.0. Use the pool's `reserve_task_role_activation` action with the exact active Task slot, unexpired Task Lease, exact Task Status source Commit/blob, selected role ID, observed state `queued`, activation count `0`, unique `attempt-NNN`, and exact governance-prefixed activation branch. This is a control-plane operation and is exclusive with Task Validation PRs and main merges.

The activation PR must change only:
- `Production/Development/Tasks/<TASK_ID>/task-status.md`
- `Production/Development/team-readiness-history.md`

Set exactly one normal specialist to `active`, activation count `1`, and `same_assistant_sequential_role_scoped_pass`; preserve all other role states, fixed parameter definitions and pending parameter statuses. Add only that role's exact Work Log to `team_execution.claimed_paths`. Append the matching activation event to readiness history. Do not edit the Graph, Task Catalog, Task Work Log, Base Documents or any product output in this transition.

Pin the exact branch Head, create the Draft PR, record it in the Pool with CAS, mark it Ready, verify actual open-PR inventory and exact-Head/Base CI, merge Squash with the expected Head SHA, then verify Post-merge CI on the exact returned main SHA. Release the control operation using the new Task Status Blob SHA; the release must update only that existing Task slot's Task Status source/blob and Work Log claim.

The required Candidate Activation proof is a successful automatic `push`-triggered run of `.github/workflows/candidate-activation-gate.yml` for the exact current `main` Commit. Before Candidate construction, the Coordinator must verify the workflow Commit SHA equals the exact current `main` SHA and the successful run contains a PASS row for the exact Task ID, Role ID, Task Status Blob SHA and immutable Task Base SHA. The manual `workflow_dispatch` interface is optional and used only for targeted diagnostics/fallback; it is not a prerequisite for Candidate construction. The manual path does not activate a Role and cannot bypass exact-source validation. An ordinary `quality.yml` pass alone is not sufficient. Record the successful run ID and attempt with all exact pins; never invent or reuse a Run ID.

## 9. Candidate replay and Coordinator integration

A Candidate may be based on an older main because Bootstrap or another Task has since merged. The owning Task Coordinator must read live main SHA and Candidate parent, compare the Candidate against its exact parent, then apply only the verified delta to the current main Tree using Git Blob/Tree/Commit APIs. Preserve unrelated Coordinator records and earlier merged Task files. Re-run all path, contract, ownership, prerequisite and CI checks through that Task's PR. Create only `senior-validation/<TASK_ID>/attempt-NNN` for the assigned Task; do not create a second PR for the same Task.

For owner-authorized governance maintenance, use `senior-validation/governance/<CHANGE_ID>/attempt-NNN`. For Bootstrap use `senior-validation/bootstrap/<BATCH_ID>/attempt-NNN`. Task Validation branches/PRs are managed by their assigned Task Coordinator slot; control-plane branches/PRs are exclusive and managed by the Global Controller/Senior Engineer role.

## 9A. Failed control PR correction and exact-head refresh

A failed CI run must be recorded against its exact PR Head/Base. A corrected control branch may advance only by a direct-child Commit of the previously Pool-pinned Head and only while live main and PR Base remain the exact original reservation Base. Verify the actual changed-path set against the task/control PR allowlist, preserve the same PR number and branch, call the Pool control-PR refresh transition with a non-empty reason, and clear prior CI evidence before rerunning CI. Never reuse an earlier successful run for a changed Head. If the Base moved, the PR identity changed or the diff widened, stop for explicit reconciliation.

## 10. Branch cleanup and session limits

The current connected tool set may not expose a delete-ref operation. If it does not, never claim the validation branch was deleted. Report `CLEANUP_PENDING` with its exact name. A merged PR is closed; its version reservation is consumed only after exact-main Post-merge CI and verification. A later Task may use a free slot after live main, PR inventory, Graph and admission gates are re-read.

A later assistant can resume only from the Coordinator Pool's exact lock-ref SHA and audit record, canonical Task Status/readiness history, a still-open PR with exact recorded identity, or a Candidate SHA explicitly preserved in the handoff. Do not assume hidden local state survives between conversations.
