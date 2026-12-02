import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools.coordinator_queue import TransitionError,enqueue,cancel_queued,acquire_next,heartbeat,record_pr_open_or_update,record_pr_ci_result,record_pr_merge,release_lease,recover_expired_lease

LOCK_REF="a"*40
MAIN="b"*40
NOW="2026-12-01T23:00:00Z"
LEASE_ID="COORD-TEST-ATTEMPT-001"
BRANCH="senior-validation/CHG-TEST/attempt-001"

def base_lock():
 return {"schema_version":"1.0","repository":"artinrahimi81/White-P","target_branch":"main","lock_ref":"senior-validation/coordinator-lock",
  "sequence":1,"state":"released","version_high_watermark":"0.1.65","next_patch_version":"v 0.1.66","queue_sequence":0,
  "queue_policy":{"ordering":"priority_then_fifo","priority_order":["critical","high","normal","low"],"max_open_coordinator_prs":1,
   "lease_duration_seconds":1800,"heartbeat_interval_seconds":300,"expiry_action":"recovery_required_no_automatic_release",
   "retry_same_operation_id_reuses_reservation":True,"cancel_queued_by":"requester_or_project_owner",
   "cancellation_after_lease":"forbidden_use_completion_or_recovery","reserve_version_on":"successful_cas_lease_acquisition",
   "require_child_commit_of_exact_lock_head":True,"require_expected_sha_on_ref_update":True,"never_recycle_reserved_versions":True},
  "active_lease":None,"queued_operations":[],
  "reservation_ledger":[{"version":"v 0.1.65","operation_id":"previous:op","state":"consumed","branch":"senior-validation/previous/attempt-001"}],
  "audit_events":[{"sequence":1,"event":"previous_lease_released"}],"stale_lock_recovery":{"automatic_expiry":False}}

def add_queue(doc,rid,op,priority,minute):
 return enqueue(doc,request_id=rid,operation_id=op,requested_by="requester",owner_role="senior-engineer",
  priority=priority,operation="test operation",requested_at=f"2026-12-01T22:{minute:02d}:00Z",observed_lock_ref_sha=LOCK_REF)

def acquire(doc,operation_id=None):
 if operation_id is None and doc.get("active_lease"): operation_id=doc["active_lease"]["operation_id"]
 if operation_id is None: operation_id=next(x["operation_id"] for x in doc["queued_operations"] if x["state"]=="queued")
 return acquire_next(doc,owner_account="artinrahimi81",attempt_id="attempt-001",lease_id=LEASE_ID,
  coordinator_branch=BRANCH,live_main_sha=MAIN,open_coordinator_pr_count=0,now=NOW,
  observed_lock_ref_sha=LOCK_REF,operation_id=operation_id)

def with_pr(doc):
 d=acquire(doc)
 return record_pr_open_or_update(d,lease_id=LEASE_ID,pr_number=50,pr_head_sha="c"*40,
  pr_base_sha=MAIN,open_coordinator_pr_count=1,now=NOW,observed_lock_ref_sha=LOCK_REF)

