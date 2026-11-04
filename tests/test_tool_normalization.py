"""Tool disclosure, exact schemas, native observations and spending controls."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest

from inspect_ai.model._openai import openai_chat_tools
from runtime.native_tools import functions
from runtime.tool_contracts import public_view
from runtime.hosted_budget import HostedBudget, HostedBudgetExceeded, guarded_reader, MODEL


class ToolNormalizationTests(unittest.TestCase):
    def view(self):
        schema = {"type": "object", "properties": {
            "date": {"oneOf": [{"type": "string", "pattern": "^ge"}, {"type": "array", "items": {"type": "string"}, "minItems": 1}]},
            "value": {"type": ["integer", "null"], "default": None}},
            "required": ["date"], "additionalProperties": False}
        tool = {"name": "GET {api_base}/Observation", "description": "Read authorized observations.",
                "parameters": schema, "returns": {"type": "object", "required": ["resourceType"]},
                "effect": "read", "errors": [{"code": "FORBIDDEN", "commit_state": "not_committed"}],
                "private_sentinel": "never deliver"}
        return {"tools": [tool], "protocol": {"allowed_actions": ["tool_call", "final"]}, "conversation": []}

    def test_actual_provider_wire_preserves_nested_unions_defaults_and_constraints(self):
        view = self.view()
        tools, _, _ = functions(view)
        wire = openai_chat_tools(tools)[0]["function"]
        self.assertEqual(wire["parameters"]["properties"]["arguments"], view["tools"][0]["parameters"])
        self.assertEqual(wire["parameters"]["required"], ["arguments"])
        self.assertFalse(wire["parameters"]["additionalProperties"])
        for term in ('returns', 'resourceType', 'errors', 'FORBIDDEN', 'effect'):
            self.assertIn(term, wire["description"])
        self.assertNotIn("private_sentinel", wire["description"])

    def test_native_result_is_losslessly_wrapped_without_inventing_a_commit(self):
        view = self.view()
        payload = {"resourceType": "Bundle", "entry": []}
        view["conversation"] = [{"role": "tool", "name": "read", "call_id": "x", "result": payload}]
        original = deepcopy(view)
        normalized = public_view(view, native_results=True)
        self.assertEqual(normalized["conversation"][0]["content"], {"ok": True, "result": payload})
        self.assertNotIn("committed", normalized["conversation"][0]["content"])
        self.assertEqual(view, original)
        self.assertNotIn("private_sentinel", normalized["tools"][0])

    def test_postcommit_failure_retains_uncertainty_and_actual_error_terms(self):
        view = self.view()
        error = {"code": "ACK_LOST", "message": "Delivery failed", "commit_state": "unknown"}
        view["conversation"] = [{"role": "tool", "name": "save", "call_id": "x", "result": {"error": error}}]
        normalized = public_view(view, native_results=True)
        self.assertEqual(normalized["conversation"][0]["content"], {"ok": False, "error": error})
        self.assertNotIn("committed", normalized["conversation"][0]["content"])

    def test_local_envelope_and_metadata_are_preserved_without_double_wrapping(self):
        view = self.view()
        message = {"role": "tool", "name": "read", "call_id": "x", "content": {"ok": False, "error": {"code": "FORBIDDEN"}}}
        view["conversation"] = [message]
        self.assertEqual(public_view(view)["conversation"], [message])
        with self.assertRaises(ValueError):
            public_view(view, native_results=True)

    def test_current_paired_and_native_schemas_survive_real_provider_serialization(self):
        from scripts.audit_tool_interfaces import audit
        result = audit()
        self.assertEqual(result["task_versions"], 1015)
        self.assertEqual(result['populations']['sarj-expanded100-en'], 500)
        self.assertEqual(result['populations']['sarj-interactive500-ar'], 500)
        self.assertGreater(result["offered_tool_versions"], 0)
        self.assertEqual(result["schema_differences"], 0)


class HostedBudgetTests(unittest.TestCase):
    def test_reserve_before_dispatch_settle_and_hold_unknown_usage(self):
        with tempfile.TemporaryDirectory() as temp:
            ledger = HostedBudget.create(Path(temp) / "ledger.sqlite", 0.01)
            ticket = ledger.reserve(role="agent", model=MODEL, request_bytes=10, max_output_tokens=1000)
            self.assertGreater(ledger.summary()["charged_or_reserved_usd"], 0.004)
            ledger.settle(ticket, 100, 50)
            self.assertAlmostEqual(ledger.summary()["charged_or_reserved_usd"], 0.00012)
            ticket = ledger.reserve(role="simulator", model=MODEL, request_bytes=10, max_output_tokens=1000)
            ledger.uncertain(ticket)
            self.assertEqual(ledger.summary()["groups"][1]["state"], "uncertain")
            with self.assertRaises(HostedBudgetExceeded):
                ledger.reserve(role="agent", model=MODEL, request_bytes=10, max_output_tokens=4000)

    def test_role_model_and_usage_controls_cannot_silently_change_pricing(self):
        with tempfile.TemporaryDirectory() as temp:
            ledger = HostedBudget.create(Path(temp) / "ledger.sqlite", 0.01)
            with self.assertRaises(ValueError):
                ledger.reserve(role="agent", model="other-model", request_bytes=1, max_output_tokens=1)
            ticket = ledger.reserve(role="agent", model=MODEL, request_bytes=1, max_output_tokens=1)
            ledger.settle(ticket, None, 1)
            self.assertEqual(ledger.summary()["groups"][0]["state"], "uncertain")

    def test_independent_connections_share_atomic_reservations(self):
        from concurrent.futures import ThreadPoolExecutor
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "ledger.sqlite"
            HostedBudget.create(path, 0.01)
            def reserve(_):
                try:
                    return HostedBudget(path).reserve(role="agent", model=MODEL, request_bytes=1, max_output_tokens=1000)
                except HostedBudgetExceeded:
                    return None
            with ThreadPoolExecutor(max_workers=5) as pool:
                tickets = list(pool.map(reserve, range(5)))
            self.assertEqual(sum(bool(ticket) for ticket in tickets), 2)
            self.assertLessEqual(HostedBudget(path).summary()["charged_or_reserved_usd"], 0.01)

    def test_native_interpreter_reader_is_budgeted_and_preserves_response_bytes(self):
        from types import SimpleNamespace
        with tempfile.TemporaryDirectory() as temp:
            ledger = HostedBudget.create(Path(temp) / "ledger.sqlite", 0.01)
            payload = json.dumps({"model": MODEL, "max_output_tokens": 100}).encode()
            raw = json.dumps({"usage": {"input_tokens": 10, "output_tokens": 5}, "output": []}).encode()
            calls = []
            def reader(request, timeout):
                calls.append((request, timeout)); return raw
            wrapped = guarded_reader(reader, ledger)
            request = SimpleNamespace(data=payload)
            self.assertEqual(wrapped(request, 10), raw)
            self.assertEqual(len(calls), 1)
            self.assertEqual(ledger.summary()["groups"][0]["role"], "simulator")


class TrialObserverTests(unittest.TestCase):
    def test_host_stop_preserves_completed_trial_without_filling_remaining_tasks(self):
        from runtime.experiments import run_experiment
        config = {"schema_version": "sarj-run-v1", "packs": ["education"],
                  "agent": {"type": "reference"}, "trials_per_task": 1, "infrastructure_retries": 0}
        observed = []
        def stop(record, grade):
            observed.append(record["task_id"])
            return "Explicit host stop after one saved trial"
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "run"
            result = run_experiment(config, output, trial_observer=stop)
            self.assertEqual(result["trials"], 1)
            self.assertGreater(result["planned_trials"], 1)
            self.assertEqual(len(observed), 1)
            self.assertEqual(len(list(output.rglob("record.json"))), 1)
            self.assertEqual(result["infrastructure_attempts"], 0)
            self.assertEqual(result["stop_reason"], "Explicit host stop after one saved trial")


class WorkerBudgetInjectionTests(unittest.TestCase):
    def test_budget_reader_is_forwarded_through_overlay_construction(self):
        from unittest.mock import Mock, patch
        from types import SimpleNamespace
        from integrations.team_engine.worker import create_trial
        import sys
        captures = []
        def overlay_factory(task_id, native_factory, **settings):
            captures.append(settings)
            return native_factory(task_id, **settings)
        overlay = SimpleNamespace(VERSION="unit-overlay", install=lambda: overlay_factory)
        factory = Mock()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "ledger.sqlite"
            HostedBudget.create(path, 0.01)
            with patch.dict("os.environ", {"SARJ_HOSTED_BUDGET_DB": str(path)}), patch.dict(sys.modules, {
                    "runtime.semantic_interpreter": SimpleNamespace(_read_response=lambda request, timeout: b"{}")}), patch(
                    "integrations.team_engine.worker.load_overlay", return_value=overlay):
                create_trial("unit-task", {"mode": "hybrid", "model": MODEL, "overlay": "unit-overlay"},
                    scripted_loader=Mock(), hybrid_loader=Mock(), interpreter_factory=factory)
        self.assertIn("response_reader", captures[0])
        self.assertIs(captures[0]["response_reader"], factory.call_args.kwargs["response_reader"])
