#!/usr/bin/env python3
"""Four independently leased Task Coordinators, a short-CAS Global Controller and one Integration Controller.

Candidate output paths remain Task-claimed. The Coordinator may additionally update only
that Task's exact task-status.md path in its Task PR. The global dependency graph and
other shared control-plane paths remain serialized and are never changed by Task PRs.
Graph status finalization therefore requires a separately controlled, exclusive control
operation after Task PRs close.
"""
from __future__ import annotations
import argparse, copy, json, re, sys, subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

SHA=re.compile(r"^[0-9a-f]{40}$")
TASK=re.compile(r"^WP-[A-Z0-9]+(?:-[A-Z0-9]+)*-[0-9]{3}$")
TASK_BRANCH=re.compile(r"^senior-validation/(WP-[A-Z0-9]+(?:-[A-Z0-9]+)*-[0-9]{3})/attempt-[0-9]{3}$")
CONTROL_BRANCH=re.compile(r"^senior-validation/(governance|bootstrap)/[A-Z0-9-]+/attempt-[0-9]{3}$")
VERSION=re.compile(r"^v ([0-9]+)\.([0-9]+)\.([0-9]+)$")
SLOTS=tuple(f"COORD-{i:02d}" for i in range(1,5))
ROLE_IDS=("execution-engineer","qa-testing-engineer","safety-engineer","project-structure-engineer","design-engineer","ux-interaction-engineer","feasibility-engineer","idea-alignment-engineer","project-mapping-engineer")
PRIORITIES=("critical","high","normal","low")
SERIAL_PATHS=(
 "Production/Development/dependency-graph.json","Production/Development/task-catalog.md",
 "Production/Development/task-status-template.md","Production/Development/team-registry.json",
 "Production/Development/main-only-integration-protocol.md","Production/Development/agents",
 "Production/Development/tools","Production/Development/tests","Production/Development/base-documents",
 "Production/Development/execution-work-breakdown","Production/task-decomposition",".github/workflows",
 "Production/Development/team-readiness-history.md","Production/Development/github-api-snapshot-execution.md",
 "Production/Development/product-delivery-contract.json")

class TransitionError(ValueError): pass
def clone(x): return copy.deepcopy(x)
def ts(v=None):
 if v is None: return datetime.now(timezone.utc)
 if isinstance(v,datetime): d=v
 elif isinstance(v,str):
  try: d=datetime.fromisoformat(v.replace("Z","+00:00"))
  except ValueError as ex: raise TransitionError("invalid ISO-8601 timestamp") from ex
 else: raise TransitionError("timestamp must be ISO-8601 text or datetime")
 if d.tzinfo is None: raise TransitionError("timestamp needs timezone")
 return d.astimezone(timezone.utc)
def parse_ts(v):
 try: return ts(v)
 except (TypeError,TransitionError): return None
def iso(v): return v.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00","Z")
def valid_sha(v): return isinstance(v,str) and SHA.fullmatch(v) is not None
def need_sha(v,n):
 if not valid_sha(v): raise TransitionError(f"{n} must be a full lowercase Git SHA")
 return v
def vtuple(v):
 m=VERSION.fullmatch(v) if isinstance(v,str) else None
 return tuple(map(int,m.groups())) if m else None
def vnext(v):
 x=vtuple(v)
 if x is None: raise TransitionError("invalid next patch version")
 return f"v {x[0]}.{x[1]}.{x[2]+1}"
def overlap(a,b):
 a=a.strip("/"); b=b.strip("/")
 return a==b or a.startswith(b+"/") or b.startswith(a+"/")
def slot(d,cid):
 rows=[x for x in d.get("task_coordinators",[]) if isinstance(x,dict) and x.get("coordinator_id")==cid]
 if len(rows)!=1: raise TransitionError(f"unknown or duplicate Coordinator slot: {cid}")
 return rows[0]
def event(d,name,now,**fields):
 d["sequence"]+=1
 d["audit_events"].append({"sequence":d["sequence"],"event":name,"at":iso(now),**fields})
def ledger(d,op):
 rows=[x for x in d["reservation_ledger"] if isinstance(x,dict) and x.get("operation_id")==op]
 if len(rows)!=1: raise TransitionError(f"reservation not uniquely found: {op}")
 return rows[0]
def reserve_version(d,op,task_id,coord_id,attempt,purpose,branch,base,now):
 if any(x.get("operation_id")==op for x in d["reservation_ledger"]): raise TransitionError("operation already has a version")
 v=d["next_patch_version"]; n=vtuple(v); high=vtuple("v "+d["version_high_watermark"])
 if n is None or high is None or n<=high: raise TransitionError("next version is not above high-watermark")
 d["reservation_ledger"].append({"version":v,"operation_id":op,"task_id":task_id,"coordinator_id":coord_id,
  "attempt_id":attempt,"purpose":purpose,"state":"reserved","branch":branch,"base_main_sha":need_sha(base,"base"),"reserved_at":iso(now)})
 d["version_high_watermark"]=f"{n[0]}.{n[1]}.{n[2]}"; d["next_patch_version"]=vnext(v)
 return v

def assignment_errors(a):
 e=[]
 if not isinstance(a,dict): return ["assignment must be an object"]
 req=("task_id","team_id","batch_id","wave_id","workspace_id","base_main_sha","snapshot_commit_sha",
 "snapshot_tree_sha","task_status_source_commit_sha","task_status_blob_sha","claimed_paths",
 "owned_contract_ids","consumed_contract_ids","exclusive_resource_claims","readiness_evidence")
 e += [f"{k} missing" for k in req if k not in a]
 if e:return e
 if not isinstance(a["task_id"],str) or not TASK.fullmatch(a["task_id"]):e.append("Task ID invalid")
 for k in ("team_id","batch_id","wave_id","workspace_id"):
  if not isinstance(a[k],str) or not a[k].strip():e.append(f"{k} must be non-empty text")
 if not isinstance(a["batch_id"],str) or not re.fullmatch(r"BATCH-[0-9]{8}-[0-9]{3}",a["batch_id"]):e.append("Batch ID invalid")
 for k in ("base_main_sha","snapshot_commit_sha","snapshot_tree_sha","task_status_source_commit_sha","task_status_blob_sha"):
  if not valid_sha(a[k]):e.append(f"{k} must be a full Git SHA")
 if a["snapshot_commit_sha"]!=a["base_main_sha"]:e.append("snapshot Commit must equal immutable Task Base")
 paths=a["claimed_paths"]
 if not isinstance(paths,list) or any(not isinstance(p,str) or not p.strip() for p in paths):e.append("claimed_paths must be a string array")
 else:
  if len(paths)!=len(set(paths)):e.append("claimed_paths duplicated")
  for p in paths:
   if p.startswith("/") or "\\" in p or any(x in {"",".",".."} for x in p.split("/")):e.append(f"invalid claimed path: {p}")
   if any(overlap(p,x) for x in SERIAL_PATHS):e.append(f"Coordinator-serialized path claimed: {p}")
 for k in ("owned_contract_ids","consumed_contract_ids","exclusive_resource_claims"):
  v=a[k]
  if not isinstance(v,list) or any(not isinstance(x,str) or not x.strip() for x in v):e.append(f"{k} must be a string array")
  elif len(v)!=len(set(v)):e.append(f"{k} duplicated")
 ev=a["readiness_evidence"]
 if not isinstance(ev,dict):e.append("readiness_evidence must be an object")
 else:
  for k in ("owner_authorized","prerequisites_satisfied","same_wave_confirmed","batch_manifest_verified","claimed_paths_disjoint","contract_owners_unique","exclusive_resources_disjoint","workspace_unique"):
   if ev.get(k) is not True:e.append(f"readiness_evidence.{k} must be true")
  refs=ev.get("evidence_refs")
  if not isinstance(refs,list) or not refs or any(not isinstance(x,str) or not x.strip() for x in refs):e.append("evidence_refs must be non-empty")
  pre=ev.get("prerequisites",[])
  if not isinstance(pre,list):e.append("prerequisites must be an array");pre=[]
  elif any(not isinstance(x,dict) or x.get("validation_status")!="validated" or x.get("observed_predecessor_status")!="done" for x in pre):
   e.append("every prerequisite must be validated against a done predecessor")
  dependencies=ev.get("contract_dependencies",[])
  if not isinstance(dependencies,list):e.append("contract_dependencies must be an array");dependencies=[]
  consumed={item for item in a["consumed_contract_ids"] if isinstance(item,str)} if isinstance(a["consumed_contract_ids"],list) else set()
  owned={item for item in a["owned_contract_ids"] if isinstance(item,str)} if isinstance(a["owned_contract_ids"],list) else set()
  if consumed & owned:
   e.append("a Task cannot both own and consume the same Contract ID")
  dependency_ids=[]
  for dependency in dependencies:
   if not isinstance(dependency,dict):
    e.append("contract dependency evidence entries must be objects")
    continue
   contract_id=dependency.get("contract_id")
   provider_task_id=dependency.get("provider_task_id")
   if not isinstance(contract_id,str) or not contract_id.strip() or contract_id not in consumed:
    e.append("contract dependency evidence must reference an exact consumed Contract ID")
   else:
    dependency_ids.append(contract_id)
   if not isinstance(provider_task_id,str) or not TASK.fullmatch(provider_task_id) or provider_task_id==a["task_id"]:
    e.append("contract dependency must identify a different canonical provider Task ID")
   if dependency.get("provider_graph_status")!="done" or dependency.get("provider_integration_status")!="integrated":
    e.append("consumed Contract provider must be graph-done and integrated on main")
   if dependency.get("provider_contract_owner_verified") is not True:
    e.append("consumed Contract provider ownership must be independently verified")
   if dependency.get("direct_graph_prerequisite") is not True or dependency.get("validation_status")!="validated":
    e.append("consumed Contract must be a directly validated graph prerequisite")
   if not isinstance(dependency.get("provider_task_status_blob_sha"),str) or not SHA.fullmatch(dependency["provider_task_status_blob_sha"]):
    e.append("contract provider Task Status blob SHA must be exact")
   if not isinstance(dependency.get("provider_main_integration_commit_sha"),str) or not SHA.fullmatch(dependency["provider_main_integration_commit_sha"]):
    e.append("contract provider main integration SHA must be exact")
   refs=dependency.get("evidence_refs")
   if not isinstance(refs,list) or not refs or any(not isinstance(item,str) or not item.strip() for item in refs):
    e.append("contract dependency evidence_refs must be a non-empty string array")
   if isinstance(provider_task_id,str) and not any(isinstance(item,dict) and item.get("task_id")==provider_task_id and item.get("validation_status")=="validated" and item.get("observed_predecessor_status")=="done" for item in pre):
    e.append("Contract provider must also appear as a validated direct Task prerequisite")
  if len(dependency_ids)!=len(set(dependency_ids)):
   e.append("contract_dependencies must not duplicate a consumed Contract ID")
  if consumed-set(dependency_ids):
   e.append("every consumed Contract ID requires its own provider and direct-prerequisite evidence")
 return e

