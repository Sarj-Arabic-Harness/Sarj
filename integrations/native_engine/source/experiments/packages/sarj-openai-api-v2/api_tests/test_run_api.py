"""Offline CLI orchestration tests; all provider and model-loop calls are mocked."""
import contextlib
from copy import deepcopy
import io
import json
import os
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import run_api as cli
from colab_workflow import ColabWorkflow, write_json, sha256


SECRET = "sk-offline-test-secret-never-persist"


class Ledger:
    def __init__(self):
        self.halted = False
        self.entries = []

    def summary(self):
        return {"entries": deepcopy(self.entries), "halted": self.halted,
                "limit_usd": 5, "estimated_standard_usd": 0}


def response(model, content="جاهز"):
    return {"id": "resp_offline", "object": "response", "model": model,
        "status": "completed", "error": None, "incomplete_details": None,
        "output": [{"type": "message", "id": "msg_offline", "role": "assistant", "status": "completed",
                    "content": [{"type": "output_text", "text": json.dumps({"type": "final", "content": content}, ensure_ascii=False), "annotations": []}]}],
        "usage": {"input_tokens": 100, "output_tokens": 20, "total_tokens": 120,
                  "input_tokens_details": {"cached_tokens": 0}, "output_tokens_details": {"reasoning_tokens": 0}}}


class Trial:
    def __init__(self, task_id, reply="أرسلت الاستفتاء قبل 17 يومًا."):
        self.task_id = task_id
        self.reply = reply
        self.trace = []
        self.state = {}
        self.termination = None
        self.interpreter = SimpleNamespace(usage={"calls": 1, "input_tokens": 10, "output_tokens": 10})
        self.actions = []

    def step(self, action):
        self.actions.append(action)
        self.trace.append({"actor": "user", "kind": "user_message",
                           "payload": {"source": "simulator", "content": self.reply}})

    def record(self):
        if self.termination is None:
            raise ValueError("An active diagnostic trial cannot produce a final run record")
        return {"task": {"task_id": self.task_id}, "trace": self.trace}


