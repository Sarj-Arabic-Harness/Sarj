"""Counts and versioned regrades must not change the tested population."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest

from scripts.report_hosted_benchmark import aggregate, collect, sha256, render


class HostedReportingTests(unittest.TestCase):
    def mono_row(self,root,group):
        folder=self.fixture(root);folder.parent.rename(root/group)
        folder=root/group/folder.name
        r=json.loads((folder/'record.json').read_text())
        r.update(termination='final',final_response='استجابة فعلية',trace=[{'type':'ask_user','question':'ما المعلومة؟','reply':'هذه المعلومة.','delivered':True}],
                 task_snapshot={'agent_input':{'user_request':'طلب فعلي','context':''},'benchmark_metadata':{'underlying_case_id':'CASE-1'},'language':{'output':'ar'},'domain_context':{'pilot_family':'ES2'}})
        (folder/'record.json').write_text(json.dumps(r))
        (folder/'evaluation.json').write_text(json.dumps({'task_id':'fixture','task_success':None,'termination':'final','status':'pending_review','checks':{}}))
        return collect(root)

    def test_arabic_only_report_renders_real_interaction_without_inventing_a_pair(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);rows=self.mono_row(root,'arabic-ar')
            result=render(rows,root/'inspection')
            self.assertEqual(result['completed_versions'],1)
            page=(root/'inspection/REVIEW.html').read_text()
            for text in ['طلب فعلي','استجابة فعلية','ما المعلومة؟','هذه المعلومة.']:self.assertIn(text,page)
            self.assertEqual(result['outcomes'],{'pending':1})

    def test_paired_reference_report_still_rejects_an_incomplete_pair(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);rows=self.mono_row(root,'paired-ar')
            with self.assertRaisesRegex(ValueError,'matched pair is incomplete'):render(rows,root/'inspection')

    def test_current_arabic_run_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            folder=self.fixture(root)
            folder.parent.rename(root/'arabic-ar')
            rows=collect(root)
            self.assertEqual(len(rows),1)
            self.assertEqual(rows[0]['group'],'arabic-ar')

    def fixture(self, root):
        folder = root / "team-hybrid" / "trial-1"
        folder.mkdir(parents=True)
        record = {"task_id": "fixture", "team_record": {}, "task_snapshot": {}}
        grade = {"task_id": "fixture", "task_success": False}
        (folder / "record.json").write_text(json.dumps(record))
        (folder / "evaluation.json").write_text(json.dumps(grade))
        return folder

    def test_pending_is_not_pass_and_each_receipt_counts_once(self):
        rows = [{"group": "team-hybrid", "record": {"task_snapshot": {}},
                 "grade": {"task_success": value}, "regraded": False}
                for value in (True, False, None)]
        result = aggregate(rows)
        self.assertEqual(result["completed_versions"], 3)
        self.assertEqual(result["outcomes"], {"pass": 1, "fail": 1, "pending": 1})

    def test_regrade_requires_both_original_hashes_and_is_not_an_extra_trial(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            folder = self.fixture(root)
            replacement = root / "regrade" / "fixture"
            replacement.mkdir(parents=True)
            grade = {"task_id": "fixture", "task_success": None, "regrading": {
                "model_record_sha256": sha256(folder / "record.json"),
                "original_evaluation_sha256": sha256(folder / "evaluation.json")}}
            (replacement / "evaluation.json").write_text(json.dumps(grade))
            rows = collect(root, root / "regrade")
            self.assertEqual(len(rows), 1)
            self.assertTrue(rows[0]["regraded"])
            self.assertIsNone(rows[0]["grade"]["task_success"])
            for field in grade["regrading"]:
                tampered = deepcopy(grade)
                tampered["regrading"][field] = "0" * 64
                (replacement / "evaluation.json").write_text(json.dumps(tampered))
                with self.assertRaisesRegex(ValueError, "original native evidence"):
                    collect(root, root / "regrade")

    def test_duplicate_task_ids_cannot_inflate_population(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            folder = self.fixture(root)
            other = root / "government" / "trial-1"
            other.mkdir(parents=True)
            for name in ("record.json", "evaluation.json"):
                (other / name).write_bytes((folder / name).read_bytes())
            with self.assertRaisesRegex(ValueError, "Repeated task IDs"):
                collect(root)
