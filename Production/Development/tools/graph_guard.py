#!/usr/bin/env python3
"""Validate White-P's minimal DAG and detailed per-task execution records."""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from datetime import datetime
from collections import defaultdict, deque
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any

GRAPH_STATUSES={"not_started","in_progress","done","blocked","deferred_final"}
EDGE_CLASSES={"hard_dependency","contract_or_interface_dependency","sequencing_only","unreviewed"}
EDGE_STATES={"unreviewed","validated","disputed"}
PARAMETER_STATES={"pending","passed","issue_found","not_applicable","needs_consultation"}
AGENT_STATES={"not_scheduled","queued","active","completed","not_applicable","blocked"}
ATTEMPT_RESULTS={"succeeded","failed","partial","blocked","reopened"}
EXECUTION_MODES={"not_run","same_assistant_sequential_role_scoped_pass","independent_agent"}
CONSULTATION_STATES={"requested","answered","accepted","rejected","unresolved"}
REVALIDATION_STATES={"not_required","required","in_review","passed","failed"}
INPUT_AVAILABILITY={"available","pending","blocked","not_applicable"}
OUTPUT_TYPES={"code","test","document","configuration","design","decision","other"}
OUTPUT_STATES={"pending","created","verified","not_applicable"}
ATTEMPT_TEST_RESULTS={"passed","failed","not_run","skipped","pending"}
SOURCE_CHANGE_OPERATIONS={"modify","add","remove","preserve","defer"}
STATUS_START="<!-- WHITEP_TASK_STATUS_RECORD_START -->"
STATUS_END="<!-- WHITEP_TASK_STATUS_RECORD_END -->"
ROLE_IDS=("senior-engineer","execution-engineer","qa-testing-engineer","safety-engineer","project-structure-engineer","design-engineer","ux-interaction-engineer","feasibility-engineer","idea-alignment-engineer","project-mapping-engineer")
BASE_DOCUMENT_ROLES={"safety-engineer","project-structure-engineer","design-engineer","ux-interaction-engineer","project-mapping-engineer"}
FIXED_PARAMETER_IDS={
 "senior-engineer":[f"SE-{i:02d}" for i in range(1,17)],
 "execution-engineer":[f"EX-{i:02d}" for i in range(1,8)],
 "qa-testing-engineer":[f"QA-{i:02d}" for i in range(1,9)],
 "safety-engineer":[f"SAF-{i:02d}" for i in range(1,8)],
 "project-structure-engineer":[f"PS-{i:02d}" for i in range(1,8)],
 "design-engineer":[f"DE-{i:02d}" for i in range(1,9)],
 "ux-interaction-engineer":[f"UX-{i:02d}" for i in range(1,9)],
 "feasibility-engineer":[f"FE-{i:02d}" for i in range(1,8)],
 "idea-alignment-engineer":[f"IA-{i:02d}" for i in range(1,7)],
 "project-mapping-engineer":[f"PM-{i:02d}" for i in range(1,8)],
}
LEGACY_FIXED_PARAMETER_IDS={**FIXED_PARAMETER_IDS,"senior-engineer":[f"SE-{i:02d}" for i in range(1,8)]}
SUPPORTED_SCHEMA_VERSIONS={"1.0","1.1","1.2","1.3","1.4"}
VERIFICATION_GATE_KINDS={"static_analysis","unit","integration","security","product_build","runtime","manual_acceptance","documentation"}
SCHEDULING_MODES={"sequential_default","controlled_parallel"}
MAX_ACTIVE_TASKS=4
CHANGE_REGISTER_STATES={"identified","impact_mapped","reconciliation_in_progress","accepted","rejected"}
IMPACT_CLASSIFICATIONS={"direct","transitive","contract","behavioral","documentation","none"}
RECONCILIATION_DECISIONS={"unchanged","re_review_required","superseded","split","merged","not_affected","reopened","blocked"}
RECONCILIATION_REVIEW_STATES={"pending","reviewed"}

CODE_SUFFIXES={".py",".cs",".kt",".java",".js",".ts",".tsx",".jsx",".cpp",".c",".h",".hpp",".go",".rs",".swift",".sql"}
PLACEHOLDER_PATTERNS=(
 (re.compile(r"\bTODO\b"),"TODO marker"),
 (re.compile(r"\bNotImplementedException\b"),"NotImplementedException"),
 (re.compile(r"\bNotImplementedError\b"),"NotImplementedError"),
 (re.compile(r"\bmock implementation\b",re.I),"mock implementation"),
 (re.compile(r"\bplaceholder implementation\b",re.I),"placeholder implementation"),
 (re.compile(r"\bsimulated response\b",re.I),"simulated response"),
)

@dataclass(frozen=True)
class Finding:
 severity:str
 code:str
 message:str
 def __str__(self): return f"{self.severity} {self.code}: {self.message}"

def extract_status_record(markdown:str)->dict[str,Any]:
 if markdown.count(STATUS_START)!=1 or markdown.count(STATUS_END)!=1:
  raise ValueError("task-status.md must contain exactly one canonical execution record block")
 body=markdown.split(STATUS_START,1)[1].split(STATUS_END,1)[0].strip()
 fence=chr(96)*3
 if body.startswith(fence+"json"):
  body=body[len(fence+"json"):].strip()
  if body.endswith(fence): body=body[:-3].strip()
 record=json.loads(body)
 if not isinstance(record,dict): raise ValueError("canonical task-status record must be a JSON object")
 return record

def safe_repo_file(root:Path,raw:Any):
 if not isinstance(raw,str) or not raw.strip(): return None,"path must be non-empty text"
 if "\\" in raw: return None,"use repository-relative POSIX paths"
 p=PurePosixPath(raw)
 if p.is_absolute() or any(x in {"",".",".."} for x in p.parts): return None,"absolute, dot and parent-traversal paths are forbidden"
 candidate=(root/Path(*p.parts)).resolve()
 try: candidate.relative_to(root.resolve())
 except ValueError: return None,"path escapes repository root"
 return candidate,None

def evidence_item(item:Any,root:Path,out:list[Finding],ctx:str):
 if not isinstance(item,str) or not item.strip():
  out.append(Finding("ERROR","INVALID_EVIDENCE",f"{ctx}: evidence item must be non-empty text.")); return
 if "://" in item:
  if not item.startswith("https://"): out.append(Finding("ERROR","INVALID_EVIDENCE_URL",f"{ctx}: external evidence must use HTTPS: {item!r}."))
  return
 path,problem=safe_repo_file(root,item)
 if problem: out.append(Finding("ERROR","UNSAFE_EVIDENCE_PATH",f"{ctx}: {item!r}: {problem}.")); return
 if path is None or not path.is_file(): out.append(Finding("ERROR","MISSING_EVIDENCE_FILE",f"{ctx}: evidence file not found: {item!r}."))

def valid_task_parameter_id(prefix:str,pid:Any)->bool:
 if not isinstance(pid,str) or not pid.startswith(prefix+"-T"): return False
 digits=pid[len(prefix+"-T"):]
 return len(digits) in {2,3} and digits.isascii() and digits.isdigit()



def normal_role_is_active(record:dict[str,Any],role_id:str)->bool:
 if role_id not in ROLE_IDS or role_id=="senior-engineer": return False
 reviews=record.get("agent_reviews",[])
 if not isinstance(reviews,list): return False
 agent=next((x for x in reviews if isinstance(x,dict) and x.get("role_id")==role_id),None)
 return bool(isinstance(agent,dict) and agent.get("state")=="active"
  and agent.get("normal_activation_count")==1
  and agent.get("execution_mode") in {"same_assistant_sequential_role_scoped_pass","independent_agent"})

def validate_candidate_role_activation(record:dict[str,Any],role_id:str)->list[Finding]:
 if role_id not in ROLE_IDS or role_id=="senior-engineer":
  return [Finding("ERROR","INVALID_CANDIDATE_ROLE",f"{role_id!r} is not a normal specialist role.")]
 if not normal_role_is_active(record,role_id):
  return [Finding("ERROR","ROLE_NOT_ACTIVATED",f"{role_id} must be formally active with normal_activation_count=1 and a real execution_mode before creating a new Candidate.")]
 return []

def candidate_role_can_be_replayed(record:dict[str,Any],role_id:str)->bool:
 plan=record.get("execution_plan")
 te=plan.get("team_execution",{}) if isinstance(plan,dict) else {}
 if not isinstance(te,dict) or te.get("candidate_role_id")!=role_id: return False
 if not isinstance(te.get("patch_commit_sha"),str) or not re.fullmatch(r"[0-9a-f]{40}",te["patch_commit_sha"]): return False
 if te.get("integration_status") not in {"not_ready","validation_pending","validation_failed","ready_for_integration"}: return False
 reviews=record.get("agent_reviews",[])
 agent=next((x for x in reviews if isinstance(x,dict) and x.get("role_id")==role_id),None) if isinstance(reviews,list) else None
 return bool(isinstance(agent,dict) and agent.get("state") in {"active","completed"}
  and agent.get("normal_activation_count")==1
  and agent.get("execution_mode") in {"same_assistant_sequential_role_scoped_pass","independent_agent"})

PARALLELISM_REASON_REF_RE=re.compile(r"(?P<task_id>WP-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{3}) \(Team (?P<team>\d{2}), order (?P<order>\d+), Batch (?P<batch>BATCH-\d{8}-\d{3}), immutable Base (?P<base>[0-9a-f]{40})\)")

def validate_parallelism_reason_references(tasks,active_records,team_for_task)->list[Finding]:
 findings=[]
 if not active_records: return findings
 try: plan_by_id,_=derive_execution_waves({"tasks":tasks})
 except (ValueError,TypeError): return [Finding("ERROR","PARALLELISM_REASON_GRAPH_INVALID","Cannot derive Task order for parallelism evidence.")]
 active_by_id={tid:(node,record) for tid,node,record in active_records}
 for tid,node,record in active_records:
  plan=record.get("execution_plan")
  if not isinstance(plan,dict) or plan.get("parallelism_authorized") is not True or plan.get("scheduling_mode")!="controlled_parallel": continue
  reason=plan.get("parallelism_reason","")
  refs=[m.groupdict() for m in PARALLELISM_REASON_REF_RE.finditer(reason if isinstance(reason,str) else "")]
  ids=[x["task_id"] for x in refs]
  if not refs:
   findings.append(Finding("ERROR","PARALLELISM_REASON_REFERENCES_MISSING",f"{tid}: controlled-parallel rationale must enumerate Task/Team/order/Batch/Base tuples.")); continue
  if len(ids)!=len(set(ids)): findings.append(Finding("ERROR","PARALLELISM_REASON_DUPLICATE_TASK",f"{tid}: rationale repeats a Task reference."))
  if set(ids)!=set(active_by_id):
   findings.append(Finding("ERROR","PARALLELISM_REASON_ACTIVE_SET_MISMATCH",f"{tid}: rationale Task IDs {sorted(set(ids))} must exactly equal active Task IDs {sorted(active_by_id)}."))
  for ref in refs:
   other=active_by_id.get(ref["task_id"])
   if other is None:
    findings.append(Finding("ERROR","PARALLELISM_REASON_UNKNOWN_TASK",f"{tid}: rationale references non-active or unknown Task {ref['task_id']}.")); continue
   _,other_record=other
   te=other_record.get("execution_plan",{}).get("team_execution",{})
   team_id=te.get("team_id") if isinstance(te,dict) else None
   match=re.fullmatch(r"team-(\d{2})-.+",team_id or "")
   expected_team=match.group(1) if match else None
   expected_order=(plan_by_id.get(ref["task_id"]) or {}).get("topological_order")
   if ref["team"]!=expected_team: findings.append(Finding("ERROR","PARALLELISM_REASON_TEAM_MISMATCH",f"{tid}: {ref['task_id']} is owned by {team_id}, not Team {ref['team']}."))
   if int(ref["order"])!=expected_order: findings.append(Finding("ERROR","PARALLELISM_REASON_ORDER_MISMATCH",f"{tid}: {ref['task_id']} order is {expected_order}, not {ref['order']}."))
   if ref["batch"]!=te.get("execution_batch_id"): findings.append(Finding("ERROR","PARALLELISM_REASON_BATCH_MISMATCH",f"{tid}: {ref['task_id']} Batch reference is incorrect."))
   if ref["base"]!=te.get("base_main_sha"): findings.append(Finding("ERROR","PARALLELISM_REASON_BASE_MISMATCH",f"{tid}: {ref['task_id']} immutable Base reference is incorrect."))
 return findings

def fixed_parameter_definitions_from_prompt(root:Path,role:str)->list[tuple[str,str]]:
 """Read one role's canonical fixed checks from the Senior Engineer master prompt."""
 p=root/"Production"/"Development"/"agents"/"senior-engineer.md"
 try: content=p.read_text(encoding="utf-8")
 except (OSError,UnicodeError): return []
 heading=re.search(rf"(?m)^###\s+{re.escape(role)}\s*$",content)
 if heading is None: return []
 remainder=content[heading.end():]
 next_heading=re.search(r"(?m)^#{2,3}\s+",remainder)
 section=remainder[:next_heading.start()] if next_heading else remainder
 return re.findall(r"(?m)^\s*-\s+([A-Z]{2,3}-\d{2})\s+—\s+(.+?)\s*$",section)

def fixed_ids_from_prompt(root:Path,role:str)->list[str]:
 return [parameter_id for parameter_id,_ in fixed_parameter_definitions_from_prompt(root,role)]

def validate_parameter_registry(root:Path)->list[Finding]:
 """Require the central prompt to define the complete, unique fixed register for all roles."""
 findings=[]
 all_ids={}
 for role,required_ids in FIXED_PARAMETER_IDS.items():
  definitions=fixed_parameter_definitions_from_prompt(root,role)
  actual_ids=[parameter_id for parameter_id,_ in definitions]
  if actual_ids!=required_ids:
   findings.append(Finding("ERROR","CANONICAL_PARAMETER_REGISTRY_MISMATCH",f"{role}: Senior Engineer registry IDs must be {required_ids}; found {actual_ids}."))
  for parameter_id,check in definitions:
   if not check.strip():
    findings.append(Finding("ERROR","EMPTY_CANONICAL_PARAMETER_CHECK",f"{role}: {parameter_id} has an empty fixed check."))
   if parameter_id in all_ids:
    findings.append(Finding("ERROR","DUPLICATE_CANONICAL_PARAMETER_ID",f"{parameter_id} is defined for both {all_ids[parameter_id]} and {role}."))
   all_ids[parameter_id]=role
 return findings

def derive_execution_waves(graph:dict[str,Any])->tuple[dict[str,dict[str,Any]],list[list[str]]]:
 """Derive stable topological positions and conservative DAG readiness waves."""
 tasks=graph.get("tasks",[]) if isinstance(graph,dict) else []
 order=[node["id"] for node in tasks if isinstance(node,dict) and isinstance(node.get("id"),str)]
 dependencies={node["id"]:set(node.get("depends_on",[])) for node in tasks if isinstance(node,dict) and isinstance(node.get("id"),str)}
 remaining=set(order); placed=set(); waves=[]; by_task={}; position=0
 while remaining:
  ready=[tid for tid in order if tid in remaining and dependencies.get(tid,set()).issubset(placed)]
  if not ready: raise ValueError("Cannot derive execution waves from a cyclic or unresolved graph.")
  wave_index=len(waves)+1; wave_id=f"WAVE-{wave_index:03d}"; wave=[]
  for tid in ready:
   position+=1
   by_task[tid]={"topological_order":position,"wave_id":wave_id,"wave_index":wave_index}
   wave.append(tid)
  waves.append(wave); placed.update(ready); remaining.difference_update(ready)
 return by_task,waves

