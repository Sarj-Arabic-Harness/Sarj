import contextlib
import csv
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from uuid import UUID

from evaluation.check_functions import digest
from scripts import evaluate_saved_trials as cli


def read_csv(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


class OfflineStudyCliTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.output = self.root / "study"
        self.index = self.root / "index.csv"
        root_patch = patch.object(cli, "ROOT", self.root)
        root_patch.start()
        self.addCleanup(root_patch.stop)
        entries = [self.make_trial(1, "pending_review"), self.make_trial(2, "fail")]
        self.pending_id = entries[0]["run_id"]
        with self.index.open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(entries[0]))
            writer.writeheader()
            writer.writerows(entries)

    def make_trial(self, trial_number, grade):
        run_id = str(UUID(int=trial_number))
        task_id = f"fixture-{trial_number}"
        folder = self.root / "runs" / run_id
        folder.mkdir(parents=True)
        identity = dict(task_id=task_id, run_id=run_id, trial_index=1, pack_id="fixture", termination="final")
        task = {"task_id": task_id, "agent_input": {"user_request": "هل اكتمل الطلب؟"},
                "evaluation": {"checks": [{"id": "answer", "required": True, "rule": "Describe the confirmed status."}]}}
        record = {**identity, "agent": {"model": "fixture-agent"}, "task_snapshot": task,
                  "trace": [{"seq": 1, "type": "final", "content": "تم الطلب.", "delivered": True}]}
        evaluation = {**identity, "domain": "commercial", "checks": {"answer": {"status": grade}},
                      "status": "scored" if grade == "fail" else grade,
                      "task_success": False if grade == "fail" else None}
        receipt = {"record_sha256": digest(record), "evaluation_sha256": digest(evaluation)}
        for name, doc in (("record", record), ("evaluation", evaluation), ("complete", receipt)):
            (folder / f"{name}.json").write_text(json.dumps(doc), encoding="utf-8")
        return dict(run_id=run_id, task_id=task_id, trial_index=1, pack="fixture",
                    domain=evaluation["domain"], model="fixture-agent", grade=grade, termination="final",
                    attempt_path_relative_to_sarj_main_500=str(folder.relative_to(self.root)), **receipt)

    def invoke(self, command, *args):
        text = io.StringIO()
        argv = ["evaluate_saved_trials.py", command, "--output", str(self.output), *args]
        with patch.object(sys, "argv", argv), contextlib.redirect_stdout(text):
            cli.main()
        return text.getvalue()

    def prepare(self):
        self.invoke("prepare", "--index", str(self.index))

    def overall(self, directory):
        rows = read_csv(directory / "strict_outcomes.csv")
        return next(r for r in rows if r["model"] == "" and r["domain"] == "")

    @patch("evaluation.offline_judge.http.client.HTTPSConnection")
    def test_prepare_dry_judge_execute_resume_and_report(self, https):
        self.prepare()
        baseline = self.overall(self.output / "reports/baseline")
        self.assertEqual((baseline["failed"], baseline["pending_review"], baseline["strict_pass_rate"]), ("1", "1", ""))
        args = ("--model", "fixture-judge", "--split", "all")
        with patch.dict(os.environ, {}, clear=True):
            self.assertIn("1 requests planned", self.invoke("judge", *args))
            https.assert_not_called()
            self.assertFalse((self.output / "judgments").exists())
            with self.assertRaisesRegex(ValueError, "OPENAI_API_KEY"):
                self.invoke("judge", *args, "--execute")
            https.assert_not_called()

        answer = {"checks": {"answer": {"verdict": "pass", "reason": "Status explicitly communicated.",
                                        "evidence_ids": ["event-1"]}}, "quality": {}}
        response = https.return_value.getresponse.return_value
        response.status = 200
        response.read.return_value = json.dumps({"choices": [{"finish_reason": "stop",
            "message": {"role": "assistant", "content": json.dumps(answer)}}]}).encode()
        with patch.dict(os.environ, {"OPENAI_API_KEY": "fixture-key"}, clear=True):
            self.invoke("judge", *args, "--execute")
        https.return_value.request.assert_called_once()
        with patch.dict(os.environ, {}, clear=True):
            self.assertIn("0 requests planned", self.invoke("judge", *args, "--execute"))
        https.return_value.request.assert_called_once()

        self.invoke("report", "--model", "fixture-judge")
        directory = self.output / "reports" / cli.revision("fixture-judge")
        after = self.overall(directory)
        self.assertEqual((after["passed"], after["failed"], after["pending_review"]), ("1", "1", "0"))
        self.assertEqual(float(after["strict_pass_rate"]), 0.5)
        self.assertEqual(self.overall(self.output / "reports/baseline"), baseline)
        votes = read_csv(directory / "judge-validation.csv")
        self.assertEqual({(v["sample_id"], v["check_id"], v["verdict"]) for v in votes},
                         {(self.pending_id, "answer", "pass"), (self.pending_id, "strict_success", "pass")})
        self.assertTrue(all(r["verdict"] == "" for r in read_csv(self.output / "validation-human-a.csv")))
        destination = self.output / "judgments" / cli.revision("fixture-judge") / (self.pending_id + ".json")
        saved = json.loads(destination.read_text())
        saved["verdict"]["checks"]["answer"]["evidence_ids"] = ["invented"]
        destination.write_text(json.dumps(saved))
        with self.assertRaisesRegex(ValueError, "evidence IDs"):
            self.invoke("report", "--model", "fixture-judge")

    def test_refuses_changed_raw_evidence_and_discards_partial_preparation(self):
        path = self.root / "runs" / self.pending_id / "record.json"
        record = json.loads(path.read_text())
        record["trace"] = []
        path.write_text(json.dumps(record))
        with self.assertRaisesRegex(ValueError, "record digest mismatch"):
            self.prepare()
        self.assertFalse(self.output.exists())
        self.assertEqual(list(self.root.glob(".preparing-offline-eval-*")), [])

    @patch("evaluation.offline_judge.http.client.HTTPSConnection")
    def test_refuses_changed_packet_before_submission(self, https):
        self.prepare()
        path = self.output / "packets" / (self.pending_id + ".json")
        packet = json.loads(path.read_text())
        packet["checks"]["answer"]["rule"] = "Changed rubric."
        path.write_text(json.dumps(packet))
        with patch.dict(os.environ, {"OPENAI_API_KEY": "fixture-key"}, clear=True):
            with self.assertRaisesRegex(ValueError, "packet differs"):
                self.invoke("judge", "--model", "fixture-judge", "--execute", "--split", "all")
        https.assert_not_called()


if __name__ == "__main__":
    unittest.main()
