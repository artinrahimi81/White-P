import json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools.semantic_replay import ReplayConflict,STATUS_END,STATUS_START,FENCE,merge_append_only_text,merge_task_status,replay_file_map
def status(record): return "# Task Status\n\n"+STATUS_START+"\n"+FENCE+"json\n"+json.dumps(record,ensure_ascii=False,indent=2)+"\n"+FENCE+"\n"+STATUS_END+"\n"
class SemanticReplayTests(unittest.TestCase):
 def test_preserves_unrelated_current_main_change(self):
  r=replay_file_map({"task-status.md":"base","unrelated.md":"old"},{"task-status.md":"base","unrelated.md":"new-main"},{"task-status.md":"candidate","unrelated.md":"old"},{"task-status.md"})
  self.assertEqual("candidate",r["task-status.md"]); self.assertEqual("new-main",r["unrelated.md"])
 def test_merges_independent_task_status_fields(self):
  b=status({"task_id":"WP-X-001","graph_status":"in_progress","summary":{"attempts":0,"note":"base"}})
  c=status({"task_id":"WP-X-001","graph_status":"in_progress","summary":{"attempts":1,"note":"base"}})
  n=status({"task_id":"WP-X-001","graph_status":"in_progress","summary":{"attempts":0,"note":"candidate"}})
  m=merge_task_status(b,c,n); self.assertIn('"attempts": 1',m); self.assertIn('"note": "candidate"',m)
 def test_merges_independent_keyed_review_entries(self):
  b=status({"task_id":"WP-X-001","parameter_reviews":[{"parameter_id":"A-01","status":"pending"}]})
  c=status({"task_id":"WP-X-001","parameter_reviews":[{"parameter_id":"A-01","status":"pending"},{"parameter_id":"A-02","status":"passed"}]})
  n=status({"task_id":"WP-X-001","parameter_reviews":[{"parameter_id":"A-01","status":"pending"},{"parameter_id":"A-03","status":"passed"}]})
  m=merge_task_status(b,c,n); self.assertIn('"parameter_id": "A-02"',m); self.assertIn('"parameter_id": "A-03"',m)
 def test_rejects_conflicting_same_status_field(self):
  b=status({"task_id":"WP-X-001","graph_status":"in_progress"}); c=status({"task_id":"WP-X-001","graph_status":"done"}); n=status({"task_id":"WP-X-001","graph_status":"blocked"})
  with self.assertRaises(ReplayConflict): merge_task_status(b,c,n)
 def test_merges_distinct_append_only_suffixes(self):
  b="header\n"; self.assertEqual("header\nmain-entry\ncandidate-entry\n",merge_append_only_text(b,b+"main-entry\n",b+"candidate-entry\n","history.md"))
 def test_rejects_append_only_prefix_rewrite(self):
  with self.assertRaises(ReplayConflict): merge_append_only_text("header\nold\n","header\nedited\n","header\nold\nnew\n","history.md")
 def test_rejects_unclaimed_candidate_path(self):
  with self.assertRaises(ReplayConflict): replay_file_map({"a.py":"a","secret.py":"x"},{"a.py":"a","secret.py":"x"},{"a.py":"b","secret.py":"changed"},{"a.py"})
 def test_rejects_same_file_non_append_only_conflict(self):
  with self.assertRaises(ReplayConflict): replay_file_map({"src/a.py":"base"},{"src/a.py":"main"},{"src/a.py":"candidate"},{"src/a.py"})
if __name__=="__main__": unittest.main()
