import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.candidate_activation_gate import run_all_active  # noqa: E402

START = "<!-- WHITEP_TASK_STATUS_RECORD_START -->"
END = "<!-- WHITEP_TASK_STATUS_RECORD_END -->"
WORKFLOW_SHA = "a" * 40
BASE_SHA = "b" * 40
ROLE_ID = "project-structure-engineer"
MODE = "same_assistant_sequential_role_scoped_pass"


def status_text(*, active_roles=None, task_id="WP-MODEL-001"):
    roles = active_roles if active_roles is not None else [{
        "role_id": ROLE_ID,
        "state": "active",
        "normal_activation_count": 1,
        "execution_mode": MODE,
    }]
    record = {
        "schema_version": "1.4",
        "task_id": task_id,
        "source_baseline": {"main_commit_sha": BASE_SHA},
        "execution_plan": {"team_execution": {
            "base_main_sha": BASE_SHA,
            "snapshot_commit_sha": BASE_SHA,
        }},
        "agent_reviews": roles,
    }
    return START + "\n```json\n" + json.dumps(record, indent=2) + "\n```\n" + END + "\n"


def blob_sha(raw):
    header = b"blob " + str(len(raw)).encode("ascii") + bytes([0])
    return hashlib.sha1(header + raw, usedforsecurity=False).hexdigest()


