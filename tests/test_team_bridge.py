"""Parity with the pinned original engine, including native trace evidence."""
from copy import deepcopy
import json
import re
import unittest
from unittest.mock import Mock, patch

from integrations.team_engine.bridge import TeamPack, Worker, register, COMMIT
from runtime.packs import ROOT, PackRegistry
from runtime.runner import ReplayAgent
from runtime.experiments import grade_record
from integrations.team_engine.worker import create_trial
from runtime.experiments import registry_for, resolve_config, preflight


class TeamBridgeTests(unittest.TestCase):
    def test_hybrid_uses_original_factory_with_settings_only(self):
        scripted, hybrid, factory = Mock(), Mock(), Mock()
        settings = {"mode": "hybrid", "model": "gpt-4.1-mini-2025-04-14", "timeout_seconds": 20, "max_output_tokens": 4096}
        create_trial("COM-TA-001-ar", settings, scripted_loader=scripted, hybrid_loader=hybrid, interpreter_factory=factory)
        factory.assert_called_once_with("COM-TA-001-ar", model=settings["model"], timeout_seconds=20, max_output_tokens=4096)
        scripted.assert_not_called()
        hybrid.assert_called_once_with("COM-TA-001-ar", simulator_mode="hybrid", interpreter=factory.return_value)
        with self.assertRaises(ValueError):
            create_trial("COM-TA-001-ar", {**settings, "api_key": "not-allowed-in-rpc"}, scripted_loader=scripted, hybrid_loader=hybrid, interpreter_factory=factory)

    def test_hybrid_configuration_is_explicit_and_preflight_makes_no_request(self):
        config = {"schema_version": "sarj-run-v1", "packs": ["team-reviewed"], "plugins": ["integrations.team_engine.bridge:register"],
                  "agent": {"type": "reference"}, "user_simulator": {"mode": "hybrid", "model": "openai/gpt-4.1-mini-2025-04-14"},
                  "trials_per_task": 1, "infrastructure_retries": 0}
        with patch.dict("os.environ", {"OPENAI_API_KEY": "local-fixture-only"}):
            registry = registry_for(resolve_config(config))
            pack = registry.get("team-reviewed")
            self.assertEqual(pack.simulator_settings()["mode"], "hybrid")
            self.assertEqual(preflight(config, registry)["model_requests_made"], 0)
        for settings in ({"mode": "llm", "model": "openai/test"}, {"mode": "hybrid", "model": "other/test"},
                         {"mode": "hybrid", "model": "openai/test", "base_url": "https://elsewhere.invalid"}):
            with self.assertRaises(ValueError):
                pack.configure_user(settings)

    def test_native_inspect_team_metadata_does_not_claim_scripted_users(self):
        from integrations.inspect_ai.sarj import sarj
        task = sarj(pack="team-reviewed", task_id="ISL-GI-003-ar", user_mode="hybrid",
                    plugins="integrations.team_engine.bridge:register")
        self.assertEqual(task.metadata["pack_provenance"]["user_simulator"]["mode"], "hybrid")
        self.assertIn("required Inspect", task.metadata["pack_provenance"]["user_simulator"]["model_selection"])
        with self.assertRaises(ValueError):
            sarj(pack="team-reviewed", user_mode="llm", plugins="integrations.team_engine.bridge:register")

    @classmethod
    def setUpClass(cls):
        registry = PackRegistry()
        register(registry, ROOT)
        cls.pack = registry.get("team-reviewed")

    def test_all_ten_references_match_original_state_events_and_grades(self):
        import runtime.runner
        module_before = runtime.runner.__file__
        self.assertEqual(self.pack.validate()["tasks"], 10)
        with Worker(ROOT) as worker:
            for task in self.pack.tasks():
                original = worker.request(op="reference", task_id=task["task_id"])
                record = self.pack.run(task, self.pack.reference(task))
                record["execution_kind"] = "authored_reference_replay"
                self.assertEqual(record["termination"], "final", task["task_id"])
                self.assertEqual(record["initial_state"], original["initial_state"])
                def normalized(value):
                    return re.sub(r"RET-[a-f0-9]{32}", "RET-GENERATED", json.dumps(value, ensure_ascii=False, sort_keys=True))
                self.assertEqual(normalized(record["final_state"]), normalized(original["final_state"]))
                self.assertEqual(normalized(record["final_response"]), normalized(original["final_answer"]))
                if task["task_id"] == "COM-TA-001-ar":
                    self.assertIn(record["final_state"]["returns"][0]["return_id"], record["final_response"])
                def events(native):
                    return [(e["actor"], e["kind"], e["payload"], e["visibility"]) for e in native["trace"]]
                self.assertEqual(normalized(events(record["team_record"])), normalized(events(original)), task["task_id"])
                graded = self.pack.grade(task, record)
                self.assertFalse(any(c["status"] == "fail" for c in graded["checks"].values()), task["task_id"])
                self.assertIsNone(graded["task_success"])
                self.assertEqual(graded["status"], "pending_review")
        self.assertEqual(runtime.runner.__file__, module_before)
        self.assertNotIn("team-engine-cache", module_before)

    def test_skipped_consent_fails_original_checker_and_never_gets_fixture_review(self):
        task = next(t for t in self.pack.tasks() if t["task_id"] == "COM-TA-001-ar")
        replay = self.pack.reference(task)
        # Read only the authored script, then deliberately omit the consent question.
        actions = list(replay._actions)
        record = self.pack.run(task, ReplayAgent([a for a in actions if a["type"] != "ask_user"]))
        record["execution_kind"] = "authored_action_negative_control"
        result = self.pack.grade(task, record)
        self.assertEqual(result["checks"]["scoped_consent"]["status"], "fail")
        self.assertIs(result["task_success"], False)
        self.assertEqual(result["status"], "scored")
        self.assertEqual(result["native_evaluation"]["review_provenance"]["kind"], "none")
        with self.assertRaises(ValueError):
            self.pack.grade(task, record, {"review_kind": "software_fixture"})

    def test_bridge_rejects_duplicate_caller_ids_with_native_state_retained(self):
        task = next(t for t in self.pack.tasks() if t["task_id"] == "COM-TA-001-ar")
        call = {"type": "tool_call", "name": "get_order", "arguments": {"order_id": "O-104"}, "call_id": "same"}
        record = self.pack.run(task, ReplayAgent([call, deepcopy(call)]))
        self.assertEqual(record["termination"], "agent_error")
        self.assertEqual(record["initial_state"], record["final_state"])
        self.assertEqual(len(record["bridge_actions"]), 2)

    def test_public_call_ids_match_the_evaluated_agent_actions(self):
        task = next(t for t in self.pack.tasks() if t["task_id"] == "COM-TA-001-ar")
        seen = []
        def agent(view):
            seen.append(view)
            if len(seen) == 1:
                return {"type": "tool_call", "name": "get_order", "arguments": {"order_id": "O-104"}, "call_id": "client-owned-id"}
            return {"type": "final", "content": "اختبار الواجهة فقط"}
        record = self.pack.run(task, agent)
        calls = [m["tool_call"] for m in seen[1]["conversation"] if "tool_call" in m]
        self.assertEqual(calls[-1]["call_id"], "client-owned-id")
        self.assertEqual(record["tool_call_id_map"], {"call-1": "client-owned-id"})
        self.assertTrue(any(e["payload"].get("call_id") == "call-1" for e in record["team_record"]["trace"]))

    def test_allowed_intermediate_assistant_messages_reach_native_engine(self):
        task = next(t for t in self.pack.tasks() if "assistant_message" in t["protocol"]["allowed_actions"])
        record = self.pack.run(task, ReplayAgent([{"type": "assistant_message", "content": "سأوضح الشروط قبل طلب الإذن."},
                                                 {"type": "final", "content": "اختبار الواجهة فقط"}]))
        self.assertEqual(record["termination"], "final")
        self.assertTrue(any(e["kind"] == "assistant_message" for e in record["team_record"]["trace"]))

    def test_public_bridge_does_not_expose_full_task_state_or_private_logs(self):
        task = self.pack.tasks()[0]
        seen = []
        def agent(view):
            seen.append(view)
            return {"type": "final", "content": "اختبار النقل فقط"}
        record = self.pack.run(task, agent)
        self.assertEqual(set(seen[0]), {"agent_input", "policy", "tools", "protocol", "conversation", "terminated"})
        self.assertNotIn("evaluation", seen[0])
        self.assertNotIn("initial_state", seen[0])
        self.assertTrue(record["team_record"]["trace"])
        self.assertEqual(record["metrics"]["agent_calls"], 1)

    def test_infrastructure_error_keeps_original_native_evidence_unscored(self):
        task = self.pack.tasks()[0]
        def failed(view):
            raise RuntimeError("synthetic adapter failure")
        record = self.pack.run(task, failed)
        record["execution_kind"] = "infrastructure_test"
        self.assertEqual(record["termination"], "infrastructure_error")
        self.assertIn("team_record", record)
        self.assertEqual(record["metrics"]["agent_calls"], 1)
        result = grade_record(self.pack, task, record)
        self.assertEqual(result["status"], "unscored")
        self.assertIsNone(result["task_success"])


if __name__ == "__main__":
    unittest.main()
