import json
import os
from unittest import TestCase
from unittest.mock import patch

from scripts import evaluate_saved_trials as cli
from tests import test_offline_study_cli as fixture


class OpenRouterStudyTests(TestCase):
    setUp = fixture.OfflineStudyCliTests.setUp
    make_trial = fixture.OfflineStudyCliTests.make_trial
    invoke = fixture.OfflineStudyCliTests.invoke

    @patch("evaluation.offline_judge.request_verdict")
    def test_provider_credentials_protocol_resume_and_partial_price_coverage(self, request):
        self.invoke("prepare", "--scope", "all", "--index", str(self.index))
        model = "example/model"
        args = ("--scope", "all", "--model", model, "--provider", "openrouter")
        (self.root / ".env").write_text("OPENAI_API_KEY=direct-fixture\nOPENROUTER_API_KEY=router-file-fixture\n")
        with patch.dict(os.environ, {"OPENAI_API_KEY": "direct-fixture"}, clear=True):
            self.assertIn("2 requests planned", self.invoke("judge", *args))
            with self.assertRaisesRegex(ValueError, "OPENROUTER_API_KEY"):
                self.invoke("judge", *args, "--execute")
        request.assert_not_called()

        def completed(packet, *, model, provider, api_key, receipt_out):
            self.assertEqual(provider, "openrouter")
            self.assertEqual(model, "example/model")
            self.assertIn(api_key, {"router-file-fixture", "router-environment-fixture"})
            if api_key == "router-file-fixture":
                receipt_out.update({"cost_usd": 0.025, "served_model": model})
            return {"quality": {}, "checks": {
                key: {"verdict": "pass", "reason": "The supplied evidence supports the rule.",
                      "evidence_ids": ["event-1"]} for key in packet["checks"]}}

        request.side_effect = completed
        with patch.dict(os.environ, {"OPENAI_API_KEY": "direct-fixture"}, clear=True):
            self.invoke("judge", *args, "--project-key", "--execute", "--limit", "1")
        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "router-environment-fixture"}, clear=True):
            self.invoke("judge", *args, "--project-key", "--execute")
        with patch.dict(os.environ, {}, clear=True):
            self.assertIn("0 requests planned", self.invoke("judge", *args, "--execute"))
            self.assertIn("2 requests planned", self.invoke("judge", "--scope", "all", "--model", model))
        self.assertEqual(request.call_count, 2)
        self.invoke("report", *args)
        revision = cli.revision(model, "openrouter")
        self.assertNotEqual(revision, cli.revision(model, "openai"))
        report = cli.read_json(self.output / "reports" / revision / "judge-protocol.json")
        self.assertEqual((report["provider"], report["evaluated"], report["priced_calls"],
                          report["judgments_without_price"], report["receipted_cost_usd"]),
                         ("openrouter", 2, 1, 1, 0.025))

        path = next((self.output / "judgments" / revision).glob("*.json"))
        record = cli.read_json(path)
        self.assertEqual(record["provider"], "openrouter")
        self.assertNotIn("fixture", json.dumps(record.get("receipt")))
        record["provider"] = "openai"
        cli.atomic_json(path, record)
        with self.assertRaisesRegex(ValueError, "does not belong"):
            self.invoke("report", *args)
