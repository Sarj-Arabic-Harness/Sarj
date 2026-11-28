import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from scripts import judge_mini_recheck as gate


def judgement(citations, decision="pass"):
    return {"checks": {"format": {"verdict": decision, "evidence_ids": citations}}}


class MiniRecheckTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.output = Path(tmp.name)
        self.expectations = [{
            "section": "checks", "key": "format", "label": "Actual format",
            "expected": "pass", "citation_sets": [["final", "delivered"]],
        }]
        previous = gate.assess(judgement(["reference"]), self.expectations)
        self.cases = [
            {"case": n, "run_id": f"private-run-{n}", "expectations": self.expectations,
             "original_audit": previous} for n in (4, 2, 5, 1, 3)
        ]
        self.rows = [{"run_id": case["run_id"]} for case in self.cases]
        self.saved = {row["run_id"]: judgement(["final"]) for row in self.rows}
        self.ids = frozenset(self.saved)

    def run_controller(self, before, after=None, *, result=0, execute=True, limit=None):
        snapshots = [before] if after is None else [before, after]
        if execute:
            (self.output / "recheck").mkdir(exist_ok=True)
        with (
            patch.object(gate, "load_baseline", return_value=(self.cases, self.rows)),
            patch.object(gate, "read_revised", side_effect=snapshots),
            patch.object(gate.worker, "run", return_value=result) as worker_run,
            redirect_stdout(io.StringIO()),
        ):
            code = gate.run_gated(self.output, execute=execute, workers=2, limit=limit)
        return code, [call.kwargs for call in worker_run.call_args_list]

    def report(self):
        path, = self.output.glob("reports/*/five-case-recheck.json")
        for run_id in self.ids:
            self.assertNotIn(run_id, path.read_text())
        return gate.study.read_json(path)

    def test_requires_actual_evidence_and_matching_value(self):
        self.expectations[0]["citation_sets"].append(["invocation", "log"])
        for cites, value, supported in [
            (["reference", "invocation"], "pass", False),
            (["final"], "pass", False),
            (["delivered", "log"], "fail", True),
            (["final", "invocation"], "pass", True),
        ]:
            with self.subTest(cites=cites, value=value):
                result, = gate.assess(judgement(cites, value), self.expectations)
                self.assertEqual(result["citation_supported"], supported)
                self.assertEqual(result["matched"], supported and value == "pass")

    def test_missing_quality_and_zero_quality_are_distinct(self):
        exp = [{"section": "quality", "key": "clarity", "label": "Clarity", "expected": 0,
                "citation_sets": [["end"]]}]
        for score in [None, 0, 1]:
            verdict = {"quality": {"clarity": {"score": score, "evidence_ids": ["end"]}}}
            self.assertEqual(gate.assess(verdict, exp)[0]["matched"], score == 0)

    def test_runs_exact_five_then_releases_full_queue_with_same_provider_state(self):
        code, calls = self.run_controller({}, self.saved)
        self.assertEqual(code, 0)
        self.assertEqual(len(calls), 2)
        self.assertEqual(calls[0]["only_run_ids"], self.ids)
        self.assertNotIn("only_run_ids", calls[1])
        self.assertIs(calls[0]["provider_state"], calls[1]["provider_state"])
        self.assertTrue(all(c["execute"] and c["workers"] == 2 for c in calls))
        report = self.report()
        self.assertEqual(report["status"], "passed")
        self.assertEqual(report["remaining_disagreements"], 0)

    def test_revised_citation_disagreement_pauses_full_queue(self):
        wrong = dict(self.saved)
        wrong[self.rows[0]["run_id"]] = judgement(["reference"])
        code, calls = self.run_controller({}, wrong)
        self.assertEqual(code, 3)
        self.assertEqual(len(calls), 1)
        self.assertEqual(self.report()["remaining_disagreements"], 1)
        code, calls = self.run_controller(wrong)
        self.assertEqual((code, calls), (3, []))

    def test_partial_payment_or_interruption_never_releases_queue(self):
        partial = dict(list(self.saved.items())[:2])
        code, calls = self.run_controller({}, partial, result=2)
        self.assertEqual(code, 2)
        self.assertEqual(len(calls), 1)
        self.assertEqual(self.report()["status"], "pending")

    def test_partial_disagreement_holds_outstanding_rechecks_and_full_queue_on_resume(self):
        partial = dict(list(self.saved.items())[:4])
        partial[self.rows[0]["run_id"]] = judgement(["reference"])
        code, calls = self.run_controller(partial, execute=False)
        self.assertEqual((code, calls), (3, []))
        self.assertFalse((self.output / "reports").exists())

        code, calls = self.run_controller({}, partial, limit=4)
        self.assertEqual((code, len(calls)), (3, 1))
        report = self.report()
        self.assertEqual((report["status"], report["saved"], report["pending_trials"]),
                         ("review_required", 4, 1))
        self.assertEqual((report["reviewed_items"], report["remaining_disagreements"]), (4, 1))
        self.assertEqual(sum(case["revised"] is None for case in report["cases"]), 1)
        code, calls = self.run_controller(partial)
        self.assertEqual((code, calls), (3, []))

    def test_limit_applies_to_new_calls_across_both_stages(self):
        before = dict(list(self.saved.items())[:2])
        code, calls = self.run_controller(before, self.saved, limit=4)
        self.assertEqual(code, 0)
        self.assertEqual([x["limit"] for x in calls], [4, 1])
        code, calls = self.run_controller(before, self.saved, limit=3)
        self.assertEqual((code, len(calls)), (0, 1))
        code, calls = self.run_controller({}, before, limit=2)
        self.assertEqual((code, len(calls)), (0, 1))
        self.assertEqual(self.report()["status"], "pending")

    def test_resume_reuses_verified_five(self):
        code, calls = self.run_controller(self.saved)
        self.assertEqual((code, len(calls)), (0, 1))
        self.assertNotIn("only_run_ids", calls[0])

    def test_preview_leaves_files_untouched(self):
        code, calls = self.run_controller({}, execute=False)
        self.assertEqual(code, 0)
        self.assertEqual(len(calls), 1)
        self.assertFalse(calls[0]["execute"])
        self.assertEqual(calls[0]["only_run_ids"], self.ids)
        self.assertEqual(list(self.output.iterdir()), [])

    def test_live_gate_blocks_a_second_controller_between_stages(self):
        (self.output / "recheck").mkdir()
        with (self.output / "recheck" / "gate-run.lock").open("a") as lock:
            gate.fcntl.flock(lock, gate.fcntl.LOCK_EX | gate.fcntl.LOCK_NB)
            with self.assertRaises(BlockingIOError):
                self.run_controller({}, self.saved)
        self.assertFalse((self.output / "reports").exists())

    def test_changed_or_missing_manifest_blocks_generation(self):
        (self.output / "recheck").mkdir()
        for exists in (False, True):
            if exists:
                (self.output / "recheck" / "baseline-five.json").write_text("{}")
            with patch.object(gate.worker, "run") as run:
                with self.assertRaisesRegex(ValueError, "audit manifest"):
                    gate.run_gated(self.output, execute=True)
                run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
