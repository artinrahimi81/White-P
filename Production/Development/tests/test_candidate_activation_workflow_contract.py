
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
GATE_WORKFLOW = REPO_ROOT / ".github" / "workflows" / "candidate-activation-gate.yml"
PROTOCOLS = (
    REPO_ROOT / "Production" / "Development" / "main-only-integration-protocol.md",
    REPO_ROOT / "Production" / "Development" / "github-api-snapshot-execution.md",
)


class CandidateActivationWorkflowContractTests(unittest.TestCase):
    def test_gate_runs_automatically_on_main_push_and_keeps_diagnostic_dispatch(self):
        workflow = GATE_WORKFLOW.read_text(encoding="utf-8")
        self.assertRegex(workflow, r"(?m)^  push:\n    branches: \[main\]$")
        self.assertIn("if: github.event_name == 'push'", workflow)
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("if: github.event_name == 'workflow_dispatch'", workflow)
        for required_input in (
            "task_id:", "role_id:", "task_status_source_commit_sha:",
            "task_status_blob_sha:", "immutable_base_sha:",
        ):
            self.assertIn(required_input, workflow)

    def test_protocols_do_not_make_manual_dispatch_a_candidate_prerequisite(self):
        tick = chr(96)
        for path in PROTOCOLS:
            with self.subTest(path=path.name):
                document = path.read_text(encoding="utf-8")
                self.assertIn("required Candidate Activation proof is a successful automatic", document)
                self.assertIn("push" + tick + "-triggered run", document)
                self.assertIn("manual " + tick + "workflow_dispatch" + tick + " interface is optional", document)
                self.assertIn("not a prerequisite for Candidate construction", document)
                lowered = document.lower()
                self.assertNotIn("workflow_dispatch remains mandatory", lowered)
                self.assertNotIn("workflow_dispatch immediately before any new candidate", lowered)
                self.assertNotIn("missing dispatch capability blocks candidate construction", lowered)


if __name__ == "__main__":
    unittest.main(verbosity=2)
