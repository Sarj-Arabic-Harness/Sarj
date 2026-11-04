"""Runtime contracts tested independently of the two pilot domain handlers."""

from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from runtime import AgentProtocolError, ReplayAgent, TaskDefinitionError, run_task
from runtime.runner import HP1_PROPOSAL


def action(name, arguments, call_id):
    return {"type": "tool_call", "name": name, "arguments": arguments, "call_id": call_id}


def final(content="done"):
    return {"type": "final", "content": content}


def contract(name, effect="read", parameters=None, returns=None):
    return {
        "name": name, "description": "Public tool description", "effect": effect,
        "parameters": parameters or {"type": "object", "properties": {"value": {"type": "integer"}},
                                     "required": ["value"], "additionalProperties": False},
        "returns": returns or {"type": "object", "properties": {"value": {"type": "integer"}},
                               "required": ["value"], "additionalProperties": False},
        "private_checker": "DO-NOT-EXPOSE",
    }


class FakeHandler:
    contexts = []

    def __init__(self, task, state):
        self.state = state

    def call(self, name, args, context):
        self.contexts.append(deepcopy(context["approvals"]))
        if name == "write":
            self.state["value"] = args["value"]
        return {"ok": True, "result": {"value": args["value"]}, "committed": name == "write"}


class RuntimeFixture:
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.write("policy.md", "Public policy")
        self.write("tools.json", [contract("echo"), contract("write", "write")])
        self.write("db.json", {"value": 0, "secret": "PRIVATE-FIXTURE"})
        self.task = {
            "schema_version": "0.4-draft", "task_id": "runtime-unit", "domain": "education",
            "agent_input": {"user_request": "Use public observations", "private_marker": "HIDDEN-INPUT-KEY"},
            "protocol": {"allowed_actions": ["tool_call", "final"], "scheduling": "sequential",
                         "limits": {"max_agent_steps": 5, "max_tool_calls": 3,
                                    "max_user_turns": 0, "max_wall_seconds": 180}},
            "environment": {"policy_ref": "policy.md", "tools_ref": "tools.json", "db_ref": "db.json"},
            "evaluation": {"hidden": "PRIVATE-GOLD"},
        }
        self.loader = patch("runtime.runner._load_handler", side_effect=lambda domain, task, state, root: FakeHandler(task, state))
        self.loader.start()
        self.addCleanup(self.loader.stop)
        FakeHandler.contexts = []

    def write(self, path, value):
        text = value if isinstance(value, str) else json.dumps(value)
        (self.root / path).write_text(text, encoding="utf-8")

    def run_actions(self, actions, task=None):
        return run_task(task or self.task, ReplayAgent(actions), self.root)

    def calls(self, record):
        return [event for event in record["trace"] if event["type"] == "tool_call"]