def validate_schema_11_record(task,by_id,record,plan_by_id,root,out,ctx):
 source=record.get("source_baseline")
 fields=("source_path","source_version","main_commit_sha","source_blob_sha","graph_blob_sha","catalog_blob_sha","captured_at")
 if not isinstance(source,dict):
  out.append(Finding("ERROR","MISSING_SOURCE_BASELINE",f"{ctx}: schema 1.1 requires source_baseline.")); source={}
 for field in fields:
  if not isinstance(source.get(field),str) or not source[field].strip():
   out.append(Finding("ERROR","INCOMPLETE_SOURCE_BASELINE",f"{ctx}: source_baseline.{field} is required."))
 for field in ("main_commit_sha","source_blob_sha","graph_blob_sha","catalog_blob_sha"):
  value=source.get(field)
  if isinstance(value,str) and not re.fullmatch(r"[0-9a-f]{40}",value):
   out.append(Finding("ERROR","INVALID_BASELINE_SHA",f"{ctx}: source_baseline.{field} must be a full 40-character Git SHA."))
 plan=record.get("execution_plan")
 if not isinstance(plan,dict):
  out.append(Finding("ERROR","MISSING_EXECUTION_PLAN",f"{ctx}: schema 1.1 requires execution_plan.")); plan={}
 expected=plan_by_id.get(task["id"])
 for field in ("topological_order","wave_id","wave_index"):
  if expected is None or plan.get(field)!=(expected or {}).get(field):
   out.append(Finding("ERROR","EXECUTION_WAVE_MISMATCH",f"{ctx}: execution_plan.{field} differs from the graph-derived schedule."))
 if plan.get("scheduling_mode") not in SCHEDULING_MODES:
  out.append(Finding("ERROR","INVALID_SCHEDULING_MODE",f"{ctx}: unsupported scheduling_mode."))
 if not isinstance(plan.get("parallelism_authorized"),bool):
  out.append(Finding("ERROR","INVALID_PARALLELISM_AUTHORIZATION",f"{ctx}: parallelism_authorized must be boolean."))
 if not isinstance(plan.get("parallelism_reason"),str) or not plan["parallelism_reason"].strip():
  out.append(Finding("ERROR","MISSING_PARALLELISM_REASON",f"{ctx}: execution_plan needs a reason."))
 parallel_evidence=plan.get("parallelism_evidence",[])
 if not isinstance(parallel_evidence,list):
  out.append(Finding("ERROR","INVALID_PARALLELISM_EVIDENCE",f"{ctx}: parallelism_evidence must be an array.")); parallel_evidence=[]
 if plan.get("parallelism_authorized") is True:
  if plan.get("scheduling_mode")!="controlled_parallel" or not parallel_evidence:
   out.append(Finding("ERROR","UNSUPPORTED_PARALLEL_EXECUTION",f"{ctx}: parallel mode needs explicit controlled_parallel mode and collision/resource evidence."))
 elif plan.get("scheduling_mode")!="sequential_default":
  out.append(Finding("ERROR","INCONSISTENT_SCHEDULING_MODE",f"{ctx}: non-authorized execution must use sequential_default."))
 for item in parallel_evidence: evidence_item(item,root,out,f"{ctx} parallelism")

 changes=record.get("requirement_change_register")
 if not isinstance(changes,list):
  out.append(Finding("ERROR","INVALID_REQUIREMENT_CHANGE_REGISTER",f"{ctx}: requirement_change_register must be an array.")); changes=[]
 change_by_id={}
 for change in changes:
  if not isinstance(change,dict):
   out.append(Finding("ERROR","INVALID_REQUIREMENT_CHANGE",f"{ctx}: change entries must be objects.")); continue
  cid=change.get("change_id")
  if not isinstance(cid,str) or not re.fullmatch(r"CHG-\d{8}-\d{3}",cid) or cid in change_by_id:
   out.append(Finding("ERROR","INVALID_CHANGE_ID",f"{ctx}: invalid/duplicate change ID {cid!r}.")); continue
  change_by_id[cid]=change
  for field in ("recorded_at","source_version_before","source_version_after","change_summary","reason","recorded_by"):
   if not isinstance(change.get(field),str) or not change[field].strip():
    out.append(Finding("ERROR","INCOMPLETE_REQUIREMENT_CHANGE",f"{ctx}: {cid} missing {field}."))
  reqs=change.get("changed_requirement_ids")
  if not isinstance(reqs,list) or not reqs or any(not isinstance(x,str) or not x.strip() for x in reqs):
   out.append(Finding("ERROR","INVALID_CHANGED_REQUIREMENT_IDS",f"{ctx}: {cid} needs exact changed requirement/section IDs."))
  affected=change.get("affected_task_ids")
  if not isinstance(affected,list) or len(affected)!=len(set(affected)):
   out.append(Finding("ERROR","INVALID_CHANGE_AFFECTED_TASKS",f"{ctx}: {cid} affected_task_ids must be a unique array."))
  else:
   for affected_id in affected:
    if affected_id not in by_id: out.append(Finding("ERROR","UNKNOWN_AFFECTED_TASK",f"{ctx}: {cid} references unknown task {affected_id!r}."))
  if change.get("status") not in CHANGE_REGISTER_STATES:
   out.append(Finding("ERROR","INVALID_CHANGE_REGISTER_STATE",f"{ctx}: {cid} has invalid status."))
  change_evidence=change.get("evidence",[])
  if not isinstance(change_evidence,list):
   out.append(Finding("ERROR","INVALID_CHANGE_EVIDENCE",f"{ctx}: {cid} evidence must be an array.")); change_evidence=[]
  if change.get("status") in {"impact_mapped","reconciliation_in_progress","accepted","rejected"} and not change_evidence:
   out.append(Finding("ERROR","CHANGE_WITHOUT_EVIDENCE",f"{ctx}: {cid} requires evidence once impact is mapped."))
  for item in change_evidence: evidence_item(item,root,out,f"{ctx} change {cid}")

 reconciliations=record.get("affected_task_reconciliation")
 if not isinstance(reconciliations,list):
  out.append(Finding("ERROR","INVALID_AFFECTED_TASK_RECONCILIATION",f"{ctx}: affected_task_reconciliation must be an array.")); reconciliations=[]
 seen=set(); mapped=defaultdict(set)
 for entry in reconciliations:
  if not isinstance(entry,dict):
   out.append(Finding("ERROR","INVALID_RECONCILIATION_ENTRY",f"{ctx}: reconciliation entries must be objects.")); continue
  cid=entry.get("change_id"); affected_id=entry.get("task_id"); key=(cid,affected_id)
  if cid not in change_by_id: out.append(Finding("ERROR","UNKNOWN_RECONCILIATION_CHANGE",f"{ctx}: unknown change ID {cid!r}."))
  if affected_id not in by_id: out.append(Finding("ERROR","UNKNOWN_RECONCILIATION_TASK",f"{ctx}: unknown affected task {affected_id!r}."))
  if key in seen: out.append(Finding("ERROR","DUPLICATE_RECONCILIATION_ENTRY",f"{ctx}: duplicate reconciliation {key!r}."))
  seen.add(key); mapped[cid].add(affected_id)
  if entry.get("baseline_status") not in GRAPH_STATUSES or entry.get("current_status") not in GRAPH_STATUSES:
   out.append(Finding("ERROR","INVALID_RECONCILIATION_STATUS",f"{ctx}: {affected_id} has invalid baseline/current status."))
  if entry.get("impact_classification") not in IMPACT_CLASSIFICATIONS:
   out.append(Finding("ERROR","INVALID_IMPACT_CLASSIFICATION",f"{ctx}: {affected_id} has invalid impact classification."))
  if entry.get("decision") not in RECONCILIATION_DECISIONS:
   out.append(Finding("ERROR","INVALID_RECONCILIATION_DECISION",f"{ctx}: {affected_id} has invalid decision."))
  review=entry.get("review_status")
  if review not in RECONCILIATION_REVIEW_STATES:
   out.append(Finding("ERROR","INVALID_RECONCILIATION_REVIEW_STATE",f"{ctx}: {affected_id} has invalid review_status."))
  if entry.get("revalidation_status") not in REVALIDATION_STATES:
   out.append(Finding("ERROR","INVALID_RECONCILIATION_REVALIDATION_STATE",f"{ctx}: {affected_id} has invalid revalidation_status."))
  changed=entry.get("status_changed"); transition=entry.get("status_transition")
  if not isinstance(changed,bool):
   out.append(Finding("ERROR","INVALID_RECONCILIATION_STATUS_CHANGE",f"{ctx}: {affected_id} status_changed must be boolean."))
  elif not changed:
   if entry.get("current_status")!=entry.get("baseline_status") or transition is not None:
    out.append(Finding("ERROR","UNJUSTIFIED_RECONCILIATION_STATUS_CHANGE",f"{ctx}: {affected_id} changed status without a recorded transition."))
  else:
   if not isinstance(transition,dict) or any(not isinstance(transition.get(k),str) or not transition[k].strip() for k in ("from","to","reason","reviewed_by","changed_at")) or not isinstance(transition.get("evidence"),list) or not transition.get("evidence"):
    out.append(Finding("ERROR","INCOMPLETE_RECONCILIATION_TRANSITION",f"{ctx}: {affected_id} transition needs from/to/reason/evidence/reviewer/time."))
   else:
    if transition.get("from")!=entry.get("baseline_status") or transition.get("to")!=entry.get("current_status"):
     out.append(Finding("ERROR","RECONCILIATION_TRANSITION_MISMATCH",f"{ctx}: {affected_id} transition does not match baseline/current status."))
    if review!="reviewed": out.append(Finding("ERROR","UNREVIEWED_STATUS_TRANSITION",f"{ctx}: {affected_id} cannot change status before impact review."))
    for item in transition.get("evidence",[]): evidence_item(item,root,out,f"{ctx} transition {affected_id}")
  if not isinstance(entry.get("task_status_path_exists"),bool):
   out.append(Finding("ERROR","INVALID_RECONCILIATION_STATUS_PATH_FLAG",f"{ctx}: {affected_id} task_status_path_exists must be boolean."))
  update_ids=entry.get("update_task_ids",[])
  if not isinstance(update_ids,list) or any(not isinstance(x,str) or x not in by_id for x in update_ids):
   out.append(Finding("ERROR","INVALID_RECONCILIATION_UPDATE_IDS",f"{ctx}: {affected_id} has invalid update_task_ids."))
  entry_evidence=entry.get("evidence",[])
  if not isinstance(entry_evidence,list):
   out.append(Finding("ERROR","INVALID_RECONCILIATION_EVIDENCE",f"{ctx}: {affected_id} evidence must be an array.")); entry_evidence=[]
  if review=="reviewed" and not entry_evidence:
   out.append(Finding("ERROR","REVIEWED_RECONCILIATION_WITHOUT_EVIDENCE",f"{ctx}: {affected_id} reviewed without evidence."))
  for item in entry_evidence: evidence_item(item,root,out,f"{ctx} reconciliation {affected_id}")
  for field in ("reviewed_by","reviewed_at"):
   if not isinstance(entry.get(field),str) or not entry[field].strip():
    out.append(Finding("ERROR","INCOMPLETE_RECONCILIATION_REVIEW",f"{ctx}: {affected_id} missing {field}."))
 for cid,change in change_by_id.items():
  affected=set(change.get("affected_task_ids",[])) if isinstance(change.get("affected_task_ids"),list) else set()
  if affected!=mapped.get(cid,set()):
   out.append(Finding("ERROR","RECONCILIATION_SET_MISMATCH",f"{ctx}: {cid} missing={sorted(affected-mapped.get(cid,set()))}; extra={sorted(mapped.get(cid,set())-affected)}."))


def _is_iso_timestamp(value):
 return isinstance(value,str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})",value) is not None


def _string_array(value):
 return isinstance(value,list) and all(isinstance(x,str) and x.strip() for x in value) and len(value)==len(set(value))


