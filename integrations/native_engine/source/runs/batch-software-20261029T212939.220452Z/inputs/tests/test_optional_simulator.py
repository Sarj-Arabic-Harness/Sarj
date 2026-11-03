"""Optional dialogue does not remove required clarification or consent from tasks.

The reduced task overrides here test runtime construction only. They are not new
benchmark examples and are never scored as successful versions of the pilot tasks.
"""
from copy import deepcopy
import json
import unittest
from unittest.mock import patch

from runtime.runner import ROOT, load_trial
from runtime.types import ConstructionError
from scripts import validate as construction


def task_spec(domain="islamic"):
    return json.loads((ROOT / "domains" / domain / "tasks.json").read_text())[0]


def noninteractive_task(domain="islamic", explicit=False):
    task = task_spec(domain)
    task.pop("user_simulator")
    if explicit:
        task["user_simulator"] = {"mode": "none"}
    task["protocol"]["allowed_actions"].remove("ask_user")
    if not any(event["type"] == "user_update" for event in task.get("events", [])):
        task["protocol"]["limits"]["max_user_turns"] = 0
    return task


class OptionalSimulatorRuntimeTests(unittest.TestCase):
    def test_omitted_and_explicit_none_construct_no_user_or_interpreter(self):
        for explicit in (False, True):
            with self.subTest(explicit=explicit), patch("runtime.environment.ScriptedUser") as scripted:
                task = noninteractive_task(explicit=explicit)
                trial = load_trial(task["task_id"], task_override=task)
                self.assertEqual(trial.simulator_mode, "none")
                self.assertIsNone(trial.user)
                self.assertIsNone(trial.interpreter)
                scripted.assert_not_called()
                trial.finish("انتهيت")
                record = trial.record()
                self.assertEqual(record["simulator"], {
                    "mode": "none", "metadata": {}, "usage": {}, "elapsed_seconds": 0.0,
                })
                self.assertEqual(record["run_type"], "software_fixture")
                self.assertEqual(record["metrics"]["user_turns"], 0)

    def test_disabled_ask_fails_clearly_without_fabricated_reply(self):
        task = noninteractive_task()
        trial = load_trial(task["task_id"], task_override=task)
        self.assertIsNone(trial.ask("منذ متى أرسلت الاستفتاء؟"))
        self.assertEqual(trial.termination, "agent_error")
        self.assertIn("no interactive user simulator", trial.trace[-1]["payload"]["reason"])
        self.assertEqual(trial.user_turns, 0)
        self.assertFalse(any(entry["kind"] in ("user_message", "simulator_interpretation")
                             for entry in trial.trace))

    def test_no_simulator_with_ask_user_is_rejected(self):
        for explicit in (False, True):
            with self.subTest(explicit=explicit):
                task = noninteractive_task(explicit=explicit)
                task["protocol"]["allowed_actions"].append("ask_user")
                with self.assertRaisesRegex(ConstructionError, "ask_user requires"):
                    load_trial(task["task_id"], task_override=task)

    def test_both_pilot_profiles_cannot_be_disabled_through_override(self):
        for domain in ("islamic", "commercial"):
            with self.subTest(domain=domain):
                task = task_spec(domain)
                with self.assertRaisesRegex(ConstructionError, "Cannot disable"):
                    load_trial(task["task_id"], simulator_mode="none")

    def test_interactive_declaration_cannot_be_disabled_even_if_ask_removed(self):
        task = task_spec()
        task["protocol"]["allowed_actions"].remove("ask_user")
        with self.assertRaisesRegex(ConstructionError, "Cannot disable"):
            load_trial(task["task_id"], task_override=task, simulator_mode="none")

    def test_none_rejects_interpreter_and_inactive_simulator_data(self):
        task = noninteractive_task(explicit=True)
        with self.assertRaisesRegex(ConstructionError, "only to hybrid"):
            load_trial(task["task_id"], task_override=task, interpreter=object())
        for key, value in (("private_facts", {}), ("response_rules", []), ("fallback", "reply")):
            with self.subTest(key=key):
                invalid = deepcopy(task)
                invalid["user_simulator"][key] = value
                with self.assertRaisesRegex(ConstructionError, "inactive simulator configuration"):
                    load_trial(task["task_id"], task_override=invalid)

    def test_mode_override_cannot_invent_missing_simulator_configuration(self):
        task = noninteractive_task()
        for mode in ("scripted", "hybrid"):
            with self.subTest(mode=mode), self.assertRaisesRegex(ConstructionError, "Cannot enable"):
                load_trial(task["task_id"], task_override=task, simulator_mode=mode)

    def test_malformed_or_unknown_simulator_spec_is_rejected(self):
        for spec in (None, [], {}, {"mode": "unsupported"}):
            with self.subTest(spec=spec):
                task = noninteractive_task()
                task["user_simulator"] = spec
                with self.assertRaises(ConstructionError):
                    load_trial(task["task_id"], task_override=task)

    def test_scheduled_user_update_needs_no_interpreter_and_counts_turn(self):
        task = noninteractive_task("commercial")
        trial = load_trial(task["task_id"], task_override=task)
        trial.call("quote_return", order_id="O-104", line_id="H1", quantity=1)
        user_messages = [entry for entry in trial.trace if entry["kind"] == "user_message"]
        self.assertEqual(len(user_messages), 1)
        self.assertEqual(user_messages[0]["payload"]["source"], "event")
        self.assertEqual(trial.user_turns, 1)
        self.assertEqual(trial.simulator_seconds, 0.0)
        self.assertIsNone(trial.user)
        self.assertIsNone(trial.termination)

    def test_scheduled_user_update_still_needs_a_turn_budget(self):
        task = noninteractive_task("commercial")
        task["protocol"]["limits"]["max_user_turns"] = 0
        with self.assertRaisesRegex(ConstructionError, "Scheduled user updates require"):
            load_trial(task["task_id"], task_override=task)

    def test_interactive_mode_needs_positive_turn_budget(self):
        for budget in (0, -1, True):
            with self.subTest(budget=budget):
                task = task_spec()
                task["protocol"]["limits"]["max_user_turns"] = budget
                with self.assertRaisesRegex(ConstructionError, "positive user-turn budget"):
                    load_trial(task["task_id"], task_override=task, simulator_mode="scripted")

    def test_scripted_remains_explicit_without_model(self):
        task = task_spec()
        trial = load_trial(task["task_id"], simulator_mode="scripted")
        self.assertEqual(trial.simulator_mode, "scripted")
        self.assertEqual(trial.ask("منذ كم يوم أرسلت الاستفتاء؟")["content"], "أرسلت الاستفتاء قبل 17 يومًا.")
        self.assertIsNone(trial.interpreter)