def _validate_slots(d,now,e):
 ss=d.get("task_coordinators")
 if not isinstance(ss,list) or len(ss)!=4:e.append("POOL_MUST_HAVE_EXACTLY_FOUR_SLOTS");return
 if tuple(x.get("coordinator_id") for x in ss if isinstance(x,dict))!=SLOTS:e.append("COORDINATOR_SLOT_IDS_OR_ORDER_INVALID")
 occupied=[]; tids=[]; workspaces=[]; waves=set(); claims=[]; pr_claims=[]; contract_owners={}; consumed_contracts=[]; resources={}; openprs=[]; nums=set(); branches=set()
 for s in ss:
  if not isinstance(s,dict):e.append("SLOT_INVALID");continue
  cid=s.get("coordinator_id"); state=s.get("state"); a=s.get("assignment"); l=s.get("lease"); p=s.get("pull_request")
  if state not in {"idle","adoption_required","adoption_blocked","active","recovery_required"}:e.append(f"{cid}: SLOT_STATE_INVALID")
  if state=="idle":
   if any(x is not None for x in (a,l,p)):e.append(f"{cid}: idle slot must be empty")
   continue
  occupied.append(s)
  if not isinstance(a,dict):e.append(f"{cid}: assignment required");continue
  e += [f"{cid}: {x}" for x in assignment_errors(a)]
  tid=a.get("task_id")
  if tid in tids:e.append(f"DUPLICATE_ACTIVE_TASK_ID: {tid}")
  tids.append(tid)
  ws=a.get("workspace_id")
  if ws in workspaces:e.append(f"DUPLICATE_ACTIVE_WORKSPACE: {ws}")
  workspaces.append(ws)
  wave=a.get("wave_id")
  if isinstance(wave,str):waves.add(wave)
  if state in {"active","recovery_required"}:
   if not isinstance(l,dict):e.append(f"{cid}: active slot requires Lease")
   else:
    for k in ("lease_id","operation_id","attempt_id","owner_role","owner_account","acquired_at","last_heartbeat_at","expires_at","lease_duration_seconds","heartbeat_interval_seconds"):
     if k not in l:e.append(f"{cid}: lease field missing {k}")
    if not isinstance(l.get("lease_id"),str) or not l["lease_id"].startswith(cid+"-"):e.append(f"{cid}: Lease ID must be slot-scoped")
    if l.get("owner_role")!="senior-engineer" or not l.get("owner_account"):e.append(f"{cid}: Lease owner invalid")
    expected_operation=f"TASK:{tid}:{l.get('attempt_id')}"
    expected_adoption=f"ADOPT:{tid}:{l.get('attempt_id')}"
    if l.get("operation_id") not in {expected_operation,expected_adoption}:e.append(f"{cid}: Lease operation does not match exact Task/Attempt")
    ac=parse_ts(l.get("acquired_at"));hb=parse_ts(l.get("last_heartbeat_at"));ex=parse_ts(l.get("expires_at"))
    if not ac or not hb or not ex or not ac<=hb<=ex:e.append(f"{cid}: Lease timestamps invalid")
    elif not isinstance(l.get("lease_duration_seconds"),int) or int((ex-hb).total_seconds())!=l["lease_duration_seconds"]:e.append(f"{cid}: Lease duration mismatch")
    # An expired Task Lease consumes its slot but must not invalidate unrelated slots.
    # The owning slot's _lease/heartbeat/recovery transition blocks only its own work.
  elif l is not None:e.append(f"{cid}: adoption slot cannot claim a Lease")
  blockers=s.get("adoption_blockers",[])
  if state=="adoption_blocked" and (not isinstance(blockers,list) or not blockers):e.append(f"{cid}: adoption blocker evidence required")
  if state!="adoption_blocked" and blockers not in (None,[]):e.append(f"{cid}: unexpected adoption blockers")
  for path in a.get("claimed_paths",[]) if isinstance(a.get("claimed_paths"),list) else []:
   if not isinstance(path,str):continue
   for old,oldtid in claims:
    if overlap(path,old):e.append(f"ACTIVE_TASK_PATH_COLLISION: {oldtid} vs {tid}: {path}")
   claims.append((path,tid))
  for item in a.get("owned_contract_ids",[]) if isinstance(a.get("owned_contract_ids"),list) else []:
   if not isinstance(item,str):continue
   if item in contract_owners and contract_owners[item]!=tid:
    e.append(f"ACTIVE_CONTRACT_OWNER_COLLISION: {item} is owned by both {contract_owners[item]} and {tid}")
   contract_owners[item]=tid
  for item in a.get("consumed_contract_ids",[]) if isinstance(a.get("consumed_contract_ids"),list) else []:
   consumed_contracts.append((tid,item,a))
  for item in a.get("exclusive_resource_claims",[]) if isinstance(a.get("exclusive_resource_claims"),list) else []:
   if not isinstance(item,str):continue
   if item in resources and resources[item]!=tid:e.append(f"ACTIVE_RESOURCE_COLLISION: {item}")
   resources[item]=tid
  if p is not None:
   if not isinstance(p,dict):e.append(f"{cid}: PR must be object or null");continue
   if p.get("task_id")!=tid or p.get("coordinator_id")!=cid:e.append(f"{cid}: PR ownership mismatch")
   if p.get("state") not in {"open","merged_pending_post_ci"}:e.append(f"{cid}: PR state invalid")
   num=p.get("number")
   if not isinstance(num,int) or isinstance(num,bool) or num<1:e.append(f"{cid}: PR number invalid")
   elif num in nums:e.append(f"DUPLICATE_TASK_PR_NUMBER: {num}")
   nums.add(num)
   bm=TASK_BRANCH.fullmatch(p.get("branch_name","")) if isinstance(p.get("branch_name"),str) else None
   if not bm or bm.group(1)!=tid:e.append(f"{cid}: PR branch must match Task ID")
   elif p["branch_name"] in branches:e.append(f"DUPLICATE_TASK_PR_BRANCH: {p['branch_name']}")
   branches.add(p.get("branch_name"))
   if isinstance(l,dict):
    if p.get("attempt_id")!=l.get("attempt_id") or p.get("branch_name")!=f"senior-validation/{tid}/{l.get('attempt_id')}":
     e.append(f"{cid}: PR branch/Attempt must match exact Task Lease Attempt")
   if not isinstance(p.get("url"),str) or p["url"]!=f"https://github.com/{d.get('repository')}/pull/{num}":e.append(f"{cid}: PR URL invalid")
   for k in ("head_sha","base_sha","candidate_sha","candidate_parent_sha"):
    if not valid_sha(p.get(k)):e.append(f"{cid}: PR {k} invalid")
   if p.get("candidate_parent_sha")!=a.get("base_main_sha"):e.append(f"{cid}: Candidate parent differs from immutable Task Base")
   if p.get("ci_status") not in {"not_run","pending","passed","failed"}:e.append(f"{cid}: PR CI state invalid")
   if not isinstance(p.get("needs_revalidation"),bool):e.append(f"{cid}: needs_revalidation must be boolean")
   path_fields=("candidate_changed_paths","coordinator_changed_paths","changed_paths")
   path_values={}
   path_types_valid=True
   for field in path_fields:
    value=p.get(field)
    if not isinstance(value,list):
     e.append(f"{cid}: PR {field} must be an array")
     value=[];path_types_valid=False
    elif any(not isinstance(path,str) or not path.strip() for path in value):
     e.append(f"{cid}: PR {field} must contain only non-empty strings")
     value=[];path_types_valid=False
    path_values[field]=value
   if not isinstance(p.get("revision_history"),list):
    e.append(f"{cid}: PR revision_history must be an array")
   candidate_paths=path_values["candidate_changed_paths"]
   coordinator_paths=path_values["coordinator_changed_paths"]
   full_paths=path_values["changed_paths"]
   if path_types_valid:
    if len(full_paths)!=len(set(full_paths)):e.append(f"{cid}: PR changed paths duplicated")
    if set(full_paths)!=set(candidate_paths+coordinator_paths):e.append(f"{cid}: full PR changed paths differ from Candidate plus Coordinator paths")
   task_status_path=f"Production/Development/Tasks/{tid}/task-status.md"
   if any(path!=task_status_path for path in coordinator_paths):e.append(f"{cid}: Coordinator may update only its own exact Task Status path")
   for path in candidate_paths:
    if not any(path==claim or path.startswith(claim.rstrip("/")+"/") for claim in a.get("claimed_paths",[])):
     e.append(f"{cid}: Candidate changed an unclaimed path: {path}")
   for path in full_paths:
    if any(overlap(path,shared) for shared in SERIAL_PATHS):e.append(f"{cid}: PR changed a serialized Coordinator path: {path}")
    for prior,prior_tid in pr_claims:
     if overlap(path,prior):e.append(f"TASK_PR_CHANGED_PATH_COLLISION: {prior_tid} and {tid}: {path}")
    pr_claims.append((path,tid))
   if p.get("ci_status")=="passed":
    rid=p.get("ci_run_id")
    if not isinstance(rid,int) or isinstance(rid,bool) or rid<1 or p.get("ci_conclusion")!="success" or p.get("ci_url")!=f"https://github.com/{d.get('repository')}/actions/runs/{rid}":e.append(f"{cid}: exact PR CI evidence invalid")
    if p.get("needs_revalidation"):e.append(f"{cid}: stale PR cannot be merge-ready")
   elif any(p.get(field) is not None for field in ("ci_run_id","ci_url","ci_conclusion")):
    if p.get("ci_status") in {"not_run","pending"}:e.append(f"{cid}: non-passed CI state cannot retain a completed CI result")
   if vtuple(p.get("reserved_version")) is None:e.append(f"{cid}: reserved PR version invalid")
   if p.get("state")=="open":openprs.append((cid,tid,p))
 consumed_provider_by_id={}
 for consumer_task_id,contract_id,consumer_assignment in consumed_contracts:
  if not isinstance(contract_id,str):
   e.append(f"{consumer_task_id}: consumed Contract ID must be text")
   continue
  readiness=consumer_assignment.get("readiness_evidence")
  evidence=readiness.get("contract_dependencies",[]) if isinstance(readiness,dict) else []
  if not isinstance(evidence,list):
   e.append(f"{consumer_task_id}: contract_dependencies must be an array")
   continue
  matching=[item for item in evidence if isinstance(item,dict) and item.get("contract_id")==contract_id]
  if len(matching)!=1:
   e.append(f"{consumer_task_id}: consumed Contract {contract_id} requires exactly one provider evidence record")
   continue
  provider_task_id=matching[0].get("provider_task_id")
  if provider_task_id in tids:
   e.append(f"{consumer_task_id}: Contract {contract_id} provider {provider_task_id} is still active and cannot be consumed")
  recorded_owner=contract_owners.get(contract_id)
  if recorded_owner is not None and recorded_owner!=provider_task_id:
   e.append(f"{consumer_task_id}: Contract {contract_id} provider evidence conflicts with active owner {recorded_owner}")
  prior_provider=consumed_provider_by_id.get(contract_id)
  if prior_provider is not None and prior_provider!=provider_task_id:
   e.append(f"{consumer_task_id}: Contract {contract_id} is attributed to multiple providers")
  consumed_provider_by_id[contract_id]=provider_task_id
 if len(occupied)>4:e.append("ACTIVE_TASK_COORDINATOR_LIMIT_EXCEEDED")
 if len(waves)>1:e.append("ACTIVE_TASKS_MUST_SHARE_ONE_GRAPH_WAVE")
 if len(openprs)>4:e.append("TASK_VALIDATION_PR_LIMIT_EXCEEDED")
 if d.get("global_controller",{}).get("control_operation") is not None and openprs:e.append("CONTROL_PLANE_PR_CANNOT_COEXIST_WITH_TASK_PRS")

def validate_pool(d:Any,expected_repository:str|None=None,now:datetime|None=None)->list[str]:
 e=[]
 if not isinstance(d,dict):return ["POOL_DOCUMENT_INVALID"]
 required=("schema_version","repository","target_branch","lock_ref","sequence","state","version_high_watermark","next_patch_version","capacity","global_controller","task_coordinators","integration_controller","reservation_ledger","audit_events","stale_lock_recovery")
 for k in required:
  if k not in d:e.append(f"POOL_FIELD_MISSING: {k}")
 if e:return e
 if d.get("schema_version")!="2.0":e.append("POOL_SCHEMA_UNSUPPORTED")
 if expected_repository and d.get("repository")!=expected_repository:e.append("POOL_REPOSITORY_MISMATCH")
 if d.get("target_branch")!="main" or d.get("lock_ref")!="senior-validation/coordinator-lock":e.append("POOL_TARGET_OR_LOCK_REF_INVALID")
 if d.get("state") not in {"ready","control_operation_held","recovery_required"}:e.append("POOL_STATE_INVALID")
 now=now or datetime.now(timezone.utc)
 cap=d.get("capacity")
 expected={"max_task_coordinators":4,"max_active_tasks":4,"max_open_task_validation_prs":4,"max_open_control_plane_prs":1,"max_concurrent_main_merges":1,"require_distinct_task_ids":True,"require_one_graph_wave":True,"control_plane_prs_exclusive":True,"task_validation_prs_exclusive_per_task":True}
 if not isinstance(cap,dict):e.append("POOL_CAPACITY_INVALID");cap={}
 for k,v in expected.items():
  if cap.get(k)!=v:e.append(f"POOL_CAPACITY_POLICY_MISMATCH: {k}")
 gc=d.get("global_controller")
 if not isinstance(gc,dict):e.append("GLOBAL_CONTROLLER_INVALID");gc={}
 if gc.get("admission_lock") is not None:e.append("GLOBAL_ADMISSION_LOCK_MUST_BE_SHORT_CAS_ONLY")
 q=gc.get("queue")
 if not isinstance(q,list):e.append("GLOBAL_QUEUE_INVALID");q=[]
 queued=[x for x in q if isinstance(x,dict) and x.get("state")=="queued"]
 for index,item in enumerate(q):
  if not isinstance(item,dict):e.append(f"GLOBAL_QUEUE_ENTRY_INVALID: {index}");continue
  if not isinstance(item.get("request_id"),str) or not item["request_id"].strip():e.append(f"GLOBAL_QUEUE_REQUEST_ID_INVALID: {index}")
  if not isinstance(item.get("operation_id"),str) or not item["operation_id"].strip():e.append(f"GLOBAL_QUEUE_OPERATION_ID_INVALID: {index}")
  if item.get("priority") not in PRIORITIES:e.append(f"GLOBAL_QUEUE_PRIORITY_INVALID: {index}")
  if not isinstance(item.get("sequence"),int) or isinstance(item.get("sequence"),bool) or item["sequence"]<1:e.append(f"GLOBAL_QUEUE_SEQUENCE_INVALID: {index}")
 ordered=sorted(queued,key=lambda x:(PRIORITIES.index(x.get("priority")) if x.get("priority") in PRIORITIES else 99,x.get("sequence") if isinstance(x.get("sequence"),int) and not isinstance(x.get("sequence"),bool) else 0))
 if [x.get("request_id") for x in queued]!=[x.get("request_id") for x in ordered]:e.append("GLOBAL_QUEUE_PRIORITY_FIFO_INVALID")
 qseq=gc.get("queue_sequence"); sq=[x.get("sequence") for x in q if isinstance(x,dict) and isinstance(x.get("sequence"),int) and not isinstance(x.get("sequence"),bool)]
 if not isinstance(qseq,int) or (sq and qseq<max(sq)):e.append("GLOBAL_QUEUE_SEQUENCE_INVALID")
 control=gc.get("control_operation")
 if control is not None:
  if not isinstance(control,dict):e.append("CONTROL_OPERATION_INVALID")
  else:
   for k in ("operation_id","lease_id","attempt_id","owner_role","owner_account","purpose","base_main_sha","branch_head_sha","reserved_version","branch_name","state","acquired_at","last_heartbeat_at","expires_at","lease_duration_seconds","heartbeat_interval_seconds","pull_request"):
    if k not in control:e.append(f"CONTROL_OPERATION_FIELD_MISSING: {k}")
   if control.get("owner_role")!="senior-engineer" or not control.get("owner_account"):e.append("CONTROL_OPERATION_OWNER_INVALID")
   if control.get("purpose") not in {"governance","bootstrap","recovery","role_activation"}:e.append("CONTROL_OPERATION_PURPOSE_INVALID")
   if not valid_sha(control.get("base_main_sha")):e.append("CONTROL_OPERATION_BASE_INVALID")
   if not valid_sha(control.get("branch_head_sha")):e.append("CONTROL_OPERATION_BRANCH_HEAD_INVALID")
   if vtuple(control.get("reserved_version")) is None:e.append("CONTROL_OPERATION_VERSION_INVALID")
   if not isinstance(control.get("branch_name"),str) or not (CONTROL_BRANCH.fullmatch(control["branch_name"]) or re.fullmatch(r"senior-validation/recovery/[A-Z0-9-]+/attempt-[0-9]{3}",control["branch_name"])):e.append("CONTROL_OPERATION_BRANCH_INVALID")
   if control.get("state") not in {"reserved","open","merge_in_progress","recovery_required","merged_pending_post_ci"}:e.append("CONTROL_OPERATION_STATE_INVALID")
   ac=parse_ts(control.get("acquired_at"));hb=parse_ts(control.get("last_heartbeat_at"));ex=parse_ts(control.get("expires_at"))
   if not ac or not hb or not ex or not ac<=hb<=ex:e.append("CONTROL_OPERATION_TIMESTAMPS_INVALID")
   elif not isinstance(control.get("lease_duration_seconds"),int) or int((ex-hb).total_seconds())!=control.get("lease_duration_seconds"):e.append("CONTROL_OPERATION_DURATION_MISMATCH")
   elif control.get("state") in {"reserved","open"} and now>=ex:e.append("EXPIRED_CONTROL_OPERATION_REQUIRES_RECOVERY")
   elif control.get("state")=="recovery_required" and d.get("state")!="recovery_required":e.append("CONTROL_RECOVERY_STATE_MISMATCH")
   elif control.get("state")!="recovery_required" and d.get("state")=="recovery_required":e.append("CONTROL_RECOVERY_STATE_MISMATCH")
   p=control.get("pull_request")
   if not isinstance(p,dict):e.append("CONTROL_OPERATION_PR_INVALID")
   elif p.get("state")=="not_created":
    if any(p.get(k) is not None for k in ("number","url","head_sha","base_sha","ci_run_id","merge_commit_sha")):e.append("CONTROL_PR_EMPTY_METADATA_INVALID")
   elif p.get("state") in {"open","merged_pending_post_ci"}:
    if not isinstance(p.get("number"),int) or p.get("number")<1:e.append("CONTROL_PR_NUMBER_INVALID")
    if p.get("url")!=f"https://github.com/{d.get('repository')}/pull/{p.get('number')}":e.append("CONTROL_PR_URL_INVALID")
    if not valid_sha(p.get("head_sha")) or not valid_sha(p.get("base_sha")):e.append("CONTROL_PR_SHA_INVALID")
    if p.get("base_sha")!=control.get("base_main_sha"):e.append("CONTROL_PR_BASE_MISMATCH")
    if p.get("branch_name")!=control.get("branch_name"):e.append("CONTROL_PR_BRANCH_MISMATCH")
    if p.get("head_sha")!=control.get("branch_head_sha"):e.append("CONTROL_PR_HEAD_MISMATCH")
   else:e.append("CONTROL_PR_STATE_INVALID")
   if control.get("purpose")=="role_activation":
    activation=control.get("role_activation")
    if not isinstance(activation,dict):
     e.append("ROLE_ACTIVATION_RECORD_INVALID")
    else:
     fields=("task_id","coordinator_id","role_id","task_status_source_commit_sha","task_status_blob_sha","work_log_path","task_status_path","readiness_history_path","changed_paths","activated_at")
     for key in fields:
      if key not in activation:e.append(f"ROLE_ACTIVATION_FIELD_MISSING: {key}")
     tid=activation.get("task_id");cid=activation.get("coordinator_id");role=activation.get("role_id")
     if not isinstance(tid,str) or not TASK.fullmatch(tid):e.append("ROLE_ACTIVATION_TASK_ID_INVALID")
     if cid not in SLOTS:e.append("ROLE_ACTIVATION_COORDINATOR_INVALID")
     if role not in ROLE_IDS:e.append("ROLE_ACTIVATION_ROLE_INVALID")
     if isinstance(tid,str) and isinstance(role,str):
      expected_operation=f"ROLE-ACTIVATION:{tid}:{role}:{control.get('attempt_id')}"
      if control.get("operation_id")!=expected_operation:e.append("ROLE_ACTIVATION_OPERATION_ID_INVALID")
      expected_branch=f"senior-validation/governance/ROLE-ACTIVATION-{tid.upper()}-{role.upper()}/{control.get('attempt_id')}"
      if control.get("branch_name")!=expected_branch:e.append("ROLE_ACTIVATION_BRANCH_IDENTITY_INVALID")
      expected_status=f"Production/Development/Tasks/{tid}/task-status.md"
      expected_log=f"Production/Development/Tasks/{tid}/{role}/work-log.md"
      if activation.get("task_status_path")!=expected_status:e.append("ROLE_ACTIVATION_TASK_STATUS_PATH_INVALID")
      if activation.get("work_log_path")!=expected_log:e.append("ROLE_ACTIVATION_WORK_LOG_PATH_INVALID")
     if activation.get("readiness_history_path")!="Production/Development/team-readiness-history.md":e.append("ROLE_ACTIVATION_HISTORY_PATH_INVALID")
     changed=activation.get("changed_paths")
     if changed!=[activation.get("task_status_path"),activation.get("readiness_history_path")]:e.append("ROLE_ACTIVATION_CHANGED_PATHS_INVALID")
     if not valid_sha(activation.get("task_status_source_commit_sha")) or not valid_sha(activation.get("task_status_blob_sha")):e.append("ROLE_ACTIVATION_SOURCE_PROVENANCE_INVALID")
     try:
      assigned=slot(d,cid).get("assignment")
      lease=slot(d,cid).get("lease")
      if not isinstance(assigned,dict) or assigned.get("task_id")!=tid:e.append("ROLE_ACTIVATION_SLOT_TASK_MISMATCH")
      else:
       if assigned.get("task_status_source_commit_sha")!=activation.get("task_status_source_commit_sha") or assigned.get("task_status_blob_sha")!=activation.get("task_status_blob_sha"):e.append("ROLE_ACTIVATION_TASK_STATUS_BASELINE_MISMATCH")
      if not isinstance(lease,dict) or slot(d,cid).get("state")!="active":e.append("ROLE_ACTIVATION_TASK_SLOT_NOT_ACTIVE")
     except (TransitionError,TypeError):
      e.append("ROLE_ACTIVATION_COORDINATOR_SLOT_MISSING")
     reservation=next((x for x in d.get("reservation_ledger",[]) if isinstance(x,dict) and x.get("operation_id")==control.get("operation_id")),None)
     if not isinstance(reservation,dict) or reservation.get("task_id")!=tid or reservation.get("coordinator_id")!=cid:e.append("ROLE_ACTIVATION_RESERVATION_OWNERSHIP_MISMATCH")
   elif "role_activation" in control:e.append("UNEXPECTED_ROLE_ACTIVATION_METADATA")
  if control.get("state")=="recovery_required":
   if d.get("state")!="recovery_required":e.append("CONTROL_OPERATION_STATE_MISMATCH")
  elif control.get("state") in {"reserved","open","merge_in_progress","merged_pending_post_ci"}:
   if d.get("state")!="control_operation_held":e.append("CONTROL_OPERATION_STATE_MISMATCH")
  else:e.append("CONTROL_OPERATION_STATE_MISMATCH")
 elif d.get("state") in {"control_operation_held","recovery_required"}:e.append("CONTROL_OPERATION_STATE_MISMATCH")
 _validate_slots(d,now,e)
 ic=d.get("integration_controller")
 if not isinstance(ic,dict):e.append("INTEGRATION_CONTROLLER_INVALID");ic={}
 if ic.get("max_concurrent_merges")!=1:e.append("MAIN_MERGE_CONCURRENCY_MUST_REMAIN_ONE")
 m=ic.get("active_merge")
 if m is not None:
  if not isinstance(m,dict) or m.get("phase") not in {"merge_in_flight","post_merge_ci"}:e.append("ACTIVE_MERGE_INVALID")
  elif m.get("coordinator_id")=="CONTROL":
   if not isinstance(control,dict) or control.get("pull_request",{}).get("number")!=m.get("pr_number"):e.append("ACTIVE_CONTROL_MERGE_MISMATCH")
  else:
   try:
    s=slot(d,m.get("coordinator_id"));p=s.get("pull_request")
    if not isinstance(p,dict) or p.get("number")!=m.get("pr_number") or p.get("head_sha")!=m.get("expected_head_sha"):e.append("ACTIVE_TASK_MERGE_MISMATCH")
   except TransitionError as ex:e.append(str(ex))
 if not isinstance(ic.get("queue"),list) or not isinstance(ic.get("queue_sequence"),int):e.append("INTEGRATION_QUEUE_INVALID")
 rows=d.get("reservation_ledger")
 if not isinstance(rows,list):e.append("RESERVATION_LEDGER_INVALID");rows=[]
 versions=[];ops=[]
 for i,r in enumerate(rows):
  if not isinstance(r,dict):e.append(f"RESERVATION_ENTRY_INVALID:{i}");continue
  if vtuple(r.get("version")) is None:e.append(f"RESERVATION_VERSION_INVALID:{i}")
  else:versions.append(r["version"])
  if not isinstance(r.get("operation_id"),str) or not r["operation_id"].strip():e.append(f"RESERVATION_OPERATION_INVALID:{i}")
  else:ops.append(r["operation_id"])
  if r.get("state") not in {"reserved","consumed","cancelled"}:e.append(f"RESERVATION_STATE_INVALID:{i}")
 if len(versions)!=len(set(versions)):e.append("DUPLICATE_RESERVED_VERSION")
 if len(ops)!=len(set(ops)):e.append("DUPLICATE_OPERATION_RESERVATION")
 high=vtuple("v "+str(d.get("version_high_watermark")));nxt=vtuple(d.get("next_patch_version"));parsed=[vtuple(x) for x in versions if vtuple(x)]
 if high is None or parsed and high<max(parsed):e.append("VERSION_HIGH_WATERMARK_BEHIND_LEDGER")
 if high is None or nxt is None or nxt<=high:e.append("NEXT_PATCH_VERSION_NOT_MONOTONIC")
 reserved={x.get("operation_id"):x for x in rows if isinstance(x,dict) and x.get("state")=="reserved"}
 if isinstance(control,dict):
  r=reserved.get(control.get("operation_id"))
  if r is None or r.get("version")!=control.get("reserved_version") or r.get("branch")!=control.get("branch_name"):e.append("CONTROL_OPERATION_RESERVATION_MISMATCH")
 for s in d.get("task_coordinators",[]) if isinstance(d.get("task_coordinators"),list) else []:
  if isinstance(s,dict) and isinstance(s.get("pull_request"),dict):
   p=s["pull_request"];r=reserved.get(p.get("operation_id"))
   if r is None or r.get("version")!=p.get("reserved_version") or r.get("task_id")!=p.get("task_id"):e.append(f"{s.get('coordinator_id')}: TASK_PR_RESERVATION_MISMATCH")
 audit=d.get("audit_events")
 if not isinstance(audit,list):e.append("AUDIT_LOG_INVALID");audit=[]
 seqs=[x.get("sequence") for x in audit if isinstance(x,dict)]
 if seqs!=list(range(1,len(audit)+1)) or d.get("sequence")!=len(audit):e.append("AUDIT_SEQUENCE_NOT_CONTIGUOUS")
 if any(not isinstance(x.get("event"),str) or not x.get("event","").strip() for x in audit if isinstance(x,dict)):e.append("AUDIT_EVENT_NAME_MISSING")
 if not isinstance(d.get("stale_lock_recovery"),dict) or d["stale_lock_recovery"].get("automatic_expiry") is not False:e.append("AUTOMATIC_LEASE_EXPIRY_FORBIDDEN")
 return e