class AutomaticCandidateGateTests(unittest.TestCase):
    def make_repo(self, td, content=None, *, task_id="WP-MODEL-001"):
        root = Path(td)
        folder = root / "Production" / "Development" / "Tasks" / task_id
        folder.mkdir(parents=True)
        path = folder / "task-status.md"
        path.write_text(content or status_text(task_id=task_id), encoding="utf-8")
        raw = path.read_bytes()
        expected_blob = blob_sha(raw)

        def fake_git(repo_root, *args):
            if args == ("rev-parse", "HEAD"):
                return WORKFLOW_SHA
            if len(args) == 2 and args[0] == "rev-parse" and ":" in args[1]:
                return expected_blob
            raise AssertionError(f"unexpected Git request: {args}")

        return root, path, expected_blob, fake_git

    def test_exact_active_role_is_passed_to_candidate_guard_with_all_pins(self):
        with tempfile.TemporaryDirectory() as td:
            root, path, status_blob, fake_git = self.make_repo(td)
            guard = Mock(return_value=0)
            result = run_all_active(root, WORKFLOW_SHA, git_reader=fake_git, guard_runner=guard)
            self.assertEqual(0, result)
            args = guard.call_args.args[0]
            self.assertEqual(str(path), args[0])
            self.assertEqual(ROLE_ID, args[args.index("--role-id") + 1])
            self.assertEqual("WP-MODEL-001", args[args.index("--expected-task-id") + 1])
            self.assertEqual(status_blob, args[args.index("--expected-status-blob-sha") + 1])
            self.assertEqual(BASE_SHA, args[args.index("--expected-base-main-sha") + 1])

    def test_no_active_role_is_a_successful_noop_not_a_candidate_authorization(self):
        with tempfile.TemporaryDirectory() as td:
            roles = [{
                "role_id": ROLE_ID,
                "state": "queued",
                "normal_activation_count": 0,
                "execution_mode": "not_run",
            }]
            root, _, _, fake_git = self.make_repo(td, status_text(active_roles=roles))
            guard = Mock(return_value=0)
            result = run_all_active(root, WORKFLOW_SHA, git_reader=fake_git, guard_runner=guard)
            self.assertEqual(0, result)
            guard.assert_not_called()

    def test_multiple_active_roles_fail_closed(self):
        with tempfile.TemporaryDirectory() as td:
            role = {
                "role_id": ROLE_ID,
                "state": "active",
                "normal_activation_count": 1,
                "execution_mode": MODE,
            }
            roles = [role, dict(role, role_id="qa-testing-engineer")]
            root, _, _, fake_git = self.make_repo(td, status_text(active_roles=roles))
            guard = Mock(return_value=0)
            result = run_all_active(root, WORKFLOW_SHA, git_reader=fake_git, guard_runner=guard)
            self.assertEqual(2, result)
            guard.assert_not_called()

    def test_status_blob_mismatch_fails_before_candidate_guard(self):
        with tempfile.TemporaryDirectory() as td:
            root, _, _, fake_git = self.make_repo(td)

            def mismatched_git(repo_root, *args):
                if args == ("rev-parse", "HEAD"):
                    return WORKFLOW_SHA
                if len(args) == 2 and args[0] == "rev-parse" and ":" in args[1]:
                    return "c" * 40
                raise AssertionError(args)

            result = run_all_active(root, WORKFLOW_SHA, git_reader=mismatched_git, guard_runner=Mock())
            self.assertEqual(2, result)

    def test_wrong_workflow_checkout_sha_fails_closed(self):
        with tempfile.TemporaryDirectory() as td:
            root, _, _, fake_git = self.make_repo(td)

            def wrong_head(repo_root, *args):
                if args == ("rev-parse", "HEAD"):
                    return "d" * 40
                return fake_git(repo_root, *args)

            result = run_all_active(root, WORKFLOW_SHA, git_reader=wrong_head, guard_runner=Mock())
            self.assertEqual(2, result)

    def test_candidate_guard_failure_fails_the_automatic_gate(self):
        with tempfile.TemporaryDirectory() as td:
            root, _, _, fake_git = self.make_repo(td)
            result = run_all_active(root, WORKFLOW_SHA, git_reader=fake_git, guard_runner=Mock(return_value=1))
            self.assertEqual(1, result)

    def test_task_status_directory_must_match_canonical_task_id(self):
        with tempfile.TemporaryDirectory() as td:
            root, _, _, fake_git = self.make_repo(td, status_text(task_id="WP-IDENTITY-001"))
            result = run_all_active(root, WORKFLOW_SHA, git_reader=fake_git, guard_runner=Mock())
            self.assertEqual(2, result)

    def test_empty_task_status_inventory_fails_closed(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "Production" / "Development" / "Tasks").mkdir(parents=True)
            result = run_all_active(root, WORKFLOW_SHA, git_reader=Mock(return_value=WORKFLOW_SHA), guard_runner=Mock())
            self.assertEqual(2, result)



    def test_all_active_roles_across_multiple_tasks_are_validated_independently(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            task_roles = {
                "WP-IDENTITY-001": [{
                    "role_id": "qa-testing-engineer",
                    "state": "active",
                    "normal_activation_count": 1,
                    "execution_mode": MODE,
                }],
                "WP-MODEL-001": [{
                    "role_id": "project-structure-engineer",
                    "state": "active",
                    "normal_activation_count": 1,
                    "execution_mode": MODE,
                }],
            }
            blobs = {}
            for task_id, roles in task_roles.items():
                folder = root / "Production" / "Development" / "Tasks" / task_id
                folder.mkdir(parents=True)
                path = folder / "task-status.md"
                path.write_text(status_text(active_roles=roles, task_id=task_id), encoding="utf-8")
                blobs[path.relative_to(root).as_posix()] = blob_sha(path.read_bytes())

            def fake_git(repo_root, *args):
                if args == ("rev-parse", "HEAD"):
                    return WORKFLOW_SHA
                if len(args) == 2 and args[0] == "rev-parse" and ":" in args[1]:
                    commit_sha, relative_path = args[1].split(":", 1)
                    self.assertEqual(WORKFLOW_SHA, commit_sha)
                    return blobs[relative_path]
                raise AssertionError(f"unexpected Git request: {args}")

            guard = Mock(return_value=0)
            result = run_all_active(root, WORKFLOW_SHA, git_reader=fake_git, guard_runner=guard)
            self.assertEqual(0, result)
            observed = set()
            for call in guard.call_args_list:
                args = call.args[0]
                observed.add((
                    args[args.index("--expected-task-id") + 1],
                    args[args.index("--role-id") + 1],
                ))
            self.assertEqual({
                ("WP-IDENTITY-001", "qa-testing-engineer"),
                ("WP-MODEL-001", "project-structure-engineer"),
            }, observed)

if __name__ == "__main__":
    unittest.main(verbosity=2)
