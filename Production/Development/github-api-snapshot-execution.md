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

The Bootstrap PR counts against the one-open-Coordinator-PR limit. Do not start a Task Candidate until Bootstrap has passed CI and merged.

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

The canonical pre-Candidate gate is .github/workflows/candidate-activation-gate.yml. It is a read-only workflow_dispatch workflow that must be selected on main. Dispatch is performed through GitHub Actions' workflow UI or a supported dispatch client; do not claim a run exists merely because the workflow file was added or because the ordinary quality.yml passed.

Supply all five exact inputs:
- task_id: canonical Task ID.
- role_id: exact normal specialist role ID.
- task_status_source_commit_sha: full Commit SHA containing the exact Task Status record.
- task_status_blob_sha: Git blob SHA of Production/Development/Tasks/<TASK_ID>/task-status.md at that source Commit.
- immutable_base_sha: exact team_execution.base_main_sha recorded for the Task's immutable API Snapshot.

The workflow checks out the selected main event Commit, fetches the Task Status source Commit, requires it to be an ancestor of the workflow Commit, recomputes and compares the exact Task Status blob SHA, and invokes candidate_guard.py on those exact bytes. The Guard independently verifies the Task ID, Git blob SHA, immutable Base, snapshot Commit and source_baseline.main_commit_sha, as well as a unique active Role record with activation count one and a real execution mode.

The Coordinator must inspect the completed run and preserve its run ID, run attempt, workflow Commit SHA, all five input identities, conclusion and Guard exit code. Only a completed success for the exact requested inputs authorizes construction of that new Candidate. quality.yml runs the unit/regression tests for the Guard and Recovery helper; it is not a substitute for the per-Task dispatch. A manual workflow run is read-only and does not create a Candidate, alter Task Status or authorize a Role activation. If the current GitHub connector cannot dispatch a workflow, use the Actions UI or another explicitly supported dispatch path; never invent a Run ID or treat a skipped run as success.

## 7B. Coordinator Recovery when no branch was created

An expired Lease may be abandoned without a branch only when the exact recorded Coordinator branch is positively confirmed absent, no Coordinator PR is open, no Candidate exists, no Task Status is present on live main, the live main and lock-ref heads have been re-read, and the owner-authorized recovery decision is recorded. In that case call recover_expired_lease with decision=abandon, branch_exists=False, branch_head_sha=None, candidate_exists=False, candidate_sha=None, task_status_exists=False, and candidate_disposition=abandoned. The helper records branch-absence evidence, cancels the existing reservation permanently and releases the Lease. It must not synthesize a branch SHA or recycle the reserved version. decision=resume still requires the exact recorded branch to exist and a valid full branch-head SHA. If a Candidate or Task Status exists while the branch is absent, fail closed. Every recovery transition remains a child Commit of the exact observed lock-ref head and updates the ref only with force=false and expected_sha equal to that head.

## 7C. Coordinator Recovery when the exact PR is still open

An expired Lease may be resumed while one Coordinator PR remains open only when the exact recorded branch and its current head are positively verified, that PR is the only open Coordinator PR, its Head equals the branch head, its Base equals both the Lease's immutable Base and the current live main SHA, and a completed successful CI run is tied to that exact PR Head and Base. Call recover_expired_lease with decision=resume, open_coordinator_pr_count=1 and the exact open_pr_number, open_pr_head_sha, open_pr_base_sha, open_pr_ci_run_id and open_pr_ci_conclusion=success. The helper reconciles the PR identity into the active Lease and its existing reservation, records an append-only recovery event and renews only that Lease. It must not allocate another version, create another branch/PR, replace the PR identity or abandon the reserved operation. If main has advanced, the PR Base differs, the branch Head differs, CI is not successful for the exact Head/Base, or more than one Coordinator PR is open, recovery fails closed and the existing PR must be handled through the explicit replay/revalidation process. Abandonment is forbidden while any Coordinator PR is open. All changes remain child commits of the exact observed lock-ref head and update the ref with force=false and expected_sha equal to that head.

## 8. Candidate replay and Coordinator integration

A Candidate may be based on an older main because Bootstrap or another Task has since merged. The Senior Engineer must read live main SHA and Candidate parent, compare the Candidate against its exact parent, then apply only the verified delta to the current main Tree using Git Blob/Tree/Commit APIs. Preserve unrelated Coordinator records and earlier merged team files. Re-run available validation through the PR. Create only `senior-validation/<TASK_ID>/attempt-NNN`, open one PR to main, validate exact Head/Base/CI, and Squash merge with `expected_head_sha`.

For owner-authorized governance maintenance, use `senior-validation/governance/<CHANGE_ID>/attempt-NNN`. For Bootstrap use `senior-validation/bootstrap/<BATCH_ID>/attempt-NNN`. All three namespaces are Senior Engineer-only and count against one open-Coordinator-PR maximum.

## 9. Branch cleanup and session limits

The current connected tool set may not expose a delete-ref operation. If it does not, never claim the validation branch was deleted. Report `CLEANUP_PENDING` with its exact name. The merged PR is closed and no longer occupies the open-PR slot; a later Task may proceed with a distinct Task/attempt branch after live main and open PRs are re-read.

A later assistant can resume only from canonical merged Task Status/readiness history, a still-open Coordinator PR, or a Candidate/Bootstrap SHA explicitly preserved in the handoff. Do not assume hidden local state survives between conversations.