def check(d,now):
 e=validate_pool(d,now=now)
 if e:raise TransitionError("; ".join(e))
def no_control(d):
 if d.get("global_controller",{}).get("control_operation") is not None:raise TransitionError("control-plane operation active; admission paused")
def live_lease(s,now):
 l=s.get("lease")
 if s.get("state")!="active" or not isinstance(l,dict):raise TransitionError("active Task Coordinator Lease required")
 if now>=ts(l["expires_at"]):raise TransitionError("this Task Lease expired; recover this slot independently")
 return l

def enqueue_request(d,*,request_id,operation_id,requested_by,priority,kind,task_id=None,now=None):
 x=clone(d);t=ts(now);q=x["global_controller"]["queue"]
 if priority not in PRIORITIES or kind not in {"task","control"}:raise TransitionError("invalid queue priority/kind")
 if any(z.get("request_id")==request_id for z in q):raise TransitionError("duplicate request_id")
 seq=x["global_controller"]["queue_sequence"]+1;x["global_controller"]["queue_sequence"]=seq
 q.append({"request_id":request_id,"operation_id":operation_id,"requested_by":requested_by,"priority":priority,
  "kind":kind,"task_id":task_id,"requested_at":iso(t),"sequence":seq,"state":"queued"})
 q.sort(key=lambda z:(PRIORITIES.index(z["priority"]) if z.get("state")=="queued" else 99,z.get("sequence",0)))
 event(x,"operation_queued",t,request_id=request_id,operation_id=operation_id,priority=priority,kind=kind,task_id=task_id,queue_sequence=seq)
 check(x,t);return x

def admit_task(d,*,request_id,coordinator_id,assignment,lease_id,attempt_id,owner_account,now=None,lease_duration_seconds=1800,heartbeat_interval_seconds=300):
 x=clone(d);t=ts(now);check(x,t);no_control(x);q=next((z for z in x["global_controller"]["queue"] if z.get("request_id")==request_id and z.get("state")=="queued"),None)
 if q is None or q.get("kind")!="task":raise TransitionError("queued Task admission request required")
 first=next((z for z in x["global_controller"]["queue"] if z.get("state")=="queued"),None)
 if first is not q:raise TransitionError("Global Controller priority/FIFO order must be respected")
 err=assignment_errors(assignment)
 if err:raise TransitionError("; ".join(err))
 s=slot(x,coordinator_id)
 if s.get("state")!="idle":raise TransitionError("Coordinator slot is not idle")
 occupied=[z for z in x["task_coordinators"] if z.get("state")!="idle"]
 if len(occupied)>=4:raise TransitionError("all four Coordinator slots are occupied")
 if any(z.get("assignment",{}).get("task_id")==assignment["task_id"] for z in occupied):raise TransitionError("Task already has a Coordinator")
 for z in occupied:
  a=z["assignment"]
  if a.get("wave_id")!=assignment["wave_id"]:raise TransitionError("all active Tasks must share one Graph-derived Wave")
  if a.get("workspace_id")==assignment["workspace_id"]:raise TransitionError("workspace_id must be unique")
  if any(overlap(p,r) for p in a.get("claimed_paths",[]) for r in assignment["claimed_paths"]):raise TransitionError("claimed path collision")
  existing_owned=set(a.get("owned_contract_ids",[]))
  new_owned=set(assignment.get("owned_contract_ids",[]))
  existing_consumed=set(a.get("consumed_contract_ids",[]))
  new_consumed=set(assignment.get("consumed_contract_ids",[]))
  if existing_owned & new_owned:raise TransitionError("Contract IDs must have one active owner")
  if existing_owned & new_consumed:raise TransitionError("an active Task cannot provide a Contract that another Task claims is already consumed/integrated")
  if new_owned & existing_consumed:raise TransitionError("a newly active Contract owner conflicts with an existing consumer's completed-provider evidence")
  for contract_id in existing_consumed & new_consumed:
   left=next((x for x in a.get("readiness_evidence",{}).get("contract_dependencies",[]) if x.get("contract_id")==contract_id),None)
   right=next((x for x in assignment.get("readiness_evidence",{}).get("contract_dependencies",[]) if x.get("contract_id")==contract_id),None)
   if not left or not right or left.get("provider_task_id")!=right.get("provider_task_id"):
    raise TransitionError("consumers of the same Contract must cite the same unique integrated provider")
  if set(a.get("exclusive_resource_claims",[])) & set(assignment["exclusive_resource_claims"]):raise TransitionError("exclusive resource collision")
 if not isinstance(lease_duration_seconds,int) or lease_duration_seconds<60 or not isinstance(heartbeat_interval_seconds,int) or not 1<=heartbeat_interval_seconds<lease_duration_seconds:raise TransitionError("invalid Lease duration")
 s.update({"state":"active","assignment":clone(assignment),"adoption_blockers":[],"lease":{
  "lease_id":f"{coordinator_id}-{lease_id}","operation_id":f"TASK:{assignment['task_id']}:{attempt_id}","attempt_id":attempt_id,
  "owner_role":"senior-engineer","owner_account":owner_account,"acquired_at":iso(t),"last_heartbeat_at":iso(t),
  "expires_at":iso(t+timedelta(seconds=lease_duration_seconds)),"lease_duration_seconds":lease_duration_seconds,"heartbeat_interval_seconds":heartbeat_interval_seconds}})
 q["state"]="admitted";event(x,"task_coordinator_admitted",t,coordinator_id=coordinator_id,task_id=assignment["task_id"],wave_id=assignment["wave_id"],batch_id=assignment["batch_id"],base_main_sha=assignment["base_main_sha"],workspace_id=assignment["workspace_id"])
 check(x,t);return x

def adopt_existing_task(d,*,coordinator_id,observed_task_id,observed_status_blob_sha,observed_source_commit_sha,lease_id,attempt_id,owner_account,now=None,lease_duration_seconds=1800,heartbeat_interval_seconds=300):
 x=clone(d);t=ts(now);no_control(x);s=slot(x,coordinator_id)
 if s.get("state")!="adoption_required":raise TransitionError("slot is not awaiting safe adoption")
 a=s["assignment"]
 if (observed_task_id,observed_status_blob_sha,observed_source_commit_sha)!=(a["task_id"],a["task_status_blob_sha"],a["task_status_source_commit_sha"]):raise TransitionError("Task Status provenance changed; re-read and reconcile")
 if not isinstance(lease_id,str) or not lease_id.strip() or not isinstance(attempt_id,str) or not attempt_id.strip():raise TransitionError("new slot Lease ID and Attempt ID are required")
 if not isinstance(owner_account,str) or not owner_account.strip():raise TransitionError("owner_account required")
 if not isinstance(lease_duration_seconds,int) or lease_duration_seconds<60 or not isinstance(heartbeat_interval_seconds,int) or not 1<=heartbeat_interval_seconds<lease_duration_seconds:raise TransitionError("invalid Lease duration")
 s.update({"state":"active","adoption_blockers":[],"lease":{"lease_id":f"{coordinator_id}-{lease_id}","operation_id":f"ADOPT:{a['task_id']}:{attempt_id}","attempt_id":attempt_id,"owner_role":"senior-engineer","owner_account":owner_account,"acquired_at":iso(t),"last_heartbeat_at":iso(t),"expires_at":iso(t+timedelta(seconds=lease_duration_seconds)),"lease_duration_seconds":lease_duration_seconds,"heartbeat_interval_seconds":heartbeat_interval_seconds}})
 event(x,"existing_task_coordinator_adopted",t,coordinator_id=coordinator_id,task_id=a["task_id"],task_status_blob_sha=observed_status_blob_sha,task_status_source_commit_sha=observed_source_commit_sha,batch_id=a["batch_id"],immutable_base_sha=a["base_main_sha"],wave_id=a["wave_id"])
 check(x,t);return x

def heartbeat_task(d,*,coordinator_id,lease_id,now=None):
 x=clone(d);t=ts(now);s=slot(x,coordinator_id);l=s.get("lease")
 if s.get("state")!="active" or not isinstance(l,dict) or l.get("lease_id")!=lease_id:raise TransitionError("exact slot Lease required")
 if t>=ts(l["expires_at"]):
  s["state"]="recovery_required";event(x,"task_coordinator_lease_expired",t,coordinator_id=coordinator_id,task_id=s["assignment"]["task_id"],lease_id=lease_id)
 else:
  l["last_heartbeat_at"]=iso(t);l["expires_at"]=iso(t+timedelta(seconds=l["lease_duration_seconds"]))
  event(x,"task_coordinator_heartbeat",t,coordinator_id=coordinator_id,task_id=s["assignment"]["task_id"],lease_id=lease_id,expires_at=l["expires_at"])
 check(x,t);return x

