#!/usr/bin/env python3
"""Validate the CAS Coordinator lease, priority/FIFO queue and immutable version ledger."""
from __future__ import annotations
import argparse,json,re,sys
from datetime import datetime,timezone
from pathlib import Path
from typing import Any
VERSION_RE=re.compile(r"^v (\d+)\.(\d+)\.(\d+)$")
SHA_RE=re.compile(r"^[0-9a-f]{40}$")
PRIORITIES=("critical","high","normal","low")
def version_tuple(value):
 m=VERSION_RE.fullmatch(value or ""); return tuple(int(x) for x in m.groups()) if m else None
def parse_time(value):
 if not isinstance(value,str): return None
 try:
  dt=datetime.fromisoformat(value.replace("Z","+00:00")); return dt if dt.tzinfo is not None else None
 except ValueError: return None
def validate_legacy_lock(doc:Any,expected_repository:str|None=None,now:datetime|None=None)->list[str]:
 errors=[]
 if not isinstance(doc,dict): return ["LOCK_DOCUMENT_INVALID"]
 required=("schema_version","repository","target_branch","lock_ref","sequence","state","version_high_watermark","next_patch_version","active_lease","queued_operations","reservation_ledger","audit_events","stale_lock_recovery","queue_policy","queue_sequence")
 for key in required:
  if key not in doc: errors.append(f"LOCK_FIELD_MISSING: {key}")
 if errors: return errors
 if doc["schema_version"]!="1.0": errors.append("LOCK_SCHEMA_UNSUPPORTED")
 if expected_repository and doc["repository"]!=expected_repository: errors.append("LOCK_REPOSITORY_MISMATCH")
 if doc["target_branch"]!="main" or doc["lock_ref"]!="senior-validation/coordinator-lock": errors.append("LOCK_TARGET_OR_REF_INVALID")
 if doc["state"] not in {"held","released","recovery_required"}: errors.append("LOCK_STATE_INVALID")
 policy=doc["queue_policy"]
 expected={"ordering":"priority_then_fifo","priority_order":list(PRIORITIES),"max_open_coordinator_prs":1,"lease_duration_seconds":1800,"heartbeat_interval_seconds":300,"expiry_action":"recovery_required_no_automatic_release","retry_same_operation_id_reuses_reservation":True,"cancel_queued_by":"requester_or_project_owner","cancellation_after_lease":"forbidden_use_completion_or_recovery","reserve_version_on":"successful_cas_lease_acquisition","require_child_commit_of_exact_lock_head":True,"require_expected_sha_on_ref_update":True,"never_recycle_reserved_versions":True}
 if not isinstance(policy,dict): errors.append("QUEUE_POLICY_INVALID"); policy={}
 for key,value in expected.items():
  if policy.get(key)!=value: errors.append(f"QUEUE_POLICY_MISMATCH: {key}")
 if policy.get("max_open_coordinator_prs")!=1: errors.append("COORDINATOR_PR_LIMIT_MUST_REMAIN_ONE")
 recovery=doc["stale_lock_recovery"]
 if not isinstance(recovery,dict) or recovery.get("automatic_expiry") is not False: errors.append("AUTOMATIC_LEASE_EXPIRY_FORBIDDEN")
 ledger=doc["reservation_ledger"]
 if not isinstance(ledger,list): return errors+["RESERVATION_LEDGER_INVALID"]
 versions=[]; operations=[]
 for i,item in enumerate(ledger):
  if not isinstance(item,dict): errors.append(f"RESERVATION_ENTRY_INVALID: {i}"); continue
  v=item.get("version"); op=item.get("operation_id")
  if version_tuple(v) is None: errors.append(f"RESERVATION_VERSION_INVALID: {i}")
  else: versions.append(v)
  if not isinstance(op,str) or not op.strip(): errors.append(f"RESERVATION_OPERATION_ID_INVALID: {i}")
  else: operations.append(op)
  if item.get("state") not in {"reserved","consumed","cancelled"}: errors.append(f"RESERVATION_STATE_INVALID: {i}")
 if len(versions)!=len(set(versions)): errors.append("DUPLICATE_RESERVED_VERSION")
 if len(operations)!=len(set(operations)): errors.append("DUPLICATE_OPERATION_RESERVATION")
 high=version_tuple("v "+str(doc["version_high_watermark"])); nxt=version_tuple(doc["next_patch_version"])
 parsed=[version_tuple(v) for v in versions if version_tuple(v)]
 if high is None or (parsed and high<max(parsed)): errors.append("VERSION_HIGH_WATERMARK_BEHIND_LEDGER")
 if nxt is None or high is None or nxt<=high: errors.append("NEXT_PATCH_VERSION_NOT_MONOTONIC")
 queue=doc["queued_operations"]
 if not isinstance(queue,list): errors.append("QUEUE_INVALID"); queue=[]
 request_ids=[]; seqs=[]
 for i,item in enumerate(queue):
  if not isinstance(item,dict): errors.append(f"QUEUE_ENTRY_INVALID: {i}"); continue
  for key in ("request_id","operation_id","requested_by","owner_role","priority","requested_at","sequence","operation","state"):
   if key not in item: errors.append(f"QUEUE_FIELD_MISSING: {i}:{key}")
  if item.get("state") not in {"queued","cancelled"}: errors.append(f"QUEUE_STATE_INVALID: {i}")
  if item.get("priority") not in PRIORITIES: errors.append(f"QUEUE_PRIORITY_INVALID: {i}")
  if not parse_time(item.get("requested_at")): errors.append(f"QUEUE_TIMESTAMP_INVALID: {i}")
  if not isinstance(item.get("sequence"),int) or isinstance(item.get("sequence"),bool) or item["sequence"]<1: errors.append(f"QUEUE_SEQUENCE_INVALID: {i}")
  else: seqs.append(item["sequence"])
  request_ids.append(item.get("request_id"))
  if item.get("state")=="cancelled" and not all(isinstance(item.get(k),str) and item[k].strip() for k in ("cancelled_at","cancelled_by","cancellation_reason")): errors.append(f"QUEUE_CANCELLATION_AUDIT_MISSING: {i}")
 if len(request_ids)!=len(set(request_ids)): errors.append("DUPLICATE_QUEUE_REQUEST_ID")
 if len(seqs)!=len(set(seqs)): errors.append("DUPLICATE_QUEUE_SEQUENCE")
 if seqs and doc["queue_sequence"]<max(seqs): errors.append("QUEUE_SEQUENCE_HIGH_WATERMARK_BEHIND")
 active_queue=[x for x in queue if isinstance(x,dict) and x.get("state")=="queued"]
 ordered=sorted(active_queue,key=lambda x:(PRIORITIES.index(x["priority"]) if x.get("priority") in PRIORITIES else 99,x.get("sequence",0)))
 if [x.get("request_id") for x in active_queue]!=[x.get("request_id") for x in ordered]: errors.append("QUEUE_PRIORITY_FIFO_ORDER_INVALID")
 if len({x.get("operation_id") for x in active_queue})!=len(active_queue): errors.append("DUPLICATE_QUEUED_OPERATION_ID")
 if any(any(y.get("operation_id")==x.get("operation_id") for y in ledger if isinstance(y,dict)) for x in active_queue): errors.append("QUEUED_OPERATION_ALREADY_HAS_VERSION_RESERVATION")
 lease=doc["active_lease"]; reserved=[x for x in ledger if isinstance(x,dict) and x.get("state")=="reserved"]; state=doc["state"]
 if state in {"held","recovery_required"}:
  if not isinstance(lease,dict): errors.append("ACTIVE_LEASE_MISSING")
  else:
   for key in ("lease_id","owner_role","owner_account","operation_id","attempt_id","base_main_sha","reserved_version","coordinator_branch","acquired_at","last_heartbeat_at","expires_at","lease_duration_seconds","heartbeat_interval_seconds","pr_state","recovery_state"):
    if key not in lease: errors.append(f"LEASE_FIELD_MISSING: {key}")
   if not isinstance(lease.get("lease_id"),str) or not lease["lease_id"].startswith("COORD-") or str(lease.get("attempt_id","")).upper() not in lease.get("lease_id",""): errors.append("LEASE_IDENTITY_MISMATCH")
   if not SHA_RE.fullmatch(lease.get("base_main_sha") if isinstance(lease.get("base_main_sha"),str) else ""): errors.append("LEASE_BASE_SHA_INVALID")
   if lease.get("owner_role")!="senior-engineer" or not lease.get("owner_account") or not lease.get("operation_id"): errors.append("LEASE_OWNER_OR_OPERATION_INVALID")
   if lease.get("lease_duration_seconds")!=policy.get("lease_duration_seconds") or lease.get("heartbeat_interval_seconds")!=policy.get("heartbeat_interval_seconds"): errors.append("LEASE_DURATION_POLICY_MISMATCH")
   acquired,heartbeat,expires=(parse_time(lease.get(k)) for k in ("acquired_at","last_heartbeat_at","expires_at"))
   if not acquired or not heartbeat or not expires or not acquired<=heartbeat<=expires: errors.append("LEASE_TIMESTAMP_ORDER_INVALID")
   elif int((expires-heartbeat).total_seconds())!=lease.get("lease_duration_seconds"): errors.append("LEASE_EXPIRY_DURATION_MISMATCH")
   elif state=="held" and (now or datetime.now(timezone.utc))>=expires: errors.append("EXPIRED_LEASE_REQUIRES_RECOVERY")
   if lease.get("pr_state") not in {"not_open","open","merged"}: errors.append("LEASE_PR_STATE_INVALID")
   pr_state=lease.get("pr_state")
   if pr_state=="not_open":
    if lease.get("pr_number") is not None or any(lease.get(k) is not None for k in ("pr_url","pr_head_sha","pr_base_sha")): errors.append("LEASE_PR_METADATA_INCONSISTENT")
   elif pr_state in {"open","merged"}:
    if not isinstance(lease.get("pr_number"),int) or lease["pr_number"]<1: errors.append("LEASE_PR_METADATA_MISSING")
    expected_url=f"https://github.com/{doc['repository']}/pull/{lease.get('pr_number')}"
    if lease.get("pr_url")!=expected_url or not SHA_RE.fullmatch(lease.get("pr_head_sha") if isinstance(lease.get("pr_head_sha"),str) else "") or not SHA_RE.fullmatch(lease.get("pr_base_sha") if isinstance(lease.get("pr_base_sha"),str) else ""): errors.append("LEASE_PR_IDENTITY_INVALID")
    if lease.get("pr_base_sha")!=lease.get("base_main_sha"): errors.append("LEASE_PR_BASE_MISMATCH")
    if pr_state=="merged":
     if not SHA_RE.fullmatch(lease.get("merge_commit_sha") if isinstance(lease.get("merge_commit_sha"),str) else "") or not parse_time(lease.get("merged_at")): errors.append("LEASE_PR_MERGE_EVIDENCE_MISSING")
   matching=[x for x in reserved if x.get("operation_id")==lease.get("operation_id") and x.get("version")==lease.get("reserved_version")]
   if len(matching)!=1: errors.append("ACTIVE_LEASE_RESERVATION_MISMATCH")
   else:
    reservation=matching[0]
    if reservation.get("branch")!=lease.get("coordinator_branch"): errors.append("ACTIVE_LEASE_BRANCH_MISMATCH")
    if pr_state in {"open","merged"}:
     for field in ("pr_number","pr_url"):
      if reservation.get(field)!=lease.get(field): errors.append("LEASE_RESERVATION_PR_IDENTITY_MISMATCH")
     for lease_field,reservation_field in (("pr_head_sha","pr_head_sha"),("pr_base_sha","pr_base_sha")):
      if reservation.get(reservation_field)!=lease.get(lease_field): errors.append("LEASE_RESERVATION_PR_SHA_MISMATCH")
     ci_run_id=reservation.get("pr_ci_run_id")
     ci_conclusion=reservation.get("pr_ci_conclusion")
     if ci_run_id is not None and (not isinstance(ci_run_id,int) or ci_run_id<1 or ci_conclusion not in {"success","failure","cancelled"}): errors.append("LEASE_PR_CI_EVIDENCE_INVALID")
     if ci_conclusion=="success" and (reservation.get("pr_head_sha")!=lease.get("pr_head_sha") or reservation.get("pr_base_sha")!=lease.get("pr_base_sha")): errors.append("LEASE_PR_CI_SHA_MISMATCH")
     if pr_state=="merged" and (not isinstance(ci_run_id,int) or ci_conclusion!="success"): errors.append("LEASE_PR_CI_EVIDENCE_MISSING")
   if lease.get("recovery_state") not in {"not_required","recovery_required","recovered"}: errors.append("LEASE_RECOVERY_STATE_INVALID")
  if len(reserved)!=1: errors.append("SINGLE_ACTIVE_LEASE_MUST_HAVE_ONE_RESERVED_VERSION")
 elif state=="released":
  if lease is not None: errors.append("RELEASED_LOCK_HAS_ACTIVE_LEASE")
  if reserved: errors.append("RELEASED_LOCK_HAS_UNCONSUMED_RESERVATION")
 events=doc["audit_events"]
 if not isinstance(events,list): errors.append("AUDIT_LOG_INVALID"); events=[]
 sequences=[x.get("sequence") for x in events if isinstance(x,dict)]
 if sequences!=list(range(1,len(events)+1)) or doc["sequence"]!=len(events): errors.append("AUDIT_SEQUENCE_NOT_CONTIGUOUS")
 if events and any(not isinstance(x.get("event"),str) or not x["event"].strip() for x in events if isinstance(x,dict)): errors.append("AUDIT_EVENT_NAME_MISSING")
 return errors

