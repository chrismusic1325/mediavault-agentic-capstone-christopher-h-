"""Unit fixtures only. These are not holdout executions or semantic judge scores."""
import copy, hashlib, json, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from scripts.score_holdout import DIMENSIONS, TASKS, score_report

class TestReport(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        self.rows=[]
        for task in TASKS:
            raw=f"{task}.txt"
            payload=f"unit-fixture only {task}".encode()
            (self.root/raw).write_bytes(payload)
            self.rows.append(dict(task_id=task, evidence_kind="live_agent_run", judge="unit fixture validator", raw_file=raw, raw_sha256=hashlib.sha256(payload).hexdigest(), deterministic_gates={"schema":True}, scores={dim:{"value":3,"rationale":"unit fixture marker"} for dim in DIMENSIONS}))
    def tearDown(self):
        self.tmp.cleanup()
    def validate(self): return score_report(self.rows,self.root)
    def test_all_six(self): self.assertEqual(self.validate()["passed"],6)
    def test_bad_gate(self):
        self.rows[0]["deterministic_gates"]["schema"]=False
        self.assertEqual(self.validate()["passed"],5)
    def test_dimension_floor(self):
        self.rows[0]["scores"]["correctness"]["value"]=2
        for dim in DIMENSIONS[1:]: self.rows[0]["scores"][dim]["value"]=4
        self.assertEqual(self.validate()["passed"],5)
    def test_missing(self):
        self.rows.pop()
        with self.assertRaises(ValueError): self.validate()
    def test_duplicate(self):
        self.rows[-1]=copy.deepcopy(self.rows[0])
        with self.assertRaises(ValueError): self.validate()
    def test_bad_hash(self):
        self.rows[0]["raw_sha256"]="0"*64
        with self.assertRaises(ValueError): self.validate()
    def test_fixture_label(self):
        self.rows[0]["evidence_kind"]="fixture"
        with self.assertRaises(ValueError): self.validate()
    def test_invalid_score(self):
        self.rows[0]["scores"]["groundedness"]["value"]=True
        with self.assertRaises(ValueError): self.validate()
    def test_missing_judge(self):
        self.rows[0]["judge"]=""
        with self.assertRaises(ValueError): self.validate()
    def test_wrong_dimension(self):
        self.rows[0]["scores"].pop("review_quality")
        with self.assertRaises(ValueError): self.validate()
    def test_traversal(self):
        self.rows[0]["raw_file"]="../outside"
        with self.assertRaises(ValueError): self.validate()
    def test_missing_rationale(self):
        self.rows[0]["scores"]["groundedness"]["rationale"]=""
        with self.assertRaises(ValueError): self.validate()

if __name__=="__main__":unittest.main()
