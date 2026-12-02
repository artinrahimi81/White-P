import copy,sys,unittest
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools.coordinator_guard import validate_lock
def fixture():
 return {"schema_version":"1.0","repository":"artinrahimi81/White-P","target_branch":"main","lock_ref":"senior-validation/coordinator-lock","sequence":1,"state":"held","version_high_watermark":"0.1.65","next_patch_version":"v 0.1.66","queue_sequence":0,
 "queue_policy":{"ordering":"priority_then_fifo","priority_order":["critical","high","normal","low"],"max_open_coordinator_prs":1,"lease_duration_seconds":1800,"heartbeat_interval_seconds":300,"expiry_action":"recovery_required_no_automatic_release","retry_same_operation_id_reuses_reservation":True,"cancel_queued_by":"requester_or_project_owner","cancellation_after_lease":"forbidden_use_completion_or_recovery","reserve_version_on":"successful_cas_lease_acquisition","require_child_commit_of_exact_lock_head":True,"require_expected_sha_on_ref_update":True,"never_recycle_reserved_versions":True},
 "active_lease":{"lease_id":"COORD-20261201-CHG-20261201-004-ATTEMPT-002","owner_role":"senior-engineer","owner_account":"artinrahimi81","operation_id":"CHG-20261201-004:hardening","attempt_id":"attempt-002","base_main_sha":"a"*40,"reserved_version":"v 0.1.65","coordinator_branch":"senior-validation/governance/CHG-20261201-004/attempt-002","pr_number":None,"acquired_at":"2026-12-01T23:00:00Z","last_heartbeat_at":"2026-12-01T23:00:00Z","expires_at":"2026-12-01T23:30:00Z","lease_duration_seconds":1800,"heartbeat_interval_seconds":300,"pr_state":"not_open","pr_url":None,"pr_head_sha":None,"pr_base_sha":None,"recovery_state":"not_required"},
 "queued_operations":[],"reservation_ledger":[{"version":"v 0.1.65","operation_id":"CHG-20261201-004:hardening","state":"reserved","branch":"senior-validation/governance/CHG-20261201-004/attempt-002"}],"audit_events":[{"sequence":1,"event":"lease_acquired"}],"stale_lock_recovery":{"automatic_expiry":False}}