def open_task_validation_pr(d,*,coordinator_id,pr_number,pr_url,branch_name,head_sha,live_main_sha,candidate_sha,candidate_parent_sha,changed_paths,attempt_id,coordinator_paths=None,now=None):
 x=clone(d);t=ts(now);no_control(x);s=slot(x,coordinator_id);l=live_lease(s,t);a=s["assignment"];tid=a["task_id"]
 m=TASK_BRANCH.fullmatch(branch_name) if isinstance(branch_name,str) else None
 if not m or m.group(1)!=tid:raise TransitionError("Task PR branch must match exact Task ID")
 if branch_name!=f"senior-validation/{tid}/{l['attempt_id']}":raise TransitionError("Task PR branch Attempt must equal the exact slot Lease Attempt")
 if not isinstance(pr_number,int) or isinstance(pr_number,bool) or pr_number<1 or pr_url!=f"https://github.com/{x['repository']}/pull/{pr_number}":raise TransitionError("PR number or URL invalid")
 for z,n in ((head_sha,"head"),(live_main_sha,"live main"),(candidate_sha,"Candidate"),(candidate_parent_sha,"Candidate parent")):need_sha(z,n)
 if candidate_parent_sha!=a["base_main_sha"]:raise TransitionError("Candidate parent must equal immutable Task Base")
 if not isinstance(changed_paths,list) or not changed_paths or len(changed_paths)!=len(set(changed_paths)):raise TransitionError("Candidate changed_paths must be unique and non-empty")
 for p in changed_paths:
  if not isinstance(p,str) or not any(p==c or c.endswith("/") and p.startswith(c) for c in a["claimed_paths"]):raise TransitionError(f"unclaimed Candidate path: {p}")
  if any(overlap(p,z) for z in SERIAL_PATHS):raise TransitionError(f"serialized path changed: {p}")
 coordinator_paths=[] if coordinator_paths is None else coordinator_paths
 task_status_path=f"Production/Development/Tasks/{tid}/task-status.md"
 if not isinstance(coordinator_paths,list) or any(p!=task_status_path for p in coordinator_paths) or len(coordinator_paths)>1:raise TransitionError("Coordinator-owned PR may update only this Task's exact task-status.md path")
 full_paths=list(changed_paths)+list(coordinator_paths)
 if len(full_paths)!=len(set(full_paths)):raise TransitionError("Candidate and Coordinator changed paths overlap")
 for other in x["task_coordinators"]:
  other_pr=other.get("pull_request")
  if isinstance(other_pr,dict) and other_pr.get("state")=="open":
   if set(full_paths)&set(other_pr.get("changed_paths",[])):raise TransitionError("PR changed-path collision with another active Task Coordinator")
 if s.get("pull_request") is not None:raise TransitionError("Task already has a pending PR")
 if sum(1 for z in x["task_coordinators"] if isinstance(z.get("pull_request"),dict) and z["pull_request"].get("state")=="open")>=4:raise TransitionError("four Task PRs are already open")
 op=f"TASK-PR:{tid}:{attempt_id}";version=reserve_version(x,op,tid,coordinator_id,attempt_id,"Task Validation",branch_name,live_main_sha,t)
 s["pull_request"]={"coordinator_id":coordinator_id,"task_id":tid,"number":pr_number,"url":pr_url,"branch_name":branch_name,
  "head_sha":head_sha,"base_sha":live_main_sha,"candidate_sha":candidate_sha,"candidate_parent_sha":candidate_parent_sha,
  "candidate_changed_paths":list(changed_paths),"coordinator_changed_paths":list(coordinator_paths),"changed_paths":full_paths,
  "reserved_version":version,"operation_id":op,"attempt_id":attempt_id,"state":"open","created_at":iso(t),
  "ci_status":"not_run","ci_run_id":None,"ci_url":None,"ci_conclusion":None,"needs_revalidation":False,"revision_history":[]}
 l["last_heartbeat_at"]=iso(t);l["expires_at"]=iso(t+timedelta(seconds=l["lease_duration_seconds"]))
 event(x,"task_validation_pr_opened",t,coordinator_id=coordinator_id,task_id=tid,pr_number=pr_number,head_sha=head_sha,base_sha=live_main_sha,reserved_version=version,candidate_sha=candidate_sha,candidate_changed_paths=changed_paths,coordinator_changed_paths=coordinator_paths)
 check(x,t);return x,version

def record_task_pr_ci(d,*,coordinator_id,pr_number,head_sha,base_sha,run_id,conclusion,live_main_sha,now=None):
 x=clone(d);t=ts(now);s=slot(x,coordinator_id);p=s.get("pull_request")
 if not isinstance(p,dict) or p.get("state")!="open" or p.get("number")!=pr_number:raise TransitionError("exact open Task PR required")
 if (head_sha,base_sha)!=(p.get("head_sha"),p.get("base_sha")):raise TransitionError("CI result must match exact Head and Base")
 if not isinstance(run_id,int) or isinstance(run_id,bool) or run_id<1 or conclusion not in {"success","failure","cancelled"}:raise TransitionError("CI result invalid")
 need_sha(live_main_sha,"live main")
 p.update({"ci_status":"passed" if conclusion=="success" else "failed","ci_run_id":run_id,"ci_url":f"https://github.com/{d['repository']}/actions/runs/{run_id}","ci_conclusion":conclusion,"needs_revalidation":base_sha!=live_main_sha})
 r=ledger(x,p["operation_id"]);r.update({"pr_number":pr_number,"pr_url":p["url"],"pr_head_sha":head_sha,"pr_base_sha":base_sha,"pr_ci_run_id":run_id,"pr_ci_conclusion":conclusion})
 event(x,"task_validation_ci_recorded",t,coordinator_id=coordinator_id,task_id=p["task_id"],pr_number=pr_number,head_sha=head_sha,base_sha=base_sha,ci_run_id=run_id,ci_conclusion=conclusion,needs_revalidation=p["needs_revalidation"])
 check(x,t);return x

def refresh_task_pr_after_main_advance(d,*,coordinator_id,new_head_sha,new_base_sha,replayed_candidate_sha,replay_commit_sha,changed_paths,live_main_sha,now=None):
 x=clone(d);t=ts(now);s=slot(x,coordinator_id);p=s.get("pull_request")
 if not isinstance(p,dict) or p.get("state")!="open":raise TransitionError("open Task PR required")
 for z,n in ((new_head_sha,"new Head"),(replayed_candidate_sha,"replayed Candidate"),(replay_commit_sha,"replay Commit"),(live_main_sha,"live main")):need_sha(z,n)
 if new_base_sha!=live_main_sha or new_head_sha==p["head_sha"]:raise TransitionError("replay must create a new Head against current main")
 if not isinstance(changed_paths,list) or sorted(changed_paths)!=sorted(p["changed_paths"]):raise TransitionError("replay must preserve exact full PR changed-path set")
 p["revision_history"].append({"head_sha":p["head_sha"],"base_sha":p["base_sha"],"ci_run_id":p["ci_run_id"],"ci_conclusion":p["ci_conclusion"],"superseded_at":iso(t)})
 p.update({"head_sha":new_head_sha,"base_sha":new_base_sha,"replayed_candidate_sha":replayed_candidate_sha,"replay_commit_sha":replay_commit_sha,
  "ci_status":"pending","ci_run_id":None,"ci_url":None,"ci_conclusion":None,"needs_revalidation":True})
 ledger(x,p["operation_id"]).update({"base_main_sha":new_base_sha,"pr_head_sha":new_head_sha,"pr_base_sha":new_base_sha,"pr_ci_run_id":None,"pr_ci_conclusion":None,"replay_commit_sha":replay_commit_sha,"replayed_candidate_sha":replayed_candidate_sha})
 event(x,"task_validation_pr_replayed_for_current_main",t,coordinator_id=coordinator_id,task_id=p["task_id"],pr_number=p["number"],new_head_sha=new_head_sha,new_base_sha=new_base_sha,replay_commit_sha=replay_commit_sha)
 check(x,t);return x

def queue_task_for_integration(d,*,coordinator_id,now=None):
 x=clone(d);t=ts(now);s=slot(x,coordinator_id);p=s.get("pull_request")
 if not isinstance(p,dict) or p.get("state")!="open" or p.get("ci_status")!="passed" or p.get("needs_revalidation"):raise TransitionError("exact current PR Head/Base CI required")
 ic=x["integration_controller"]
 if any(z.get("coordinator_id")==coordinator_id and z.get("state")=="queued" for z in ic["queue"]):raise TransitionError("already in merge queue")
 ic["queue_sequence"]+=1;ic["queue"].append({"coordinator_id":coordinator_id,"task_id":p["task_id"],"pr_number":p["number"],"sequence":ic["queue_sequence"],"queued_at":iso(t),"state":"queued"})
 event(x,"task_pr_queued_for_integration",t,coordinator_id=coordinator_id,task_id=p["task_id"],pr_number=p["number"])
 check(x,t);return x

def acquire_integration(d,*,coordinator_id,live_main_sha,merge_operation_id,now=None):
 x=clone(d);t=ts(now);need_sha(live_main_sha,"live main");no_control(x);ic=x["integration_controller"]
 if ic.get("active_merge") is not None:raise TransitionError("another main merge is active")
 s=slot(x,coordinator_id);p=s.get("pull_request")
 q=next((z for z in ic["queue"] if z.get("coordinator_id")==coordinator_id and z.get("state")=="queued"),None)
 if not isinstance(p,dict) or p.get("state")!="open" or q is None:raise TransitionError("queued open Task PR required")
 if p.get("base_sha")!=live_main_sha:raise TransitionError("PR Base is stale; replay and revalidate first")
 if p.get("ci_status")!="passed" or p.get("needs_revalidation"):raise TransitionError("successful CI on current Head/Base required")
 ic["active_merge"]={"merge_operation_id":merge_operation_id,"coordinator_id":coordinator_id,"task_id":p["task_id"],"pr_number":p["number"],
  "expected_head_sha":p["head_sha"],"expected_base_sha":p["base_sha"],"live_main_sha_at_acquisition":live_main_sha,"phase":"merge_in_flight","acquired_at":iso(t),"merge_commit_sha":None}
 q["state"]="merging";event(x,"integration_controller_merge_acquired",t,merge_operation_id=merge_operation_id,coordinator_id=coordinator_id,task_id=p["task_id"],pr_number=p["number"],expected_head_sha=p["head_sha"],expected_base_sha=p["base_sha"])
 check(x,t);return x

def record_integration_merge(d,*,merge_operation_id,merge_commit_sha,merged_at,now=None):
 x=clone(d);t=ts(now);m=x["integration_controller"].get("active_merge")
 if not isinstance(m,dict) or m.get("merge_operation_id")!=merge_operation_id or m.get("phase")!="merge_in_flight":raise TransitionError("exact active merge required")
 need_sha(merge_commit_sha,"merge SHA");mt=ts(merged_at)
 if mt>t:raise TransitionError("merged_at cannot be future")
 p=slot(x,m["coordinator_id"])["pull_request"];p.update({"state":"merged_pending_post_ci","merge_commit_sha":merge_commit_sha,"merged_at":iso(mt)})
 m.update({"phase":"post_merge_ci","merge_commit_sha":merge_commit_sha,"merged_at":iso(mt)})
 event(x,"task_pr_merge_recorded",t,merge_operation_id=merge_operation_id,coordinator_id=m["coordinator_id"],task_id=m["task_id"],pr_number=m["pr_number"],merge_commit_sha=merge_commit_sha,merged_at=iso(mt))
 check(x,t);return x

def complete_integration(d,*,merge_operation_id,post_merge_ci_run_id,post_merge_ci_conclusion,verified_main_sha,task_status_blob_sha,now=None):
 x=clone(d);t=ts(now);m=x["integration_controller"].get("active_merge")
 if not isinstance(m,dict) or m.get("merge_operation_id")!=merge_operation_id or m.get("phase")!="post_merge_ci":raise TransitionError("merge and Post-merge CI state required")
 if need_sha(verified_main_sha,"main")!=m.get("merge_commit_sha"):raise TransitionError("main must equal exact returned merge SHA")
 status_blob=need_sha(task_status_blob_sha,"merged Task Status Blob SHA")
 if not isinstance(post_merge_ci_run_id,int) or isinstance(post_merge_ci_run_id,bool) or post_merge_ci_run_id<1 or post_merge_ci_conclusion!="success":raise TransitionError("successful exact-SHA Post-merge CI required")
 s=slot(x,m["coordinator_id"]);p=s["pull_request"];r=ledger(x,p["operation_id"]);a=s.get("assignment")
 if not isinstance(a,dict) or a.get("task_id")!=p.get("task_id"):raise TransitionError("exact Task assignment required at integration completion")
 candidate_paths=p.get("candidate_changed_paths")
 claims=a.get("claimed_paths")
 if not isinstance(candidate_paths,list) or not isinstance(claims,list) or len(candidate_paths)!=len(set(candidate_paths)) or not set(candidate_paths).issubset(set(claims)):
  raise TransitionError("integrated Candidate paths must be an exact subset of the Task's current claims")
 a["claimed_paths"]=[path for path in claims if path not in set(candidate_paths)]
 a["task_status_source_commit_sha"]=verified_main_sha
 a["task_status_blob_sha"]=status_blob
 refs=a.get("readiness_evidence",{}).get("evidence_refs")
 if not isinstance(refs,list):raise TransitionError("Task readiness evidence references are invalid")
 status_path=f"Production/Development/Tasks/{p['task_id']}/task-status.md"
 status_ref=f"{status_path}#{status_blob}"
 if status_ref not in refs:refs.append(status_ref)
 r.update({"state":"consumed","pr_number":p["number"],"pr_url":p["url"],"pr_head_sha":p["head_sha"],"pr_base_sha":p["base_sha"],"pr_ci_run_id":p["ci_run_id"],"pr_ci_conclusion":p["ci_conclusion"],"merge_commit_sha":verified_main_sha,"post_merge_ci_run_id":post_merge_ci_run_id,"post_merge_ci_conclusion":"success","verified_main_sha":verified_main_sha,"integrated_at":iso(t),"task_status_source_commit_sha":verified_main_sha,"task_status_blob_sha":status_blob,"released_claimed_paths":list(candidate_paths)})
 s["history"].append({"task_id":p["task_id"],"pr_number":p["number"],"reserved_version":p["reserved_version"],"candidate_sha":p["candidate_sha"],"merge_commit_sha":verified_main_sha,"post_merge_ci_run_id":post_merge_ci_run_id,"integrated_at":iso(t),"task_status_blob_sha":status_blob})
 s["pull_request"]=None;ic=x["integration_controller"];ic["queue"]=[z for z in ic["queue"] if z.get("pr_number")!=p["number"]];ic["active_merge"]=None;ic["last_integrated_main_sha"]=verified_main_sha
 stale_prs=[]
 for other in x["task_coordinators"]:
  other_pr=other.get("pull_request")
  if isinstance(other_pr,dict) and other_pr.get("state")=="open" and other_pr.get("base_sha")!=verified_main_sha:
   other_pr["revision_history"].append({"head_sha":other_pr["head_sha"],"base_sha":other_pr["base_sha"],"ci_run_id":other_pr.get("ci_run_id"),"ci_conclusion":other_pr.get("ci_conclusion"),"superseded_at":iso(t),"reason":"main advanced after another Task PR merge"})
   other_pr.update({"ci_status":"pending","ci_run_id":None,"ci_url":None,"ci_conclusion":None,"needs_revalidation":True})
   row=ledger(x,other_pr["operation_id"])
   row.update({"pr_ci_run_id":None,"pr_ci_conclusion":None,"revalidation_required_after_main_sha":verified_main_sha})
   stale_prs.append({"coordinator_id":other["coordinator_id"],"task_id":other_pr["task_id"],"pr_number":other_pr["number"],"old_base_sha":other_pr["base_sha"],"new_required_base_sha":verified_main_sha})
 event(x,"task_pr_integration_completed",t,coordinator_id=s["coordinator_id"],task_id=m["task_id"],pr_number=m["pr_number"],merge_commit_sha=verified_main_sha,post_merge_ci_run_id=post_merge_ci_run_id,task_status_source_commit_sha=verified_main_sha,task_status_blob_sha=status_blob,released_claimed_paths=candidate_paths,other_prs_marked_for_revalidation=stale_prs)
 check(x,t);return x

