"""ALLaM profile and 4K boundary tests, with synthetic responses and no network."""
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from run_batch import run_category
from run_transaction import (MODEL_ID, MODEL_REVISION, SERVED_MODEL, CONTEXT_LENGTH,
                             MAX_OUTPUT_TOKENS, TEMPLATE_KWARGS, SAMPLING, evaluate_record)
from test_transaction_loop import Clock, Post, FINAL, NAME
from runtime.runner import load_scripted_trial
from transaction_loop import run_transaction


class SizedTokenizer:
    def __init__(self, initial, later=None):
        self.initial = initial
        self.later = initial if later is None else later
        self.settings = []

    def apply_chat_template(self, messages, *, tokenize, add_generation_prompt, **kwargs):
        self.settings.append(kwargs)
        if kwargs:
            raise AssertionError("ALLaM must not receive Qwen thinking flags")
        count = self.initial if len(messages) == 2 else self.later
        return list(range(count)) if tokenize else json.dumps(messages, ensure_ascii=False)


class AllamBoundaryTests(unittest.TestCase):
    def execute(self, initial, actions, later=None):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        output = Path(tmp.name)
        tokenizer, clock = SizedTokenizer(initial, later), Clock()
        trial = load_scripted_trial("ISL-TA-001-ar", monotonic=clock)
        post = Post(actions, tokenizer, clock)
        with patch("urllib.request.OpenerDirector.open", side_effect=AssertionError("No network")), redirect_stdout(io.StringIO()):
            summary = run_transaction(trial, tokenizer, output, grammar="synthetic",
                model=SERVED_MODEL, max_tokens=MAX_OUTPUT_TOKENS, context_length=CONTEXT_LENGTH,
                chat_template_kwargs=TEMPLATE_KWARGS, sampling_kwargs=SAMPLING, post=post)
        return output, summary, post, tokenizer

    def test_profile_identity_and_exact_boundary(self):
        self.assertEqual(MODEL_ID, "humain-ai/ALLaM-7B-Instruct-preview")
        self.assertEqual(MODEL_REVISION, "a28dd1e67420cde72d3629c8633a974cf7d9c366")
        self.assertEqual(CONTEXT_LENGTH, 4096)
        self.assertEqual(MAX_OUTPUT_TOKENS, 512)
        self.assertEqual(TEMPLATE_KWARGS, {})
        output, summary, post, tokenizer = self.execute(3584, [FINAL])
        self.assertEqual(summary["termination"]["status"], "final")
        self.assertEqual(len(post.payloads), 1)
        payload = post.payloads[0]
        self.assertEqual(payload["model"], "sarj-allam-7b")
        self.assertEqual(payload["max_tokens"], 512)
        self.assertNotIn("chat_template_kwargs", payload)
        for key, value in SAMPLING.items():
            self.assertEqual(payload[key], value)
        self.assertTrue(all(settings == {} for settings in tokenizer.settings))

    def test_reserve_conflict_and_input_overflow_are_unscored_without_a_call(self):
        for size, input_overflow in [(3585, False), (4097, True)]:
            with self.subTest(size=size):
                output, summary, post, _ = self.execute(size, [])
                self.assertFalse(post.payloads)
                self.assertEqual(summary["termination"]["status"], "context_limit")
                self.assertFalse(summary["evaluation_eligible"])
                context = json.loads((output / "steps/step-001/context_check.json").read_text())
                self.assertEqual(context["input_only_overflow"], input_overflow)
                self.assertEqual(context["output_reserve_conflict"], not input_overflow)
                self.assertFalse(context["history_truncated"])
                self.assertFalse((output / "steps/step-001/request.json").exists())
                record = json.loads((output / "record.json").read_text())
                evaluation = evaluate_record(record, summary)
                self.assertIsNone(evaluation["task_success"])
                self.assertEqual(run_category(summary, evaluation), "context_limit_unscored")

    def test_later_context_stop_keeps_delivered_reply_but_does_not_send_it(self):
        output, summary, post, _ = self.execute(3500, [NAME], later=3585)
        self.assertEqual(len(post.payloads), 1)
        self.assertEqual(summary["termination"]["status"], "context_limit")
        self.assertEqual(summary["user_turns"], 1)
        next_payload = json.loads((output / "steps/step-002/request.preview.json").read_text())
        self.assertEqual(next_payload["messages"][:2], post.payloads[0]["messages"])
        self.assertIn("حسن كريم صالح", next_payload["messages"][-1]["content"])
        self.assertFalse((output / "steps/step-002/request.json").exists())
        self.assertFalse(summary["history_truncated"])
        self.assertEqual(summary["automatic_retries"], 0)
        inputs = json.loads((output / "inputs.json").read_text())
        self.assertTrue(inputs)
        self.assertTrue(all(not item["processed_at_steps"] for item in inputs))

    def test_output_cap_is_not_reported_as_a_context_or_task_failure(self):
        summary = {"termination": {"status": "output_truncated"}, "evaluation_eligible": False}
        self.assertEqual(run_category(summary, {}), "output_limit_unscored")


if __name__ == "__main__":
    unittest.main()