def validate_schema_12_record(task,by_id,record,markdown,root,out):
 """Validate detailed project-equivalent task fields stored in the task-status record."""
 tid=task["id"]; ctx=f"{tid} schema 1.2"
 definition=record.get("task_definition")
 if not isinstance(definition,dict):
  out.append(Finding("ERROR","MISSING_TASK_DEFINITION",f"{ctx}: task_definition is required.")); definition={}
 for field in ("title","section","description","implementation_focus","start_condition","acceptance_summary","status_label_fa"):
  if not isinstance(definition.get(field),str) or not definition[field].strip():
   out.append(Finding("ERROR","INCOMPLETE_TASK_DEFINITION",f"{ctx}: task_definition.{field} is required."))
 if definition.get("source_task_id") is not None and not isinstance(definition.get("source_task_id"),str):
  out.append(Finding("ERROR","INVALID_SOURCE_TASK_ID",f"{ctx}: source_task_id must be text or null."))
 operation=definition.get("source_change_operation")
 if operation is not None and operation not in SOURCE_CHANGE_OPERATIONS:
  out.append(Finding("ERROR","INVALID_SOURCE_CHANGE_OPERATION",f"{ctx}: invalid source_change_operation {operation!r}."))
 if not _string_array(definition.get("affected_task_ids")):
  out.append(Finding("ERROR","INVALID_TASK_AFFECTED_IDS",f"{ctx}: affected_task_ids must be a unique string array."))
 if not isinstance(definition.get("notes"),list) or any(not isinstance(x,str) for x in definition.get("notes",[])):
  out.append(Finding("ERROR","INVALID_TASK_NOTES",f"{ctx}: notes must be an array of strings."))

 # Full input contract: source, provider, required artifact, availability and evidence.
 inputs=definition.get("inputs")
 if not isinstance(inputs,list) or not inputs:
  out.append(Finding("ERROR","MISSING_TASK_INPUTS",f"{ctx}: inputs must enumerate all required task inputs.")); inputs=[]
 seen_inputs=set()
 for item in inputs:
  if not isinstance(item,dict):
   out.append(Finding("ERROR","INVALID_TASK_INPUT",f"{ctx}: input entries must be objects.")); continue
  iid=item.get("input_id")
  if not isinstance(iid,str) or re.fullmatch(r"IN-\d{3}",iid) is None or iid in seen_inputs:
   out.append(Finding("ERROR","INVALID_INPUT_ID",f"{ctx}: invalid/duplicate input ID {iid!r}."))
  seen_inputs.add(iid)
  for field in ("description","required_artifact","notes"):
   if not isinstance(item.get(field),str) or not item[field].strip():
    out.append(Finding("ERROR","INCOMPLETE_TASK_INPUT",f"{ctx}: {iid!r} missing {field}."))
  if not _string_array(item.get("source_refs")):
   out.append(Finding("ERROR","INVALID_INPUT_SOURCE_REFS",f"{ctx}: {iid!r} source_refs must be a unique string array."))
  providers=item.get("provider_task_ids")
  if not isinstance(providers,list) or any(not isinstance(x,str) or x not in by_id or x==tid for x in providers) or len(providers)!=len(set(providers)):
   out.append(Finding("ERROR","INVALID_INPUT_PROVIDERS",f"{ctx}: {iid!r} provider_task_ids are invalid."))
  if item.get("availability") not in INPUT_AVAILABILITY:
   out.append(Finding("ERROR","INVALID_INPUT_AVAILABILITY",f"{ctx}: {iid!r} availability is invalid."))
  ev=item.get("evidence")
  if not isinstance(ev,list):
   out.append(Finding("ERROR","INVALID_INPUT_EVIDENCE",f"{ctx}: {iid!r} evidence must be an array.")); ev=[]
  for value in ev: evidence_item(value,root,out,f"{ctx} input {iid}")
  if item.get("availability")=="available" and not item.get("source_refs") and not ev:
   out.append(Finding("ERROR","AVAILABLE_INPUT_WITHOUT_SOURCE",f"{ctx}: {iid!r} is available without a source or evidence."))
  if item.get("availability")=="not_applicable" and not str(item.get("not_applicable_reason") or "").strip():
   out.append(Finding("ERROR","INPUT_NA_WITHOUT_REASON",f"{ctx}: {iid!r} requires a reason."))

 # Output contract keeps expected paths separate from actual files and links every deliverable to acceptance.
 criteria=record.get("acceptance_criteria")
 criterion_ids={x.get("id") for x in criteria if isinstance(x,dict)} if isinstance(criteria,list) else set()
 outputs=definition.get("outputs")
 if not isinstance(outputs,list) or not outputs:
  out.append(Finding("ERROR","MISSING_TASK_OUTPUTS",f"{ctx}: outputs must enumerate all task deliverables.")); outputs=[]
 seen_outputs=set(); expected_paths=[]; actual_paths=[]
 for item in outputs:
  if not isinstance(item,dict):
   out.append(Finding("ERROR","INVALID_TASK_OUTPUT",f"{ctx}: output entries must be objects.")); continue
  oid=item.get("output_id")
  if not isinstance(oid,str) or re.fullmatch(r"OUT-\d{3}",oid) is None or oid in seen_outputs:
   out.append(Finding("ERROR","INVALID_OUTPUT_ID",f"{ctx}: invalid/duplicate output ID {oid!r}."))
  seen_outputs.add(oid)
  for field in ("description","expected_path"):
   if not isinstance(item.get(field),str) or not item[field].strip():
    out.append(Finding("ERROR","INCOMPLETE_TASK_OUTPUT",f"{ctx}: {oid!r} missing {field}."))
  if item.get("output_type") not in OUTPUT_TYPES:
   out.append(Finding("ERROR","INVALID_OUTPUT_TYPE",f"{ctx}: {oid!r} has invalid output_type."))
  expected=item.get("expected_path")
  if isinstance(expected,str):
   _,problem=safe_repo_file(root,expected)
   if problem: out.append(Finding("ERROR","UNSAFE_EXPECTED_OUTPUT_PATH",f"{ctx}: {oid!r}: {problem}."))
   expected_paths.append(expected)
  links=item.get("acceptance_criteria_ids")
  if not _string_array(links) or not links:
   out.append(Finding("ERROR","INVALID_OUTPUT_ACCEPTANCE_LINKS",f"{ctx}: {oid!r} must link acceptance IDs."))
  else:
   for acc_id in links:
    if acc_id not in criterion_ids:
     out.append(Finding("ERROR","UNKNOWN_OUTPUT_ACCEPTANCE_LINK",f"{ctx}: {oid!r} links unknown acceptance ID {acc_id!r}."))
  state=item.get("status")
  if state not in OUTPUT_STATES:
   out.append(Finding("ERROR","INVALID_OUTPUT_STATUS",f"{ctx}: {oid!r} has invalid status."))
  actual=item.get("actual_paths")
  ev=item.get("evidence")
  if not isinstance(actual,list) or any(not isinstance(x,str) or not x.strip() for x in actual):
   out.append(Finding("ERROR","INVALID_OUTPUT_ACTUAL_PATHS",f"{ctx}: {oid!r} actual_paths must be a string array.")); actual=[]
  if not isinstance(ev,list):
   out.append(Finding("ERROR","INVALID_OUTPUT_EVIDENCE",f"{ctx}: {oid!r} evidence must be an array.")); ev=[]
  for raw in actual:
   path,problem=safe_repo_file(root,raw)
   if problem: out.append(Finding("ERROR","UNSAFE_OUTPUT_ACTUAL_PATH",f"{ctx}: {oid!r}: {problem}."))
   elif path is None or not path.is_file():
    out.append(Finding("ERROR","MISSING_OUTPUT_ACTUAL_FILE",f"{ctx}: {oid!r} actual file {raw!r} is missing."))
   actual_paths.append(raw)
  for value in ev: evidence_item(value,root,out,f"{ctx} output {oid}")
  if state in {"created","verified"} and not actual:
   out.append(Finding("ERROR","OUTPUT_STATE_WITHOUT_ACTUAL_FILE",f"{ctx}: {oid!r} is {state} without actual_paths."))
  if state=="verified" and not ev:
   out.append(Finding("ERROR","VERIFIED_OUTPUT_WITHOUT_EVIDENCE",f"{ctx}: {oid!r} is verified without evidence."))
  if state=="not_applicable" and not str(item.get("not_applicable_reason") or "").strip():
   out.append(Finding("ERROR","OUTPUT_NA_WITHOUT_REASON",f"{ctx}: {oid!r} requires a reason."))
 if not _string_array(record.get("expected_output_paths")) or set(record.get("expected_output_paths",[]))!=set(expected_paths):
  out.append(Finding("ERROR","EXPECTED_OUTPUT_PATH_SET_MISMATCH",f"{ctx}: expected_output_paths must match task_definition.outputs."))
 if isinstance(record.get("actual_output_paths"),list) and set(record["actual_output_paths"])!=set(actual_paths):
  out.append(Finding("ERROR","ACTUAL_OUTPUT_PATH_SET_MISMATCH",f"{ctx}: actual_output_paths must match output actual_paths."))
 if len(actual_paths)!=len(set(actual_paths)):
  out.append(Finding("ERROR","DUPLICATE_TASK_OUTPUT_PATH",f"{ctx}: duplicate actual output path."))

 if isinstance(criteria,list):
  for item in criteria:
   if not isinstance(item,dict): continue
   for field in ("description","expected_result","verification_method"):
    if not isinstance(item.get(field),str) or not item[field].strip():
     out.append(Finding("ERROR","INCOMPLETE_ACCEPTANCE_CONTRACT",f"{ctx}: acceptance {item.get('id')!r} missing {field}."))

 # The canonical machine register must contain all 81 exact checks and agree with Markdown tables.
 expected_fixed={}
 for role in ROLE_IDS:
  for pid,check in fixed_parameter_definitions_from_prompt(root,role):
   expected_fixed[(role,pid)]=check
 expected_count=sum(len(v) for v in FIXED_PARAMETER_IDS.values())
 if len(expected_fixed)!=expected_count:
  out.append(Finding("ERROR","INCOMPLETE_CANONICAL_PARAMETER_REGISTRY",f"{ctx}: resolved {len(expected_fixed)} of {expected_count} canonical fixed checks."))
 reviews=record.get("parameter_reviews")
 if not isinstance(reviews,list):
  out.append(Finding("ERROR","INVALID_PARAMETER_REVIEWS",f"{ctx}: parameter_reviews must be an array.")); reviews=[]
 seen_keys=set(); found_fixed=set(); task_ids_by_role=defaultdict(set)
 agents={a.get("role_id"):a for a in record.get("agent_reviews",[]) if isinstance(a,dict)}
 for item in reviews:
  if not isinstance(item,dict):
   out.append(Finding("ERROR","INVALID_PARAMETER_REVIEW",f"{ctx}: parameter entries must be objects.")); continue
  role=item.get("role_id"); pid=item.get("parameter_id"); key=(role,pid)
  if role not in ROLE_IDS or key in seen_keys:
   out.append(Finding("ERROR","DUPLICATE_PARAMETER_REVIEW",f"{ctx}: invalid/duplicate parameter key {key!r}.")); continue
  seen_keys.add(key)
  group=item.get("group")
  if group=="fixed":
   canonical=expected_fixed.get(key)
   if canonical is None:
    out.append(Finding("ERROR","UNKNOWN_FIXED_PARAMETER",f"{ctx}: {key!r} is not canonical."))
   else:
    found_fixed.add(key)
    if item.get("check")!=canonical:
     out.append(Finding("ERROR","FIXED_PARAMETER_TEXT_MISMATCH",f"{ctx}: {pid} differs from the canonical prompt text."))
    rows=[line for line in markdown.splitlines() if f"| {pid} |" in line]
    if len(rows)!=1 or canonical not in rows[0]:
     out.append(Finding("ERROR","FIXED_PARAMETER_MARKDOWN_MISMATCH",f"{ctx}: {pid} must appear once with exact text in its role table."))
  elif group=="task_specific":
   prefix=FIXED_PARAMETER_IDS[role][0].split("-")[0]
   if not valid_task_parameter_id(prefix,pid):
    out.append(Finding("ERROR","INVALID_TASK_SPECIFIC_PARAMETER",f"{ctx}: invalid task parameter ID {pid!r}."))
   task_ids_by_role[role].add(pid)
   rows=[line for line in markdown.splitlines() if f"| {pid} |" in line]
   if len(rows)!=1 or not isinstance(item.get("check"),str) or item["check"] not in rows[0]:
    out.append(Finding("ERROR","TASK_PARAMETER_MARKDOWN_MISMATCH",f"{ctx}: {pid} must appear once with exact task check text."))
  else:
   out.append(Finding("ERROR","INVALID_PARAMETER_GROUP",f"{ctx}: invalid group for {pid!r}."))
  for field in ("check","expected_result","evidence_required"):
   if not isinstance(item.get(field),str) or not item[field].strip():
    out.append(Finding("ERROR","INCOMPLETE_PARAMETER_REVIEW",f"{ctx}: {pid!r} missing {field}."))
  state=item.get("status")
  if state not in PARAMETER_STATES:
   out.append(Finding("ERROR","INVALID_PARAMETER_REVIEW_STATUS",f"{ctx}: {pid!r} has invalid status."))
  ev=item.get("evidence")
  if not isinstance(ev,list):
   out.append(Finding("ERROR","INVALID_PARAMETER_EVIDENCE",f"{ctx}: {pid!r} evidence must be an array.")); ev=[]
  if state=="passed" and not ev:
   out.append(Finding("ERROR","PASSED_PARAMETER_WITHOUT_EVIDENCE",f"{ctx}: {pid!r} passed without evidence."))
  if state=="not_applicable" and not str(item.get("rationale") or "").strip():
   out.append(Finding("ERROR","NA_PARAMETER_WITHOUT_REASON",f"{ctx}: {pid!r} not_applicable without rationale."))
  for value in ev: evidence_item(value,root,out,f"{ctx} parameter {pid}")
 if found_fixed!=set(expected_fixed):
  out.append(Finding("ERROR","FIXED_PARAMETER_SET_MISMATCH",f"{ctx}: missing={sorted(set(expected_fixed)-found_fixed)}; extra={sorted(found_fixed-set(expected_fixed))}."))
 for role,agent in agents.items():
  fixed_items=[x for x in reviews if isinstance(x,dict) and x.get("role_id")==role and x.get("group")=="fixed"]
  if agent.get("state")=="not_applicable":
   bad=[x.get("parameter_id") for x in fixed_items if x.get("status")!="not_applicable" or not str(x.get("rationale") or "").strip()]
   if bad: out.append(Finding("ERROR","NA_ROLE_PARAMETER_MISMATCH",f"{ctx}: {role} not_applicable role has non-NA fixed checks {bad}."))
  if agent.get("state")=="completed":
   pending=[x.get("parameter_id") for x in reviews if isinstance(x,dict) and x.get("role_id")==role and x.get("status") in {"pending","needs_consultation"}]
   if pending: out.append(Finding("ERROR","COMPLETED_ROLE_HAS_PENDING_PARAMETERS",f"{ctx}: completed role {role} has pending checks {pending}."))
  listed=agent.get("task_specific_parameter_ids",[])
  if not isinstance(listed,list) or set(listed)!=task_ids_by_role.get(role,set()):
   if listed or task_ids_by_role.get(role):
    out.append(Finding("ERROR","TASK_PARAMETER_ID_SET_MISMATCH",f"{ctx}: {role} task-specific IDs differ from parameter_reviews."))

 # Complete incoming-edge metadata is task-scoped; graph nodes remain unchanged.
 prereqs=record.get("prerequisite_reviews",[])
 for item in prereqs if isinstance(prereqs,list) else []:
  if not isinstance(item,dict): continue
  pred=item.get("task_id")
  for field in ("required_artifact","consumer_reason","reviewed_by"):
   if not isinstance(item.get(field),str) or not item[field].strip():
    out.append(Finding("ERROR","INCOMPLETE_EDGE_REVIEW_CONTRACT",f"{ctx}: edge {pred!r} missing {field}."))
  if item.get("edge_type")!="blocks":
   out.append(Finding("ERROR","INVALID_EDGE_TYPE",f"{ctx}: edge {pred!r} must have type blocks."))
  if item.get("observed_predecessor_status") not in GRAPH_STATUSES:
   out.append(Finding("ERROR","INVALID_OBSERVED_PREDECESSOR_STATUS",f"{ctx}: edge {pred!r} has invalid observed status."))
  if not _is_iso_timestamp(item.get("reviewed_at")):
   out.append(Finding("ERROR","INVALID_EDGE_REVIEW_TIMESTAMP",f"{ctx}: edge {pred!r} reviewed_at must be ISO-8601."))

 # Validate project-style attempt details and independently derive the execution summary.
 history=record.get("execution_history",[])
 if not isinstance(history,list): history=[]
 changed_files=[]; related_commits=[]; tests_passed=[]; tests_failed=[]; failed_attempts=0
 for attempt in history:
  if not isinstance(attempt,dict): continue
  aid=attempt.get("attempt_id")
  for field in ("commit_sha_reason","related_commits","device_and_host_details_redacted","model_revision_and_sha256","pre_upgrade_post_upgrade_snapshot"):
   if field not in attempt:
    out.append(Finding("ERROR","INCOMPLETE_PROJECT_ATTEMPT",f"{ctx}: attempt {aid!r} missing {field}."))
  commit_sha=attempt.get("commit_sha")
  if commit_sha is None:
   if not isinstance(attempt.get("commit_sha_reason"),str) or not attempt["commit_sha_reason"].strip():
    out.append(Finding("ERROR","NULL_COMMIT_WITHOUT_REASON",f"{ctx}: attempt {aid!r} null commit SHA needs an explanation."))
  elif not isinstance(commit_sha,str) or re.fullmatch(r"[0-9a-f]{40}",commit_sha) is None:
   out.append(Finding("ERROR","INVALID_ATTEMPT_COMMIT_SHA",f"{ctx}: attempt {aid!r} commit SHA must be full 40-character SHA."))
  related=attempt.get("related_commits")
  if not isinstance(related,list) or any(not isinstance(x,str) or re.fullmatch(r"[0-9a-f]{40}",x) is None for x in related):
   out.append(Finding("ERROR","INVALID_RELATED_COMMITS",f"{ctx}: attempt {aid!r} related_commits must be full SHAs.")); related=[]
  for sha in related:
   if sha not in related_commits: related_commits.append(sha)
  if isinstance(commit_sha,str) and re.fullmatch(r"[0-9a-f]{40}",commit_sha) and commit_sha not in related_commits:
   related_commits.append(commit_sha)
  for raw in attempt.get("changed_files",[]) if isinstance(attempt.get("changed_files"),list) else []:
   if not isinstance(raw,str) or not raw.strip() or "\\" in raw or PurePosixPath(raw).is_absolute() or ".." in PurePosixPath(raw).parts:
    out.append(Finding("ERROR","INVALID_ATTEMPT_CHANGED_PATH",f"{ctx}: attempt {aid!r} unsafe changed path {raw!r}."))
   elif raw not in changed_files: changed_files.append(raw)
  if not _is_iso_timestamp(attempt.get("started_at")) or not _is_iso_timestamp(attempt.get("ended_at")):
   out.append(Finding("ERROR","INVALID_ATTEMPT_TIMESTAMP",f"{ctx}: attempt {aid!r} timestamps must be ISO-8601."))
  for field in ("device_and_host_details_redacted","model_revision_and_sha256","pre_upgrade_post_upgrade_snapshot"):
   if not isinstance(attempt.get(field),str) or not attempt[field].strip():
    out.append(Finding("ERROR","INCOMPLETE_PROJECT_ATTEMPT",f"{ctx}: attempt {aid!r} {field} must be text; use Not applicable when irrelevant."))
  tests=attempt.get("tests")
  if not isinstance(tests,list):
   out.append(Finding("ERROR","INVALID_PROJECT_ATTEMPT_TESTS",f"{ctx}: attempt {aid!r} tests must be an array.")); tests=[]
  for test in tests:
   if not isinstance(test,dict): 
    out.append(Finding("ERROR","INVALID_PROJECT_TEST",f"{ctx}: attempt {aid!r} test must be an object.")); continue
   for field in ("name","command","environment","note"):
    if not isinstance(test.get(field),str) or not test[field].strip():
     out.append(Finding("ERROR","INCOMPLETE_PROJECT_TEST",f"{ctx}: attempt {aid!r} test missing {field}."))
   result=test.get("result")
   if result not in ATTEMPT_TEST_RESULTS:
    out.append(Finding("ERROR","INVALID_PROJECT_TEST_RESULT",f"{ctx}: test result {result!r} is invalid."))
   if result=="passed": tests_passed.append(test.get("command"))
   if result=="failed": tests_failed.append(test.get("command"))
   if result=="skipped" and not (str(test.get("skipped_reason") or "").strip() or str(test.get("note") or "").strip()):
    out.append(Finding("ERROR","SKIPPED_TEST_WITHOUT_REASON",f"{ctx}: skipped test needs a reason."))
   if test.get("run_id") is not None and not isinstance(test.get("run_id"),(str,int)):
    out.append(Finding("ERROR","INVALID_TEST_RUN_ID",f"{ctx}: run_id must be text, integer or null."))
   url=test.get("url")
   if url is not None and (not isinstance(url,str) or not url.startswith("https://")):
    out.append(Finding("ERROR","INVALID_TEST_URL",f"{ctx}: URL must be HTTPS or null."))
  if attempt.get("result")=="failed": failed_attempts+=1
 latest=history[-1] if history and isinstance(history[-1],dict) else None
 summary=record.get("execution_summary")
 if not isinstance(summary,dict):
  out.append(Finding("ERROR","INVALID_PROJECT_EXECUTION_SUMMARY",f"{ctx}: execution_summary must be an object.")); summary={}
 expected_summary={
  "attempt_count":len(history),"failed_attempt_count":failed_attempts,
  "last_attempt_id":latest.get("attempt_id") if latest else None,
  "last_attempt_result":latest.get("result") if latest else None,
  "changed_files":changed_files,"related_commits":related_commits,
  "tests_passed":list(dict.fromkeys(tests_passed)),"tests_failed":list(dict.fromkeys(tests_failed)),
  "blocked_reason":latest.get("blocked_reason") if latest else None,
  "reopened_reason":latest.get("reopened_reason") if latest else None
 }
 for field,value in expected_summary.items():
  if summary.get(field)!=value:
   out.append(Finding("ERROR","EXECUTION_SUMMARY_DERIVATION_MISMATCH",f"{ctx}: execution_summary.{field} differs from derived value."))
 if task.get("status")=="done":
  if latest is None or latest.get("result")!="succeeded":
   out.append(Finding("ERROR","DONE_WITHOUT_LATEST_SUCCESSFUL_ATTEMPT",f"{ctx}: latest attempt must be succeeded."))
  elif any(x.get("result") in {"failed","pending","not_run"} for x in latest.get("tests",[]) if isinstance(x,dict)):
   out.append(Finding("ERROR","DONE_WITH_UNRESOLVED_LATEST_CHECKS",f"{ctx}: latest attempt has failed/pending/not_run checks."))
 contract=record.get("contract_revalidation")
 if isinstance(contract,dict):
  if not isinstance(contract.get("triggering_contracts"),list):
   out.append(Finding("ERROR","INVALID_CONTRACT_REVALIDATION_TRIGGERS",f"{ctx}: triggering_contracts must be an array."))
  if task.get("status")=="done" and contract.get("state") not in {"not_required","passed"}:
   out.append(Finding("ERROR","DONE_WITH_UNRESOLVED_CONTRACT_REVALIDATION",f"{ctx}: done task requires not_required or passed contract revalidation."))


