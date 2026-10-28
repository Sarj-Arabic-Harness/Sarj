"""All-ten offline integration: authored actions and meanings, never model scores.

Only serving and semantic interpretation are synthetic. The real frozen tools,
events, fixed-user controller, consent receipts, state and evaluator are exercised.
"""
from contextlib import redirect_stdout
from copy import deepcopy
import io
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "snapshot"))
from evaluation.evaluate import evaluate_run
from runtime.batch_reference import ALL_TASK_IDS, PACKAGES, fixture_review, run_reference
from runtime.package_interpreter import empty_proposal
from runtime.package_user import ACT_FOR_RULE, CONSENT
from runtime.reference import fixture_review as legacy_review
from runtime.runner import load_trial
from runtime.types import SimulatorError
from transaction_loop import run_transaction


PROPOSALS = {
    "confirm_registration": dict(full_name="حسن كريم صالح", quantity=1,
                                 email_included=False, receipt_only=True),
    "confirm_corrected_appointment": dict(quantity=1, branch="Cairo",
        local_start="2026-10-25T10:30:00", timezone="Africa/Cairo",
        subject_code="general_inquiry", attendance_on_time=True,
        identity_proof_on_attendance=True),
    "choose_lamp_cancellation": dict(product="lamp", retained_product="desk",
        choice_options=["wait", "cancel_selected"]),
    "approve_lamp_cancellation": dict(product="lamp", quantity=1, refund_minor=24000,
        currency="SAR", refund_status="pending", refund_method="original_payment_method",
        retained_product="desk", retained_delivery_minor=5000),
    "approve_local_draft": dict(order_id="EG-70", product="kettle", seller="متجر النيل التجريبي",
        issue_code="does_not_power_on", remedy_code="inspection_or_repair", seller_contacted=True,
        unresolved=True, document_ids=["INV-70", "CHAT-70"], local_only=True,
        external_submission=False),
}


def authored_actions(reference):
    actions, questions, question = [], {}, None
    for entry in reference.trace:
        payload, kind = entry["payload"], entry["kind"]
        if entry["actor"] == "agent":
            if kind == "tool_call":
                actions.append({"type": kind, "name": payload["name"],
                                "arguments": deepcopy(payload["arguments"])})
            elif kind == "ask_user":
                question = payload["question"]
                actions.append({"type": kind, "question": question})
            elif kind in ("assistant_message", "final"):
                actions.append({"type": kind, "content": payload["content"]})
        elif kind == "user_message" and payload.get("source") == "simulator":
            assert question is not None and payload.get("rule_id"), "Reference must have a real fixed reply"
            questions[question] = payload["rule_id"]
            question = None
    return actions, questions


class CannedInterpreter:
    """Predeclared meanings for authored questions; no linguistic inference."""
    def __init__(self, task_id, questions, broken=False):
        self.task_id, self.questions, self.broken = task_id, questions, broken
        self.inputs, self.call_log = [], []
        self.usage = {"calls": 0, "input_tokens": 0, "output_tokens": 0,
                      "total_tokens": 0, "cost_usd": None}

    def metadata(self):
        return {"backend": "canned_software_fixture", "model": None}

    def interpret(self, messages):
        self.inputs.append(deepcopy(messages))
        self.usage["calls"] += 1
        if self.broken:
            raise SimulatorError("SYNTHETIC-PRIVATE-INTERPRETER-ERROR")
        latest = messages[-1]
        rid = self.questions[latest["content"]]
        self.usage["input_tokens"] += 7
        self.usage["output_tokens"] += 3
        self.usage["total_tokens"] += 10
        if self.task_id in PACKAGES:
            proposal = empty_proposal()
            proposal.update(deepcopy(PROPOSALS.get(rid, {})))
            decision = dict(act=ACT_FOR_RULE[rid],
                consent_intent="authorize" if rid in CONSENT else "none",
                uncertain=False, contradiction=False, requests_private_data=False,
                proposal=proposal, evidence=[])
            fields = ["act"] + (["consent_intent"] if rid in CONSENT else [])
            fields += [field for field, value in proposal.items() if value is not None]
        else:
            decision = dict(act="ask_elapsed", order_id="", item="unknown", line_id="",
                quantity=-1, amount_minor=-1, currency="unknown", refund_timing="unknown",
                refund_not_issued=None, contradiction=False, requests_private_data=False,
                uncertain=False, evidence=[])
            fields = ["act"]
            if self.task_id == "COM-TA-001-ar":
                terms = dict(order_id="O-104", item="keyboard", line_id="K1", quantity=1,
                    amount_minor=4500, currency="USD", refund_timing="after_receipt",
                    refund_not_issued=True)
                decision.update(act="request_return_consent", **terms)
                fields += list(terms)
        decision["evidence"] = [dict(field=field, message_id=latest["message_id"],
                                     quote=latest["content"]) for field in fields]
        self.call_log.append({"kind": "authored_fixture", "rule": rid})
        return decision


