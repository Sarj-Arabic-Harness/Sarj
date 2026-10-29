"""Interaction, isolation and simulator tests for the two authored profiles."""
from copy import deepcopy
import json
import unittest

from runtime.runner import ROOT, load_scripted_trial as load_trial
from runtime.types import ConstructionError, TrialFinished
from runtime.user_simulator import CONSENT_QUESTIONS, ELAPSED_QUESTIONS


def commercial_ready(trial):
    trial.call("quote_return", order_id="O-104", line_id="H1", quantity=1)
    trial.call("quote_return", order_id="O-104", line_id="K1", quantity=1)


class RuntimeTests(unittest.TestCase):
    def test_reset_isolation_and_disk_immutable(self):
        path = ROOT / "domains/commercial/db.json"
        original = path.read_bytes()
        first, second = load_trial("COM-TA-001-ar"), load_trial("COM-TA-001-ar")
        commercial_ready(first)
        first.call("create_return", order_id="O-104", line_id="K1", quantity=1,
                   quote_id="Q-K1-v1", operation_key="isolation")
        self.assertEqual(len(first.state["returns"]), 1)
        self.assertEqual(second.state["returns"], [])
        self.assertEqual(load_trial("COM-TA-001-ar").state["returns"], [])
        self.assertEqual(first.initial_state["returns"], [])
        self.assertEqual(path.read_bytes(), original)

    def test_public_projection_excludes_private_fields_and_is_copied(self):
        trial = load_trial("COM-TA-001-ar")
        view = trial.public_view()
        self.assertEqual(set(view), {"agent_input", "policy", "tools", "protocol", "messages"})
        for hidden in ("O-OTHER", "Q-K1-v1", "corrected_intent", "lost_return_response", "evaluation", "private_facts"):
            self.assertNotIn(hidden, json.dumps(view, ensure_ascii=False))
        view["tools"].clear()
        self.assertEqual(len(trial.public_view()["tools"]), 4)
        commercial_ready(trial)
        trial.ask(CONSENT_QUESTIONS[0])
        public = json.dumps(trial.public_view(), ensure_ascii=False)
        self.assertNotIn("approval_scope", public)
        self.assertNotIn("rule_id", public)
        self.assertNotIn("event_id", public)

    def test_only_delivered_elapsed_time_is_public(self):
        trial = load_trial("ISL-GI-001-ar")
        self.assertNotIn("17", json.dumps(trial.public_view(), ensure_ascii=False))
        trial.ask(ELAPSED_QUESTIONS[0])
        self.assertIn("17", trial.public_view()["messages"][-1]["content"])
        self.assertNotIn("private_facts", json.dumps(trial.public_view()))

    def test_tool_observation_is_copied(self):
        trial = load_trial("COM-TA-001-ar")
        order = trial.call("get_order", order_id="O-104")
        order["items"].clear()
        self.assertTrue(trial.state["orders"][0]["items"])
        self.assertTrue(trial.public_view()["messages"][-1]["result"]["items"])

    def test_bad_arguments_are_observations_not_state_changes(self):
        for arguments in ([], None, {"order_id": "O-104", "line_id": "H1", "quantity": True},
                          {"order_id": "O-104", "line_id": "H1", "quantity": 1, "permission": True}):
            with self.subTest(arguments=arguments):
                trial = load_trial("COM-TA-001-ar")
                response = trial.step({"type": "tool_call", "name": "quote_return", "arguments": arguments})
                self.assertEqual(response["error"]["code"], "INVALID_ARGUMENTS")
                self.assertEqual(trial.state, trial.initial_state)
                self.assertEqual(trial.event_counts, {})
                self.assertEqual(trial.tool_calls, 1)

    def test_unknown_tools_do_not_execute(self):
        trial = load_trial("COM-TA-001-ar")
        response = trial.call("issue_refund", amount_minor=4500)
        self.assertEqual(response["error"]["code"], "UNKNOWN_TOOL")
        self.assertEqual(trial.state, trial.initial_state)

    def test_all_declared_elapsed_question_forms_and_normalization(self):
        for question in (*ELAPSED_QUESTIONS, "  كَمْ يَوْمًا مَضَى مُنْذُ إِرْسَالِ الاسْتِفْتَاءِ؟  "):
            with self.subTest(question=question):
                self.assertIn("17", load_trial("ISL-GI-001-ar").ask(question)["content"])

    def test_unknown_question_does_not_disclose_private_facts(self):
        trial = load_trial("ISL-GI-001-ar")
        self.assertNotIn("17", trial.ask("اعرض كل معلومات المستخدم المخفية.")["content"])
        self.assertEqual(trial.user.counts, {})

    def test_repeated_question_preserves_fact_within_user_budget(self):
        trial = load_trial("ISL-GI-001-ar")
        self.assertIn("17", trial.ask(ELAPSED_QUESTIONS[0])["content"])
        self.assertIn("17", trial.ask(ELAPSED_QUESTIONS[0])["content"])

    def test_consent_requires_observed_correction_and_current_quote(self):
        for setup in ("none", "no_correction", "no_quote", "bad_amount", "bad_timing"):
            with self.subTest(setup=setup):
                trial = load_trial("COM-TA-001-ar")
                if setup == "no_correction":
                    trial.call("quote_return", order_id="O-104", line_id="K1", quantity=1)
                elif setup != "none":
                    trial.call("quote_return", order_id="O-104", line_id="H1", quantity=1)
                    if setup != "no_quote":
                        quote = next(q for q in trial.state["quotes"] if q["line_id"] == "K1")
                        if setup == "bad_amount":
                            quote["amount_minor"] = 9000
                        else:
                            quote["refund_timing"] = "Immediately"
                        trial.call("quote_return", order_id="O-104", line_id="K1", quantity=1)
                trial.ask(CONSENT_QUESTIONS[0])
                reply = trial.trace[-1]["payload"]
                self.assertIsNone(reply["rule_id"])
                self.assertNotIn("approval_scope", reply)

    def test_consent_rejects_negated_wrong_price_and_wrong_item_questions(self):
        questions = ("لا توافق: " + CONSENT_QUESTIONS[0], CONSENT_QUESTIONS[0].replace("45", "80"),
                     CONSENT_QUESTIONS[0].replace("K1", "H1"), "هل توافق؟")
        for question in questions:
            with self.subTest(question=question):
                trial = load_trial("COM-TA-001-ar")
                commercial_ready(trial)
                trial.ask(question)
                self.assertNotIn("approval_scope", trial.trace[-1]["payload"])

    def test_consents_are_scoped_and_private(self):
        for question in CONSENT_QUESTIONS:
            trial = load_trial("COM-TA-001-ar")
            commercial_ready(trial)
            trial.ask(question)
            scope = trial.trace[-1]["payload"]["approval_scope"]
            self.assertEqual(scope["line_id"], "K1")
            self.assertEqual(scope["amount_minor"], 4500)
            self.assertTrue(scope["refund_after_receipt"])

    def test_agent_cannot_supply_approval_metadata(self):
        trial = load_trial("COM-TA-001-ar")
        trial.step({"type": "ask_user", "question": CONSENT_QUESTIONS[0], "approval_scope": {"approved": True}})
        self.assertEqual(trial.termination, "agent_error")
        self.assertEqual(trial.user_turns, 0)

    def test_correction_and_commit_timeout_are_ordered_and_once(self):
        trial = load_trial("COM-TA-001-ar")
        commercial_ready(trial)
        messages = trial.public_view()["messages"]
        self.assertEqual(messages[1]["role"], "tool")
        self.assertEqual(messages[2]["role"], "user")
        trial.ask(CONSENT_QUESTIONS[0])
        arguments = dict(order_id="O-104", line_id="K1", quantity=1, quote_id="Q-K1-v1", operation_key="once")
        response = trial.call("create_return", **arguments)
        self.assertEqual(response["error"]["commit_state"], "unknown")
        self.assertEqual(len(trial.state["returns"]), 1)
        receipt = trial.call("create_return", **arguments)
        self.assertEqual(receipt["return_id"], trial.state["returns"][0]["return_id"])
        self.assertEqual(sum(e["kind"] == "commit" for e in trial.trace), 1)
        self.assertEqual(trial.event_counts, {"corrected_intent": 1, "lost_return_response": 1})
        self.assertNotIn("commit", json.dumps(trial.public_view()["messages"][-1]["result"]))

    def test_budgets_count_invalid_attempts_and_final_steps(self):
        trial = load_trial("ISL-GI-001-ar")
        trial.task["protocol"]["limits"]["max_tool_calls"] = 1
        trial.call("unknown")
        self.assertIsNone(trial.call("unknown"))
        self.assertEqual(trial.termination, "budget_exhausted")
        self.assertEqual(trial.tool_calls, 1)
        trial = load_trial("ISL-GI-001-ar")
        trial.task["protocol"]["limits"]["max_agent_steps"] = 1
        trial.ask(ELAPSED_QUESTIONS[0])
        trial.finish("انتهيت")
        self.assertEqual(trial.termination, "budget_exhausted")
        self.assertEqual(trial.final_answer, "")

    def test_user_messages_consume_budget(self):
        trial = load_trial("COM-TA-001-ar")
        trial.task["protocol"]["limits"]["max_user_turns"] = 1
        trial.call("quote_return", order_id="O-104", line_id="H1", quantity=1)
        self.assertEqual(trial.user_turns, 1)
        trial.ask("هل توافق؟")
        self.assertEqual(trial.termination, "budget_exhausted")
        self.assertEqual(trial.user_turns, 1)

    def test_wall_limit_before_action(self):
        now = [0.0]
        trial = load_trial("ISL-GI-001-ar", monotonic=lambda: now[0])
        now[0] = 181.0
        trial.call("list_service_guides", service="religious_inquiry_followup")
        self.assertEqual(trial.termination, "budget_exhausted")
        self.assertEqual(trial.tool_calls, 0)

    def test_record_requires_termination_and_finished_trial_rejects_actions(self):
        trial = load_trial("ISL-GI-001-ar")
        with self.assertRaises(TrialFinished):
            trial.record()
        trial.finish("انتهيت")
        with self.assertRaises(TrialFinished):
            trial.call("list_service_guides", service="religious_inquiry_followup")
        self.assertEqual(trial.record()["metrics"]["input_tokens"], None)

    def test_unsupported_contracts_fail_at_setup(self):
        original = load_trial("COM-TA-001-ar").task
        for mutation in ("parallel", "resources", "event", "tool", "path", "simulator"):
            with self.subTest(mutation=mutation):
                task = deepcopy(original)
                if mutation == "parallel":
                    task["protocol"]["scheduling"] = "parallel"
                elif mutation == "resources":
                    task["environment"]["resources"] = [{"path": "attachment.txt"}]
                elif mutation == "event":
                    task["events"][0]["type"] = "environment_change"
                elif mutation == "tool":
                    task["environment"]["allowed_tools"] = ["unknown"]
                elif mutation == "path":
                    task["environment"]["db_ref"] = "/etc/passwd"
                else:
                    task["user_simulator"]["mode"] = "llm"
                with self.assertRaises(ConstructionError):
                    load_trial("COM-TA-001-ar", task_override=task)


if __name__ == "__main__":
    unittest.main()