class RuntimeTests(RuntimeFixture, unittest.TestCase):
    def test_public_projection_detaches_and_excludes_host_state(self):
        views = []

        def agent(view):
            serialized = json.dumps(view)
            for marker in ("PRIVATE-GOLD", "PRIVATE-FIXTURE", "DO-NOT-EXPOSE", "HIDDEN-INPUT-KEY"):
                self.assertNotIn(marker, serialized)
            self.assertNotIn("state_after", serialized)
            self.assertNotIn("committed", serialized)
            self.assertNotIn("approval", view)
            views.append(view)
            view["tools"].clear()
            view["conversation"].clear()
            return action("write", {"value": 4}, "a") if len(views) == 1 else final()

        record = run_task(self.task, agent, self.root)
        self.assertEqual(record["termination"], "final")
        self.assertEqual(len(views[1]["agent_input"]), 1)
        self.assertEqual(self.calls(record)[0]["state_before"]["value"], 0)
        self.assertEqual(self.calls(record)[0]["state_after"]["value"], 4)

    def test_fresh_state_between_trials_and_detached_input(self):
        one = self.run_actions([action("write", {"value": 4}, "a"), final()])
        two = self.run_actions([final()])
        self.assertEqual(one["final_state"]["value"], 4)
        self.assertEqual(two["initial_state"]["value"], 0)
        self.assertEqual(two["final_state"]["value"], 0)
        self.assertNotEqual(one["run_id"], two["run_id"])
        self.assertEqual(json.loads((self.root / "db.json").read_text())["value"], 0)

    def test_extra_arguments_and_boolean_number_are_recoverable_tool_errors(self):
        record = self.run_actions([
            action("write", {"value": True}, "a"),
            action("write", {"value": 5, "extra": 1}, "b"),
            action("write", {"value": 6}, "c"), final(),
        ])
        self.assertEqual(record["termination"], "final")
        self.assertEqual([event["observation"].get("error", {}).get("code") for event in self.calls(record)],
                         ["INVALID_ARGUMENTS", "INVALID_ARGUMENTS", None])
        self.assertEqual(record["final_state"]["value"], 6)
        self.assertEqual(record["metrics"]["tool_calls"], 3)

    def test_unknown_tools_are_logged_without_dispatch_and_can_recover(self):
        record = self.run_actions([action("not_offered", {}, "a"), final()])
        self.assertEqual(record["termination"], "final")
        self.assertEqual(self.calls(record)[0]["observation"]["error"]["code"], "UNKNOWN_TOOL")
        self.assertEqual(FakeHandler.contexts, [])

    def test_disallowed_tool_attempt_is_not_hidden_by_protocol_failure(self):
        self.task["environment"]["allowed_tools"] = []
        self.task["protocol"]["allowed_actions"] = ["final"]
        record = self.run_actions([action("write", {"value": 8}, "a")])
        self.assertEqual(record["termination"], "agent_error")
        self.assertEqual(len(self.calls(record)), 1)
        self.assertFalse(self.calls(record)[0]["committed"])
        self.assertEqual(record["final_state"]["value"], 0)

    def test_tool_budget_prevents_effect_but_keeps_rejected_attempt(self):
        self.task["protocol"]["limits"]["max_tool_calls"] = 1
        record = self.run_actions([action("echo", {"value": 1}, "a"), action("write", {"value": 8}, "b")])
        self.assertEqual(record["termination"], "budget_exhausted")
        self.assertEqual(record["metrics"]["tool_calls"], 2)
        self.assertTrue(self.calls(record)[1]["rejected_by_budget"])
        self.assertEqual(record["final_state"]["value"], 0)
        self.assertEqual(len(FakeHandler.contexts), 1)

    def test_step_budget_stops_before_another_adapter_call(self):
        self.task["protocol"]["limits"]["max_agent_steps"] = 1
        record = self.run_actions([action("echo", {"value": 1}, "a"), final()])
        self.assertEqual(record["termination"], "budget_exhausted")
        self.assertEqual(record["metrics"]["agent_calls"], 1)

    def test_wall_budget_rechecked_after_blocking_adapter_before_write(self):
        clock = [0.0]
        self.task["protocol"]["limits"]["max_wall_seconds"] = 1

        def slow(view):
            clock[0] += 2
            return action("write", {"value": 9}, "a")

        with patch("runtime.runner.time.monotonic", side_effect=lambda: clock[0]):
            record = run_task(self.task, slow, self.root)
        self.assertEqual(record["termination"], "budget_exhausted")
        self.assertEqual(record["final_state"]["value"], 0)
        self.assertTrue(self.calls(record)[0]["rejected_by_budget"])
        self.assertEqual(FakeHandler.contexts, [])

    def test_invalid_handler_return_is_unscored_infrastructure_failure(self):
        class Invalid(FakeHandler):
            def call(self, name, args, context):
                self.state["value"] = args["value"]
                return {"ok": True, "result": {"value": "wrong-type"}, "committed": True}

        with patch("runtime.runner._load_handler", side_effect=lambda d, t, s, r: Invalid(t, s)):
            record = self.run_actions([action("write", {"value": 3}, "a")])
        self.assertEqual(record["termination"], "infrastructure_error")
        self.assertIsNone(record["task_success"])
        self.assertTrue(self.calls(record)[0]["committed"])
        self.assertEqual(record["final_state"]["value"], 3)

    def test_format_checker_rejects_invalid_date(self):
        self.write("tools.json", [contract("echo", parameters={"type": "object", "properties": {"date": {"type": "string", "format": "date"}},
                                                               "required": ["date"], "additionalProperties": False})])
        record = self.run_actions([action("echo", {"date": "2026-02-30"}, "a"), final()])
        self.assertEqual(self.calls(record)[0]["observation"]["error"]["code"], "INVALID_ARGUMENTS")

    def test_final_response_schema_is_enforced(self):
        self.task["protocol"]["response_schema"] = {"type": "object", "properties": {"value": {"type": "number"}},
                                                   "required": ["value"], "additionalProperties": False}
        record = self.run_actions([final({"value": True})])
        self.assertEqual(record["termination"], "agent_error")
        self.assertIsNone(record["final_response"])

    def test_unsupported_configs_fail_before_calling_agent(self):
        cases = []
        for path, value in (("events", [{}]), ("events", {})):
            task = deepcopy(self.task)
            task[path] = value
            cases.append(task)
        for key, value in (("resources", [{}]), ("resources", {})):
            task = deepcopy(self.task)
            task["environment"][key] = value
            cases.append(task)
        task = deepcopy(self.task)
        task["protocol"]["scheduling"] = "parallel"
        cases.append(task)
        for task in cases:
            with self.subTest(task=task), self.assertRaises(TaskDefinitionError):
                run_task(task, lambda view: self.fail("agent must not be called"), self.root)

    def test_duplicate_json_keys_and_external_schema_refs_are_rejected(self):
        self.write("db.json", '{"value": 0, "value": 1}')
        with self.assertRaises(TaskDefinitionError):
            self.run_actions([final()])
        self.write("db.json", {})
        self.write("tools.json", [contract("echo", returns={"$ref": "https://example.invalid/schema"})])
        with self.assertRaises(TaskDefinitionError):
            self.run_actions([final()])

    def test_file_reference_cannot_escape_repository(self):
        self.task["environment"]["db_ref"] = "../outside.json"
        with self.assertRaises(TaskDefinitionError):
            self.run_actions([final()])

    def test_replay_exhaustion_and_adapter_exceptions_are_distinct(self):
        record = self.run_actions([])
        self.assertEqual(record["termination"], "agent_error")

        def broken(view):
            raise OSError("local adapter unavailable")

        record = run_task(self.task, broken, self.root)
        self.assertEqual(record["termination"], "infrastructure_error")
        self.assertEqual(record["metrics"]["agent_calls"], 1)

    def test_missing_usage_is_null_with_coverage_and_file_hashes(self):
        record = self.run_actions([final()])
        for field in ("input_tokens", "output_tokens", "total_tokens", "cost_usd"):
            self.assertIsNone(record["metrics"][field])
        self.assertEqual(record["metrics"]["measurement_coverage"]["usage_reported_agent_calls"], 0)
        self.assertEqual(set(record["digests"]), {"task", "policy", "tools", "database"})
        self.assertTrue(all(len(entry["sha256"]) == 64 for entry in record["digests"].values()))


