#!/usr/bin/env python3
"""CAS-safe Coordinator queue and lease transitions. This tool never writes to GitHub."""
from __future__ import annotations
import argparse,copy,json,sys
from datetime import datetime,timedelta,timezone
from pathlib import Path
from typing import Any
from tools.coordinator_guard import validate_lock,version_tuple,SHA_RE,PRIORITIES

class TransitionError(ValueError):
    """Raised when a Coordinator state transition is unsafe or unauthorized."""

def _time(value):
    if isinstance(value,datetime): dt=value
    elif isinstance(value,str):
        try: dt=datetime.fromisoformat(value.replace("Z","+00:00"))
        except ValueError as exc: raise TransitionError("timestamp must be timezone-aware ISO-8601") from exc
    else: raise TransitionError("timestamp must be timezone-aware ISO-8601")
    if dt.tzinfo is None: raise TransitionError("timestamp must include timezone")
    return dt.astimezone(timezone.utc)

def _iso(dt): return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00","Z")
def _sha(value,label):
    if not isinstance(value,str) or not SHA_RE.fullmatch(value): raise TransitionError(f"{label} must be a full lowercase Git SHA")
    return value

def _event(doc,name,now,**details):
    seq=int(doc["sequence"])+1
    doc["sequence"]=seq
    doc["audit_events"].append({"sequence":seq,"event":name,"at":_iso(now),**details})

def _valid(doc,now):
    if not isinstance(doc,dict) or doc.get("schema_version")!="1.0":
        raise TransitionError("legacy single-Coordinator queue cannot mutate schema 2.0; use coordinator_pool.py")
    errors=validate_lock(doc,doc.get("repository"),now)
    if errors: raise TransitionError("resulting lock is invalid: "+"; ".join(errors))
    return doc

def _reservation(doc,lease):
    rows=[x for x in doc["reservation_ledger"] if x.get("operation_id")==lease.get("operation_id") and x.get("version")==lease.get("reserved_version") and x.get("state")=="reserved"]
    if len(rows)!=1: raise TransitionError("active lease must map to exactly one reserved version")
    return rows[0]

def _sort_queue(doc):
    doc["queued_operations"].sort(key=lambda x:(PRIORITIES.index(x["priority"]) if x.get("priority") in PRIORITIES else len(PRIORITIES),x.get("sequence",0)))

def enqueue(document,*,request_id,operation_id,requested_by,owner_role,priority,operation,requested_at,observed_lock_ref_sha):
    doc=copy.deepcopy(document); now=_time(requested_at); _sha(observed_lock_ref_sha,"observed_lock_ref_sha")
    if doc.get("state") not in {"held","released"}: raise TransitionError("cannot enqueue during Coordinator recovery")
    if owner_role!="senior-engineer": raise TransitionError("queue owner_role must be senior-engineer")
    if priority not in PRIORITIES: raise TransitionError("priority must be critical/high/normal/low")
    for value,label in ((request_id,"request_id"),(operation_id,"operation_id"),(requested_by,"requested_by"),(operation,"operation")):
        if not isinstance(value,str) or not value.strip(): raise TransitionError(f"{label} is required")
    if any(x.get("request_id")==request_id for x in doc["queued_operations"]): raise TransitionError("request_id already exists")
    if any(x.get("operation_id")==operation_id for x in doc["queued_operations"]): raise TransitionError("operation_id already queued")
    if any(x.get("operation_id")==operation_id for x in doc["reservation_ledger"]): raise TransitionError("operation_id already has a permanent Version reservation")
    active=doc.get("active_lease")
    if isinstance(active,dict) and active.get("operation_id")==operation_id: raise TransitionError("operation_id already holds the lease")
    seq=int(doc["queue_sequence"])+1; doc["queue_sequence"]=seq
    doc["queued_operations"].append({"request_id":request_id,"operation_id":operation_id,"requested_by":requested_by,
      "owner_role":owner_role,"priority":priority,"requested_at":_iso(now),"sequence":seq,"operation":operation,"state":"queued"})
    _sort_queue(doc)
    _event(doc,"operation_queued",now,request_id=request_id,operation_id=operation_id,requested_by=requested_by,
      owner_role=owner_role,priority=priority,queue_sequence=seq,observed_lock_ref_sha=observed_lock_ref_sha)
    return _valid(doc,now)