class CoordinatorGuardTests(unittest.TestCase):
 def setUp(self): self.now=datetime(2026,12,1,23,5,tzinfo=timezone.utc)
 def test_valid_single_writer_lease_passes(self): self.assertEqual([],validate_lock(fixture(),"artinrahimi81/White-P",self.now))
 def test_heartbeat_renews_relative_to_last_heartbeat_not_original_acquire(self):
  d=fixture(); d["active_lease"]["last_heartbeat_at"]="2026-12-01T23:05:00Z"; d["active_lease"]["expires_at"]="2026-12-01T23:35:00Z"
  now=datetime(2026,12,1,23,10,tzinfo=timezone.utc)
  self.assertEqual([],validate_lock(d,now=now))
 def test_rejects_duplicate_reserved_versions(self):
  d=fixture(); d["reservation_ledger"].append(copy.deepcopy(d["reservation_ledger"][0])); self.assertIn("DUPLICATE_RESERVED_VERSION",validate_lock(d,now=self.now))
 def test_rejects_wrong_operation_reservation(self):
  d=fixture(); d["active_lease"]["operation_id"]="different"; self.assertIn("ACTIVE_LEASE_RESERVATION_MISMATCH",validate_lock(d,now=self.now))
 def test_expired_lease_requires_recovery(self):
  d=fixture(); now=datetime(2026,12,1,23,31,tzinfo=timezone.utc); self.assertIn("EXPIRED_LEASE_REQUIRES_RECOVERY",validate_lock(d,now=now))
 def test_expired_lease_is_preserved_in_recovery_required_state(self):
  d=fixture(); d["state"]="recovery_required"; d["active_lease"]["recovery_state"]="recovery_required"; now=datetime(2026,12,1,23,31,tzinfo=timezone.utc)
  self.assertEqual([],validate_lock(d,now=now))
 def test_rejects_priority_fifo_order(self):
  d=fixture(); d["queued_operations"]=[{"request_id":"low","operation_id":"low-op","requested_by":"u","owner_role":"senior-engineer","priority":"low","requested_at":"2026-12-01T22:00:00Z","sequence":1,"operation":"low","state":"queued"},{"request_id":"critical","operation_id":"critical-op","requested_by":"u","owner_role":"senior-engineer","priority":"critical","requested_at":"2026-12-01T22:01:00Z","sequence":2,"operation":"critical","state":"queued"}]
  d["queue_sequence"]=2; self.assertIn("QUEUE_PRIORITY_FIFO_ORDER_INVALID",validate_lock(d,now=self.now))
 def test_rejects_queued_operation_with_existing_reservation(self):
  d=fixture(); d["queued_operations"]=[{"request_id":"q","operation_id":"CHG-20261201-004:hardening","requested_by":"u","owner_role":"senior-engineer","priority":"normal","requested_at":"2026-12-01T22:00:00Z","sequence":1,"operation":"wait","state":"queued"}]
  d["queue_sequence"]=1; self.assertIn("QUEUED_OPERATION_ALREADY_HAS_VERSION_RESERVATION",validate_lock(d,now=self.now))
 def test_open_lease_requires_exact_pr_and_ci_provenance(self):
  d=fixture(); lease=d["active_lease"]; entry=d["reservation_ledger"][0]
  lease.update({"pr_state":"open","pr_number":50,"pr_url":"https://github.com/artinrahimi81/White-P/pull/50","pr_head_sha":"b"*40,"pr_base_sha":"a"*40})
  entry.update({"pr_number":50,"pr_url":lease["pr_url"],"pr_head_sha":"b"*40,"pr_base_sha":"a"*40,"pr_ci_run_id":12345,"pr_ci_conclusion":"success"})
  self.assertEqual([],validate_lock(d,"artinrahimi81/White-P",self.now))

 def test_open_lease_rejects_null_head_sha_without_crashing(self):
  d=fixture(); lease=d["active_lease"]
  lease.update({"pr_state":"open","pr_number":50,"pr_url":"https://github.com/artinrahimi81/White-P/pull/50","pr_head_sha":None,"pr_base_sha":"a"*40})
  d["reservation_ledger"][0].update({"pr_number":50,"pr_url":lease["pr_url"],"pr_head_sha":None,"pr_base_sha":"a"*40,"pr_ci_run_id":12345,"pr_ci_conclusion":"success"})
  self.assertIn("LEASE_PR_IDENTITY_INVALID",validate_lock(d,now=self.now))

 def test_open_lease_rejects_stale_base_sha(self):
  d=fixture(); lease=d["active_lease"]
  lease.update({"pr_state":"open","pr_number":50,"pr_url":"https://github.com/artinrahimi81/White-P/pull/50","pr_head_sha":"b"*40,"pr_base_sha":"c"*40})
  d["reservation_ledger"][0].update({"pr_number":50,"pr_url":lease["pr_url"],"pr_head_sha":"b"*40,"pr_base_sha":"c"*40,"pr_ci_run_id":12345,"pr_ci_conclusion":"success"})
  self.assertIn("LEASE_PR_BASE_MISMATCH",validate_lock(d,now=self.now))

 def test_one_open_pr_limit_is_non_configurable(self):
  d=fixture(); d["queue_policy"]["max_open_coordinator_prs"]=2; self.assertIn("COORDINATOR_PR_LIMIT_MUST_REMAIN_ONE",validate_lock(d,now=self.now))
 def test_next_version_must_exceed_high_watermark(self):
  d=fixture(); d["next_patch_version"]="v 0.1.65"; self.assertIn("NEXT_PATCH_VERSION_NOT_MONOTONIC",validate_lock(d,now=self.now))
if __name__=="__main__": unittest.main()