def validate_schema_13_record(task,by_id,record,markdown,root,out):
 """Validate verification gates, provider edges and a tamper-evident attempt chain."""
 tid=task["id"]; ctx=f"{tid} schema 1.3"
 definition=record.get("task_definition") if isinstance(record.get("task_definition"),dict) else {}
 gates=definition.get("required_verification_gates")
 if not isinstance(gates,list) or not gates:
  out.append(Finding("ERROR","MISSING_REQUIRED_VERIFICATION_GATES",f"{ctx}: required_verification_gates must be a non-empty array.")); gates=[]
 gate_by_id={}
 for gate in gates:
  if not isinstance(gate,dict):
   out.append(Finding("ERROR","INVALID_VERIFICATION_GATE",f"{ctx}: verification gates must be objects.")); continue
  gid=gate.get("gate_id")
  if not isinstance(gid,str) or re.fullmatch(r"GATE-\d{3}",gid) is None or gid in gate_by_id:
   out.append(Finding("ERROR","INVALID_VERIFICATION_GATE_ID",f"{ctx}: invalid/duplicate gate ID {gid!r}.")); continue
  gate_by_id[gid]=gate
  if gate.get("kind") not in VERIFICATION_GATE_KINDS:
   out.append(Finding("ERROR","INVALID_VERIFICATION_GATE_KIND",f"{ctx}: {gid} has unsupported kind."))
  if not isinstance(gate.get("description"),str) or not gate["description"].strip():
   out.append(Finding("ERROR","INCOMPLETE_VERIFICATION_GATE",f"{ctx}: {gid} needs a description."))
  if not isinstance(gate.get("ci_required"),bool):
   out.append(Finding("ERROR","INVALID_VERIFICATION_GATE_CI_POLICY",f"{ctx}: {gid}.ci_required must be boolean."))

 # Every declared input producer must be a real direct prerequisite, not a sequence-only edge.
 prereq_items=record.get("prerequisite_reviews",[])
 reviews={x.get("task_id"):x for x in prereq_items if isinstance(x,dict)} if isinstance(prereq_items,list) else {}
 for input_item in definition.get("inputs",[]) if isinstance(definition.get("inputs"),list) else []:
  if not isinstance(input_item,dict): continue
  iid=input_item.get("input_id")
  providers=input_item.get("provider_task_ids",[])
  for provider in providers if isinstance(providers,list) else []:
   if not isinstance(provider,str) or provider not in task.get("depends_on",[]):
    out.append(Finding("ERROR","INPUT_PROVIDER_NOT_DIRECT_PREREQUISITE",f"{ctx}: {iid!r} provider {provider!r} is not a direct graph prerequisite.")); continue
   review=reviews.get(provider)
   if isinstance(review,dict) and review.get("classification")=="sequencing_only":
    out.append(Finding("ERROR","INPUT_PROVIDER_IS_SEQUENCING_ONLY",f"{ctx}: {iid!r} consumes {provider!r}, but its edge is classified sequencing_only."))
   if task.get("status") in {"in_progress","done"} and (not isinstance(review,dict) or review.get("validation_status")!="validated"):
    out.append(Finding("ERROR","INPUT_PROVIDER_EDGE_NOT_VALIDATED",f"{ctx}: {iid!r} provider edge {provider!r} must be validated before execution."))
   provider_node=by_id.get(provider)
   if input_item.get("availability")=="available" and isinstance(provider_node,dict) and provider_node.get("status")!="done":
    out.append(Finding("ERROR","AVAILABLE_INPUT_PROVIDER_NOT_DONE",f"{ctx}: {iid!r} claims provider {provider!r} is available while it is {provider_node.get('status')!r}."))

 history=record.get("execution_history",[])
 if not isinstance(history,list): history=[]
 previous_hash=None; previous_end=None; latest_passes=set()
 for index,attempt in enumerate(history):
  if not isinstance(attempt,dict): continue
  aid=attempt.get("attempt_id")
  if attempt.get("previous_attempt_hash")!=previous_hash:
   out.append(Finding("ERROR","ATTEMPT_HASH_CHAIN_LINK_MISMATCH",f"{ctx}: attempt {aid!r} does not reference the preceding attempt hash."))
  supplied_hash=attempt.get("attempt_hash")
  if not isinstance(supplied_hash,str) or re.fullmatch(r"[0-9a-f]{64}",supplied_hash) is None:
   out.append(Finding("ERROR","INVALID_ATTEMPT_HASH",f"{ctx}: attempt {aid!r} needs a 64-character SHA-256 attempt_hash."))
  else:
   payload={key:value for key,value in attempt.items() if key!="attempt_hash"}
   canonical=json.dumps(payload,ensure_ascii=False,sort_keys=True,separators=(",",":"))
   expected_hash=hashlib.sha256(canonical.encode("utf-8")).hexdigest()
   if supplied_hash!=expected_hash:
    out.append(Finding("ERROR","ATTEMPT_HASH_MISMATCH",f"{ctx}: attempt {aid!r} hash does not match its canonical record."))
  started=attempt.get("started_at"); ended=attempt.get("ended_at")
  try:
   start_dt=datetime.fromisoformat(started.replace("Z","+00:00"))
   end_dt=datetime.fromisoformat(ended.replace("Z","+00:00"))
   if start_dt.tzinfo is None or end_dt.tzinfo is None or end_dt<=start_dt:
    raise ValueError("attempt end must be after start and both timestamps must include a timezone")
   if previous_end is not None and start_dt<previous_end:
    out.append(Finding("ERROR","ATTEMPT_HISTORY_NOT_CHRONOLOGICAL",f"{ctx}: attempt {aid!r} starts before the preceding attempt ended."))
   previous_end=end_dt
  except (AttributeError,TypeError,ValueError):
   out.append(Finding("ERROR","INVALID_ATTEMPT_TIME_RANGE",f"{ctx}: attempt {aid!r} needs valid timezone-aware start/end timestamps with end after start."))
  passed_for_attempt=set()
  tests=attempt.get("tests",[])
  if not isinstance(tests,list): tests=[]
  for test in tests:
   if not isinstance(test,dict): continue
   gid=test.get("gate_id")
   if not isinstance(gid,str) or gid not in gate_by_id:
    out.append(Finding("ERROR","TEST_REFERENCES_UNKNOWN_VERIFICATION_GATE",f"{ctx}: attempt {aid!r} references unknown gate {gid!r}.")); continue
   gate=gate_by_id[gid]
   if test.get("kind")!=gate.get("kind"):
    out.append(Finding("ERROR","TEST_VERIFICATION_GATE_KIND_MISMATCH",f"{ctx}: attempt {aid!r} test kind differs from gate {gid!r}."))
   if test.get("result")=="passed":
    passed_for_attempt.add(gid)
    if gate.get("ci_required") is True:
     if test.get("environment")!="CI" or test.get("run_id") is None or not isinstance(test.get("url"),str) or not test["url"].startswith("https://"):
      out.append(Finding("ERROR","CI_GATE_WITHOUT_RUN_EVIDENCE",f"{ctx}: passed CI-required gate {gid!r} needs environment=CI, run_id and an HTTPS run URL."))
  if index==len(history)-1: latest_passes=passed_for_attempt
  previous_hash=supplied_hash if isinstance(supplied_hash,str) else None
 if task.get("status")=="done":
  for gid in gate_by_id:
   if gid not in latest_passes:
    out.append(Finding("ERROR","DONE_WITHOUT_REQUIRED_VERIFICATION_GATE",f"{ctx}: latest attempt has no passing result for required gate {gid!r}."))
 return out

def validate_record(task,by_id,record,markdown,root,out,plan_by_id):
 tid=task["id"]; ctx=f"{tid} task-status"
 schema_version=record.get("schema_version")
 if schema_version not in SUPPORTED_SCHEMA_VERSIONS: out.append(Finding("ERROR","STATUS_SCHEMA_VERSION",f"{ctx}: schema_version must be one of {sorted(SUPPORTED_SCHEMA_VERSIONS)}."))
 if schema_version in {"1.1","1.2","1.3","1.4"}: validate_schema_11_record(task,by_id,record,plan_by_id,root,out,ctx)
 if record.get("task_id")!=tid: out.append(Finding("ERROR","STATUS_TASK_ID_MISMATCH",f"{ctx}: record task_id differs from graph."))
 if record.get("graph_status")!=task.get("status"): out.append(Finding("ERROR","STATUS_GRAPH_STATE_MISMATCH",f"{ctx}: record graph_status differs from graph."))

 reviews=record.get("prerequisite_reviews")
 if not isinstance(reviews,list):
  out.append(Finding("ERROR","INVALID_PREREQUISITE_REVIEWS",f"{ctx}: prerequisite_reviews must be an array.")); reviews=[]
 review_by_id={}
 for item in reviews:
  if not isinstance(item,dict):
   out.append(Finding("ERROR","INVALID_EDGE_REVIEW",f"{ctx}: edge reviews must be objects.")); continue
  pred=item.get("task_id")
  if not isinstance(pred,str) or pred in review_by_id:
   out.append(Finding("ERROR","DUPLICATE_EDGE_REVIEW",f"{ctx}: invalid/duplicate prerequisite review {pred!r}.")); continue
  review_by_id[pred]=item
  if item.get("classification") not in EDGE_CLASSES: out.append(Finding("ERROR","INVALID_EDGE_CLASSIFICATION",f"{ctx}: {pred} has invalid classification."))
  state=item.get("validation_status")
  if state not in EDGE_STATES: out.append(Finding("ERROR","INVALID_EDGE_VALIDATION_STATUS",f"{ctx}: {pred} has invalid validation status."))
  rationale=item.get("rationale"); ev=item.get("evidence",[])
  if state=="validated" and (not isinstance(rationale,str) or not rationale.strip() or not isinstance(ev,list) or not ev):
   out.append(Finding("ERROR","VALIDATED_EDGE_WITHOUT_EVIDENCE",f"{ctx}: {pred} is validated without rationale/evidence."))
  if state=="disputed" and not str(rationale or "").strip():
   out.append(Finding("ERROR","DISPUTED_EDGE_WITHOUT_REASON",f"{ctx}: disputed edge {pred} needs a reason."))
  for x in ev if isinstance(ev,list) else []: evidence_item(x,root,out,f"{ctx} edge {pred}")
 expected=set(task.get("depends_on",[])); actual=set(review_by_id)
 if expected!=actual:
  out.append(Finding("ERROR","EDGE_REVIEW_SET_MISMATCH",f"{ctx}: missing reviews={sorted(expected-actual)}; extra={sorted(actual-expected)}."))
 if task["status"] in {"in_progress","done"}:
  for pred in task.get("depends_on",[]):
   review=review_by_id.get(pred); parent=by_id.get(pred)
   if review is None or parent is None: continue
   cls=review.get("classification"); state=review.get("validation_status")
   if state=="disputed": out.append(Finding("ERROR","DISPUTED_PREREQUISITE",f"{ctx}: disputed prerequisite {pred} must be resolved."))
   if schema_version=="1.2" and state!="validated":
    out.append(Finding("ERROR","UNVALIDATED_PREREQUISITE_BEFORE_START",f"{ctx}: schema 1.2 requires edge {pred} to be validated before in_progress/done."))
   elif cls=="sequencing_only" and state=="validated": pass
   elif parent.get("status")!="done": out.append(Finding("ERROR","PREREQUISITE_NOT_DONE",f"{ctx}: prerequisite {pred} is {parent.get('status')!r}, not done."))
   if task["status"]=="done" and state!="validated": out.append(Finding("ERROR","DONE_WITH_UNREVIEWED_EDGE",f"{ctx}: prerequisite {pred} must be validated."))

 criteria=record.get("acceptance_criteria")
 if not isinstance(criteria,list):
  out.append(Finding("ERROR","INVALID_ACCEPTANCE_CRITERIA",f"{ctx}: acceptance_criteria must be an array.")); criteria=[]
 seen=set()
 for c in criteria:
  if not isinstance(c,dict): out.append(Finding("ERROR","INVALID_ACCEPTANCE_ITEM",f"{ctx}: acceptance entries must be objects.")); continue
  cid=c.get("id")
  if not isinstance(cid,str) or not cid or cid in seen: out.append(Finding("ERROR","DUPLICATE_ACCEPTANCE_ID",f"{ctx}: invalid/duplicate acceptance ID {cid!r}."))
  seen.add(cid)
  state=c.get("status")
  if state not in PARAMETER_STATES: out.append(Finding("ERROR","INVALID_ACCEPTANCE_STATUS",f"{ctx}: {cid!r} has invalid status."))
  if state=="passed":
   ev=c.get("evidence",[])
   if not isinstance(ev,list) or not ev: out.append(Finding("ERROR","PASSED_ACCEPTANCE_WITHOUT_EVIDENCE",f"{ctx}: {cid} passed without evidence."))
   else:
    for x in ev: evidence_item(x,root,out,f"{ctx} acceptance {cid}")
  if state=="not_applicable" and not str(c.get("rationale","")).strip():
   out.append(Finding("ERROR","ACCEPTANCE_NA_WITHOUT_REASON",f"{ctx}: {cid} is not_applicable without reason."))
 if task["status"]=="done":
  if not criteria: out.append(Finding("ERROR","DONE_WITHOUT_ACCEPTANCE",f"{ctx}: no acceptance criteria."))
  for c in criteria:
   if isinstance(c,dict) and c.get("status") not in {"passed","not_applicable"}:
    out.append(Finding("ERROR","DONE_WITH_UNPASSED_ACCEPTANCE",f"{ctx}: {c.get('id')} is not accepted."))

 actual_paths=record.get("actual_output_paths")
 if not isinstance(actual_paths,list):
  out.append(Finding("ERROR","INVALID_ACTUAL_OUTPUTS",f"{ctx}: actual_output_paths must be an array.")); actual_paths=[]
 seen_paths=set(); code_outputs=[]
 for raw in actual_paths:
  path,problem=safe_repo_file(root,raw)
  if problem: out.append(Finding("ERROR","UNSAFE_OUTPUT_PATH",f"{ctx}: {raw!r}: {problem}.")); continue
  if raw in seen_paths: out.append(Finding("ERROR","DUPLICATE_OUTPUT_PATH",f"{ctx}: duplicate output {raw!r}.")); continue
  seen_paths.add(raw)
  if path is None or not path.is_file(): out.append(Finding("ERROR","MISSING_OUTPUT_FILE",f"{ctx}: output file not found: {raw!r}."))
  elif path.suffix.lower() in CODE_SUFFIXES and not raw.startswith(("tests/","test/")):
   code_outputs.append(path)
   try: text=path.read_text(encoding="utf-8")
   except (OSError,UnicodeError) as exc:
    out.append(Finding("ERROR","UNREADABLE_OUTPUT_FILE",f"{ctx}: cannot inspect {raw!r}: {exc}.")); continue
   for pattern,label in PLACEHOLDER_PATTERNS:
    if pattern.search(text): out.append(Finding("ERROR","DONE_WITH_PLACEHOLDER_IMPLEMENTATION",f"{ctx}: {raw!r} contains {label}."))
 if task["status"]=="done" and not actual_paths: out.append(Finding("ERROR","DONE_WITHOUT_OUTPUT",f"{ctx}: done needs a verified actual output file."))

 evidence=record.get("evidence")
 if not isinstance(evidence,list):
  out.append(Finding("ERROR","INVALID_EVIDENCE_LIST",f"{ctx}: evidence must be an array.")); evidence=[]
 for x in evidence: evidence_item(x,root,out,ctx)
 if task["status"]=="done" and not evidence: out.append(Finding("ERROR","DONE_WITHOUT_EVIDENCE",f"{ctx}: done needs reviewable evidence."))

 history=record.get("execution_history")
 if not isinstance(history,list):
  out.append(Finding("ERROR","INVALID_EXECUTION_HISTORY",f"{ctx}: execution_history must be an array.")); history=[]
 attempt_ids=set(); successful=[]; failed_count=0; passed_tests=[]; failed_tests=[]
 for attempt in history:
  if not isinstance(attempt,dict): out.append(Finding("ERROR","INVALID_ATTEMPT",f"{ctx}: attempts must be objects.")); continue
  aid=attempt.get("attempt_id")
  if not isinstance(aid,str) or not aid or aid in attempt_ids: out.append(Finding("ERROR","DUPLICATE_ATTEMPT_ID",f"{ctx}: invalid/duplicate attempt ID {aid!r}."))
  attempt_ids.add(aid)
  result=attempt.get("result")
  if result not in ATTEMPT_RESULTS: out.append(Finding("ERROR","INVALID_ATTEMPT_RESULT",f"{ctx}: attempt {aid!r} has invalid result."))
  if result=="failed": failed_count+=1
  if result=="succeeded": successful.append(attempt)
  for field in ("started_at","ended_at","summary","changed_files","tests","follow_up","failure_details","blocked_reason","reopened_reason","contract_changes"):
   if field not in attempt: out.append(Finding("ERROR","INCOMPLETE_ATTEMPT",f"{ctx}: attempt {aid!r} missing {field}."))
  if not isinstance(attempt.get("changed_files",[]),list): out.append(Finding("ERROR","INVALID_CHANGED_FILES",f"{ctx}: attempt {aid!r} changed_files must be an array."))
  tests=attempt.get("tests",[])
  if not isinstance(tests,list):
   out.append(Finding("ERROR","INVALID_ATTEMPT_TESTS",f"{ctx}: attempt {aid!r} tests must be an array.")); tests=[]
  for test in tests:
   if not isinstance(test,dict) or not isinstance(test.get("command"),str) or test.get("result") not in {"passed","failed","not_run","skipped","pending"}:
    out.append(Finding("ERROR","INVALID_TEST_RESULT",f"{ctx}: attempt {aid!r} has malformed test/check.")); continue
   if test["result"]=="passed": passed_tests.append(test["command"])
   elif test["result"]=="failed": failed_tests.append(test["command"])
 summary=record.get("execution_summary")
 if not isinstance(summary,dict): out.append(Finding("ERROR","INVALID_EXECUTION_SUMMARY",f"{ctx}: execution_summary must be an object.")); summary={}
 if summary.get("attempt_count")!=len(history): out.append(Finding("ERROR","ATTEMPT_COUNT_MISMATCH",f"{ctx}: attempt_count disagrees with history."))
 if summary.get("failed_attempt_count")!=failed_count: out.append(Finding("ERROR","FAILED_ATTEMPT_COUNT_MISMATCH",f"{ctx}: failed_attempt_count disagrees with history."))
 if task["status"]=="done":
  if not successful: out.append(Finding("ERROR","DONE_WITHOUT_SUCCESSFUL_ATTEMPT",f"{ctx}: no succeeded attempt recorded."))
  if not passed_tests: out.append(Finding("ERROR","DONE_WITHOUT_PASSED_TESTS",f"{ctx}: no passing test/check recorded."))
 if summary.get("tests_passed",[])!=list(dict.fromkeys(passed_tests)): out.append(Finding("ERROR","PASSED_TEST_SUMMARY_MISMATCH",f"{ctx}: tests_passed summary disagrees with history."))
 if summary.get("tests_failed",[])!=list(dict.fromkeys(failed_tests)): out.append(Finding("ERROR","FAILED_TEST_SUMMARY_MISMATCH",f"{ctx}: tests_failed summary disagrees with history."))

 agents=record.get("agent_reviews")
 if not isinstance(agents,list): out.append(Finding("ERROR","INVALID_AGENT_REVIEWS",f"{ctx}: agent_reviews must be an array.")); agents=[]
 agents_by_role={}
 for agent in agents:
  if not isinstance(agent,dict): out.append(Finding("ERROR","INVALID_AGENT_REVIEW",f"{ctx}: role reviews must be objects.")); continue
  role=agent.get("role_id")
  if role not in ROLE_IDS or role in agents_by_role: out.append(Finding("ERROR","INVALID_AGENT_ROLE",f"{ctx}: unknown/duplicate role {role!r}.")); continue
  agents_by_role[role]=agent
  state=agent.get("state"); activation=agent.get("normal_activation_count"); mode=agent.get("execution_mode")
  if state not in AGENT_STATES: out.append(Finding("ERROR","INVALID_AGENT_STATE",f"{ctx}: {role} has invalid state."))
  if activation not in {0,1}: out.append(Finding("ERROR","INVALID_ACTIVATION_COUNT",f"{ctx}: {role} activation_count must be 0 or 1."))
  if mode not in EXECUTION_MODES: out.append(Finding("ERROR","INVALID_EXECUTION_MODE",f"{ctx}: {role} has invalid execution_mode."))
  if state=="completed" and (activation!=1 or mode=="not_run"): out.append(Finding("ERROR","COMPLETED_AGENT_LIFECYCLE",f"{ctx}: completed role {role} requires one activation and execution mode."))
  if state=="not_applicable" and (activation!=0 or mode!="not_run"): out.append(Finding("ERROR","NA_AGENT_LIFECYCLE",f"{ctx}: N/A role {role} requires zero activations and not_run."))
  if state=="not_applicable" and not str(agent.get("not_applicable_reason","")).strip(): out.append(Finding("ERROR","NA_AGENT_WITHOUT_REASON",f"{ctx}: {role} needs a reason."))
  if state=="completed":
   expected=(LEGACY_FIXED_PARAMETER_IDS if schema_version=="1.0" else {**FIXED_PARAMETER_IDS,role:fixed_ids_from_prompt(root,role)})[role]; actual=agent.get("fixed_parameter_ids",[])
   if actual!=expected: out.append(Finding("ERROR","FIXED_PARAMETER_REGISTER_MISMATCH",f"{ctx}: {role} fixed IDs must be {expected}."))
   missing=[pid for pid in expected if not re.search(rf"\b{re.escape(pid)}\b",markdown)]
   if schema_version=="1.1":
    missing.extend(check for pid,check in fixed_parameter_definitions_from_prompt(root,role) if check not in markdown)
   if missing: out.append(Finding("ERROR","FIXED_PARAMETERS_NOT_COPIED",f"{ctx}: {role} missing fixed checks {missing}."))
   task_ids=agent.get("task_specific_parameter_ids",[])
   if not isinstance(task_ids,list) or len(task_ids)!=len(set(task_ids)): out.append(Finding("ERROR","INVALID_TASK_PARAMETER_IDS",f"{ctx}: {role} task-specific IDs must be unique."))
   else:
    prefix=expected[0].split("-")[0]
    for pid in task_ids:
     if not valid_task_parameter_id(prefix,pid) or pid not in markdown:
      out.append(Finding("ERROR","TASK_PARAMETERS_NOT_COPIED",f"{ctx}: {role} task-specific ID {pid!r} is invalid or missing."))
   log,problem=safe_repo_file(root,agent.get("work_log_path"))
   if problem or log is None or not log.is_file(): out.append(Finding("ERROR","MISSING_AGENT_WORK_LOG",f"{ctx}: {role} work log is missing or unsafe."))
   dest=agent.get("base_document_destination"); allowed={f"Production/Development/base-documents/{name}" for name in BASE_DOCUMENT_ROLES}
   if not isinstance(dest,str) or dest.rstrip("/") not in allowed: out.append(Finding("ERROR","INVALID_BASE_DOCUMENT_DESTINATION",f"{ctx}: {role} must use one of five baseline folders."))
   else:
    for name in ("task-reports.md","overall-vision.md"):
     p,problem=safe_repo_file(root,f"{dest.rstrip('/')}/{name}")
     if problem or p is None or not p.is_file(): out.append(Finding("ERROR","MISSING_BASE_DOCUMENT",f"{ctx}: {role} destination lacks {name}."))
 if set(agents_by_role)!=set(ROLE_IDS): out.append(Finding("ERROR","AGENT_ROLE_SET_MISMATCH",f"{ctx}: missing roles {sorted(set(ROLE_IDS)-set(agents_by_role))}."))
 if sum(1 for x in agents if isinstance(x,dict) and x.get("state")=="active")>1: out.append(Finding("ERROR","MULTIPLE_ACTIVE_AGENTS",f"{ctx}: only one normal specialist may be active."))

 consultations=record.get("consultations",[])
 if not isinstance(consultations,list): out.append(Finding("ERROR","INVALID_CONSULTATIONS",f"{ctx}: consultations must be an array.")); consultations=[]
 cids=set()
 for item in consultations:
  if not isinstance(item,dict): out.append(Finding("ERROR","INVALID_CONSULTATION",f"{ctx}: entries must be objects.")); continue
  cid=item.get("id")
  if not isinstance(cid,str) or not cid.startswith(f"CONS-{tid}-") or cid in cids: out.append(Finding("ERROR","INVALID_CONSULTATION_ID",f"{ctx}: invalid/duplicate ID {cid!r}."))
  cids.add(cid)
  if item.get("state") not in CONSULTATION_STATES: out.append(Finding("ERROR","INVALID_CONSULTATION_STATE",f"{ctx}: {cid!r} has invalid state."))
  for field in ("requester","recipient","question","reason","requested_answer","response","response_evidence","requester_decision","result"):
   if field not in item: out.append(Finding("ERROR","INCOMPLETE_CONSULTATION",f"{ctx}: {cid!r} missing {field}."))
 changes=record.get("edge_change_log",[])
 if not isinstance(changes,list): out.append(Finding("ERROR","INVALID_EDGE_CHANGE_LOG",f"{ctx}: edge_change_log must be an array.")); changes=[]
 for change in changes:
  required=("changed_at","edge_from","edge_to","old_classification","new_classification","reason","evidence","reviewed_by")
  if not isinstance(change,dict) or not all(x in change for x in required): out.append(Finding("ERROR","INCOMPLETE_EDGE_CHANGE",f"{ctx}: change log entry lacks required fields."))
 contract=record.get("contract_revalidation",{})
 if not isinstance(contract,dict) or contract.get("state","not_required") not in REVALIDATION_STATES: out.append(Finding("ERROR","INVALID_CONTRACT_REVALIDATION",f"{ctx}: invalid state."))
 elif task["status"]=="done" and contract.get("state") in {"required","in_review","failed"}: out.append(Finding("ERROR","DONE_WITH_PENDING_CONTRACT_REVALIDATION",f"{ctx}: revalidation is incomplete."))
 if task["status"]=="blocked" and not str(record.get("blocked_reason","")).strip(): out.append(Finding("ERROR","BLOCKED_WITHOUT_REASON",f"{ctx}: blocked task needs a blocker."))
 if task["status"]=="deferred_final":
  d=record.get("deferral")
  if not isinstance(d,dict) or not all(str(d.get(k,"")).strip() for k in ("reason","start_condition","final_stage")):
   out.append(Finding("ERROR","DEFERRED_FINAL_WITHOUT_METADATA",f"{ctx}: deferred_final requires reason, start_condition and final_stage."))
 if code_outputs and task["status"]=="done" and not any(isinstance(x,str) and (x.startswith("tests/") or x.startswith("test/")) for x in evidence):
  out.append(Finding("ERROR","DONE_WITHOUT_TEST_SOURCE_EVIDENCE",f"{ctx}: code outputs require test source evidence under tests/ or test/."))

 if schema_version in {"1.2","1.3","1.4"}:
  validate_schema_12_record(task,by_id,record,markdown,root,out)
 if schema_version in {"1.3","1.4"}:
  validate_schema_13_record(task,by_id,record,markdown,root,out)