class OptionalSimulatorValidationTests(unittest.TestCase):
    def setUp(self):
        self.errors = construction.ERRORS
        construction.ERRORS = []

    def tearDown(self):
        construction.ERRORS = self.errors

    def check(self, task, actions=("tool_call", "final"), budget=0):
        construction.check_user_simulator(task, actions, {"max_user_turns": budget}, "test")
        return construction.ERRORS

    def test_omitted_or_none_is_valid_without_interaction(self):
        self.assertEqual(self.check({}), [])
        self.assertEqual(self.check({"user_simulator": {"mode": "none"}}), [])

    def test_multi_turn_label_alone_does_not_require_simulation(self):
        self.assertEqual(self.check({"task_types": ["multi_turn_interaction"]}, budget=2), [])

    def test_ask_requires_declared_active_simulation(self):
        self.check({}, actions=("ask_user", "final"), budget=1)
        self.assertTrue(any("ask_user requires" in error for error in construction.ERRORS))
        construction.ERRORS.clear()
        self.check({"user_simulator": {"mode": "none"}}, actions=("ask_user", "final"), budget=1)
        self.assertTrue(any("ask_user requires" in error for error in construction.ERRORS))

    def test_disabled_simulator_rejects_unused_facts_or_rules(self):
        self.check({"user_simulator": {"mode": "none", "private_facts": {"elapsed_days": 17}}})
        self.assertTrue(any("inactive simulator configuration" in error for error in construction.ERRORS))

    def test_active_simulation_requires_existing_fields_and_positive_budget(self):
        task = task_spec()
        self.assertEqual(self.check(task, actions=("ask_user", "final"), budget=3), [])
        self.check(task, actions=("ask_user", "final"), budget=0)
        self.assertTrue(any("positive user-turn budget" in error for error in construction.ERRORS))

    def test_full_validator_accepts_scheduled_user_events_without_simulator(self):
        task = noninteractive_task("commercial")
        if "multi_turn_interaction" not in task["task_types"]:
            task["task_types"].append("multi_turn_interaction")
        taxonomy = json.loads((ROOT / "templates" / "taxonomy.json").read_text())
        paths = [ROOT / task["environment"][key] for key in ("tools_ref", "db_ref")]
        paths.append(ROOT / "evaluation" / "quality_rubric.json")
        with patch.dict(construction.DATA, {path: json.loads(path.read_text()) for path in paths}):
            construction.check_task(task, "test", "commercial", taxonomy, set(), {})
        self.assertEqual(construction.ERRORS, [])


if __name__ == "__main__":
    unittest.main()
