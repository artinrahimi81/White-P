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

## Detached workspaces; no branches

The only remote branch is `main`. Creating team, integration, staging or release branches is forbidden; pull requests are not used.

Each Task starts from the same live `main` SHA recorded in both `source_baseline.main_commit_sha` and `team_execution.base_main_sha`. Teams use separate detached worktrees, for example:

```bash
git worktree add --detach <worktree-path> <base-main-sha>
```

Never use `git switch -c`, `git checkout -b` or any branch-creating API. A team changes only its declared `claimed_paths`. It may create local commits on detached HEAD, but must hand over the exact patch/commit SHA, changed paths, checks, evidence, contracts, resources and unresolved issues. Do not push a named branch.

## Serialized integration onto main

Only the Senior Engineer/Integration Coordinator writes shared control files and integrates team patches. It holds one main-integration lock and integrates one patch at a time directly onto existing `main`. Before integration, verify current main, declared path claims, base SHA and contracts. If main advanced, replay/cherry-pick onto current main and rerun affected checks. On conflicts, unclaimed paths, contract drift or failed gates, stop and return the patch to its owner. Never force-push or create a temporary branch.

After each accepted patch, rerun required tests/build/security/integration gates on the resulting main state. Record the resulting main SHA in `team_execution.main_integration_commit_sha` and set `integration_status=integrated`. Only then may the Senior Engineer update graph status to done. A task is not done merely because a detached workspace passed local tests.

Once any Task in a batch is integrated, do not add new Tasks to that batch. Finish/stop remaining members, then create a new batch from the new live main SHA. Old worktrees must be replayed and revalidated before integration.

## Shared files and agent hand-offs

The serialized paths in `team-registry.json` are coordinator-owned. Team `claimed_paths` must not include graph/catalog/template/registry/protocol, agent prompts, tools, tests, base documents, execution work breakdowns, task workspaces/status control records, source decomposition or GitHub workflows.

Specialists append their own work logs and place exact proposed shared-document reports, notes and mapping deltas there. They do not concurrently edit shared `base-documents/**` files. The Senior Engineer reviews and appends accepted updates serially on main. Project Mapping Engineer hands over evidence-backed partition deltas; the coordinator applies them.

A consumed contract must have one owning Task. Its provider must be a direct graph prerequisite and the consumer's prerequisite review must classify the edge as `contract_or_interface_dependency` and mark it validated. Contract text in an unaccepted work log is not an approved interface.

A team failure blocks only that Task and its actual dependants; independent teams continue only while all batch gates remain valid. Record attempts, conflicts, revalidation and main integration evidence append-only.
