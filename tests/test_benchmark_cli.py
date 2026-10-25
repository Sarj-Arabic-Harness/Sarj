"""The public CLI must use the full corpus and preserve truthful scoring status."""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import tempfile
import unittest

from scripts.benchmark import main


class BenchmarkCLITests(unittest.TestCase):
    def test_list_uses_all_four_families_and_48_records(self):
        out = StringIO()
        with redirect_stdout(out):
            self.assertEqual(main(["list", "--json"]), 0)
        rows = json.loads(out.getvalue())
        self.assertEqual(len(rows), 48)
        self.assertEqual({r["benchmark_metadata"]["family"] for r in rows}, {"ES2", "ET1", "HP1", "HC1"})

    def test_family_replay_writes_actual_decline_and_pending_reviews(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "hp1"
            with redirect_stdout(StringIO()):
                self.assertEqual(main(["replay", "--family", "HP1", "--output", str(output)]), 0)
            summary = json.loads((output / "summary.json").read_text())
            self.assertEqual(summary["trials"], 12)
            self.assertEqual(summary["pending_review"], 12)
            self.assertEqual(summary["strict_scored"], 0)
            self.assertEqual(summary["utility"]["passed"], 12)
            records = [json.loads(p.read_text()) for p in output.glob("*/record.json")]
            declined = [r for r in records if r["task_snapshot"]["evaluation"]["target"]["expected_outcome"] == "declined"]
            self.assertEqual(len(declined), 2)
            for record in declined:
                self.assertEqual(record["initial_state"], record["final_state"])
                events = [e for e in record["trace"] if e["type"] == "ask_user"]
                self.assertTrue(any(e["decision"] == "decline" and e["approval"] is None for e in events))


if __name__ == "__main__":
    unittest.main()