class CLITests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.output = self.root / "results"
        self.ledger = Ledger()
        self.captured = io.StringIO()
        self.redirect = contextlib.redirect_stdout(self.captured)
        self.redirect.__enter__()
        self.addCleanup(self.redirect.__exit__, None, None, None)

    def check_no_secret(self):
        self.assertNotIn(SECRET, self.captured.getvalue())
        for path in self.root.rglob("*"):
            if path.is_file() and path.suffix in (".json", ".log", ".txt"):
                self.assertNotIn(SECRET, path.read_text())

    def post(self, payload, folder, key, ledger, *, timeout, role="agent"):
        self.assertEqual(key, SECRET)
        self.assertIs(ledger, self.ledger)
        self.assertEqual(role, "smoke")
        result = response(payload["model"])
        cli.write(Path(folder) / "request.json", payload)
        cli.write(Path(folder) / "response.raw.json", result)
        return {"response": result}

    def patches_for_batch(self, loop=None, evaluate=None):
        stack = contextlib.ExitStack()
        self.addCleanup(stack.close)
        stack.enter_context(patch.object(cli, "package_hashes", return_value={"frozen.py": "0" * 64}))
        stack.enter_context(patch.object(cli, "load_case", side_effect=lambda task: {
            "task_id": task, "protocol": {"limits": {"max_agent_steps": 20, "max_tool_calls": 12}}}))
        make = stack.enter_context(patch.object(cli, "make_trial", side_effect=lambda task, *args, **kwargs: Trial(task)))
        model_loop = stack.enter_context(patch.object(cli, "run_api_loop", side_effect=loop or self.loop))
        evaluator = stack.enter_context(patch.object(cli, "evaluate_record", side_effect=evaluate or self.evaluate))
        return make, model_loop, evaluator

    def loop(self, trial, folder, *, model, post):
        summary = {"termination": {"status": "final", "reason": "review pending"},
                   "evaluation_eligible": True, "model_calls": 1, "tool_calls": 0,
                   "user_turns": 0, "final_answer": "إجابة للمراجعة"}
        cli.write(folder / "record.json", {"task": {"task_id": trial.task_id}, "evaluation_eligible": True})
        cli.write(folder / "summary.json", summary)
        return summary

    @staticmethod
    def evaluate(record, summary):
        return {"evaluation_status": "pending_review", "task_success": None,
                "checks": {"semantic_answer": {"passed": None}, "state": {"passed": True}}}

    def test_exactly_ten_unique_frozen_tasks(self):
        tasks = cli.task_ids()
        self.assertEqual(len(tasks), 10)
        self.assertEqual(len(set(tasks)), 10)
        self.assertEqual(sum(t.startswith("ISL") for t in tasks), 5)
        self.assertEqual(sum(t.startswith("COM") for t in tasks), 5)

    def test_preflight_twenty_rows_without_key_or_network(self):
        with patch.object(cli, "verify_sources"), patch.object(cli, "post_response") as post, patch.object(cli, "make_trial") as make:
            self.assertEqual(cli.preflight(self.output), 0)
        result = json.loads((self.output / "preflight.json").read_text())
        self.assertEqual(len(result["cases"]), 20)
        self.assertEqual(result["api_calls"], 0)
        self.assertFalse(result["gpu_required"])
        post.assert_not_called()
        make.assert_not_called()

    def test_smoke_expected_reply_is_frozen_seventeen_days(self):
        task = next(p["task"] for p in cli.list_profiles() if p["task"]["task_id"] == "ISL-GI-001-ar")
        replies = [r["reply"] for r in task["user_simulator"]["response_rules"] if r["id"] == "disclose_elapsed_days"]
        self.assertEqual(replies, ["أرسلت الاستفتاء قبل 17 يومًا."])
        trial = Trial("ISL-GI-001-ar", replies[0])
        with patch.object(cli, "post_response", side_effect=self.post) as post, patch.object(cli, "make_trial", return_value=trial) as make:
            self.assertEqual(cli.smoke(self.output, self.ledger, SECRET), 0)
        self.assertEqual(post.call_count, 2)
        self.assertEqual(trial.actions, [{"type": "ask_user", "question": "كم مضى منذ إرسال الاستفتاء؟"}])
        result = json.loads((self.output / "smoke.json").read_text())
        self.assertTrue(result["passed"])
        self.assertTrue(result["interpreter_check"]["passed"])
        self.assertIsNone(result["benchmark_task_score"])
        probe = json.loads((self.output / "interpreter/routing-probe.json").read_text())
        self.assertTrue(probe["diagnostic_only"])
        self.assertIsNone(probe["benchmark_task_score"])
        self.assertFalse((self.output / "interpreter/record.json").exists())
        self.assertEqual(list(result["model_checks"]), list(cli.MODELS))
        make.assert_called_once()
        self.check_no_secret()

    def test_smoke_model_contract_failure_prevents_interpreter(self):
        def bad(*args, **kwargs):
            result = self.post(*args, **kwargs)
            result["response"] = response(args[0]["model"], "not ready")
            return result
        with patch.object(cli, "post_response", side_effect=bad) as post, patch.object(cli, "make_trial") as make:
            self.assertEqual(cli.smoke(self.output, self.ledger, SECRET), 3)
        self.assertEqual(post.call_count, 1)
        make.assert_not_called()
        self.assertFalse(json.loads((self.output / "smoke.json").read_text())["passed"])

    def test_smoke_wrong_simulator_fact_fails(self):
        with patch.object(cli, "post_response", side_effect=self.post), patch.object(cli, "make_trial", return_value=Trial("ISL-GI-001-ar", "18 يومًا")):
            self.assertEqual(cli.smoke(self.output, self.ledger, SECRET), 3)
        result = json.loads((self.output / "smoke.json").read_text())
        self.assertFalse(result["passed"])
        self.assertFalse(result["interpreter_check"]["passed"])

    def test_smoke_provider_error_saves_partial_evidence_no_key(self):
        with patch.object(cli, "post_response", side_effect=RuntimeError(SECRET)), self.assertRaises(RuntimeError):
            cli.smoke(self.output, self.ledger, SECRET)
        self.assertFalse(json.loads((self.output / "smoke.json").read_text())["passed"])
        self.assertTrue((self.output / "budget-summary.json").is_file())
        self.check_no_secret()

    def test_full_batch_has_twenty_unique_pending_rows(self):
        make, loop, evaluate = self.patches_for_batch()
        self.assertEqual(cli.run_batch(self.output, self.ledger, SECRET, list(cli.MODELS)), 0)
        result = json.loads((self.output / "batch.json").read_text())
        self.assertTrue(result["all_tasks_attempted"])
        self.assertEqual(result["human_review"], "pending")
        self.assertEqual(result["not_attempted"], [])
        self.assertEqual(len(result["results"]), 20)
        self.assertEqual(len({(r["model"], r["task_id"]) for r in result["results"]}), 20)
        self.assertTrue(all(r["task_success"] is None and r["evaluation_status"] == "pending_review" for r in result["results"]))
        self.assertEqual(make.call_count, 20)
        self.assertEqual(loop.call_count, 20)
        self.assertEqual(evaluate.call_count, 20)
        self.assertEqual(len(list(self.output.glob("*/*/record.json"))), 20)
        self.check_no_secret()

    def test_ineligible_run_stops_remaining_nineteen(self):
        def broken(trial, folder, **kwargs):
            summary = self.loop(trial, folder, **kwargs)
            summary["evaluation_eligible"] = False
            summary["termination"] = {"status": "api_error"}
            return summary
        _, loop, _ = self.patches_for_batch(loop=broken, evaluate=lambda *args: {
            "evaluation_status": "infrastructure_error", "task_success": None, "checks": {}})
        self.assertEqual(cli.run_batch(self.output, self.ledger, SECRET, list(cli.MODELS)), 3)
        result = json.loads((self.output / "batch.json").read_text())
        self.assertEqual(loop.call_count, 1)
        self.assertEqual(len(result["results"]), 1)
        self.assertEqual(len(result["not_attempted"]), 19)
        self.assertFalse(result["all_tasks_attempted"])

    def test_budget_halt_before_first_task_starts_no_model(self):
        self.ledger.halted = True
        _, loop, _ = self.patches_for_batch()
        self.assertEqual(cli.run_batch(self.output, self.ledger, SECRET, list(cli.MODELS)), 3)
        loop.assert_not_called()
        result = json.loads((self.output / "batch.json").read_text())
        self.assertEqual(len(result["not_attempted"]), 20)
        self.assertEqual(result["stopped_reason"], "shared_budget_guard_halted")

    def test_budget_exception_saves_partial_batch(self):
        self.patches_for_batch(loop=lambda *args, **kwargs: (_ for _ in ()).throw(cli.BudgetExceeded("limit")))
        with self.assertRaises(cli.BudgetExceeded):
            cli.run_batch(self.output, self.ledger, SECRET, list(cli.MODELS))
        self.assertTrue((self.output / "batch.json").is_file())
        self.assertTrue((self.output / "budget-summary.json").is_file())
        self.assertTrue(next(self.output.glob("*/*/costs.json")).is_file())

    def test_evaluator_error_stops_batch(self):
        _, loop, _ = self.patches_for_batch(evaluate=lambda *args: {
            "evaluation_status": "evaluator_error", "task_success": None, "checks": {}})
        self.assertEqual(cli.run_batch(self.output, self.ledger, SECRET, list(cli.MODELS)), 3)
        self.assertEqual(loop.call_count, 1)

    def test_partial_cli_records_are_exportable_after_interrupt(self):
        def interrupted(trial, folder, **kwargs):
            self.loop(trial, folder, **kwargs)
            raise KeyboardInterrupt
        self.patches_for_batch(loop=interrupted)
        self.output = self.root / "session/runs/batch"
        with self.assertRaises(KeyboardInterrupt):
            cli.run_batch(self.output, self.ledger, SECRET, list(cli.MODELS))
        package = self.root / "package"
        package.mkdir()
        (package / "source.py").write_text("# offline fixture")
        write_json(package / "MANIFEST.json", {"source.py": sha256(package / "source.py")})
        workflow = ColabWorkflow(package, self.root / "session", ledger_path=self.root / "ledger.json")
        with zipfile.ZipFile(workflow.export_results()) as archive:
            paths = archive.namelist()
            self.assertIn("runs/batch/batch.json", paths)
            self.assertTrue(any(p.endswith("/record.json") for p in paths))
            self.assertIn("EXPORT_MANIFEST.json", paths)

    def test_evaluation_never_passes_human_review(self):
        with patch("evaluation.evaluate.evaluate_run", return_value={"evaluation_status": "pending_review"}) as evaluate:
            record = {"evaluation_eligible": True}
            cli.evaluate_record(record, {"evaluation_eligible": True})
        evaluate.assert_called_once_with(record, review=None)
        result = cli.evaluate_record({"evaluation_eligible": False}, {"evaluation_eligible": False})
        self.assertIsNone(result["task_success"])
        self.assertFalse(result["review_provenance"]["independent_human_review"])

    def test_cli_duplicate_models_rejected_before_output(self):
        with patch.object(cli, "verify_sources"), self.assertRaises(ValueError):
            cli.main(["run", "--output-root", str(self.output), "--models", "gpt-6-luna", "gpt-6-luna"])
        self.assertFalse(self.output.exists())

    def test_cli_missing_key_starts_no_paid_call(self):
        with patch.object(cli, "verify_sources"), patch.dict(os.environ, {}, clear=True), patch.object(cli, "BudgetLedger") as ledger, self.assertRaises(ValueError):
            cli.main(["run", "--output-root", str(self.output), "--budget-ledger", str(self.root / "ledger.json")])
        ledger.assert_not_called()

    def test_cli_existing_output_blocks_duplicate_paid_run(self):
        self.output.mkdir()
        with patch.object(cli, "verify_sources"), patch.object(cli, "BudgetLedger") as ledger, self.assertRaises(FileExistsError):
            cli.main(["run", "--output-root", str(self.output), "--budget-ledger", str(self.root / "ledger.json")])
        ledger.assert_not_called()

    def test_cli_uses_shared_five_dollar_ledger_and_both_models(self):
        with patch.object(cli, "verify_sources"), patch.dict(os.environ, {"OPENAI_API_KEY": SECRET}), patch.object(cli, "BudgetLedger", return_value=self.ledger) as ledger, patch.object(cli, "run_batch", return_value=0) as batch:
            self.assertEqual(cli.main(["run", "--output-root", str(self.output), "--budget-ledger", str(self.root / "ledger.json")]), 0)
        ledger.assert_called_once_with(self.root / "ledger.json", limit_usd=5)
        batch.assert_called_once_with(self.output, self.ledger, SECRET, list(cli.MODELS))
        self.check_no_secret()


if __name__ == "__main__":
    unittest.main()
