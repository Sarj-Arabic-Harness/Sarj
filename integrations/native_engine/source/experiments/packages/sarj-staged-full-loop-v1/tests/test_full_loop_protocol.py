"""Adapter-only regressions; synthetic serving output and no live APIs."""
from contextlib import redirect_stdout
from copy import deepcopy
import io
import json
from pathlib import Path
import tempfile
import unittest

import transaction_session as sessions
from combined_protocol import BATCH_PREFIX, feedback_message, public_feedback
from transaction_loop import run_transaction
from runtime.catalog import LEGACY_IDS
from runtime.package_openai_interpreter import OpenAIPackageInterpreter
from runtime.package_user import PackageUser
from runtime.semantic_interpreter import OpenAIInterpreter
from runtime.semantic_user import SemanticUser
from runtime.runner import load_scripted_trial


class TemplateRecorder:
    def __init__(self):
        self.calls = []

    def apply_chat_template(self, messages, *, tokenize, add_generation_prompt, **kwargs):
        self.calls.append((deepcopy(messages), tokenize, add_generation_prompt, deepcopy(kwargs)))
        if kwargs != {"enable_thinking": False}:
            raise AssertionError("Qwen local template lost its explicit nonthinking flag")
        return [1, 2, 3] if tokenize else json.dumps(messages, ensure_ascii=False)


class FullLoopProtocolTests(unittest.TestCase):
    def test_each_original_profile_selects_its_original_controller_and_parser(self):
        with tempfile.TemporaryDirectory() as tmp:
            profiles = sessions.list_profiles()
            self.assertEqual(len(profiles), 10)
            for profile in profiles:
                task = profile["task"]
                task_id = task["task_id"]
                with self.subTest(task=task_id):
                    trial = sessions.make_trial(task_id, Path(tmp) / task_id,
                        api_key="synthetic-software-only", monotonic=lambda: 0,
                        reader_factory=lambda folder: self.fail("No API should be called by task setup"))
                    self.assertEqual(trial.task, task)
                    self.assertEqual(trial.simulator_mode, task["user_simulator"]["mode"])
                    legacy = task_id in LEGACY_IDS
                    self.assertIs(type(trial.user), SemanticUser if legacy else PackageUser)
                    self.assertIs(type(trial.interpreter.adapter), OpenAIInterpreter if legacy else OpenAIPackageInterpreter)
                    self.assertEqual(trial.interpreter.call_log, [])
                    self.assertEqual(sessions.load_case(task_id)["agent_input"], task["agent_input"])

    def test_ordered_projection_keeps_public_updates_and_strips_private_receipts(self):
        delta = [
            {"seq": 2, "actor": "tool", "kind": "tool_result", "visibility": "agent", "payload": {
                "call_id": "call-1", "name": "quote_return", "result": {"amount_minor": 4500}}},
            {"seq": 3, "actor": "runtime", "kind": "event", "visibility": "private", "payload": {"secret": "hidden"}},
            {"seq": 4, "actor": "user", "kind": "user_message", "visibility": "agent", "payload": {
                "content": "أقصد لوحة المفاتيح", "event_id": "private-event-id", "approval_scope": {"secret": True}}},
        ]
        saved = deepcopy(delta)
        projected = public_feedback(delta)
        self.assertEqual([item["trace_seq"] for item in projected], [2, 4])
        message = feedback_message(projected)
        self.assertEqual(message["role"], "user")
        self.assertTrue(message["content"].startswith(BATCH_PREFIX))
        nested = json.loads(message["content"][len(BATCH_PREFIX):])
        self.assertEqual([item["role"] for item in nested], ["tool", "user"])
        self.assertEqual(nested[1], {"role": "user", "content": "أقصد لوحة المفاتيح"})
        self.assertNotIn("secret", message["content"])
        self.assertNotIn("event_id", message["content"])
        self.assertEqual(delta, saved)

    def test_unknown_visible_feedback_fails_instead_of_disappearing(self):
        with self.assertRaisesRegex(ValueError, "Unsupported public"):
            public_feedback([{"seq": 1, "actor": "runtime", "kind": "unexpected",
                "visibility": "agent", "payload": {"content": "Unrepresented observation"}}])

    def test_qwen_template_settings_and_sampling_are_identical_in_input_and_saved_request(self):
        tokenizer = TemplateRecorder()
        sampling = {"temperature": 0.7, "top_p": 0.8, "top_k": 20, "seed": 0}
        settings = {"enable_thinking": False}
        payloads = []
        actions = [{"type": "assistant_message", "content": "سأراجع طلبك."},
                   {"type": "final", "content": "انتهى هذا الاختبار البرمجي."}]
        def synthetic_post(payload, folder, endpoint, timeout):
            payloads.append(deepcopy(payload))
            response = {"model": payload["model"], "choices": [{"finish_reason": "stop", "message": {
                "role": "assistant", "content": json.dumps(actions[len(payloads)-1], ensure_ascii=False)}}],
                "usage": {"prompt_tokens": 3, "completion_tokens": 10, "total_tokens": 13}}
            (folder / "request.json").write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
            (folder / "response.raw.json").write_text(json.dumps(response, ensure_ascii=False), encoding="utf-8")
            return {"status": "response_received", "response": response}
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            trial = load_scripted_trial("ISL-GI-001-ar", monotonic=lambda: 0)
            result = run_transaction(trial, tokenizer, tmp, model="sarj-qwen3-8b", context_length=16384,
                max_tokens=512, chat_template_kwargs=settings, sampling_kwargs=sampling, post=synthetic_post)
            self.assertTrue(result["evaluation_eligible"])
            record = json.loads((Path(tmp) / "record.json").read_text())
            self.assertEqual(record["agent_adapter"]["chat_template_kwargs"], settings)
            for key, value in sampling.items():
                self.assertEqual(record["agent_adapter"][key], value)
            for index, payload in enumerate(payloads):
                self.assertEqual(payload["chat_template_kwargs"], settings)
                self.assertEqual({key: payload[key] for key in sampling}, sampling)
                local_render = tokenizer.calls[index*2:index*2+2]
                self.assertEqual([call[1] for call in local_render], [True, False])
                for call in local_render:
                    self.assertEqual(call[0], payload["messages"])
                    self.assertEqual(call[3], payload["chat_template_kwargs"])
            self.assertEqual(result["input_evidence"]["controller_signal"]["processed"], 1)
            self.assertEqual([e["kind"] for e in record["trace"] if e["actor"] == "agent"],
                             ["assistant_message", "final"])

    def test_unknown_template_and_sampling_options_rejected_before_any_request(self):
        for options in ({"chat_template_kwargs": {"unknown": True}},
                        {"chat_template_kwargs": {"enable_thinking": "false"}},
                        {"sampling_kwargs": {"max_tokens": 5}},
                        {"sampling_kwargs": {"temperature": float("nan")}},
                        {"sampling_kwargs": {"top_k": 0}}):
            with self.subTest(options=options), tempfile.TemporaryDirectory() as tmp:
                trial = load_scripted_trial("ISL-GI-001-ar", monotonic=lambda: 0)
                with self.assertRaises(ValueError):
                    run_transaction(trial, TemplateRecorder(), tmp,
                        post=lambda *a, **kw: self.fail("Invalid configuration must not reach server"), **options)
                self.assertEqual(trial.steps, 0)
