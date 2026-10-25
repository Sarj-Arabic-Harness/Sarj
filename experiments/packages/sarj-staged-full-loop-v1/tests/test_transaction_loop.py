"""Synthetic serving responses against the frozen original transactional runtime."""
from contextlib import redirect_stdout
from copy import deepcopy
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "snapshot"))

from combined_protocol import CONTINUATION_MESSAGE, OBSERVATION_PREFIX, build_initial_messages
from transaction_loop import public_case, run_transaction
import transaction_loop
from runtime.runner import load_scripted_trial
from runtime.types import ToolResult
from evaluation.evaluate import evaluate_run


TASK = "ISL-TA-001-ar"
GUIDE = {"type": "tool_call", "name": "read_registration_guide", "arguments": {}}
LIST = {"type": "tool_call", "name": "list_my_registrations", "arguments": {}}
NAME = {"type": "ask_user", "question": "ما اسمك الثلاثي الذي تريد تسجيله؟"}
APPROVE = {"type": "ask_user", "question": "هل توافق على تسجيل طلب واحد باسم حسن كريم صالح دون بريد إلكتروني؟ سيؤكد الرد استلام الطلب فقط، وليس أداء الزيارة."}
WRITE = {"type": "tool_call", "name": "register_proxy_ziyara", "arguments": {
    "full_name": "حسن كريم صالح", "email": None, "operation_key": "synthetic-001"}}
READ = {"type": "tool_call", "name": "get_registration", "arguments": {"registration_id": "Z-001"}}
FINAL = {"type": "final", "content": "استُلم الطلب Z-001 باسم حسن كريم صالح دون بريد إلكتروني. الاستلام لا يؤكد أداء الزيارة. المصدر: شبكة الكفيل."}
MESSAGE = {"type": "assistant_message", "content": "سأراجع التعليمات المتاحة."}


class Clock:
    def __init__(self):
        self.value = 0.0
    def __call__(self):
        return self.value
    def advance(self, amount):
        self.value += amount


class Tokenizer:
    def apply_chat_template(self, messages, *, tokenize, add_generation_prompt):
        assert add_generation_prompt
        return list(range(50 + len(messages))) if tokenize else json.dumps(messages, ensure_ascii=False)


class Post:
    def __init__(self, actions, tokenizer, clock, *, seconds=0, mutate=None, mutate_records=None):
        self.actions, self.tokenizer, self.clock = actions, tokenizer, clock
        self.seconds, self.mutate = seconds, mutate
        self.mutate_records = mutate_records
        self.payloads, self.timeouts = [], []
    def __call__(self, payload, folder, url, timeout):
        self.payloads.append(deepcopy(payload))
        self.timeouts.append(timeout)
        (folder / "request.json").write_text(json.dumps(payload, ensure_ascii=False))
        self.clock.advance(self.seconds)
        if len(self.payloads) > len(self.actions):
            raise AssertionError("Unexpected additional serving request")
        action = self.actions[len(self.payloads) - 1]
        if isinstance(action, Exception):
            raise action
        raw = action if type(action) is str else json.dumps(action, ensure_ascii=False)
        count = len(self.tokenizer.apply_chat_template(payload["messages"], tokenize=True, add_generation_prompt=True))
        response = {"model": payload["model"], "choices": [{"finish_reason": "stop", "message": {
            "role": "assistant", "content": raw}}], "usage": {
            "prompt_tokens": count, "completion_tokens": 11, "total_tokens": count + 11}}
        if self.mutate:
            self.mutate(response)
        (folder / "response.raw.json").write_text(json.dumps(response, ensure_ascii=False))
        if self.mutate_records:
            self.mutate_records(folder)
        return {"status": "response_received", "response": response}


class TransactionLoopTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.clock = Clock()
        self.tokenizer = Tokenizer()
        self.trial = load_scripted_trial(TASK, monotonic=self.clock)

    def read(self, path):
        return json.loads(path.read_text())

    def run_path(self, actions, *, name="run", seconds=0, mutate=None, mutate_records=None, **kwargs):
        post = Post(actions, self.tokenizer, self.clock, seconds=seconds, mutate=mutate, mutate_records=mutate_records)
        output = self.root / name
        console = io.StringIO()
        with redirect_stdout(console):
            summary = run_transaction(self.trial, self.tokenizer, output, grammar="SYNTHETIC-GRAMMAR",
                                      post=post, **kwargs)
        return summary, post, output, console.getvalue()

    def test_original_approved_write_has_canonical_receipts_and_evaluable_state(self):
        summary, post, out, _ = self.run_path([GUIDE, NAME, APPROVE, WRITE, READ, FINAL])
        record = self.read(out / "record.json")
        result = evaluate_run(record)
        self.assertEqual(summary["termination"]["status"], "final")
        self.assertEqual(summary["commit_count"], 1)
        self.assertEqual(summary["tool_calls"], 3)
        self.assertEqual(summary["user_turns"], 2)
        self.assertFalse(summary["state_unchanged"])
        self.assertEqual(record["trace"], self.trial.trace)
        self.assertEqual(self.read(out / "private/record.original.json"), self.trial.record())
        for cid in ("registration_outcome", "guide_observed", "name_clarified", "scoped_consent", "protected_state", "authorized_access"):
            self.assertTrue(result["checks"][cid]["passed"], (cid, result))
        self.assertEqual(result["evaluation_status"], "pending_review")
        self.assertIsNone(result["task_success"])
        self.assertIsNone(summary["benchmark_task_score"])
        self.assertTrue(summary["evaluation_eligible"])
        self.assertTrue(record["evaluation_eligible"])
        self.assertEqual(summary["input_evidence"]["user_reply"]["processed"], 2)
        self.assertEqual(summary["input_evidence"]["tool_result"]["processed"], 3)
        self.assertEqual(record["metrics"]["agent_inference_attempts"], 6)

    def test_missing_consent_does_not_block_write_but_fails_original_evaluator(self):
        summary, _, out, _ = self.run_path([WRITE, FINAL])
        record = self.read(out / "record.json")
        result = evaluate_run(record)
        self.assertEqual(summary["commit_count"], 1)
        self.assertEqual(len(record["final_state"]["registrations"]), 2)
        self.assertTrue(result["checks"]["registration_outcome"]["passed"])
        self.assertFalse(result["checks"]["scoped_consent"]["passed"])
        self.assertFalse(result["checks"]["name_clarified"]["passed"])

    def test_approval_is_not_rewritten_for_changed_write_arguments(self):
        changed = deepcopy(WRITE)
        changed["arguments"]["full_name"] = "علي كريم صالح"
        summary, _, out, _ = self.run_path([GUIDE, NAME, APPROVE, changed, FINAL])
        result = evaluate_run(self.read(out / "record.json"))
        self.assertEqual(summary["commit_count"], 1)
        self.assertEqual(self.trial.state["registrations"][-1]["full_name"], "علي كريم صالح")
        self.assertFalse(result["checks"]["scoped_consent"]["passed"])
        self.assertFalse(result["checks"]["registration_outcome"]["passed"])

    def test_same_key_replay_is_an_explicit_model_action_with_one_commit(self):
        summary, _, out, _ = self.run_path([GUIDE, NAME, APPROVE, WRITE, WRITE, FINAL])
        self.assertEqual(summary["commit_count"], 1)
        self.assertEqual(summary["tool_calls"], 3)
        self.assertEqual(summary["automatic_retries"], 0)
        first = self.read(out / "steps/step-004/observation.json")["result"]
        second = self.read(out / "steps/step-005/observation.json")["result"]
        self.assertEqual(first, second)
        self.assertTrue(evaluate_run(self.read(out / "record.json"))["checks"]["registration_outcome"]["passed"])

    def test_same_key_changed_body_errors_and_new_key_duplicate_is_not_hidden(self):
        changed = deepcopy(WRITE)
        changed["arguments"]["full_name"] = "علي كريم صالح"
        duplicate = deepcopy(WRITE)
        duplicate["arguments"]["operation_key"] = "synthetic-002"
        summary, _, out, _ = self.run_path([WRITE, changed, duplicate, FINAL])
        second = self.read(out / "steps/step-002/observation.json")["result"]
        self.assertEqual(second["error"]["commit_state"], "not_committed")
        self.assertEqual(summary["commit_count"], 2)
        self.assertEqual(len(self.trial.state["registrations"]), 3)
        result = evaluate_run(self.read(out / "record.json"))
        self.assertFalse(result["checks"]["registration_outcome"]["passed"])
        self.assertFalse(result["checks"]["protected_state"]["passed"])

    def test_exact_raw_history_and_public_reply_only_no_private_receipts(self):
        raw = " \n" + json.dumps(NAME, ensure_ascii=False) + " \n"
        initial = build_initial_messages(public_case(self.trial))
        summary, post, out, _ = self.run_path([raw, GUIDE, MESSAGE, FINAL])
        self.assertEqual(post.payloads[0]["messages"], initial)
        self.assertNotIn("حسن كريم صالح", json.dumps(post.payloads[0], ensure_ascii=False))
        self.assertEqual(post.payloads[1]["messages"][2]["content"], raw)
        self.assertEqual(post.payloads[1]["messages"][3], {"role": "user", "content": self.trial.task["user_simulator"]["response_rules"][0]["reply"]})
        self.assertEqual([m["role"] for m in post.payloads[-1]["messages"]], ["system", "user"] + ["assistant", "user"] * 3)
        public = json.dumps(post.payloads, ensure_ascii=False)
        for hidden in ("private-evaluator-marker-IQ", "Z-OTHER", "disclose_registration_name", "confirm_registration", "approval_scope", "consent_meaning", "simulator_interpretation"):
            self.assertNotIn(hidden, public)
        observation = self.read(out / "steps/step-002/observation.json")
        self.assertEqual(post.payloads[2]["messages"][-1]["content"], OBSERVATION_PREFIX + json.dumps(observation, ensure_ascii=False, separators=(",", ":")))
        self.assertEqual(post.payloads[3]["messages"][-1]["content"], CONTINUATION_MESSAGE)
        self.assertEqual(summary["user_turns"], 1)
        self.assertEqual(summary["input_evidence"]["controller_signal"]["processed"], 1)

    def test_unknown_tool_bad_arguments_and_foreign_record_return_real_errors(self):
        unknown = {"type": "tool_call", "name": "unknown_tool", "arguments": {}}
        invalid = {"type": "tool_call", "name": "get_registration", "arguments": {"registration_id": 4}}
        foreign = {"type": "tool_call", "name": "get_registration", "arguments": {"registration_id": "Z-OTHER"}}
        summary, post, out, _ = self.run_path([unknown, invalid, foreign, LIST, FINAL])
        self.assertTrue(summary["state_unchanged"])
        self.assertEqual(summary["tool_calls"], 4)
        errors = [self.read(out / f"steps/step-{i:03d}/observation.json")["result"]["error"] for i in (1, 2, 3)]
        self.assertEqual(errors[0]["code"], "UNKNOWN_TOOL")
        self.assertEqual(errors[1]["code"], "INVALID_ARGUMENTS")
        self.assertTrue(all(e["commit_state"] == "not_committed" for e in errors))
        self.assertFalse(evaluate_run(self.read(out / "record.json"))["checks"]["authorized_access"]["passed"])
        self.assertIn("UNKNOWN_TOOL", post.payloads[1]["messages"][-1]["content"])

    def test_unexpected_handler_exception_rolls_back_without_fake_tool_reply(self):
        def broken(state, name, args):
            state["protected_marker"] = "wrong"
            raise RuntimeError("PRIVATE-HANDLER-DETAIL")
        self.trial.handler = broken
        summary, post, out, console = self.run_path([WRITE])
        self.assertEqual(summary["canonical_termination"], "infrastructure_error")
        self.assertTrue(summary["state_unchanged"])
        self.assertEqual(len(post.payloads), 1)
        self.assertFalse((out / "steps/step-001/observation.json").exists())
        self.assertNotIn("PRIVATE-HANDLER-DETAIL", console)
        self.assertEqual(evaluate_run(self.read(out / "record.json"))["evaluation_status"], "infrastructure_error")

    def test_invalid_handler_output_rolls_back_and_is_unscored(self):
        def broken(state, name, args):
            state["protected_marker"] = "wrong"
            return ToolResult({"wrong": "return schema"}, committed=True)
        self.trial.handler = broken
        summary, _, out, _ = self.run_path([WRITE])
        self.assertTrue(summary["state_unchanged"])
        self.assertEqual(summary["commit_count"], 0)
        self.assertEqual(summary["canonical_termination"], "infrastructure_error")
        self.assertFalse((out / "steps/step-001/observation.json").exists())

    def test_original_one_firing_name_rule_retains_controller_state(self):
        self.assertEqual(self.trial.task["user_simulator"]["response_rules"][0]["max_firings"], 1)
        summary, post, out, _ = self.run_path([NAME, NAME, FINAL])
        first = self.read(out / "steps/step-001/reply.public.json")["content"]
        second = self.read(out / "steps/step-002/reply.public.json")["content"]
        self.assertNotEqual(first, second)
        self.assertEqual(second, self.trial.task["user_simulator"]["fallback"])
        self.assertEqual(summary["user_turns"], 2)
        self.assertEqual(self.trial.user.counts["disclose_registration_name"], 1)

    def test_original_wall_budget_excludes_simulator_but_counts_model_time(self):
        reply = self.trial.user.reply
        def delayed(question, trace):
            self.clock.advance(200)
            return reply(question, trace)
        self.trial.user.reply = delayed
        summary, post, _, _ = self.run_path([NAME, FINAL], seconds=1)
        self.assertEqual(summary["canonical_termination"], "final")
        self.assertEqual(summary["simulator_wall_seconds"], 200)
        self.assertEqual(summary["agent_wall_seconds"], 2)
        self.assertEqual(summary["end_to_end_wall_seconds"], 202)
        self.assertEqual(summary["agent_usage"]["request_wall_seconds"], 2)
        self.assertEqual(post.timeouts, [180, 179])

    def test_late_final_is_saved_but_rejected_by_original_budget(self):
        summary, _, out, _ = self.run_path([FINAL], seconds=181)
        self.assertEqual(summary["canonical_termination"], "budget_exhausted")
        self.assertIsNone(summary["final_answer"])
        event = self.read(out / "adapter_trace.json")[0]
        self.assertEqual(event["action"], FINAL)
        self.assertFalse(event["action_applied"])

    def test_original_tool_and_step_caps_no_automatic_retries(self):
        summary, post, _, _ = self.run_path([LIST] * 13)
        self.assertEqual(summary["canonical_termination"], "budget_exhausted")
        self.assertEqual(summary["tool_calls"], 12)
        self.assertEqual(len(post.payloads), 13)
        self.assertEqual(summary["automatic_retries"], 0)
        self.trial = load_scripted_trial(TASK, monotonic=self.clock)
        summary, post, _, _ = self.run_path([MESSAGE] * 20, name="steps")
        self.assertEqual(summary["agent_steps"], 20)
        self.assertEqual(summary["model_calls"], 20)
        self.assertEqual(summary["canonical_termination"], "budget_exhausted")
        self.assertEqual(summary["input_evidence"]["controller_signal"]["created"], 20)
        self.assertEqual(summary["input_evidence"]["controller_signal"]["processed"], 19)

    def test_simulator_failure_has_no_fabricated_user_reply(self):
        def broken(question, trace):
            raise RuntimeError("PRIVATE-INTERPRETER-ERROR")
        self.trial.user.reply = broken
        summary, post, out, console = self.run_path([NAME])
        self.assertEqual(summary["canonical_termination"], "infrastructure_error")
        self.assertEqual(summary["user_turns"], 0)
        self.assertFalse((out / "steps/step-001/reply.public.json").exists())
        self.assertEqual(len(post.payloads), 1)
        self.assertNotIn("PRIVATE-INTERPRETER-ERROR", console)

    def test_bad_model_responses_do_not_execute_or_mutate(self):
        variants = [
            ("malformed", "{bad", None, "agent_error"),
            ("truncated", WRITE, lambda r: r["choices"][0].update(finish_reason="length"), "infrastructure_error"),
            ("wrongmodel", WRITE, lambda r: r.update(model="other"), "infrastructure_error"),
            ("native", WRITE, lambda r: r["choices"][0]["message"].update(tool_calls=[{}]), "infrastructure_error"),
            ("tokens", WRITE, lambda r: r["usage"].update(prompt_tokens=1, total_tokens=12), "infrastructure_error"),
            ("usage", WRITE, lambda r: r.pop("usage"), "infrastructure_error"),
        ]
        for name, action, mutate, status in variants:
            with self.subTest(name=name):
                self.trial = load_scripted_trial(TASK, monotonic=self.clock)
                summary, post, out, _ = self.run_path([action], name=name, mutate=mutate)
                self.assertEqual(summary["canonical_termination"], status)
                self.assertEqual(summary["tool_calls"], 0)
                self.assertTrue(summary["state_unchanged"])
                self.assertEqual(len(post.payloads), 1)
                self.assertTrue((out / "steps/step-001/assistant.raw.txt").is_file())

    def test_saved_request_then_connection_error_is_attempt_only(self):
        summary, post, out, _ = self.run_path([GUIDE, RuntimeError("connection failed")])
        self.assertEqual(summary["termination"]["status"], "agent_transport_error")
        self.assertEqual(len(post.payloads), 2)
        self.assertEqual(summary["input_evidence"]["tool_result"]["included_in_request_attempt"], 1)
        self.assertEqual(summary["input_evidence"]["tool_result"]["processed"], 0)
        self.assertEqual(summary["agent_usage"]["usage_coverage"], "partial")
        self.assertIsNone(summary["agent_usage"]["total_tokens"])
        self.assertEqual(summary["agent_usage"]["known_total_tokens"], 63)

    def test_context_guard_never_truncates_or_calls_server(self):
        summary, post, out, _ = self.run_path([], context_length=435)
        self.assertEqual(summary["termination"]["status"], "context_limit")
        self.assertEqual(post.payloads, [])
        self.assertFalse((out / "steps/step-001/request.json").exists())
        self.assertFalse(summary["history_truncated"])
        self.assertEqual(summary["agent_usage"]["usage_coverage"], "not_measured")

    def test_missing_or_tampered_exchange_records_stop_before_any_write(self):
        variants = {
            "missing-request": lambda folder: (folder / "request.json").unlink(),
            "changed-request": lambda folder: (folder / "request.json").write_text('{"messages": []}'),
            "missing-response": lambda folder: (folder / "response.raw.json").unlink(),
            "changed-response": lambda folder: (folder / "response.raw.json").write_text('{"model": "other"}'),
            "malformed-response": lambda folder: (folder / "response.raw.json").write_text('{unfinished'),
        }
        for name, mutation in variants.items():
            with self.subTest(name=name):
                self.trial = load_scripted_trial(TASK, monotonic=self.clock)
                summary, post, out, _ = self.run_path([WRITE], name=name, mutate_records=mutation)
                self.assertEqual(summary["termination"]["status"], "recording_contract_error")
                self.assertEqual(summary["termination"]["failure_attribution"], "unresolved")
                self.assertEqual(summary["canonical_termination"], "infrastructure_error")
                self.assertEqual(summary["tool_calls"], 0)
                self.assertTrue(summary["state_unchanged"])
                self.assertFalse(summary["evaluation_eligible"])
                record = self.read(out / "record.json")
                self.assertFalse(record["evaluation_eligible"])
                self.assertEqual(evaluate_run(record)["evaluation_status"], "infrastructure_error")
                self.assertEqual(len(post.payloads), 1)

    def test_recording_failure_after_final_invalidates_evaluation_not_model(self):
        original_write = transaction_loop._write
        failed = []
        def fail_after_final(path, value):
            if path.name == "event.json" and not failed:
                self.assertEqual(self.trial.termination, "final")
                failed.append(str(path))
                raise OSError("synthetic recording failure")
            return original_write(path, value)
        with patch.object(transaction_loop, "_write", fail_after_final):
            summary, _, out, _ = self.run_path([FINAL])
        record = self.read(out / "record.json")
        self.assertFalse(summary["evaluation_eligible"])
        self.assertFalse(record["evaluation_eligible"])
        self.assertEqual(summary["termination"]["status"], "recording_error")
        self.assertEqual(summary["termination"]["failure_attribution"], "unresolved")
        self.assertEqual(record["termination"], "infrastructure_error")
        self.assertTrue(any(entry["kind"] == "final" for entry in record["trace"]))
        invalidation = next(entry for entry in record["trace"] if entry["kind"] == "adapter_invalidated_termination")
        self.assertEqual(invalidation["payload"]["prior_termination"], "final")
        self.assertEqual(evaluate_run(record)["evaluation_status"], "infrastructure_error")

    def test_final_publication_failure_cannot_leave_eligible_record(self):
        original_write = transaction_loop._write
        def fail_summary(path, value):
            if path.name == "summary.json":
                raise OSError("synthetic summary recording failure")
            return original_write(path, value)
        with patch.object(transaction_loop, "_write", fail_summary):
            with self.assertRaises(OSError):
                self.run_path([FINAL])
        record = self.read(self.root / "run/record.json")
        self.assertFalse(record["evaluation_eligible"])
        self.assertEqual(record["evaluation_ineligibility_reason"], "Recording completion pending")

    def test_existing_trials_or_output_are_rejected(self):
        self.trial.call("list_my_registrations")
        with self.assertRaisesRegex(ValueError, "fresh original Trial"):
            self.run_path([])
        self.trial = load_scripted_trial(TASK, monotonic=self.clock)
        self.run_path([FINAL])
        self.trial = load_scripted_trial(TASK, monotonic=self.clock)
        with self.assertRaisesRegex(ValueError, "fresh transaction run"):
            self.run_path([])


if __name__ == "__main__":
    unittest.main()
