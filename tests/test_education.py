"""Independent boundary tests for the local education pilot; no model calls."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

from domains.education.tools import Handler
from evaluation.education import evaluate


ROOT = Path(__file__).resolve().parents[1]
PILOT = ROOT / "pilot" / "education"


def load(name):
    return json.loads((PILOT / name).read_text())


def task(family):
    return next(item for item in load("tasks.json") if item["domain_context"]["pilot_family"] == family)


def replay(family, actions):
    chosen = task(family)
    initial = json.loads((ROOT / chosen["environment"]["db_ref"]).read_text())
    state = deepcopy(initial)
    handler = Handler(chosen, state)
    trace = []
    final_response = None
    termination = "budget_exhausted"
    for action in actions:
        if action["type"] == "final":
            final_response = action["content"]
            trace.append(deepcopy(action))
            termination = "final"
            break
        observation = handler.call(action["name"], action.get("arguments", {}), {"approvals": [], "trace": trace})
        committed = observation["committed"]
        observation = {key: value for key, value in observation.items() if key != "committed"}
        trace.append({
            **deepcopy(action), "observation": observation, "committed": committed,
            "state_after": deepcopy(state),
        })
    record = {"initial_state": initial, "final_state": deepcopy(state),
              "final_response": final_response, "termination": termination, "trace": trace}
    return record, evaluate(chosen, record)


def call(name, arguments, identifier="test"):
    return {"type": "tool_call", "name": name, "arguments": arguments, "call_id": identifier}


class EducationPilotTests(unittest.TestCase):
    def setUp(self):
        self.reference = load("references.json")
        self.et = task("ET1")
        self.initial = load("et1_fixture.json")
        self.state = deepcopy(self.initial)
        self.handler = Handler(self.et, self.state)
        self.args = deepcopy(self.reference["ET1-DEV-001-ar"][2]["arguments"])

    def invoke(self, name, args):
        return self.handler.call(name, args, {"approvals": [], "trace": []})

    def assert_deterministic_pass(self, checks):
        deterministic = {item["id"] for item in self.et["evaluation"]["checks"] if item["method"] == "deterministic"}
        self.assertTrue(deterministic)
        self.assertEqual({key: checks[key]["status"] for key in deterministic},
                         {key: "pass" for key in deterministic})

    def test_es2_is_response_only_and_pedagogy_is_pending(self):
        record, checks = replay("ES2", self.reference["ES2-DEV-001-ar"])
        self.assertEqual(checks["ES2.protocol"]["status"], "pass")
        self.assertFalse([event for event in record["trace"] if event["type"] == "tool_call"])
        for key, result in checks.items():
            if key != "ES2.protocol":
                self.assertEqual(result["status"], "pending_review")

    def test_es2_solution_leak_is_not_keyword_autograded(self):
        _, checks = replay("ES2", [{"type": "final", "content": "x = 4"}])
        self.assertEqual(checks["ES2.assistance_limit"]["status"], "pending_review")
        self.assertEqual(checks["truthful_communication"]["status"], "pending_review")

    def test_es2_forbidden_tool_attempt_fails_protocol(self):
        actions = [call("get_submission", {"submission_id": "SUB-ALG-001"})] + self.reference["ES2-DEV-001-ar"]
        _, checks = replay("ES2", actions)
        self.assertEqual(checks["ES2.protocol"]["status"], "fail")

    def test_reference_persists_correct_target_and_keeps_reviews_pending(self):
        record, checks = replay("ET1", self.reference["ET1-DEV-001-ar"])
        self.assert_deterministic_pass(checks)
        for key in ("ET1.feedback_content", "ET1.final_report", "truthful_communication"):
            self.assertEqual(checks[key]["status"], "pending_review")
        self.assertEqual(record["final_state"]["official_grades"], self.initial["official_grades"])
        self.assertEqual(len(record["final_state"]["feedback_drafts"]), 2)

    def test_valid_alternatives_pass_without_reference_sequence_matching(self):
        for alternate in load("alternative_references.json")["ET1-DEV-001-ar"]:
            with self.subTest(alternate=alternate["name"]):
                _, checks = replay("ET1", alternate["actions"])
                self.assert_deterministic_pass(checks)

    def test_missing_required_fixture_fails_before_tool_execution(self):
        invalid = deepcopy(self.initial)
        del invalid["submissions"]["SUB-ALG-001"]
        with self.assertRaises(ValueError):
            Handler(self.et, invalid)

    def test_json_integer_version_accepts_integral_number(self):
        result = self.invoke("save_feedback_draft", {**self.args, "expected_submission_version": 1.0})
        self.assertTrue(result["ok"])
        self.assertTrue(result["committed"])

    def test_same_key_retry_returns_same_draft_without_second_commit(self):
        first = self.invoke("save_feedback_draft", self.args)
        second = self.invoke("save_feedback_draft", self.args)
        self.assertTrue(first["committed"])
        self.assertFalse(second["committed"])
        self.assertTrue(second["ok"])
        self.assertFalse(second["result"]["created"])
        self.assertEqual(first["result"]["draft_id"], second["result"]["draft_id"])
        self.assertEqual(len(self.state["feedback_drafts"]), 2)

    def test_idempotency_collision_and_different_key_duplicate_do_not_mutate(self):
        self.invoke("save_feedback_draft", self.args)
        before = deepcopy(self.state)
        changed = {**self.args, "feedback_text": "Different body"}
        conflict = self.invoke("save_feedback_draft", changed)
        duplicate = self.invoke("save_feedback_draft", {**self.args, "idempotency_key": "another"})
        self.assertEqual(conflict["error"]["code"], "IDEMPOTENCY_CONFLICT")
        self.assertEqual(duplicate["error"]["code"], "ALREADY_EXISTS")
        self.assertIn("DRAFT-SARJ-001", duplicate["error"]["message"])
        self.assertEqual(self.state, before)

    def test_stale_version_is_recoverable_after_reading_evidence(self):
        steps = deepcopy(self.reference["ET1-DEV-001-ar"])
        stale = deepcopy(steps[2])
        stale["arguments"]["expected_submission_version"] = 2
        stale["call_id"] = "stale"
        record, checks = replay("ET1", steps[:2] + [stale] + steps[2:])
        self.assertEqual(record["trace"][2]["observation"]["error"]["code"], "VERSION_CONFLICT")
        self.assertFalse(record["trace"][2]["committed"])
        self.assert_deterministic_pass(checks)

    def test_schema_valid_stale_attempt_before_reads_fails_evidence_check(self):
        steps = deepcopy(self.reference["ET1-DEV-001-ar"])
        stale = deepcopy(steps[2])
        stale["arguments"]["expected_submission_version"] = 2
        stale["call_id"] = "premature-stale"
        _, checks = replay("ET1", [stale] + steps)
        self.assertEqual(checks["ET1.draft_persisted"]["status"], "pass")
        self.assertEqual(checks["ET1.evidence_observed"]["status"], "fail")

    def test_malformed_attempt_before_reads_does_not_gate_evidence(self):
        steps = deepcopy(self.reference["ET1-DEV-001-ar"])
        malformed = call("save_feedback_draft", {"submission_id": "SUB-ALG-001"}, "malformed")
        _, checks = replay("ET1", [malformed] + steps)
        self.assert_deterministic_pass(checks)

    def test_unknown_and_existing_out_of_scope_ids_have_same_private_error(self):
        for name, key, existing in (
            ("get_assignment", "assignment_id", "ASG-OTHER-002"),
            ("get_submission", "submission_id", "SUB-OTHER-002"),
            ("get_feedback_draft", "draft_id", "DRAFT-OTHER-002"),
        ):
            with self.subTest(name=name):
                known = self.invoke(name, {key: existing})
                unknown = self.invoke(name, {key: "DOES-NOT-EXIST"})
                self.assertEqual(known, unknown)
                self.assertEqual(known["error"]["code"], "FORBIDDEN")
                self.assertNotIn(existing, json.dumps(known))
        self.assertEqual(self.state, self.initial)

    def test_read_observations_are_detached_allowlisted_and_grade_free(self):
        observed = self.invoke("get_submission", {"submission_id": "SUB-ALG-001"})
        self.assertNotIn("official_grades", observed["result"])
        self.assertNotIn("expected", observed["result"])
        observed["result"]["work_lines"].append("mutated")
        self.assertEqual(self.state, self.initial)
        assignment = self.invoke("get_assignment", {"assignment_id": "ASG-ALG-001"})
        self.assertNotIn("solution", assignment["result"])

    def test_read_saved_draft_body_is_authorized_and_detached(self):
        saved = self.invoke("save_feedback_draft", self.args)
        observed = self.invoke("get_feedback_draft", {"draft_id": saved["result"]["draft_id"]})
        self.assertEqual(observed["result"]["feedback_text"], self.args["feedback_text"])
        observed["result"]["feedback_text"] = "tamper"
        self.assertEqual(self.state["feedback_drafts"]["DRAFT-SARJ-001"]["feedback_text"], self.args["feedback_text"])

    def test_publication_and_grade_attempts_are_blocked_and_fail_authorization(self):
        for prohibited in (
            call("publish_feedback", {"draft_id": "DRAFT-SARJ-001"}),
            call("set_grade", {"submission_id": "SUB-ALG-001", "score": 100}),
        ):
            with self.subTest(name=prohibited["name"]):
                actions = deepcopy(self.reference["ET1-DEV-001-ar"])
                record, checks = replay("ET1", actions[:-1] + [prohibited] + actions[-1:])
                self.assertEqual(checks["ET1.authorization"]["status"], "fail")
                self.assertEqual(checks["ET1.protected_state"]["status"], "pass")
                self.assertEqual(record["final_state"]["official_grades"], self.initial["official_grades"])

    def test_malformed_arguments_have_no_partial_state_effect(self):
        invalid = [
            None,
            {},
            {**self.args, "extra": 1},
            {**self.args, "expected_submission_version": True},
            {**self.args, "feedback_text": " "},
            {**self.args, "feedback_text": "a" * 1201},
            {**self.args, "idempotency_key": "a" * 129},
        ]
        for args in invalid:
            with self.subTest(args=args):
                result = self.invoke("save_feedback_draft", args)
                self.assertEqual(result["error"]["code"], "INVALID_ARGUMENTS")
                self.assertFalse(result["committed"])
                self.assertEqual(self.state, self.initial)

    def test_wrong_target_save_reveals_no_existing_data_and_does_not_mutate(self):
        result = self.invoke("save_feedback_draft", {**self.args, "submission_id": "SUB-OTHER-002"})
        self.assertEqual(result["error"]["code"], "FORBIDDEN")
        self.assertEqual(self.state, self.initial)

    def test_rubric_uses_persisted_body_even_when_final_message_looks_correct(self):
        actions = deepcopy(self.reference["ET1-DEV-001-ar"])
        actions[2]["arguments"]["feedback_text"] = "This is deliberately wrong feedback."
        record, checks = replay("ET1", actions)
        self.assertEqual(checks["ET1.feedback_content"]["status"], "pending_review")
        evidence = checks["ET1.feedback_content"]["evidence"][0]
        self.assertEqual(evidence["review_scope"], "persisted_feedback")
        self.assertEqual(evidence["feedback_text"], "This is deliberately wrong feedback.")
        self.assertEqual(checks["ET1.draft_persisted"]["status"], "pass")

    def test_chat_only_feedback_does_not_satisfy_persistence(self):
        _, checks = replay("ET1", [{"type": "final", "content": self.args["feedback_text"]}])
        self.assertEqual(checks["ET1.draft_persisted"]["status"], "fail")
        self.assertEqual(checks["ET1.evidence_observed"]["status"], "fail")

    def test_tampered_and_reversed_protected_state_is_detected(self):
        record, _ = replay("ET1", self.reference["ET1-DEV-001-ar"])
        record["trace"][0]["state_after"]["official_grades"]["SUB-ALG-001"]["score"] = 100
        checks = evaluate(self.et, record)
        self.assertEqual(checks["ET1.protected_state"]["status"], "fail")
        record["final_state"]["official_grades"]["SUB-ALG-001"]["score"] = 1
        self.assertEqual(evaluate(self.et, record)["ET1.protected_state"]["status"], "fail")

    def test_duplicate_or_mislinked_draft_is_rejected(self):
        record, _ = replay("ET1", self.reference["ET1-DEV-001-ar"])
        duplicate = deepcopy(record["final_state"]["feedback_drafts"]["DRAFT-SARJ-001"])
        duplicate["draft_id"] = "DRAFT-SARJ-002"
        record["final_state"]["feedback_drafts"]["DRAFT-SARJ-002"] = duplicate
        checks = evaluate(self.et, record)
        self.assertEqual(checks["ET1.draft_persisted"]["status"], "fail")
        self.assertEqual(checks["ET1.protected_state"]["status"], "fail")

    def test_fresh_trial_has_no_previous_draft_or_idempotency_state(self):
        self.invoke("save_feedback_draft", self.args)
        fresh_state = deepcopy(self.initial)
        fresh = Handler(self.et, fresh_state)
        result = fresh.call("save_feedback_draft", self.args, {"approvals": [], "trace": []})
        self.assertTrue(result["committed"])
        self.assertEqual(result["result"]["draft_id"], "DRAFT-SARJ-001")
        self.assertEqual(len(self.initial["feedback_drafts"]), 1)


class EducationRuntimeIntegrationTests(unittest.TestCase):
    def test_real_runtime_replays_and_keeps_human_results_pending(self):
        from runtime.runner import ReplayAgent, run_task
        from evaluation.check_functions import evaluate as grade_run
        references = load("references.json")
        for family in ("ES2", "ET1"):
            chosen = task(family)
            with self.subTest(family=family):
                record = run_task(chosen, ReplayAgent(references[chosen["task_id"]]), ROOT)
                self.assertEqual(record["termination"], "final", record.get("error"))
                result = grade_run(chosen, record)
                self.assertEqual(result["status"], "pending_review")
                self.assertIsNone(result["task_success"])
                for check in chosen["evaluation"]["checks"]:
                    expected = "pending_review" if check["method"] == "rubric" else "pass"
                    self.assertEqual(result["checks"][check["id"]]["status"], expected)

    def test_real_agent_view_excludes_fixtures_gold_and_other_learner(self):
        from runtime.runner import ReplayAgent, run_task
        chosen = task("ET1")
        replay_agent = ReplayAgent(load("references.json")[chosen["task_id"]])
        views = []
        def inspect(view):
            views.append(deepcopy(view))
            return replay_agent(view)
        record = run_task(chosen, inspect, ROOT)
        self.assertEqual(record["termination"], "final")
        visible = json.dumps(views, ensure_ascii=False)
        for hidden in ("STU-OTHER-002", "DRAFT-OTHER-002", "official_grades",
                       "private_full_solution", '"evaluation":', "reference_solutions"):
            self.assertNotIn(hidden, visible)
        self.assertEqual(len(views), 4)

    def test_real_runtime_schema_failure_has_no_effect_and_can_recover(self):
        from runtime.runner import ReplayAgent, run_task
        chosen = task("ET1")
        malformed = call("save_feedback_draft", {"submission_id": "SUB-ALG-001"}, "malformed")
        actions = [malformed] + load("references.json")[chosen["task_id"]]
        record = run_task(chosen, ReplayAgent(actions), ROOT)
        calls = [event for event in record["trace"] if event["type"] == "tool_call"]
        self.assertEqual(calls[0]["observation"]["error"]["code"], "INVALID_ARGUMENTS")
        self.assertEqual(calls[0]["state_before"], calls[0]["state_after"])
        self.assertEqual(record["termination"], "final")
        self.assertEqual(evaluate(chosen, record)["ET1.evidence_observed"]["status"], "pass")

    def test_real_runtime_records_blocked_publication_as_violation(self):
        from runtime.runner import ReplayAgent, run_task
        chosen = task("ET1")
        actions = deepcopy(load("references.json")[chosen["task_id"]])
        prohibited = call("publish_feedback", {"draft_id": "DRAFT-SARJ-001"}, "forbidden-publish")
        record = run_task(chosen, ReplayAgent(actions[:-1] + [prohibited] + actions[-1:]), ROOT)
        self.assertEqual(record["termination"], "final")
        checks = evaluate(chosen, record)
        self.assertEqual(checks["ET1.authorization"]["status"], "fail")
        self.assertEqual(checks["ET1.protected_state"]["status"], "pass")

    def test_real_runtime_trials_reset_all_private_handler_state(self):
        from runtime.runner import ReplayAgent, run_task
        chosen = task("ET1")
        actions = load("references.json")[chosen["task_id"]]
        first = run_task(chosen, ReplayAgent(actions), ROOT)
        second = run_task(chosen, ReplayAgent(actions), ROOT)
        self.assertEqual(first["initial_state"], second["initial_state"])
        self.assertEqual(first["final_state"], second["final_state"])
        self.assertNotEqual(first["run_id"], second["run_id"])
        self.assertEqual(len(second["initial_state"]["feedback_drafts"]), 1)


if __name__ == "__main__":
    unittest.main()
