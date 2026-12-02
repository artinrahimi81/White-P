#!/usr/bin/env python3
"""Fail closed unless a Task specialist is formally active before a new Candidate."""
from __future__ import annotations
import argparse, hashlib, re, sys
from pathlib import Path
DEVELOPMENT_ROOT = Path(__file__).resolve().parents[1]
if str(DEVELOPMENT_ROOT) not in sys.path:
    sys.path.insert(0, str(DEVELOPMENT_ROOT))
from tools.graph_guard import ROLE_IDS, extract_status_record, validate_candidate_role_activation  # noqa: E402
SHA1_RE = re.compile(r"^[0-9a-f]{40}$")
TASK_ID_RE = re.compile(r"^WP-[A-Z0-9]+(?:-[A-Z0-9]+)*-[0-9]{3}$")
def git_blob_sha(raw: bytes) -> str:
    """Return Git's SHA-1 object ID for the exact bytes of a blob."""
    header = f"blob {len(raw)}\0".encode("ascii")
    return hashlib.sha1(header + raw, usedforsecurity=False).hexdigest()
def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task_status", type=Path)
    parser.add_argument("--role-id", required=True)
    parser.add_argument("--expected-task-id")
    parser.add_argument("--expected-status-blob-sha")
    parser.add_argument("--expected-base-main-sha")
    args = parser.parse_args(argv)
    if args.expected_task_id and not TASK_ID_RE.fullmatch(args.expected_task_id):
        print("ERROR EXPECTED_TASK_ID_INVALID: expected a canonical White-P Task ID.", file=sys.stderr)
        return 2
    for value, label in ((args.expected_status_blob_sha, "status blob SHA"), (args.expected_base_main_sha, "immutable Base SHA")):
        if value is not None and not SHA1_RE.fullmatch(value):
            print(f"ERROR EXPECTED_SHA_INVALID: {label} must be a full lowercase Git SHA.", file=sys.stderr)
            return 2
    try:
        raw = args.task_status.read_bytes()
        markdown = raw.decode("utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"ERROR TASK_STATUS_READ: {exc}", file=sys.stderr)
        return 2
    actual_blob_sha = git_blob_sha(raw)
    if args.expected_status_blob_sha and actual_blob_sha != args.expected_status_blob_sha:
        print(f"ERROR TASK_STATUS_BLOB_SHA_MISMATCH: expected {args.expected_status_blob_sha}, found {actual_blob_sha}.", file=sys.stderr)
        return 2
    try:
        record = extract_status_record(markdown)
    except (ValueError, TypeError) as exc:
        print(f"ERROR TASK_STATUS_RECORD: {exc}", file=sys.stderr)
        return 2
    actual_task_id = record.get("task_id")
    if args.expected_task_id and actual_task_id != args.expected_task_id:
        print(f"ERROR TASK_ID_MISMATCH: expected {args.expected_task_id}, found {actual_task_id!r}.", file=sys.stderr)
        return 2
    if args.expected_base_main_sha:
        plan = record.get("execution_plan")
        team_execution = plan.get("team_execution") if isinstance(plan, dict) else None
        source_baseline = record.get("source_baseline")
        source_baseline = source_baseline if isinstance(source_baseline, dict) else {}
        team_execution = team_execution if isinstance(team_execution, dict) else {}
        expected = args.expected_base_main_sha
        actual_base = team_execution.get("base_main_sha")
        actual_snapshot = team_execution.get("snapshot_commit_sha")
        actual_source_base = source_baseline.get("main_commit_sha")
        if actual_base != expected:
            print(f"ERROR TASK_BASE_SHA_MISMATCH: expected {expected}, found {actual_base!r}.", file=sys.stderr)
            return 2
        if actual_snapshot != expected:
            print(f"ERROR TASK_SNAPSHOT_SHA_MISMATCH: expected {expected}, found {actual_snapshot!r}.", file=sys.stderr)
            return 2
        if actual_source_base != expected:
            print(f"ERROR TASK_SOURCE_BASE_SHA_MISMATCH: expected {expected}, found {actual_source_base!r}.", file=sys.stderr)
            return 2
    if args.role_id in ROLE_IDS and args.role_id != "senior-engineer":
        reviews = record.get("agent_reviews")
        matching = [item for item in reviews if isinstance(item, dict) and item.get("role_id") == args.role_id] if isinstance(reviews, list) else []
        if len(matching) != 1:
            print(f"ERROR ROLE_RECORD_CARDINALITY: {args.role_id} must have exactly one agent_reviews record; found {len(matching)}.")
            return 1
    findings = validate_candidate_role_activation(record, args.role_id)
    for item in findings:
        print(item)
    if findings:
        return 1
    print(f"Candidate Activation Gate: PASS task={actual_task_id} role={args.role_id} status_blob_sha={actual_blob_sha} base_main_sha={args.expected_base_main_sha or 'not_supplied'}.")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
