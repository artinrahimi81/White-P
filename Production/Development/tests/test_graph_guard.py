import hashlib,json,re,sys,tempfile,unittest

from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools.graph_guard import FIXED_PARAMETER_IDS,ROLE_IDS,STATUS_END,STATUS_START,derive_execution_waves,extract_status_record,validate_candidate_role_activation,fixed_ids_from_prompt,fixed_parameter_definitions_from_prompt,valid_task_parameter_id,validate_deferred_final_queue,validate_graph,validate_parameter_registry,validate_repository_planning_contract,validate_team_execution

def node(tid,deps=None,status="not_started"): return {"id":tid,"depends_on":deps or [],"status":status}
def graph_fixture(): return {"tasks":[node("WP-INIT-001"),node("WP-INIT-002",["WP-INIT-001"])]}
def done_record(tid="WP-INIT-001"):
 return {
  "schema_version":"1.0","task_id":tid,"graph_status":"done","prerequisite_reviews":[],
  "acceptance_criteria":[{"id":"ACC-001","description":"Output exists.","status":"passed","evidence":["output.md"]}],
  "actual_output_paths":["output.md"],"evidence":["output.md"],
  "execution_history":[{"attempt_id":f"{tid}-A001","started_at":"2026-11-27T10:00:00Z","ended_at":"2026-11-27T10:01:00Z","result":"succeeded","summary":"Created and checked output.","changed_files":["output.md"],"commit_sha":None,"tests":[{"command":"static output check","result":"passed","summary":"Output inspected."}],"failure_details":None,"blocked_reason":None,"reopened_reason":None,"contract_changes":[],"follow_up":"None."}],
  "execution_summary":{"attempt_count":1,"failed_attempt_count":0,"tests_passed":["static output check"],"tests_failed":[]},
  "agent_reviews":[],"consultations":[],"edge_change_log":[],"contract_revalidation":{"state":"not_required","affected_task_ids":[],"reason":None,"evidence":[]},"blocked_reason":None,"deferral":None}
def write_status(root,record):
 folder=root/"Production"/"Development"/"Tasks"/record["task_id"]; folder.mkdir(parents=True,exist_ok=True)
 raw=json.dumps(record,ensure_ascii=False,indent=2); fence=chr(96)*3
 (folder/"task-status.md").write_text("# Task Status\n\n"+STATUS_START+"\n"+fence+"json\n"+raw+"\n"+fence+"\n"+STATUS_END+"\n",encoding="utf-8")


class CentralParameterRegistryTests(unittest.TestCase):
 def write_prompt(self,root,sections):
  p=root/"Production"/"Development"/"agents"/"senior-engineer.md"
  p.parent.mkdir(parents=True,exist_ok=True)
  p.write_text("\n".join(sections),encoding="utf-8")
  return p
 def test_fixed_parameters_are_read_from_senior_prompt(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp)
   self.write_prompt(root,["## Canonical fixed-parameter registry","### execution-engineer","- EX-01 — Canonical check one.","- EX-02 — Canonical check two."])
   role_dir=root/"Production"/"Development"/"agents"
   (role_dir/"execution-engineer.md").write_text("## Fixed specialist parameters\n- EX-99 — Obsolete local check.",encoding="utf-8")
   self.assertEqual(fixed_ids_from_prompt(root,"execution-engineer"),["EX-01","EX-02"])
   self.assertEqual(fixed_parameter_definitions_from_prompt(root,"execution-engineer"),[("EX-01","Canonical check one."),("EX-02","Canonical check two.")])
 def test_missing_central_role_does_not_fall_back_to_specialist_prompt(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp)
   role_dir=root/"Production"/"Development"/"agents"
   role_dir.mkdir(parents=True)
   (role_dir/"execution-engineer.md").write_text("- EX-01 — Local-only definition.",encoding="utf-8")
   self.assertEqual(fixed_ids_from_prompt(root,"execution-engineer"),[])
 def test_registry_validator_requires_all_expected_role_parameters(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp)
   sections=["## Canonical fixed-parameter registry"]
   for role,ids in FIXED_PARAMETER_IDS.items():
    sections.append(f"### {role}")
    sections.extend(f"- {pid} — Check for {pid}." for pid in ids)
   self.write_prompt(root,sections)
   self.assertEqual(validate_parameter_registry(root),[])
   sections[sections.index("- EX-01 — Check for EX-01.")]="- EX-09 — Wrong ID."
   self.write_prompt(root,sections)
   self.assertIn("CANONICAL_PARAMETER_REGISTRY_MISMATCH",{finding.code for finding in validate_parameter_registry(root)})

class GraphStructureTests(unittest.TestCase):
 def test_valid_graph(self): self.assertEqual(validate_graph(graph_fixture()),[])
 def test_graph_allows_four_active_tasks_before_team_records_are_loaded(self):
  graph={"tasks":[node("WP-A",status="in_progress"),node("WP-B",status="in_progress"),node("WP-C",status="in_progress"),node("WP-D",status="in_progress")]}
  self.assertNotIn("PARALLEL_TASK_LIMIT",{x.code for x in validate_graph(graph)})
 def test_graph_rejects_more_than_four_active_tasks(self):
  graph={"tasks":[node(f"WP-{x}",status="in_progress") for x in "ABCDE"]}
  self.assertIn("PARALLEL_TASK_LIMIT",{x.code for x in validate_graph(graph)})
 def test_only_tasks_root_key(self):
  g=graph_fixture(); g["metadata"]={}
  self.assertIn("INVALID_GRAPH_DOCUMENT",{x.code for x in validate_graph(g)})
 def test_exact_three_key_node(self):
  g=graph_fixture(); g["tasks"][0]["title"]="forbidden"
  self.assertIn("INVALID_NODE_SHAPE",{x.code for x in validate_graph(g)})
 def test_duplicate_id(self):
  g=graph_fixture(); g["tasks"].append(node("WP-INIT-001"))
  self.assertIn("DUPLICATE_TASK_ID",{x.code for x in validate_graph(g)})
 def test_unknown_prerequisite(self):
  self.assertIn("UNKNOWN_DEPENDENCY",{x.code for x in validate_graph({"tasks":[node("WP-INIT-001",["WP-MISSING-001"])]})})
 def test_self_dependency(self):
  self.assertIn("SELF_DEPENDENCY",{x.code for x in validate_graph({"tasks":[node("WP-INIT-001",["WP-INIT-001"])]})})
 def test_duplicate_edge(self):
  g={"tasks":[node("WP-INIT-001"),node("WP-INIT-002",["WP-INIT-001","WP-INIT-001"])]}
  self.assertIn("DUPLICATE_DEPENDENCY",{x.code for x in validate_graph(g)})
 def test_cycle(self):
  g={"tasks":[node("WP-INIT-001",["WP-INIT-002"]),node("WP-INIT-002",["WP-INIT-001"])]}
  self.assertIn("DEPENDENCY_CYCLE",{x.code for x in validate_graph(g)})
 def test_deferred_final_status(self):
  self.assertEqual(validate_graph({"tasks":[node("WP-INIT-001",status="deferred_final")]}),[])
 def test_invalid_status(self):
  self.assertIn("INVALID_TASK_STATUS",{x.code for x in validate_graph({"tasks":[node("WP-INIT-001",status="almost_done")]})})

class TaskSpecificParameterIdTests(unittest.TestCase):
 def test_valid_two_digit_parameter(self): self.assertTrue(valid_task_parameter_id("SE","SE-T01"))
 def test_valid_three_digit_parameter(self): self.assertTrue(valid_task_parameter_id("QA","QA-T123"))
 def test_wrong_role_prefix(self): self.assertFalse(valid_task_parameter_id("SE","QA-T01"))
 def test_missing_or_invalid_numeric_suffix(self):
  self.assertFalse(valid_task_parameter_id("SE","SE-T"))
  self.assertFalse(valid_task_parameter_id("SE","SE-T1"))
  self.assertFalse(valid_task_parameter_id("SE","SE-T1234"))
  self.assertFalse(valid_task_parameter_id("SE","SE-TAA"))