def cancel_queued(document,*,request_id,actor,now,observed_lock_ref_sha,is_project_owner=False):
    doc=copy.deepcopy(document); timestamp=_time(now); _sha(observed_lock_ref_sha,"observed_lock_ref_sha")
    item=next((x for x in doc["queued_operations"] if x.get("request_id")==request_id),None)
    if item is None or item.get("state")!="queued": raise TransitionError("only a currently queued request can be cancelled")
    if actor!=item.get("requested_by") and not is_project_owner: raise TransitionError("only requester or project owner may cancel")
    item.update({"state":"cancelled","cancelled_at":_iso(timestamp),"cancelled_by":actor,"cancellation_reason":"requester_or_project_owner_cancellation"})
    _event(doc,"queued_operation_cancelled",timestamp,request_id=request_id,operation_id=item["operation_id"],cancelled_by=actor,observed_lock_ref_sha=observed_lock_ref_sha)
    return _valid(doc,timestamp)

def acquire_next(document,*,owner_account,attempt_id,lease_id,coordinator_branch,live_main_sha,open_coordinator_pr_count,now,observed_lock_ref_sha,operation_id=None):
    doc=copy.deepcopy(document); timestamp=_time(now); _sha(observed_lock_ref_sha,"observed_lock_ref_sha"); _sha(live_main_sha,"live_main_sha")
    if open_coordinator_pr_count!=0: raise TransitionError("a new lease requires zero open Coordinator PRs")
    active=doc.get("active_lease")
    if isinstance(active,dict):
        if operation_id and active.get("operation_id")==operation_id and active.get("attempt_id")==attempt_id: return doc
        raise TransitionError("another Coordinator lease is already active")
    if doc.get("state")!="released" or active is not None: raise TransitionError("Coordinator must be released with no active lease")
    queued=[x for x in doc["queued_operations"] if x.get("state")=="queued"]
    if not queued: raise TransitionError("Coordinator queue is empty")
    _sort_queue(doc); selected=next(x for x in doc["queued_operations"] if x.get("state")=="queued")
    if operation_id is not None and selected["operation_id"]!=operation_id: raise TransitionError("requested operation is not next by priority/FIFO order")
    if not isinstance(owner_account,str) or not owner_account.strip(): raise TransitionError("owner_account is required")
    if not isinstance(attempt_id,str) or not attempt_id.strip(): raise TransitionError("attempt_id is required")
    if not isinstance(lease_id,str) or not lease_id.startswith("COORD-") or attempt_id.upper() not in lease_id: raise TransitionError("lease_id must include exact attempt_id")
    if not isinstance(coordinator_branch,str) or not coordinator_branch.startswith("senior-validation/"): raise TransitionError("Coordinator branch must use senior-validation/ namespace")
    parsed=version_tuple(doc["next_patch_version"])
    if parsed is None: raise TransitionError("next_patch_version is invalid")
    major,minor,patch=parsed; version=f"v {major}.{minor}.{patch}"; next_version=f"v {major}.{minor}.{patch+1}"
    if any(x.get("version")==version for x in doc["reservation_ledger"]): raise TransitionError("next_patch_version already reserved; reconcile high-watermark")
    policy=doc["queue_policy"]; duration=int(policy["lease_duration_seconds"]); heartbeat_seconds=int(policy["heartbeat_interval_seconds"])
    expiry=timestamp+timedelta(seconds=duration)
    lease={"lease_id":lease_id,"owner_role":"senior-engineer","owner_account":owner_account,"operation_id":selected["operation_id"],
      "attempt_id":attempt_id,"base_main_sha":live_main_sha,"reserved_version":version,"coordinator_branch":coordinator_branch,
      "pr_number":None,"pr_url":None,"pr_head_sha":None,"pr_base_sha":None,"acquired_at":_iso(timestamp),
      "last_heartbeat_at":_iso(timestamp),"expires_at":_iso(expiry),"lease_duration_seconds":duration,
      "heartbeat_interval_seconds":heartbeat_seconds,"pr_state":"not_open","recovery_state":"not_required"}
    doc["reservation_ledger"].append({"version":version,"operation_id":selected["operation_id"],"request_id":selected["request_id"],
      "attempt_id":attempt_id,"purpose":selected["operation"],"state":"reserved","branch":coordinator_branch,"base_main_sha":live_main_sha})
    doc["queued_operations"]=[x for x in doc["queued_operations"] if x.get("request_id")!=selected["request_id"]]
    doc["active_lease"]=lease; doc["state"]="held"; doc["version_high_watermark"]=version.removeprefix("v "); doc["next_patch_version"]=next_version
    _event(doc,"coordinator_lease_acquired",timestamp,request_id=selected["request_id"],operation_id=selected["operation_id"],
      attempt_id=attempt_id,reserved_version=version,coordinator_branch=coordinator_branch,base_main_sha=live_main_sha,
      owner_account=owner_account,open_coordinator_pr_count=0,observed_lock_ref_sha=observed_lock_ref_sha)
    return _valid(doc,timestamp)