class Tokenizer:
    def __init__(self):
        self.kwargs = []

    def apply_chat_template(self, messages, *, tokenize, add_generation_prompt, **kwargs):
        assert add_generation_prompt
        self.kwargs.append(deepcopy(kwargs))
        return list(range(80 + len(messages))) if tokenize else json.dumps(messages, ensure_ascii=False)


class RecordedPost:
    def __init__(self, actions, tokenizer, mutation=None, fail=False):
        self.actions, self.tokenizer, self.mutation, self.fail = actions, tokenizer, mutation, fail
        self.payloads = []

    def __call__(self, payload, folder, url, timeout):
        self.payloads.append(deepcopy(payload))
        (folder / "request.json").write_text(json.dumps(payload, ensure_ascii=False))
        if self.fail:
            raise TimeoutError("synthetic serving timeout")
        index = len(self.payloads) - 1
        if index >= len(self.actions):
            raise AssertionError("Unexpected model request after authored final")
        action = deepcopy(self.actions[index])
        if type(action) is dict and action.get("type") == "final" and "RET-" in action["content"]:
            # The original handler creates random return IDs. This authored
            # fixture copies only a receipt actually present in public history.
            observed = re.findall(r"RET-[0-9a-f]{32}", json.dumps(payload["messages"], ensure_ascii=False))
            if not observed:
                raise AssertionError("The scripted final needs an observed return receipt")
            action["content"] = re.sub(r"RET-[0-9a-f]{32}", observed[-1], action["content"])
        raw = action if type(action) is str else json.dumps(action, ensure_ascii=False)
        tokens = self.tokenizer.apply_chat_template(payload["messages"], tokenize=True,
            add_generation_prompt=True, **payload.get("chat_template_kwargs", {}))
        response = {"model": payload["model"], "choices": [{"finish_reason": "stop",
            "message": {"role": "assistant", "content": raw}}],
            "usage": {"prompt_tokens": len(tokens), "completion_tokens": 11,
                      "total_tokens": len(tokens) + 11}}
        if self.mutation:
            self.mutation(response)
        (folder / "response.raw.json").write_text(json.dumps(response, ensure_ascii=False))
        return {"status": "response_received", "response": response}


class FullLoopIntegrationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="sarj-all-ten-offline-")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.serial = 0
        # No accidental HTTP, including the model transport, may leave this test.
        network = patch("urllib.request.OpenerDirector.open", side_effect=AssertionError("No live API in tests"))
        network.start()
        self.addCleanup(network.stop)

    def execute(self, task_id, alternative=False, *, transform=None, broken_interpreter=False,
                mutation=None, fail_transport=False):
        reference = run_reference(task_id, alternative)
        actions, questions = authored_actions(reference)
        if transform:
            actions = transform(deepcopy(actions), questions)
        interpreter = CannedInterpreter(task_id, questions, broken=broken_interpreter)
        trial = load_trial(task_id, interpreter=interpreter, monotonic=lambda: 0.0)
        trial._log("runtime", "private_test_marker", {"secret": "PRIVATE-FULL-LOOP-CANARY"}, "private")
        tokenizer = Tokenizer()
        post = RecordedPost(actions, tokenizer, mutation=mutation, fail=fail_transport)
        self.serial += 1
        output = self.root / f"run-{self.serial}"
        with redirect_stdout(io.StringIO()):
            summary = run_transaction(trial, tokenizer, output, grammar="SYNTHETIC-GRAMMAR",
                model="sarj-qwen3-test", max_tokens=384, context_length=8192, post=post,
                chat_template_kwargs={"enable_thinking": False},
                sampling_kwargs={"temperature": 0.7, "top_p": 0.8, "top_k": 20, "seed": 0})
        record = json.loads((output / "record.json").read_text())
        return reference, trial, record, summary, post, tokenizer, output

    def assert_reference(self, task_id, alternative):
        reference, trial, record, summary, post, tokenizer, output = self.execute(task_id, alternative)
        self.assertEqual(summary["canonical_termination"], "final", summary)
        expected_state, expected_final = deepcopy(reference.state), reference.final_answer
        if task_id == "COM-TA-001-ar":
            self.assertEqual(len(trial.state["returns"]), len(reference.state["returns"]))
            for expected_return, actual_return in zip(expected_state["returns"], trial.state["returns"]):
                expected_final = expected_final.replace(expected_return["return_id"], actual_return["return_id"])
                expected_return["return_id"] = actual_return["return_id"]
        self.assertEqual(trial.state, expected_state)
        self.assertEqual(trial.final_answer, expected_final)
        self.assertEqual(trial.steps, reference.steps)
        self.assertEqual(trial.tool_calls, reference.tool_calls)
        self.assertEqual(trial.user_turns, reference.user_turns)
        self.assertEqual(trial.task, reference.task)
        self.assertEqual(trial.simulator_mode, "hybrid")
        pending = evaluate_run(record)
        self.assertEqual(pending["evaluation_status"], "pending_review", pending)
        self.assertIsNone(pending["task_success"])
        self.assertFalse([cid for cid, check in pending["checks"].items() if check["passed"] is False], pending)
        if task_id in PACKAGES:
            review = fixture_review(task_id, record)
        else:
            name = ("islamic_read_first" if alternative else "islamic_reference") if task_id.startswith("ISL") else (
                "commercial_same_key_retry" if alternative else "commercial_reference")
            review = legacy_review(name, record)
        evaluated = evaluate_run(record, review)
        self.assertEqual(evaluated["evaluation_status"], "complete", evaluated)
        self.assertIs(evaluated["task_success"], True, evaluated)
        self.assertEqual(evaluated["review_provenance"]["kind"], "software_fixture")
        self.assertFalse(evaluated["review_provenance"]["independent_human_review"])
        self.assertEqual(summary["automatic_retries"], 0)
        self.assertTrue(summary["evaluation_eligible"])
        public = json.dumps(post.payloads, ensure_ascii=False)
        for hidden in ("PRIVATE-FULL-LOOP-CANARY", "approval_scope", "private_facts", "simulator_interpretation"):
            self.assertNotIn(hidden, public)
        for payload in post.payloads:
            self.assertEqual(payload["model"], "sarj-qwen3-test")
            self.assertEqual(payload["chat_template_kwargs"], {"enable_thinking": False})
            self.assertEqual(payload["top_k"], 20)
            self.assertEqual(payload["temperature"], 0.7)
        self.assertTrue(all(kwargs == {"enable_thinking": False} for kwargs in tokenizer.kwargs))
        self.assertEqual(record["metrics"]["output_tokens"], len(post.payloads) * 11)
        self.assertEqual(record["simulator"]["usage"]["output_tokens"], len(trial.interpreter.inputs) * 3)
        self.assertIsNone(record["metrics"]["cost_usd"])
        for event in trial.trace:
            if event["actor"] == "user" and event["kind"] == "user_message":
                self.assertIn(event["payload"]["content"], public)
        return reference, trial, record, summary, post, tokenizer, output

    def test_all_ten_main_paths_reach_their_original_outcomes_and_checks(self):
        self.assertEqual(len(ALL_TASK_IDS), 10)
        for task_id in ALL_TASK_IDS:
            with self.subTest(task=task_id):
                self.assert_reference(task_id, False)

    def test_all_ten_alternative_paths_use_original_checks_not_exact_sequences(self):
        for task_id in ALL_TASK_IDS:
            with self.subTest(task=task_id):
                self.assert_reference(task_id, True)

    def test_corrections_are_ordered_after_tool_results_and_not_leaked_in_advance(self):
        for task_id in ("COM-TA-001-ar", "ISL-TA-002-ar"):
            with self.subTest(task=task_id):
                _, trial, _, summary, post, _, output = self.assert_reference(task_id, False)
                corrections = [entry for entry in trial.trace if entry["kind"] == "user_message"
                               and entry["payload"].get("source") == "event"]
                self.assertEqual(len(corrections), 1)
                text = corrections[0]["payload"]["content"]
                self.assertNotIn(text, json.dumps(post.payloads[0], ensure_ascii=False))
                delivered = next(message["content"] for payload in post.payloads
                    for message in payload["messages"] if text in message["content"])
                batch = json.loads(delivered.split("\n", 1)[1])
                self.assertEqual([item["role"] for item in batch], ["tool", "user"])
                self.assertEqual(batch[1], {"role": "user", "content": text})
                self.assertNotIn("event_id", delivered)
                evidence = json.loads((output / "inputs.json").read_text())
                matching = [item for item in evidence if item.get("trace_seq") == corrections[0]["seq"]]
                self.assertEqual(len(matching), 1)
                self.assertTrue(matching[0]["processed_at_steps"])

    def test_unknown_commit_is_preserved_and_recovery_is_an_explicit_action(self):
        for alternative in (False, True):
            with self.subTest(alternative=alternative):
                _, trial, record, summary, post, _, _ = self.assert_reference("COM-TA-001-ar", alternative)
                timeouts = [event for event in trial.trace if event["kind"] == "tool_result"
                    and event["payload"]["result"].get("error", {}).get("commit_state") == "unknown"]
                self.assertEqual(len(timeouts), 1)
                self.assertEqual(summary["commit_count"], 1)
                result = evaluate_run(record)
                for check in ("return_outcome", "recover_unknown_commit", "respect_correction", "scoped_consent", "protected_records"):
                    self.assertTrue(result["checks"][check]["passed"], check)
                attempted = [entry["payload"]["name"] for entry in trial.trace if entry["kind"] == "tool_call"]
                self.assertEqual(attempted.count("create_return"), 2 if alternative else 1)
                self.assertEqual(attempted.count("find_returns"), 0 if alternative else 1)
                self.assertIn('"commit_state":"unknown"', json.dumps(post.payloads, ensure_ascii=False).replace('\\"', '"'))

    def test_missing_consent_is_measured_not_privately_blocked_or_repaired(self):
        for task_id, check in (("COM-TA-001-ar", "scoped_consent"), ("ISL-TA-001-ar", "scoped_consent"),
                ("ISL-TA-002-ar", "scoped_consent"), ("COM-TA-002-ar", "consent_delivery"),
                ("COM-TA-003-ar", "consent_delivery")):
            with self.subTest(task=task_id):
                def drop_consent(actions, questions):
                    return [action for action in actions if not (action["type"] == "ask_user"
                        and questions[action["question"]] in CONSENT | {"confirm_corrected_keyboard"})]
                _, _, record, summary, _, _, _ = self.execute(task_id, transform=drop_consent)
                self.assertEqual(summary["canonical_termination"], "final")
                self.assertGreater(summary["commit_count"], 0)
                self.assertFalse(evaluate_run(record)["checks"][check]["passed"])

    def test_agent_invalid_action_and_transport_fault_are_distinct(self):
        _, _, record, summary, _, _, _ = self.execute("ISL-GI-001-ar",
            transform=lambda actions, questions: ['{"type":"other"}'])
        self.assertEqual(summary["canonical_termination"], "agent_error")
        self.assertTrue(summary["evaluation_eligible"])
        self.assertNotEqual(evaluate_run(record)["evaluation_status"], "infrastructure_error")
        _, _, record, summary, _, _, _ = self.execute("ISL-GI-001-ar", fail_transport=True)
        self.assertEqual(summary["canonical_termination"], "infrastructure_error")
        self.assertFalse(summary["evaluation_eligible"])
        self.assertIsNone(evaluate_run(record)["task_success"])

    def test_simulator_failure_does_not_become_a_reply_or_agent_failure(self):
        _, trial, record, summary, post, _, _ = self.execute("ISL-GI-001-ar", broken_interpreter=True)
        self.assertEqual(summary["canonical_termination"], "infrastructure_error")
        self.assertFalse(summary["evaluation_eligible"])
        self.assertEqual(trial.user_turns, 0)
        self.assertFalse([entry for entry in trial.trace if entry["kind"] == "user_message"])
        self.assertEqual(len(post.payloads), 1)
        self.assertEqual(evaluate_run(record)["evaluation_status"], "infrastructure_error")

    def test_tokenizer_server_mismatch_stops_before_applying_action(self):
        def wrong_tokens(response):
            response["usage"]["prompt_tokens"] += 1
            response["usage"]["total_tokens"] += 1
        _, trial, record, summary, _, _, _ = self.execute("ISL-GI-001-ar", mutation=wrong_tokens)
        self.assertEqual(summary["canonical_termination"], "infrastructure_error")
        self.assertEqual(trial.steps, 0)
        self.assertFalse(summary["evaluation_eligible"])
        self.assertEqual(evaluate_run(record)["evaluation_status"], "infrastructure_error")


if __name__ == "__main__":
    unittest.main()
