import copy
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.coordinator_pool import (
    TransitionError,
    acquire_integration,
    adopt_existing_task,
    admit_task,
    begin_control_merge,
    complete_integration,
    enqueue_request,
    heartbeat_task,
    heartbeat_control_operation,
    open_task_validation_pr,
    queue_task_for_integration,
    record_integration_merge,
    record_control_branch_head,
    record_control_ci,
    record_control_merge,
    record_control_pr,
    record_task_pr_ci,
    release_control_operation,
    recover_task_coordinator,
    recover_control_operation,
    reconcile_task_status_provenance,
    refresh_task_pr_after_main_advance,
    reserve_control_operation,
    reserve_task_role_activation,
    refresh_control_pr_head,
    validate_pool,
    validate_pool_against_repository,
    validate_pr_inventory,
)
from tools.coordinator_guard import validate_lock

REPO = "artinrahimi81/White-P"
BASE = "a" * 40
TREE = "b" * 40
STATUS_BLOB = "c" * 40
CANDIDATE = "d" * 40
HEAD = "e" * 40
MERGE = "f" * 40
NOW = "2026-12-02T10:00:00Z"


def pool_fixture():
    return {
        "schema_version": "2.0",
        "repository": REPO,
        "target_branch": "main",
        "lock_ref": "senior-validation/coordinator-lock",
        "sequence": 0,
        "state": "ready",
        "version_high_watermark": "0.1.0",
        "next_patch_version": "v 0.1.1",
        "capacity": {
            "max_task_coordinators": 4,
            "max_active_tasks": 4,
            "max_open_task_validation_prs": 4,
            "max_open_control_plane_prs": 1,
            "max_concurrent_main_merges": 1,
            "require_distinct_task_ids": True,
            "require_one_graph_wave": True,
            "control_plane_prs_exclusive": True,
            "task_validation_prs_exclusive_per_task": True,
        },
        "global_controller": {
            "admission_lock": None,
            "queue": [],
            "queue_sequence": 0,
            "control_operation": None,
        },
        "task_coordinators": [
            {
                "coordinator_id": f"COORD-{i:02d}",
                "state": "idle",
                "assignment": None,
                "lease": None,
                "pull_request": None,
                "adoption_blockers": [],
                "history": [],
            }
            for i in range(1, 5)
        ],
        "integration_controller": {
            "max_concurrent_merges": 1,
            "active_merge": None,
            "queue": [],
            "queue_sequence": 0,
            "last_integrated_main_sha": BASE,
        },
        "reservation_ledger": [],
        "audit_events": [],
        "stale_lock_recovery": {
            "automatic_expiry": False,
            "expired_slot_requires_independent_recovery": True,
            "global_admission_lock_is_short_cas_only": True,
        },
    }


def assignment(task_id, *, wave="WAVE-003", path=None, batch="BATCH-20261202-001",
               base=BASE, contracts=None, consumed_contracts=None, contract_dependencies=None, resources=None):
    if path is None:
        path = f"Production/Development/src/{task_id.lower()}/output.py"
    return {
        "task_id": task_id,
        "team_id": "team-01-app-ux",
        "batch_id": batch,
        "wave_id": wave,
        "workspace_id": f"{task_id}-workspace",
        "base_main_sha": base,
        "snapshot_commit_sha": base,
        "snapshot_tree_sha": TREE,
        "task_status_source_commit_sha": BASE,
        "task_status_blob_sha": STATUS_BLOB,
        "claimed_paths": [path],
        "owned_contract_ids": list(contracts or []),
        "consumed_contract_ids": list(consumed_contracts or []),
        "exclusive_resource_claims": list(resources or []),
        "readiness_evidence": {
            "owner_authorized": True,
            "prerequisites_satisfied": True,
            "same_wave_confirmed": True,
            "batch_manifest_verified": True,
            "claimed_paths_disjoint": True,
            "contract_owners_unique": True,
            "exclusive_resources_disjoint": True,
            "workspace_unique": True,
            "evidence_refs": [
                "Production/Development/dependency-graph.json",
                "Production/Development/team-readiness-history.md",
                "Production/Development/main-only-integration-protocol.md",
            ],
            "prerequisites": [{
                "task_id": "WP-INIT-002",
                "observed_predecessor_status": "done",
                "validation_status": "validated",
            }],
            "contract_dependencies": list(contract_dependencies or []),
        },
    }


def admit(d, index, tid, *, wave="WAVE-003", path=None, contracts=None, consumed_contracts=None, contract_dependencies=None, resources=None):
    req = f"REQ-{tid}"
    d = enqueue_request(
        d, request_id=req, operation_id=f"OP-{tid}", requested_by="owner",
        priority="normal", kind="task", task_id=tid, now=NOW,
    )
    return admit_task(
        d, request_id=req, coordinator_id=f"COORD-{index:02d}",
        assignment=assignment(tid, wave=wave, path=path, contracts=contracts, consumed_contracts=consumed_contracts, contract_dependencies=contract_dependencies, resources=resources),
        lease_id=f"LEASE-{index:02d}", attempt_id="attempt-001",
        owner_account="artinrahimi81", now=NOW,
    )


def open_pr(d, index, tid, pr_number, *, base=BASE, head=None, candidate=CANDIDATE):
    a = d["task_coordinators"][index - 1]["assignment"]
    claim = a["claimed_paths"][0]
    return open_task_validation_pr(
        d, coordinator_id=f"COORD-{index:02d}", pr_number=pr_number,
        pr_url=f"https://github.com/{REPO}/pull/{pr_number}",
        branch_name=f"senior-validation/{tid}/attempt-001",
        head_sha=head or HEAD, live_main_sha=base, candidate_sha=candidate,
        candidate_parent_sha=a["base_main_sha"], changed_paths=[claim],
        coordinator_paths=[f"Production/Development/Tasks/{tid}/task-status.md"],
        attempt_id="attempt-001", now=NOW,
    )[0]


def mark_ci(d, index, pr_number, *, head=HEAD, base=BASE, run_id=100, live_main=BASE):
    return record_task_pr_ci(
        d, coordinator_id=f"COORD-{index:02d}", pr_number=pr_number,
        head_sha=head, base_sha=base, run_id=run_id, conclusion="success",
        live_main_sha=live_main, now=NOW,
    )


def pr_inventory_item(pr):
    return {
        "number": pr["number"],
        "head": {"ref": pr["branch_name"], "sha": pr["head_sha"]},
        "base": {"ref": "main", "sha": pr["base_sha"]},
        "draft": False,
    }