TASK_ID_PATTERN=re.compile(r"WP-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{3}")
TASK_ID_TOKEN_PATTERN=re.compile(r"\bWP-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{3}\b")
TASK_HEADING_PATTERN=re.compile(r"^(#{2,3})\s+(WP-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{3})\s+—\s+(.+?)\s*$")
TASK_CATALOG_PATH=Path("Production")/"Development"/"task-catalog.md"
TASK_WORKSPACE_ROOT=Path("Production")/"Development"/"Tasks"
BREAKDOWN_ROOT=Path("Production")/"Development"/"execution-work-breakdown"

def markdown_h2_section(markdown:str,title:str):
 match=re.search(rf"(?ms)^##[ \t]+{re.escape(title)}[ \t]*\n(.*?)(?=^##[ \t]+|\Z)",markdown)
 return match.group(1) if match else None

def validate_repository_planning_contract(root:Path,graph_by_id:dict[str,Any],out:list[Finding])->dict[str,str]:
 """Validate cross-file identity, decomposition, roll-up and dependency contracts."""
 catalog_path=root/TASK_CATALOG_PATH
 catalog_titles={}
 catalog_text=""
 if not catalog_path.is_file():
  out.append(Finding("ERROR","MISSING_TASK_CATALOG",f"Required task catalog is missing: {TASK_CATALOG_PATH.as_posix()}."))
 else:
  try: catalog_text=catalog_path.read_text(encoding="utf-8")
  except (OSError,UnicodeError) as exc: out.append(Finding("ERROR","TASK_CATALOG_READ",f"Cannot read task catalog: {exc}."))
  for number,line in enumerate(catalog_text.splitlines(),1):
   stripped=line.strip()
   if not re.match(r"^#{2,3}[ \t]+WP-",stripped): continue
   match=TASK_HEADING_PATTERN.fullmatch(stripped)
   if match is None:
    out.append(Finding("ERROR","MALFORMED_CATALOG_TASK_HEADING",f"task-catalog.md:{number}: expected '##/### WP-ID — title'.")); continue
   tid,title=match.group(2),match.group(3).strip()
   if tid in catalog_titles: out.append(Finding("ERROR","DUPLICATE_CATALOG_TASK_ID",f"task-catalog.md:{number}: {tid} is defined more than once."))
   else: catalog_titles[tid]=title
   if not TASK_ID_PATTERN.fullmatch(tid): out.append(Finding("ERROR","INVALID_CATALOG_TASK_ID",f"task-catalog.md:{number}: invalid ID {tid!r}."))
   if not title: out.append(Finding("ERROR","EMPTY_CATALOG_TASK_TITLE",f"task-catalog.md:{number}: {tid} has no title."))
 for tid in sorted(set(graph_by_id)-set(catalog_titles)):
  out.append(Finding("ERROR","GRAPH_TASK_MISSING_FROM_CATALOG",f"{tid} exists in the graph but has no catalog heading."))
 for tid in sorted(set(catalog_titles)-set(graph_by_id)):
  out.append(Finding("ERROR","CATALOG_TASK_MISSING_FROM_GRAPH",f"{tid} exists in the catalog but has no graph node."))

 manifest=markdown_h2_section(catalog_text,"Execution-level work breakdown files") if catalog_text else None
 declared=[]
 if manifest is None: out.append(Finding("ERROR","MISSING_BREAKDOWN_MANIFEST","Catalog lacks the execution-breakdown manifest."))
 else:
  declared=re.findall(r"\]\(([^)]+\.md)\)",manifest)
  if len(declared)!=len(set(declared)): out.append(Finding("ERROR","DUPLICATE_BREAKDOWN_MANIFEST_PATH","Manifest has duplicate paths."))
  for rel in declared:
   if not rel.startswith("execution-work-breakdown/"): out.append(Finding("ERROR","INVALID_BREAKDOWN_MANIFEST_PATH",f"Unexpected path {rel!r}."))
   _,problem=safe_repo_file(root,(Path("Production")/"Development"/rel).as_posix())
   if problem: out.append(Finding("ERROR","UNSAFE_BREAKDOWN_MANIFEST_PATH",f"{rel!r}: {problem}."))
 breakdown_dir=root/BREAKDOWN_ROOT
 if not breakdown_dir.is_dir():
  out.append(Finding("ERROR","MISSING_BREAKDOWN_DIRECTORY",f"Missing {BREAKDOWN_ROOT.as_posix()}.")); actual=[]
 else:
  actual=sorted(p.relative_to(root/Path("Production")/"Development").as_posix() for p in breakdown_dir.glob("*.md") if p.is_file())
 for rel in sorted(set(declared)-set(actual)): out.append(Finding("ERROR","MISSING_DECLARED_BREAKDOWN_FILE",f"Manifest file does not exist: {rel}."))
 for rel in sorted(set(actual)-set(declared)): out.append(Finding("ERROR","UNDECLARED_BREAKDOWN_FILE",f"Breakdown file is not listed in the catalog manifest: {rel}."))

 rollup_text=markdown_h2_section(catalog_text,"Parent-to-execution-child roll-up register") if catalog_text else None
 if rollup_text is None: out.append(Finding("ERROR","MISSING_PARENT_ROLLUP_REGISTER","Catalog lacks the parent-to-child roll-up register."))
 rollup={}
 child_to_parent={}
 if rollup_text is not None:
  for row,line in enumerate(rollup_text.splitlines(),1):
   if not line.strip().startswith("|"): continue
   cells=[x.strip() for x in line.strip().strip("|").split("|")]
   if not cells or not cells[0].startswith("WP-"): continue
   parent=cells[0]
   if len(cells)!=3 or not TASK_ID_PATTERN.fullmatch(parent):
    out.append(Finding("ERROR","MALFORMED_PARENT_ROLLUP_ROW",f"Roll-up row {row} is malformed.")); continue
   if parent in rollup: out.append(Finding("ERROR","DUPLICATE_PARENT_ROLLUP_ROW",f"{parent} appears more than once.")); continue
   children=TASK_ID_TOKEN_PATTERN.findall(cells[1])
   if not children: out.append(Finding("ERROR","EMPTY_PARENT_ROLLUP_CHILDREN",f"{parent} has no child IDs."))
   if len(children)!=len(set(children)): out.append(Finding("ERROR","DUPLICATE_ROLLUP_CHILD_TASK",f"{parent} repeats a child ID."))
   try:
    if int(cells[2])!=len(children): out.append(Finding("ERROR","PARENT_ROLLUP_COUNT_MISMATCH",f"{parent} declared child count is incorrect."))
   except ValueError: out.append(Finding("ERROR","INVALID_PARENT_ROLLUP_COUNT",f"{parent} has a non-numeric child count."))
   rollup[parent]=children
   if parent not in graph_by_id: out.append(Finding("ERROR","UNKNOWN_ROLLUP_PARENT",f"{parent} is absent from graph."))
   if parent not in catalog_titles: out.append(Finding("ERROR","UNKNOWN_ROLLUP_PARENT_CATALOG",f"{parent} is absent from catalog."))
   for child in children:
    if child in child_to_parent: out.append(Finding("ERROR","DUPLICATE_ROLLUP_CHILD_TASK",f"{child} is assigned to multiple parents."))
    else: child_to_parent[child]=parent
    if child not in graph_by_id: out.append(Finding("ERROR","UNKNOWN_ROLLUP_CHILD",f"{child} is absent from graph."))
    if child not in catalog_titles: out.append(Finding("ERROR","UNKNOWN_ROLLUP_CHILD_CATALOG",f"{child} is absent from catalog."))

 parents={}
 leaves=[]
 for rel in actual:
  path=root/Path("Production")/"Development"/rel
  try: lines=path.read_text(encoding="utf-8").splitlines()
  except (OSError,UnicodeError) as exc:
   out.append(Finding("ERROR","BREAKDOWN_FILE_READ",f"{rel}: {exc}.")); continue
  parent_context=None
  leaf=None
  for number,line in enumerate(lines,1):
   stripped=line.strip()
   if stripped.startswith("## WP-"):
    if leaf is not None: leaves.append(leaf); leaf=None
    parent_context=None
    match=TASK_HEADING_PATTERN.fullmatch(stripped)
    if match is None or len(match.group(1))!=2:
     out.append(Finding("ERROR","MALFORMED_BREAKDOWN_PARENT_HEADING",f"{rel}:{number}: malformed parent heading."))
    else:
     tid,title=match.group(2),match.group(3).strip()
     if tid in parents: out.append(Finding("ERROR","DUPLICATE_BREAKDOWN_PARENT",f"{tid} appears in multiple groups."))
     else: parents[tid]={"title":title,"file":rel,"line":number}
     parent_context=tid
     if catalog_titles.get(tid)!=title: out.append(Finding("ERROR","BREAKDOWN_TITLE_CATALOG_MISMATCH",f"{rel}:{number}: {tid} title differs from catalog."))
   elif stripped.startswith("### WP-"):
    if leaf is not None: leaves.append(leaf)
    leaf=None
    match=TASK_HEADING_PATTERN.fullmatch(stripped)
    if match is None or len(match.group(1))!=3:
     out.append(Finding("ERROR","MALFORMED_BREAKDOWN_TASK_HEADING",f"{rel}:{number}: malformed execution-task heading."))
    else:
     tid,title=match.group(2),match.group(3).strip()
     leaf={"id":tid,"title":title,"parent_group":parent_context,"file":rel,"line":number,"body":[]}
     if parent_context is None: out.append(Finding("ERROR","EXECUTION_TASK_WITHOUT_PARENT_GROUP",f"{rel}:{number}: {tid} is not nested under a parent."))
     if catalog_titles.get(tid)!=title: out.append(Finding("ERROR","BREAKDOWN_TITLE_CATALOG_MISMATCH",f"{rel}:{number}: {tid} title differs from catalog."))
   elif stripped.startswith("## "):
    if leaf is not None: leaves.append(leaf); leaf=None
    parent_context=None
   elif leaf is not None: leaf["body"].append(line)
  if leaf is not None: leaves.append(leaf)

 leaf_by_id={}
 for task in leaves:
  tid=task["id"]
  if tid in leaf_by_id: out.append(Finding("ERROR","DUPLICATE_EXECUTION_TASK",f"{tid} is defined more than once.")); continue
  leaf_by_id[tid]=task
  body="\n".join(task["body"])
  parents_found=re.findall(r"(?m)^\s*-\s+\*\*Parent work package:\*\*\s*(.*?)\s*$",body)
  if len(parents_found)!=1 or not TASK_ID_PATTERN.fullmatch(parents_found[0].strip()):
   out.append(Finding("ERROR","INVALID_EXECUTION_PARENT_FIELD",f"{task['file']}:{task['line']}: {tid} must have one valid parent field.")); parent=None
  else: parent=parents_found[0].strip()
  if parent!=task["parent_group"]: out.append(Finding("ERROR","BREAKDOWN_PARENT_GROUP_MISMATCH",f"{tid} declared parent differs from its enclosing section."))
  if parent is not None and child_to_parent.get(tid)!=parent: out.append(Finding("ERROR","ROLLUP_PARENT_MISMATCH",f"{tid} parent differs from catalog roll-up register."))
  if tid not in child_to_parent: out.append(Finding("ERROR","EXECUTION_TASK_MISSING_FROM_ROLLUP",f"{tid} is absent from roll-up register."))
  deps_found=re.findall(r"(?m)^\s*-\s+\*\*Direct prerequisites:\*\*\s*(.*?)\s*$",body)
  if len(deps_found)!=1:
   out.append(Finding("ERROR","INVALID_BREAKDOWN_DIRECT_PREREQUISITES",f"{task['file']}:{task['line']}: {tid} must have one Direct prerequisites field.")); deps=[]
  else:
   deps=TASK_ID_TOKEN_PATTERN.findall(deps_found[0].split(".",1)[0])
   if len(deps)!=len(set(deps)): out.append(Finding("ERROR","DUPLICATE_BREAKDOWN_PREREQUISITE",f"{tid} repeats a direct prerequisite."))
  node=graph_by_id.get(tid)
  if node is None: out.append(Finding("ERROR","BREAKDOWN_TASK_MISSING_FROM_GRAPH",f"{tid} is absent from graph."))
  elif set(deps)!=set(node.get("depends_on",[])): out.append(Finding("ERROR","BREAKDOWN_DEPENDENCY_MISMATCH",f"{tid}: declared prerequisites differ from graph edges."))
  if "WP-INIT-003" not in deps: out.append(Finding("ERROR","MISSING_DECOMPOSITION_BASELINE_PREREQUISITE",f"{tid} must directly depend on WP-INIT-003."))
  if parent and parent in deps: out.append(Finding("ERROR","CHILD_DEPENDS_ON_GROUP_PARENT",f"{tid} must not depend on grouping parent {parent}."))

 if set(parents)!=set(rollup): out.append(Finding("ERROR","PARENT_GROUP_ROLLUP_SET_MISMATCH","Parent groups and roll-up register differ."))
 if set(leaf_by_id)!=set(child_to_parent): out.append(Finding("ERROR","EXECUTION_TASK_ROLLUP_SET_MISMATCH","Execution tasks and roll-up child IDs differ."))
 for parent,children in rollup.items():
  node=graph_by_id.get(parent)
  if node is None: continue
  missing=set(children)-set(node.get("depends_on",[]))
  if missing: out.append(Finding("ERROR","PARENT_ROLLUP_DEPENDENCY_MISSING",f"{parent} lacks child dependencies: {sorted(missing)}."))
  unfinished=[child for child in children if child in graph_by_id and graph_by_id[child].get("status")!="done"]
  if node.get("status") in {"in_progress","done"} and unfinished:
   out.append(Finding("ERROR","PARENT_ROLLUP_BEFORE_CHILDREN_DONE",f"{parent} is {node.get('status')} while children remain unfinished: {sorted(unfinished)}."))
  for child in children:
   child_node=graph_by_id.get(child)
   if child_node is not None and parent in child_node.get("depends_on",[]): out.append(Finding("ERROR","CHILD_DEPENDS_ON_GROUP_PARENT",f"{child} depends on roll-up parent {parent}."))

 tasks_root=root/TASK_WORKSPACE_ROOT
 if not tasks_root.is_dir(): out.append(Finding("ERROR","MISSING_TASK_WORKSPACE_ROOT",f"Missing {TASK_WORKSPACE_ROOT.as_posix()}."))
 else:
  for workspace in sorted((p for p in tasks_root.iterdir() if p.is_dir()),key=lambda p:p.name):
   if workspace.name not in graph_by_id: out.append(Finding("ERROR","ORPHAN_TASK_WORKSPACE",f"Workspace {workspace.name!r} has no graph node."))
   elif not (workspace/"task-status.md").is_file(): out.append(Finding("ERROR","TASK_WORKSPACE_WITHOUT_STATUS_RECORD",f"{workspace.name} has no canonical task-status.md."))
 return catalog_titles