def reserve_control_operation(d,*,operation_id,attempt_id,purpose,branch_name,live_main_sha,owner_account,now=None):
 x=clone(d);t=ts(now);gc=x["global_controller"]
 if gc.get("control_operation") is not None:raise TransitionError("control operation already reserved")
 if any(isinstance(s.get("pull_request"),dict) and s["pull_request"].get("state")=="open" for s in x["task_coordinators"]):raise TransitionError("control PR exclusive with Task PRs")
 if x["integration_controller"].get("active_merge") is not None:raise TransitionError("control operation cannot start during merge")
 if purpose not in {"governance","bootstrap","recovery"}:raise TransitionError("control purpose invalid")
 need_sha(live_main_sha,"live main")
 if purpose=="governance" and not re.fullmatch(r"senior-validation/governance/[A-Z0-9-]+/attempt-[0-9]{3}",branch_name):raise TransitionError("governance branch invalid")
 v=reserve_version(x,operation_id,None,None,attempt_id,f"{purpose} control operation",branch_name,live_main_sha,t)
 gc["control_operation"]={"operation_id":operation_id,"lease_id":f"CONTROL-{attempt_id}-{operation_id}","attempt_id":attempt_id,
  "owner_role":"senior-engineer","owner_account":owner_account,"purpose":purpose,"base_main_sha":live_main_sha,"reserved_version":v,
  "branch_name":branch_name,"branch_head_sha":live_main_sha,"state":"reserved","acquired_at":iso(t),"last_heartbeat_at":iso(t),"expires_at":iso(t+timedelta(seconds=1800)),
  "lease_duration_seconds":1800,"heartbeat_interval_seconds":300,
  "pull_request":{"state":"not_created","number":None,"url":None,"head_sha":None,"base_sha":None,"ci_run_id":None,"ci_conclusion":None,"merge_commit_sha":None}}
 x["state"]="control_operation_held";event(x,"control_operation_reserved",t,operation_id=operation_id,purpose=purpose,branch_name=branch_name,reserved_version=v,base_main_sha=live_main_sha)
 check(x,t);return x,v


def reserve_task_role_activation(d,*,coordinator_id,task_id,role_id,observed_role_state,observed_normal_activation_count,
                                 task_status_source_commit_sha,task_status_blob_sha,operation_id,attempt_id,
                                 branch_name,live_main_sha,owner_account,now=None):
 """Reserve one exclusive Coordinator control operation for a single queued specialist activation."""
 x=clone(d);t=ts(now);check(x,t);gc=x["global_controller"]
 if gc.get("control_operation") is not None:raise TransitionError("another control operation is already reserved")
 if any(isinstance(s.get("pull_request"),dict) and s["pull_request"].get("state")=="open" for s in x["task_coordinators"]):
  raise TransitionError("role activation is exclusive with every open Task Validation PR")
 if x["integration_controller"].get("active_merge") is not None:raise TransitionError("role activation cannot start during a main merge")
 if coordinator_id not in SLOTS or role_id not in ROLE_IDS:raise TransitionError("registered Coordinator slot and normal specialist role required")
 if not isinstance(task_id,str) or not TASK.fullmatch(task_id):raise TransitionError("canonical Task ID required")
 if observed_role_state!="queued" or observed_normal_activation_count!=0:raise TransitionError("only a queued role with zero prior normal activations may be activated")
 if not isinstance(attempt_id,str) or not re.fullmatch(r"attempt-[0-9]{3}",attempt_id):raise TransitionError("role activation Attempt must use attempt-NNN")
 expected_operation=f"ROLE-ACTIVATION:{task_id}:{role_id}:{attempt_id}"
 if operation_id!=expected_operation:raise TransitionError("role activation operation ID must bind exact Task, role and Attempt")
 expected_branch=f"senior-validation/governance/ROLE-ACTIVATION-{task_id.upper()}-{role_id.upper()}/{attempt_id}"
 if branch_name!=expected_branch:raise TransitionError("role activation branch must bind exact Task, role and Attempt")
 need_sha(task_status_source_commit_sha,"Task Status source Commit SHA")
 need_sha(task_status_blob_sha,"Task Status Blob SHA")
 need_sha(live_main_sha,"live main SHA")
 s=slot(x,coordinator_id);lease=live_lease(s,t);a=s.get("assignment")
 if not isinstance(a,dict) or a.get("task_id")!=task_id:raise TransitionError("Coordinator slot is not assigned to the exact Task")
 if (a.get("task_status_source_commit_sha"),a.get("task_status_blob_sha"))!=(task_status_source_commit_sha,task_status_blob_sha):
  raise TransitionError("Task Status source provenance must equal the immutable Coordinator assignment")
 if a.get("pull_request") is not None:raise TransitionError("Task already has a pending integration PR")
 work_log=f"Production/Development/Tasks/{task_id}/{role_id}/work-log.md"
 task_status=f"Production/Development/Tasks/{task_id}/task-status.md"
 history="Production/Development/team-readiness-history.md"
 if work_log in a.get("claimed_paths",[]):raise TransitionError("the role Work Log is already claimed; duplicate activation is forbidden")
 version=reserve_version(x,operation_id,task_id,coordinator_id,attempt_id,"Task role activation",branch_name,live_main_sha,t)
 activation={"task_id":task_id,"coordinator_id":coordinator_id,"role_id":role_id,
  "task_status_source_commit_sha":task_status_source_commit_sha,"task_status_blob_sha":task_status_blob_sha,
  "work_log_path":work_log,"task_status_path":task_status,"readiness_history_path":history,
  "changed_paths":[task_status,history],"activated_at":iso(t)}
 gc["control_operation"]={"operation_id":operation_id,"lease_id":f"CONTROL-{attempt_id}-{operation_id}","attempt_id":attempt_id,
  "owner_role":"senior-engineer","owner_account":owner_account,"purpose":"role_activation","base_main_sha":live_main_sha,
  "reserved_version":version,"branch_name":branch_name,"branch_head_sha":live_main_sha,"state":"reserved",
  "acquired_at":iso(t),"last_heartbeat_at":iso(t),"expires_at":iso(t+timedelta(seconds=1800)),
  "lease_duration_seconds":1800,"heartbeat_interval_seconds":300,"role_activation":activation,
  "pull_request":{"state":"not_created","number":None,"url":None,"head_sha":None,"base_sha":None,
   "ci_run_id":None,"ci_conclusion":None,"merge_commit_sha":None}}
 x["state"]="control_operation_held"
 event(x,"task_role_activation_reserved",t,operation_id=operation_id,task_id=task_id,coordinator_id=coordinator_id,
  role_id=role_id,attempt_id=attempt_id,branch_name=branch_name,reserved_version=version,
  task_status_source_commit_sha=task_status_source_commit_sha,task_status_blob_sha=task_status_blob_sha)
 check(x,t);return x,version

def heartbeat_control_operation(d,*,operation_id,lease_id,now=None):
 x=clone(d);t=ts(now);c=x["global_controller"].get("control_operation")
 if not isinstance(c,dict) or c.get("operation_id")!=operation_id or c.get("lease_id")!=lease_id:
  raise TransitionError("exact control operation and Lease identity required")
 if c.get("state") not in {"reserved","open"}:raise TransitionError("only a reserved/open control Lease can heartbeat")
 if t>=ts(c["expires_at"]):
  c["state"]="recovery_required";x["state"]="recovery_required"
  event(x,"control_operation_lease_expired",t,operation_id=operation_id,lease_id=lease_id,branch_name=c["branch_name"],pr_state=c["pull_request"].get("state"))
 else:
  c["last_heartbeat_at"]=iso(t);c["expires_at"]=iso(t+timedelta(seconds=c["lease_duration_seconds"]))
  event(x,"control_operation_heartbeat",t,operation_id=operation_id,lease_id=lease_id,expires_at=c["expires_at"])
 check(x,t);return x

def recover_control_operation(d,*,operation_id,lease_id,branch_exists,branch_name,branch_head_sha,
                              open_pr_exists,open_pr_number,open_pr_head_sha,open_pr_base_sha,
                              ci_run_id,ci_conclusion,open_coordinator_pr_count,live_main_sha,
                              open_pr_is_draft=False,now=None):
 x=clone(d);t=ts(now);c=x["global_controller"].get("control_operation")
 if not isinstance(c,dict) or c.get("operation_id")!=operation_id or c.get("lease_id")!=lease_id:
  raise TransitionError("exact control operation and Lease identity required")
 if c.get("state")!="recovery_required" or d.get("state")!="recovery_required":
  raise TransitionError("control operation must be explicitly marked recovery_required")
 if t<ts(c["expires_at"]):raise TransitionError("control Lease has not expired")
 if not isinstance(branch_exists,bool) or not isinstance(open_pr_exists,bool):
  raise TransitionError("control branch/PR existence must be verified booleans")
 if not isinstance(open_coordinator_pr_count,int) or isinstance(open_coordinator_pr_count,bool):
  raise TransitionError("open_coordinator_pr_count must be a verified integer")
 need_sha(live_main_sha,"live_main_sha")
 if live_main_sha!=c["base_main_sha"]:
  raise TransitionError("live main advanced beyond immutable control-operation Base; replay/revalidate before recovery")
 if not branch_exists or branch_name!=c["branch_name"]:
  raise TransitionError("control recovery requires the exact recorded branch to exist")
 need_sha(branch_head_sha,"branch_head_sha")
 if not isinstance(open_pr_is_draft,bool):
  raise TransitionError("open_pr_is_draft must be a verified boolean")
 p=c.get("pull_request")
 if not isinstance(p,dict):raise TransitionError("control PR record missing")
 if p.get("state")=="not_created":
  if not open_pr_exists:
   if open_coordinator_pr_count!=0 or any(v is not None for v in (open_pr_number,open_pr_head_sha,open_pr_base_sha,ci_run_id,ci_conclusion)) or open_pr_is_draft:
    raise TransitionError("uncreated control PR must be absent from live inventory")
   if branch_head_sha!=c.get("branch_head_sha"):
    raise TransitionError("no-PR recovery cannot silently change the pinned control branch Head")
   next_state="reserved"
  else:
   if not open_pr_is_draft or open_coordinator_pr_count!=1:
    raise TransitionError("an unrecorded control PR can be adopted only as the sole Draft PR")
   if not isinstance(open_pr_number,int) or isinstance(open_pr_number,bool) or open_pr_number<1:
    raise TransitionError("Draft control PR number must be positive")
   if open_pr_head_sha!=branch_head_sha or open_pr_base_sha!=live_main_sha:
    raise TransitionError("Draft control PR must match exact live branch Head and current main Base")
   if any(v is not None for v in (ci_run_id,ci_conclusion)):
    raise TransitionError("Draft adoption does not reuse an untracked CI result")
   c["branch_head_sha"]=branch_head_sha
   p.update({"state":"open","number":open_pr_number,"url":f"https://github.com/{d['repository']}/pull/{open_pr_number}",
             "branch_name":branch_name,"head_sha":open_pr_head_sha,"base_sha":open_pr_base_sha,
             "ci_run_id":None,"ci_conclusion":None})
   ledger(x,c["operation_id"]).update({"pr_number":open_pr_number,"pr_url":p["url"],"pr_head_sha":open_pr_head_sha,"pr_base_sha":open_pr_base_sha})
   next_state="open"
 elif p.get("state")=="open":
  if not open_pr_exists or open_coordinator_pr_count!=1 or p.get("number")!=open_pr_number:
   raise TransitionError("live control PR inventory must contain exactly the recorded control PR")
  if (p.get("url")!=f"https://github.com/{d['repository']}/pull/{open_pr_number}" or
      p.get("branch_name")!=c["branch_name"] or
      open_pr_base_sha!=live_main_sha):
   raise TransitionError("live control PR number/branch/Base differs from the exact Pool record or current main")
  if open_pr_is_draft:
   if open_pr_head_sha!=branch_head_sha:
    raise TransitionError("Draft PR Head must equal the observed branch Head")
   c["branch_head_sha"]=branch_head_sha
   p.update({"head_sha":open_pr_head_sha,"base_sha":open_pr_base_sha,"ci_run_id":None,"ci_conclusion":None})
   ledger(x,c["operation_id"]).update({"pr_head_sha":open_pr_head_sha,"pr_base_sha":open_pr_base_sha,"pr_ci_run_id":None,"pr_ci_conclusion":None})
  else:
   if branch_head_sha!=c.get("branch_head_sha") or open_pr_head_sha!=p.get("head_sha") or open_pr_base_sha!=p.get("base_sha"):
    raise TransitionError("ready control PR must match the exact previously pinned Pool branch/PR Head/Base")
   if not isinstance(ci_run_id,int) or isinstance(ci_run_id,bool) or ci_run_id<1 or ci_conclusion!="success":
    raise TransitionError("exact control PR Head/Base CI success is required to resume a ready PR")
   p["ci_run_id"]=ci_run_id;p["ci_conclusion"]="success"
   ledger(x,c["operation_id"]).update({"pr_ci_run_id":ci_run_id,"pr_ci_conclusion":"success","pr_head_sha":open_pr_head_sha,"pr_base_sha":open_pr_base_sha})
  next_state="open"
 else:
  raise TransitionError("merged/pending control operation cannot be Lease-recovered; complete Post-merge CI/release instead")
 c["state"]=next_state;c["recovery_state"]="recovered"
 c["last_heartbeat_at"]=iso(t);c["expires_at"]=iso(t+timedelta(seconds=c["lease_duration_seconds"]))
 x["state"]="control_operation_held"
 event(x,"control_operation_lease_recovered",t,operation_id=operation_id,lease_id=lease_id,
  branch_name=branch_name,branch_head_sha=branch_head_sha,open_pr_exists=open_pr_exists,
  open_pr_number=open_pr_number,open_pr_head_sha=open_pr_head_sha,open_pr_base_sha=open_pr_base_sha,
  ci_run_id=ci_run_id,ci_conclusion=ci_conclusion,open_coordinator_pr_count=open_coordinator_pr_count,
  live_main_sha=live_main_sha,recovered_state=next_state)
 check(x,t);return x

def record_control_branch_head(d,*,operation_id,branch_name,branch_head_sha,live_main_sha,now=None):
 x=clone(d);t=ts(now);c=x["global_controller"].get("control_operation")
 if not isinstance(c,dict) or c.get("operation_id")!=operation_id or c.get("state")!="reserved":
  raise TransitionError("exact reserved control operation required before PR creation")
 if c.get("pull_request",{}).get("state")!="not_created":raise TransitionError("control branch Head is immutable after PR creation; use the PR replay transition")
 if branch_name!=c.get("branch_name"):raise TransitionError("control branch name differs from exact reservation")
 need_sha(branch_head_sha,"branch_head_sha");need_sha(live_main_sha,"live_main_sha")
 if live_main_sha!=c.get("base_main_sha"):raise TransitionError("control branch must remain based on its immutable main Base before PR creation")
 previous=c.get("branch_head_sha")
 c["branch_head_sha"]=branch_head_sha
 event(x,"control_branch_head_recorded",t,operation_id=operation_id,branch_name=branch_name,
  previous_branch_head_sha=previous,branch_head_sha=branch_head_sha,live_main_sha=live_main_sha)
 check(x,t);return x

def record_control_pr(d,*,pr_number,pr_url,head_sha,base_sha,now=None):
 x=clone(d);t=ts(now);c=x["global_controller"].get("control_operation")
 if not isinstance(c,dict) or c.get("state")!="reserved":raise TransitionError("reserved control operation required")
 if not isinstance(pr_number,int) or isinstance(pr_number,bool) or pr_number<1 or pr_url!=f"https://github.com/{x['repository']}/pull/{pr_number}":raise TransitionError("control PR identity invalid")
 need_sha(head_sha,"head");need_sha(base_sha,"base")
 if base_sha!=c["base_main_sha"]:raise TransitionError("control PR Base differs from reservation")
 if head_sha!=c.get("branch_head_sha"):raise TransitionError("control PR Head must equal the exact Pool-recorded branch Head")
 p=c["pull_request"];p.update({"state":"open","number":pr_number,"url":pr_url,"branch_name":c["branch_name"],"head_sha":head_sha,"base_sha":base_sha});c["state"]="open"
 ledger(x,c["operation_id"]).update({"pr_number":pr_number,"pr_url":pr_url,"pr_head_sha":head_sha,"pr_base_sha":base_sha})
 event(x,"control_plane_pr_opened",t,operation_id=c["operation_id"],pr_number=pr_number,pr_url=pr_url,head_sha=head_sha,base_sha=base_sha)
 check(x,t);return x


