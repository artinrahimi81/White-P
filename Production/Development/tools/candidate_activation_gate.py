#!/usr/bin/env python3
"""Automatically validate every active specialist before a new Task Candidate."""
from __future__ import annotations

import argparse
import contextlib
import io
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Callable

DEVELOPMENT_ROOT = Path(__file__).resolve().parents[1]
if str(DEVELOPMENT_ROOT) not in sys.path:
    sys.path.insert(0, str(DEVELOPMENT_ROOT))

from tools.candidate_guard import git_blob_sha, main as candidate_guard_main  # noqa: E402
from tools.graph_guard import ROLE_IDS, extract_status_record  # noqa: E402

SHA_RE = re.compile(r"^[0-9a-f]{40}$")


def git_value(repo_root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo_root), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip() or "Git command failed"
        raise RuntimeError(f"git {' '.join(args)}: {detail}")
    return result.stdout.strip()


def append_step_summary(lines: list[str]) -> None:
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not summary_path:
        return
    with Path(summary_path).open("a", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")


def run_all_active(
    repo_root: Path,
    workflow_sha: str,
    *,
    git_reader: Callable[..., str] = git_value,
    guard_runner: Callable[[list[str]], int] = candidate_guard_main,
) -> int:
    root = repo_root.resolve()
    run_id = os.environ.get("GITHUB_RUN_ID", "not_available")
    run_attempt = os.environ.get("GITHUB_RUN_ATTEMPT", "not_available")
    event_name = os.environ.get("GITHUB_EVENT_NAME", "not_available")
    summary = [
        "### Automatic Candidate Activation Gate",
        f"- Event: {event_name}",
        f"- Workflow commit SHA: {workflow_sha}",
        f"- Workflow run ID: {run_id}",
        f"- Workflow run attempt: {run_attempt}",
    ]
    if not SHA_RE.fullmatch(workflow_sha):
        print("ERROR WORKFLOW_SHA_INVALID: a full lowercase commit SHA is required.", file=sys.stderr)
        summary.append("- Result: failed — invalid workflow commit SHA")
        append_step_summary(summary)
        return 2

    task_root = root / "Production" / "Development" / "Tasks"
    status_files = sorted(task_root.glob("*/task-status.md"))
    if not status_files:
        print(f"ERROR TASK_STATUS_INVENTORY_EMPTY: no Task Status files under {task_root}.", file=sys.stderr)
        summary.append("- Result: failed — Task Status inventory is empty")
        append_step_summary(summary)
        return 2

    try:
        checked_out_sha = git_reader(root, "rev-parse", "HEAD")
    except (OSError, RuntimeError) as exc:
        print(f"ERROR WORKFLOW_CHECKOUT_UNVERIFIED: {exc}", file=sys.stderr)
        summary.append(f"- Result: failed — checkout verification failed: {exc}")
        append_step_summary(summary)
        return 2
    if checked_out_sha != workflow_sha:
        print(
            f"ERROR WORKFLOW_CHECKOUT_SHA_MISMATCH: expected {workflow_sha}, found {checked_out_sha}.",
            file=sys.stderr,
        )
        summary.append("- Result: failed — checked-out commit differs from workflow event SHA")
        append_step_summary(summary)
        return 2

    overall = 0
    active_count = 0
    for status_path in status_files:
        relative_path = status_path.relative_to(root).as_posix()
        try:
            if status_path.is_symlink():
                raise ValueError("Task Status path must not be a symlink")
            raw = status_path.read_bytes()
            markdown = raw.decode("utf-8")
            record = extract_status_record(markdown)
        except (OSError, UnicodeError, ValueError, TypeError) as exc:
            print(f"ERROR TASK_STATUS_UNREADABLE: {relative_path}: {exc}", file=sys.stderr)
            summary.append(f"- {relative_path}: failed — unreadable or malformed")
            overall = 2
            continue

        task_id = record.get("task_id")
        if not isinstance(task_id, str) or status_path.parent.name != task_id:
            print(
                f"ERROR TASK_STATUS_PATH_ID_MISMATCH: {relative_path} contains Task ID {task_id!r}.",
                file=sys.stderr,
            )
            summary.append(f"- {relative_path}: failed — Task ID/path mismatch")
            overall = 2
            continue

        reviews = record.get("agent_reviews")
        if not isinstance(reviews, list):
            print(f"ERROR AGENT_REVIEWS_INVALID: {task_id} has no agent_reviews array.", file=sys.stderr)
            summary.append(f"- {task_id}: failed — agent_reviews missing")
            overall = 2
            continue

        active_roles = [
            item for item in reviews
            if isinstance(item, dict) and item.get("state") == "active"
        ]
        if not active_roles:
            continue
        if len(active_roles) != 1:
            print(
                f"ERROR MULTIPLE_ACTIVE_SPECIALISTS: {task_id} has {len(active_roles)} active role records.",
                file=sys.stderr,
            )
            summary.append(f"- {task_id}: failed — multiple active specialist roles")
            overall = 2
            continue

        role_id = active_roles[0].get("role_id")
        if not isinstance(role_id, str) or role_id not in ROLE_IDS or role_id == "senior-engineer":
            print(f"ERROR ACTIVE_ROLE_NOT_CANDIDATE_PRODUCING: {task_id}: {role_id!r}.", file=sys.stderr)
            summary.append(f"- {task_id}: failed — unsupported active role")
            overall = 2
            continue

        execution_plan = record.get("execution_plan")
        team_execution = execution_plan.get("team_execution") if isinstance(execution_plan, dict) else None
        immutable_base_sha = team_execution.get("base_main_sha") if isinstance(team_execution, dict) else None
        if not isinstance(immutable_base_sha, str) or not SHA_RE.fullmatch(immutable_base_sha):
            print(f"ERROR IMMUTABLE_BASE_INVALID: {task_id} has no exact base_main_sha.", file=sys.stderr)
            summary.append(f"- {task_id} / {role_id}: failed — immutable Base is invalid")
            overall = 2
            continue

        actual_blob_sha = git_blob_sha(raw)
        try:
            commit_blob_sha = git_reader(root, "rev-parse", f"{workflow_sha}:{relative_path}")
        except (OSError, RuntimeError) as exc:
            print(f"ERROR TASK_STATUS_COMMIT_BLOB_MISSING: {task_id}: {exc}", file=sys.stderr)
            summary.append(f"- {task_id} / {role_id}: failed — Task Status is absent from workflow commit")
            overall = 2
            continue
        if commit_blob_sha != actual_blob_sha:
            print(
                f"ERROR TASK_STATUS_COMMIT_BLOB_MISMATCH: {task_id}: "
                f"checkout={actual_blob_sha}, commit={commit_blob_sha}.",
                file=sys.stderr,
            )
            summary.append(f"- {task_id} / {role_id}: failed — exact Task Status blob mismatch")
            overall = 2
            continue

        active_count += 1
        print(
            f"Automatic Candidate Gate target: task={task_id} role={role_id} "
            f"source_commit={workflow_sha} status_blob={actual_blob_sha} "
            f"immutable_base={immutable_base_sha}"
        )
        guard_stdout = io.StringIO()
        guard_stderr = io.StringIO()
        guard_args = [
            str(status_path),
            "--role-id", role_id,
            "--expected-task-id", task_id,
            "--expected-status-blob-sha", actual_blob_sha,
            "--expected-base-main-sha", immutable_base_sha,
        ]
        with contextlib.redirect_stdout(guard_stdout), contextlib.redirect_stderr(guard_stderr):
            guard_exit_code = guard_runner(guard_args)
        guard_output = guard_stdout.getvalue().strip()
        guard_errors = guard_stderr.getvalue().strip()
        if guard_output:
            print(guard_output)
        if guard_errors:
            print(guard_errors, file=sys.stderr)
        summary.extend([
            f"- Task ID: {task_id}",
            f"  - Role ID: {role_id}",
            f"  - Task Status source Commit SHA: {workflow_sha}",
            f"  - Task Status Blob SHA: {actual_blob_sha}",
            f"  - Immutable Task Base SHA: {immutable_base_sha}",
            f"  - Candidate Guard exit code: {guard_exit_code}",
            f"  - Result: {'passed' if guard_exit_code == 0 else 'failed'}",
        ])
        if guard_exit_code != 0 and overall == 0:
            overall = 1

    if active_count == 0 and overall == 0:
        print("No active specialist roles were found; automatic gate completed as a verified no-op.")
        summary.append("- Active specialist roles found: 0")
        summary.append("- Result: success — verified no-op; no Candidate was authorized")
    else:
        summary.append(f"- Active specialist roles checked: {active_count}")
        summary.append(f"- Overall result: {'success' if overall == 0 else 'failed'}")
    append_step_summary(summary)
    return overall


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--workflow-sha", required=True)
    args = parser.parse_args(argv)
    try:
        return run_all_active(args.repo_root, args.workflow_sha)
    except (OSError, RuntimeError, ValueError, TypeError) as exc:
        print(f"ERROR AUTOMATIC_CANDIDATE_GATE: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
