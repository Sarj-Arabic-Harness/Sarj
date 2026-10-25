from contextlib import redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from api_budget import request_envelope
from api_protocol import build_payload, phase_aware_messages
from audit_saved_response import audit_saved

ROOT = Path(__file__).resolve().parents[1]


class PhaseBudgetAuditTests(unittest.TestCase):
    def messages(self):
        return phase_aware_messages([{"role": "system", "content": "Return JSON."},
             {"role": "user", "content": "Task"}])

    def test_budget_accepts_and_prices_phase_history(self):
        messages = self.messages() + [
            {"role": "assistant", "phase": "commentary", "content": "Proposed action only."},
            {"role": "assistant", "phase": "final_answer", "content": '{"type":"ask_user","question":"Name?"}'},
            {"role": "user", "content": "Name"}]
        payload = build_payload(messages, "gpt-6-luna")
        envelope = request_envelope("gpt-6-luna", payload)
        self.assertGreater(envelope["input_token_upper_estimate"], len(json.dumps(messages)))
        self.assertGreater(envelope["reserved_micro_usd"], 0)

    def test_budget_rejects_user_phase_and_unknown_assistant_phase(self):
        for role, phase in (("user", "final_answer"), ("assistant", "unknown")):
            payload = build_payload(self.messages(), "gpt-6-luna")
            payload["input"].append({"role": role, "phase": phase, "content": "Text"})
            with self.assertRaises(ValueError):
                request_envelope("gpt-6-luna", payload)

    def test_offline_audit_does_not_change_or_execute_original(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            run = root / "old" / "ISL-TA-001-ar"
            step = run / "steps" / "step-001"
            step.mkdir(parents=True)
            response = json.loads((ROOT / "api_tests/fixtures/luna_phase_response.redacted.json").read_text())
            contents = {"response.raw.json": response,
                "request.json": build_payload(self.messages(), "gpt-6-luna"),
                "response_check.json": {"status": "response_contract_error", "errors": ["Expected exactly one assistant message"]}}
            for name, value in contents.items():
                (step / name).write_text(json.dumps(value, ensure_ascii=False))
            before = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in step.iterdir()}
            with patch("urllib.request.OpenerDirector.open", side_effect=AssertionError("No API")), redirect_stdout(io.StringIO()):
                report = audit_saved(run, root / "diagnostic")
            self.assertEqual(report["phase_aware_check"]["parsed_action"]["type"], "ask_user")
            self.assertFalse(report["selected_action_executed"])
            self.assertIsNone(report["benchmark_task_score"])
            self.assertEqual(report["source_sha256"], before)
            self.assertEqual(before, {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in step.iterdir()})
            self.assertFalse((run / "evaluation.json").exists())


if __name__ == "__main__":
    unittest.main()
