"""The original native receipt checks must replay the actual controller version."""
from copy import deepcopy
import json
from pathlib import Path
import unittest
from integrations.native_engine.bridge import register
from runtime.packs import ROOT, PackRegistry


class ControllerOverlayReceiptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        registry = PackRegistry(); register(registry, ROOT)
        cls.pack = registry.get("team-current")
        cls.fixtures = [json.loads(path.read_text())["native_record"]
                        for path in (ROOT / "tests/fixtures/native_receipts").glob("*.json")]

    def native_grade(self, record):
        with self.pack.worker() as worker:
            return worker.request(op="grade", record=record)

    def test_fact_receipts_replay_exact_controller_even_without_interpreter_overlay(self):
        self.assertEqual(len(self.fixtures), 2)
        for record in self.fixtures:
            self.assertNotIn("local_overlay", record["simulator"]["metadata"])
            self.assertTrue(any(e["payload"].get("local_overlay") for e in record["trace"] if e["kind"]=="simulator_interpretation"))
            result = self.native_grade(record)
            check = "order_delivered" if record["task"]["task_id"]=="COM-GI-001-ar" else "case_delivered"
            self.assertTrue(result["checks"][check]["passed"])
            self.assertIsNone(result["task_success"])
            self.assertEqual(result["evaluation_status"], "pending_review")

    def test_forged_fact_and_receipt_link_still_fail_original_checks(self):
        for original in self.fixtures:
            for kind in ["reply", "rule", "link", "digest", "approval"]:
                record = deepcopy(original)
                reply = next(e for e in record["trace"] if e["kind"]=="user_message" and e["payload"].get("source")=="simulator")
                audit = next(e for e in record["trace"] if e["kind"]=="simulator_interpretation")
                if kind=="reply":reply["payload"]["content"] += " forged"
                elif kind=="rule":reply["payload"]["rule_id"] = "invented-rule"
                elif kind=="link":reply["payload"]["interpretation_seq"] += 100
                elif kind=="digest":audit["payload"]["input_digest"] = "0"*64
                else:reply["payload"]["approval_scope"]={"invented_authority":True}
                result = self.native_grade(record)
                check = "order_delivered" if record["task"]["task_id"]=="COM-GI-001-ar" else "case_delivered"
                self.assertFalse(result["checks"][check]["passed"], (record["task"]["task_id"],kind))

    def test_wrong_extension_hash_is_an_evaluator_issue_never_a_success(self):
        record = deepcopy(self.fixtures[0])
        proof = next(e for e in record["trace"] if e["kind"]=="simulator_interpretation")
        proof["payload"]["local_overlay"]["source_sha256"] = "0"*64
        with self.assertRaisesRegex(ValueError, "operation failed"):
            self.native_grade(record)
