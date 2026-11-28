import json
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from pathlib import Path
from unittest.mock import Mock

from evaluation.offline_rejected_receipts import rejected_costs, save_rejected_receipt
from tests import test_mini_judge_fallback as fallback


def generated(identifier, *, valid, cost):
    decision = {"verdict": "pass", "reason": "private generated reason",
                "evidence_ids": ["event-1" if valid else "unrecognized-reference"]}
    verdict = {"checks": {"answer": decision, "__normal_completion__": decision}, "quality": {}}
    body = {"choices": [{"finish_reason": "stop", "message": {"role": "assistant",
                                                               "content": json.dumps(verdict)}}],
            "usage": {"cost": cost}, "id": identifier}
    response = Mock(status=200)
    response.read.return_value = json.dumps(body).encode()
    return response


class RejectedJudgeReceiptTests(unittest.TestCase):
    setUp = fallback.MiniJudgeFallbackTests.setUp
    invoke = fallback.MiniJudgeFallbackTests.invoke
    make_trial = fallback.MiniJudgeFallbackTests.make_trial
    run_worker = fallback.MiniJudgeFallbackTests.run_worker

    def test_repeated_rejection_records_both_costs_without_saving_judgment(self):
        self.https.return_value.getresponse.side_effect = [
            generated("gen-first", valid=False, cost=0.11), generated("gen-second", valid=False, cost=0.09)]
        self.run_worker("--execute", "--limit", "1", expected_exit=1)
        protocol_path = next((self.output / "reports").glob("*/judge-protocol.json"))
        protocol = json.loads(protocol_path.read_text())
        self.assertEqual(protocol["evaluated"], 0)
        self.assertEqual(protocol["priced_calls"], 0)
        self.assertEqual(protocol["priced_rejected_calls"], 2)
        self.assertEqual(protocol["receipted_rejected_cost_usd"], 0.2)
        self.assertEqual(protocol["receipted_total_cost_usd"], 0.2)
        saved = [json.loads(p.read_text()) for p in (self.output / "rejected-receipts").glob("*/*.json")]
        self.assertEqual(sorted(saved, key=lambda r: r["id"]),
                         [{"id": "gen-first", "cost_usd": 0.11}, {"id": "gen-second", "cost_usd": 0.09}])
        self.https.return_value.getresponse.side_effect = [generated("gen-accepted", valid=True, cost=0.08)]
        self.run_worker("--execute", "--limit", "1")
        protocol = json.loads(protocol_path.read_text())
        self.assertEqual(protocol["evaluated"], 1)
        self.assertEqual(protocol["priced_calls"], 1)
        self.assertEqual(protocol["receipted_cost_usd"], 0.08)
        self.assertEqual(protocol["receipted_total_cost_usd"], 0.28)

    def test_concurrent_duplicates_and_unidentified_receipts(self):
        with tempfile.TemporaryDirectory() as root:
            dest = Path(root) / "receipts"
            for receipt in ({"cost_usd": 0.2}, {"id": "gen-one"}):
                save_rejected_receipt(dest, receipt)
            self.assertFalse(dest.exists())
            receipt = {"id": "gen-one", "cost_usd": 0.2}
            with ThreadPoolExecutor(max_workers=3) as pool:
                writes = [pool.submit(save_rejected_receipt, dest, receipt) for _ in range(6)]
                for write in writes:
                    write.result()
            self.assertEqual(rejected_costs(dest, set()), [Decimal("0.2")])
            self.assertEqual(rejected_costs(dest, {"gen-one"}), [])
            with self.assertRaisesRegex(ValueError, "Conflicting prices"):
                save_rejected_receipt(dest, {"id": "gen-one", "cost_usd": 0.3})
