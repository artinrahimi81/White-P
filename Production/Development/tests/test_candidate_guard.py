import contextlib, hashlib, io, json, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from tools.candidate_guard import main
TASK_ID="WP-MODEL-001"; ROLE_ID="project-structure-engineer"; BASE_SHA="a"*40
VALID_MODE="same_assistant_sequential_role_scoped_pass"
START="<!-- WHITEP_TASK_STATUS_RECORD_START -->"; END="<!-- WHITEP_TASK_STATUS_RECORD_END -->"
def make_record(*,state="active",activation_count=1,execution_mode=VALID_MODE,task_id=TASK_ID,base_sha=BASE_SHA,snapshot_sha=BASE_SHA,source_sha=BASE_SHA,roles=None):
    if roles is None:
        roles=[{"role_id":ROLE_ID,"state":state,"normal_activation_count":activation_count,"execution_mode":execution_mode}]
    return {"schema_version":"1.4","task_id":task_id,"source_baseline":{"main_commit_sha":source_sha},
            "execution_plan":{"team_execution":{"base_main_sha":base_sha,"snapshot_commit_sha":snapshot_sha}},"agent_reviews":roles}
def render_status(record):
    fence=chr(96)*3
    return START+"\n"+fence+"json\n"+json.dumps(record,ensure_ascii=False,indent=2)+"\n"+fence+"\n"+END+"\n"
def blob_sha(raw):
    return hashlib.sha1(f"blob {len(raw)}\0".encode("ascii")+raw,usedforsecurity=False).hexdigest()
class CandidateGuardTests(unittest.TestCase):
    def run_guard(self,record,*,expected_task_id=TASK_ID,expected_base=BASE_SHA,expected_blob_override=None,role_id=ROLE_ID):
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/"task-status.md"; raw=render_status(record).encode("utf-8"); path.write_bytes(raw)
            expected_blob=expected_blob_override or blob_sha(raw)
            args=[str(path),"--role-id",role_id,"--expected-task-id",expected_task_id,"--expected-status-blob-sha",expected_blob,"--expected-base-main-sha",expected_base]
            stdout=io.StringIO(); stderr=io.StringIO()
            with contextlib.redirect_stdout(stdout),contextlib.redirect_stderr(stderr): result=main(args)
            return result,stdout.getvalue(),stderr.getvalue()
    def test_active_role_with_exact_task_blob_and_base_passes(self):
        result,out,err=self.run_guard(make_record())
        self.assertEqual(0,result); self.assertIn("Candidate Activation Gate: PASS",out); self.assertEqual("",err)
    def test_queued_role_fails_activation_gate(self):
        result,out,err=self.run_guard(make_record(state="queued",activation_count=0,execution_mode="not_run"))
        self.assertEqual(1,result); self.assertIn("ROLE_NOT_ACTIVATED",out)
    def test_active_role_with_zero_activation_count_fails(self):
        result,out,err=self.run_guard(make_record(activation_count=0))
        self.assertEqual(1,result); self.assertIn("ROLE_NOT_ACTIVATED",out)
    def test_active_role_with_not_run_execution_mode_fails(self):
        result,out,err=self.run_guard(make_record(execution_mode="not_run"))
        self.assertEqual(1,result); self.assertIn("ROLE_NOT_ACTIVATED",out)
    def test_duplicate_role_records_fail_closed(self):
        role={"role_id":ROLE_ID,"state":"active","normal_activation_count":1,"execution_mode":VALID_MODE}
        result,out,err=self.run_guard(make_record(roles=[role,role]))
        self.assertEqual(1,result); self.assertIn("ROLE_RECORD_CARDINALITY",out)
    def test_mismatched_task_id_is_rejected(self):
        result,out,err=self.run_guard(make_record(),expected_task_id="WP-IDENTITY-001")
        self.assertEqual(2,result); self.assertIn("TASK_ID_MISMATCH",err)
    def test_mismatched_status_blob_sha_is_rejected(self):
        result,out,err=self.run_guard(make_record(),expected_blob_override="b"*40)
        self.assertEqual(2,result); self.assertIn("TASK_STATUS_BLOB_SHA_MISMATCH",err)
    def test_mismatched_base_main_sha_is_rejected(self):
        result,out,err=self.run_guard(make_record(),expected_base="b"*40)
        self.assertEqual(2,result); self.assertIn("TASK_BASE_SHA_MISMATCH",err)
    def test_snapshot_sha_must_match_immutable_base(self):
        result,out,err=self.run_guard(make_record(snapshot_sha="b"*40))
        self.assertEqual(2,result); self.assertIn("TASK_SNAPSHOT_SHA_MISMATCH",err)
    def test_source_baseline_sha_must_match_immutable_base(self):
        result,out,err=self.run_guard(make_record(source_sha="b"*40))
        self.assertEqual(2,result); self.assertIn("TASK_SOURCE_BASE_SHA_MISMATCH",err)
    def test_invalid_expected_sha_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/"task-status.md"; path.write_text(render_status(make_record()),encoding="utf-8")
            stderr=io.StringIO()
            with contextlib.redirect_stderr(stderr): result=main([str(path),"--role-id",ROLE_ID,"--expected-status-blob-sha","invalid"])
        self.assertEqual(2,result); self.assertIn("EXPECTED_SHA_INVALID",stderr.getvalue())
    def test_manual_workflow_declares_all_exact_inputs_and_runs_guard(self):
        workflow=ROOT.parents[1]/".github"/"workflows"/"candidate-activation-gate.yml"
        text=workflow.read_text(encoding="utf-8")
        for token in ("push:","branches: [main]","workflow_dispatch:","task_id:","role_id:","task_status_source_commit_sha:","task_status_blob_sha:","immutable_base_sha:","candidate_guard.py","candidate_activation_gate.py","git rev-parse","GITHUB_RUN_ID","GITHUB_SHA","GITHUB_STEP_SUMMARY"):
            self.assertIn(token,text)
if __name__=="__main__": unittest.main(verbosity=2)
