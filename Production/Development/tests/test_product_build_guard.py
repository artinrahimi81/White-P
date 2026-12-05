import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.product_build_guard import execute_pipeline, validate_manifest


class ProductBuildManifestTests(unittest.TestCase):
    def pending_manifest(self):
        return {
            "schema_version": "1.0",
            "status": "pending_decision",
            "decision_task_id": "WP-ARCH-020",
            "approval": {"approved": False, "approved_by": None, "decision_record": None},
            "technology": None,
            "runner_image": "windows-latest",
            "product_target": None,
            "product_source_roots": [],
            "toolchain_setup_commands": [],
            "commands": {
                "restore": None,
                "build": None,
                "test": None,
                "publish": None,
                "smoke_test": None,
            },
            "artifacts": {"executable_path": None, "installer_path": None},
            "installer_commands": {"install": None, "uninstall": None},
        }

    def configured_manifest(self, root):
        (root / "src" / "App").mkdir(parents=True)
        (root / "tests" / "App.Tests").mkdir(parents=True)
        (root / "src" / "App" / "App.csproj").write_text("<Project />", encoding="utf-8")
        decision = root / "Production" / "Development" / "Tasks" / "WP-ARCH-020" / "task-status.md"
        decision.parent.mkdir(parents=True)
        decision.write_text("Approved decision evidence", encoding="utf-8")
        return {
            "schema_version": "1.0",
            "status": "configured",
            "decision_task_id": "WP-ARCH-020",
            "approval": {
                "approved": True,
                "approved_by": "project_owner",
                "decision_record": "Production/Development/Tasks/WP-ARCH-020/task-status.md",
            },
            "technology": "Approved Windows UI technology",
            "runner_image": "windows-latest",
            "product_target": "src/App/App.csproj",
            "product_source_roots": ["src/App"],
            "toolchain_setup_commands": [],
            "commands": {
                "restore": ["dotnet", "restore", "src/App/App.csproj"],
                "build": ["dotnet", "build", "src/App/App.csproj", "--configuration", "Release"],
                "test": ["dotnet", "test", "tests/App.Tests/App.Tests.csproj", "--configuration", "Release"],
                "publish": ["dotnet", "publish", "src/App/App.csproj", "--output", "artifacts/windows-product/publish"],
                "smoke_test": ["{executable_path}", "--smoke-test"],
            },
            "artifacts": {
                "executable_path": "artifacts/windows-product/publish/App.exe",
                "installer_path": None,
            },
            "installer_commands": {"install": None, "uninstall": None},
        }

    def test_pending_decision_manifest_is_schema_valid(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.assertEqual(validate_manifest(root, self.pending_manifest(), require_configured=False), [])


    def approved_target_pending_manifest(self, root):
        decision = root / "Production" / "Development" / "Tasks" / "WP-ARCH-020" / "task-status.md"
        decision.parent.mkdir(parents=True)
        decision.write_text("Owner-approved technology decision", encoding="utf-8")
        return {
            "schema_version": "1.0",
            "status": "approved_target_pending",
            "decision_task_id": "WP-ARCH-020",
            "approval": {
                "approved": True,
                "approved_by": "project_owner",
                "decision_record": "Production/Development/Tasks/WP-ARCH-020/task-status.md",
            },
            "technology": "Owner-approved Windows desktop technology",
            "runner_image": "windows-latest",
            "product_target": "src/WhiteP.App/WhiteP.App.csproj",
            "product_source_roots": ["src/WhiteP.App"],
            "toolchain_setup_commands": [],
            "commands": {
                "restore": ["dotnet", "restore", "src/WhiteP.App/WhiteP.App.csproj"],
                "build": ["dotnet", "build", "src/WhiteP.App/WhiteP.App.csproj", "--configuration", "Release"],
                "test": ["dotnet", "test", "tests/WhiteP.App.Tests/WhiteP.App.Tests.csproj", "--configuration", "Release"],
                "publish": ["dotnet", "publish", "src/WhiteP.App/WhiteP.App.csproj", "--output", "artifacts/windows-product/publish"],
                "smoke_test": ["{executable_path}", "--smoke-test"],
            },
            "artifacts": {
                "executable_path": "artifacts/windows-product/publish/WhiteP.App.exe",
                "installer_path": None,
            },
            "installer_commands": {"install": None, "installed_smoke_test": None, "uninstall": None},
        }

    def test_approved_target_pending_manifest_allows_schema_check_before_target_exists(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest = self.approved_target_pending_manifest(root)
            self.assertEqual(validate_manifest(root, manifest, require_configured=False), [])

    def test_approved_target_pending_manifest_cannot_run_product_build(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest = self.approved_target_pending_manifest(root)
            errors = validate_manifest(root, manifest, require_configured=True)
            self.assertTrue(any("awaiting creation by WP-APP-020" in item for item in errors))

    def test_pending_decision_manifest_cannot_build(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            errors = validate_manifest(root, self.pending_manifest(), require_configured=True)
            self.assertTrue(any("decision is pending" in item for item in errors))


    def test_smoke_test_must_launch_the_published_executable(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest = self.configured_manifest(root)
            manifest["commands"]["smoke_test"] = ["dotnet", "run", "--project", "src/App/App.csproj"]
            errors = validate_manifest(root, manifest)
            self.assertTrue(any("must launch the configured executable" in item for item in errors))

    def test_configured_manifest_rejects_parent_traversal(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest = self.configured_manifest(root)
            manifest["approval"]["decision_record"] = "../outside.md"
            errors = validate_manifest(root, manifest)
            self.assertTrue(any("parent-traversal" in item for item in errors))

    def test_configured_manifest_accepts_existing_target_and_decision(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest = self.configured_manifest(root)
            self.assertEqual(validate_manifest(root, manifest), [])

    def test_product_pipeline_runs_commands_and_checks_executable(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest = self.configured_manifest(root)
            calls = []

            def fake_runner(argv, cwd, check):
                calls.append(argv)
                if argv[0] == "dotnet" and argv[1] == "publish":
                    output = root / "artifacts" / "windows-product" / "publish" / "App.exe"
                    output.parent.mkdir(parents=True, exist_ok=True)
                    output.write_bytes(b"test executable")
                return subprocess.CompletedProcess(argv, 0)

            report_path = Path("artifacts/windows-product/build-report.json")
            report = execute_pipeline(
                root,
                manifest,
                report_path,
                env={"GITHUB_SHA": "a" * 40, "GITHUB_RUN_ID": "1234"},
                runner=fake_runner,
            )
            self.assertEqual(report["result"], "succeeded")
            self.assertEqual([x[1] for x in calls], ["restore", "build", "test", "publish", "--smoke-test"])
            self.assertEqual(report["commit_sha"], "a" * 40)
            self.assertTrue((root / report_path).is_file())


    def test_installer_flow_requires_installed_smoke_test_and_uninstalls(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest = self.configured_manifest(root)
            manifest["artifacts"]["installer_path"] = "artifacts/WhiteP-Setup.exe"
            manifest["installer_commands"] = {
                "install": ["installer", "install"],
                "installed_smoke_test": ["installed-app", "--smoke-test"],
                "uninstall": ["installer", "uninstall"],
            }
            calls = []

            def fake_runner(argv, cwd, check):
                calls.append(argv)
                if argv[0] == "dotnet" and argv[1] == "publish":
                    output = root / "artifacts" / "windows-product" / "publish" / "App.exe"
                    output.parent.mkdir(parents=True, exist_ok=True)
                    output.write_bytes(b"test executable")
                    installer = root / "artifacts" / "WhiteP-Setup.exe"
                    installer.parent.mkdir(parents=True, exist_ok=True)
                    installer.write_bytes(b"test installer")
                return subprocess.CompletedProcess(argv, 0)

            report = execute_pipeline(root, manifest, Path("build-report.json"), runner=fake_runner)
            self.assertEqual(report["result"], "succeeded")
            self.assertEqual(calls[-3:], [
                ["installer", "install"],
                ["installed-app", "--smoke-test"],
                ["installer", "uninstall"],
            ])

    def test_installer_requires_all_three_commands(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest = self.configured_manifest(root)
            manifest["artifacts"]["installer_path"] = "artifacts/WhiteP-Setup.exe"
            manifest["installer_commands"] = {"install": ["installer", "install"], "uninstall": ["installer", "uninstall"]}
            errors = validate_manifest(root, manifest)
            self.assertTrue(any("installed_smoke_test is required" in item for item in errors))

    def test_failed_command_stops_pipeline(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest = self.configured_manifest(root)
            calls = []

            def fake_runner(argv, cwd, check):
                calls.append(argv)
                code = 7 if argv[1] == "build" else 0
                return subprocess.CompletedProcess(argv, code)

            report = execute_pipeline(root, manifest, Path("build-report.json"), runner=fake_runner)
            self.assertEqual(report["result"], "failed")
            self.assertEqual(len(calls), 2)
            self.assertEqual(report["commands"][-1]["exit_code"], 7)


if __name__ == "__main__":
    unittest.main()
