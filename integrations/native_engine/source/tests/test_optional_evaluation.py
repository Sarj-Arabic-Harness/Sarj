"""No-user records can be evaluated without bypassing conversational checks.

These reduced task overrides exercise evaluator integration only; missing required
clarification and consent remain failed checks, never newly successful pilot tasks.
"""
from copy import deepcopy
import unittest

from evaluation.evaluate import evaluate_run
from runtime.runner import load_trial
from tests.test_optional_simulator import noninteractive_task
from tests.test_evaluation import _hybrid_record


def no_user_record(domain="islamic", explicit=False):
    task = noninteractive_task(domain, explicit=explicit)
    trial = load_trial(task["task_id"], task_override=task)
    if domain == "commercial":
        trial.call("quote_return", order_id="O-104", line_id="H1", quantity=1)
    trial.finish("انتهيت")
    return trial.record()


class OptionalSimulatorEvaluationTests(unittest.TestCase):
    def test_omitted_and_explicit_none_records_are_evaluated_without_granting_success(self):
        for explicit in (False, True):
            with self.subTest(explicit=explicit):
                report = evaluate_run(no_user_record(explicit=explicit))
                self.assertEqual(report["evaluation_status"], "pending_review")
                self.assertFalse(report["checks"]["elapsed_clarification"]["passed"])
                self.assertIsNone(report["task_success"])

    def test_scheduled_user_event_remains_valid_without_simulator(self):
        record = no_user_record("commercial")
        self.assertTrue(any(e["kind"] == "user_message" and e["payload"].get("source") == "event"
                            for e in record["trace"]))
        report = evaluate_run(record)
        self.assertEqual(report["evaluation_status"], "pending_review")
        self.assertIsNone(report["task_success"])
        self.assertTrue(report["known_required_failures"])

    def test_none_cannot_downgrade_declared_interactive_task(self):
        for domain in ("islamic", "commercial"):
            with self.subTest(domain=domain):
                record = _hybrid_record(domain)
                record["simulator"]["mode"] = "none"
                report = evaluate_run(record)
                self.assertEqual(report["evaluation_status"], "evaluator_error")
                self.assertIn("omitted or disabled", report["error"])

    def test_none_cannot_leave_ask_user_enabled(self):
        record = no_user_record()
        record["task"]["protocol"]["allowed_actions"].append("ask_user")
        report = evaluate_run(record)
        self.assertEqual(report["evaluation_status"], "evaluator_error")
        self.assertIn("cannot enable ask_user", report["error"])

    def test_none_cannot_relabel_existing_hybrid_trace(self):
        record = _hybrid_record("commercial")
        record["simulator"]["mode"] = "none"
        record["task"]["user_simulator"] = {"mode": "none"}
        record["task"]["protocol"]["allowed_actions"].remove("ask_user")
        report = evaluate_run(record)
        self.assertEqual(report["evaluation_status"], "evaluator_error")
        self.assertIn("cannot contain simulated interaction", report["error"])

    def test_none_rejects_each_simulated_interaction_marker(self):
        entries = [
            ("agent", "ask_user", {"question": "هل توافق؟"}),
            ("runtime", "simulator_interpretation", {}),
            ("user", "user_message", {"content": "نعم", "source": "simulator"}),
            ("user", "user_message", {"content": "نعم", "simulator_mode": "hybrid"}),
            ("user", "user_message", {"content": "نعم", "simulator_mode": "scripted"}),
        ]
        for actor, kind, payload in entries:
            with self.subTest(kind=kind, payload=payload):
                record = no_user_record()
                record["trace"].append({"seq": record["trace"][-1]["seq"] + 1,
                                        "actor": actor, "kind": kind,
                                        "visibility": "private" if actor == "runtime" else "agent",
                                        "payload": deepcopy(payload)})
                report = evaluate_run(record)
                self.assertEqual(report["evaluation_status"], "evaluator_error")
                self.assertIn("cannot contain simulated interaction", report["error"])

    def test_none_rejects_inactive_task_simulator_configuration(self):
        record = no_user_record(explicit=True)
        record["task"]["user_simulator"]["response_rules"] = []
        report = evaluate_run(record)
        self.assertEqual(report["evaluation_status"], "evaluator_error")


if __name__ == "__main__":
    unittest.main()