DEFERRED_FINAL_QUEUE_PATH=Path("Production")/"Development"/"deferred-final-queue.json"

def validate_deferred_final_queue(root:Path,graph_by_id:dict[str,Any],out:list[Finding]):
 """Keep final-stage external acceptance tasks in one explicit, ordered queue."""
 path=root/DEFERRED_FINAL_QUEUE_PATH
 if not path.is_file():
  out.append(Finding("ERROR","MISSING_DEFERRED_FINAL_QUEUE",f"Required final-stage queue is missing: {DEFERRED_FINAL_QUEUE_PATH.as_posix()}.")); return
 try: data=json.loads(path.read_text(encoding="utf-8"))
 except (OSError,UnicodeError,json.JSONDecodeError) as exc:
  out.append(Finding("ERROR","DEFERRED_FINAL_QUEUE_READ",f"Cannot read deferred-final queue: {exc}.")); return
 if not isinstance(data,dict) or set(data)!={"schema_version","policy","queue"} or data.get("schema_version")!="1.0":
  out.append(Finding("ERROR","INVALID_DEFERRED_FINAL_QUEUE_SHAPE","Queue must be schema 1.0 with exactly schema_version, policy and queue.")); return
 policy=data.get("policy")
 if not isinstance(policy,dict) or not isinstance(policy.get("purpose"),str) or not policy["purpose"].strip() or not isinstance(policy.get("rules"),list) or not policy["rules"] or any(not isinstance(x,str) or not x.strip() for x in policy["rules"]):
  out.append(Finding("ERROR","INVALID_DEFERRED_FINAL_QUEUE_POLICY","Queue policy needs a purpose and non-empty textual rules."))
 queue=data.get("queue")
 if not isinstance(queue,list):
  out.append(Finding("ERROR","INVALID_DEFERRED_FINAL_QUEUE_ITEMS","queue must be an array.")); queue=[]
 expected={tid for tid,node in graph_by_id.items() if node.get("status")=="deferred_final"}
 seen={}; queue_positions={}
 for index,item in enumerate(queue,1):
  if not isinstance(item,dict):
   out.append(Finding("ERROR","INVALID_DEFERRED_FINAL_QUEUE_ITEM",f"Queue position {index} must be an object.")); continue
  tid=item.get("task_id")
  if set(item)!={"task_id","position","reason","start_condition","final_stage"}:
   out.append(Finding("ERROR","INVALID_DEFERRED_FINAL_QUEUE_ITEM",f"Queue position {index} has an unsupported field set."))
  if not isinstance(tid,str) or tid in seen:
   out.append(Finding("ERROR","DUPLICATE_DEFERRED_FINAL_QUEUE_TASK",f"Queue position {index} has invalid/duplicate task ID {tid!r}.")); continue
  seen[tid]=item; queue_positions[tid]=index
  if tid not in graph_by_id:
   out.append(Finding("ERROR","UNKNOWN_DEFERRED_FINAL_QUEUE_TASK",f"{tid} is not in the dependency graph.")); continue
  if graph_by_id[tid].get("status")!="deferred_final":
   out.append(Finding("ERROR","NON_DEFERRED_TASK_IN_FINAL_QUEUE",f"{tid} is not deferred_final."))
  if item.get("position")!=index:
   out.append(Finding("ERROR","DEFERRED_FINAL_QUEUE_POSITION_MISMATCH",f"{tid} position must be {index}."))
  for field in ("reason","start_condition","final_stage"):
   if not isinstance(item.get(field),str) or not item[field].strip():
    out.append(Finding("ERROR","INCOMPLETE_DEFERRED_FINAL_QUEUE_ITEM",f"{tid} is missing {field}."))
  status_path=root/TASK_WORKSPACE_ROOT/tid/"task-status.md"
  if not status_path.is_file():
   out.append(Finding("ERROR","DEFERRED_QUEUE_TASK_STATUS_MISSING",f"{tid} has no task-status.md.")); continue
  try: record=extract_status_record(status_path.read_text(encoding="utf-8"))
  except (OSError,UnicodeError,ValueError,json.JSONDecodeError) as exc:
   out.append(Finding("ERROR","DEFERRED_QUEUE_TASK_STATUS_INVALID",f"{tid}: {exc}.")); continue
  d=record.get("deferral")
  if not isinstance(d,dict) or any(d.get(field)!=item.get(field) for field in ("reason","start_condition","final_stage")):
   out.append(Finding("ERROR","DEFERRED_QUEUE_METADATA_MISMATCH",f"{tid} queue metadata differs from task-status deferral record."))
 for tid in sorted(expected-set(seen)):
  out.append(Finding("ERROR","DEFERRED_FINAL_TASK_MISSING_FROM_QUEUE",f"{tid} is deferred_final but is not queued."))
 for tid in sorted(set(seen)-expected):
  if tid not in graph_by_id: continue
  out.append(Finding("ERROR","DEFERRED_FINAL_QUEUE_MEMBERSHIP_MISMATCH",f"{tid} is not a deferred_final task."))
 for tid,item in seen.items():
  node=graph_by_id.get(tid)
  if node is None: continue
  status_path=root/TASK_WORKSPACE_ROOT/tid/"task-status.md"
  try: record=extract_status_record(status_path.read_text(encoding="utf-8"))
  except (OSError,UnicodeError,ValueError,json.JSONDecodeError): continue
  reviews={x.get("task_id"):x for x in record.get("prerequisite_reviews",[]) if isinstance(x,dict)}
  for pred in node.get("depends_on",[]):
   if not isinstance(pred,str): continue
   predecessor=graph_by_id.get(pred); review=reviews.get(pred)
   if predecessor is None or not isinstance(review,dict): continue
   classification=review.get("classification"); state=review.get("validation_status")
   if state!="validated" or classification in {"unreviewed",None}:
    out.append(Finding("ERROR","DEFERRED_QUEUE_UNVALIDATED_PREREQUISITE",f"{tid} cannot enter the final queue with unvalidated prerequisite {pred}.")); continue
   if classification in {"hard_dependency","contract_or_interface_dependency"} and predecessor.get("status")!="done":
    pred_position=queue_positions.get(pred)
    if predecessor.get("status")!="deferred_final" or pred_position is None or pred_position>=queue_positions.get(tid,10**9):
     out.append(Finding("ERROR","DEFERRED_QUEUE_PREREQUISITE_ORDER",f"{tid} must follow a completed or earlier deferred prerequisite {pred}."))
 return out


def _team_paths_overlap(left:str,right:str)->bool:
 return left==right or left.startswith(right+"/") or right.startswith(left+"/")

def _team_string_list(value:Any,ctx:str,field:str,out:list[Finding])->list[str]:
 if not isinstance(value,list) or any(not isinstance(x,str) or not x.strip() for x in value):
  out.append(Finding("ERROR","INVALID_TEAM_LIST",f"{ctx}: {field} must be an array of non-empty strings.")); return []
 if len(value)!=len(set(value)): out.append(Finding("ERROR","DUPLICATE_TEAM_LIST_ITEM",f"{ctx}: {field} contains duplicates."))
 return value

def validate_coordinator_validation(task:dict[str,Any],te:dict[str,Any],out:list[Finding])->None:
 """Validate the Senior Engineer-only validation PR lifecycle for schema 1.4."""
 tid=task.get("id"); ctx=f"{tid} coordinator_validation"; cv=te.get("coordinator_validation")
 if not isinstance(cv,dict):
  out.append(Finding("ERROR","MISSING_COORDINATOR_VALIDATION",f"{ctx}: schema 1.4 requires coordinator_validation.")); return
 if cv.get("created_by_role")!="senior-engineer":
  out.append(Finding("ERROR","INVALID_COORDINATOR_ROLE",f"{ctx}: created_by_role must be 'senior-engineer'."))
 if cv.get("base_branch")!="main":
  out.append(Finding("ERROR","INVALID_COORDINATOR_BASE_BRANCH",f"{ctx}: validation PR must target main."))
 pr_state=cv.get("pull_request_state"); ci_status=cv.get("ci_status"); integration=te.get("integration_status")
 if pr_state not in {"not_created","open","merged"}:
  out.append(Finding("ERROR","INVALID_COORDINATOR_PR_STATE",f"{ctx}: invalid pull_request_state."))
 if ci_status not in {"not_run","pending","passed","failed"}:
  out.append(Finding("ERROR","INVALID_COORDINATOR_CI_STATE",f"{ctx}: invalid ci_status."))
 def valid_sha(value):
  return isinstance(value,str) and re.fullmatch(r"[0-9a-f]{40}",value) is not None
 def empty_pr_metadata():
  return all(cv.get(k) is None for k in ("branch_name","pull_request_number","pull_request_url","head_sha","base_sha","ci_run_id","ci_url","merge_commit_sha","merged_at"))
 if pr_state=="not_created":
  if integration!="not_ready" or ci_status!="not_run" or not empty_pr_metadata():
   out.append(Finding("ERROR","INCONSISTENT_UNCREATED_PR",f"{ctx}: not_created requires not_ready, not_run and empty PR metadata."))
  return
 branch=cv.get("branch_name"); number=cv.get("pull_request_number"); url=cv.get("pull_request_url")
 if not isinstance(branch,str) or re.fullmatch(rf"senior-validation/{re.escape(str(tid))}/attempt-[0-9]{{3}}",branch) is None:
  out.append(Finding("ERROR","INVALID_COORDINATOR_BRANCH",f"{ctx}: branch must use senior-validation/<TASK_ID>/attempt-NNN."))
 if not isinstance(number,int) or isinstance(number,bool) or number<1:
  out.append(Finding("ERROR","INVALID_COORDINATOR_PR_NUMBER",f"{ctx}: pull_request_number must be a positive integer."))
 if not isinstance(url,str) or re.fullmatch(r"https://github\.com/[^/\s]+/[^/\s]+/pull/[1-9][0-9]*",url) is None or (isinstance(number,int) and not url.endswith(f"/pull/{number}")):
  out.append(Finding("ERROR","INVALID_COORDINATOR_PR_URL",f"{ctx}: pull_request_url must identify this GitHub PR."))
 if not valid_sha(cv.get("head_sha")):
  out.append(Finding("ERROR","INVALID_COORDINATOR_HEAD_SHA",f"{ctx}: head_sha must be a full Git SHA."))
 if not valid_sha(cv.get("base_sha")):
  out.append(Finding("ERROR","INVALID_COORDINATOR_BASE_SHA",f"{ctx}: base_sha must be a full Git SHA."))
 run_id=cv.get("ci_run_id"); ci_url=cv.get("ci_url")
 if ci_status in {"passed","failed"}:
  if not isinstance(run_id,str) or re.fullmatch(r"[1-9][0-9]*",run_id) is None:
   out.append(Finding("ERROR","INVALID_COORDINATOR_CI_RUN_ID",f"{ctx}: passed/failed CI requires a numeric ci_run_id."))
  if not isinstance(ci_url,str) or re.fullmatch(r"https://github\.com/[^/\s]+/[^/\s]+/actions/runs/[1-9][0-9]*",ci_url) is None or (isinstance(run_id,str) and not ci_url.endswith(f"/{run_id}")):
   out.append(Finding("ERROR","INVALID_COORDINATOR_CI_URL",f"{ctx}: passed/failed CI requires the matching GitHub Actions run URL."))
 elif ci_status=="pending":
  if run_id is not None and (not isinstance(run_id,str) or re.fullmatch(r"[1-9][0-9]*",run_id) is None):
   out.append(Finding("ERROR","INVALID_COORDINATOR_CI_RUN_ID",f"{ctx}: pending ci_run_id must be null or numeric text."))
  if ci_url is not None and (not isinstance(ci_url,str) or not ci_url.startswith("https://github.com/")):
   out.append(Finding("ERROR","INVALID_COORDINATOR_CI_URL",f"{ctx}: pending ci_url must be an HTTPS GitHub Actions URL or null."))
 if pr_state=="open":
  if integration=="validation_pending" and ci_status not in {"not_run","pending"}:
   out.append(Finding("ERROR","COORDINATOR_PENDING_STATE_MISMATCH",f"{ctx}: validation_pending requires CI not_run or pending."))
  elif integration=="validation_failed" and ci_status!="failed":
   out.append(Finding("ERROR","COORDINATOR_FAILED_STATE_MISMATCH",f"{ctx}: validation_failed requires failed CI."))
  elif integration=="ready_for_integration" and ci_status!="passed":
   out.append(Finding("ERROR","COORDINATOR_READY_WITHOUT_CI",f"{ctx}: ready_for_integration requires passed CI."))
  elif integration not in {"validation_pending","validation_failed","ready_for_integration"}:
   out.append(Finding("ERROR","COORDINATOR_PR_INTEGRATION_STATE",f"{ctx}: an open PR requires validation_pending, validation_failed or ready_for_integration."))
 elif pr_state=="merged":
  merge_sha=cv.get("merge_commit_sha"); merged_at=cv.get("merged_at")
  if integration!="integrated" or ci_status!="passed":
   out.append(Finding("ERROR","COORDINATOR_MERGE_STATE_MISMATCH",f"{ctx}: merged PR requires integrated status and passed CI."))
  if not valid_sha(merge_sha) or te.get("main_integration_commit_sha")!=merge_sha:
   out.append(Finding("ERROR","COORDINATOR_MERGE_SHA_MISMATCH",f"{ctx}: merge_commit_sha must equal main_integration_commit_sha."))
  if not isinstance(merged_at,str):
   out.append(Finding("ERROR","COORDINATOR_MERGE_TIME_MISSING",f"{ctx}: merged_at is required."))
  else:
   try:
    dt=datetime.fromisoformat(merged_at.replace("Z","+00:00"))
    if dt.tzinfo is None: raise ValueError("timezone required")
   except ValueError:
    out.append(Finding("ERROR","COORDINATOR_MERGE_TIME_INVALID",f"{ctx}: merged_at must be timezone-aware ISO-8601."))
 if integration=="integrated" and pr_state!="merged":
  out.append(Finding("ERROR","COORDINATOR_INTEGRATION_WITHOUT_MERGE",f"{ctx}: integrated requires a merged coordinator PR."))
 if integration=="ready_for_integration" and pr_state!="open":
  out.append(Finding("ERROR","COORDINATOR_READY_PR_NOT_OPEN",f"{ctx}: ready_for_integration requires an open PR."))


