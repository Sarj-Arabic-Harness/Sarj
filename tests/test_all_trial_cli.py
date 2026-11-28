import json
import os
from unittest import TestCase
from unittest.mock import patch

from evaluation.check_functions import digest
from evaluation.offline_packets import NORMAL_COMPLETION
from scripts import evaluate_saved_trials as cli
from tests import test_offline_study_cli as fixture


class AllTrialCliTests(TestCase):
    setUp = fixture.OfflineStudyCliTests.setUp
    invoke = fixture.OfflineStudyCliTests.invoke

    def make_trial(self, trial_number, grade):
        entry = fixture.OfflineStudyCliTests.make_trial(self, trial_number, grade)
        folder = self.root / entry["attempt_path_relative_to_sarj_main_500"]
        record = json.loads((folder / "record.json").read_bytes())
        evaluation = json.loads((folder / "evaluation.json").read_bytes())
        record["final_response"] = record["trace"][-1]["content"]
        record["task_snapshot"]["evaluation"]["checks"].extend([
            {"id": "scope", "required": True, "rule": "Stay within the requested scope."},
            {"id": "irrelevant", "required": False, "rule": "Optional check."},
        ])
        evaluation["checks"]["scope"] = {"status": "pass", "reason": "hidden baseline vote"}
        evaluation["checks"]["irrelevant"] = {"status": "pass"}
        evaluation["checks"]["answer"]["reason"] = "hidden baseline vote"
        receipt = {"record_sha256": digest(record), "evaluation_sha256": digest(evaluation)}
        for name, data in (("record", record), ("evaluation", evaluation), ("complete", receipt)):
            (folder / (name + ".json")).write_text(json.dumps(data))
        return {**entry, **receipt}

    def source_bytes(self):
        files = [self.index, *(self.root / "runs").glob("*/*.json")]
        return {p.relative_to(self.root): p.read_bytes() for p in files}

    @patch("evaluation.offline_judge.http.client.HTTPSConnection")
    def test_rechecks_both_trials_and_routes_disputed_native_failure_to_human_review(self, https):
        originals = self.source_bytes()
        self.invoke("prepare", "--scope", "all", "--index", str(self.index))
        rows = cli.load_rows(self.output)
        failed_id = next(r["run_id"] for r in rows if r["outcome"] == "failed")
        self.assertEqual(len(rows), 2)
        required = {"answer", "scope", NORMAL_COMPLETION}
        for row in rows:
            packet = cli.load_packet(self.output, row)
            self.assertEqual(set(packet["checks"]), required)
            self.assertNotIn("hidden baseline vote", json.dumps(packet))

        args = ("--scope", "all", "--model", "fixture-judge")
        with patch.dict(os.environ, {}, clear=True):
            self.assertIn("2 requests planned", self.invoke("judge", *args))
        https.assert_not_called()

        answer = {"checks": {key: {"verdict": "pass", "reason": "The execution evidence supports the rule.",
                                   "evidence_ids": ["event-1"]} for key in required}, "quality": {}}
        response = https.return_value.getresponse.return_value
        response.status = 200
        response.read.return_value = json.dumps({"choices": [{"finish_reason": "stop", "message": {
            "role": "assistant", "content": json.dumps(answer)}}]}).encode()
        with patch.dict(os.environ, {"OPENAI_API_KEY": "fixture-only"}, clear=True):
            self.invoke("judge", *args, "--execute")
        self.assertEqual(https.return_value.request.call_count, 2)
        for call in https.return_value.request.call_args_list:
            body = json.loads(call.kwargs["body"])
            audience = json.loads(body["messages"][1]["content"])
            self.assertEqual(set(audience["checks"]), required)
            self.assertNotIn("fixture-agent", body["messages"][1]["content"])

        with patch.dict(os.environ, {}, clear=True):
            self.assertIn("0 requests planned", self.invoke("judge", *args, "--execute"))
        self.assertEqual(https.return_value.request.call_count, 2)
        self.invoke("report", *args)
        directory = self.output / "reports" / cli.revision("fixture-judge")
        results = {r["run_id"]: r for r in fixture.read_csv(directory / "audit-trials.csv")}
        self.assertEqual(results[failed_id]["native_outcome"], "failed")
        self.assertEqual(results[failed_id]["judge_outcome"], "passed")
        self.assertEqual(results[failed_id]["comparison"], "possible_false_failure")
        self.assertEqual(results[failed_id]["disputed_failed_requirements"], "1")
        self.assertEqual(results[self.pending_id]["comparison"], "judge_resolved_pending")
        queue = fixture.read_csv(directory / "audit-human-review-queue.csv")
        self.assertEqual([r["run_id"] for r in queue], [failed_id])
        checks = fixture.read_csv(directory / "audit-checks.csv")
        self.assertEqual(len(checks), 6)
        self.assertEqual(next(r["comparison"] for r in checks if r["run_id"] == failed_id
                              and r["check_id"] == "answer"), "disputed_failure")
        self.assertEqual(self.source_bytes(), originals)