def validate_lock(doc:Any,expected_repository:str|None=None,now:datetime|None=None)->list[str]:
 if isinstance(doc,dict) and doc.get("schema_version")=="2.0":
  root=Path(__file__).resolve().parents[1]
  if str(root) not in sys.path: sys.path.insert(0,str(root))
  try:
   from tools.coordinator_pool import validate_pool
  except ImportError as exc:
   return [f"COORDINATOR_POOL_IMPORT_FAILED: {exc}"]
  return validate_pool(doc,expected_repository,now)
 return validate_legacy_lock(doc,expected_repository,now)

def main(argv=None):
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument("lock_file",type=Path)
 parser.add_argument("--expected-repository")
 parser.add_argument("--pr-inventory-file",type=Path)
 parser.add_argument("--live-main-sha")
 parser.add_argument("--repo-root",type=Path)
 args=parser.parse_args(argv)
 try: doc=json.loads(args.lock_file.read_text(encoding="utf-8"))
 except (OSError,UnicodeError,json.JSONDecodeError) as exc: print(f"ERROR COORDINATOR_LOCK_READ: {exc}",file=sys.stderr); return 2
 errors=validate_lock(doc,args.expected_repository)
 if args.repo_root is not None:
  if not isinstance(doc,dict) or doc.get("schema_version")!="2.0":
   errors.append("REPOSITORY_VALIDATION_REQUIRES_COORDINATOR_POOL_SCHEMA_2")
  else:
   root=Path(__file__).resolve().parents[1]
   if str(root) not in sys.path:sys.path.insert(0,str(root))
   try:
    from tools.coordinator_pool import validate_pool_against_repository
    errors.extend(validate_pool_against_repository(doc,args.repo_root))
   except ImportError as exc:
    errors.append(f"COORDINATOR_POOL_IMPORT_FAILED: {exc}")
 if args.pr_inventory_file is not None or args.live_main_sha is not None:
  if args.pr_inventory_file is None or args.live_main_sha is None:
   errors.append("PR_INVENTORY_FILE_AND_LIVE_MAIN_SHA_MUST_BE_PROVIDED_TOGETHER")
  elif not isinstance(doc,dict) or doc.get("schema_version")!="2.0":
   errors.append("LIVE_PR_INVENTORY_REQUIRES_COORDINATOR_POOL_SCHEMA_2")
  else:
   try: inventory=json.loads(args.pr_inventory_file.read_text(encoding="utf-8"))
   except (OSError,UnicodeError,json.JSONDecodeError) as exc:
    errors.append(f"PR_INVENTORY_READ_FAILED: {exc}")
   else:
    root=Path(__file__).resolve().parents[1]
    if str(root) not in sys.path: sys.path.insert(0,str(root))
    try:
     from tools.coordinator_pool import validate_pr_inventory
     errors.extend(validate_pr_inventory(doc,inventory,args.live_main_sha))
    except ImportError as exc:
     errors.append(f"COORDINATOR_POOL_IMPORT_FAILED: {exc}")
 for error in errors: print("ERROR "+error)
 print(f"Coordinator Guard: {len(errors)} error(s)."); return 1 if errors else 0
if __name__=="__main__": raise SystemExit(main())
