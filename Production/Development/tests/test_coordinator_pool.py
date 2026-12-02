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
    complete_integration,
    enqueue_request,
    heartbeat_task,
    open_task_validation_pr,
    queue_task_for_integration,
    record_integration_merge,
    record_task_pr_ci,
    recover_task_coordinator,
    refresh_task_pr_after_main_advance,
    reserve_control_operation,
    validate_pool,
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
               base=BASE, contracts=None, resources=None):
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
        "consumed_contract_ids": [],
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
        },
    }


def admit(d, index, tid, *, wave="WAVE-003", path=None, contracts=None, resources=None):
    req = f"REQ-{tid}"
    d = enqueue_request(
        d, request_id=req, operation_id=f"OP-{tid}", requested_by="owner",
        priority="normal", kind="task", task_id=tid, now=NOW,
    )
    return admit_task(
        d, request_id=req, coordinator_id=f"COORD-{index:02d}",
        assignment=assignment(tid, wave=wave, path=path, contracts=contracts, resources=resources),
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
            now="2026-12-02T10:03:00Z",
        )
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
        with self.assertRaises(TransitionError):
            recover_task_coordinator(
                d, coordinator_id="COORD-01", lease_id=lease["lease_id"],
                branch_exists=True, branch_head_sha=HEAD,
                open_pr_exists=True, open_pr_number=51, open_pr_head_sha="0" * 40,
                open_pr_base_sha=BASE, live_main_sha=BASE, ci_run_id=100,
                ci_conclusion="success", now="2026-12-02T10:02:00Z",
            )
        recovered = recover_task_coordinator(
            d, coordinator_id="COORD-01", lease_id=lease["lease_id"],
            branch_exists=True, branch_head_sha=HEAD,
            open_pr_exists=True, open_pr_number=51, open_pr_head_sha=HEAD,
            open_pr_base_sha=BASE, live_main_sha=BASE, ci_run_id=100,
            ci_conclusion="success", now="2026-12-02T10:02:00Z",
        )
        self.assertEqual("active", recovered["task_coordinators"][0]["state"])
        self.assertEqual("active", recovered["task_coordinators"][1]["state"])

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
