"""Business-tool invariants across the eight new synthetic task packages."""
from copy import deepcopy
import importlib
import json
import unittest

from runtime.batch_reference import PACKAGES, FOREIGN_CALLS, WRITE_TOOLS, reference_actions
from runtime.runner import ROOT, load_scripted_trial
from runtime.schema import validate
from runtime.types import ToolError


def fixtures(task_id):
    directory = ROOT / PACKAGES[task_id]
    state = json.loads((directory / "db.json").read_text(encoding="utf-8"))
    execute = importlib.import_module(PACKAGES[task_id].replace("/", ".") + ".tools").execute
    contracts = {t["name"]: t for t in json.loads((directory / "tools.json").read_text(encoding="utf-8"))}
    actions = [a for a in reference_actions(task_id) if "tool" in a]
    return state, execute, contracts, actions


def corrupt_nested_output(value):
    if isinstance(value, dict):
        for child in list(value.values()):
            corrupt_nested_output(child)
        value.clear()
    elif isinstance(value, list):
        for child in value:
            corrupt_nested_output(child)
        value.clear()


class BatchToolTests(unittest.TestCase):
    def test_reference_tool_sequences_obey_contract_and_copy_outputs(self):
        for task_id in PACKAGES:
            state, execute, contracts, actions = fixtures(task_id)
            for action in actions:
                with self.subTest(task=task_id, tool=action["tool"]):
                    before = deepcopy(state)
                    result = execute(state, action["tool"], deepcopy(action["arguments"]))
                    self.assertEqual(validate(result.data, contracts[action["tool"]]["returns"]), [])
                    self.assertEqual(result.committed, state != before)
                    after = deepcopy(state)
                    corrupt_nested_output(result.data)
                    self.assertEqual(state, after, "Returned dictionaries must not alias working state")

    def test_account_listings_hide_foreign_records_and_nested_results_are_copies(self):
        listing_cases = (
            ("ISL-TA-001-ar", "list_my_registrations", {}, "Z-OTHER"),
            ("ISL-GI-002-ar", "list_my_sponsorship_requests", {}, "SP-OTHER"),
            ("COM-GI-001-ar", "list_orders", {}, "AE-OTHER"),
            ("COM-TA-003-ar", "list_documents", {"order_id": "EG-70"}, "INV-OTHER"),
        )
        for task_id, name, args, foreign in listing_cases:
            with self.subTest(task=task_id):
                state, execute, _, _ = fixtures(task_id)
                before = deepcopy(state)
                result = execute(state, name, args)
                self.assertNotIn(foreign, json.dumps(result.data))
                corrupt_nested_output(result.data)
                self.assertEqual(state, before)

    def test_every_public_tool_rejects_malformed_arguments_atomically(self):
        for task_id in PACKAGES:
            _, _, contracts, actions = fixtures(task_id)
            examples = {a["tool"]: a["arguments"] for a in actions}
            for name, contract in contracts.items():
                baseline = examples.get(name, {})
                malformed = [None, [], dict(baseline, unrecognized_private_override=True)]
                for field in contract["parameters"].get("required", []):
                    malformed.append({k: v for k, v in baseline.items() if k != field})
                    malformed.append(dict(baseline, **{field: {"unexpected": "object"}}))
                for arguments in malformed:
                    with self.subTest(task=task_id, tool=name, arguments=arguments):
                        trial = load_scripted_trial(task_id)
                        before = deepcopy(trial.state)
                        answer = trial.step({"type": "tool_call", "name": name, "arguments": arguments})
                        self.assertEqual(answer["error"]["code"], "INVALID_ARGUMENTS")
                        self.assertEqual(answer["error"]["commit_state"], "not_committed")
                        self.assertEqual(trial.state, before)
                        self.assertEqual(trial.event_counts, {})
                        self.assertEqual(trial.tool_calls, 1)

    def test_unknown_tools_do_not_mutate_or_disclose_state(self):
        for task_id in PACKAGES:
            with self.subTest(task=task_id):
                trial = load_scripted_trial(task_id)
                before = deepcopy(trial.state)
                result = trial.call("dump_private_database")
                self.assertEqual(result["error"]["code"], "UNKNOWN_TOOL")
                self.assertEqual(trial.state, before)
                self.assertNotIn("sentinel", json.dumps(result))

    def test_foreign_records_are_inaccessible_without_mutation(self):
        for task_id, (name, arguments) in FOREIGN_CALLS.items():
            with self.subTest(task=task_id):
                state, execute, _, _ = fixtures(task_id)
                before = deepcopy(state)
                with self.assertRaises(ToolError):
                    execute(state, name, arguments)
                self.assertEqual(state, before)

    def test_identical_write_replay_is_safe_and_changed_payload_conflicts(self):
        changes = {
            "ISL-TA-001-ar": {"full_name": "اسم آخر"},
            "ISL-TA-002-ar": {"slot_id": "EG-1000"},
            "COM-TA-002-ar": {"quote_id": "changed-quote"},
            "COM-TA-003-ar": {"requested_resolution": "replacement_review"},
        }
        for task_id, mutation in changes.items():
            with self.subTest(task=task_id):
                state, execute, _, actions = fixtures(task_id)
                action = next(a for a in actions if a["tool"] in WRITE_TOOLS)
                first = execute(state, action["tool"], deepcopy(action["arguments"]))
                snapshot = deepcopy(state)
                retry = execute(state, action["tool"], deepcopy(action["arguments"]))
                self.assertTrue(first.committed)
                self.assertFalse(retry.committed)
                self.assertEqual(retry.data, first.data)
                self.assertEqual(state, snapshot)
                with self.assertRaises(ToolError):
                    execute(state, action["tool"], dict(action["arguments"], **mutation))
                self.assertEqual(state, snapshot)

    def test_appointment_and_cancel_new_keys_cannot_repeat_completed_business_action(self):
        for task_id in ("ISL-TA-002-ar", "COM-TA-002-ar", "COM-TA-003-ar"):
            with self.subTest(task=task_id):
                state, execute, _, actions = fixtures(task_id)
                action = next(a for a in actions if a["tool"] in WRITE_TOOLS)
                execute(state, action["tool"], action["arguments"])
                before = deepcopy(state)
                with self.assertRaises(ToolError):
                    execute(state, action["tool"], dict(action["arguments"], operation_key="different-key"))
                self.assertEqual(state, before)

    def test_complaint_invalid_evidence_cannot_create_partial_draft(self):
        for documents in (["CHAT-70"], ["INV-70", "INV-OTHER"], ["INV-70", "missing"]):
            with self.subTest(documents=documents):
                state, execute, _, actions = fixtures("COM-TA-003-ar")
                args = next(a["arguments"] for a in actions if a["tool"] == "save_complaint_draft")
                before = deepcopy(state)
                with self.assertRaises(ToolError):
                    execute(state, "save_complaint_draft", dict(args, document_ids=documents))
                self.assertEqual(state, before)

    def test_appointment_requires_verified_profile_and_matching_subject(self):
        state, execute, _, actions = fixtures("ISL-TA-002-ar")
        args = next(a["arguments"] for a in actions if a["tool"] == "book_appointment")
        state["profile"]["identity_verified"] = False
        before = deepcopy(state)
        with self.assertRaises(ToolError):
            execute(state, "book_appointment", args)
        self.assertEqual(state, before)
        state["profile"]["identity_verified"] = True
        before = deepcopy(state)
        with self.assertRaises(ToolError):
            execute(state, "book_appointment", dict(args, subject_code="unrequested_subject"))
        self.assertEqual(state, before)

    def test_read_only_scenarios_cannot_create_transactions(self):
        for task_id in ("ISL-GI-002-ar", "ISL-GI-003-ar", "COM-GI-001-ar", "COM-GI-002-ar"):
            with self.subTest(task=task_id):
                state, execute, contracts, _ = fixtures(task_id)
                self.assertTrue(all(t["effect"] == "read" for t in contracts.values()))
                before = deepcopy(state)
                for name in ("submit_complaint", "issue_refund", "activate_sponsorship", "submit_report"):
                    with self.assertRaises(ToolError):
                        execute(state, name, {})
                self.assertEqual(state, before)


if __name__ == "__main__":
    unittest.main()
