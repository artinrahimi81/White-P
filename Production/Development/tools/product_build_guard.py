#!/usr/bin/env python3
"""Manifest-driven Windows product build, test, publish and runtime acceptance."""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any, Callable

MANIFEST_DEFAULT = Path("Production") / "Development" / "windows-product-build.json"
COMMAND_NAMES = ("restore", "build", "test", "publish", "smoke_test")


def safe_repo_path(root: Path, raw: Any) -> tuple[Path | None, str | None]:
    if not isinstance(raw, str) or not raw.strip():
        return None, "path must be non-empty text"
    if "\\" in raw:
        return None, "use repository-relative POSIX paths"
    rel = PurePosixPath(raw)
    if rel.is_absolute() or any(part in {"", ".", ".."} for part in rel.parts):
        return None, "absolute, dot and parent-traversal paths are forbidden"
    resolved = (root / Path(*rel.parts)).resolve()
    try:
        resolved.relative_to(root.resolve())
    except ValueError:
        return None, "path escapes repository root"
    return resolved, None


def is_argv(value: Any) -> bool:
    return isinstance(value, list) and bool(value) and all(
        isinstance(token, str) and token.strip() for token in value
    )


def validate_manifest(
    root: Path, manifest: Any, require_configured: bool = True
) -> list[str]:
    errors: list[str] = []
    if not isinstance(manifest, dict):
        return ["manifest must be a JSON object"]
    if manifest.get("schema_version") != "1.0":
        errors.append("schema_version must be 1.0")
    status = manifest.get("status")
    if status not in {"pending_decision", "approved_target_pending", "configured"}:
        errors.append("status must be pending_decision, approved_target_pending or configured")
    if manifest.get("decision_task_id") != "WP-ARCH-020":
        errors.append("decision_task_id must be WP-ARCH-020")
    approval = manifest.get("approval")
    if not isinstance(approval, dict) or not isinstance(approval.get("approved"), bool):
        errors.append("approval.approved must be boolean")
        approval = {}
    if manifest.get("runner_image") != "windows-latest":
        errors.append("runner_image must be windows-latest")

    commands = manifest.get("commands")
    if not isinstance(commands, dict):
        errors.append("commands must be an object")
        commands = {}
    artifacts = manifest.get("artifacts")
    if not isinstance(artifacts, dict):
        errors.append("artifacts must be an object")
        artifacts = {}
    installer = manifest.get("installer_commands")
    if not isinstance(installer, dict):
        errors.append("installer_commands must be an object")
        installer = {}
    setup_commands = manifest.get("toolchain_setup_commands")
    if not isinstance(setup_commands, list):
        errors.append("toolchain_setup_commands must be an array")
        setup_commands = []
    for index, command in enumerate(setup_commands):
        if not is_argv(command):
            errors.append(f"toolchain_setup_commands[{index}] must be a non-empty argv array")

    if status == "pending_decision":
        if approval.get("approved") is not False:
            errors.append("pending_decision manifest cannot be approved")
        if manifest.get("technology") is not None or manifest.get("product_target") is not None:
            errors.append("pending_decision manifest cannot preselect technology or product_target")
        if manifest.get("product_source_roots") != []:
            errors.append("pending_decision manifest must have empty product_source_roots")
        if require_configured:
            errors.append("Windows product technology/build decision is pending")
        return errors

    if approval.get("approved") is not True:
        errors.append(f"{status} manifest requires approval.approved=true")
    approved_by = approval.get("approved_by")
    decision_record = approval.get("decision_record")
    if not isinstance(approved_by, str) or not approved_by.strip():
        errors.append("configured manifest requires approval.approved_by")
    decision_path, decision_problem = safe_repo_path(root, decision_record)
    if decision_problem:
        errors.append(f"approval.decision_record: {decision_problem}")
    elif decision_path is None or not decision_path.is_file():
        errors.append("approval.decision_record must reference an existing repository file")

    technology = manifest.get("technology")
    if not isinstance(technology, str) or not technology.strip():
        errors.append("configured manifest requires an approved technology")
    target, target_problem = safe_repo_path(root, manifest.get("product_target"))
    if target_problem:
        errors.append(f"product_target: {target_problem}")
    elif target is None or (status == "configured" and not target.is_file()):
        errors.append("configured product_target must reference an existing project/solution file")

    roots = manifest.get("product_source_roots")
    if not isinstance(roots, list) or not roots:
        errors.append("configured manifest requires product_source_roots")
        roots = []
    else:
        for index, raw in enumerate(roots):
            path, problem = safe_repo_path(root, raw)
            if problem:
                errors.append(f"product_source_roots[{index}]: {problem}")
            elif path is None or (status == "configured" and not path.is_dir()):
                errors.append(f"configured product_source_roots[{index}] must be an existing directory")

    for name in COMMAND_NAMES:
        if not is_argv(commands.get(name)):
            errors.append(f"commands.{name} must be a non-empty argv array")
    if is_argv(commands.get("smoke_test")) and not any("{executable_path}" in token for token in commands["smoke_test"]):
        errors.append("commands.smoke_test must launch the configured executable through {executable_path}")
    for field in ("executable_path", "installer_path"):
        raw = artifacts.get(field)
        if field == "executable_path" and raw is None:
            errors.append("artifacts.executable_path is required")
        elif raw is not None:
            _, problem = safe_repo_path(root, raw)
            if problem:
                errors.append(f"artifacts.{field}: {problem}")

    installer_path = artifacts.get("installer_path")
    for name in ("install", "installed_smoke_test", "uninstall"):
        value = installer.get(name)
        if installer_path is not None and not is_argv(value):
            errors.append(f"installer_commands.{name} is required when installer_path is configured")
        elif value is not None and not is_argv(value):
            errors.append(f"installer_commands.{name} must be null or a non-empty argv array")
    if status == "approved_target_pending":
        if require_configured:
            errors.append("approved Windows product target is awaiting creation by WP-APP-020")
        return errors
    return errors