def refresh_control_pr_head(d,*,operation_id,pr_number,previous_head_sha,new_head_sha,new_head_parent_sha,
                            new_base_sha,live_main_sha,changed_paths,expected_changed_paths,reason,now=None):
 """Refresh one already-recorded control PR after a verified fast-forward branch update."""
 x=clone(d);t=ts(now);c=x["global_controller"].get("control_operation")
 if not isinstance(c,dict) or c.get("operation_id")!=operation_id or c.get("state")!="open":
  raise TransitionError("exact open control operation required for PR refresh")
 p=c.get("pull_request")
 if not isinstance(p,dict) or p.get("state")!="open" or p.get("number")!=pr_number:
  raise TransitionError("exact existing control PR required for refresh")
 need_sha(previous_head_sha,"previous_head_sha");need_sha(new_head_sha,"new_head_sha")
 need_sha(new_head_parent_sha,"new_head_parent_sha");need_sha(new_base_sha,"new_base_sha")
 need_sha(live_main_sha,"live_main_sha")
 if (c.get("branch_head_sha"),p.get("head_sha"))!=(previous_head_sha,previous_head_sha):
  raise TransitionError("previous branch/PR Head differs from the exact Pool-pinned Head")
 if new_head_parent_sha!=previous_head_sha:
  raise TransitionError("updated control PR Head must be a direct child of the previously pinned Head")
 if new_base_sha!=live_main_sha or new_base_sha!=c.get("base_main_sha") or p.get("base_sha")!=new_base_sha:
  raise TransitionError("control PR refresh requires unchanged exact current-main Base")
 if p.get("branch_name")!=c.get("branch_name"):
  raise TransitionError("control PR branch differs from exact reservation")
 if not isinstance(changed_paths,list) or not changed_paths or any(not isinstance(v,str) or not v for v in changed_paths) or len(changed_paths)!=len(set(changed_paths)):
  raise TransitionError("refreshed changed_paths must be a unique non-empty string list")
 if not isinstance(expected_changed_paths,list) or not expected_changed_paths or any(not isinstance(v,str) or not v for v in expected_changed_paths) or len(expected_changed_paths)!=len(set(expected_changed_paths)):
  raise TransitionError("expected changed-path allowlist must be a unique non-empty string list")
 if sorted(changed_paths)!=sorted(expected_changed_paths):
  raise TransitionError("refreshed control PR changed paths differ from the explicit allowlist")
 if not isinstance(reason,str) or not reason.strip():
  raise TransitionError("control PR refresh reason is required")
 c["branch_head_sha"]=new_head_sha
 p["head_sha"]=new_head_sha;p["base_sha"]=new_base_sha
 p["ci_run_id"]=None;p["ci_conclusion"]=None
 r=ledger(x,operation_id)
 r["pr_head_sha"]=new_head_sha;r["pr_base_sha"]=new_base_sha
 r["pr_ci_run_id"]=None;r["pr_ci_conclusion"]=None
 event(x,"control_plane_pr_head_refreshed",t,operation_id=operation_id,pr_number=pr_number,
  previous_head_sha=previous_head_sha,new_head_sha=new_head_sha,new_head_parent_sha=new_head_parent_sha,
  base_sha=new_base_sha,changed_paths=changed_paths,reason=reason)
 check(x,t);return x

def record_control_ci(d,*,pr_number,head_sha,base_sha,run_id,conclusion,now=None):
 x=clone(d);t=ts(now);c=x["global_controller"].get("control_operation")
 if not isinstance(c,dict) or c.get("state")!="open":raise TransitionError("open control PR required")
 p=c["pull_request"]
 if (p.get("number"),p.get("head_sha"),p.get("base_sha"))!=(pr_number,head_sha,base_sha):raise TransitionError("CI must match exact control PR Head/Base")
 if not isinstance(run_id,int) or isinstance(run_id,bool) or run_id<1 or conclusion not in {"success","failure","cancelled"}:raise TransitionError("CI evidence invalid")
 p["ci_run_id"]=run_id;p["ci_conclusion"]=conclusion
 ledger(x,c["operation_id"]).update({"pr_ci_run_id":run_id,"pr_ci_conclusion":conclusion})
 event(x,"control_plane_pr_ci_recorded",t,operation_id=c["operation_id"],pr_number=pr_number,head_sha=head_sha,base_sha=base_sha,ci_run_id=run_id,ci_conclusion=conclusion)
 check(x,t);return x

def begin_control_merge(d,*,live_main_sha,now=None):
 x=clone(d);t=ts(now);c=x["global_controller"].get("control_operation");ic=x["integration_controller"]
 need_sha(live_main_sha,"live main")
 if not isinstance(c,dict) or c.get("state")!="open" or ic.get("active_merge") is not None:raise TransitionError("open control PR and idle Integration Controller required")
 if t>=ts(c["expires_at"]):raise TransitionError("control preparation Lease expired; heartbeat/recover before acquiring the merge slot")
 p=c["pull_request"]
 if p.get("ci_conclusion")!="success":raise TransitionError("exact control PR CI must pass")
 if p.get("base_sha")!=live_main_sha or c.get("base_main_sha")!=live_main_sha:raise TransitionError("control PR stale; replay/revalidate")
 if p.get("head_sha")!=c.get("branch_head_sha"):raise TransitionError("control PR Head differs from the exact Pool-pinned branch Head")
 c["state"]="merge_in_progress"
 ic["active_merge"]={"merge_operation_id":f"CONTROL-MERGE:{c['operation_id']}","coordinator_id":"CONTROL","task_id":None,"pr_number":p["number"],"expected_head_sha":p["head_sha"],"expected_base_sha":p["base_sha"],"live_main_sha_at_acquisition":live_main_sha,"phase":"merge_in_flight","acquired_at":iso(t),"merge_commit_sha":None}
 event(x,"control_plane_merge_acquired",t,operation_id=c["operation_id"],pr_number=p["number"],head_sha=p["head_sha"],base_sha=p["base_sha"])
 check(x,t);return x

def record_control_merge(d,*,merge_commit_sha,merged_at,now=None):
 x=clone(d);t=ts(now);m=x["integration_controller"].get("active_merge");c=x["global_controller"].get("control_operation")
 if not isinstance(m,dict) or m.get("coordinator_id")!="CONTROL" or m.get("phase")!="merge_in_flight" or not isinstance(c,dict) or c.get("state")!="merge_in_progress":raise TransitionError("active control merge and merge_in_progress state required")
 need_sha(merge_commit_sha,"merge SHA");mt=ts(merged_at)
 if mt>t:raise TransitionError("merged_at cannot be future")
 c["state"]="merged_pending_post_ci";c["pull_request"].update({"state":"merged_pending_post_ci","merge_commit_sha":merge_commit_sha,"merged_at":iso(mt)})
 m.update({"phase":"post_merge_ci","merge_commit_sha":merge_commit_sha,"merged_at":iso(mt)})
 event(x,"control_plane_merge_recorded",t,operation_id=c["operation_id"],pr_number=m["pr_number"],merge_commit_sha=merge_commit_sha,merged_at=iso(mt))
 check(x,t);return x

def release_control_operation(d,*,post_merge_ci_run_id,post_merge_ci_conclusion,verified_main_sha,open_pr_count,role_activation_task_status_blob_sha=None,now=None):
 x=clone(d);t=ts(now);c=x["global_controller"].get("control_operation");m=x["integration_controller"].get("active_merge")
 if not isinstance(c,dict) or c.get("state")!="merged_pending_post_ci" or not isinstance(m,dict) or m.get("phase")!="post_merge_ci":raise TransitionError("control Post-merge state required")
 if need_sha(verified_main_sha,"main")!=m.get("merge_commit_sha"):raise TransitionError("main not at exact merge SHA")
 if not isinstance(open_pr_count,int) or isinstance(open_pr_count,bool) or open_pr_count!=0 or not isinstance(post_merge_ci_run_id,int) or isinstance(post_merge_ci_run_id,bool) or post_merge_ci_run_id<1 or post_merge_ci_conclusion!="success":raise TransitionError("zero open PRs and successful exact-SHA Post-merge CI required")
 r=ledger(x,c["operation_id"]);r.update({"state":"consumed","merge_commit_sha":verified_main_sha,"merged_at":c["pull_request"]["merged_at"],"post_merge_ci_run_id":post_merge_ci_run_id,"post_merge_ci_conclusion":"success","verified_main_sha":verified_main_sha,"open_coordinator_pr_count":0,"released_at":iso(t)})
 if c.get("purpose")=="role_activation":
  activation=c.get("role_activation")
  if not isinstance(activation,dict):raise TransitionError("role activation metadata required at release")
  status_blob=need_sha(role_activation_task_status_blob_sha,"merged Task Status Blob SHA")
  s=slot(x,activation.get("coordinator_id"));live_lease(s,t);a=s.get("assignment")
  if not isinstance(a,dict) or a.get("task_id")!=activation.get("task_id"):raise TransitionError("activated Task no longer owns its Coordinator slot")
  if (a.get("task_status_source_commit_sha"),a.get("task_status_blob_sha"))!=(activation.get("task_status_source_commit_sha"),activation.get("task_status_blob_sha")):
   raise TransitionError("Task Status baseline changed during role activation")
  work_log=activation.get("work_log_path")
  if not isinstance(work_log,str) or work_log in a.get("claimed_paths",[]):raise TransitionError("role Work Log path is invalid or already claimed")
  for other in x["task_coordinators"]:
   if other is s or not isinstance(other.get("assignment"),dict):continue
   if any(overlap(work_log,p) for p in other["assignment"].get("claimed_paths",[])):raise TransitionError("role Work Log collides with another active Task claim")
  claims=a.get("claimed_paths")
  if not isinstance(claims,list):raise TransitionError("Task claimed_paths must be a list")
  claims.append(work_log)
  a["task_status_source_commit_sha"]=verified_main_sha
  a["task_status_blob_sha"]=status_blob
  refs=a.get("readiness_evidence",{}).get("evidence_refs")
  if not isinstance(refs,list):raise TransitionError("Task readiness evidence references are invalid")
  status_ref=f"{activation['task_status_path']}#{status_blob}"
  if status_ref not in refs:refs.append(status_ref)
  r.update({"task_id":activation["task_id"],"coordinator_id":activation["coordinator_id"],
   "activated_role_id":activation["role_id"],"task_status_source_commit_sha":verified_main_sha,
   "task_status_blob_sha":status_blob,"claimed_work_log_path":work_log})
  event(x,"task_role_activation_integrated",t,operation_id=c["operation_id"],task_id=activation["task_id"],
   coordinator_id=activation["coordinator_id"],role_id=activation["role_id"],work_log_path=work_log,
   task_status_source_commit_sha=verified_main_sha,task_status_blob_sha=status_blob)
 elif role_activation_task_status_blob_sha is not None:
  raise TransitionError("Task Status Blob SHA is accepted only for a role activation operation")
 event(x,"control_operation_released",t,operation_id=c["operation_id"],reserved_version=c["reserved_version"],pr_number=c["pull_request"]["number"],merge_commit_sha=verified_main_sha,post_merge_ci_run_id=post_merge_ci_run_id,verified_main_sha=verified_main_sha,open_pr_count=0)
 x["global_controller"]["control_operation"]=None;x["integration_controller"]["active_merge"]=None;x["integration_controller"]["last_integrated_main_sha"]=verified_main_sha;x["state"]="ready"
 check(x,t);return x

def recover_task_coordinator(d,*,coordinator_id,lease_id,observed_task_id,observed_status_blob_sha,observed_source_commit_sha,observed_task_status_candidate_sha,observed_task_status_candidate_parent_sha,branch_exists,branch_name,branch_head_sha,candidate_exists,candidate_sha,candidate_parent_sha,open_pr_exists,open_pr_number,open_pr_head_sha,open_pr_base_sha,live_main_sha,ci_run_id,ci_conclusion,now=None):
 x=clone(d);t=ts(now);s=slot(x,coordinator_id);l=s.get("lease");a=s.get("assignment")
 if s.get("state") not in {"active","recovery_required"} or not isinstance(l,dict) or l.get("lease_id")!=lease_id or not isinstance(a,dict):raise TransitionError("exact slot Lease and Task assignment required")
 if t<ts(l["expires_at"]):raise TransitionError("Task Lease has not expired")
 if (observed_task_id,observed_status_blob_sha,observed_source_commit_sha)!=(a.get("task_id"),a.get("task_status_blob_sha"),a.get("task_status_source_commit_sha")):
  raise TransitionError("Task recovery requires exact Task ID, Task Status blob SHA and source Commit SHA")
 if not isinstance(branch_exists,bool) or not isinstance(open_pr_exists,bool) or not isinstance(candidate_exists,bool):
  raise TransitionError("branch, Candidate and PR existence must be verified booleans")
 need_sha(live_main_sha,"live_main_sha")
 if branch_exists:
  if not isinstance(branch_name,str) or branch_name!=f"senior-validation/{a['task_id']}/{l['attempt_id']}":
   raise TransitionError("recovery branch name must match exact Task ID and Lease Attempt")
  need_sha(branch_head_sha,"branch_head_sha")
  if not candidate_exists:raise TransitionError("a Coordinator validation branch cannot be resumed without its exact recorded Candidate")
 elif branch_name is not None or branch_head_sha is not None:
  raise TransitionError("an absent branch must not report branch name or Head SHA")
 if candidate_exists:
  need_sha(candidate_sha,"candidate_sha");need_sha(candidate_parent_sha,"candidate_parent_sha")
  if candidate_parent_sha!=a["base_main_sha"]:raise TransitionError("recovery Candidate parent differs from immutable Task Base")
  if (observed_task_status_candidate_sha,observed_task_status_candidate_parent_sha)!=(candidate_sha,candidate_parent_sha):
   raise TransitionError("recovery Candidate SHA/parent must equal the Candidate record parsed from the exact Task Status blob")
 elif any(value is not None for value in (candidate_sha,candidate_parent_sha,observed_task_status_candidate_sha,observed_task_status_candidate_parent_sha)):
  raise TransitionError("absent Candidate must not report Candidate SHA/parent in either Git or Task Status evidence")
 p=s.get("pull_request")
 if open_pr_exists:
  if not isinstance(p,dict) or p.get("state")!="open" or p.get("number")!=open_pr_number:
   raise TransitionError("verified open PR must match this Task slot")
  if not branch_exists or not candidate_exists or branch_name!=p.get("branch_name"):
   raise TransitionError("open Task PR requires its exact recorded branch and Candidate")
  if (open_pr_head_sha,open_pr_base_sha,branch_head_sha)!=(p.get("head_sha"),p.get("base_sha"),p.get("head_sha")):
   raise TransitionError("verified branch and Task PR Head/Base identity mismatch")
  if candidate_sha!=p.get("candidate_sha") or candidate_parent_sha!=p.get("candidate_parent_sha"):
   raise TransitionError("verified Candidate SHA/parent differs from recorded Task PR")
  if not isinstance(ci_run_id,int) or isinstance(ci_run_id,bool) or ci_run_id<1 or ci_conclusion!="success" or open_pr_base_sha!=live_main_sha:
   raise TransitionError("exact current-main Task PR Head/Base CI success required")
 elif p is not None:
  raise TransitionError("Task Status/Pool records a PR that is absent from live GitHub evidence; reconcile explicitly")
 elif any(value is not None for value in (open_pr_number,open_pr_head_sha,open_pr_base_sha,ci_run_id,ci_conclusion)):
  raise TransitionError("absent PR must not report PR identity or CI evidence")
 if not branch_exists and candidate_exists and candidate_parent_sha!=a["base_main_sha"]:
  raise TransitionError("unreferenced Candidate recovery must retain exact immutable Task Base")
 l["last_heartbeat_at"]=iso(t);l["expires_at"]=iso(t+timedelta(seconds=l["lease_duration_seconds"]));s["state"]="active"
 event(x,"task_coordinator_lease_recovered",t,coordinator_id=coordinator_id,task_id=a["task_id"],lease_id=lease_id,
  observed_task_id=observed_task_id,observed_status_blob_sha=observed_status_blob_sha,observed_source_commit_sha=observed_source_commit_sha,
  observed_task_status_candidate_sha=observed_task_status_candidate_sha,observed_task_status_candidate_parent_sha=observed_task_status_candidate_parent_sha,
  branch_exists=branch_exists,branch_name=branch_name,branch_head_sha=branch_head_sha,candidate_exists=candidate_exists,
  candidate_sha=candidate_sha,candidate_parent_sha=candidate_parent_sha,open_pr_exists=open_pr_exists,
  open_pr_number=open_pr_number,open_pr_head_sha=open_pr_head_sha,open_pr_base_sha=open_pr_base_sha,
  ci_run_id=ci_run_id,ci_conclusion=ci_conclusion)
 check(x,t);return x