def heartbeat(document,*,lease_id,now,observed_lock_ref_sha):
    doc=copy.deepcopy(document); timestamp=_time(now); _sha(observed_lock_ref_sha,"observed_lock_ref_sha")
    lease=doc.get("active_lease")
    if not isinstance(lease,dict) or lease.get("lease_id")!=lease_id or doc.get("state")!="held": raise TransitionError("lease does not own active held lock")
    last=_time(lease["last_heartbeat_at"]); expires=_time(lease["expires_at"])
    if timestamp>=expires: raise TransitionError("lease expired; explicit recovery required")
    if timestamp<=last: raise TransitionError("heartbeat timestamp must advance monotonically")
    lease["last_heartbeat_at"]=_iso(timestamp); lease["expires_at"]=_iso(timestamp+timedelta(seconds=lease["lease_duration_seconds"]))
    _event(doc,"coordinator_lease_heartbeat",timestamp,lease_id=lease_id,expires_at=lease["expires_at"],observed_lock_ref_sha=observed_lock_ref_sha)
    return _valid(doc,timestamp)

def record_pr_open_or_update(document,*,lease_id,pr_number,pr_head_sha,pr_base_sha,open_coordinator_pr_count,now,observed_lock_ref_sha):
    doc=copy.deepcopy(document); timestamp=_time(now); _sha(observed_lock_ref_sha,"observed_lock_ref_sha"); _sha(pr_head_sha,"pr_head_sha"); _sha(pr_base_sha,"pr_base_sha")
    lease=doc.get("active_lease")
    if not isinstance(lease,dict) or lease.get("lease_id")!=lease_id or doc.get("state")!="held": raise TransitionError("active lease required")
    if not isinstance(pr_number,int) or isinstance(pr_number,bool) or pr_number<1: raise TransitionError("pr_number must be positive")
    if open_coordinator_pr_count!=1: raise TransitionError("exactly one open Coordinator PR must be observed")
    if pr_base_sha!=lease.get("base_main_sha"): raise TransitionError("PR base must equal immutable lease Base")
    if lease.get("pr_state")=="open":
        if lease.get("pr_number")!=pr_number or lease.get("pr_base_sha")!=pr_base_sha: raise TransitionError("PR identity cannot be replaced within one lease")
    elif lease.get("pr_state")!="not_open": raise TransitionError("lease is not in PR-openable state")
    url=f"https://github.com/{doc['repository']}/pull/{pr_number}"
    lease.update({"pr_state":"open","pr_number":pr_number,"pr_url":url,"pr_head_sha":pr_head_sha,"pr_base_sha":pr_base_sha})
    row=_reservation(doc,lease); row.update({"pr_number":pr_number,"pr_url":url,"pr_head_sha":pr_head_sha,"pr_base_sha":pr_base_sha})
    row.pop("pr_ci_run_id",None); row.pop("pr_ci_conclusion",None)
    _event(doc,"coordinator_pr_opened_or_head_updated",timestamp,lease_id=lease_id,pr_number=pr_number,pr_url=url,
      pr_head_sha=pr_head_sha,pr_base_sha=pr_base_sha,observed_open_pr_count=1,observed_lock_ref_sha=observed_lock_ref_sha)
    return _valid(doc,timestamp)