def validate_active_batch_manifests(root:Path,active_records:list[tuple[str,dict[str,Any],dict[str,Any]]],out:list[Finding])->None:
 """Require every active Task to match exactly one append-only NEW_BATCH manifest."""
 if not active_records: return
 history_path=root/"Production"/"Development"/"team-readiness-history.md"
 if not history_path.is_file():
  out.append(Finding("ERROR","MISSING_BATCH_MANIFEST_HISTORY","Active Tasks require team-readiness-history.md Batch Manifests."))
  return
 try: history=history_path.read_text(encoding="utf-8")
 except (OSError,UnicodeError) as exc:
  out.append(Finding("ERROR","BATCH_MANIFEST_HISTORY_READ",f"Cannot read team-readiness-history.md: {exc}."))
  return
 header_pattern=re.compile(r"(?m)^##\s+.*?—\s+(BATCH-[0-9]{8}-[0-9]{3})\s+—\s+NEW_BATCH(?:\s+—.*)?\s*$")
 matches=list(header_pattern.finditer(history))
 manifests=defaultdict(list)
 for match in matches:
  next_heading=re.search(r"(?m)^##\s+",history[match.end():])
  end=match.end()+next_heading.start() if next_heading else len(history)
  block=history[match.end():end]
  base_matches=re.findall(r"(?m)^- Base SHA:\s*`?([0-9a-f]{40})`?",block)
  if not base_matches:
   base_matches=re.findall(r'"base_main_sha"\s*:\s*"([0-9a-f]{40})"',block)
  if not base_matches:
   base_matches=re.findall(r'"snapshot_commit_sha"\s*:\s*"([0-9a-f]{40})"',block)
  base_values=set(base_matches)
  base_sha=next(iter(base_values)) if len(base_values)==1 else None
  selected={(task_id,team_id) for task_id,team_id in re.findall(
   r"(?m)^- Selected Task:\s*`([^`]+)`\s*,\s*Team\s*`([^`]+)`",block)}
  manifests[match.group(1)].append({"base_sha":base_sha,"selected":selected})
 for task_id,node,record in active_records:
  plan=record.get("execution_plan"); te=plan.get("team_execution") if isinstance(plan,dict) else None
  if not isinstance(te,dict): continue
  batch_id=te.get("execution_batch_id"); team_id=te.get("team_id"); base=te.get("base_main_sha")
  entries=manifests.get(batch_id,[]) if isinstance(batch_id,str) else []
  if not entries:
   out.append(Finding("ERROR","MISSING_BATCH_MANIFEST",f"{task_id}: active execution Batch {batch_id!r} has no NEW_BATCH manifest."))
   continue
  if len(entries)!=1:
   out.append(Finding("ERROR","DUPLICATE_BATCH_MANIFEST",f"{task_id}: Batch {batch_id!r} must have exactly one NEW_BATCH manifest."))
   continue
  manifest=entries[0]
  if manifest.get("base_sha")!=base:
   out.append(Finding("ERROR","BATCH_MANIFEST_BASE_MISMATCH",f"{task_id}: Batch manifest Base SHA does not match the immutable Task snapshot."))
  if (task_id,team_id) not in manifest.get("selected",set()):
   out.append(Finding("ERROR","BATCH_MANIFEST_TASK_MISMATCH",f"{task_id}: Batch manifest does not authorize this Task/team assignment."))


def validate_team_execution(root:Path,tasks:list[dict[str,Any]],active_records:list[tuple[str,dict[str,Any],dict[str,Any]]],tracked_records:list[tuple[str,dict[str,Any],dict[str,Any]]]|None=None)->list[Finding]:
 """Validate four-team ownership, immutable API snapshots and controlled parallel batches."""
 out=[]; tracked_records=tracked_records or []
 registry_path=root/"Production"/"Development"/"team-registry.json"
 if not registry_path.is_file():
  if len(active_records)>1: out.append(Finding("ERROR","MISSING_TEAM_REGISTRY","Multiple active Tasks require team-registry.json."))
  return out
 try: registry=json.loads(registry_path.read_text(encoding="utf-8"))
 except (OSError,UnicodeError,json.JSONDecodeError) as exc:
  return [Finding("ERROR","TEAM_REGISTRY_READ",f"Cannot read team-registry.json: {exc}.")]
 if not isinstance(registry,dict) or registry.get("schema_version")!="1.4":
  return [Finding("ERROR","TEAM_REGISTRY_SCHEMA","team-registry.json must use schema_version 1.4.")]
 authorization=registry.get("authorization")
 if not isinstance(authorization,dict) or authorization.get("approved") is not True or not isinstance(authorization.get("approved_by"),str) or not authorization.get("approved_by").strip():
  out.append(Finding("ERROR","TEAM_PARALLEL_AUTHORIZATION_MISSING","Controlled four-team execution requires explicit owner authorization."))
 teams=registry.get("teams")
 if not isinstance(teams,list) or len(teams)!=4:
  out.append(Finding("ERROR","TEAM_REGISTRY_TEAM_COUNT","Exactly four teams must be registered.")); teams=teams if isinstance(teams,list) else []
 team_by_id={}; prefix_owner={}
 for team in teams:
  if not isinstance(team,dict): out.append(Finding("ERROR","TEAM_REGISTRY_INVALID_TEAM","Every team entry must be an object.")); continue
  tid=team.get("team_id"); prefixes=team.get("task_id_prefixes")
  if not isinstance(tid,str) or not tid.strip() or tid in team_by_id:
   out.append(Finding("ERROR","TEAM_REGISTRY_DUPLICATE_ID",f"Invalid or duplicate team_id {tid!r}.")); continue
  if not isinstance(prefixes,list) or not prefixes or any(not isinstance(x,str) or not x.strip() for x in prefixes):
   out.append(Finding("ERROR","TEAM_REGISTRY_INVALID_PREFIXES",f"{tid}: task_id_prefixes must be a non-empty string array.")); prefixes=[]
  team_by_id[tid]=team
  for prefix in prefixes:
   if prefix in prefix_owner: out.append(Finding("ERROR","TEAM_REGISTRY_DUPLICATE_PREFIX",f"Task prefix {prefix!r} has multiple owners."))
   else: prefix_owner[prefix]=tid
 policy=registry.get("execution_policy")
 if not isinstance(policy,dict): out.append(Finding("ERROR","TEAM_REGISTRY_POLICY","execution_policy must be an object.")); policy={}
 expected={"max_concurrent_tasks":4,"max_active_tasks_per_team":None,"default_scheduling_mode":"sequential_default",
  "parallel_scheduling_mode":"controlled_parallel","allow_multiple_active_batches":True,
  "require_same_execution_wave":True,"require_same_base_main_sha_per_batch":True,"workspace_mode":"github_api_snapshot",
  "workspace_provider":"github_connector","candidate_transport":"github_git_database_api",
  "require_pinned_commit_reads":True,"require_candidate_parent_equals_base":True,"local_worktree_required":False,
  "main_target_branch":"main","team_branch_creation_allowed":False,"team_pull_requests_allowed":False,
  "require_disjoint_claimed_paths":True,"require_unique_contract_owners":True,"require_disjoint_exclusive_resources":True}
 for field,value in expected.items():
  if field not in policy or policy.get(field)!=value: out.append(Finding("ERROR","TEAM_REGISTRY_POLICY",f"execution_policy.{field} must equal {value!r}."))
 coordinator=registry.get("coordinator_integration")
 expected_coordinator={"enabled":True,"coordinator_role":"senior-engineer","coordinator_instances":4,
  "coordinator_assignment":"one_active_task_per_slot_dynamic_team_independent","validation_branch_prefix":"senior-validation/",
  "target_branch":"main","max_open_task_validation_prs":4,"max_open_control_plane_prs":1,
  "max_concurrent_main_merges":1,"require_distinct_task_ids":True,"require_one_graph_wave":True,
  "require_unique_task_pr":True,"require_disjoint_pr_changed_paths":True,
  "task_status_update_scope":"exact_own_task_only","shared_graph_updates":"serialized_control_plane_only",
  "control_plane_prs_exclusive":True,"global_admission_lock":"short_cas_only","per_task_lease":True,
  "merge_method":"squash","require_successful_ci":True,"require_current_main_base":True,
  "delete_validation_branch_after_merge":True,"bootstrap_enabled":True,
  "bootstrap_branch_prefix":"senior-validation/bootstrap/","bootstrap_target_branch":"main",
  "bootstrap_merge_method":"squash","governance_changes_enabled":True,"governance_branch_prefix":"senior-validation/governance/"}
 if not isinstance(coordinator,dict):
  out.append(Finding("ERROR","COORDINATOR_INTEGRATION_POLICY","coordinator_integration must be an object.")); coordinator={}
 for field,value in expected_coordinator.items():
  if coordinator.get(field)!=value: out.append(Finding("ERROR","COORDINATOR_INTEGRATION_POLICY",f"coordinator_integration.{field} must equal {value!r}."))
 reserved=policy.get("shared_paths_serialized",[])
 if not isinstance(reserved,list) or any(not isinstance(x,str) or not x.strip() for x in reserved):
  out.append(Finding("ERROR","TEAM_REGISTRY_RESERVED_PATHS","shared_paths_serialized must be a string array.")); reserved=[]
 for raw in reserved:
  if "\\" in raw or PurePosixPath(raw).is_absolute() or any(part in {"",".",".."} for part in PurePosixPath(raw).parts):
   out.append(Finding("ERROR","TEAM_REGISTRY_RESERVED_PATHS",f"Invalid serialized path {raw!r}."))
 team_for_task={}
 for node in tasks:
  if not isinstance(node,dict) or not isinstance(node.get("id"),str): continue
  tid=node["id"]; matches=[owner for prefix,owner in prefix_owner.items() if tid.startswith(prefix)]
  if len(matches)==0: out.append(Finding("ERROR","UNKNOWN_TASK_TEAM_ASSIGNMENT",f"{tid}: no registered team owns this Task."))
  elif len(matches)>1: out.append(Finding("ERROR","AMBIGUOUS_TASK_TEAM_ASSIGNMENT",f"{tid}: multiple team prefixes match."))
  else: team_for_task[tid]=matches[0]
 active=active_records
 limit=policy.get("max_concurrent_tasks",MAX_ACTIVE_TASKS)
 if not isinstance(limit,int) or isinstance(limit,bool) or limit<1: limit=MAX_ACTIVE_TASKS
 if len(active)>limit: out.append(Finding("ERROR","TEAM_ACTIVE_TASK_LIMIT",f"At most {limit} Tasks may be active; found {[x[0] for x in active]}."))
 waves=set(); batch_waves=defaultdict(set); batch_bases=defaultdict(set); workspaces=set()
 claims=[]; contract_owners={}; resource_owners={}; records=[]
 for tid,node,record in tracked_records:
  plan=record.get("execution_plan"); te=plan.get("team_execution") if isinstance(plan,dict) else None
  if record.get("schema_version")=="1.4" and not isinstance(te,dict):
   out.append(Finding("ERROR","MISSING_TEAM_EXECUTION",f"{tid}: schema 1.4 requires execution_plan.team_execution."))
  if isinstance(te,dict): records.append((tid,node,record,te))
 for tid,node,record in active:
  plan=record.get("execution_plan"); te=plan.get("team_execution") if isinstance(plan,dict) else None
  if not isinstance(te,dict): out.append(Finding("ERROR","MISSING_TEAM_EXECUTION",f"{tid}: active Task requires execution_plan.team_execution.")); continue
  if not any(x[0]==tid for x in records): records.append((tid,node,record,te))
 open_validation_prs=[]; open_pr_numbers=[]; open_pr_branches=[]
 for tid,node,record,te in records:
  ctx=f"{tid} team_execution"; owner=team_for_task.get(tid); team=te.get("team_id")
  if record.get("schema_version")=="1.4":
   validate_coordinator_validation(node,te,out)
   cv=te.get("coordinator_validation")
   if isinstance(cv,dict) and cv.get("pull_request_state")=="open":
    open_validation_prs.append(tid)
    number=cv.get("pull_request_number"); branch=cv.get("branch_name")
    if isinstance(number,int) and not isinstance(number,bool) and number>0: open_pr_numbers.append(number)
    if isinstance(branch,str) and branch: open_pr_branches.append(branch)
  if team not in team_by_id: out.append(Finding("ERROR","INVALID_TEAM_ASSIGNMENT",f"{ctx}: invalid team_id {team!r}."))
  elif owner is not None and team!=owner: out.append(Finding("ERROR","TEAM_ASSIGNMENT_MISMATCH",f"{tid}: registry owner is {owner}, not {team}."))
  if (te.get("workspace_mode")!="github_api_snapshot" or te.get("workspace_provider")!="github_connector"
      or te.get("candidate_transport")!="github_git_database_api" or te.get("main_target_branch")!="main"
      or te.get("branch_created") is not False or te.get("branch_name") is not None):
   out.append(Finding("ERROR","TEAM_BRANCH_POLICY_VIOLATION",f"{ctx}: GitHub API snapshot mode on main with no team branch is required."))
  for field in ("execution_batch_id","workspace_id"):
   if not isinstance(te.get(field),str) or not te[field].strip(): out.append(Finding("ERROR","INVALID_TEAM_FIELD",f"{ctx}: {field} must be non-empty text."))
  batch_id=te.get("execution_batch_id")
  if not isinstance(batch_id,str) or re.fullmatch(r"BATCH-[0-9]{8}-[0-9]{3}",batch_id) is None:
   out.append(Finding("ERROR","INVALID_BATCH_ID",f"{ctx}: execution_batch_id must use BATCH-YYYYMMDD-NNN."))
  base=te.get("base_main_sha")
  if not isinstance(base,str) or not re.fullmatch(r"[0-9a-f]{40}",base): out.append(Finding("ERROR","INVALID_TEAM_SHA",f"{ctx}: base_main_sha must be a full Git SHA."))
  if isinstance(record.get("source_baseline"),dict) and record["source_baseline"].get("main_commit_sha")!=base:
   out.append(Finding("ERROR","TEAM_BASELINE_MISMATCH",f"{ctx}: team base SHA differs from source_baseline.main_commit_sha."))
  if te.get("snapshot_commit_sha")!=base:
   out.append(Finding("ERROR","TEAM_SNAPSHOT_BASE_MISMATCH",f"{ctx}: snapshot_commit_sha must equal base_main_sha."))
  snapshot_tree=te.get("snapshot_tree_sha")
  if not isinstance(snapshot_tree,str) or re.fullmatch(r"[0-9a-f]{40}",snapshot_tree) is None:
   out.append(Finding("ERROR","TEAM_SNAPSHOT_TREE_SHA_INVALID",f"{ctx}: snapshot_tree_sha must be a full Git SHA."))
  captured_at=te.get("snapshot_captured_at")
  if not isinstance(captured_at,str):
   out.append(Finding("ERROR","TEAM_SNAPSHOT_TIME_INVALID",f"{ctx}: snapshot_captured_at must be timezone-aware ISO-8601."))
  else:
   try:
    snapshot_dt=datetime.fromisoformat(captured_at.replace("Z","+00:00"))
    if snapshot_dt.tzinfo is None: raise ValueError("timezone required")
   except ValueError:
    out.append(Finding("ERROR","TEAM_SNAPSHOT_TIME_INVALID",f"{ctx}: snapshot_captured_at must be timezone-aware ISO-8601."))
  status=te.get("integration_status"); patch=te.get("patch_commit_sha"); integrated=te.get("main_integration_commit_sha")
  if status not in {"not_ready","validation_pending","validation_failed","ready_for_integration","integrated"}: out.append(Finding("ERROR","INVALID_TEAM_INTEGRATION_STATUS",f"{ctx}: invalid integration status."))
  if patch is not None and (not isinstance(patch,str) or not re.fullmatch(r"[0-9a-f]{40}",patch)): out.append(Finding("ERROR","TEAM_PATCH_SHA_INVALID",f"{ctx}: invalid patch commit SHA."))
  candidate_parent=te.get("candidate_parent_sha"); candidate_tree=te.get("candidate_tree_sha")
  if patch is None:
   if candidate_parent is not None or candidate_tree is not None:
    out.append(Finding("ERROR","TEAM_CANDIDATE_METADATA_WITHOUT_PATCH",f"{ctx}: candidate parent/tree metadata must be null until a Candidate Commit exists."))
  else:
   if candidate_parent!=base:
    out.append(Finding("ERROR","TEAM_CANDIDATE_PARENT_BASE_MISMATCH",f"{ctx}: Candidate Commit parent must equal base_main_sha."))
   if not isinstance(candidate_tree,str) or re.fullmatch(r"[0-9a-f]{40}",candidate_tree) is None:
    out.append(Finding("ERROR","TEAM_CANDIDATE_TREE_SHA_INVALID",f"{ctx}: candidate_tree_sha must be a full Git SHA."))
  candidate_role_id=te.get("candidate_role_id")
  if patch is None and candidate_role_id is not None:
   out.append(Finding("ERROR","TEAM_CANDIDATE_ROLE_WITHOUT_PATCH",f"{ctx}: candidate_role_id must be null until a Candidate Commit exists."))
  if patch is not None:
   if candidate_role_id not in ROLE_IDS or candidate_role_id=="senior-engineer":
    out.append(Finding("ERROR","TEAM_CANDIDATE_ROLE_MISSING",f"{ctx}: an existing Candidate must record its exact candidate_role_id."))
   else:
    reviews=record.get("agent_reviews",[])
    origin=next((x for x in reviews if isinstance(x,dict) and x.get("role_id")==candidate_role_id),None) if isinstance(reviews,list) else None
    if not isinstance(origin,dict) or origin.get("normal_activation_count")!=1 or origin.get("state") not in {"active","completed"} or origin.get("execution_mode") not in {"same_assistant_sequential_role_scoped_pass","independent_agent"}:
     out.append(Finding("ERROR","TEAM_CANDIDATE_ROLE_PROVENANCE_INVALID",f"{ctx}: candidate_role_id must identify one formally activated role."))
  if integrated is not None and (not isinstance(integrated,str) or not re.fullmatch(r"[0-9a-f]{40}",integrated)): out.append(Finding("ERROR","TEAM_INTEGRATION_SHA_INVALID",f"{ctx}: invalid main integration SHA."))
  if status in {"validation_pending","validation_failed","ready_for_integration"} and patch is None: out.append(Finding("ERROR","TEAM_INTEGRATION_SHA_MISSING",f"{ctx}: validation/integration readiness needs patch_commit_sha."))
  if status=="integrated" and integrated is None: out.append(Finding("ERROR","TEAM_INTEGRATION_SHA_MISSING",f"{ctx}: integrated requires main_integration_commit_sha."))
  if node.get("status")=="done" and (status!="integrated" or integrated is None): out.append(Finding("ERROR","TEAM_DONE_BEFORE_MAIN_INTEGRATION",f"{tid}: done requires an integrated main commit."))
  paths=te.get("claimed_paths")
  if not isinstance(paths,list): out.append(Finding("ERROR","INVALID_TEAM_CLAIMED_PATHS",f"{ctx}: claimed_paths must be an array (empty only when no specialist path is currently authorized).")); paths=[]
  if len(paths)!=len(set(x for x in paths if isinstance(x,str))): out.append(Finding("ERROR","DUPLICATE_TEAM_CLAIM_PATH",f"{ctx}: duplicate claimed path."))
  for raw in paths:
   if not isinstance(raw,str) or not raw.strip() or "\\" in raw: out.append(Finding("ERROR","INVALID_TEAM_CLAIM_PATH",f"{ctx}: invalid path {raw!r}.")); continue
   path=PurePosixPath(raw)
   if path.is_absolute() or path.as_posix()!=raw or any(part in {"",".",".."} for part in path.parts) or any(ch in raw for ch in "*?[]{}"):
    out.append(Finding("ERROR","INVALID_TEAM_CLAIM_PATH",f"{ctx}: path must be a normalized literal POSIX path.")); continue
   if not raw.startswith("Production/Development/") or raw=="Production/Development/":
    out.append(Finding("ERROR","INVALID_TEAM_CLAIM_PATH",f"{ctx}: claimed paths must be specific paths inside Production/Development/.")); continue
   if raw.startswith("Production/Development/Tasks/"):
    log_match=re.fullmatch(rf"Production/Development/Tasks/{re.escape(tid)}/([a-z-]+)/work-log\.md",raw)
    role_id=log_match.group(1) if log_match else None
    reviews=record.get("agent_reviews",[])
    active_roles={agent.get("role_id") for agent in reviews if isinstance(agent,dict) and normal_role_is_active(record,agent.get("role_id"))} if isinstance(reviews,list) else set()
    replay_role=te.get("candidate_role_id")
    replay_roles={replay_role} if isinstance(replay_role,str) and candidate_role_can_be_replayed(record,replay_role) else set()
    if role_id not in ROLE_IDS or role_id=="senior-engineer" or (role_id not in active_roles and role_id not in replay_roles):
     out.append(Finding("ERROR","PROTECTED_TEAM_TASK_PATH",f"{ctx}: new Work Log claims require an active specialist; a completed role is allowed only for replay of its exact recorded, not-yet-integrated Candidate.")); continue
   protected=[x for x in reserved if _team_paths_overlap(raw,x)]
   if protected: out.append(Finding("ERROR","PROTECTED_TEAM_PATH",f"{ctx}: {raw!r} overlaps serialized paths {protected}."))
   claims.append((tid,raw))
  for field in ("owned_contract_ids","consumed_contract_ids","exclusive_resource_claims"):
   values=_team_string_list(te.get(field),ctx,field,out)
   if field=="owned_contract_ids":
    for cid in values:
     if cid in contract_owners and contract_owners[cid]!=tid: out.append(Finding("ERROR","ACTIVE_CONTRACT_OWNER_COLLISION",f"Contract {cid!r} has multiple Task owners."))
     else: contract_owners[cid]=tid
   if field=="exclusive_resource_claims" and node.get("status")=="in_progress":
    for resource in values:
     if resource in resource_owners and resource_owners[resource]!=tid: out.append(Finding("ERROR","ACTIVE_RESOURCE_COLLISION",f"Exclusive resource {resource!r} is claimed by multiple active Tasks."))
     else: resource_owners[resource]=tid
  if node.get("status")=="in_progress":
   plan=record.get("execution_plan")
   if isinstance(plan,dict):
    if plan.get("scheduling_mode") not in SCHEDULING_MODES: out.append(Finding("ERROR","INVALID_TEAM_SCHEDULING_MODE",f"{tid}: invalid scheduling mode."))
    if len(active)>1 and (plan.get("scheduling_mode")!="controlled_parallel" or plan.get("parallelism_authorized") is not True or not plan.get("parallelism_evidence")):
     out.append(Finding("ERROR","TEAM_PARALLELISM_NOT_AUTHORIZED",f"{tid}: concurrent execution requires controlled_parallel authorization and evidence."))
    wave=plan.get("wave_id")
    if isinstance(wave,str) and wave:
     waves.add(wave)
     if isinstance(batch_id,str) and re.fullmatch(r"BATCH-[0-9]{8}-[0-9]{3}",batch_id):
      batch_waves[batch_id].add(wave)
    else: out.append(Finding("ERROR","TEAM_WAVE_MISSING",f"{tid}: active Task requires a derived wave ID."))
   workspace=te.get("workspace_id")
   if isinstance(batch_id,str) and re.fullmatch(r"BATCH-[0-9]{8}-[0-9]{3}",batch_id) and isinstance(base,str) and re.fullmatch(r"[0-9a-f]{40}",base):
    batch_bases[batch_id].add(base)
   if isinstance(workspace,str) and workspace: workspaces.add(workspace)
 for i,(task_a,path_a) in enumerate(claims):
  if not any(x[0]==task_a for x in active): continue
  for task_b,path_b in claims[i+1:]:
   if task_a!=task_b and any(x[0]==task_b for x in active) and _team_paths_overlap(path_a,path_b):
    out.append(Finding("ERROR","TEAM_PATH_COLLISION",f"{task_a} and {task_b} claim overlapping paths."))
 if len(active)>1:
   if len(waves)!=1: out.append(Finding("ERROR","TEAM_WAVE_MISMATCH","All active Tasks across concurrent Batches must share one graph-derived wave."))
 for batch_id, values in batch_waves.items():
  if len(values)!=1: out.append(Finding("ERROR","TEAM_BATCH_WAVE_MISMATCH",f"Batch {batch_id} contains Tasks from different graph-derived waves."))
 for batch_id, values in batch_bases.items():
  if len(values)!=1: out.append(Finding("ERROR","TEAM_BATCH_BASELINE_MISMATCH",f"Batch {batch_id} contains Tasks with different immutable base_main_sha values."))
 if len(workspaces)!=len(active): out.append(Finding("ERROR","TEAM_WORKSPACE_COLLISION","Every active Task must have a unique workspace_id."))
 validate_active_batch_manifests(root,active,out)
 max_open_prs=coordinator.get("max_open_task_validation_prs",4) if isinstance(coordinator,dict) else 4
 if len(open_validation_prs)>max_open_prs: out.append(Finding("ERROR","COORDINATOR_OPEN_PR_LIMIT",f"At most {max_open_prs} Task Validation PRs may be open; found {open_validation_prs}."))
 if len(open_pr_numbers)!=len(set(open_pr_numbers)): out.append(Finding("ERROR","COORDINATOR_DUPLICATE_PR_NUMBER","Every open Task Validation PR must have a unique GitHub PR number."))
 if len(open_pr_branches)!=len(set(open_pr_branches)): out.append(Finding("ERROR","COORDINATOR_DUPLICATE_PR_BRANCH","Every open Task Validation PR must have a unique branch."))
 for tid,node,record,te in records:
  for cid in te.get("consumed_contract_ids",[]) if isinstance(te.get("consumed_contract_ids",[]),list) else []:
   provider=contract_owners.get(cid)
   if provider is None: out.append(Finding("ERROR","UNKNOWN_CONSUMED_CONTRACT",f"{tid}: consumed contract {cid!r} has no recorded owner.")); continue
   if provider==tid: out.append(Finding("ERROR","SELF_CONSUMED_CONTRACT",f"{tid}: cannot consume its own contract.")); continue
   if node.get("status")!="in_progress": continue
   if provider not in node.get("depends_on",[]): out.append(Finding("ERROR","CONTRACT_PROVIDER_NOT_DIRECT",f"{tid}: provider {provider} must be a direct graph prerequisite."))
   reviews=record.get("prerequisite_reviews",[])
   review=next((x for x in reviews if isinstance(x,dict) and x.get("task_id")==provider),None) if isinstance(reviews,list) else None
   if not isinstance(review,dict) or review.get("classification")!="contract_or_interface_dependency" or review.get("validation_status")!="validated":
    out.append(Finding("ERROR","CONTRACT_PROVIDER_EDGE_NOT_VALIDATED",f"{tid}: provider {provider} must have a validated contract_or_interface_dependency review."))
 out.extend(validate_parallelism_reason_references(tasks,active,team_for_task))
 return out