class CoordinatorQueueTests(unittest.TestCase):
 def test_enqueue_priority_fifo_without_reserving_versions(self):
  d=add_queue(base_lock(),"low","op-low","low",1)
  d=add_queue(d,"normal","op-normal","normal",2)
  d=add_queue(d,"critical","op-critical","critical",3)
  self.assertEqual(["critical","normal","low"],[x["request_id"] for x in d["queued_operations"]])
  self.assertEqual(1,len(d["reservation_ledger"])); self.assertEqual("v 0.1.66",d["next_patch_version"])

 def test_cancel_only_requester_or_project_owner(self):
  d=add_queue(base_lock(),"r1","op1","normal",1)
  with self.assertRaises(TransitionError): cancel_queued(d,request_id="r1",actor="intruder",now=NOW,observed_lock_ref_sha=LOCK_REF)
  d=cancel_queued(d,request_id="r1",actor="requester",now=NOW,observed_lock_ref_sha=LOCK_REF)
  self.assertEqual("cancelled",d["queued_operations"][0]["state"])

 def test_acquire_uses_priority_order_and_reserves_exactly_once(self):
  d=add_queue(base_lock(),"low","op-low","low",1); d=add_queue(d,"critical","op-critical","critical",2)
  d=acquire(d)
  self.assertEqual("op-critical",d["active_lease"]["operation_id"]); self.assertEqual("v 0.1.66",d["active_lease"]["reserved_version"])
  self.assertEqual("0.1.66",d["version_high_watermark"]); self.assertEqual("v 0.1.67",d["next_patch_version"])
  self.assertEqual(["op-low"],[x["operation_id"] for x in d["queued_operations"]])

 def test_same_operation_attempt_retry_is_idempotent(self):
  d=acquire(add_queue(base_lock(),"r1","op1","normal",1)); retried=acquire(d)
  self.assertEqual(d["active_lease"]["reserved_version"],retried["active_lease"]["reserved_version"])
  self.assertEqual(2,len(retried["reservation_ledger"])); self.assertEqual(d["sequence"],retried["sequence"])

 def test_pr_base_must_equal_immutable_lease_base(self):
  d=acquire(add_queue(base_lock(),"r1","op1","normal",1))
  with self.assertRaises(TransitionError):
   record_pr_open_or_update(d,lease_id=LEASE_ID,pr_number=50,pr_head_sha="c"*40,pr_base_sha="d"*40,open_coordinator_pr_count=1,now=NOW,observed_lock_ref_sha=LOCK_REF)

 def test_release_requires_exact_pr_ci_merge_post_ci_main_and_zero_open_prs(self):
  d=with_pr(d if False else add_queue(base_lock(),"r1","op1","normal",1))
  with self.assertRaises(TransitionError):
   record_pr_merge(d,lease_id=LEASE_ID,merge_commit_sha="d"*40,merged_at=NOW,now=NOW,observed_lock_ref_sha=LOCK_REF)
  d=record_pr_ci_result(d,lease_id=LEASE_ID,run_id=123,conclusion="success",head_sha="c"*40,base_sha=MAIN,now=NOW,observed_lock_ref_sha=LOCK_REF)
  d=record_pr_merge(d,lease_id=LEASE_ID,merge_commit_sha="d"*40,merged_at=NOW,now=NOW,observed_lock_ref_sha=LOCK_REF)
  with self.assertRaises(TransitionError):
   release_lease(d,lease_id=LEASE_ID,post_merge_ci_run_id=124,post_merge_ci_conclusion="success",verified_main_sha="e"*40,open_coordinator_pr_count=0,now=NOW,observed_lock_ref_sha=LOCK_REF)
  with self.assertRaises(TransitionError):
   release_lease(d,lease_id=LEASE_ID,post_merge_ci_run_id=124,post_merge_ci_conclusion="success",verified_main_sha="d"*40,open_coordinator_pr_count=1,now=NOW,observed_lock_ref_sha=LOCK_REF)
  d=release_lease(d,lease_id=LEASE_ID,post_merge_ci_run_id=124,post_merge_ci_conclusion="success",verified_main_sha="d"*40,open_coordinator_pr_count=0,now=NOW,observed_lock_ref_sha=LOCK_REF)
  self.assertIsNone(d["active_lease"]); self.assertEqual("released",d["state"])
  self.assertEqual("consumed",d["reservation_ledger"][-1]["state"]); self.assertEqual("d"*40,d["reservation_ledger"][-1]["verified_main_sha"])

 def test_expired_lease_requires_explicit_recovery(self):
  d=acquire(add_queue(base_lock(),"r1","op1","normal",1))
  d["active_lease"]["acquired_at"]="2026-12-01T22:30:00Z"; d["active_lease"]["last_heartbeat_at"]="2026-12-01T22:31:00Z"; d["active_lease"]["expires_at"]="2026-12-01T23:01:00Z"
  with self.assertRaises(TransitionError): heartbeat(d,lease_id=LEASE_ID,now="2026-12-01T23:02:00Z",observed_lock_ref_sha=LOCK_REF)
  d=recover_expired_lease(d,lease_id=LEASE_ID,decision="resume",live_main_sha="e"*40,branch_head_sha="f"*40,
   branch_exists=True,candidate_exists=False,candidate_sha=None,task_status_exists=False,open_coordinator_pr_count=0,candidate_disposition="replay_required",reason="main advanced",
   now="2026-12-01T23:02:00Z",observed_lock_ref_sha=LOCK_REF)
  self.assertEqual("recovered",d["active_lease"]["recovery_state"])

 def test_abandoned_lease_never_recycles_reserved_version(self):
  d=acquire(add_queue(base_lock(),"r1","op1","normal",1))
  d["active_lease"]["acquired_at"]="2026-12-01T22:30:00Z"; d["active_lease"]["last_heartbeat_at"]="2026-12-01T22:31:00Z"; d["active_lease"]["expires_at"]="2026-12-01T23:01:00Z"
  d=recover_expired_lease(d,lease_id=LEASE_ID,decision="abandon",live_main_sha="e"*40,branch_head_sha="f"*40,
   branch_exists=True,candidate_exists=False,candidate_sha=None,task_status_exists=False,open_coordinator_pr_count=0,candidate_disposition="abandoned",reason="owner abandoned",
   now="2026-12-01T23:02:00Z",observed_lock_ref_sha=LOCK_REF)
  self.assertIsNone(d["active_lease"]); self.assertEqual("cancelled",d["reservation_ledger"][-1]["state"])
  self.assertEqual("v 0.1.66",d["reservation_ledger"][-1]["version"]); self.assertEqual("v 0.1.67",d["next_patch_version"])


 def test_abandon_expired_lease_without_branch_candidate_or_task_status_is_audited(self):
  d=acquire(add_queue(base_lock(),"r1","op1","normal",1))
  d["active_lease"]["acquired_at"]="2026-12-01T22:30:00Z"; d["active_lease"]["last_heartbeat_at"]="2026-12-01T22:31:00Z"; d["active_lease"]["expires_at"]="2026-12-01T23:01:00Z"
  d=recover_expired_lease(d,lease_id=LEASE_ID,decision="abandon",live_main_sha="e"*40,branch_head_sha=None,branch_exists=False,
   candidate_exists=False,candidate_sha=None,task_status_exists=False,open_coordinator_pr_count=0,candidate_disposition="abandoned",
   reason="Expired before branch creation; branch, Candidate and Task Status absent.",
   now="2026-12-01T23:02:00Z",observed_lock_ref_sha=LOCK_REF)
  self.assertIsNone(d["active_lease"]); self.assertEqual("released",d["state"])
  row=d["reservation_ledger"][-1]
  self.assertEqual("cancelled",row["state"]); self.assertEqual("v 0.1.66",row["version"])
  self.assertFalse(row["branch_exists_at_recovery"]); self.assertFalse(row["candidate_exists_at_recovery"])
  self.assertFalse(row["task_status_exists_at_recovery"])
  self.assertIn("branch_absence_evidence",row); self.assertNotIn("last_verified_branch_head_sha",row)
  self.assertEqual("v 0.1.67",d["next_patch_version"])
  event=d["audit_events"][-1]
  self.assertEqual("coordinator_lease_abandoned",event["event"]); self.assertFalse(event["branch_exists"])
  self.assertFalse(event["candidate_exists"]); self.assertFalse(event["task_status_exists"]); self.assertIsNone(event["branch_head_sha"])
 def test_abandon_missing_branch_rejects_existing_candidate(self):
  d=acquire(add_queue(base_lock(),"r1","op1","normal",1))
  d["active_lease"]["acquired_at"]="2026-12-01T22:30:00Z"; d["active_lease"]["last_heartbeat_at"]="2026-12-01T22:31:00Z"; d["active_lease"]["expires_at"]="2026-12-01T23:01:00Z"
  with self.assertRaises(TransitionError):
   recover_expired_lease(d,lease_id=LEASE_ID,decision="abandon",live_main_sha="e"*40,branch_head_sha=None,branch_exists=False,
    candidate_exists=True,candidate_sha="c"*40,task_status_exists=False,open_coordinator_pr_count=0,
    candidate_disposition="abandoned",reason="Candidate exists.",now="2026-12-01T23:02:00Z",observed_lock_ref_sha=LOCK_REF)
 def test_abandon_missing_branch_rejects_existing_task_status(self):
  d=acquire(add_queue(base_lock(),"r1","op1","normal",1))
  d["active_lease"]["acquired_at"]="2026-12-01T22:30:00Z"; d["active_lease"]["last_heartbeat_at"]="2026-12-01T22:31:00Z"; d["active_lease"]["expires_at"]="2026-12-01T23:01:00Z"
  with self.assertRaises(TransitionError):
   recover_expired_lease(d,lease_id=LEASE_ID,decision="abandon",live_main_sha="e"*40,branch_head_sha=None,branch_exists=False,
    candidate_exists=False,candidate_sha=None,task_status_exists=True,open_coordinator_pr_count=0,
    candidate_disposition="abandoned",reason="Task Status exists.",now="2026-12-01T23:02:00Z",observed_lock_ref_sha=LOCK_REF)
 def test_resume_rejects_missing_branch(self):
  d=acquire(add_queue(base_lock(),"r1","op1","normal",1))
  d["active_lease"]["acquired_at"]="2026-12-01T22:30:00Z"; d["active_lease"]["last_heartbeat_at"]="2026-12-01T22:31:00Z"; d["active_lease"]["expires_at"]="2026-12-01T23:01:00Z"
  with self.assertRaises(TransitionError):
   recover_expired_lease(d,lease_id=LEASE_ID,decision="resume",live_main_sha="e"*40,branch_head_sha=None,branch_exists=False,
    candidate_exists=False,candidate_sha=None,task_status_exists=False,open_coordinator_pr_count=0,
    candidate_disposition="replay_required",reason="Recorded branch absent.",now="2026-12-01T23:02:00Z",observed_lock_ref_sha=LOCK_REF)

 def test_resume_expired_lease_with_verified_open_pr_and_exact_successful_ci(self):
  d=acquire(add_queue(base_lock(),"r1","op1","normal",1))
  d["active_lease"]["expires_at"]="2026-12-01T23:01:00Z"
  d=recover_expired_lease(d,lease_id=LEASE_ID,decision="resume",live_main_sha=MAIN,branch_head_sha="c"*40,
   branch_exists=True,candidate_exists=False,candidate_sha=None,task_status_exists=False,open_coordinator_pr_count=1,
   candidate_disposition="preserved",reason="Exact branch, PR and CI were verified.",
   open_pr_number=51,open_pr_head_sha="c"*40,open_pr_base_sha=MAIN,open_pr_ci_run_id=321,open_pr_ci_conclusion="success",
   now="2026-12-01T23:02:00Z",observed_lock_ref_sha=LOCK_REF)
  lease=d["active_lease"]; row=d["reservation_ledger"][-1]
  self.assertEqual("held",d["state"]); self.assertEqual("recovered",lease["recovery_state"])
  self.assertEqual("open",lease["pr_state"]); self.assertEqual(51,lease["pr_number"])
  self.assertEqual("c"*40,lease["pr_head_sha"]); self.assertEqual(MAIN,lease["pr_base_sha"])
  self.assertEqual(321,row["pr_ci_run_id"]); self.assertEqual("success",row["pr_ci_conclusion"])
  self.assertEqual("coordinator_lease_recovered_for_resume",d["audit_events"][-1]["event"])

 def test_resume_expired_lease_with_open_pr_rejects_stale_main_base(self):
  d=acquire(add_queue(base_lock(),"r1","op1","normal",1))
  d["active_lease"]["expires_at"]="2026-12-01T23:01:00Z"
  with self.assertRaises(TransitionError):
   recover_expired_lease(d,lease_id=LEASE_ID,decision="resume",live_main_sha="d"*40,branch_head_sha="c"*40,
    branch_exists=True,candidate_exists=False,candidate_sha=None,task_status_exists=False,open_coordinator_pr_count=1,
    candidate_disposition="preserved",reason="main advanced",
    open_pr_number=51,open_pr_head_sha="c"*40,open_pr_base_sha=MAIN,open_pr_ci_run_id=321,open_pr_ci_conclusion="success",
    now="2026-12-01T23:02:00Z",observed_lock_ref_sha=LOCK_REF)

 def test_resume_expired_lease_with_open_pr_rejects_failed_exact_head_ci(self):
  d=acquire(add_queue(base_lock(),"r1","op1","normal",1))
  d["active_lease"]["expires_at"]="2026-12-01T23:01:00Z"
  with self.assertRaises(TransitionError):
   recover_expired_lease(d,lease_id=LEASE_ID,decision="resume",live_main_sha=MAIN,branch_head_sha="c"*40,
    branch_exists=True,candidate_exists=False,candidate_sha=None,task_status_exists=False,open_coordinator_pr_count=1,
    candidate_disposition="preserved",reason="CI failed",
    open_pr_number=51,open_pr_head_sha="c"*40,open_pr_base_sha=MAIN,open_pr_ci_run_id=321,open_pr_ci_conclusion="failure",
    now="2026-12-01T23:02:00Z",observed_lock_ref_sha=LOCK_REF)

 def test_abandon_expired_lease_rejects_any_open_pr(self):
  d=acquire(add_queue(base_lock(),"r1","op1","normal",1))
  d["active_lease"]["expires_at"]="2026-12-01T23:01:00Z"
  with self.assertRaises(TransitionError):
   recover_expired_lease(d,lease_id=LEASE_ID,decision="abandon",live_main_sha=MAIN,branch_head_sha="c"*40,
    branch_exists=True,candidate_exists=False,candidate_sha=None,task_status_exists=False,open_coordinator_pr_count=1,
    candidate_disposition="abandoned",reason="must not abandon an open PR",
    now="2026-12-01T23:02:00Z",observed_lock_ref_sha=LOCK_REF)

if __name__=="__main__": unittest.main()