def record_pr_ci_result(document,*,lease_id,run_id,conclusion,head_sha,base_sha,now,observed_lock_ref_sha):
    doc=copy.deepcopy(document); timestamp=_time(now); _sha(observed_lock_ref_sha,"observed_lock_ref_sha"); _sha(head_sha,"head_sha"); _sha(base_sha,"base_sha")
    lease=doc.get("active_lease")
    if not isinstance(lease,dict) or lease.get("lease_id")!=lease_id or lease.get("pr_state")!="open": raise TransitionError("open PR owned by active lease required")
    if not isinstance(run_id,int) or isinstance(run_id,bool) or run_id<1: raise TransitionError("run_id must be positive")
    if conclusion not in {"success","failure","cancelled"}: raise TransitionError("invalid PR CI conclusion")
    if head_sha!=lease.get("pr_head_sha") or base_sha!=lease.get("pr_base_sha"): raise TransitionError("PR CI must match exact current Head and Base")
    row=_reservation(doc,lease); row["pr_ci_run_id"]=run_id; row["pr_ci_conclusion"]=conclusion
    _event(doc,"coordinator_pr_ci_result_recorded",timestamp,lease_id=lease_id,pr_number=lease["pr_number"],
      head_sha=head_sha,base_sha=base_sha,pr_ci_run_id=run_id,pr_ci_conclusion=conclusion,observed_lock_ref_sha=observed_lock_ref_sha)
    return _valid(doc,timestamp)

def record_pr_merge(document,*,lease_id,merge_commit_sha,merged_at,now,observed_lock_ref_sha):
    doc=copy.deepcopy(document); timestamp=_time(now); _sha(observed_lock_ref_sha,"observed_lock_ref_sha"); _sha(merge_commit_sha,"merge_commit_sha")
    lease=doc.get("active_lease")
    if not isinstance(lease,dict) or lease.get("lease_id")!=lease_id or lease.get("pr_state")!="open": raise TransitionError("open PR owned by active lease required")
    row=_reservation(doc,lease)
    if row.get("pr_ci_conclusion")!="success" or not isinstance(row.get("pr_ci_run_id"),int): raise TransitionError("exact Head PR CI must pass before merge")
    merged=_time(merged_at)
    if merged>timestamp: raise TransitionError("merged_at cannot be future")
    lease.update({"pr_state":"merged","merge_commit_sha":merge_commit_sha,"merged_at":_iso(merged)})
    row.update({"merge_commit_sha":merge_commit_sha,"merged_at":_iso(merged)})
    _event(doc,"coordinator_pr_merge_recorded",timestamp,lease_id=lease_id,pr_number=lease["pr_number"],
      pr_head_sha=lease["pr_head_sha"],pr_base_sha=lease["pr_base_sha"],merge_commit_sha=merge_commit_sha,
      merged_at=_iso(merged),pr_ci_run_id=row["pr_ci_run_id"],observed_lock_ref_sha=observed_lock_ref_sha)
    return _valid(doc,timestamp)