def load_manifest(root: Path, path: Path) -> dict[str, Any]:
    absolute = path if path.is_absolute() else root / path
    try:
        value = json.loads(absolute.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read product build manifest: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError("product build manifest must be a JSON object")
    return value


def expand_argv(argv: list[str], root: Path, manifest: dict[str, Any]) -> list[str]:
    artifacts = manifest.get("artifacts", {})
    values = {
        "{repo_root}": str(root.resolve()),
        "{product_target}": str(manifest.get("product_target") or ""),
        "{executable_path}": str((root / str(artifacts.get("executable_path") or "")).resolve()),
        "{installer_path}": str((root / str(artifacts.get("installer_path") or "")).resolve()),
    }
    expanded = []
    for token in argv:
        current = token
        for marker, replacement in values.items():
            current = current.replace(marker, replacement)
        expanded.append(current)
    return expanded


def write_report(root: Path, report_path: Path, report: dict[str, Any]) -> None:
    target, problem = safe_repo_path(root, report_path.as_posix())
    if problem or target is None:
        raise ValueError(f"unsafe report path: {problem}")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def execute_pipeline(
    root: Path,
    manifest: dict[str, Any],
    report_path: Path,
    env: dict[str, str] | None = None,
    runner: Callable[..., Any] = subprocess.run,
) -> dict[str, Any]:
    errors = validate_manifest(root, manifest, require_configured=True)
    results: list[dict[str, Any]] = []
    process_env = env or os.environ
    report: dict[str, Any] = {
        "schema_version": "1.0",
        "product": "WHITE-P Windows application",
        "result": "failed",
        "commit_sha": process_env.get("GITHUB_SHA"),
        "run_id": process_env.get("GITHUB_RUN_ID"),
        "workflow": process_env.get("GITHUB_WORKFLOW"),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "commands": results,
        "errors": errors,
    }
    if errors:
        write_report(root, report_path, report)
        return report

    command_sets: list[tuple[str, list[str]]] = []
    for index, command in enumerate(manifest.get("toolchain_setup_commands", [])):
        command_sets.append((f"toolchain_setup_{index + 1}", command))
    for name in COMMAND_NAMES:
        command_sets.append((name, manifest["commands"][name]))

    for name, raw_argv in command_sets:
        argv = expand_argv(raw_argv, root, manifest)
        outcome = runner(argv, cwd=str(root), check=False)
        return_code = getattr(outcome, "returncode", 1)
        results.append({"name": name, "argv": argv, "exit_code": return_code})
        if return_code != 0:
            report["errors"] = [f"{name} exited with code {return_code}"]
            write_report(root, report_path, report)
            return report
        if name == "publish":
            executable, problem = safe_repo_path(root, manifest["artifacts"]["executable_path"])
            if problem or executable is None or not executable.is_file():
                report["errors"] = ["publish did not produce the configured Windows executable"]
                write_report(root, report_path, report)
                return report
            installer_value = manifest["artifacts"].get("installer_path")
            if installer_value is not None:
                installer_path, installer_problem = safe_repo_path(root, installer_value)
                if installer_problem or installer_path is None or not installer_path.is_file():
                    report["errors"] = ["publish did not produce the configured installer"]
                    write_report(root, report_path, report)
                    return report

    if manifest.get("artifacts", {}).get("installer_path") is not None:
        for name in ("install", "installed_smoke_test", "uninstall"):
            argv = expand_argv(manifest["installer_commands"][name], root, manifest)
            outcome = runner(argv, cwd=str(root), check=False)
            return_code = getattr(outcome, "returncode", 1)
            results.append({"name": f"installer_{name}", "argv": argv, "exit_code": return_code})
            if return_code != 0:
                report["errors"] = [f"installer_{name} exited with code {return_code}"]
                write_report(root, report_path, report)
                return report

    report["result"] = "succeeded"
    report["errors"] = []
    write_report(root, report_path, report)
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--manifest", type=Path, default=MANIFEST_DEFAULT)
    parser.add_argument("--stage", choices=("schema", "validate", "build"), required=True)
    parser.add_argument("--report", type=Path, default=Path("artifacts/windows-product/build-report.json"))
    args = parser.parse_args(argv)
    root = args.repo_root.resolve()
    try:
        manifest = load_manifest(root, args.manifest)
        errors = validate_manifest(root, manifest, require_configured=args.stage != "schema")
        if errors:
            for error in errors:
                print(f"ERROR PRODUCT_BUILD: {error}", file=sys.stderr)
            return 1
        if args.stage == "schema":
            print("Windows product build manifest schema is valid.")
            return 0
        if args.stage == "validate":
            print("Windows product build manifest is configured and owner-approved.")
            return 0
        report = execute_pipeline(root, manifest, args.report)
        print(f"Windows product pipeline: {report['result']}.")
        return 0 if report["result"] == "succeeded" else 1
    except (OSError, UnicodeError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR PRODUCT_BUILD: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
