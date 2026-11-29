# Main-only Four-Team Execution and Integration Protocol

## Source of truth

`Production/Development/dependency-graph.json` remains the only graph and the only authority for Task IDs, direct prerequisites and graph status. `task-catalog.md` remains the only Task catalogue. `team-registry.json` maps each current Task ID prefix to exactly one accountable team. Team assignment, workspace, claimed paths, contracts and integration evidence belong in the Task's `task-status.md`, never in graph nodes. Do not create team subgraphs or duplicate Task state.

## Four teams

1. **Application & User Experience:** `WP-INIT-`, `WP-ARCH-`, `WP-APP-`.
2. **AI & Distributed Computing:** `WP-MODEL-`, `WP-AI-LOCAL-`, `WP-AI-TASK-`, `WP-AI-HISTORY-`, `WP-NET-CREATE-`, `WP-NET-JOIN-`, `WP-NET-OPS-`.
3. **Platform & Marketplace:** `WP-MARKET-`, `WP-ORDER-`, `WP-DELIVERY-`, `WP-FEEDBACK-`, `WP-IDENTITY-`, `WP-REPUTATION-`.
4. **Blockchain & Financial Infrastructure:** `WP-REWARD-`, `WP-CHAIN-`, `WP-WALLET-`, `WP-VALIDATOR-`, `WP-VERIFY-NODES-`, `WP-SETTLEMENT-RECORD-`, `WP-VERIFY-STAGE1-`, `WP-VERIFY-STAGE2-`, `WP-SETTLEMENT-FINAL-`, `WP-PROTOCOL-REWARDS-`, `WP-SECURITY-`, `WP-MAINNET-READINESS-`.

## Concurrency gates

Sequential execution remains the default. An owner-authorized batch may have at most four active Tasks globally and one active Task per team. Every active Task must be in the same graph-derived wave and have the same `execution_batch_id` and exact `base_main_sha`. Each Task must have a complete `execution_plan.team_execution` record and match its registry owner. Direct prerequisites must be reviewed; hard and contract/interface prerequisites must be done. Active Tasks must claim disjoint product paths, avoid all serialized shared paths, have unique contract owners and non-overlapping exclusive resources. Each must explicitly use `controlled_parallel`, set `parallelism_authorized=true` and provide collision/resource evidence. A shared wave alone never authorizes concurrency.

If any gate fails, do not start the conflicting Task. Keep it not_started or record the real blocker. Never invent an edge or weaken dependency rules just to occupy all four teams.

## Detached team workspaces; coordinator-only validation branches and PRs

The only branch used by team workspaces is a detached checkout of the exact `main` baseline. Team-owned remote branches and team-created Pull Requests are forbidden. The team policy remains `team_branch_creation_allowed=false` and `team_pull_requests_allowed=false`; `team_execution.workspace_mode` remains `detached_worktree`, `main_target_branch` remains `main`, `branch_created=false` and `branch_name=null`.

Each Task starts from the same live `main` SHA recorded in both `source_baseline.main_commit_sha` and `team_execution.base_main_sha`. Teams use separate detached worktrees, for example:

```bash
git worktree add --detach <worktree-path> <base-main-sha>
```

Never use `git switch -c`, `git checkout -b` or a branch-creating API from a team workspace. A team changes only its declared `claimed_paths`. It may create local commits on detached HEAD, but must hand over the exact patch/commit SHA, changed paths, checks, evidence, contracts, resources and unresolved issues to the Senior Engineer. Do not push a named team branch or open a team-owned PR.

## Coordinator-owned validation PR and serialized merge

Only the Senior Engineer/Integration Coordinator may create the reserved `senior-validation/` branch namespace or open/merge a validation PR. The coordinator holds one integration lock and may have at most one open validation PR in the repository. For each accepted team patch:

1. Verify the task owner, declared path claims, contracts, patch SHA and local acceptance evidence. Confirm the current live `main` SHA.
2. If the team baseline is stale, replay/cherry-pick the patch onto current `main` and rerun every affected local gate before creating the validation branch.
3. Create `senior-validation/<TASK_ID>/attempt-NNN` from that exact current `main` SHA. Apply the accepted patch on this branch; do not force-push or reuse a stale validation branch.
4. Open one Pull Request from the validation branch into `main`. Record the branch, PR number/URL, exact PR head SHA, PR base SHA, latest CI status/run ID/run URL and coordinator role in `task-status.md` under `team_execution.coordinator_validation`.
5. Wait for the quality workflow triggered by `pull_request`. The exact latest PR head must pass all required checks. A green run for an earlier head SHA is not evidence for a later commit.
6. Immediately before merging, verify the PR still targets `main`, its recorded base SHA is still the live `main` head, its latest head SHA is unchanged, all required checks remain successful and the Senior Engineer has accepted the diff. Merge only by Squash and only as the Senior Engineer/Integration Coordinator.
7. If `main` advances before merge, do not merge and do not force-push. Close the stale PR, delete its temporary branch, replay the patch onto the new `main`, create a new numbered attempt/branch/PR and rerun CI. Never merge a stale-base validation PR.
8. After merge, record the returned squash-merge commit SHA as both `coordinator_validation.merge_commit_sha` and `team_execution.main_integration_commit_sha`, record the timezone-aware `merged_at`, rerun required post-merge repository gates on `main`, and delete the temporary validation branch.

The `branch_created` and `branch_name` fields in `team_execution` describe only the team's detached workspace and must remain `false`/`null`. Coordinator branch evidence belongs only in the separate `coordinator_validation` object. A Task cannot become `done` until its coordinator PR is merged, `integration_status=integrated`, PR/CI/merge evidence is complete and all required post-merge gates pass. A detached workspace or an open PR is not completion.

Once any Task in a batch is integrated, do not add new Tasks to that batch. Finish/stop remaining members, then create a new batch from the new live main SHA. Old worktrees must be replayed and revalidated before integration.

## Shared files and agent hand-offs

The serialized paths in `team-registry.json` are coordinator-owned. Team `claimed_paths` must not include graph/catalog/template/registry/protocol, agent prompts, tools, tests, base documents, execution work breakdowns, task workspaces/status control records, source decomposition or GitHub workflows.

Specialists append their own work logs and place exact proposed shared-document reports, notes and mapping deltas there. They do not concurrently edit shared `base-documents/**` files. The Senior Engineer reviews and appends accepted updates serially on main. Project Mapping Engineer hands over evidence-backed partition deltas; the coordinator applies them.

A consumed contract must have one owning Task. Its provider must be a direct graph prerequisite and the consumer's prerequisite review must classify the edge as `contract_or_interface_dependency` and mark it validated. Contract text in an unaccepted work log is not an approved interface.

A team failure blocks only that Task and its actual dependants; independent teams continue only while all batch gates remain valid. Record attempts, conflicts, revalidation and main integration evidence append-only.
