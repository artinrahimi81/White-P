#!/usr/bin/env python3
"""Deterministic three-way semantic replay for White-P Task metadata and append-only files."""
from __future__ import annotations
import argparse,copy,json,sys
from pathlib import Path
from typing import Any
STATUS_START="<!-- WHITEP_TASK_STATUS_RECORD_START -->"
STATUS_END="<!-- WHITEP_TASK_STATUS_RECORD_END -->"
FENCE=chr(96)*3
_MISSING=object()
_STABLE_KEYS=("id","role_id","task_id","change_id","parameter_id","criterion_id","attempt_id","version","sequence")
class ReplayConflict(ValueError): pass

def _stable_key(items:list[Any])->str|None:
 if not items or not all(isinstance(x,dict) for x in items): return None
 for key in _STABLE_KEYS:
  vals=[x.get(key) for x in items]
  if all(isinstance(v,(str,int)) and not isinstance(v,bool) for v in vals) and len(vals)==len(set(vals)): return key
 return None

def _merge_keyed_lists(base,current,candidate,path):
 key=_stable_key(base) or _stable_key(current) or _stable_key(candidate)
 if key is None: return None
 def indexed(items):
  result={}
  for item in items:
   if not isinstance(item,dict) or key not in item or item[key] in result: raise ReplayConflict(f"{path}: duplicate/missing stable key {key!r}")
   result[item[key]]=item
  return result
 b,c,n=indexed(base),indexed(current),indexed(candidate)
 order=list(dict.fromkeys([x[key] for x in base]+[x[key] for x in current]+[x[key] for x in candidate]))
 merged=[]
 for ident in order:
  value=_merge_value(b.get(ident,_MISSING),c.get(ident,_MISSING),n.get(ident,_MISSING),f"{path}[{ident!r}]")
  if value is not _MISSING: merged.append(value)
 return merged

def _merge_value(base,current,candidate,path):
 if current==base: return copy.deepcopy(candidate)
 if candidate==base or current==candidate: return copy.deepcopy(current)
 if isinstance(base,dict) and isinstance(current,dict) and isinstance(candidate,dict):
  result={}
  for key in dict.fromkeys(list(base)+list(current)+list(candidate)):
   value=_merge_value(base.get(key,_MISSING),current.get(key,_MISSING),candidate.get(key,_MISSING),f"{path}.{key}")
   if value is not _MISSING: result[key]=value
  return result
 if base is _MISSING and isinstance(current,dict) and isinstance(candidate,dict): return _merge_value({},current,candidate,path)
 if isinstance(base,list) and isinstance(current,list) and isinstance(candidate,list):
  keyed=_merge_keyed_lists(base,current,candidate,path)
  if keyed is not None: return keyed
  if current[:len(base)]==base and candidate[:len(base)]==base:
   suffix=list(current[len(base):])
   for item in candidate[len(base):]:
    if item not in suffix: suffix.append(copy.deepcopy(item))
   return copy.deepcopy(base)+suffix
 if base is _MISSING:
  if current is _MISSING: return copy.deepcopy(candidate)
  if candidate is _MISSING or current==candidate: return copy.deepcopy(current)
 if current is _MISSING and candidate==base: return _MISSING
 if candidate is _MISSING and current==base: return _MISSING
 raise ReplayConflict(f"{path}: concurrent changes conflict; no automatic winner is safe")

def _extract_status(markdown,path):
 if markdown.count(STATUS_START)!=1 or markdown.count(STATUS_END)!=1: raise ReplayConflict(f"{path}: expected exactly one canonical Task Status JSON block")
 before,remainder=markdown.split(STATUS_START,1); body,after=remainder.split(STATUS_END,1); raw=body.strip()
 if raw.startswith(FENCE+"json"):
  raw=raw[len(FENCE+"json"):].strip()
  if raw.endswith(FENCE): raw=raw[:-len(FENCE)].strip()
 try: record=json.loads(raw)
 except json.JSONDecodeError as exc: raise ReplayConflict(f"{path}: invalid canonical Task Status JSON: {exc}") from exc
 if not isinstance(record,dict): raise ReplayConflict(f"{path}: Task Status record must be an object")
 return before,record,after