class TaskStatusTests(unittest.TestCase):
 def test_extract_record(self):
  record=done_record(); fence=chr(96)*3
  markdown=STATUS_START+"\n"+fence+"json\n"+json.dumps(record)+"\n"+fence+"\n"+STATUS_END
  self.assertEqual(extract_status_record(markdown),record)
 def test_missing_record(self):
  with self.assertRaises(ValueError): extract_status_record("# status only")
 def test_done_requires_status_file(self):
  with tempfile.TemporaryDirectory() as td:
   errors={x.code for x in validate_with_repository_fixture({"tasks":[node("WP-INIT-001",status="done")]},Path(td))}
  self.assertIn("MISSING_TASK_STATUS",errors)
 def test_done_requires_actual_output_and_passing_check(self):
  graph={"tasks":[node("WP-INIT-001",status="done")]}; record=done_record()
  record["actual_output_paths"]=[]
  record["execution_history"][0]["tests"][0]["result"]="failed"
  record["execution_summary"]["tests_passed"]=[]
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); (root/"output.md").write_text("output",encoding="utf-8"); write_status(root,record)
   errors={x.code for x in validate_with_repository_fixture(graph,root)}
  self.assertIn("DONE_WITHOUT_OUTPUT",errors); self.assertIn("DONE_WITHOUT_PASSED_TESTS",errors)
 def test_validated_edge_needs_reason_and_evidence(self):
  graph={"tasks":[node("WP-INIT-001"),node("WP-INIT-002",["WP-INIT-001"],status="done")]}
  record=done_record("WP-INIT-002")
  record["prerequisite_reviews"]=[{"task_id":"WP-INIT-001","classification":"hard_dependency","validation_status":"validated","rationale":"","evidence":[]}]
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); (root/"output.md").write_text("output",encoding="utf-8"); write_status(root,record)
   errors={x.code for x in validate_with_repository_fixture(graph,root)}
  self.assertIn("VALIDATED_EDGE_WITHOUT_EVIDENCE",errors)
 def test_validated_sequencing_only_can_be_bypassed(self):
  graph={"tasks":[node("WP-INIT-001",status="not_started"),node("WP-INIT-002",["WP-INIT-001"],status="in_progress")]}
  record=done_record("WP-INIT-002")
  record.update({"graph_status":"in_progress","prerequisite_reviews":[{"task_id":"WP-INIT-001","classification":"sequencing_only","validation_status":"validated","rationale":"No output is consumed.","evidence":["prereq.md"]}],"acceptance_criteria":[],"actual_output_paths":[],"execution_history":[],"execution_summary":{"attempt_count":0,"failed_attempt_count":0,"tests_passed":[],"tests_failed":[]},"agent_reviews":[]})
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); (root/"prereq.md").write_text("review",encoding="utf-8"); write_status(root,record)
   errors={x.code for x in validate_with_repository_fixture(graph,root)}
  self.assertNotIn("PREREQUISITE_NOT_DONE",errors)
 def test_unreviewed_edge_cannot_be_bypassed(self):
  graph={"tasks":[node("WP-INIT-001",status="not_started"),node("WP-INIT-002",["WP-INIT-001"],status="in_progress")]}
  record=done_record("WP-INIT-002")
  record.update({"graph_status":"in_progress","prerequisite_reviews":[{"task_id":"WP-INIT-001","classification":"unreviewed","validation_status":"unreviewed","rationale":"","evidence":[]}],"acceptance_criteria":[],"actual_output_paths":[],"execution_history":[],"execution_summary":{"attempt_count":0,"failed_attempt_count":0,"tests_passed":[],"tests_failed":[]},"agent_reviews":[]})
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); write_status(root,record); errors={x.code for x in validate_with_repository_fixture(graph,root)}
  self.assertIn("PREREQUISITE_NOT_DONE",errors)
 def test_deferred_final_needs_full_metadata(self):
  graph={"tasks":[node("WP-INIT-001",status="deferred_final")]}; record=done_record()
  record.update({"graph_status":"deferred_final","deferral":{"reason":"No endpoint yet"}})
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); (root/"output.md").write_text("output",encoding="utf-8"); write_status(root,record)
   errors={x.code for x in validate_with_repository_fixture(graph,root)}
  self.assertIn("DEFERRED_FINAL_WITHOUT_METADATA",errors)
 def test_parent_path_is_rejected(self):
  graph={"tasks":[node("WP-INIT-001",status="done")]}; record=done_record()
  record["actual_output_paths"]=["../outside.md"]
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); (root/"output.md").write_text("output",encoding="utf-8"); write_status(root,record)
   errors={x.code for x in validate_with_repository_fixture(graph,root)}
  self.assertIn("UNSAFE_OUTPUT_PATH",errors)


class ExecutionWaveTests(unittest.TestCase):
 def test_independent_tasks_share_first_wave(self):
  graph={"tasks":[node("WP-A"),node("WP-B"),node("WP-C",["WP-A"])]}
  positions,waves=derive_execution_waves(graph)
  self.assertEqual([["WP-A","WP-B"],["WP-C"]],waves)
  self.assertEqual({"topological_order":1,"wave_id":"WAVE-001","wave_index":1},positions["WP-A"])
  self.assertEqual({"topological_order":2,"wave_id":"WAVE-001","wave_index":1},positions["WP-B"])
  self.assertEqual({"topological_order":3,"wave_id":"WAVE-002","wave_index":2},positions["WP-C"])
 def test_wave_tie_breaking_uses_graph_order(self):
  _,waves=derive_execution_waves({"tasks":[node("WP-Z"),node("WP-A"),node("WP-B",["WP-Z"])]})
  self.assertEqual([["WP-Z","WP-A"],["WP-B"]],waves)
 def test_cycle_has_no_execution_wave_plan(self):
  graph={"tasks":[node("WP-A",["WP-B"]),node("WP-B",["WP-A"])]}
  with self.assertRaises(ValueError): derive_execution_waves(graph)