def reconcile_task_status_provenance(d,*,coordinator_id,task_id,expected_status_source_commit_sha,expected_status_blob_sha,
                                         observed_status_source_commit_sha,observed_status_blob_sha,observed_task_id,
                                         observed_graph_status,observed_team_id,observed_batch_id,observed_base_main_sha,
                                         observed_snapshot_commit_sha,observed_claimed_paths,observed_candidate_sha,
                                         observed_candidate_parent_sha,observed_integration_status,
                                         observed_main_integration_commit_sha,observed_pull_request_state,
                                         source_is_ancestor,blob_verified,candidate_merge_is_ancestor,
                                         branch_exists,open_pr_exists,live_main_sha,now=None):
 """Reconcile a stale occupied slot only against exact current-main Task Status bytes and verified Git evidence."""
 x=clone(d);t=ts(now);need_sha(live_main_sha,"live main SHA")
 control=x.get("global_controller",{}).get("control_operation")
 if not isinstance(control,dict) or control.get("purpose")!="recovery" or control.get("state") not in {"reserved","open"}:
  raise TransitionError("an active Recovery control operation is required")
 if control.get("base_main_sha")!=live_main_sha or x.get("integration_controller",{}).get("active_merge") is not None:
  raise TransitionError("Recovery control Base must equal live main and no main merge may be active")
 if any(isinstance(z.get("pull_request"),dict) and z["pull_request"].get("state")=="open" for z in x["task_coordinators"]):
  raise TransitionError("provenance reconciliation is exclusive with every open Task PR")
 s=slot(x,coordinator_id);a=s.get("assignment");lease=live_lease(s,t)
 if not isinstance(a,dict) or a.get("task_id")!=task_id:raise TransitionError("exact occupied Task assignment required")
 if s.get("pull_request") is not None:raise TransitionError("Task slot has pending integration metadata")
 if (a.get("task_status_source_commit_sha"),a.get("task_status_blob_sha"))!=(expected_status_source_commit_sha,expected_status_blob_sha):
  raise TransitionError("expected stale Task Status provenance differs from immutable slot assignment")
 for value,label in ((expected_status_source_commit_sha,"expected source Commit"),(expected_status_blob_sha,"expected source Blob"),
                     (observed_status_source_commit_sha,"observed source Commit"),(observed_status_blob_sha,"observed Task Status Blob")):
  need_sha(value,label)
 if observed_status_source_commit_sha!=live_main_sha or source_is_ancestor is not True or blob_verified is not True:
  raise TransitionError("new Task Status provenance must be exact current main with independently verified ancestry and Blob")
 if (observed_task_id,observed_graph_status,observed_team_id,observed_batch_id)!=(task_id,"in_progress",a.get("team_id"),a.get("batch_id")):
  raise TransitionError("Task identity, graph state, Team or Batch changed during provenance reconciliation")
 if (observed_base_main_sha,observed_snapshot_commit_sha)!=(a.get("base_main_sha"),a.get("snapshot_commit_sha")):
  raise TransitionError("immutable Task Base/Snapshot must remain unchanged")
 if not isinstance(observed_claimed_paths,list) or len(observed_claimed_paths)!=len(set(observed_claimed_paths)):
  raise TransitionError("observed claimed_paths must be a unique string array")
 if any(not isinstance(path,str) or not path.strip() or any(overlap(path,z) for z in SERIAL_PATHS) for path in observed_claimed_paths):
  raise TransitionError("observed claimed_paths contain an invalid or Coordinator-serialized path")
 old_claims=a.get("claimed_paths")
 if not isinstance(old_claims,list) or not set(observed_claimed_paths).issubset(set(old_claims)):
  raise TransitionError("provenance reconciliation may remove stale claims but cannot introduce new claims")
 if branch_exists is not False or open_pr_exists is not False:
  raise TransitionError("exact current Lease branch and Task PR must both be verified absent")
 candidate_fields=(observed_candidate_sha,observed_candidate_parent_sha,observed_main_integration_commit_sha)
 if observed_candidate_sha is None:
  if any(value is not None for value in candidate_fields) or observed_integration_status!="not_ready" or observed_pull_request_state!="not_created" or candidate_merge_is_ancestor is not False:
   raise TransitionError("absent Candidate requires explicit not_ready/no-PR evidence")
 else:
  need_sha(observed_candidate_sha,"Candidate SHA")
  need_sha(observed_candidate_parent_sha,"Candidate parent SHA")
  need_sha(observed_main_integration_commit_sha,"main integration Commit SHA")
  if observed_candidate_parent_sha!=a.get("base_main_sha") or observed_integration_status!="integrated" or observed_pull_request_state!="merged" or candidate_merge_is_ancestor is not True:
   raise TransitionError("existing Candidate must be integrated from immutable Base with merged PR and exact main ancestry")
 task_status_path=f"Production/Development/Tasks/{task_id}/task-status.md"
 refs=a.get("readiness_evidence",{}).get("evidence_refs")
 if not isinstance(refs,list):raise TransitionError("Task readiness evidence references are invalid")
 status_ref=f"{task_status_path}#{observed_status_blob_sha}"
 if status_ref not in refs:refs.append(status_ref)
 previous_claims=list(old_claims)
 a["task_status_source_commit_sha"]=observed_status_source_commit_sha
 a["task_status_blob_sha"]=observed_status_blob_sha
 a["claimed_paths"]=list(observed_claimed_paths)
 event(x,"task_status_provenance_reconciled",t,coordinator_id=coordinator_id,task_id=task_id,
  previous_task_status_source_commit_sha=expected_status_source_commit_sha,previous_task_status_blob_sha=expected_status_blob_sha,
  task_status_source_commit_sha=observed_status_source_commit_sha,task_status_blob_sha=observed_status_blob_sha,
  previous_claimed_paths=previous_claims,claimed_paths=list(observed_claimed_paths),
  candidate_sha=observed_candidate_sha,main_integration_commit_sha=observed_main_integration_commit_sha)
 check(x,t);return x

def release_task_coordinator(d,*,coordinator_id,graph_status,acceptance_total,acceptance_passed,main_integration_commit_sha,task_status_blob_sha,now=None):
 x=clone(d);t=ts(now);s=slot(x,coordinator_id)
 if s.get("state")!="active" or not isinstance(s.get("lease"),dict):raise TransitionError("active Task Coordinator required")
 if s.get("pull_request") is not None:raise TransitionError("cannot release while PR or integration pending")
 if graph_status!="done" or not isinstance(acceptance_total,int) or acceptance_total<1 or acceptance_passed!=acceptance_total:raise TransitionError("Task and all acceptance criteria must be done")
 need_sha(main_integration_commit_sha,"main integration SHA");need_sha(task_status_blob_sha,"Task Status blob SHA")
 tid=s["assignment"]["task_id"]
 s["history"].append({"task_id":tid,"completed_at":iso(t),"main_integration_commit_sha":main_integration_commit_sha,"task_status_blob_sha":task_status_blob_sha,"acceptance_total":acceptance_total,"acceptance_passed":acceptance_passed})
 s.update({"state":"idle","assignment":None,"lease":None,"pull_request":None,"adoption_blockers":[]})
 event(x,"task_coordinator_released",t,coordinator_id=coordinator_id,task_id=tid,main_integration_commit_sha=main_integration_commit_sha,task_status_blob_sha=task_status_blob_sha)
 check(x,t);return x

def _extract_task_status_record(text_value):
 fence=text_value.find("```json")
 if fence<0:raise ValueError("Task Status is missing its canonical JSON record fence")
 start=text_value.find("{",fence+len("```json"))
 if start<0:raise ValueError("Task Status canonical JSON record is missing")
 value,_=json.JSONDecoder().raw_decode(text_value[start:])
 if not isinstance(value,dict):raise ValueError("Task Status canonical JSON record must be an object")
 return value

def _git_value(root,args):
 result=subprocess.run(["git","-C",str(root),*args],capture_output=True,text=True,encoding="utf-8",errors="replace")
 if result.returncode!=0:
  detail=result.stderr.strip() or result.stdout.strip() or "Git command failed"
  raise ValueError(f"git {' '.join(args)}: {detail}")
 return result.stdout.strip()