def release_lease(document,*,lease_id,post_merge_ci_run_id,post_merge_ci_conclusion,verified_main_sha,open_coordinator_pr_count,now,observed_lock_ref_sha):
    doc=copy.deepcopy(document); timestamp=_time(now); _sha(observed_lock_ref_sha,"observed_lock_ref_sha"); _sha(verified_main_sha,"verified_main_sha")
    lease=doc.get("active_lease")
    if not isinstance(lease,dict) or lease.get("lease_id")!=lease_id or lease.get("pr_state")!="merged": raise TransitionError("merged PR owned by active lease required")
    if verified_main_sha!=lease.get("merge_commit_sha"): raise TransitionError("live main must equal exact PR merge SHA")
    if open_coordinator_pr_count!=0: raise TransitionError("release requires zero open Coordinator PRs")
    if not isinstance(post_merge_ci_run_id,int) or isinstance(post_merge_ci_run_id,bool) or post_merge_ci_run_id<1 or post_merge_ci_conclusion!="success":
        raise TransitionError("successful Post-merge CI required")
    row=_reservation(doc,lease)
    if row.get("pr_ci_conclusion")!="success" or row.get("pr_head_sha")!=lease.get("pr_head_sha"): raise TransitionError("successful exact-Head PR CI required")
    row.update({"state":"consumed","post_merge_ci_run_id":post_merge_ci_run_id,"post_merge_ci_conclusion":"success",
      "verified_main_sha":verified_main_sha,"open_coordinator_pr_count":0,"released_at":_iso(timestamp)})
    _event(doc,"coordinator_lease_released",timestamp,lease_id=lease_id,operation_id=lease["operation_id"],
      reserved_version=lease["reserved_version"],pr_number=lease["pr_number"],pr_head_sha=lease["pr_head_sha"],
      pr_base_sha=lease["pr_base_sha"],pr_ci_run_id=row["pr_ci_run_id"],merge_commit_sha=lease["merge_commit_sha"],
      post_merge_ci_run_id=post_merge_ci_run_id,verified_main_sha=verified_main_sha,open_coordinator_pr_count=0,
      observed_lock_ref_sha=observed_lock_ref_sha)
    doc["active_lease"]=None; doc["state"]="released"
    return _valid(doc,timestamp)