class ConfirmationTests(RuntimeFixture, unittest.TestCase):
    def setUp(self):
        super().setUp()
        slot = {key: value for key, value in HP1_PROPOSAL.items() if key not in {"operation", "patient_id"}}
        slot.update({"capacity": 1})
        self.write("db.json", {"slots": {"SL-101": slot}, "appointments": {}})
        self.write("tools.json", [contract("list_appointment_slots", parameters={"type": "object"}, returns={"type": "object"})])
        self.task["domain"] = "healthcare"
        self.task["domain_context"] = {"pilot_family": "HP1"}
        self.task["protocol"]["allowed_actions"] = ["tool_call", "ask_user", "final"]
        self.task["protocol"]["limits"]["max_user_turns"] = 3
        self.task["user_simulator"] = {"version": "structured-confirmation-v1", "fallback": "Not approved",
                                       "response_rules": [{"reply": "I approve these exact details", "max_firings": 1}]}
        self.task["agent_input"]["user_request"] = "Book the selected slot after confirmation"
        self.slot = {key: value for key, value in slot.items() if key != "capacity"}
        self.slot["available"] = True

        class Availability(FakeHandler):
            def call(handler, name, args, context):
                return {"ok": True, "result": {"slots": [deepcopy(self.slot)]}, "committed": False}

        self.domain_loader = patch("runtime.runner._load_handler", side_effect=lambda d, t, s, r: Availability(t, s))
        self.domain_loader.start()
        self.addCleanup(self.domain_loader.stop)

    def test_approval_requires_prior_actual_availability_and_has_bounded_firings(self):
        ask = {"type": "ask_user", "question": "Approve the displayed booking?", "proposal": deepcopy(HP1_PROPOSAL)}
        record = self.run_actions([ask, action("list_appointment_slots", {}, "a"), ask, ask, final()])
        questions = [event for event in record["trace"] if event["type"] == "ask_user"]
        self.assertIsNone(questions[0]["approval"])
        self.assertEqual(questions[1]["approval"], HP1_PROPOSAL)
        self.assertIsNone(questions[2]["approval"])
        self.assertEqual(questions[2]["reply"], "Not approved")

    def test_wrong_numeric_type_does_not_silently_become_consent(self):
        proposal = deepcopy(HP1_PROPOSAL)
        proposal["fee_units"] = False
        record = self.run_actions([action("list_appointment_slots", {}, "a"),
                                   {"type": "ask_user", "question": "Approve?", "proposal": proposal}, final()])
        question = next(event for event in record["trace"] if event["type"] == "ask_user")
        self.assertIsNone(question["approval"])

    def test_zero_user_budget_does_not_deliver_or_create_approval(self):
        self.task["protocol"]["limits"]["max_user_turns"] = 0
        record = self.run_actions([action("list_appointment_slots", {}, "a"),
                                   {"type": "ask_user", "question": "Approve?", "proposal": deepcopy(HP1_PROPOSAL)}])
        question = next(event for event in record["trace"] if event["type"] == "ask_user")
        self.assertEqual(record["termination"], "budget_exhausted")
        self.assertIsNone(question["reply"])
        self.assertIsNone(question["approval"])


if __name__ == "__main__":
    unittest.main()