class CoordinatorPoolTests(unittest.TestCase):
    def test_coordinator_guard_dispatches_schema_2_pool_without_legacy_downgrade(self):
        d = pool_fixture()
        self.assertEqual([], validate_lock(d, REPO, datetime.fromisoformat(NOW.replace("Z", "+00:00"))))
        d["capacity"]["max_open_task_validation_prs"] = 1
        self.assertIn("POOL_CAPACITY_POLICY_MISMATCH: max_open_task_validation_prs", validate_lock(d, REPO, datetime.fromisoformat(NOW.replace("Z", "+00:00"))))

    def test_pool_validator_rejects_candidate_path_outside_own_claims(self):
        d = admit(pool_fixture(), 1, "WP-APP-001")
        d = open_pr(d, 1, "WP-APP-001", 51)
        d["task_coordinators"][0]["pull_request"]["candidate_changed_paths"] = ["Production/Development/src/other-task/forbidden.py"]
        d["task_coordinators"][0]["pull_request"]["changed_paths"] = [
            "Production/Development/src/other-task/forbidden.py",
            "Production/Development/Tasks/WP-APP-001/task-status.md",
        ]
        errors = validate_pool(d, REPO, datetime.fromisoformat(NOW.replace("Z", "+00:00")))
        self.assertTrue(any("Candidate changed an unclaimed path" in item for item in errors))

    def test_pool_validator_rejects_cross_task_pr_changed_path_collision(self):
        d = admit(pool_fixture(), 1, "WP-APP-001")
        d = admit(d, 2, "WP-MODEL-001")
        d = open_pr(d, 1, "WP-APP-001", 51)
        d = open_pr(d, 2, "WP-MODEL-001", 52)
        second = d["task_coordinators"][1]["pull_request"]
        second["candidate_changed_paths"] = ["Production/Development/src/wp-app-001/output.py"]
        second["changed_paths"] = second["candidate_changed_paths"] + second["coordinator_changed_paths"]
        errors = validate_pool(d, REPO, datetime.fromisoformat(NOW.replace("Z", "+00:00")))
        self.assertTrue(any("TASK_PR_CHANGED_PATH_COLLISION" in item for item in errors))

    def test_checked_out_repository_matches_canonical_coordinator_assignments(self):
        repository_root = ROOT.parents[1]
        lock_path = repository_root / "Production/Development/coordinator-lock.json"
        if not lock_path.is_file():
            self.skipTest("canonical Coordinator Pool lock is not present in this checkout")
        canonical = json.loads(lock_path.read_text(encoding="utf-8"))
        self.assertEqual("2.0", canonical.get("schema_version"))
        self.assertEqual([], validate_pool_against_repository(canonical, repository_root))

    def test_repository_guard_rejects_wave_tampering_against_graph(self):
        repository_root = ROOT.parents[1]
        lock_path = repository_root / "Production/Development/coordinator-lock.json"
        if not lock_path.is_file():
            self.skipTest("canonical Coordinator Pool lock is not present in this checkout")
        canonical = json.loads(lock_path.read_text(encoding="utf-8"))
        task_slot = next(slot for slot in canonical["task_coordinators"] if slot.get("assignment", {}).get("task_id") == "WP-MODEL-001")
        task_slot["assignment"]["wave_id"] = "WAVE-999"
        errors = validate_pool_against_repository(canonical, repository_root)
        self.assertTrue(any("WAVE_ID_DIFFERS_FROM_CANONICAL_GRAPH" in item for item in errors))

    def test_repository_guard_rejects_task_status_blob_tampering(self):
        repository_root = ROOT.parents[1]
        lock_path = repository_root / "Production/Development/coordinator-lock.json"
        if not lock_path.is_file():
            self.skipTest("canonical Coordinator Pool lock is not present in this checkout")
        canonical = json.loads(lock_path.read_text(encoding="utf-8"))
        task_slot = next(slot for slot in canonical["task_coordinators"] if slot.get("assignment", {}).get("task_id") == "WP-IDENTITY-001")
        task_slot["assignment"]["task_status_blob_sha"] = "0" * 40
        errors = validate_pool_against_repository(canonical, repository_root)
        self.assertTrue(any("TASK_STATUS_SOURCE_BLOB_MISMATCH" in item for item in errors))

    def test_empty_pool_has_exactly_four_idle_slots(self):
        d = pool_fixture()
        self.assertEqual([], validate_pool(d, REPO, datetime.fromisoformat(NOW.replace("Z", "+00:00"))))
        self.assertEqual(4, len(d["task_coordinators"]))
        self.assertEqual(0, sum(s["state"] != "idle" for s in d["task_coordinators"]))

    def test_four_distinct_tasks_in_one_wave_can_be_admitted_and_open_four_prs(self):
        d = pool_fixture()
        tids = ["WP-APP-001", "WP-MODEL-001", "WP-IDENTITY-001", "WP-SECURITY-001"]
        for i, tid in enumerate(tids, 1):
            d = admit(d, i, tid)
        for i, tid in enumerate(tids, 1):
            d = open_pr(d, i, tid, 50 + i)
        open_prs = [s["pull_request"] for s in d["task_coordinators"] if s["pull_request"]]
        self.assertEqual(4, len(open_prs))
        self.assertEqual(4, len({p["task_id"] for p in open_prs}))
        self.assertEqual(4, len({p["number"] for p in open_prs}))
        self.assertEqual([], validate_pool(d, REPO, datetime.fromisoformat(NOW.replace("Z", "+00:00"))))

    def test_fifth_active_task_is_rejected_without_overwriting_any_slot(self):
        d = pool_fixture()
        for i in range(1, 5):
            d = admit(d, i, f"WP-APP-{i:03d}")
        d = enqueue_request(
            d, request_id="REQ-WP-APP-005", operation_id="OP-WP-APP-005",
            requested_by="owner", priority="normal", kind="task",
            task_id="WP-APP-005", now=NOW,
        )
        with self.assertRaises(TransitionError):
            admit_task(
                d, request_id="REQ-WP-APP-005", coordinator_id="COORD-01",
                assignment=assignment("WP-APP-005"), lease_id="LEASE-05",
                attempt_id="attempt-001", owner_account="artinrahimii", now=NOW,
            )
        self.assertEqual(4, sum(s["state"] != "idle" for s in d["task_coordinators"]))
        self.assertEqual(4, len({s["assignment"]["task_id"] for s in d["task_coordinators"]}))
        self.assertEqual("queued", next(x for x in d["global_controller"]["queue"] if x["request_id"] == "REQ-WP-APP-005")["state"])

    def test_different_wave_is_rejected_without_disturbing_existing_slots(self):
        d = admit(pool_fixture(), 1, "WP-APP-001", wave="WAVE-003")
        with self.assertRaises(TransitionError):
            admit(d, 2, "WP-MODEL-001", wave="WAVE-004")
        self.assertEqual("active", d["task_coordinators"][0]["state"])
        self.assertEqual("idle", d["task_coordinators"][1]["state"])

    def test_duplicate_task_id_cannot_be_assigned_to_two_coordinators(self):
        d = admit(pool_fixture(), 1, "WP-APP-001")
        with self.assertRaises(TransitionError):
            admit(d, 2, "WP-APP-001")

    def test_path_contract_and_exclusive_resource_collisions_are_rejected(self):
        d = admit(pool_fixture(), 1, "WP-APP-001", path="Production/Development/src/shared", contracts=["API-v1"], resources=["GPU-0"])
        with self.assertRaises(TransitionError):
            admit(d, 2, "WP-MODEL-001", path="Production/Development/src/shared/model.py")
        with self.assertRaises(TransitionError):
            admit(d, 2, "WP-MODEL-001", contracts=["API-v1"])
        with self.assertRaises(TransitionError):
            admit(d, 2, "WP-MODEL-001", resources=["GPU-0"])

    def test_each_coordinator_has_an_independent_lease(self):
        d = pool_fixture()
        for i in range(1, 5):
            d = admit(d, i, f"WP-APP-{i:03d}")
        expires = d["task_coordinators"][1]["lease"]["expires_at"]
        updated = heartbeat_task(d, coordinator_id="COORD-01", lease_id="COORD-01-LEASE-01",
                                 now="2026-12-02T10:05:00Z")
        updated = heartbeat_task(updated, coordinator_id="COORD-03", lease_id="COORD-03-LEASE-03",
                                 now="2026-12-02T10:05:00Z")
        updated = heartbeat_task(updated, coordinator_id="COORD-04", lease_id="COORD-04-LEASE-04",
                                 now="2026-12-02T10:05:00Z")
        self.assertEqual(expires, updated["task_coordinators"][1]["lease"]["expires_at"])
        expired = heartbeat_task(updated, coordinator_id="COORD-02", lease_id="COORD-02-LEASE-02",
                                  now="2026-12-02T10:31:00Z")
        self.assertEqual("recovery_required", expired["task_coordinators"][1]["state"])
        self.assertEqual("active", expired["task_coordinators"][0]["state"])
        self.assertEqual("active", expired["task_coordinators"][2]["state"])

    def test_an_expired_peer_lease_does_not_block_another_coordinators_heartbeat(self):
        d = admit(pool_fixture(), 1, "WP-APP-001")
        d = admit(d, 2, "WP-MODEL-001")
        d["task_coordinators"][1]["lease"]["acquired_at"] = "2026-12-02T09:35:00Z"
        d["task_coordinators"][1]["lease"]["last_heartbeat_at"] = "2026-12-02T09:35:00Z"
        d["task_coordinators"][1]["lease"]["expires_at"] = "2026-12-02T10:05:00Z"
        continued = heartbeat_task(
            d, coordinator_id="COORD-01", lease_id="COORD-01-LEASE-01",
            now="2026-12-02T10:10:00Z",
        )
        self.assertEqual("active", continued["task_coordinators"][0]["state"])
        self.assertEqual("active", continued["task_coordinators"][1]["state"])
        self.assertEqual("2026-12-02T10:05:00Z", continued["task_coordinators"][1]["lease"]["expires_at"])
        with self.assertRaises(TransitionError):
            open_task_validation_pr(
                continued, coordinator_id="COORD-02", pr_number=61,
                pr_url=f"https://github.com/{REPO}/pull/61",
                branch_name="senior-validation/WP-MODEL-001/attempt-001",
                head_sha=HEAD, live_main_sha=BASE, candidate_sha=CANDIDATE,
                candidate_parent_sha=BASE,
                changed_paths=["Production/Development/src/wp-model-001/output.py"],
                attempt_id="attempt-001", now="2026-12-02T10:10:00Z",
            )
        resumed = heartbeat_task(
            continued, coordinator_id="COORD-02", lease_id="COORD-02-LEASE-02",
            now="2026-12-02T10:10:00Z",
        )
        self.assertEqual("recovery_required", resumed["task_coordinators"][1]["state"])
        self.assertEqual("active", resumed["task_coordinators"][0]["state"])

    def test_existing_task_adoption_requires_exact_task_status_provenance(self):
        d = pool_fixture()
        a = assignment("WP-IDENTITY-001")
        slot = d["task_coordinators"][0]
        slot.update({"state": "adoption_required", "assignment": a})
        with self.assertRaises(TransitionError):
            adopt_existing_task(
                d, coordinator_id="COORD-01", observed_task_id="WP-IDENTITY-001",
                observed_status_blob_sha="0" * 40, observed_source_commit_sha=BASE,
                lease_id="ADOPT-01", attempt_id="attempt-002",
                owner_account="artinrahimii", now=NOW,
            )
        adopted = adopt_existing_task(
            d, coordinator_id="COORD-01", observed_task_id="WP-IDENTITY-001",
            observed_status_blob_sha=STATUS_BLOB, observed_source_commit_sha=BASE,
            lease_id="ADOPT-01", attempt_id="attempt-002",
            owner_account="artinrahimii", now=NOW,
        )
        self.assertEqual("active", adopted["task_coordinators"][0]["state"])
        self.assertEqual(BASE, adopted["task_coordinators"][0]["assignment"]["base_main_sha"])

    def test_task_pr_must_be_owned_by_exact_task_and_has_one_pr_per_task(self):
        d = admit(pool_fixture(), 1, "WP-APP-001")
        with self.assertRaises(TransitionError):
            open_task_validation_pr(
                d, coordinator_id="COORD-01", pr_number=51,
                pr_url=f"https://github.com/{REPO}/pull/51",
                branch_name="senior-validation/WP-MODEL-001/attempt-001",
                head_sha=HEAD, live_main_sha=BASE, candidate_sha=CANDIDATE,
                candidate_parent_sha=BASE,
                changed_paths=["Production/Development/src/wp-app-001/output.py"],
                attempt_id="attempt-001", now=NOW,
            )
        d = open_pr(d, 1, "WP-APP-001", 51)
        with self.assertRaises(TransitionError):
            open_pr(d, 1, "WP-APP-001", 52)

    def test_task_pr_can_update_only_its_own_task_status_path(self):
        d = admit(pool_fixture(), 1, "WP-APP-001")
        with self.assertRaises(TransitionError):
            open_task_validation_pr(
                d, coordinator_id="COORD-01", pr_number=51,
                pr_url=f"https://github.com/{REPO}/pull/51",
                branch_name="senior-validation/WP-APP-001/attempt-001",
                head_sha=HEAD, live_main_sha=BASE, candidate_sha=CANDIDATE,
                candidate_parent_sha=BASE,
                changed_paths=["Production/Development/src/wp-app-001/output.py"],
                coordinator_paths=["Production/Development/Tasks/WP-MODEL-001/task-status.md"],
                attempt_id="attempt-001", now=NOW,
            )

    def test_live_pr_inventory_rejects_untracked_and_mismatched_prs(self):
        d = admit(pool_fixture(), 1, "WP-APP-001")
        d = open_pr(d, 1, "WP-APP-001", 51)
        pr = d["task_coordinators"][0]["pull_request"]
        self.assertEqual([], validate_pr_inventory(d, [pr_inventory_item(pr)], BASE))
        bad = pr_inventory_item(pr)
        bad["head"]["sha"] = "0" * 40
        self.assertIn("OPEN_PR_IDENTITY_MISMATCH: #51", validate_pr_inventory(d, [bad], BASE))
        extra = pr_inventory_item(pr)
        extra["number"] = 99
        self.assertTrue(any("UNTRACKED_OPEN_COORDINATOR_PR" in x for x in validate_pr_inventory(d, [pr_inventory_item(pr), extra], BASE)))

    def test_untracked_draft_pr_is_ignored_until_ready_for_review(self):
        d = admit(pool_fixture(), 1, "WP-APP-001")
        d = open_pr(d, 1, "WP-APP-001", 51)
        tracked = pr_inventory_item(d["task_coordinators"][0]["pull_request"])
        draft = {
            "number": 99,
            "head": {"ref": "feature/untracked-draft", "sha": "9" * 40},
            "base": {"ref": "main", "sha": BASE},
            "draft": True,
        }
        self.assertEqual([], validate_pr_inventory(d, [tracked, draft], BASE))
        draft["draft"] = False
        self.assertTrue(any("UNTRACKED_OPEN_COORDINATOR_PR: #99" in x for x in validate_pr_inventory(d, [tracked, draft], BASE)))

    def test_stale_pr_inventory_allows_current_base_only_when_pool_marks_revalidation(self):
        d = admit(pool_fixture(), 1, "WP-APP-001")
        d = open_pr(d, 1, "WP-APP-001", 51)
        pr = d["task_coordinators"][0]["pull_request"]
        pr["needs_revalidation"] = True
        actual = pr_inventory_item(pr)
        actual["base"]["sha"] = MERGE
        self.assertEqual([], validate_pr_inventory(d, [actual], MERGE))
        pr["needs_revalidation"] = False
        self.assertTrue(any("OPEN_PR_BASE_IDENTITY_MISMATCH: #51" in x for x in validate_pr_inventory(d, [actual], MERGE)))

    def test_control_plane_operation_is_exclusive_with_task_validation_prs(self):
        d = admit(pool_fixture(), 1, "WP-APP-001")
        d = open_pr(d, 1, "WP-APP-001", 51)
        with self.assertRaises(TransitionError):
            reserve_control_operation(
                d, operation_id="GOV-1", attempt_id="attempt-001", purpose="governance",
                branch_name="senior-validation/governance/CHG-1/attempt-001",
                live_main_sha=BASE, owner_account="artinrahimii", now=NOW,
            )
        empty = pool_fixture()
        reserved, version = reserve_control_operation(
            empty, operation_id="GOV-1", attempt_id="attempt-001", purpose="governance",
            branch_name="senior-validation/governance/CHG-1/attempt-001",
            live_main_sha=BASE, owner_account="artinrahimii", now=NOW,
        )
        self.assertEqual("v 0.1.1", version)
        self.assertEqual("control_operation_held", reserved["state"])

    def test_only_one_main_merge_can_be_in_flight(self):
        d = pool_fixture()
        d = admit(d, 1, "WP-APP-001")
        d = admit(d, 2, "WP-MODEL-001")
        d = open_pr(d, 1, "WP-APP-001", 51)
        d = open_pr(d, 2, "WP-MODEL-001", 52)
        d = mark_ci(d, 1, 51)
        d = mark_ci(d, 2, 52)
        d = queue_task_for_integration(d, coordinator_id="COORD-01", now=NOW)
        d = queue_task_for_integration(d, coordinator_id="COORD-02", now=NOW)
        d = acquire_integration(d, coordinator_id="COORD-01", live_main_sha=BASE,
                                merge_operation_id="MERGE-1", now=NOW)
        with self.assertRaises(TransitionError):
            acquire_integration(d, coordinator_id="COORD-02", live_main_sha=BASE,
                                merge_operation_id="MERGE-2", now=NOW)

    def test_merge_invalidates_every_remaining_pr_until_replay_and_new_ci(self):
        d = pool_fixture()
        d = admit(d, 1, "WP-APP-001")
        d = admit(d, 2, "WP-MODEL-001")
        d = open_pr(d, 1, "WP-APP-001", 51)
        d = open_pr(d, 2, "WP-MODEL-001", 52)
        d = mark_ci(d, 1, 51)
        d = mark_ci(d, 2, 52)
        d = queue_task_for_integration(d, coordinator_id="COORD-01", now=NOW)
        d = queue_task_for_integration(d, coordinator_id="COORD-02", now=NOW)
        d = acquire_integration(d, coordinator_id="COORD-01", live_main_sha=BASE,
                                merge_operation_id="MERGE-1", now=NOW)
        d = record_integration_merge(
            d, merge_operation_id="MERGE-1", merge_commit_sha=MERGE,
            merged_at="2026-12-02T10:01:00Z", now="2026-12-02T10:02:00Z",
        )
        d = complete_integration(
            d, merge_operation_id="MERGE-1", post_merge_ci_run_id=201,
            post_merge_ci_conclusion="success", verified_main_sha=MERGE,
            task_status_blob_sha=STATUS_BLOB, now="2026-12-02T10:03:00Z",
        )
        self.assertEqual(MERGE, d["task_coordinators"][0]["assignment"]["task_status_source_commit_sha"])
        self.assertEqual(STATUS_BLOB, d["task_coordinators"][0]["assignment"]["task_status_blob_sha"])
        self.assertEqual([], d["task_coordinators"][0]["assignment"]["claimed_paths"])
        self.assertIn(f"Production/Development/Tasks/WP-APP-001/task-status.md#{STATUS_BLOB}",
                      d["task_coordinators"][0]["assignment"]["readiness_evidence"]["evidence_refs"])
        stale = d["task_coordinators"][1]["pull_request"]
        self.assertTrue(stale["needs_revalidation"])
        self.assertEqual("pending", stale["ci_status"])
        with self.assertRaises(TransitionError):
            acquire_integration(d, coordinator_id="COORD-02", live_main_sha=MERGE,
                                merge_operation_id="MERGE-2", now="2026-12-02T10:04:00Z")
        d = refresh_task_pr_after_main_advance(
            d, coordinator_id="COORD-02", new_head_sha="1" * 40, new_base_sha=MERGE,
            replayed_candidate_sha="2" * 40, replay_commit_sha="3" * 40,
            changed_paths=stale["changed_paths"], live_main_sha=MERGE,
            now="2026-12-02T10:04:00Z",
        )
        d = record_task_pr_ci(
            d, coordinator_id="COORD-02", pr_number=52, head_sha="1" * 40,
            base_sha=MERGE, run_id=202, conclusion="success", live_main_sha=MERGE,
            now="2026-12-02T10:05:00Z",
        )
        self.assertFalse(d["task_coordinators"][1]["pull_request"]["needs_revalidation"])
        d = acquire_integration(d, coordinator_id="COORD-02", live_main_sha=MERGE,
                                merge_operation_id="MERGE-2", now="2026-12-02T10:06:00Z")
        self.assertEqual("COORD-02", d["integration_controller"]["active_merge"]["coordinator_id"])

    def test_stale_pr_cannot_be_merged_even_if_old_ci_was_successful(self):
        d = pool_fixture()
        d = admit(d, 1, "WP-APP-001")
        d = open_pr(d, 1, "WP-APP-001", 51)
        d = mark_ci(d, 1, 51)
        d["task_coordinators"][0]["pull_request"]["base_sha"] = "9" * 40
        d["task_coordinators"][0]["pull_request"]["needs_revalidation"] = True
        with self.assertRaises(TransitionError):
            acquire_integration(d, coordinator_id="COORD-01", live_main_sha="9" * 40,
                                merge_operation_id="MERGE-1", now=NOW)

    def test_recovery_of_one_expired_slot_requires_exact_pr_branch_and_ci_evidence(self):
        d = admit(pool_fixture(), 1, "WP-APP-001")
        d = admit(d, 2, "WP-MODEL-001")
        d = open_pr(d, 1, "WP-APP-001", 51)
        lease = d["task_coordinators"][0]["lease"]
        lease["expires_at"] = "2026-12-02T10:01:00Z"
        d["task_coordinators"][0]["state"] = "recovery_required"
        common = {
            "coordinator_id": "COORD-01",
            "lease_id": lease["lease_id"],
            "observed_task_id": "WP-APP-001",
            "observed_status_blob_sha": STATUS_BLOB,
            "observed_source_commit_sha": BASE,
            "observed_task_status_candidate_sha": CANDIDATE,
            "observed_task_status_candidate_parent_sha": BASE,
            "branch_exists": True,
            "branch_name": "senior-validation/WP-APP-001/attempt-001",
            "branch_head_sha": HEAD,
            "candidate_exists": True,
            "candidate_sha": CANDIDATE,
            "candidate_parent_sha": BASE,
            "open_pr_exists": True,
            "open_pr_number": 51,
            "open_pr_head_sha": HEAD,
            "open_pr_base_sha": BASE,
            "live_main_sha": BASE,
            "ci_run_id": 100,
            "ci_conclusion": "success",
            "now": "2026-12-02T10:02:00Z",
        }
        invalid = dict(common, observed_status_blob_sha="0" * 40)
        with self.assertRaises(TransitionError):
            recover_task_coordinator(d, **invalid)
        invalid = dict(common, branch_name="senior-validation/WP-APP-001/attempt-999")
        with self.assertRaises(TransitionError):
            recover_task_coordinator(d, **invalid)
        invalid = dict(common, open_pr_head_sha="0" * 40)
        with self.assertRaises(TransitionError):
            recover_task_coordinator(d, **invalid)
        recovered = recover_task_coordinator(d, **common)
        self.assertEqual("active", recovered["task_coordinators"][0]["state"])
        self.assertEqual("active", recovered["task_coordinators"][1]["state"])

    def test_reconcile_task_status_provenance_requires_exact_recovery_and_immutable_scope(self):
        d = admit(pool_fixture(), 1, "WP-MODEL-001")
        old_assignment = d["task_coordinators"][0]["assignment"]
        d, _ = reserve_control_operation(
            d, operation_id="RECOVERY-OP-1", attempt_id="attempt-001", purpose="recovery",
            branch_name="senior-validation/recovery/RECOVERY-TEST/attempt-001",
            live_main_sha=MERGE, owner_account="artinrahimii", now=NOW,
        )
        common = {
            "coordinator_id": "COORD-01",
            "task_id": "WP-MODEL-001",
            "expected_status_source_commit_sha": BASE,
            "expected_status_blob_sha": STATUS_BLOB,
            "observed_status_source_commit_sha": MERGE,
            "observed_status_blob_sha": "1" * 40,
            "observed_task_id": "WP-MODEL-001",
            "observed_graph_status": "in_progress",
            "observed_team_id": old_assignment["team_id"],
            "observed_batch_id": old_assignment["batch_id"],
            "observed_base_main_sha": BASE,
            "observed_snapshot_commit_sha": BASE,
            "observed_claimed_paths": list(old_assignment["claimed_paths"]),
            "observed_candidate_sha": None,
            "observed_candidate_parent_sha": None,
            "observed_integration_status": "not_ready",
            "observed_main_integration_commit_sha": None,
            "observed_pull_request_state": "not_created",
            "source_is_ancestor": True,
            "blob_verified": True,
            "candidate_merge_is_ancestor": False,
            "branch_exists": False,
            "open_pr_exists": False,
            "live_main_sha": MERGE,
            "now": "2026-12-02T10:01:00Z",
        }
        invalid = dict(common, observed_base_main_sha="9" * 40)
        with self.assertRaises(TransitionError):
            reconcile_task_status_provenance(d, **invalid)
        invalid = dict(common, observed_claimed_paths=["Production/Development/src/other-task/forbidden.py"])
        with self.assertRaises(TransitionError):
            reconcile_task_status_provenance(d, **invalid)
        invalid = dict(common, blob_verified=False)
        with self.assertRaises(TransitionError):
            reconcile_task_status_provenance(d, **invalid)
        reconciled = reconcile_task_status_provenance(d, **common)
        assignment_after = reconciled["task_coordinators"][0]["assignment"]
        self.assertEqual(MERGE, assignment_after["task_status_source_commit_sha"])
        self.assertEqual("1" * 40, assignment_after["task_status_blob_sha"])
        self.assertEqual(old_assignment["claimed_paths"], assignment_after["claimed_paths"])
        self.assertEqual("task_status_provenance_reconciled", reconciled["audit_events"][-1]["event"])

    def test_reconcile_integrated_candidate_preserves_candidate_parent_and_removes_only_stale_claims(self):
        d = admit(pool_fixture(), 1, "WP-SECURITY-001")
        old_assignment = d["task_coordinators"][0]["assignment"]
        d, _ = reserve_control_operation(
            d, operation_id="RECOVERY-OP-2", attempt_id="attempt-002", purpose="recovery",
            branch_name="senior-validation/recovery/RECOVERY-TEST-002/attempt-002",
            live_main_sha=MERGE, owner_account="artinrahimii", now=NOW,
        )
        observed_claims = []
        reconciled = reconcile_task_status_provenance(
            d, coordinator_id="COORD-01", task_id="WP-SECURITY-001",
            expected_status_source_commit_sha=BASE, expected_status_blob_sha=STATUS_BLOB,
            observed_status_source_commit_sha=MERGE, observed_status_blob_sha="2" * 40,
            observed_task_id="WP-SECURITY-001", observed_graph_status="in_progress",
            observed_team_id=old_assignment["team_id"], observed_batch_id=old_assignment["batch_id"],
            observed_base_main_sha=BASE, observed_snapshot_commit_sha=BASE,
            observed_claimed_paths=observed_claims,
            observed_candidate_sha=CANDIDATE, observed_candidate_parent_sha=BASE,
            observed_integration_status="integrated", observed_main_integration_commit_sha=MERGE,
            observed_pull_request_state="merged", source_is_ancestor=True, blob_verified=True,
            candidate_merge_is_ancestor=True, branch_exists=False, open_pr_exists=False,
            live_main_sha=MERGE, now="2026-12-02T10:01:00Z",
        )
        assignment_after = reconciled["task_coordinators"][0]["assignment"]
        self.assertEqual([], assignment_after["claimed_paths"])
        self.assertIn(f"Production/Development/Tasks/WP-SECURITY-001/task-status.md#{'2' * 40}",
                      assignment_after["readiness_evidence"]["evidence_refs"])

    def test_consumed_contract_is_allowed_with_one_verified_done_direct_provider(self):
        d = pool_fixture()
        dependency = {
            "contract_id": "API-v1",
            "provider_task_id": "WP-INIT-002",
            "provider_graph_status": "done",
            "provider_integration_status": "integrated",
            "provider_contract_owner_verified": True,
            "direct_graph_prerequisite": True,
            "validation_status": "validated",
            "provider_task_status_blob_sha": STATUS_BLOB,
            "provider_main_integration_commit_sha": MERGE,
            "evidence_refs": ["Production/Development/Tasks/WP-INIT-002/task-status.md", "Production/Development/team-registry.json"],
        }
        consumer = assignment("WP-MODEL-001", path="Production/Development/src/wp-model/model.py",
                              consumed_contracts=["API-v1"], contract_dependencies=[dependency])
        request_id = "REQ-WP-MODEL-001"
        d = enqueue_request(d, request_id=request_id, operation_id="OP-WP-MODEL-001",
                            requested_by="owner", priority="normal", kind="task",
                            task_id="WP-MODEL-001", now=NOW)
        admitted = admit_task(d, request_id=request_id, coordinator_id="COORD-02",
                              assignment=consumer, lease_id="LEASE-02", attempt_id="attempt-001",
                              owner_account="artinrahimii", now=NOW)
        self.assertEqual(["API-v1"], admitted["task_coordinators"][1]["assignment"]["consumed_contract_ids"])
        second_consumer = assignment("WP-APP-002", path="Production/Development/src/wp-app-002/output.py",
                                     consumed_contracts=["API-v1"], contract_dependencies=[dependency])
        second_request = "REQ-WP-APP-002"
        admitted = enqueue_request(admitted, request_id=second_request, operation_id="OP-WP-APP-002",
                                   requested_by="owner", priority="normal", kind="task",
                                   task_id="WP-APP-002", now=NOW)
        admitted = admit_task(admitted, request_id=second_request, coordinator_id="COORD-03",
                              assignment=second_consumer, lease_id="LEASE-03", attempt_id="attempt-001",
                              owner_account="artinrahimii", now=NOW)
        self.assertEqual(["API-v1"], admitted["task_coordinators"][2]["assignment"]["consumed_contract_ids"])
        self.assertEqual([], validate_pool(admitted, REPO, datetime.fromisoformat(NOW.replace("Z", "+00:00"))))

    def test_task_pr_branch_attempt_must_match_exact_slot_lease(self):
        d = admit(pool_fixture(), 1, "WP-APP-001")
        with self.assertRaises(TransitionError):
            open_task_validation_pr(
                d, coordinator_id="COORD-01", pr_number=53,
                pr_url=f"https://github.com/{REPO}/pull/53",
                branch_name="senior-validation/WP-APP-001/attempt-002",
                head_sha=HEAD, live_main_sha=BASE, candidate_sha=CANDIDATE,
                candidate_parent_sha=BASE,
                changed_paths=["Production/Development/src/wp-app-001/output.py"],
                attempt_id="attempt-001", now=NOW,
            )

    def test_pool_guard_rejects_malformed_contract_and_path_data_without_crashing(self):
        d = admit(pool_fixture(), 1, "WP-APP-001")
        bad_contract = copy.deepcopy(d)
        bad_contract["task_coordinators"][0]["assignment"]["consumed_contract_ids"] = [{"not": "hashable"}]
        contract_errors = validate_pool(bad_contract, REPO, datetime.fromisoformat(NOW.replace("Z", "+00:00")))
        self.assertTrue(any("consumed_contract_ids must be a string array" in item for item in contract_errors))
        bad_path = copy.deepcopy(d)
        bad_path["task_coordinators"][0]["assignment"]["claimed_paths"] = [{"path": "invalid"}]
        path_errors = validate_pool(bad_path, REPO, datetime.fromisoformat(NOW.replace("Z", "+00:00")))
        self.assertTrue(any("claimed_paths must be a string array" in item for item in path_errors))

    def test_pool_guard_rejects_malformed_global_queue_without_crashing(self):
        d = pool_fixture()
        d["global_controller"]["queue"] = [{"state": "queued", "priority": [], "sequence": []}]
        errors = validate_pool(d, REPO, datetime.fromisoformat(NOW.replace("Z", "+00:00")))
        self.assertTrue(any("GLOBAL_QUEUE_REQUEST_ID_INVALID" in item for item in errors))
        self.assertTrue(any("GLOBAL_QUEUE_OPERATION_ID_INVALID" in item for item in errors))
        self.assertTrue(any("GLOBAL_QUEUE_PRIORITY_INVALID" in item for item in errors))
        self.assertTrue(any("GLOBAL_QUEUE_SEQUENCE_INVALID" in item for item in errors))


    def test_role_activation_reservation_requires_exact_queued_role_and_task_baseline(self):
        d = admit(pool_fixture(), 1, "WP-MODEL-001")
        operation_id = "ROLE-ACTIVATION:WP-MODEL-001:project-structure-engineer:attempt-001"
        branch = "senior-validation/governance/ROLE-ACTIVATION-WP-MODEL-001-PROJECT-STRUCTURE-ENGINEER/attempt-001"
        common = {
            "coordinator_id": "COORD-01", "task_id": "WP-MODEL-001",
            "role_id": "project-structure-engineer", "observed_role_state": "queued",
            "observed_normal_activation_count": 0, "task_status_source_commit_sha": BASE,
            "task_status_blob_sha": STATUS_BLOB, "operation_id": operation_id,
            "attempt_id": "attempt-001", "branch_name": branch, "live_main_sha": BASE,
            "owner_account": "artinrahimii", "now": NOW,
        }
        with self.assertRaises(TransitionError):
            reserve_task_role_activation(d, **dict(common, observed_normal_activation_count=1))
        with self.assertRaises(TransitionError):
            reserve_task_role_activation(d, **dict(common, task_status_blob_sha="0" * 40))
        with self.assertRaises(TransitionError):
            reserve_task_role_activation(d, **dict(common, role_id="senior-engineer"))
        reserved, version = reserve_task_role_activation(d, **common)
        activation = reserved["global_controller"]["control_operation"]["role_activation"]
        self.assertEqual("v 0.1.1", version)
        self.assertEqual("role_activation", reserved["global_controller"]["control_operation"]["purpose"])
        self.assertEqual("WP-MODEL-001", activation["task_id"])
        self.assertEqual("project-structure-engineer", activation["role_id"])
        self.assertEqual([
            "Production/Development/Tasks/WP-MODEL-001/task-status.md",
            "Production/Development/team-readiness-history.md",
        ], activation["changed_paths"])
        self.assertEqual(["Production/Development/src/wp-model-001/output.py"], reserved["task_coordinators"][0]["assignment"]["claimed_paths"])
        self.assertNotIn("Production/Development/Tasks/WP-MODEL-001/project-structure-engineer/work-log.md", reserved["task_coordinators"][0]["assignment"]["claimed_paths"])

    def test_role_activation_is_exclusive_with_task_prs_and_expired_task_leases(self):
        d = admit(pool_fixture(), 1, "WP-MODEL-001")
        d = open_pr(d, 1, "WP-MODEL-001", 51)
        with self.assertRaises(TransitionError):
            reserve_task_role_activation(
                d, coordinator_id="COORD-01", task_id="WP-MODEL-001",
                role_id="project-structure-engineer", observed_role_state="queued",
                observed_normal_activation_count=0, task_status_source_commit_sha=BASE,
                task_status_blob_sha=STATUS_BLOB,
                operation_id="ROLE-ACTIVATION:WP-MODEL-001:project-structure-engineer:attempt-001",
                attempt_id="attempt-001",
                branch_name="senior-validation/governance/ROLE-ACTIVATION-WP-MODEL-001-PROJECT-STRUCTURE-ENGINEER/attempt-001",
                live_main_sha=BASE, owner_account="artinrahimii", now=NOW,
            )
        d = admit(pool_fixture(), 1, "WP-MODEL-001")
        d["task_coordinators"][0]["lease"]["expires_at"] = "2026-12-02T09:59:00Z"
        with self.assertRaises(TransitionError):
            reserve_task_role_activation(
                d, coordinator_id="COORD-01", task_id="WP-MODEL-001",
                role_id="project-structure-engineer", observed_role_state="queued",
                observed_normal_activation_count=0, task_status_source_commit_sha=BASE,
                task_status_blob_sha=STATUS_BLOB,
                operation_id="ROLE-ACTIVATION:WP-MODEL-001:project-structure-engineer:attempt-001",
                attempt_id="attempt-001",
                branch_name="senior-validation/governance/ROLE-ACTIVATION-WP-MODEL-001-PROJECT-STRUCTURE-ENGINEER/attempt-001",
                live_main_sha=BASE, owner_account="artinrahimii", now=NOW,
            )

    def test_role_activation_release_updates_exact_task_status_provenance_and_work_log_claim(self):
        d = admit(pool_fixture(), 1, "WP-MODEL-001")
        operation_id = "ROLE-ACTIVATION:WP-MODEL-001:project-structure-engineer:attempt-001"
        branch = "senior-validation/governance/ROLE-ACTIVATION-WP-MODEL-001-PROJECT-STRUCTURE-ENGINEER/attempt-001"
        d, _ = reserve_task_role_activation(
            d, coordinator_id="COORD-01", task_id="WP-MODEL-001",
            role_id="project-structure-engineer", observed_role_state="queued",
            observed_normal_activation_count=0, task_status_source_commit_sha=BASE,
            task_status_blob_sha=STATUS_BLOB, operation_id=operation_id,
            attempt_id="attempt-001", branch_name=branch, live_main_sha=BASE,
            owner_account="artinrahimii", now=NOW,
        )
        d = record_control_branch_head(d, operation_id=operation_id, branch_name=branch,
                                       branch_head_sha=HEAD, live_main_sha=BASE, now=NOW)
        d = record_control_pr(d, pr_number=61, pr_url=f"https://github.com/{REPO}/pull/61",
                              head_sha=HEAD, base_sha=BASE, now=NOW)
        d = record_control_ci(d, pr_number=61, head_sha=HEAD, base_sha=BASE,
                              run_id=161, conclusion="success", now=NOW)
        d = begin_control_merge(d, live_main_sha=BASE, now="2026-12-02T10:01:00Z")
        d = record_control_merge(d, merge_commit_sha=MERGE,
                                 merged_at="2026-12-02T10:01:30Z",
                                 now="2026-12-02T10:02:00Z")
        with self.assertRaises(TransitionError):
            release_control_operation(
                d, post_merge_ci_run_id=162, post_merge_ci_conclusion="success",
                verified_main_sha=MERGE, open_pr_count=0, now="2026-12-02T10:03:00Z",
            )
        completed = release_control_operation(
            d, post_merge_ci_run_id=162, post_merge_ci_conclusion="success",
            verified_main_sha=MERGE, open_pr_count=0,
            role_activation_task_status_blob_sha="9" * 40, now="2026-12-02T10:03:00Z",
        )
        assignment_after = completed["task_coordinators"][0]["assignment"]
        self.assertEqual(MERGE, assignment_after["task_status_source_commit_sha"])
        self.assertEqual("9" * 40, assignment_after["task_status_blob_sha"])
        self.assertEqual([
            "Production/Development/src/wp-model-001/output.py",
            "Production/Development/Tasks/WP-MODEL-001/project-structure-engineer/work-log.md",
        ], assignment_after["claimed_paths"])
        self.assertIsNone(completed["global_controller"]["control_operation"])
        self.assertEqual([], validate_pool(completed, REPO, datetime.fromisoformat("2026-12-02T10:03:00+00:00")))

    def test_role_activation_pool_record_rejects_mismatched_slot_and_task_provenance(self):
        d = admit(pool_fixture(), 1, "WP-MODEL-001")
        with self.assertRaises(TransitionError):
            reserve_task_role_activation(
                d, coordinator_id="COORD-01", task_id="WP-MODEL-001",
                role_id="project-structure-engineer", observed_role_state="queued",
                observed_normal_activation_count=0, task_status_source_commit_sha=BASE,
                task_status_blob_sha="7" * 40,
                operation_id="ROLE-ACTIVATION:WP-MODEL-001:project-structure-engineer:attempt-001",
                attempt_id="attempt-001",
                branch_name="senior-validation/governance/ROLE-ACTIVATION-WP-MODEL-001-PROJECT-STRUCTURE-ENGINEER/attempt-001",
                live_main_sha=BASE, owner_account="artinrahimii", now=NOW,
            )


    def test_control_pr_refresh_requires_exact_fast_forward_base_and_changed_path_allowlist(self):
        d, _ = reserve_control_operation(
            pool_fixture(), operation_id="GOV-REFRESH", attempt_id="attempt-001",
            purpose="governance", branch_name="senior-validation/governance/CHG-REFRESH/attempt-001",
            live_main_sha=BASE, owner_account="artinrahimii", now=NOW,
        )
        branch = "senior-validation/governance/CHG-REFRESH/attempt-001"
        d = record_control_branch_head(d, operation_id="GOV-REFRESH", branch_name=branch,
                                       branch_head_sha=HEAD, live_main_sha=BASE, now=NOW)
        d = record_control_pr(d, pr_number=81, pr_url=f"https://github.com/{REPO}/pull/81",
                              head_sha=HEAD, base_sha=BASE, now=NOW)
        d = record_control_ci(d, pr_number=81, head_sha=HEAD, base_sha=BASE,
                              run_id=181, conclusion="failure", now=NOW)
        paths = [
            "Production/Development/tools/coordinator_pool.py",
            "Production/Development/tests/test_coordinator_pool.py",
        ]
        common = {
            "operation_id": "GOV-REFRESH", "pr_number": 81,
            "previous_head_sha": HEAD, "new_head_sha": "1" * 40,
            "new_head_parent_sha": HEAD, "new_base_sha": BASE, "live_main_sha": BASE,
            "changed_paths": paths, "expected_changed_paths": paths,
            "reason": "Correct one regression assertion after exact-Head CI failure.",
            "now": "2026-12-02T10:01:00Z",
        }
        with self.assertRaises(TransitionError):
            refresh_control_pr_head(d, **dict(common, new_head_parent_sha=CANDIDATE))
        with self.assertRaises(TransitionError):
            refresh_control_pr_head(d, **dict(common, new_base_sha="9" * 40))
        with self.assertRaises(TransitionError):
            refresh_control_pr_head(d, **dict(common, changed_paths=paths + ["README.md"]))
        refreshed = refresh_control_pr_head(d, **common)
        c = refreshed["global_controller"]["control_operation"]
        p = c["pull_request"]
        reservation = next(x for x in refreshed["reservation_ledger"] if x["operation_id"]=="GOV-REFRESH")
        self.assertEqual("1" * 40, c["branch_head_sha"])
        self.assertEqual("1" * 40, p["head_sha"])
        self.assertEqual(81, p["number"])
        self.assertIsNone(p["ci_run_id"])
        self.assertIsNone(p["ci_conclusion"])
        self.assertIsNone(reservation["pr_ci_run_id"])
        self.assertEqual("reserved", reservation["state"])
        self.assertEqual([], validate_pool(refreshed, REPO, datetime.fromisoformat("2026-12-02T10:01:00+00:00")))

    def test_control_pr_must_match_previously_pinned_branch_head(self):
        d, _ = reserve_control_operation(
            pool_fixture(), operation_id="GOV-HEAD", attempt_id="attempt-001",
            purpose="governance", branch_name="senior-validation/governance/CHG-HEAD/attempt-001",
            live_main_sha=BASE, owner_account="artinrahimii", now=NOW,
        )
        d = record_control_branch_head(
            d, operation_id="GOV-HEAD", branch_name="senior-validation/governance/CHG-HEAD/attempt-001",
            branch_head_sha=HEAD, live_main_sha=BASE, now=NOW,
        )
        with self.assertRaises(TransitionError):
            record_control_pr(d, pr_number=62, pr_url=f"https://github.com/{REPO}/pull/62",
                              head_sha=CANDIDATE, base_sha=BASE, now=NOW)
        recorded = record_control_pr(
            d, pr_number=62, pr_url=f"https://github.com/{REPO}/pull/62",
            head_sha=HEAD, base_sha=BASE, now=NOW,
        )
        self.assertEqual(HEAD, recorded["global_controller"]["control_operation"]["branch_head_sha"])

    def test_consumed_contract_without_direct_validated_provider_is_rejected(self):
        d = pool_fixture()
        invalid = assignment("WP-MODEL-001", consumed_contracts=["API-v1"])
        request_id = "REQ-WP-MODEL-001"
        d = enqueue_request(d, request_id=request_id, operation_id="OP-WP-MODEL-001",
                            requested_by="owner", priority="normal", kind="task",
                            task_id="WP-MODEL-001", now=NOW)
        with self.assertRaises(TransitionError):
            admit_task(d, request_id=request_id, coordinator_id="COORD-01", assignment=invalid,
                       lease_id="LEASE-01", attempt_id="attempt-001",
                       owner_account="artinrahimii", now=NOW)

    def test_control_lease_expiry_requires_explicit_recovery(self):
        d, _ = reserve_control_operation(
            pool_fixture(), operation_id="GOV-RECOVERY", attempt_id="attempt-001",
            purpose="governance", branch_name="senior-validation/governance/CHG-RECOVERY/attempt-001",
            live_main_sha=BASE, owner_account="artinrahimii", now=NOW,
        )
        control = d["global_controller"]["control_operation"]
        d = record_control_branch_head(
            d, operation_id="GOV-RECOVERY",
            branch_name=control["branch_name"], branch_head_sha=HEAD,
            live_main_sha=BASE, now=NOW,
        )
        control = d["global_controller"]["control_operation"]
        control["acquired_at"] = "2026-12-02T09:31:00Z"
        control["last_heartbeat_at"] = "2026-12-02T09:31:00Z"
        control["expires_at"] = "2026-12-02T10:01:00Z"
        expired = heartbeat_control_operation(
            d, operation_id="GOV-RECOVERY", lease_id=control["lease_id"],
            now="2026-12-02T10:02:00Z",
        )
        self.assertEqual("recovery_required", expired["state"])
        self.assertEqual("recovery_required", expired["global_controller"]["control_operation"]["state"])
        self.assertIsNotNone(expired["global_controller"]["control_operation"])

    def test_control_lease_recovery_requires_exact_branch_and_current_main(self):
        d, _ = reserve_control_operation(
            pool_fixture(), operation_id="GOV-RECOVERY", attempt_id="attempt-001",
            purpose="governance", branch_name="senior-validation/governance/CHG-RECOVERY/attempt-001",
            live_main_sha=BASE, owner_account="artinrahimii", now=NOW,
        )
        control = d["global_controller"]["control_operation"]
        d = record_control_branch_head(
            d, operation_id="GOV-RECOVERY", branch_name=control["branch_name"],
            branch_head_sha=HEAD, live_main_sha=BASE, now=NOW,
        )
        control = d["global_controller"]["control_operation"]
        control["acquired_at"] = "2026-12-02T09:31:00Z"
        control["last_heartbeat_at"] = "2026-12-02T09:31:00Z"
        control["expires_at"] = "2026-12-02T10:01:00Z"
        expired = heartbeat_control_operation(d, operation_id="GOV-RECOVERY", lease_id=control["lease_id"],
                                              now="2026-12-02T10:02:00Z")
        invalid = {
            "operation_id": "GOV-RECOVERY", "lease_id": control["lease_id"],
            "branch_exists": True, "branch_name": "senior-validation/governance/CHG-OTHER/attempt-001",
            "branch_head_sha": HEAD, "open_pr_exists": False, "open_pr_number": None,
            "open_pr_head_sha": None, "open_pr_base_sha": None, "ci_run_id": None,
            "ci_conclusion": None, "open_coordinator_pr_count": 0, "live_main_sha": BASE,
            "now": "2026-12-02T10:03:00Z",
        }
        with self.assertRaises(TransitionError):
            recover_control_operation(expired, **invalid)
        valid = dict(invalid, branch_name="senior-validation/governance/CHG-RECOVERY/attempt-001")
        recovered = recover_control_operation(expired, **valid)
        self.assertEqual("control_operation_held", recovered["state"])
        self.assertEqual("reserved", recovered["global_controller"]["control_operation"]["state"])

    def test_unrecorded_control_draft_recovery_adopts_only_exact_branch_head_and_base(self):
        d, _ = reserve_control_operation(
            pool_fixture(), operation_id="GOV-DRAFT", attempt_id="attempt-001",
            purpose="governance", branch_name="senior-validation/governance/CHG-DRAFT/attempt-001",
            live_main_sha=BASE, owner_account="artinrahimii", now=NOW,
        )
        control = d["global_controller"]["control_operation"]
        control["expires_at"] = "2026-12-02T10:01:00Z"
        control["acquired_at"] = "2026-12-02T09:31:00Z"
        control["last_heartbeat_at"] = "2026-12-02T09:31:00Z"
        expired = heartbeat_control_operation(
            d, operation_id="GOV-DRAFT", lease_id=control["lease_id"],
            now="2026-12-02T10:02:00Z",
        )
        common = {
            "operation_id": "GOV-DRAFT",
            "lease_id": control["lease_id"],
            "branch_exists": True,
            "branch_name": control["branch_name"],
            "branch_head_sha": HEAD,
            "open_pr_exists": True,
            "open_pr_number": 73,
            "open_pr_head_sha": HEAD,
            "open_pr_base_sha": BASE,
            "ci_run_id": None,
            "ci_conclusion": None,
            "open_coordinator_pr_count": 1,
            "live_main_sha": BASE,
            "open_pr_is_draft": True,
            "now": "2026-12-02T10:03:00Z",
        }
        wrong_head = dict(common, open_pr_head_sha=CANDIDATE)
        with self.assertRaises(TransitionError):
            recover_control_operation(expired, **wrong_head)
        wrong_base = dict(common, open_pr_base_sha=MERGE)
        with self.assertRaises(TransitionError):
            recover_control_operation(expired, **wrong_base)
        recovered = recover_control_operation(expired, **common)
        control_after = recovered["global_controller"]["control_operation"]
        self.assertEqual("open", control_after["state"])
        self.assertEqual(HEAD, control_after["branch_head_sha"])
        self.assertEqual(HEAD, control_after["pull_request"]["head_sha"])
        self.assertEqual(73, control_after["pull_request"]["number"])
        self.assertIsNone(control_after["pull_request"]["ci_run_id"])

    def test_control_lease_recovery_with_open_pr_requires_exact_head_base_and_ci(self):
        d, _ = reserve_control_operation(
            pool_fixture(), operation_id="GOV-PR", attempt_id="attempt-001",
            purpose="governance", branch_name="senior-validation/governance/CHG-PR/attempt-001",
            live_main_sha=BASE, owner_account="artinrahimii", now=NOW,
        )
        d = record_control_branch_head(
            d, operation_id="GOV-PR", branch_name="senior-validation/governance/CHG-PR/attempt-001",
            branch_head_sha=HEAD, live_main_sha=BASE, now=NOW,
        )
        d = record_control_pr(d, pr_number=61, pr_url=f"https://github.com/{REPO}/pull/61",
                             head_sha=HEAD, base_sha=BASE, now=NOW)
        control = d["global_controller"]["control_operation"]
        control["acquired_at"] = "2026-12-02T09:31:00Z"
        control["last_heartbeat_at"] = "2026-12-02T09:31:00Z"
        control["expires_at"] = "2026-12-02T10:01:00Z"
        expired = heartbeat_control_operation(d, operation_id="GOV-PR", lease_id=control["lease_id"],
                                              now="2026-12-02T10:02:00Z")
        common = {
            "operation_id": "GOV-PR", "lease_id": control["lease_id"],
            "branch_exists": True, "branch_name": control["branch_name"], "branch_head_sha": HEAD,
            "open_pr_exists": True, "open_pr_number": 61, "open_pr_head_sha": HEAD,
            "open_pr_base_sha": BASE, "ci_run_id": 111, "ci_conclusion": "success",
            "open_coordinator_pr_count": 1, "live_main_sha": BASE, "now": "2026-12-02T10:03:00Z",
        }
        invalid = dict(common, ci_conclusion="failure")
        with self.assertRaises(TransitionError):
            recover_control_operation(expired, **invalid)
        recovered = recover_control_operation(expired, **common)
        self.assertEqual("open", recovered["global_controller"]["control_operation"]["state"])
        self.assertEqual(111, recovered["global_controller"]["control_operation"]["pull_request"]["ci_run_id"])

    def test_control_merge_moves_from_expiring_preparation_lease_to_serialized_merge_state(self):
        d, _ = reserve_control_operation(
            pool_fixture(), operation_id="GOV-MERGE", attempt_id="attempt-001",
            purpose="governance", branch_name="senior-validation/governance/CHG-MERGE/attempt-001",
            live_main_sha=BASE, owner_account="artinrahimii", now=NOW,
        )
        d = record_control_branch_head(
            d, operation_id="GOV-MERGE", branch_name="senior-validation/governance/CHG-MERGE/attempt-001",
            branch_head_sha=HEAD, live_main_sha=BASE, now=NOW,
        )
        d = record_control_pr(d, pr_number=70, pr_url=f"https://github.com/{REPO}/pull/70",
                              head_sha=HEAD, base_sha=BASE, now=NOW)
        d = record_control_ci(d, pr_number=70, head_sha=HEAD, base_sha=BASE,
                              run_id=170, conclusion="success", now=NOW)
        merging = begin_control_merge(d, live_main_sha=BASE, now="2026-12-02T10:01:00Z")
        control = merging["global_controller"]["control_operation"]
        self.assertEqual("merge_in_progress", control["state"])
        with self.assertRaises(TransitionError):
            heartbeat_control_operation(merging, operation_id="GOV-MERGE",
                                        lease_id=control["lease_id"], now="2026-12-02T10:02:00Z")
        completed_merge = record_control_merge(
            merging, merge_commit_sha=MERGE, merged_at="2026-12-02T10:01:30Z",
            now="2026-12-02T10:02:00Z",
        )
        self.assertEqual("merged_pending_post_ci", completed_merge["global_controller"]["control_operation"]["state"])
        self.assertEqual("post_merge_ci", completed_merge["integration_controller"]["active_merge"]["phase"])

    def test_control_operation_full_merge_and_post_merge_release_lifecycle(self):
        d, version = reserve_control_operation(
            pool_fixture(), operation_id="GOV-FULL", attempt_id="attempt-001",
            purpose="governance", branch_name="senior-validation/governance/CHG-FULL/attempt-001",
            live_main_sha=BASE, owner_account="artinrahimii", now=NOW,
        )
        self.assertEqual("v 0.1.1", version)
        d = record_control_branch_head(
            d, operation_id="GOV-FULL", branch_name="senior-validation/governance/CHG-FULL/attempt-001",
            branch_head_sha=HEAD, live_main_sha=BASE, now=NOW,
        )
        d = record_control_pr(d, pr_number=72, pr_url=f"https://github.com/{REPO}/pull/72",
                              head_sha=HEAD, base_sha=BASE, now=NOW)
        d = record_control_ci(d, pr_number=72, head_sha=HEAD, base_sha=BASE,
                              run_id=172, conclusion="success", now=NOW)
        d = begin_control_merge(d, live_main_sha=BASE, now="2026-12-02T10:01:00Z")
        self.assertEqual("merge_in_progress", d["global_controller"]["control_operation"]["state"])
        d = record_control_merge(d, merge_commit_sha=MERGE,
                                 merged_at="2026-12-02T10:01:30Z",
                                 now="2026-12-02T10:02:00Z")
        self.assertEqual("merged_pending_post_ci", d["global_controller"]["control_operation"]["state"])
        with self.assertRaises(TransitionError):
            release_control_operation(
                d, post_merge_ci_run_id=173, post_merge_ci_conclusion="failure",
                verified_main_sha=MERGE, open_pr_count=0, now="2026-12-02T10:03:00Z",
            )
        completed = release_control_operation(
            d, post_merge_ci_run_id=174, post_merge_ci_conclusion="success",
            verified_main_sha=MERGE, open_pr_count=0, now="2026-12-02T10:03:00Z",
        )
        self.assertEqual("ready", completed["state"])
        self.assertIsNone(completed["global_controller"]["control_operation"])
        self.assertIsNone(completed["integration_controller"]["active_merge"])
        self.assertEqual("consumed", completed["reservation_ledger"][-1]["state"])
        self.assertEqual(MERGE, completed["integration_controller"]["last_integrated_main_sha"])

    def test_expired_control_preparation_lease_cannot_acquire_merge_slot(self):
        d, _ = reserve_control_operation(
            pool_fixture(), operation_id="GOV-EXPIRED", attempt_id="attempt-001",
            purpose="governance", branch_name="senior-validation/governance/CHG-EXPIRED/attempt-001",
            live_main_sha=BASE, owner_account="artinrahimii", now=NOW,
        )
        d = record_control_branch_head(
            d, operation_id="GOV-EXPIRED", branch_name="senior-validation/governance/CHG-EXPIRED/attempt-001",
            branch_head_sha=HEAD, live_main_sha=BASE, now=NOW,
        )
        d = record_control_pr(d, pr_number=71, pr_url=f"https://github.com/{REPO}/pull/71",
                              head_sha=HEAD, base_sha=BASE, now=NOW)
        d = record_control_ci(d, pr_number=71, head_sha=HEAD, base_sha=BASE,
                              run_id=171, conclusion="success", now=NOW)
        d["global_controller"]["control_operation"]["expires_at"] = "2026-12-02T10:01:00Z"
        with self.assertRaises(TransitionError):
            begin_control_merge(d, live_main_sha=BASE, now="2026-12-02T10:02:00Z")

    def test_control_operation_cannot_start_during_main_merge(self):
        d = admit(pool_fixture(), 1, "WP-APP-001")
        d = open_pr(d, 1, "WP-APP-001", 51)
        d = mark_ci(d, 1, 51)
        d = queue_task_for_integration(d, coordinator_id="COORD-01", now=NOW)
        d = acquire_integration(d, coordinator_id="COORD-01", live_main_sha=BASE,
                                merge_operation_id="MERGE-1", now=NOW)
        with self.assertRaises(TransitionError):
            reserve_control_operation(
                d, operation_id="GOV-1", attempt_id="attempt-001", purpose="governance",
                branch_name="senior-validation/governance/CHG-1/attempt-001",
                live_main_sha=BASE, owner_account="artinrahimii", now=NOW,
            )


if __name__ == "__main__":
    unittest.main()