class TeamExecutionTests(unittest.TestCase):
 def registry(self):
  return {"schema_version":"1.4","authorization":{"approved":True,"approved_by":"project-owner",
   "branch_policy":"Team workspaces remain detached and branchless; only the Senior Engineer may create temporary validation branches and pull requests targeting main."},
   "teams":[{"team_id":"team-01-app-ux","task_id_prefixes":["WP-APP-"]},
    {"team_id":"team-02-ai-compute","task_id_prefixes":["WP-MODEL-"]},
    {"team_id":"team-03-platform","task_id_prefixes":["WP-ORDER-"]},
    {"team_id":"team-04-blockchain-financial","task_id_prefixes":["WP-CHAIN-"]}],
   "execution_policy":{"max_concurrent_tasks":4,"max_active_tasks_per_team":None,
    "default_scheduling_mode":"sequential_default","parallel_scheduling_mode":"controlled_parallel",
    "allow_multiple_active_batches":True,"require_same_execution_wave":True,"require_same_base_main_sha_per_batch":True,
    "workspace_mode":"github_api_snapshot","workspace_provider":"github_connector","candidate_transport":"github_git_database_api",
    "require_pinned_commit_reads":True,"require_candidate_parent_equals_base":True,"local_worktree_required":False,
    "main_target_branch":"main","team_branch_creation_allowed":False,
    "team_pull_requests_allowed":False,"require_disjoint_claimed_paths":True,"require_unique_contract_owners":True,
    "require_disjoint_exclusive_resources":True,
    "shared_paths_serialized":["Production/Development/dependency-graph.json","Production/Development/base-documents","Production/Development/team-readiness-history.md","Production/Development/github-api-snapshot-execution.md"]},
   "coordinator_integration":{"enabled":True,"coordinator_role":"senior-engineer","coordinator_instances":4,
    "coordinator_assignment":"one_active_task_per_slot_dynamic_team_independent","validation_branch_prefix":"senior-validation/",
    "target_branch":"main","max_open_task_validation_prs":4,"max_open_control_plane_prs":1,"max_concurrent_main_merges":1,
    "require_distinct_task_ids":True,"require_one_graph_wave":True,"require_unique_task_pr":True,"require_disjoint_pr_changed_paths":True,
    "task_status_update_scope":"exact_own_task_only","shared_graph_updates":"serialized_control_plane_only",
    "control_plane_prs_exclusive":True,"global_admission_lock":"short_cas_only","per_task_lease":True,
    "merge_method":"squash","require_successful_ci":True,"require_current_main_base":True,
    "delete_validation_branch_after_merge":True,"bootstrap_enabled":True,
    "bootstrap_branch_prefix":"senior-validation/bootstrap/","bootstrap_target_branch":"main","bootstrap_merge_method":"squash",
    "governance_changes_enabled":True,"governance_branch_prefix":"senior-validation/governance/"}}
 def entry(self,tid,team_id,path,status="in_progress",base="a"*40,batch="BATCH-20261201-001"):
  task=node(tid,status=status)
  te={"team_id":team_id,"execution_batch_id":batch,"workspace_id":tid+"-WORKSPACE",
   "workspace_mode":"github_api_snapshot","workspace_provider":"github_connector","snapshot_commit_sha":base,
   "snapshot_tree_sha":"f"*40,"snapshot_captured_at":"2026-11-30T00:00:00Z","candidate_transport":"github_git_database_api",
   "base_main_sha":base,"main_target_branch":"main",
   "branch_created":False,"branch_name":None,"claimed_paths":[path],"owned_contract_ids":[],
   "consumed_contract_ids":[],"exclusive_resource_claims":[],"patch_commit_sha":None,"candidate_parent_sha":None,"candidate_tree_sha":None,
   "main_integration_commit_sha":None,"integration_status":"not_ready"}
  record={"schema_version":"1.3","task_id":tid,"graph_status":status,"source_baseline":{"main_commit_sha":base},
   "execution_plan":{"wave_id":"WAVE-001","scheduling_mode":"controlled_parallel","parallelism_authorized":True,
    "parallelism_reason":"Owner-authorized batch with collision checks.",
    "parallelism_evidence":["Production/Development/main-only-integration-protocol.md"],"team_execution":te},
   "prerequisite_reviews":[]}
  return task,record
 def validate_entries(self,entries,write_manifest=True,legacy_snapshot_manifest=False):
  tasks=[x[0] for x in entries]
  try: order_by_id,_=derive_execution_waves({"tasks":tasks})
  except ValueError: order_by_id={}
  active_items=[(task,record) for task,record in entries if task.get("status")=="in_progress"]
  refs=[]
  for task,record in active_items:
   te=record["execution_plan"]["team_execution"]
   team_number=re.search(r"team-(\d{2})-",te["team_id"]).group(1)
   order=(order_by_id.get(task["id"]) or {}).get("topological_order",1)
   refs.append(f'{task["id"]} (Team {team_number}, order {order}, Batch {te["execution_batch_id"]}, immutable Base {te["base_main_sha"]})')
  generated_reason="Owner-authorized controlled parallel execution: "+"; ".join(refs)
  for _,record in entries:
   if record.get("execution_plan",{}).get("parallelism_reason")=="Owner-authorized batch with collision checks.":
    record["execution_plan"]["parallelism_reason"]=generated_reason
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); p=root/"Production"/"Development"/"team-registry.json"
   p.parent.mkdir(parents=True);p.write_text(json.dumps(self.registry()),encoding="utf-8")
   tasks=[x[0] for x in entries]; records=[(x[0]["id"],x[0],x[1]) for x in entries]
   active=[x for x in records if x[1]["status"]=="in_progress"]
   history_path=p.parent/"team-readiness-history.md"
   if write_manifest:
    groups={}
    for task,record in entries:
     te=record["execution_plan"]["team_execution"]
     groups.setdefault(te["execution_batch_id"],[]).append((task["id"],te["team_id"],te["base_main_sha"]))
    history=[]
    for batch_id,items in groups.items():
     history.extend([f"## 2026-12-01T00:00:00Z — {batch_id} — NEW_BATCH",""])
     if legacy_snapshot_manifest:
      history.extend(["### Immutable GitHub API Snapshot","JSON:",json.dumps({"snapshot_commit_sha":items[0][2],"base_main_sha":items[0][2]}),"END-JSON"])
     else:
      history.append(f"- Base SHA: `{items[0][2]}`")
     history.extend(f"- Selected Task: `{task_id}`, Team `{team_id}`, topological order 1, Wave WAVE-001." for task_id,team_id,_ in items)
     history.append("")
    history_path.write_text("\n".join(history),encoding="utf-8")
   else:
    history_path.write_text("",encoding="utf-8")
   return {f.code for f in validate_team_execution(root,tasks,active,records)}
 def test_four_different_teams_with_disjoint_claims_pass(self):
  entries=[self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/main.py"),
   self.entry("WP-MODEL-001","team-02-ai-compute","Production/Development/src/ai/engine.py"),
   self.entry("WP-ORDER-001","team-03-platform","Production/Development/src/platform/orders.py"),
   self.entry("WP-CHAIN-001","team-04-blockchain-financial","Production/Development/src/chain/core.py")]
  self.assertEqual(set(),self.validate_entries(entries))
 def test_same_team_can_run_multiple_tasks_in_separate_batches(self):
  entries=[self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py",
    batch="BATCH-20261201-001",base="a"*40),
   self.entry("WP-APP-002","team-01-app-ux","Production/Development/src/app/b.py",
    batch="BATCH-20261201-002",base="b"*40)]
  self.assertEqual(set(),self.validate_entries(entries))

 def test_same_team_can_run_multiple_tasks_in_one_batch(self):
  entries=[self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py",
    batch="BATCH-20261201-001",base="a"*40),
   self.entry("WP-APP-002","team-01-app-ux","Production/Development/src/app/b.py",
    batch="BATCH-20261201-001",base="a"*40)]
  self.assertEqual(set(),self.validate_entries(entries))

 def test_four_tasks_from_one_team_are_allowed_by_global_cap(self):
  entries=[self.entry(f"WP-APP-00{i}","team-01-app-ux",f"Production/Development/src/app/{i}.py",
    batch=f"BATCH-20261201-00{i}",base=hex(i+9)[2:]*40) for i in range(1,5)]
  self.assertEqual(set(),self.validate_entries(entries))

 def test_fifth_active_task_is_rejected_by_global_cap_even_for_same_team(self):
  entries=[self.entry(f"WP-APP-00{i}","team-01-app-ux",f"Production/Development/src/app/{i}.py",
    batch=f"BATCH-20261201-00{i}",base=hex(i+9)[2:]*40) for i in range(1,6)]
  self.assertIn("TEAM_ACTIVE_TASK_LIMIT",self.validate_entries(entries))

 def test_same_team_parallel_tasks_with_overlapping_paths_are_rejected(self):
  entries=[self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/shared"),
   self.entry("WP-APP-002","team-01-app-ux","Production/Development/src/app/shared/view.py",
    batch="BATCH-20261201-002")]
  self.assertIn("TEAM_PATH_COLLISION",self.validate_entries(entries))

 def test_same_team_parallel_tasks_must_share_one_graph_wave(self):
  entries=[self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py",
    batch="BATCH-20261201-001"),
   self.entry("WP-APP-002","team-01-app-ux","Production/Development/src/app/b.py",
    batch="BATCH-20261201-002")]
  entries[1][1]["execution_plan"]["wave_id"]="WAVE-002"
  self.assertIn("TEAM_WAVE_MISMATCH",self.validate_entries(entries))
 def test_overlapping_paths_are_rejected(self):
  entries=[self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/shared"),
   self.entry("WP-MODEL-001","team-02-ai-compute","Production/Development/src/shared/model.py")]
  self.assertIn("TEAM_PATH_COLLISION",self.validate_entries(entries))
 def test_parallel_tasks_still_require_explicit_controlled_authorization(self):
  e1=self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py",batch="BATCH-20261201-001")
  e2=self.entry("WP-MODEL-001","team-02-ai-compute","Production/Development/src/ai/b.py",batch="BATCH-20261201-002")
  e2[1]["execution_plan"]["scheduling_mode"]="sequential_default"
  e2[1]["execution_plan"]["parallelism_authorized"]=False
  e2[1]["execution_plan"]["parallelism_evidence"]=[]
  self.assertIn("TEAM_PARALLELISM_NOT_AUTHORIZED",self.validate_entries([e1,e2]))

 def test_parallelism_reason_rejects_wrong_team_for_task_reference(self):
  e1=self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py",batch="BATCH-20261201-001",base="a"*40)
  e2=self.entry("WP-MODEL-001","team-02-ai-compute","Production/Development/src/ai/b.py",batch="BATCH-20261201-002",base="b"*40)
  e1[1]["execution_plan"]["parallelism_reason"]="WP-APP-001 (Team 02, order 1, Batch BATCH-20261201-001, immutable Base "+"a"*40+"); WP-MODEL-001 (Team 02, order 2, Batch BATCH-20261201-002, immutable Base "+"b"*40+")"
  self.assertIn("PARALLELISM_REASON_TEAM_MISMATCH",self.validate_entries([e1,e2]))

 def test_parallelism_reason_rejects_duplicate_or_missing_active_task(self):
  e1=self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py",batch="BATCH-20261201-001",base="a"*40)
  e2=self.entry("WP-MODEL-001","team-02-ai-compute","Production/Development/src/ai/b.py",batch="BATCH-20261201-002",base="b"*40)
  e1[1]["execution_plan"]["parallelism_reason"]="WP-APP-001 (Team 01, order 1, Batch BATCH-20261201-001, immutable Base "+"a"*40+"); WP-APP-001 (Team 01, order 1, Batch BATCH-20261201-001, immutable Base "+"a"*40+")"
  self.assertIn("PARALLELISM_REASON_ACTIVE_SET_MISMATCH",self.validate_entries([e1,e2]))

 def test_shared_serialized_paths_are_protected(self):
  e=[self.entry("WP-APP-001","team-01-app-ux","Production/Development/base-documents/project-mapping-engineer/task-reports.md")]
  self.assertIn("PROTECTED_TEAM_PATH",self.validate_entries(e))

 def test_github_api_snapshot_workspace_is_accepted(self):
  e=self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py")
  self.assertEqual(set(),self.validate_entries([e]))
 def test_detached_worktree_mode_is_rejected_by_chatgpt_api_policy(self):
  e=self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py")
  e[1]["execution_plan"]["team_execution"]["workspace_mode"]="detached_worktree"
  self.assertIn("TEAM_BRANCH_POLICY_VIOLATION",self.validate_entries([e]))
 def test_snapshot_must_be_pinned_to_task_base(self):
  e=self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py")
  e[1]["execution_plan"]["team_execution"]["snapshot_commit_sha"]="b"*40
  self.assertIn("TEAM_SNAPSHOT_BASE_MISMATCH",self.validate_entries([e]))
 def test_snapshot_tree_sha_must_be_valid(self):
  e=self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py")
  e[1]["execution_plan"]["team_execution"]["snapshot_tree_sha"]="not-a-sha"
  self.assertIn("TEAM_SNAPSHOT_TREE_SHA_INVALID",self.validate_entries([e]))
 def test_snapshot_timestamp_requires_timezone(self):
  e=self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py")
  e[1]["execution_plan"]["team_execution"]["snapshot_captured_at"]="2026-11-30T00:00:00"
  self.assertIn("TEAM_SNAPSHOT_TIME_INVALID",self.validate_entries([e]))
 def test_candidate_parent_must_equal_snapshot_base(self):
  e=self.schema14(self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py"))
  e[1]["execution_plan"]["team_execution"]["candidate_parent_sha"]="c"*40
  self.assertIn("TEAM_CANDIDATE_PARENT_BASE_MISMATCH",self.validate_entries([e]))
 def test_active_specialist_work_log_is_claimable(self):
  e=self.entry("WP-APP-001","team-01-app-ux","Production/Development/Tasks/WP-APP-001/execution-engineer/work-log.md")
  e[1]["agent_reviews"]=[{"role_id":"execution-engineer","state":"active","normal_activation_count":1,"execution_mode":"same_assistant_sequential_role_scoped_pass"}]
  self.assertNotIn("PROTECTED_TEAM_TASK_PATH",self.validate_entries([e]))

 def test_queued_specialist_work_log_is_not_claimable(self):
  e=self.entry("WP-APP-001","team-01-app-ux","Production/Development/Tasks/WP-APP-001/execution-engineer/work-log.md")
  e[1]["agent_reviews"]=[{"role_id":"execution-engineer","state":"queued","normal_activation_count":0,"execution_mode":"not_run"}]
  self.assertIn("PROTECTED_TEAM_TASK_PATH",self.validate_entries([e]))

 def test_active_state_without_formal_activation_is_not_enough(self):
  e=self.entry("WP-APP-001","team-01-app-ux","Production/Development/Tasks/WP-APP-001/execution-engineer/work-log.md")
  e[1]["agent_reviews"]=[{"role_id":"execution-engineer","state":"active","normal_activation_count":0,"execution_mode":"not_run"}]
  self.assertIn("PROTECTED_TEAM_TASK_PATH",self.validate_entries([e]))

 def test_completed_role_cannot_start_new_work_log_without_pending_candidate(self):
  e=self.entry("WP-APP-001","team-01-app-ux","Production/Development/Tasks/WP-APP-001/execution-engineer/work-log.md")
  e[1]["agent_reviews"]=[{"role_id":"execution-engineer","state":"completed","normal_activation_count":1,"execution_mode":"same_assistant_sequential_role_scoped_pass"}]
  self.assertIn("PROTECTED_TEAM_TASK_PATH",self.validate_entries([e]))

 def test_completed_role_can_replay_only_its_recorded_pending_candidate(self):
  e=self.entry("WP-APP-001","team-01-app-ux","Production/Development/Tasks/WP-APP-001/execution-engineer/work-log.md")
  record=e[1]; record["schema_version"]="1.4"
  record["agent_reviews"]=[{"role_id":"execution-engineer","state":"completed","normal_activation_count":1,"execution_mode":"same_assistant_sequential_role_scoped_pass"}]
  te=record["execution_plan"]["team_execution"]
  te.update({"candidate_role_id":"execution-engineer","patch_commit_sha":"b"*40,"candidate_parent_sha":te["base_main_sha"],"candidate_tree_sha":"f"*40})
  self.assertNotIn("PROTECTED_TEAM_TASK_PATH",self.validate_entries([e]))

 def test_candidate_creation_requires_active_formal_role(self):
  active={"agent_reviews":[{"role_id":"execution-engineer","state":"active","normal_activation_count":1,"execution_mode":"independent_agent"}]}
  queued={"agent_reviews":[{"role_id":"execution-engineer","state":"queued","normal_activation_count":0,"execution_mode":"not_run"}]}
  self.assertEqual([],validate_candidate_role_activation(active,"execution-engineer"))
  self.assertIn("ROLE_NOT_ACTIVATED",{x.code for x in validate_candidate_role_activation(queued,"execution-engineer")})
 def test_unselected_or_control_task_path_is_rejected(self):
  e=self.entry("WP-APP-001","team-01-app-ux","Production/Development/Tasks/WP-APP-001/task-status.md")
  e[1]["agent_reviews"]=[{"role_id":"execution-engineer","state":"queued"}]
  self.assertIn("PROTECTED_TEAM_TASK_PATH",self.validate_entries([e]))


 def test_unselected_specialist_work_log_is_rejected(self):
  e=self.entry("WP-APP-001","team-01-app-ux","Production/Development/Tasks/WP-APP-001/qa-testing-engineer/work-log.md")
  e[1]["agent_reviews"]=[{"role_id":"execution-engineer","state":"queued"}]
  self.assertIn("PROTECTED_TEAM_TASK_PATH",self.validate_entries([e]))
 def test_branch_creation_is_rejected(self):
  e=[self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py")]
  e[0][1]["execution_plan"]["team_execution"]["branch_created"]=True
  self.assertIn("TEAM_BRANCH_POLICY_VIOLATION",self.validate_entries(e))
 def schema14(self,e,status="validation_pending",ci="pending",pr_state="open",pr_number=42):
  record=e[1]; record["schema_version"]="1.4"
  te=record["execution_plan"]["team_execution"]; te["integration_status"]=status; te["patch_commit_sha"]="b"*40; te["candidate_role_id"]="execution-engineer"; record["agent_reviews"]=[{"role_id":"execution-engineer","state":"active","normal_activation_count":1,"execution_mode":"same_assistant_sequential_role_scoped_pass"}]
  te["candidate_parent_sha"]=te["base_main_sha"]; te["candidate_tree_sha"]="f"*40
  te["coordinator_validation"]={"created_by_role":"senior-engineer","branch_name":"senior-validation/"+record["task_id"]+"/attempt-001",
   "base_branch":"main","pull_request_number":pr_number,"pull_request_url":f"https://github.com/example/white-p/pull/{pr_number}",
   "pull_request_state":pr_state,"head_sha":"d"*40,"base_sha":"e"*40,"ci_status":ci,"ci_run_id":None,"ci_url":None,
   "merge_commit_sha":None,"merged_at":None}
  if ci in {"passed","failed"}:
   te["coordinator_validation"]["ci_run_id"]="12345"
   te["coordinator_validation"]["ci_url"]="https://github.com/example/white-p/actions/runs/12345"
  return e
 def test_schema14_accepts_coordinator_owned_validation_pr(self):
  e=self.schema14(self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py"))
  self.assertEqual(set(),self.validate_entries([e]))
 def test_schema14_rejects_non_coordinator_branch_prefix(self):
  e=self.schema14(self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py"))
  e[1]["execution_plan"]["team_execution"]["coordinator_validation"]["branch_name"]="team-01/WP-APP-001"
  self.assertIn("INVALID_COORDINATOR_BRANCH",self.validate_entries([e]))
 def test_schema14_ready_for_integration_requires_successful_ci(self):
  e=self.schema14(self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py"),status="ready_for_integration",ci="failed")
  self.assertIn("COORDINATOR_READY_WITHOUT_CI",self.validate_entries([e]))
 def test_schema14_integrated_requires_merged_pr(self):
  e=self.schema14(self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py"),status="integrated",ci="passed",pr_state="open")
  te=e[1]["execution_plan"]["team_execution"]; te["main_integration_commit_sha"]="c"*40
  self.assertIn("COORDINATOR_INTEGRATION_WITHOUT_MERGE",self.validate_entries([e]))
 def test_schema14_merged_pr_sha_must_match_main_integration_sha(self):
  e=self.schema14(self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py"),status="integrated",ci="passed",pr_state="merged")
  te=e[1]["execution_plan"]["team_execution"]; cv=te["coordinator_validation"]
  te["main_integration_commit_sha"]="c"*40; cv["merge_commit_sha"]="d"*40; cv["merged_at"]="2026-11-30T10:00:00Z"
  self.assertIn("COORDINATOR_MERGE_SHA_MISMATCH",self.validate_entries([e]))
 def test_four_distinct_coordinator_validation_prs_may_be_open(self):
  specs=[
   ("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py"),
   ("WP-MODEL-001","team-02-ai-compute","Production/Development/src/ai/a.py"),
   ("WP-ORDER-001","team-03-platform","Production/Development/src/platform/orders.py"),
   ("WP-CHAIN-001","team-04-blockchain-financial","Production/Development/src/chain/core.py")]
  entries=[self.schema14(self.entry(tid,team,path),pr_number=40+i) for i,(tid,team,path) in enumerate(specs)]
  self.assertNotIn("COORDINATOR_OPEN_PR_LIMIT",{x.code for x in self.validate_entries(entries)})
 def test_fifth_coordinator_validation_pr_is_rejected(self):
  specs=[
   ("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py"),
   ("WP-APP-002","team-01-app-ux","Production/Development/src/app/b.py"),
   ("WP-APP-003","team-01-app-ux","Production/Development/src/app/c.py"),
   ("WP-APP-004","team-01-app-ux","Production/Development/src/app/d.py"),
   ("WP-APP-005","team-01-app-ux","Production/Development/src/app/e.py")]
  entries=[self.schema14(self.entry(tid,team,path),pr_number=50+i) for i,(tid,team,path) in enumerate(specs)]
  self.assertIn("COORDINATOR_OPEN_PR_LIMIT",{x.code for x in self.validate_entries(entries)})
 def test_duplicate_open_pr_number_is_rejected(self):
  a=self.schema14(self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py"),pr_number=50)
  b=self.schema14(self.entry("WP-MODEL-001","team-02-ai-compute","Production/Development/src/ai/a.py"),pr_number=50)
  self.assertIn("COORDINATOR_DUPLICATE_PR_NUMBER",{x.code for x in self.validate_entries([a,b])})
 def test_team_branch_policy_stays_restricted_when_coordinator_pr_is_open(self):
  e=self.schema14(self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py"))
  e[1]["execution_plan"]["team_execution"]["branch_created"]=True
  self.assertIn("TEAM_BRANCH_POLICY_VIOLATION",self.validate_entries([e]))
 def test_contract_owner_collision_is_rejected(self):
  es=[self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py"),
   self.entry("WP-MODEL-001","team-02-ai-compute","Production/Development/src/ai/b.py")]
  for _,r in es:r["execution_plan"]["team_execution"]["owned_contract_ids"]=["API-v1"]
  self.assertIn("ACTIVE_CONTRACT_OWNER_COLLISION",self.validate_entries(es))
 def test_exclusive_resource_collision_is_rejected(self):
  es=[self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py"),
   self.entry("WP-MODEL-001","team-02-ai-compute","Production/Development/src/ai/b.py")]
  for _,r in es:r["execution_plan"]["team_execution"]["exclusive_resource_claims"]=["GPU-0"]
  self.assertIn("ACTIVE_RESOURCE_COLLISION",self.validate_entries(es))
 def test_independent_batches_may_use_distinct_pinned_baselines(self):
  es=[self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py",base="a"*40,batch="BATCH-20261201-001"),
   self.entry("WP-MODEL-001","team-02-ai-compute","Production/Development/src/ai/b.py",base="b"*40,batch="BATCH-20261201-002")]
  self.assertEqual(set(),self.validate_entries(es))
 def test_tasks_in_one_batch_must_share_the_same_pinned_baseline(self):
  es=[self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py",base="a"*40,batch="BATCH-20261201-001"),
   self.entry("WP-MODEL-001","team-02-ai-compute","Production/Development/src/ai/b.py",base="b"*40,batch="BATCH-20261201-001")]
  self.assertIn("TEAM_BATCH_BASELINE_MISMATCH",self.validate_entries(es))
 def test_independent_batches_with_same_baseline_are_allowed(self):
  es=[self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/a.py",batch="BATCH-20261201-001"),
   self.entry("WP-MODEL-001","team-02-ai-compute","Production/Development/src/ai/b.py",batch="BATCH-20261201-002")]
  self.assertEqual(set(),self.validate_entries(es))
 def test_legacy_batch_manifest_uses_pinned_snapshot_json_base(self):
  e=self.entry("WP-MODEL-001","team-02-ai-compute","Production/Development/src/ai/model.py")
  self.assertEqual(set(),self.validate_entries([e],legacy_snapshot_manifest=True))
 def test_active_tasks_require_a_batch_manifest(self):
  e=self.entry("WP-MODEL-001","team-02-ai-compute","Production/Development/src/ai/model.py")
  self.assertIn("MISSING_BATCH_MANIFEST",self.validate_entries([e],write_manifest=False))
 def test_consumed_contract_requires_direct_validated_provider(self):
  p=self.entry("WP-APP-001","team-01-app-ux","Production/Development/src/app/api.py",status="done")
  pt=p[1]["execution_plan"]["team_execution"];pt["owned_contract_ids"]=["APP-API-v1"]
  pt["integration_status"]="integrated";pt["patch_commit_sha"]="b"*40;pt["main_integration_commit_sha"]="c"*40
  c=self.entry("WP-MODEL-001","team-02-ai-compute","Production/Development/src/ai/client.py")
  c[0]["depends_on"]=["WP-APP-001"]
  c[1]["prerequisite_reviews"]=[{"task_id":"WP-APP-001","classification":"contract_or_interface_dependency","validation_status":"validated",
   "rationale":"The consumer depends on the provider API.","evidence":["contract-evidence.md"]}]
  c[1]["execution_plan"]["team_execution"]["consumed_contract_ids"]=["APP-API-v1"]
  self.assertNotIn("UNKNOWN_CONSUMED_CONTRACT",self.validate_entries([p,c]))
 def test_unknown_consumed_contract_is_rejected(self):
  e=self.entry("WP-MODEL-001","team-02-ai-compute","Production/Development/src/ai/client.py")
  e[1]["execution_plan"]["team_execution"]["consumed_contract_ids"]=["MISSING"]
  self.assertIn("UNKNOWN_CONSUMED_CONTRACT",self.validate_entries([e]))

class Schema11TaskStatusTests(unittest.TestCase):
 def make_record(self):
  record=done_record(); record["schema_version"]="1.1"
  record["source_baseline"]={
   "source_path":"Production/task-decomposition/main-document.md","source_version":"not_versioned",
   "main_commit_sha":"1"*40,"source_blob_sha":"2"*40,"graph_blob_sha":"3"*40,
   "catalog_blob_sha":"4"*40,"captured_at":"2026-11-27T00:00:00Z"}
  positions,_=derive_execution_waves({"tasks":[node("WP-INIT-001",status="done")]})
  record["execution_plan"]={**positions["WP-INIT-001"],"scheduling_mode":"sequential_default",
   "parallelism_authorized":False,"parallelism_reason":"Serial task execution remains the default.",
   "parallelism_evidence":[]}
  record["requirement_change_register"]=[]
  record["affected_task_reconciliation"]=[]
  return record
 def test_schema11_requires_source_baseline_and_execution_plan(self):
  graph={"tasks":[node("WP-INIT-001",status="done")]}
  record=self.make_record(); record.pop("source_baseline"); record.pop("execution_plan")
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); (root/"output.md").write_text("output",encoding="utf-8"); write_status(root,record)
   errors={x.code for x in validate_with_repository_fixture(graph,root)}
  self.assertIn("MISSING_SOURCE_BASELINE",errors); self.assertIn("MISSING_EXECUTION_PLAN",errors)
 def test_schema11_rejects_incorrect_wave(self):
  graph={"tasks":[node("WP-INIT-001",status="done")]}
  record=self.make_record(); record["execution_plan"]["wave_id"]="WAVE-009"
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); (root/"output.md").write_text("output",encoding="utf-8"); write_status(root,record)
   errors={x.code for x in validate_with_repository_fixture(graph,root)}
  self.assertIn("EXECUTION_WAVE_MISMATCH",errors)
 def test_impact_mapping_requires_complete_task_reconciliation(self):
  graph={"tasks":[node("WP-INIT-001",status="done"),node("WP-INIT-002",["WP-INIT-001"],status="done")]}
  record=self.make_record()
  record["requirement_change_register"]=[{
   "change_id":"CHG-20261127-001","recorded_at":"2026-11-27T00:00:00Z",
   "source_version_before":"1.0","source_version_after":"1.1",
   "changed_requirement_ids":["REQ-001"],"change_summary":"A shared contract changed.",
   "reason":"Test fixture.","evidence":["change.md"],"affected_task_ids":["WP-INIT-002"],
   "recorded_by":"senior-engineer","status":"impact_mapped"}]
  record["affected_task_reconciliation"]=[{
   "change_id":"CHG-20261127-001","task_id":"WP-INIT-002","baseline_status":"done","current_status":"done",
   "impact_classification":"contract","decision":"re_review_required","review_status":"reviewed",
   "revalidation_status":"required","status_changed":False,"status_transition":None,
   "task_status_path_exists":False,"update_task_ids":[],"evidence":["change.md"],
   "reviewed_by":"senior-engineer","reviewed_at":"2026-11-27T00:00:00Z"}]
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); (root/"output.md").write_text("output",encoding="utf-8"); (root/"change.md").write_text("change",encoding="utf-8"); write_status(root,record)
   errors={x.code for x in validate_with_repository_fixture(graph,root)}
  self.assertNotIn("RECONCILIATION_SET_MISMATCH",errors)
  self.assertNotIn("REVIEWED_RECONCILIATION_WITHOUT_EVIDENCE",errors)
 def test_changed_status_requires_explicit_evidence(self):
  graph={"tasks":[node("WP-INIT-001",status="done"),node("WP-INIT-002",["WP-INIT-001"],status="blocked")]}
  record=self.make_record()
  record["requirement_change_register"]=[{
   "change_id":"CHG-20261127-001","recorded_at":"2026-11-27T00:00:00Z",
   "source_version_before":"1.0","source_version_after":"1.1",
   "changed_requirement_ids":["REQ-001"],"change_summary":"A shared contract changed.",
   "reason":"Test fixture.","evidence":["change.md"],"affected_task_ids":["WP-INIT-002"],
   "recorded_by":"senior-engineer","status":"impact_mapped"}]
  record["affected_task_reconciliation"]=[{
   "change_id":"CHG-20261127-001","task_id":"WP-INIT-002","baseline_status":"done","current_status":"blocked",
   "impact_classification":"contract","decision":"blocked","review_status":"pending",
   "revalidation_status":"required","status_changed":True,"status_transition":None,
   "task_status_path_exists":False,"update_task_ids":[],"evidence":[],
   "reviewed_by":"senior-engineer","reviewed_at":"2026-11-27T00:00:00Z"}]
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); (root/"output.md").write_text("output",encoding="utf-8"); (root/"change.md").write_text("change",encoding="utf-8"); write_status(root,record)
   errors={x.code for x in validate_with_repository_fixture(graph,root)}
  self.assertIn("INCOMPLETE_RECONCILIATION_TRANSITION",errors)

class Schema12ProjectParityTests(unittest.TestCase):
 def make_fixture(self,root,task_id="WP-NEW-001",dependencies=None):
  root.mkdir(parents=True,exist_ok=True)
  prompt=root/"Production"/"Development"/"agents"/"senior-engineer.md"
  prompt.parent.mkdir(parents=True,exist_ok=True)
  definitions={}
  prompt_lines=["# Senior Engineer","## Canonical fixed-parameter registry"]
  for role in ROLE_IDS:
   prompt_lines.append(f"### {role}")
   definitions[role]=[]
   for pid in FIXED_PARAMETER_IDS[role]:
    check=f"Exact canonical check text for {pid}."
    definitions[role].append((pid,check))
    prompt_lines.append(f"- {pid} — {check}")
  prompt.write_text("\n".join(prompt_lines)+"\n",encoding="utf-8")
  (root/"source.md").write_text("Approved source input.",encoding="utf-8")
  graph={"tasks":[*[node(dep,status="not_started") for dep in (dependencies or [])],node(task_id,dependencies or [],"in_progress")]}
  positions,_=derive_execution_waves(graph)
  parameter_reviews=[]
  markdown_rows=[]
  for role in ROLE_IDS:
   for pid,check in definitions[role]:
    parameter_reviews.append({
     "role_id":role,"parameter_id":pid,"group":"fixed","check":check,
     "expected_result":f"Expected result for {pid}.",
     "evidence_required":f"Evidence required for {pid}.",
     "status":"pending","evidence":[],"rationale":None
    })
    markdown_rows.append(f"| {pid} | 1 | {check} | Expected | Evidence | pending |")
  record={
   "schema_version":"1.2","task_id":task_id,"graph_status":"in_progress",
   "source_baseline":{
    "source_path":"source.md","source_version":"1.0","main_commit_sha":"1"*40,
    "source_blob_sha":"2"*40,"graph_blob_sha":"3"*40,"catalog_blob_sha":"4"*40,
    "captured_at":"2026-11-27T10:00:00Z"
   },
   "execution_plan":{
    **positions[task_id],"scheduling_mode":"sequential_default",
    "parallelism_authorized":False,"parallelism_reason":"One active task is the default.",
    "parallelism_evidence":[]
   },
   "task_definition":{
    "title":"Schema 1.2 fixture task","section":"Test workstream","source_task_id":None,"source_change_operation":None,
    "affected_task_ids":[],"description":"A complete fixture task definition.",
    "implementation_focus":"Validate schema 1.2 execution records.",
    "inputs":[{
     "input_id":"IN-001","description":"Approved source input.",
     "source_refs":["source.md"],"provider_task_ids":[],
     "required_artifact":"The approved source document.",
     "availability":"available","evidence":[],"notes":"No assumptions."
    }],
    "outputs":[{
     "output_id":"OUT-001","description":"A future output for this task.",
     "output_type":"document","expected_path":"output.md",
     "acceptance_criteria_ids":["ACC-001"],"status":"pending",
     "actual_paths":[],"evidence":[],"not_applicable_reason":None
    }],
    "start_condition":"The graph prerequisites are reviewed and satisfied.",
    "acceptance_summary":"The task output is produced and verified.",
    "status_label_fa":"در حال انجام","notes":[]
   },
   "expected_output_paths":["output.md"],"prerequisite_reviews":[],
   "acceptance_criteria":[{
    "id":"ACC-001","description":"Create a real output.",
    "expected_result":"output.md exists and is reviewed.",
    "verification_method":"Inspect the actual file and recorded evidence.",
    "status":"pending","evidence":[],"rationale":None
   }],
   "actual_output_paths":[],"evidence":[],"execution_history":[],
   "execution_summary":{
    "attempt_count":0,"failed_attempt_count":0,"last_attempt_id":None,
    "last_attempt_result":None,"changed_files":[],"related_commits":[],
    "tests_passed":[],"tests_failed":[],"blocked_reason":None,"reopened_reason":None
   },
   "agent_reviews":[{
    "role_id":role,"state":"not_scheduled","normal_activation_count":0,
    "execution_mode":"not_run","work_log_path":f"Production/Development/Tasks/{task_id}/{role}/work-log.md",
    "base_document_destination":"Production/Development/base-documents/project-mapping-engineer",
    "fixed_parameter_ids":[],"task_specific_parameter_ids":[],"not_applicable_reason":None
   } for role in ROLE_IDS],
   "parameter_reviews":parameter_reviews,"consultations":[],
   "requirement_change_register":[],"affected_task_reconciliation":[],
   "edge_change_log":[],
   "contract_revalidation":{
    "state":"not_required","triggering_contracts":[],"affected_task_ids":[],
    "reason":None,"evidence":[]
   },
   "blocked_reason":None,"deferral":None
  }
  fence=chr(96)*3
  lines=["# Task Status",*markdown_rows,STATUS_START,fence+"json",json.dumps(record,ensure_ascii=False,indent=2),fence,STATUS_END]
  folder=root/"Production"/"Development"/"Tasks"/task_id
  folder.mkdir(parents=True,exist_ok=True)
  (folder/"task-status.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
  return graph,record,folder/"task-status.md",definitions

 def save_fixture_status(self,root,record,definitions):
  markdown_rows=[]
  for role in ROLE_IDS:
   for pid,check in definitions[role]:
    markdown_rows.append(f"| {pid} | 1 | {check} | Expected | Evidence | pending |")
  fence=chr(96)*3
  lines=["# Task Status",*markdown_rows,STATUS_START,fence+"json",json.dumps(record,ensure_ascii=False,indent=2),fence,STATUS_END]
  folder=root/"Production"/"Development"/"Tasks"/record["task_id"]
  folder.mkdir(parents=True,exist_ok=True)
  (folder/"task-status.md").write_text("\n".join(lines)+"\n",encoding="utf-8")

 def test_schema12_complete_project_contract_passes(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,record,status_path,_=self.make_fixture(root)
   self.assertEqual(validate_with_repository_fixture(graph,root),[])

 def test_schema12_requires_complete_task_inputs_and_outputs(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,record,status_path,definitions=self.make_fixture(root)
   record["task_definition"]["inputs"]=[]
   self.save_fixture_status(root,record,definitions)
   errors={x.code for x in validate_with_repository_fixture(graph,root)}
   self.assertIn("MISSING_TASK_INPUTS",errors)

 def test_schema12_requires_all_81_exact_parameter_checks(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,record,status_path,definitions=self.make_fixture(root)
   record["parameter_reviews"].pop()
   self.save_fixture_status(root,record,definitions)
   errors={x.code for x in validate_with_repository_fixture(graph,root)}
   self.assertIn("FIXED_PARAMETER_SET_MISMATCH",errors)

 def test_schema12_requires_attempt_summary_to_be_derived(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,record,status_path,definitions=self.make_fixture(root)
   record["execution_history"]=[{
    "attempt_id":"WP-NEW-001-A001","started_at":"2026-11-27T10:00:00Z",
    "ended_at":"2026-11-27T10:01:00Z","result":"partial",
    "summary":"An attempt is pending verification.","changed_files":["output.md"],
    "commit_sha":None,"commit_sha_reason":"The attempt has not been committed.",
    "related_commits":[],"tests":[{
     "name":"Exact quality command","command":"python -m unittest discover -s tests -v",
     "result":"pending","environment":"CI","run_id":None,"url":None,
     "note":"The workflow result has not been observed."
    }],
    "failure_details":None,"blocked_reason":None,"reopened_reason":None,
    "contract_changes":[],"follow_up":"Record the CI result.",
    "device_and_host_details_redacted":"Not applicable.",
    "model_revision_and_sha256":"Not applicable.",
    "pre_upgrade_post_upgrade_snapshot":"Not applicable."
   }]
   record["execution_summary"].update({
    "attempt_count":1,"last_attempt_id":"WP-NEW-001-A001",
    "last_attempt_result":"partial","changed_files":["output.md"]
   })
   self.save_fixture_status(root,record,definitions)
   self.assertEqual(validate_with_repository_fixture(graph,root),[])
   record["execution_summary"]["changed_files"]=[]
   self.save_fixture_status(root,record,definitions)
   errors={x.code for x in validate_with_repository_fixture(graph,root)}
   self.assertIn("EXECUTION_SUMMARY_DERIVATION_MISMATCH",errors)

 def test_schema12_requires_validated_edges_before_in_progress(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,record,status_path,definitions=self.make_fixture(root,dependencies=["WP-PRE-001"])
   graph=graph
   positions,_=derive_execution_waves(graph)
   record["execution_plan"].update(positions["WP-NEW-001"])
   record["prerequisite_reviews"]=[{
    "task_id":"WP-PRE-001","classification":"hard_dependency",
    "validation_status":"unreviewed","rationale":"The required artifact has not yet been inspected.",
    "evidence":[],"edge_type":"blocks","observed_predecessor_status":"not_started",
    "required_artifact":"Approved shared contract.","consumer_reason":"The task consumes this contract.",
    "reviewed_by":"senior-engineer","reviewed_at":"2026-11-27T10:00:00Z"
   }]
   self.save_fixture_status(root,record,definitions)
   errors={x.code for x in validate_with_repository_fixture(graph,root)}
   self.assertIn("UNVALIDATED_PREREQUISITE_BEFORE_START",errors)

 def test_schema12_done_requires_latest_success_and_verified_outputs(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,record,status_path,definitions=self.make_fixture(root)
   graph["tasks"][0]["status"]="done"; record["graph_status"]="done"
   (root/"output.md").write_text("Verified deliverable.",encoding="utf-8")
   tests_dir=root/"tests"; tests_dir.mkdir(exist_ok=True)
   (tests_dir/"test_acceptance.py").write_text("def test_acceptance(): assert True\n",encoding="utf-8")
   record["task_definition"]["outputs"][0].update({
    "status":"verified","actual_paths":["output.md"],"evidence":["output.md"]
   })
   record["actual_output_paths"]=["output.md"]
   record["acceptance_criteria"][0].update({
    "status":"passed","evidence":["output.md","tests/test_acceptance.py"]
   })
   record["evidence"]=["output.md","tests/test_acceptance.py"]
   commit="a"*40
   record["execution_history"]=[{
    "attempt_id":"WP-NEW-001-A001","started_at":"2026-11-27T10:00:00Z",
    "ended_at":"2026-11-27T10:01:00Z","result":"succeeded",
    "summary":"Produced and verified the output.","changed_files":["output.md","tests/test_acceptance.py"],
    "commit_sha":commit,"commit_sha_reason":"The output is committed in the accepted revision.",
    "related_commits":[],"tests":[{
     "name":"Acceptance regression test","command":"python -m unittest tests.test_acceptance -v",
     "result":"passed","environment":"CI","run_id":123,
     "url":"https://github.com/example/repo/actions/runs/123","note":"Observed passing run."
    }],
    "failure_details":None,"blocked_reason":None,"reopened_reason":None,
    "contract_changes":[],"follow_up":"None.",
    "device_and_host_details_redacted":"Not applicable.",
    "model_revision_and_sha256":"Not applicable.",
    "pre_upgrade_post_upgrade_snapshot":"Not applicable."
   }]
   record["execution_summary"].update({
    "attempt_count":1,"failed_attempt_count":0,"last_attempt_id":"WP-NEW-001-A001",
    "last_attempt_result":"succeeded","changed_files":["output.md","tests/test_acceptance.py"],
    "related_commits":[commit],"tests_passed":["python -m unittest tests.test_acceptance -v"]
   })
   self.save_fixture_status(root,record,definitions)
   errors={x.code for x in validate_with_repository_fixture(graph,root)}
   self.assertEqual(errors,set())


  def promote_to_schema13(self,record):
   record["schema_version"]="1.3"
   record["task_definition"]["required_verification_gates"]=[{"gate_id":"GATE-001","kind":"unit","description":"Unit regression suite.","ci_required":False}]
   return record

  def seal_attempt_history(self,record):
   previous=None
   for attempt in record["execution_history"]:
    attempt["previous_attempt_hash"]=previous
    payload={key:value for key,value in attempt.items() if key!="attempt_hash"}
    canonical=json.dumps(payload,ensure_ascii=False,sort_keys=True,separators=(",",":"))
    digest=hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    attempt["attempt_hash"]=digest; previous=digest

  def sample_attempt(self,result="partial",started="2026-11-27T10:00:00Z",ended="2026-11-27T10:01:00Z",tests=None):
   return {"attempt_id":"WP-NEW-001-A001","started_at":started,"ended_at":ended,"result":result,
    "summary":"Recorded an auditable execution attempt.","changed_files":[],"commit_sha":None,
    "commit_sha_reason":"No source commit was created in this attempt.","related_commits":[],"tests":tests or [],
    "failure_details":None,"blocked_reason":None,"reopened_reason":None,"contract_changes":[],"follow_up":"Continue after verification.",
    "device_and_host_details_redacted":"Not applicable.","model_revision_and_sha256":"Not applicable.","pre_upgrade_post_upgrade_snapshot":"Not applicable."}

  def test_schema13_requires_explicit_verification_gate_contract(self):
   with tempfile.TemporaryDirectory() as td:
    root=Path(td); graph,record,_,definitions=self.make_fixture(root)
    self.promote_to_schema13(record); record["task_definition"].pop("required_verification_gates")
    self.save_fixture_status(root,record,definitions)
    errors={x.code for x in validate_with_repository_fixture(graph,root)}
    self.assertIn("MISSING_REQUIRED_VERIFICATION_GATES",errors)

  def test_schema13_attempt_hash_chain_detects_record_tampering(self):
   with tempfile.TemporaryDirectory() as td:
    root=Path(td); graph,record,_,definitions=self.make_fixture(root); self.promote_to_schema13(record)
    record["execution_history"]=[self.sample_attempt()]
    record["execution_summary"].update({"attempt_count":1,"failed_attempt_count":0,"last_attempt_id":"WP-NEW-001-A001",
     "last_attempt_result":"partial","changed_files":[],"related_commits":[],"tests_passed":[],"tests_failed":[],"blocked_reason":None,"reopened_reason":None})
    self.seal_attempt_history(record); self.save_fixture_status(root,record,definitions)
    self.assertEqual(validate_with_repository_fixture(graph,root),[])
    record["execution_history"][0]["summary"]="Silently rewritten historical attempt."
    self.save_fixture_status(root,record,definitions)
    errors={x.code for x in validate_with_repository_fixture(graph,root)}
    self.assertIn("ATTEMPT_HASH_MISMATCH",errors)

  def test_schema13_attempt_history_must_be_chronological(self):
   with tempfile.TemporaryDirectory() as td:
    root=Path(td); graph,record,_,definitions=self.make_fixture(root); self.promote_to_schema13(record)
    first=self.sample_attempt(); second=self.sample_attempt(started="2026-11-27T09:59:00Z",ended="2026-11-27T10:02:00Z")
    second["attempt_id"]="WP-NEW-001-A002"; record["execution_history"]=[first,second]
    record["execution_summary"].update({"attempt_count":2,"failed_attempt_count":0,"last_attempt_id":"WP-NEW-001-A002",
     "last_attempt_result":"partial","changed_files":[],"related_commits":[],"tests_passed":[],"tests_failed":[],"blocked_reason":None,"reopened_reason":None})
    self.seal_attempt_history(record); self.save_fixture_status(root,record,definitions)
    errors={x.code for x in validate_with_repository_fixture(graph,root)}
    self.assertIn("ATTEMPT_HISTORY_NOT_CHRONOLOGICAL",errors)

  def test_schema13_data_provider_must_be_a_real_nonsequencing_prerequisite(self):
   with tempfile.TemporaryDirectory() as td:
    root=Path(td); graph,record,_,definitions=self.make_fixture(root,dependencies=["WP-PRE-001"])
    graph["tasks"][0]["status"]="done"; self.promote_to_schema13(record)
    record["prerequisite_reviews"]=[{"task_id":"WP-PRE-001","classification":"sequencing_only","validation_status":"validated",
     "rationale":"The predecessor is retained only for order.","evidence":["source.md"],"edge_type":"blocks",
     "observed_predecessor_status":"done","required_artifact":"No artifact is consumed.","consumer_reason":"Not consumed.",
     "reviewed_by":"senior-engineer","reviewed_at":"2026-11-27T10:00:00Z"}]
    record["task_definition"]["inputs"][0]["provider_task_ids"]=["WP-PRE-001"]
    record["task_definition"]["inputs"][0]["availability"]="available"
    self.save_fixture_status(root,record,definitions)
    errors={x.code for x in validate_with_repository_fixture(graph,root)}
    self.assertIn("INPUT_PROVIDER_IS_SEQUENCING_ONLY",errors)

  def test_schema13_provider_must_be_direct_prerequisite(self):
   with tempfile.TemporaryDirectory() as td:
    root=Path(td); graph,record,_,definitions=self.make_fixture(root); self.promote_to_schema13(record)
    record["task_definition"]["inputs"][0]["provider_task_ids"]=["WP-UNLINKED-001"]
    self.save_fixture_status(root,record,definitions)
    errors={x.code for x in validate_with_repository_fixture(graph,root)}
    self.assertIn("INPUT_PROVIDER_NOT_DIRECT_PREREQUISITE",errors)

  def test_schema13_ci_required_gate_needs_exact_run_evidence(self):
   with tempfile.TemporaryDirectory() as td:
    root=Path(td); graph,record,_,definitions=self.make_fixture(root); self.promote_to_schema13(record)
    record["task_definition"]["required_verification_gates"][0]["ci_required"]=True
    test={"name":"Unit CI","command":"python -m unittest -v","result":"passed","environment":"local",
     "run_id":None,"url":None,"note":"Local run only.","gate_id":"GATE-001","kind":"unit"}
    record["execution_history"]=[self.sample_attempt(tests=[test])]
    record["execution_summary"].update({"attempt_count":1,"failed_attempt_count":0,"last_attempt_id":"WP-NEW-001-A001",
     "last_attempt_result":"partial","changed_files":[],"related_commits":[],"tests_passed":["python -m unittest -v"],"tests_failed":[],
     "blocked_reason":None,"reopened_reason":None})
    self.seal_attempt_history(record); self.save_fixture_status(root,record,definitions)
    errors={x.code for x in validate_with_repository_fixture(graph,root)}
    self.assertIn("CI_GATE_WITHOUT_RUN_EVIDENCE",errors)

  def test_schema12_task_title_must_match_catalog(self):
   with tempfile.TemporaryDirectory() as td:
    root=Path(td); graph,record,status_path,definitions=self.make_fixture(root)
    write_minimal_repository_contract(root,graph)
    record["task_definition"]["title"]="A drifted task title."
    self.save_fixture_status(root,record,definitions)
    errors={x.code for x in validate_graph(graph,root)}
   self.assertIn("TASK_TITLE_CATALOG_MISMATCH",errors)

class PlanningArtifactContractTests(unittest.TestCase):
 def make_fixture(self,root):
  dev=root/"Production"/"Development"; breakdown=dev/"execution-work-breakdown"
  breakdown.mkdir(parents=True,exist_ok=True); (dev/"Tasks").mkdir(parents=True,exist_ok=True)
  graph={"tasks":[node("WP-INIT-003"),node("WP-PRE-001"),
   node("WP-AREA-007",["WP-PRE-001","WP-INIT-003"]),node("WP-GROUP-002",["WP-AREA-007"])]}
  catalog=["# Fixture catalog","## WP-INIT-003 — Execution decomposition baseline",
   "## WP-PRE-001 — Architecture baseline","### WP-GROUP-002 — Intermediate parent package",
   "### WP-AREA-007 — Execution child task","","## Execution-level work breakdown files",
   "| File | Scope | Parent packages | New tasks |","|---|---|---:|---:|",
   "| [part-one.md](execution-work-breakdown/part-one.md) | Fixture | 1 | 1 |","",
   "## Parent-to-execution-child roll-up register","| Parent | Children | Count |","|---|---|---:|",
   "| WP-GROUP-002 | WP-AREA-007 | 1 |",""]
  (dev/"task-catalog.md").write_text("\n".join(catalog),encoding="utf-8")
  queue_path=dev/"deferred-final-queue.json"
  queue_path.write_text(json.dumps({"schema_version":"1.0","policy":{"purpose":"Test fixture final-stage queue.","rules":["Only deferred_final tasks appear in the queue."]},"queue":[]},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
  doc="""# Fixture

## WP-GROUP-002 — Intermediate parent package

### WP-AREA-007 — Execution child task

- **Type:** architecture.
- **Parent work package:** WP-GROUP-002
- **Direct prerequisites:** WP-PRE-001, WP-INIT-003. Parent membership is a roll-up relation, not a child prerequisite.
- **Required output:** A verifiable child deliverable.
"""
  (breakdown/"part-one.md").write_text(doc,encoding="utf-8")
  return graph,dev/"task-catalog.md",breakdown/"part-one.md"

 def codes(self,root,graph):
  found=[]
  validate_repository_planning_contract(root,{x["id"]:x for x in graph["tasks"]},found)
  return {x.code for x in found}

 def test_complete_contract_passes(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,_,_=self.make_fixture(root)
   self.assertEqual(self.codes(root,graph),set())

 def test_graph_task_must_exist_in_catalog(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,catalog,_=self.make_fixture(root)
   catalog.write_text(catalog.read_text(encoding="utf-8").replace("### WP-AREA-007 — Execution child task\n",""),encoding="utf-8")
   self.assertIn("GRAPH_TASK_MISSING_FROM_CATALOG",self.codes(root,graph))

 def test_child_prerequisites_must_equal_graph(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,_,_=self.make_fixture(root); graph["tasks"][2]["depends_on"]=["WP-INIT-003"]
   self.assertIn("BREAKDOWN_DEPENDENCY_MISMATCH",self.codes(root,graph))

 def test_parent_must_depend_on_every_child(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,_,_=self.make_fixture(root); graph["tasks"][3]["depends_on"]=[]
   self.assertIn("PARENT_ROLLUP_DEPENDENCY_MISSING",self.codes(root,graph))

 def test_parent_cannot_start_before_children_done(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,_,_=self.make_fixture(root); graph["tasks"][3]["status"]="in_progress"
   self.assertIn("PARENT_ROLLUP_BEFORE_CHILDREN_DONE",self.codes(root,graph))

 def test_child_title_must_match_catalog(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,_,doc=self.make_fixture(root)
   doc.write_text(doc.read_text(encoding="utf-8").replace("### WP-AREA-007 — Execution child task","### WP-AREA-007 — Renamed"),encoding="utf-8")
   self.assertIn("BREAKDOWN_TITLE_CATALOG_MISMATCH",self.codes(root,graph))

 def test_breakdown_manifest_must_list_every_file(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,_,doc=self.make_fixture(root)
   (doc.parent/"unlisted.md").write_text("# Extra",encoding="utf-8")
   self.assertIn("UNDECLARED_BREAKDOWN_FILE",self.codes(root,graph))

 def test_child_must_not_depend_on_group_parent(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,_,doc=self.make_fixture(root)
   graph["tasks"][2]["depends_on"].append("WP-GROUP-002")
   doc.write_text(doc.read_text(encoding="utf-8").replace("WP-PRE-001, WP-INIT-003.","WP-PRE-001, WP-INIT-003, WP-GROUP-002."),encoding="utf-8")
   self.assertIn("CHILD_DEPENDS_ON_GROUP_PARENT",self.codes(root,graph))

 def test_child_must_keep_decomposition_prerequisite(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,_,doc=self.make_fixture(root); graph["tasks"][2]["depends_on"]=["WP-PRE-001"]
   doc.write_text(doc.read_text(encoding="utf-8").replace("WP-PRE-001, WP-INIT-003.","WP-PRE-001."),encoding="utf-8")
   self.assertIn("MISSING_DECOMPOSITION_BASELINE_PREREQUISITE",self.codes(root,graph))

 def test_rollup_register_rejects_duplicate_child_mapping(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph,catalog,_=self.make_fixture(root)
   catalog.write_text(catalog.read_text(encoding="utf-8").replace("| WP-GROUP-002 | WP-AREA-007 | 1 |","| WP-GROUP-002 | WP-AREA-007, WP-AREA-007 | 2 |"),encoding="utf-8")
   self.assertIn("DUPLICATE_ROLLUP_CHILD_TASK",self.codes(root,graph))



def write_minimal_repository_contract(root,graph):
 dev=root/"Production"/"Development"
 (dev/"execution-work-breakdown").mkdir(parents=True,exist_ok=True)
 (dev/"Tasks").mkdir(parents=True,exist_ok=True)
 headings=[]
 for task in graph.get("tasks",[]):
  tid=task.get("id")
  if not isinstance(tid,str): continue
  title=f"Test task {tid}"
  status=dev/"Tasks"/tid/"task-status.md"
  if status.is_file():
   try:
    record=extract_status_record(status.read_text(encoding="utf-8"))
    definition=record.get("task_definition")
    if record.get("schema_version")=="1.2" and isinstance(definition,dict) and isinstance(definition.get("title"),str): title=definition["title"]
   except (OSError,UnicodeError,ValueError,json.JSONDecodeError): pass
  headings.append(f"## {tid} — {title}")
 catalog=["# Fixture catalog",*headings,"","## Execution-level work breakdown files",
          "","## Parent-to-execution-child roll-up register",""]
 (dev/"task-catalog.md").write_text("\n".join(catalog),encoding="utf-8")
 queue_path=dev/"deferred-final-queue.json"
 if not queue_path.exists():
  queue_path.write_text(json.dumps({
   "schema_version":"1.0",
   "policy":{"purpose":"Test-only empty final-stage queue.","rules":["Every deferred task must be represented exactly once."]},
   "queue":[]
  },ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

def validate_with_repository_fixture(graph,root):
 path=root/"Production"/"Development"/"task-catalog.md"
 if not path.is_file(): write_minimal_repository_contract(root,graph)
 return validate_graph(graph,root)

class DeferredFinalQueueTests(unittest.TestCase):
 def write_queue(self,root,graph,order):
  dev=root/"Production"/"Development"; tasks_root=dev/"Tasks"; node_by_id={x["id"]:x for x in graph["tasks"]}; items=[]
  for index,tid in enumerate(order,1):
   record={"schema_version":"1.2","task_id":tid,"graph_status":"deferred_final",
    "deferral":{"reason":f"External acceptance for {tid}.","start_condition":f"Prerequisites for {tid} are ready.","final_stage":"Final operational acceptance."},"prerequisite_reviews":[]}
   for pred in node_by_id[tid].get("depends_on",[]):
    record["prerequisite_reviews"].append({"task_id":pred,"classification":"hard_dependency","validation_status":"validated",
     "rationale":"The deferred task consumes the predecessor output.","evidence":["evidence.md"]})
   folder=tasks_root/tid; folder.mkdir(parents=True,exist_ok=True); write_status(root,record)
   items.append({"task_id":tid,"position":index,**record["deferral"]})
  queue={"schema_version":"1.0","policy":{"purpose":"Run external acceptance after ordinary implementation.","rules":["Never bypass an unreviewed, hard or contract/interface dependency."]},"queue":items}
  (dev/"deferred-final-queue.json").write_text(json.dumps(queue,ensure_ascii=False,indent=2),encoding="utf-8")

 def test_empty_queue_is_valid_when_no_tasks_are_deferred(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph={"tasks":[node("WP-A")]}; dev=root/"Production"/"Development"; dev.mkdir(parents=True)
   (dev/"deferred-final-queue.json").write_text(json.dumps({"schema_version":"1.0","policy":{"purpose":"Final gates.","rules":["Preserve order."]},"queue":[]}),encoding="utf-8")
   findings=[]; validate_deferred_final_queue(root,{x["id"]:x for x in graph["tasks"]},findings); self.assertEqual(findings,[])

 def test_every_deferred_task_must_appear_in_queue(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph={"tasks":[node("WP-A",status="deferred_final")]}; dev=root/"Production"/"Development"; dev.mkdir(parents=True)
   (dev/"deferred-final-queue.json").write_text(json.dumps({"schema_version":"1.0","policy":{"purpose":"Final gates.","rules":["Preserve order."]},"queue":[]}),encoding="utf-8")
   findings=[]; validate_deferred_final_queue(root,{x["id"]:x for x in graph["tasks"]},findings)
   self.assertIn("DEFERRED_FINAL_TASK_MISSING_FROM_QUEUE",{x.code for x in findings})

 def test_hard_deferred_prerequisite_must_be_earlier_in_queue(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); graph={"tasks":[node("WP-A",status="deferred_final"),node("WP-B",["WP-A"],"deferred_final")]}
   self.write_queue(root,graph,["WP-B","WP-A"]); findings=[]
   validate_deferred_final_queue(root,{x["id"]:x for x in graph["tasks"]},findings)
   self.assertIn("DEFERRED_QUEUE_PREREQUISITE_ORDER",{x.code for x in findings})

if __name__=="__main__": unittest.main(verbosity=2)
