"""Meaningful counterfactual/shortcut checks through the real local runtime."""
from copy import deepcopy
import unittest

from evaluation.aggregate import summarize
from evaluation.check_functions import evaluate
from runtime.runner import ReplayAgent, run_task
from scripts.pilot import ROOT, load_json, tasks
from scripts.stress_benchmark import equivalent_world, exercise


class StressTests(unittest.TestCase):
    def test_all_healthcare_cases_work_after_equivalent_world_changes_and_reject_shortcuts(self):
        result = exercise(2)
        self.assertEqual(result["public_only_counterfactual_trials"], 48)
        self.assertEqual(result["by_family"], {"HP1": 24, "HC1": 24})
        self.assertEqual(result["total_negative_controls"], 192)

    def test_transform_is_deterministic_and_changes_ids_fees_dates_and_values(self):
        for family in ("HP1", "HC1"):
            task = next(t for t in tasks("benchmark") if t["benchmark_metadata"]["family"] == family)
            fixture = load_json(ROOT / task["environment"]["db_ref"])
            policy = (ROOT / task["environment"]["policy_ref"]).read_text()
            changed = equivalent_world(task, fixture, policy, 13)
            self.assertEqual(changed, equivalent_world(task, fixture, policy, 13))
            self.assertNotEqual(changed[0]["agent_input"]["user_request"], task["agent_input"]["user_request"])
            self.assertNotEqual(changed[1], fixture)
            self.assertEqual(fixture, load_json(ROOT / task["environment"]["db_ref"]))

    def test_summary_separates_fixed_response_from_workflows_and_correlated_sources(self):
        selected = [t for t in tasks("benchmark") if t["task_id"] in {"ES2-EDU-001-ar", "ET1-EDU-001-ar", "HP1-DEV-001-ar"}]
        results = []
        for task in selected:
            actions = load_json(ROOT / f"benchmark/{task['domain']}/references.json")[task["task_id"]]
            result = evaluate(task, run_task(task, ReplayAgent(actions), ROOT))
            results.append(result)
        report = summarize(results)
        self.assertEqual(report["by_execution_mode"], {"fixed_response": 1, "tool_workflow": 1, "interactive_workflow": 1})
        self.assertEqual(report["source_groups"], 2)
        for values in report["strict_by_execution_mode"].values():
            self.assertEqual(values["strict_scored"], 0)
            self.assertEqual(values["pending_review"], 1)
            self.assertIsNone(values["strict_pass_rate"])


if __name__ == "__main__":
    unittest.main()
