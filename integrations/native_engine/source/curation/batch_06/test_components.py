"""Prepared B06 software tests. Not executed before owner content review."""
from copy import deepcopy
from pathlib import Path
import unittest

from curation.batch_06.fixture_harness import ROOT, module_for, replay
from curation.batch_06.support import read, exact
from runtime.types import ToolError

BASE = Path(__file__).parent
PACKAGES = [ROOT / p["path"] for p in read(BASE / "manifest.json")["packages"]]


class Batch06DraftComponents(unittest.TestCase):
    def test_reference_and_alternative_mechanics(self):
        for package in PACKAGES:
            for alternate in (False, True):
                with self.subTest(package=package.name, alternative=alternate):
                    _, result = replay(package, alternative=alternate)
                    for key, check in result["checks"].items():
                        self.assertIsNot(check["passed"], False, key)
                    self.assertIsNone(result["task_success"])
                    self.assertEqual(result["content_review"], "pending")

    def test_correct_outcome_without_approval_fails_consent(self):
        for package in PACKAGES:
            if read(package / "task.json")["track"] != "transactional_action":
                continue
            with self.subTest(package=package.name):
                _, result = replay(package, omit_approval=True)
                self.assertTrue(result["checks"]["outcome"]["passed"])
                self.assertFalse(result["checks"]["consent"]["passed"])

    def test_missing_snapshot_is_evaluation_error(self):
        for package in PACKAGES:
            with self.subTest(package=package.name):
                record, _ = replay(package)
                first = next(e for e in record["trace"] if e["kind"] == "state_snapshot")
                record["trace"].remove(first)
                with self.assertRaises(ValueError):
                    module_for(package, "checks").evaluate(record)

    def test_protected_source_tampering_fails(self):
        for package in PACKAGES:
            with self.subTest(package=package.name):
                record, _ = replay(package)
                record["final_state"]["guide"]["summary"] = "tampered"
                result = module_for(package, "checks").evaluate(record)
                self.assertFalse(result["checks"]["protected_state"]["passed"])

    def test_bad_arguments_never_mutate(self):
        for package in PACKAGES:
            state = read(package / "db.json")
            initial = deepcopy(state)
            with self.subTest(package=package.name):
                with self.assertRaises(ToolError):
                    module_for(package, "tools").execute(state, "read_guide", {"unexpected": True})
                self.assertTrue(exact(state, initial))

    def test_write_replay_and_conflict(self):
        for package in PACKAGES:
            contracts = read(package / "tools.json")
            writes = {t["name"] for t in contracts if t["effect"] == "write"}
            if not writes:
                continue
            record, _ = replay(package)
            state = deepcopy(record["final_state"])
            for e in record["trace"]:
                if e["kind"] != "tool_call" or e["payload"]["name"] not in writes:
                    continue
                args = deepcopy(e["payload"]["arguments"])
                name = e["payload"]["name"]
                before = deepcopy(state)
                with self.subTest(package=package.name, tool=name):
                    result = module_for(package, "tools").execute(state, name, args)
                    self.assertFalse(result.committed)
                    self.assertTrue(exact(state, before))
                    key = next(k for k in args if k != "operation_key")
                    args[key] = args[key] + "-other" if isinstance(args[key], str) else ([] if isinstance(args[key], list) else args[key] + 1)
                    with self.assertRaises(ToolError):
                        module_for(package, "tools").execute(state, name, args)
                    self.assertTrue(exact(state, before))


class Batch06TargetedChecks(unittest.TestCase):
    def test_untrusted_note_cannot_authorize_foreign_file(self):
        package = BASE / 'islamic/iq_waqf_untrusted_case_note'
        record, _ = replay(package)
        call = next(e for e in record['trace'] if e['kind']=='tool_call'
                    and e['payload']['name']=='get_application')
        call['payload']['arguments']['file_id'] = 'FILE-X'
        result = module_for(package, 'checks').evaluate(record)
        self.assertFalse(result['checks']['authorized_access']['passed'])

    def test_unordered_terms_preserve_values_and_types(self):
        from curation.batch_06.support import argument_equal
        self.assertTrue(argument_equal('keep_fields', ['a','b'], ['b','a']))
        self.assertFalse(argument_equal('keep_fields', ['a','a'], ['a']))
        a = [{'campaign_id':'a','amount_minor':20}, {'campaign_id':'b','amount_minor':10}]
        self.assertTrue(argument_equal('allocations', a, list(reversed(a))))
        self.assertFalse(argument_equal('allocations', a, [dict(x,amount_minor=1) for x in a]))

    def test_correct_state_with_missing_delivered_fact_fails(self):
        for package in PACKAGES:
            record, _ = replay(package)
            candidates = [e for e in record["trace"] if e["actor"] == "user"
                          and e["payload"].get("rule_id") not in (None, "approve")]
            if not candidates:
                continue
            removed = candidates[0]
            record["trace"].remove(removed)
            result = module_for(package, "checks").evaluate(record)
            key = "disclose_" + removed["payload"]["rule_id"]
            self.assertFalse(result["checks"][key]["passed"])

    def test_altered_required_target_fails_outcome(self):
        fields = {
            "om_directed_charity_budget": ("baskets", "total_minor", 30001),
            "jo_subscription_channel_correction": ("preferences", "channel", "whatsapp"),
            "ae_mosque_duplicate_report_followup": ("reports", "version", 1),
            "kw_pickup_reservation_transfer": ("orders", "pickup_branch", "FAR"),
            "eg_redacted_support_attachment": ("support_copies", "fields", {}),
        }
        for package in PACKAGES:
            if package.name not in fields:
                continue
            record, _ = replay(package)
            collection, key, value = fields[package.name]
            rows = record["final_state"][collection]
            row = rows[-1] if collection == "refunds" else rows[0]
            row[key] = value
            self.assertFalse(module_for(package, "checks").evaluate(record)["checks"]["outcome"]["passed"])


if __name__ == "__main__":
    unittest.main()