def validate_graph(graph:Any,repo_root:Path|None=None)->list[Finding]:
 out=[]
 if not isinstance(graph,dict) or set(graph)!={"tasks"} or not isinstance(graph.get("tasks"),list):
  return [Finding("ERROR","INVALID_GRAPH_DOCUMENT","graph must contain only a tasks array.")]
 tasks=graph["tasks"]; ids=[]; by_id={}
 active_tasks=[x.get("id") for x in tasks if isinstance(x,dict) and x.get("status")=="in_progress"]
 if len(active_tasks)>MAX_ACTIVE_TASKS: out.append(Finding("ERROR","PARALLEL_TASK_LIMIT",f"At most {MAX_ACTIVE_TASKS} Tasks may be active; found {active_tasks}."))
 for index,node in enumerate(tasks):
  if not isinstance(node,dict): out.append(Finding("ERROR","INVALID_NODE",f"Task index {index} is not an object.")); continue
  if set(node)!={"id","depends_on","status"}: out.append(Finding("ERROR","INVALID_NODE_SHAPE",f"Task index {index} must have exactly id, depends_on, status.")); continue
  tid=node.get("id")
  if not isinstance(tid,str) or not tid.strip() or any(x.isspace() for x in tid): out.append(Finding("ERROR","INVALID_TASK_ID",f"Task index {index} has invalid ID {tid!r}.")); continue
  if tid in by_id: out.append(Finding("ERROR","DUPLICATE_TASK_ID",f"Task ID {tid!r} is duplicated.")); continue
  by_id[tid]=node; ids.append(tid)
  if node.get("status") not in GRAPH_STATUSES: out.append(Finding("ERROR","INVALID_TASK_STATUS",f"{tid}: unsupported status {node.get('status')!r}."))
  deps=node.get("depends_on")
  if not isinstance(deps,list) or any(not isinstance(x,str) or not x.strip() for x in deps): out.append(Finding("ERROR","INVALID_DEPENDS_ON",f"{tid}: depends_on must be an array of task IDs.")); continue
  if len(deps)!=len(set(deps)): out.append(Finding("ERROR","DUPLICATE_DEPENDENCY",f"{tid}: duplicate prerequisite IDs."))
  if tid in deps: out.append(Finding("ERROR","SELF_DEPENDENCY",f"{tid}: self-dependency is forbidden."))
  for dep in deps:
   if dep not in {x.get("id") for x in tasks if isinstance(x,dict)}: out.append(Finding("ERROR","UNKNOWN_DEPENDENCY",f"{tid}: prerequisite {dep!r} is unknown."))
 indegree={tid:0 for tid in ids}; adjacency=defaultdict(list)
 for tid,node in by_id.items():
  for dep in node.get("depends_on",[]) if isinstance(node.get("depends_on"),list) else []:
   if dep in by_id and tid!=dep: adjacency[dep].append(tid); indegree[tid]+=1
 q=deque(tid for tid,n in indegree.items() if n==0); visited=0
 while q:
  cur=q.popleft(); visited+=1
  for target in adjacency[cur]:
   indegree[target]-=1
   if indegree[target]==0: q.append(target)
 if visited!=len(by_id): out.append(Finding("ERROR","DEPENDENCY_CYCLE","Dependency graph contains a cycle."))
 try: plan_by_id,waves=derive_execution_waves(graph)
 except ValueError: plan_by_id,waves={},[]
 if repo_root is not None:
  active_records=[]; tracked_records=[]
  resolved_root=repo_root.resolve()
  validate_deferred_final_queue(resolved_root,by_id,out)
  catalog_titles=validate_repository_planning_contract(resolved_root,by_id,out)
  out.extend(validate_parameter_registry(resolved_root))
  for tid,node in by_id.items():
   status_path=resolved_root/"Production"/"Development"/"Tasks"/tid/"task-status.md"
   if node.get("status") in {"in_progress","done","blocked","deferred_final"} or status_path.is_file():
    if not status_path.is_file(): out.append(Finding("ERROR","MISSING_TASK_STATUS",f"{tid}: task-status.md is required.")); continue
    try: markdown=status_path.read_text(encoding="utf-8"); record=extract_status_record(markdown)
    except (OSError,UnicodeError,ValueError,json.JSONDecodeError) as exc: out.append(Finding("ERROR","TASK_STATUS_READ",f"{tid}: {exc}.")); continue
    tracked_records.append((tid,node,record))
    if node.get("status")=="in_progress": active_records.append((tid,node,record))
    if record.get("schema_version") in {"1.2","1.3","1.4"}:
     definition=record.get("task_definition")
     actual_title=definition.get("title") if isinstance(definition,dict) else None
     expected_title=catalog_titles.get(tid)
     if expected_title is not None and actual_title!=expected_title:
      out.append(Finding("ERROR","TASK_TITLE_CATALOG_MISMATCH",f"{tid}: schema 1.2 task_definition.title differs from catalog title."))
    validate_record(node,by_id,record,markdown,resolved_root,out,plan_by_id)
  out.extend(validate_team_execution(resolved_root,tasks,active_records,tracked_records))
 return out

def main(argv=None):
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument("graph",type=Path,help="Path to dependency-graph.json")
 parser.add_argument("--repo-root",type=Path,help="Validate task-status records and actual outputs against this checkout")
 parser.add_argument("--strict",action="store_true",help="Treat warnings as failures")
 parser.add_argument("--show-waves",action="store_true",help="Print graph-derived execution-wave counts")
 args=parser.parse_args(argv)
 try: graph=json.loads(args.graph.read_text(encoding="utf-8"))
 except (OSError,UnicodeError,json.JSONDecodeError) as exc: print(f"ERROR GRAPH_READ: {exc}",file=sys.stderr); return 2
 findings=validate_graph(graph,args.repo_root.resolve() if args.repo_root else None)
 if args.show_waves:
  try:
   _,waves=derive_execution_waves(graph)
   print(f"Execution plan: {len(waves)} conservative wave(s).")
   for index,wave in enumerate(waves,1): print(f"WAVE-{index:03d}: {len(wave)} task(s)")
  except ValueError as exc: print(f"ERROR EXECUTION_WAVES: {exc}",file=sys.stderr)
 count=len(graph.get("tasks",[])) if isinstance(graph,dict) and isinstance(graph.get("tasks"),list) else 0
 edges=sum(len(n.get("depends_on",[])) for n in graph.get("tasks",[]) if isinstance(n,dict) and isinstance(n.get("depends_on"),list)) if isinstance(graph,dict) else 0
 print(f"Graph guard: {count} tasks, {edges} direct dependency edges.")
 for f in findings: print(f)
 errors=sum(x.severity=="ERROR" for x in findings); warnings=sum(x.severity=="WARNING" for x in findings)
 print(f"Result: {errors} error(s), {warnings} warning(s).")
 return 1 if errors or (args.strict and warnings) else 0

if __name__=="__main__": raise SystemExit(main())