def recover_expired_lease(document,*,lease_id,decision,live_main_sha,branch_head_sha,branch_exists,candidate_exists,candidate_sha,task_status_exists,open_coordinator_pr_count,candidate_disposition,reason,now,observed_lock_ref_sha,open_pr_number=None,open_pr_head_sha=None,open_pr_base_sha=None,open_pr_ci_run_id=None,open_pr_ci_conclusion=None):
    """Recover an expired Coordinator lease without losing an existing verified PR."""
    doc=copy.deepcopy(document); timestamp=_time(now); _sha(observed_lock_ref_sha,"observed_lock_ref_sha"); _sha(live_main_sha,"live_main_sha")
    lease=doc.get("active_lease")
    if not isinstance(lease,dict) or lease.get("lease_id")!=lease_id or doc.get("state") not in {"held","recovery_required"}: raise TransitionError("requested active lease missing")
    if timestamp<_time(lease["expires_at"]): raise TransitionError("lease has not expired")
    if not isinstance(open_coordinator_pr_count,int) or isinstance(open_coordinator_pr_count,bool) or open_coordinator_pr_count not in {0,1}: raise TransitionError("recovery requires a verified open Coordinator PR count of zero or one")
    if not isinstance(branch_exists,bool): raise TransitionError("branch_exists must be a verified boolean")
    if not isinstance(candidate_exists,bool): raise TransitionError("candidate_exists must be a verified boolean")
    if not isinstance(task_status_exists,bool): raise TransitionError("task_status_exists must be a verified boolean")
    if branch_exists:
        _sha(branch_head_sha,"branch_head_sha")
    elif branch_head_sha is not None:
        raise TransitionError("branch_head_sha must be null when the recorded branch is absent")
    if candidate_exists:
        _sha(candidate_sha,"candidate_sha")
    elif candidate_sha is not None:
        raise TransitionError("candidate_sha must be null when no Candidate exists")
    if candidate_disposition not in {"preserved","replay_required","abandoned"}: raise TransitionError("invalid candidate disposition")
    if not isinstance(reason,str) or not reason.strip(): raise TransitionError("recovery reason is required")
    if decision=="resume":
        if not branch_exists: raise TransitionError("resume requires the exact recorded branch to exist")
        if candidate_disposition=="abandoned": raise TransitionError("abandoned candidate cannot be resumed")
        if open_coordinator_pr_count==1:
            if not isinstance(open_pr_number,int) or isinstance(open_pr_number,bool) or open_pr_number<1: raise TransitionError("one open PR requires its exact positive PR number")
            _sha(open_pr_head_sha,"open_pr_head_sha"); _sha(open_pr_base_sha,"open_pr_base_sha")
            if open_pr_head_sha!=branch_head_sha: raise TransitionError("open PR Head must equal the exact recorded Coordinator branch head")
            if open_pr_base_sha!=lease.get("base_main_sha") or live_main_sha!=open_pr_base_sha: raise TransitionError("open PR Base, immutable Lease Base and live main must be identical for direct resume")
            if not isinstance(open_pr_ci_run_id,int) or isinstance(open_pr_ci_run_id,bool) or open_pr_ci_run_id<1 or open_pr_ci_conclusion!="success":
                raise TransitionError("an existing open PR requires successful CI for its exact Head and Base")
            if lease.get("pr_state")=="open":
                if lease.get("pr_number")!=open_pr_number or lease.get("pr_head_sha")!=open_pr_head_sha or lease.get("pr_base_sha")!=open_pr_base_sha:
                    raise TransitionError("existing open PR identity cannot be replaced during recovery")
            elif lease.get("pr_state")!="not_open":
                raise TransitionError("only a not-yet-recorded or matching open PR can be recovered")
            row=_reservation(doc,lease)
            pr_url=f"https://github.com/{doc['repository']}/pull/{open_pr_number}"
            lease.update({"pr_state":"open","pr_number":open_pr_number,"pr_url":pr_url,"pr_head_sha":open_pr_head_sha,"pr_base_sha":open_pr_base_sha})
            row.update({"pr_number":open_pr_number,"pr_url":pr_url,"pr_head_sha":open_pr_head_sha,"pr_base_sha":open_pr_base_sha,
                "pr_ci_run_id":open_pr_ci_run_id,"pr_ci_conclusion":"success"})
        else:
            if any(x is not None for x in (open_pr_number,open_pr_head_sha,open_pr_base_sha,open_pr_ci_run_id,open_pr_ci_conclusion)):
                raise TransitionError("PR identity and CI inputs must be absent when no open Coordinator PR exists")
            if lease.get("pr_state")!="not_open":
                raise TransitionError("a Lease recording an open or merged PR cannot resume after that PR disappears; explicit reconciliation is required")
        lease["recovery_state"]="recovered"; lease["last_heartbeat_at"]=_iso(timestamp)
        lease["expires_at"]=_iso(timestamp+timedelta(seconds=lease["lease_duration_seconds"])); doc["state"]="held"
        _event(doc,"coordinator_lease_recovered_for_resume",timestamp,lease_id=lease_id,live_main_sha=live_main_sha,
          branch_head_sha=branch_head_sha,branch_exists=True,candidate_exists=candidate_exists,candidate_sha=candidate_sha,
          task_status_exists=task_status_exists,candidate_disposition=candidate_disposition,reason=reason,
          reserved_version=lease["reserved_version"],open_coordinator_pr_count=open_coordinator_pr_count,
          pr_number=open_pr_number,pr_head_sha=open_pr_head_sha,pr_base_sha=open_pr_base_sha,
          pr_ci_run_id=open_pr_ci_run_id,pr_ci_conclusion=open_pr_ci_conclusion,observed_lock_ref_sha=observed_lock_ref_sha)
    elif decision=="abandon":
        if open_coordinator_pr_count!=0: raise TransitionError("abandonment is forbidden while any Coordinator PR is open")
        if any(x is not None for x in (open_pr_number,open_pr_head_sha,open_pr_base_sha,open_pr_ci_run_id,open_pr_ci_conclusion)):
            raise TransitionError("open PR inputs are forbidden for abandonment")
        if candidate_disposition!="abandoned": raise TransitionError("abandon requires candidate_disposition=abandoned")
        if not branch_exists and (candidate_exists or task_status_exists):
            raise TransitionError("an absent branch cannot be abandoned while a Candidate or Task Status exists")
        row=_reservation(doc,lease); row.update({"state":"cancelled","abandoned_at":_iso(timestamp),"abandon_reason":reason,
          "last_verified_main_sha":live_main_sha,"branch_exists_at_recovery":branch_exists,
          "candidate_exists_at_recovery":candidate_exists,"candidate_sha_at_recovery":candidate_sha,
          "task_status_exists_at_recovery":task_status_exists})
        if branch_exists:
            row["last_verified_branch_head_sha"]=branch_head_sha
        else:
            row["branch_absence_evidence"]={"branch_name":lease["coordinator_branch"],"observed_at":_iso(timestamp),
              "open_coordinator_pr_count":open_coordinator_pr_count,"candidate_exists":False,"task_status_exists":False,
              "verification_source":"Coordinator-provided exact GitHub branch lookup and Task Status read"}
        _event(doc,"coordinator_lease_abandoned",timestamp,lease_id=lease_id,operation_id=lease["operation_id"],
          reserved_version=lease["reserved_version"],live_main_sha=live_main_sha,branch_head_sha=branch_head_sha,
          branch_exists=branch_exists,candidate_exists=candidate_exists,candidate_sha=candidate_sha,
          task_status_exists=task_status_exists,candidate_disposition=candidate_disposition,reason=reason,
          observed_lock_ref_sha=observed_lock_ref_sha)
        doc["active_lease"]=None; doc["state"]="released"
    else:
        raise TransitionError("decision must be resume or abandon")
    return _valid(doc,timestamp)

