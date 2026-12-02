#!/usr/bin/env python3
"""Fail closed unless a Task specialist is formally active before a new Candidate."""
from __future__ import annotations
import argparse,sys
from pathlib import Path
from tools.graph_guard import extract_status_record,validate_candidate_role_activation
def main(argv=None):
 parser=argparse.ArgumentParser(description=__doc__); parser.add_argument("task_status",type=Path); parser.add_argument("--role-id",required=True); args=parser.parse_args(argv)
 try: record=extract_status_record(args.task_status.read_text(encoding="utf-8"))
 except (OSError,UnicodeError,ValueError) as exc: print(f"ERROR TASK_STATUS_READ: {exc}",file=sys.stderr); return 2
 findings=validate_candidate_role_activation(record,args.role_id)
 for item in findings: print(item)
 if findings: return 1
 print(f"Candidate Activation Gate: {args.role_id} is formally active for {record.get('task_id')}."); return 0
if __name__=="__main__": raise SystemExit(main())