def validate_pool_against_repository(document,repo_root):
 """Validate occupied Coordinator slots against the checked-out Graph, Registry and pinned Task Status source commits."""
 errors=[]
 root=Path(repo_root).resolve()
 required_paths={
  "graph":root/"Production/Development/dependency-graph.json",
  "registry":root/"Production/Development/team-registry.json",
  "readiness_history":root/"Production/Development/team-readiness-history.md",
 }
 for label,file_path in required_paths.items():
  if not file_path.is_file():
   errors.append(f"REPOSITORY_CANONICAL_FILE_MISSING: {label}: {file_path}")
 if errors:return errors
 try:
  graph=json.loads(required_paths["graph"].read_text(encoding="utf-8"))
  registry=json.loads(required_paths["registry"].read_text(encoding="utf-8"))
  readiness=required_paths["readiness_history"].read_text(encoding="utf-8")
 except (OSError,UnicodeError,json.JSONDecodeError) as exc:
  return [f"REPOSITORY_CANONICAL_FILE_INVALID: {exc}"]
 try:
  from tools.graph_guard import derive_execution_waves
  schedule,waves=derive_execution_waves(graph)
 except (ImportError,ValueError,TypeError,KeyError) as exc:
  return [f"GRAPH_WAVE_DERIVATION_FAILED: {exc}"]
 nodes=graph.get("tasks") if isinstance(graph,dict) else None
 if not isinstance(nodes,list):
  return ["GRAPH_TASKS_MUST_BE_AN_ARRAY"]
 graph_by_id={}
 for index,node in enumerate(nodes):
  if not isinstance(node,dict) or not isinstance(node.get("id"),str):
   errors.append(f"GRAPH_TASK_NODE_INVALID: {index}")
   continue
  if node["id"] in graph_by_id:
   errors.append(f"GRAPH_TASK_ID_DUPLICATED: {node['id']}")
  graph_by_id[node["id"]]=node
 teams=registry.get("teams") if isinstance(registry,dict) else None
 if not isinstance(teams,list):
  errors.append("TEAM_REGISTRY_TEAMS_MUST_BE_AN_ARRAY")
  teams=[]
 teams_by_id={team.get("team_id"):team for team in teams if isinstance(team,dict) and isinstance(team.get("team_id"),str)}
 execution_policy=registry.get("execution_policy",{}) if isinstance(registry,dict) else {}
 coordinator_policy=registry.get("coordinator_integration",{}) if isinstance(registry,dict) else {}
 if not isinstance(execution_policy,dict) or execution_policy.get("max_concurrent_tasks",0)<4 or execution_policy.get("require_same_execution_wave") is not True:
  errors.append("REGISTRY_DOES_NOT_AUTHORIZE_FOUR_TASKS_IN_ONE_GRAPH_WAVE")
 if not isinstance(coordinator_policy,dict) or coordinator_policy.get("coordinator_instances")!=4 or coordinator_policy.get("max_open_task_validation_prs")!=4 or coordinator_policy.get("max_concurrent_main_merges")!=1:
  errors.append("REGISTRY_COORDINATOR_CAPACITY_POLICY_MISMATCH")
 occupied=[slot_item for slot_item in document.get("task_coordinators",[]) if isinstance(slot_item,dict) and slot_item.get("state")!="idle"]
 occupied_ids={slot_item.get("assignment",{}).get("task_id") for slot_item in occupied if isinstance(slot_item.get("assignment"),dict)}
 graph_active={task_id for task_id,node in graph_by_id.items() if node.get("status")=="in_progress"}
 missing=graph_active-occupied_ids
 if missing:
  errors.append("GRAPH_ACTIVE_TASKS_WITHOUT_COORDINATOR_SLOTS: "+", ".join(sorted(missing)))
 for slot_item in occupied:
  coordinator_id=slot_item.get("coordinator_id")
  assignment=slot_item.get("assignment")
  if not isinstance(assignment,dict):
   errors.append(f"{coordinator_id}: REPOSITORY_ASSIGNMENT_MISSING")
   continue
  task_id=assignment.get("task_id")
  node=graph_by_id.get(task_id)
  if not isinstance(node,dict):
   errors.append(f"{coordinator_id}: TASK_NOT_FOUND_IN_CANONICAL_GRAPH: {task_id}")
   continue
  if node.get("status") not in {"in_progress","done"}:
   errors.append(f"{coordinator_id}: GRAPH_TASK_NOT_ACTIVE_OR_COMPLETED: {task_id}: {node.get('status')}")
  expected_plan=schedule.get(task_id)
  if not isinstance(expected_plan,dict):
   errors.append(f"{coordinator_id}: GRAPH_WAVE_NOT_DERIVED: {task_id}")
   continue
  for field in ("wave_id",):
   if assignment.get(field)!=expected_plan.get(field):
    errors.append(f"{coordinator_id}: {field.upper()}_DIFFERS_FROM_CANONICAL_GRAPH: {task_id}")
  expected_dependencies=node.get("depends_on",[])
  if not isinstance(expected_dependencies,list) or any(not isinstance(x,str) for x in expected_dependencies):
   errors.append(f"{coordinator_id}: GRAPH_DEPENDENCIES_INVALID: {task_id}")
   expected_dependencies=[]
  evidence=assignment.get("readiness_evidence",{})
  evidence_prereqs=evidence.get("prerequisites",[]) if isinstance(evidence,dict) else []
  evidence_ids=[x.get("task_id") for x in evidence_prereqs if isinstance(x,dict)]
  if set(evidence_ids)!=set(expected_dependencies) or len(evidence_ids)!=len(expected_dependencies):
   errors.append(f"{coordinator_id}: ASSIGNMENT_PREREQUISITES_DIFFER_FROM_GRAPH: {task_id}")
  for dependency_id in expected_dependencies:
   predecessor=graph_by_id.get(dependency_id)
   review=next((x for x in evidence_prereqs if isinstance(x,dict) and x.get("task_id")==dependency_id),None)
   if not isinstance(predecessor,dict) or predecessor.get("status")!="done":
    errors.append(f"{coordinator_id}: GRAPH_PREREQUISITE_NOT_DONE: {task_id} -> {dependency_id}")
   if not isinstance(review,dict) or review.get("validation_status")!="validated" or review.get("observed_predecessor_status")!="done":
    errors.append(f"{coordinator_id}: PREREQUISITE_EVIDENCE_NOT_VALIDATED: {task_id} -> {dependency_id}")
  team_id=assignment.get("team_id")
  if team_id not in teams_by_id:
   errors.append(f"{coordinator_id}: TEAM_NOT_REGISTERED: {team_id}")
  else:
   prefixes=teams_by_id[team_id].get("task_id_prefixes",[])
   if not isinstance(prefixes,list) or not any(isinstance(prefix,str) and task_id.startswith(prefix) for prefix in prefixes):
    errors.append(f"{coordinator_id}: TASK_ID_NOT_AUTHORIZED_FOR_TEAM: {task_id}")
  batch_id=assignment.get("batch_id")
  if not isinstance(batch_id,str) or batch_id not in readiness:
   errors.append(f"{coordinator_id}: BATCH_MANIFEST_NOT_FOUND: {batch_id}")
  task_status_path=f"Production/Development/Tasks/{task_id}/task-status.md"
  source_sha=assignment.get("task_status_source_commit_sha")
  source_blob=assignment.get("task_status_blob_sha")
  base_sha=assignment.get("base_main_sha")
  snapshot_tree=assignment.get("snapshot_tree_sha")
  for value,label in ((source_sha,"Task Status source Commit"),(source_blob,"Task Status source Blob"),
                      (base_sha,"immutable Task Base"),(snapshot_tree,"Snapshot Tree")):
   if not valid_sha(value):
    errors.append(f"{coordinator_id}: {label} SHA INVALID")
  if not all(valid_sha(value) for value in (source_sha,source_blob,base_sha,snapshot_tree)):
   continue
  try:
   _git_value(root,["cat-file","-e",f"{source_sha}^{{commit}}"])
   _git_value(root,["merge-base","--is-ancestor",source_sha,"HEAD"])
   actual_source_blob=_git_value(root,["rev-parse",f"{source_sha}:{task_status_path}"])
   if actual_source_blob!=source_blob:
    errors.append(f"{coordinator_id}: TASK_STATUS_SOURCE_BLOB_MISMATCH: {task_id}")
   actual_tree=_git_value(root,["rev-parse",f"{base_sha}^{{tree}}"])
   if actual_tree!=snapshot_tree:
    errors.append(f"{coordinator_id}: IMMUTABLE_SNAPSHOT_TREE_MISMATCH: {task_id}")
   _git_value(root,["merge-base","--is-ancestor",base_sha,source_sha])
   status_source=_git_value(root,["show",f"{source_sha}:{task_status_path}"])
   heading_task=re.search(r"^- Task ID:\s*(\S+)\s*$",status_source,re.MULTILINE)
   heading_status=re.search(r"^- Graph status:\s*(\S+)\s*$",status_source,re.MULTILINE)
   if not heading_task or heading_task.group(1)!=task_id:
    errors.append(f"{coordinator_id}: TASK_STATUS_IDENTITY_MISMATCH: {task_id}")
   if not heading_status or heading_status.group(1)!=node.get("status"):
    errors.append(f"{coordinator_id}: TASK_STATUS_GRAPH_STATE_MISMATCH: {task_id}")
   task_status_record=_extract_task_status_record(status_source)
   execution_plan=task_status_record.get("execution_plan")
   if not isinstance(execution_plan,dict):
    raise ValueError("canonical Task Status execution_plan missing or invalid")
   team_execution=execution_plan.get("team_execution")
   if not isinstance(team_execution,dict):
    raise ValueError("execution_plan.team_execution missing or invalid")
   if task_status_record.get("task_id")!=task_id:
    errors.append(f"{coordinator_id}: TASK_STATUS_CANONICAL_RECORD_ID_MISMATCH: {task_id}")
   if execution_plan.get("wave_id")!=expected_plan.get("wave_id") or execution_plan.get("topological_order")!=expected_plan.get("topological_order") or execution_plan.get("wave_index")!=expected_plan.get("wave_index"):
    errors.append(f"{coordinator_id}: TASK_STATUS_EXECUTION_PLAN_DIFFERS_FROM_GRAPH: {task_id}")
   if execution_plan.get("scheduling_mode")!="controlled_parallel" or execution_plan.get("parallelism_authorized") is not True:
    errors.append(f"{coordinator_id}: TASK_STATUS_PARALLELISM_NOT_AUTHORIZED: {task_id}")
   actual_fields={
    "team_id":team_execution.get("team_id"),
    "batch_id":team_execution.get("execution_batch_id"),
    "workspace_id":team_execution.get("workspace_id"),
    "base_main_sha":team_execution.get("base_main_sha"),
    "snapshot_commit_sha":team_execution.get("snapshot_commit_sha"),
    "snapshot_tree_sha":team_execution.get("snapshot_tree_sha"),
    "claimed_paths":team_execution.get("claimed_paths"),
    "owned_contract_ids":team_execution.get("owned_contract_ids"),
    "consumed_contract_ids":team_execution.get("consumed_contract_ids"),
    "exclusive_resource_claims":team_execution.get("exclusive_resource_claims"),
   }
   for key,value in actual_fields.items():
    if assignment.get(key)!=value:
     errors.append(f"{coordinator_id}: TASK_STATUS_{key.upper()}_MISMATCH: {task_id}")
   status_reviews=task_status_record.get("prerequisite_reviews",[])
   if not isinstance(status_reviews,list):
    errors.append(f"{coordinator_id}: TASK_STATUS_PREREQUISITE_REVIEWS_INVALID: {task_id}")
   else:
    review_ids=[x.get("task_id") for x in status_reviews if isinstance(x,dict)]
    if set(review_ids)!=set(expected_dependencies) or len(review_ids)!=len(expected_dependencies):
     errors.append(f"{coordinator_id}: TASK_STATUS_PREREQUISITES_DIFFER_FROM_GRAPH: {task_id}")
    for dependency_id in expected_dependencies:
     status_review=next((x for x in status_reviews if isinstance(x,dict) and x.get("task_id")==dependency_id),None)
     if not isinstance(status_review,dict) or status_review.get("validation_status")!="validated" or status_review.get("observed_predecessor_status")!="done":
      errors.append(f"{coordinator_id}: TASK_STATUS_PREREQUISITE_NOT_VALIDATED: {task_id} -> {dependency_id}")
  except (ValueError,KeyError,TypeError,IndexError) as exc:
   errors.append(f"{coordinator_id}: TASK_STATUS_OR_GIT_EVIDENCE_INVALID: {task_id}: {exc}")

 control_operation=document.get("global_controller",{}).get("control_operation")
 if isinstance(control_operation,dict) and control_operation.get("purpose")=="role_activation":
  activation=control_operation.get("role_activation",{})
  task_id=activation.get("task_id") if isinstance(activation,dict) else None
  role_id=activation.get("role_id") if isinstance(activation,dict) else None
  status_path=activation.get("task_status_path") if isinstance(activation,dict) else None
  try:
   if not isinstance(activation,dict):raise ValueError("role activation metadata missing")
   if status_path!=f"Production/Development/Tasks/{task_id}/task-status.md":raise ValueError("role activation Task Status path mismatch")
   if activation.get("changed_paths")!=[status_path,"Production/Development/team-readiness-history.md"]:raise ValueError("role activation changed-path scope mismatch")
   source_sha=activation.get("task_status_source_commit_sha")
   source_blob=activation.get("task_status_blob_sha")
   source_status=_git_value(root,["show",f"{source_sha}:{status_path}"])
   actual_source_blob=_git_value(root,["rev-parse",f"{source_sha}:{status_path}"])
   if actual_source_blob!=source_blob:raise ValueError("queued Task Status source Blob SHA mismatch")
   source_record=_extract_task_status_record(source_status)
   source_roles=[row for row in source_record.get("agent_reviews",[]) if isinstance(row,dict) and row.get("role_id")==role_id]
   if len(source_roles)!=1 or source_roles[0].get("state")!="queued" or source_roles[0].get("normal_activation_count")!=0:
    raise ValueError("exact source Task Status must show the role queued with zero prior normal activations")
   if source_record.get("task_id")!=task_id or source_record.get("graph_status")!="in_progress":
    raise ValueError("source Task Status identity/state mismatch")
   if source_record.get("execution_plan",{}).get("team_execution",{}).get("base_main_sha")!=slot(document,activation.get("coordinator_id"))["assignment"].get("base_main_sha"):
    raise ValueError("role activation must preserve the slot's immutable Task Base")
   expected_changed=sorted(activation.get("changed_paths",[]))
   actual_changed=sorted(filter(None,_git_value(root,["diff","--name-only",f"{control_operation.get('base_main_sha')}...HEAD"]).splitlines()))
   if actual_changed!=expected_changed:
    raise ValueError(f"role activation PR changed paths differ from the exact two-file allowlist: {actual_changed!r}")
   current_status=(root/status_path).read_text(encoding="utf-8")
   current_record=_extract_task_status_record(current_status)
   role_rows=[row for row in current_record.get("agent_reviews",[]) if isinstance(row,dict) and row.get("role_id")==role_id]
   if len(role_rows)!=1:raise ValueError("activated role must have exactly one canonical agent_reviews record")
   role_record=role_rows[0]
   if role_record.get("state")!="active" or role_record.get("normal_activation_count")!=1 or role_record.get("execution_mode")!="same_assistant_sequential_role_scoped_pass":
    raise ValueError("Task Status does not contain the exact active one-time role lifecycle")
   expected_work_log=f"Production/Development/Tasks/{task_id}/{role_id}/work-log.md"
   if activation.get("work_log_path")!=expected_work_log or not (root/expected_work_log).is_file():
    raise ValueError("activated role Work Log path is missing or incorrect")
   team_execution=current_record.get("execution_plan",{}).get("team_execution",{})
   if expected_work_log not in team_execution.get("claimed_paths",[]):
    raise ValueError("activated role Work Log is not in the current Task write-authorization set")
   markdown_heading=f"### {role_id}"
   if markdown_heading not in current_status:raise ValueError("human-readable role lifecycle section is missing")
   section=current_status.split(markdown_heading,1)[1].split("\n### ",1)[0]
   if "- State: active" not in section or "- Normal activation count: 1" not in section or "- Execution mode: same_assistant_sequential_role_scoped_pass" not in section:
    raise ValueError("human-readable role lifecycle differs from canonical JSON")
   activation_header=f"## {activation.get('activated_at')} — {task_id} — ROLE ACTIVATION — {role_id}"
   if readiness.count(activation_header)!=1:raise ValueError("append-only readiness history is missing the unique activation event")
  except (OSError,UnicodeError,ValueError,TypeError,KeyError,IndexError) as exc:
   errors.append(f"ROLE_ACTIVATION_REPOSITORY_EVIDENCE_INVALID: {exc}")
 return errors

def validate_pr_inventory(d,inventory,live_main_sha):
 e=[]
 if not valid_sha(live_main_sha):return ["LIVE_MAIN_SHA_INVALID"]
 if not isinstance(inventory,list):return ["PR_INVENTORY_MUST_BE_ARRAY"]
 actual={}
 for p in inventory:
  if not isinstance(p,dict):e.append("PR_INVENTORY_ITEM_INVALID");continue
  n=p.get("number")
  if not isinstance(n,int) or isinstance(n,bool) or n<1 or n in actual:e.append("PR_NUMBER_INVALID_OR_DUPLICATED");continue
  actual[n]=p
 expected={}
 for s in d.get("task_coordinators",[]):
  if isinstance(s,dict) and isinstance(s.get("pull_request"),dict) and s["pull_request"].get("state")=="open":
   p=s["pull_request"];expected[p["number"]]=(s["coordinator_id"],p["branch_name"],p["head_sha"],p["base_sha"])
 c=d.get("global_controller",{}).get("control_operation")
 if isinstance(c,dict) and isinstance(c.get("pull_request"),dict) and c["pull_request"].get("state")=="open":
  p=c["pull_request"];expected[p["number"]]=("CONTROL",c["branch_name"],p["head_sha"],p["base_sha"])
 for n,p in actual.items():
  h=p.get("head") if isinstance(p.get("head"),dict) else {};b=p.get("base") if isinstance(p.get("base"),dict) else {}
  if b.get("ref")!="main":e.append(f"PR #{n} must target main")
  if n not in expected:
   if p.get("draft") is True:
    # A newly-created Draft is an uncommitted hand-off window; it is not reviewable
    # and is deliberately omitted until its exact identity is CAS-recorded.
    continue
   e.append(f"UNTRACKED_OPEN_COORDINATOR_PR: #{n}")
   continue
  owner,expected_branch,expected_head,expected_base=expected[n]
  if (h.get("ref"),h.get("sha"))!=(expected_branch,expected_head):
   e.append(f"OPEN_PR_IDENTITY_MISMATCH: #{n}")
  actual_base=b.get("sha")
  if actual_base!=expected_base:
   slot_record=next((x for x in d.get("task_coordinators",[]) if x.get("coordinator_id")==owner),None) if owner!="CONTROL" else None
   expected_pr=slot_record.get("pull_request") if slot_record else (control.get("pull_request") if isinstance(control,dict) else None)
   stale_ok=owner!="CONTROL" and isinstance(expected_pr,dict) and expected_pr.get("needs_revalidation") is True
   stale_ok=stale_ok and (actual_base==live_main_sha or actual_base==expected_base)
   if not stale_ok:e.append(f"OPEN_PR_BASE_IDENTITY_MISMATCH: #{n}")
 for n,ident in expected.items():
  if n not in actual:
   m=d.get("integration_controller",{}).get("active_merge")
   allowed=isinstance(m,dict) and m.get("phase")=="merge_in_flight" and m.get("pr_number")==n and m.get("expected_base_sha")!=live_main_sha
   if not allowed:e.append(f"LOCK_RECORDS_MISSING_OPEN_PR: #{n} ({ident[0]})")
 tasks=[x for x in expected.values() if x[0]!="CONTROL"];controls=[x for x in expected.values() if x[0]=="CONTROL"]
 if len(tasks)>4:e.append("OPEN_TASK_PR_LIMIT_EXCEEDED")
 if tasks and controls:e.append("CONTROL_AND_TASK_PR_EXCLUSIVITY_VIOLATION")
 if len(controls)>1:e.append("MULTIPLE_CONTROL_PRS")
 m=d.get("integration_controller",{}).get("active_merge")
 if isinstance(m,dict) and m.get("pr_number") in actual:
  p=actual[m["pr_number"]];h=p.get("head",{});b=p.get("base",{})
  if h.get("sha")!=m.get("expected_head_sha") or b.get("sha")!=live_main_sha:e.append("ACTIVE_MERGE_NOT_PINNED_TO_LIVE_MAIN")
 return e

def apply_action(d,a):
 if not isinstance(a,dict) or not isinstance(a.get("action"),str):raise TransitionError("action name required")
 name=a["action"];args={k:v for k,v in a.items() if k!="action"}
 funcs={"enqueue_request":enqueue_request,"admit_task":admit_task,"adopt_existing_task":adopt_existing_task,
 "heartbeat_task":heartbeat_task,"open_task_validation_pr":open_task_validation_pr,"record_task_pr_ci":record_task_pr_ci,
 "refresh_task_pr_after_main_advance":refresh_task_pr_after_main_advance,"queue_task_for_integration":queue_task_for_integration,
 "acquire_integration":acquire_integration,"record_integration_merge":record_integration_merge,"complete_integration":complete_integration,
 "reserve_control_operation":reserve_control_operation,"reserve_task_role_activation":reserve_task_role_activation,"record_control_branch_head":record_control_branch_head,
 "heartbeat_control_operation":heartbeat_control_operation,"recover_control_operation":recover_control_operation,
 "record_control_pr":record_control_pr,"refresh_control_pr_head":refresh_control_pr_head,"record_control_ci":record_control_ci,
 "begin_control_merge":begin_control_merge,"record_control_merge":record_control_merge,"release_control_operation":release_control_operation,
 "recover_task_coordinator":recover_task_coordinator,"reconcile_task_status_provenance":reconcile_task_status_provenance,"release_task_coordinator":release_task_coordinator}
 f=funcs.get(name)
 if f is None:raise TransitionError(f"unsupported action: {name}")
 r=f(d,**args)
 return r[0] if isinstance(r,tuple) else r

def main(argv=None):
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("lock_file",type=Path);p.add_argument("--action-file",type=Path);p.add_argument("--output",type=Path);p.add_argument("--expected-repository")
 a=p.parse_args(argv)
 try:
  d=json.loads(a.lock_file.read_text(encoding="utf-8"))
  if a.action_file:d=apply_action(d,json.loads(a.action_file.read_text(encoding="utf-8")))
  errors=validate_pool(d,a.expected_repository)
  if errors:
   for item in errors:print("ERROR "+item,file=sys.stderr)
   return 1
  rendered=json.dumps(d,ensure_ascii=False,indent=2)+"\n"
  if a.output:a.output.write_text(rendered,encoding="utf-8")
  else:sys.stdout.write(rendered)
  return 0
 except (OSError,UnicodeError,json.JSONDecodeError,TransitionError,TypeError,KeyError) as ex:
  print(f"ERROR COORDINATOR_POOL: {ex}",file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