def apply_transition(document,action,payload):
    methods={"enqueue":enqueue,"cancel":cancel_queued,"acquire":acquire_next,"heartbeat":heartbeat,
      "record-pr":record_pr_open_or_update,"record-pr-ci":record_pr_ci_result,"record-merge":record_pr_merge,
      "release":release_lease,"recover":recover_expired_lease}
    if action not in methods: raise TransitionError("unsupported Coordinator action")
    return methods[action](document,**payload)

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument("lock_file",type=Path)
    parser.add_argument("--action",required=True,choices=("enqueue","cancel","acquire","heartbeat","record-pr","record-pr-ci","record-merge","release","recover"))
    parser.add_argument("--payload-file",type=Path,required=True); parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args(argv)
    try:
        document=json.loads(args.lock_file.read_text(encoding="utf-8")); payload=json.loads(args.payload_file.read_text(encoding="utf-8"))
        result=apply_transition(document,args.action,payload); args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print(f"Coordinator transition {args.action!r} validated; proposed lock written to {args.output}.")
        print("Commit as child of exact observed lock-ref head; update only with force=False and expected_sha.")
        return 0
    except (OSError,UnicodeError,json.JSONDecodeError,TransitionError,KeyError,TypeError) as exc:
        print(f"ERROR COORDINATOR_TRANSITION: {exc}",file=sys.stderr); return 1
if __name__=="__main__": raise SystemExit(main())