def merge_task_status(base,current,candidate,path="task-status.md"):
 bp,br,bs=_extract_status(base,path); cp,cr,cs=_extract_status(current,path); np,nr,ns=_extract_status(candidate,path)
 prefix=_merge_value(bp,cp,np,f"{path}.markdown_prefix"); suffix=_merge_value(bs,cs,ns,f"{path}.markdown_suffix")
 record=_merge_value(br,cr,nr,f"{path}.record")
 return prefix+STATUS_START+"\n"+FENCE+"json\n"+json.dumps(record,ensure_ascii=False,indent=2)+"\n"+FENCE+"\n"+STATUS_END+suffix

def merge_append_only_text(base,current,candidate,path):
 if not current.startswith(base) or not candidate.startswith(base): raise ReplayConflict(f"{path}: append-only prefix was rewritten or deleted")
 suffix=current[len(base):]; candidate_suffix=candidate[len(base):]
 if candidate_suffix and candidate_suffix not in suffix: suffix+=candidate_suffix
 return base+suffix

def replay_file_map(base_files,current_files,candidate_files,claimed_paths,append_only_paths=()):
 claims=set(claimed_paths); append_only=set(append_only_paths); result=copy.deepcopy(current_files)
 changed={p for p in set(base_files)|set(candidate_files) if base_files.get(p)!=candidate_files.get(p)}
 unclaimed=changed-claims
 if unclaimed: raise ReplayConflict(f"Candidate changed paths outside claimed_paths: {sorted(unclaimed)}")
 for path in sorted(changed):
  if path.startswith("/") or ".." in Path(path).parts: raise ReplayConflict(f"{path}: unsafe repository-relative path")
  base,current,candidate=base_files.get(path),current_files.get(path),candidate_files.get(path)
  if current==base: result[path]=candidate; continue
  if candidate==base or current==candidate: continue
  if base is None or current is None or candidate is None: raise ReplayConflict(f"{path}: delete-versus-edit or add-versus-add conflict")
  if path in append_only: result[path]=merge_append_only_text(base,current,candidate,path)
  elif path.endswith("/task-status.md") or path=="task-status.md": result[path]=merge_task_status(base,current,candidate,path)
  else: raise ReplayConflict(f"{path}: both current main and Candidate changed a non-append-only file")
 return result

def _read_map(root):
 result={}
 if not root.exists(): return result
 for path in root.rglob("*"):
  if path.is_file(): result[path.relative_to(root).as_posix()]=path.read_text(encoding="utf-8")
 return result

def main(argv=None):
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument("--base-dir",type=Path,required=True); parser.add_argument("--current-dir",type=Path,required=True)
 parser.add_argument("--candidate-dir",type=Path,required=True); parser.add_argument("--output-dir",type=Path,required=True)
 parser.add_argument("--claimed-paths-file",type=Path,required=True); parser.add_argument("--append-only-paths-file",type=Path)
 args=parser.parse_args(argv)
 try:
  claims=[x.strip() for x in args.claimed_paths_file.read_text(encoding="utf-8").splitlines() if x.strip()]
  append_only=[x.strip() for x in args.append_only_paths_file.read_text(encoding="utf-8").splitlines() if x.strip()] if args.append_only_paths_file else []
  result=replay_file_map(_read_map(args.base_dir),_read_map(args.current_dir),_read_map(args.candidate_dir),claims,append_only)
  for rel,content in result.items():
   if content is not None:
    target=args.output_dir/Path(*rel.split("/")); target.parent.mkdir(parents=True,exist_ok=True); target.write_text(content,encoding="utf-8")
  print(f"Semantic replay: {len(result)} paths preserved/produced; {len(claims)} declared claim paths."); return 0
 except (OSError,UnicodeError,ReplayConflict) as exc:
  print(f"ERROR SEMANTIC_REPLAY: {exc}",file=sys.stderr); return 1
if __name__=="__main__": raise SystemExit(main())
