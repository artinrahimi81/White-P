#!/usr/bin/env python3
"""Machine-checkable distinction between documents, implementation code and Windows product delivery."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path, PurePosixPath

TASK_HEADING = re.compile(r"(?m)^(#{2,3})[ \t]+(WP-[A-Z0-9-]+)[ \t]+—[ \t]+(.+?)\s*$")
FIELD = {
 "type":re.compile(r"(?m)^[ \t]*-[ \t]+\*\*Type:\*\*[ \t]*(.+?)\s*$"),
 "parent":re.compile(r"(?m)^[ \t]*-[ \t]+\*\*Parent work package:\*\*[ \t]*(WP-[A-Z0-9-]+)\s*$"),
 "consumer":re.compile(r"(?m)^[ \t]*-[ \t]+\*\*Consumed by implementation task:\*\*[ \t]*(WP-[A-Z0-9-]+)\s*$"),
 "output":re.compile(r"(?m)^[ \t]*-[ \t]+\*\*(?:Required output|Deliverables):\*\*[ \t]*(.+?)\s*$"),
}
CODE_SUFFIXES={".py",".cs",".kt",".java",".js",".ts",".tsx",".jsx",".cpp",".c",".h",".hpp",".go",".rs",".swift",".ps1"}
STATUS_START="<!-- WHITEP_TASK_STATUS_RECORD_START -->"
STATUS_END="<!-- WHITEP_TASK_STATUS_RECORD_END -->"

def parse_task_blocks(markdown: str) -> dict[str, dict]:
 headings=list(TASK_HEADING.finditer(markdown)); result={}
 sections=list(re.finditer(r"(?m)^#{2,3}[ \t]+",markdown))
 for match in headings:
  end=min((m.start() for m in sections if m.start()>match.start()),default=len(markdown))
  block=markdown[match.end():end]
  def field(name):
   item=FIELD[name].search(block)
   return item.group(1).strip().rstrip(".") if item else None
  result[match.group(2)]={"title":match.group(3).strip(),"level":len(match.group(1)),"type":field("type"),"parent_work_package":field("parent"),"consumed_by_task_id":field("consumer"),"required_output":field("output")}
 return result

def parse_wbs_leaves(root: Path, paths: list[str]) -> dict[str, dict]:
 leaves={}
 for rel in paths:
  text=(root/rel).read_text(encoding="utf-8")
  headings=list(TASK_HEADING.finditer(text)); parent_id=None
  sections=list(re.finditer(r"(?m)^#{2,3}[ \t]+",text))
  for match in headings:
   end=min((m.start() for m in sections if m.start()>match.start()),default=len(text))
   block=text[match.end():end]
   if len(match.group(1))==2:
    parent_id=match.group(2);continue
   def field(name):
    item=FIELD[name].search(block)
    return item.group(1).strip().rstrip(".") if item else None
   task_id=match.group(2)
   if task_id in leaves: raise ValueError(f"duplicate WBS task {task_id}")
   leaves[task_id]={"file":rel,"parent_work_package":field("parent") or parent_id,"type":field("type"),"consumed_by_task_id":field("consumer")}
 return leaves

def is_under(path: str, root: str) -> bool:
 try:
  p=PurePosixPath(path);r=PurePosixPath(root)
  return not p.is_absolute() and ".." not in p.parts and p!=r and r in p.parents
 except (TypeError,ValueError): return False

def validate_implementation_coverage(manifest: dict, catalog: dict, graph: dict) -> list[str]:
 errors=[];nodes={x.get("id"):x for x in graph.get("tasks",[]) if isinstance(x,dict)}
 expected={tid for tid,meta in catalog.items() if meta.get("type")=="implementation"}
 entries=manifest.get("implementation_tasks")
 if not isinstance(entries,list):return ["implementation_tasks must be an array"]
 actual=[x.get("task_id") for x in entries if isinstance(x,dict)]
 if len(actual)!=len(set(actual)):errors.append("duplicate implementation task contract")
 if set(actual)!=expected:errors.append(f"implementation manifest coverage mismatch: missing={sorted(expected-set(actual))}, extra={sorted(set(actual)-expected)}")
 byid={x.get("task_id"):x for x in entries if isinstance(x,dict)}
 for tid,e in byid.items():
  if tid not in nodes:errors.append(f"{tid}: implementation entry missing graph node");continue
  if e.get("implementation_kind") not in {"domain_service_or_module","windows_desktop_application","windows_build_pipeline"}:errors.append(f"{tid}: unsupported implementation_kind")
  src=e.get("source_root");testroot=e.get("test_root")
  if not isinstance(src,str) or (not is_under(src.rstrip("/"),"Production/Development/product/src") and not src.startswith("Production/Development/product/build/")):errors.append(f"{tid}: source_root outside product source/build roots")
  if not isinstance(testroot,str) or not is_under(testroot.rstrip("/"),"Production/Development/product/tests"):errors.append(f"{tid}: test_root outside product/tests")
  if not {"code","test"}.issubset(set(e.get("required_output_types",[]))):errors.append(f"{tid}: implementation must require code and test outputs")
  gates=set(e.get("required_verification_gates",[]))
  if not {"static_analysis","unit","integration"}.issubset(gates):errors.append(f"{tid}: missing static_analysis/unit/integration gates")
  if e.get("implementation_kind")=="windows_build_pipeline" and "product_build" not in gates:errors.append(f"{tid}: Windows pipeline requires product_build gate")
  if not e.get("path_resolution") or not e.get("completion_rule"):errors.append(f"{tid}: path/completion policy is incomplete")
  consumed=e.get("contract_task_ids",[])
  if not isinstance(consumed,list) or len(consumed)!=len(set(consumed)):errors.append(f"{tid}: contract_task_ids must be unique")
  else:
   for doc in consumed:
    meta=catalog.get(doc)
    if not meta or meta.get("type")!="implementation-input":errors.append(f"{tid}: {doc} is not an implementation-input")
    elif meta.get("consumed_by_task_id")!=tid:errors.append(f"{doc}: consumer does not match {tid}")
    if tid not in nodes or doc not in nodes or doc not in nodes[tid].get("depends_on",[]):errors.append(f"{tid}: consumer must directly depend on input {doc}")
 return errors

def validate_document_consumers(manifest: dict,catalog: dict,graph: dict,wbs: dict) -> list[str]:
 errors=[];nodes={x.get("id"):x for x in graph.get("tasks",[]) if isinstance(x,dict)}
 input_ids={tid for tid,m in catalog.items() if m.get("type")=="implementation-input"}
 declared=manifest.get("implementation_inputs")
 if not isinstance(declared,list):return ["implementation_inputs must be an array"]
 declared_ids=[x.get("task_id") for x in declared if isinstance(x,dict)]
 if len(declared_ids)!=len(set(declared_ids)) or set(declared_ids)!=input_ids:errors.append(f"implementation-input coverage mismatch: missing={sorted(input_ids-set(declared_ids))}, extra={sorted(set(declared_ids)-input_ids)}")
 declared_map={x.get("task_id"):x for x in declared if isinstance(x,dict)}
 for tid in sorted(input_ids):
  meta=catalog[tid];consumer=meta.get("consumed_by_task_id")
  if not consumer:errors.append(f"{tid}: implementation-input requires an explicit consumer");continue
  if catalog.get(consumer,{}).get("type")!="implementation":errors.append(f"{tid}: consumer {consumer} is not an implementation task")
  if consumer not in nodes or tid not in nodes or tid not in nodes[consumer].get("depends_on",[]):errors.append(f"{tid}: consumer {consumer} must directly depend on this input")
  if tid not in wbs:errors.append(f"{tid}: implementation-input missing from detailed WBS")
  else:
   leaf=wbs[tid]
   if leaf.get("type")!="implementation-input":errors.append(f"{tid}: WBS type differs from catalog")
   if leaf.get("parent_work_package")!=consumer:errors.append(f"{tid}: WBS parent differs from declared consumer")
   if leaf.get("consumed_by_task_id")!=consumer:errors.append(f"{tid}: WBS omits explicit implementation consumer")
  item=declared_map.get(tid)
  if not item or item.get("consumed_by_task_id")!=consumer:errors.append(f"{tid}: manifest consumer differs from catalog")
  elif not item.get("artifact_kind") or not item.get("required_output"):errors.append(f"{tid}: implementation-input lacks artifact classification/output")
 return errors

def validate_product_release_flow(manifest: dict,catalog: dict,graph: dict) -> list[str]:
 errors=[];flow=manifest.get("product_release_flow")
 if not isinstance(flow,dict):return ["product_release_flow is missing"]
 nodes={x.get("id"):x for x in graph.get("tasks",[]) if isinstance(x,dict)}
 types={tid:m.get("type") for tid,m in catalog.items()}
 keys=("technology_decision_task_id","ui_test_task_id","windows_build_task_id","install_launch_test_task_id","two_windows_host_test_task_id","end_to_end_acceptance_task_id","release_gate_task_id")
 for key in keys:
  tid=flow.get(key)
  if tid not in nodes or tid not in types:errors.append(f"{key}: referenced task {tid!r} is missing")
 expected={"technology_decision_task_id":"architecture-decision","ui_test_task_id":"testing","windows_build_task_id":"implementation","install_launch_test_task_id":"testing","two_windows_host_test_task_id":"testing","end_to_end_acceptance_task_id":"integration","release_gate_task_id":"operations"}
 for key,typ in expected.items():
  tid=flow.get(key)
  if tid in types and types[tid]!=typ:errors.append(f"{tid}: expected type {typ}, found {types[tid]}")
 for item in flow.get("required_dependency_ids",[]):
  tid=item.get("task_id");deps=item.get("dependencies",[])
  if tid not in nodes:errors.append(f"dependency contract references missing task {tid}");continue
  missing=set(deps)-set(nodes[tid].get("depends_on",[]))
  if missing:errors.append(f"{tid}: missing required product-delivery dependencies {sorted(missing)}")
 ci=flow.get("windows_ci",{})
 if ci.get("runner")!="windows-latest":errors.append("Windows product CI must use windows-latest")
 if ci.get("workflow_path")!=".github/workflows/windows-product.yml":errors.append("Windows product workflow path is not canonical")
 if not ci.get("stack_rule"):errors.append("Windows CI must depend on approved technology decision")
 scenarios={x.get("id") for x in flow.get("mandatory_end_to_end_scenarios",[]) if isinstance(x,dict)}
 required={"E2E-WIN-UI","E2E-LOCAL-AI","E2E-DISTRIBUTED-2PC","E2E-MARKETPLACE","E2E-BLOCKCHAIN-WALLET"}
 if not required.issubset(scenarios):errors.append(f"missing end-to-end scenarios {sorted(required-scenarios)}")
 dist=next((x for x in flow.get("mandatory_end_to_end_scenarios",[]) if isinstance(x,dict) and x.get("id")=="E2E-DISTRIBUTED-2PC"),{})
 if dist.get("distinct_windows_hosts_min")!=2:errors.append("distributed inference must use two independent Windows hosts")
 rid=flow.get("release_gate_task_id")
 if rid in nodes and "WP-MAINNET-READINESS-001" in nodes[rid].get("depends_on",[]):errors.append("desktop release cannot depend on mainnet launch gate")
 return errors

def validate_implementation_status_record(task_id: str,record: dict,contract: dict,graph_status: str,root: Path|None=None) -> list[str]:
 errors=[];definition=record.get("task_definition",{});outputs=definition.get("outputs",[]) if isinstance(definition,dict) else []
 if not isinstance(outputs,list):return [f"{task_id}: outputs must be an array"]
 output_types={x.get("output_type") for x in outputs if isinstance(x,dict)}
 for label in sorted(set(contract.get("required_output_types",["code","test"]))-output_types):errors.append(f"{task_id}: missing {label} output")
 code=[x for x in outputs if isinstance(x,dict) and x.get("output_type")=="code"]
 tests=[x for x in outputs if isinstance(x,dict) and x.get("output_type")=="test"]
 for group,rootpath,label in ((code,contract.get("source_root",""),"code"),(tests,contract.get("test_root",""),"test")):
  for out in group:
   path=out.get("expected_path")
   if not isinstance(path,str) or not is_under(path,rootpath.rstrip("/")) or any(x in path for x in ("*","{","}")):errors.append(f"{task_id}: {label} expected_path must be exact and under {rootpath}")
   elif PurePosixPath(path).suffix.lower() not in CODE_SUFFIXES:errors.append(f"{task_id}: {label} path must use an approved code/test extension")
 for auxiliary in contract.get("required_auxiliary_paths",[]):
  if not any(isinstance(x,dict) and x.get("expected_path")==auxiliary and x.get("output_type")=="configuration" for x in outputs):errors.append(f"{task_id}: missing configuration output for {auxiliary}")
 gates={x.get("kind") for x in definition.get("required_verification_gates",[]) if isinstance(x,dict)}
 needed=set(contract.get("required_verification_gates",[]))
 if not needed.issubset(gates):errors.append(f"{task_id}: missing verification gates {sorted(needed-gates)}")
 if graph_status=="done":
  for label,group in (("code",code),("test",tests)):
   if not any(x.get("status")=="verified" and x.get("actual_paths") and x.get("evidence") for x in group):errors.append(f"{task_id}: done implementation lacks verified actual {label} output")
 if root is not None:
  for out in code+tests:
   for p in out.get("actual_paths",[]):
    if not (root/p).is_file():errors.append(f"{task_id}: actual output file missing: {p}")
 return errors

def parse_status_record(path: Path) -> dict:
 text=path.read_text(encoding="utf-8")
 if text.count(STATUS_START)!=1 or text.count(STATUS_END)!=1:raise ValueError("task status must contain exactly one canonical record block")
 body=text.split(STATUS_START,1)[1].split(STATUS_END,1)[0].strip();fence=chr(96)*3
 if body.startswith(fence+"json"):
  body=body[len(fence+"json"):].strip()
  if body.endswith(fence):body=body[:-len(fence)].strip()
 data=json.loads(body)
 if not isinstance(data,dict):raise ValueError("task status record must be object")
 return data

def validate_repository(root: Path,graph: dict,catalog_text: str,manifest: dict) -> list[str]:
 errors=[];catalog=parse_task_blocks(catalog_text)
 graph_ids={x.get("id") for x in graph.get("tasks",[]) if isinstance(x,dict)}
 if graph_ids!=set(catalog):errors.append(f"catalog/graph parity mismatch: graph-only={sorted(graph_ids-set(catalog))}, catalog-only={sorted(set(catalog)-graph_ids)}")
 wbs_paths=["Production/Development/execution-work-breakdown/01-architecture-desktop-and-ai.md","Production/Development/execution-work-breakdown/02-compute-network-and-marketplace.md","Production/Development/execution-work-breakdown/03-orders-delivery-identity-and-settlement.md","Production/Development/execution-work-breakdown/04-blockchain-security-and-readiness.md"]
 try:wbs=parse_wbs_leaves(root,wbs_paths)
 except (OSError,UnicodeError,ValueError) as exc:return errors+[f"WBS parse failed: {exc}"]
 errors.extend(validate_implementation_coverage(manifest,catalog,graph))
 errors.extend(validate_document_consumers(manifest,catalog,graph,wbs))
 errors.extend(validate_product_release_flow(manifest,catalog,graph))
 implmap={x["task_id"]:x for x in manifest.get("implementation_tasks",[]) if isinstance(x,dict) and "task_id" in x}
 for task in graph.get("tasks",[]):
  tid=task.get("id")
  if tid not in implmap or task.get("status") not in {"in_progress","done"}:continue
  status=root/"Production/Development/Tasks"/tid/"task-status.md"
  if not status.is_file():errors.append(f"{tid}: active/done implementation task has no task-status.md");continue
  try:record=parse_status_record(status)
  except (OSError,UnicodeError,ValueError,json.JSONDecodeError) as exc:errors.append(f"{tid}: invalid task-status: {exc}");continue
  errors.extend(validate_implementation_status_record(tid,record,implmap[tid],task.get("status"),root))
 return errors

def main(argv=None) -> int:
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--repo-root",type=Path,default=Path.cwd());args=parser.parse_args(argv);root=args.repo_root.resolve()
 try:
  graph=json.loads((root/"Production/Development/dependency-graph.json").read_text(encoding="utf-8"))
  catalog=(root/"Production/Development/task-catalog.md").read_text(encoding="utf-8")
  manifest=json.loads((root/"Production/Development/product-delivery-contract.json").read_text(encoding="utf-8"))
 except (OSError,UnicodeError,json.JSONDecodeError) as exc:print(f"ERROR: cannot read product delivery inputs: {exc}",file=sys.stderr);return 2
 errors=validate_repository(root,graph,catalog,manifest)
 print(f"Product delivery guard: {len(graph.get('tasks',[]))} graph tasks, {len(manifest.get('implementation_tasks',[]))} implementation tasks, {len(manifest.get('implementation_inputs',[]))} implementation inputs.")
 for e in errors:print("ERROR: "+e)
 print(f"Result: {len(errors)} product-delivery contract error(s).")
 return 1 if errors else 0
if __name__=="__main__":raise SystemExit(main())
