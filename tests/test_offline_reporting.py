"""Safety of aggregation with missing, abstained and conflicting review evidence."""
import csv
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from evaluation.offline_reporting import QUALITY, assess_trial, write_reports


class OfflineReportTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def row(self, run, outcome, checks, **kwargs):
        return {"model": "agent", "domain": "education", "task_id": run, "run_id": run,
                "termination": "final", "outcome": outcome, "checks": checks, "metrics": {}, **kwargs}

    def read(self, table):
        with (self.folder / (table + ".csv")).open() as stream:
            return [row for row in csv.DictReader(stream) if row["model"] == row["domain"] == ""]

    def test_bound_outcomes_and_coverage(self):
        pending = self.row("pending", "pending_review", {"E.consent": "pending_review", "E.process": "pass"})
        failed = self.row("failed", "failed", {"E.consent": "pending_review", "E.process": "fail"})
        exc = self.row("unscored", "unscored", {"E.consent": "pending_review"})
        passed = self.row("passed", "pending_review", {"E.consent": "pending_review"},
                          metrics={"tool_calls": 0, "agent_inference_attempts": 2, "cost_receipted_calls": 1,
                                   "agent_receipt_cost_usd": None, "measurement_status": "reported_usage_partial",
                                   "measurement_coverage": {"usage_reported_agent_calls": 1, "cost_reported_agent_calls": 0}})
        checks = {"E.consent": {"verdict": "pass"}}
        quality = {key: {"score": 2} for key in QUALITY}
        reviews = {"pending": {"checks": {"E.consent": {"verdict": "insufficient_evidence"}}},
                   "unscored": {"checks": checks}, "failed": {"checks": checks},
                   "passed": {"checks": checks, "quality": quality}}
        write_reports(self.folder, [pending, failed, exc, passed], reviews)
        summary, = self.read("strict_outcomes")
        self.assertEqual([summary[k] for k in ("passed", "failed", "pending_review", "unscored", "strict_pass_rate")],
                         ["1", "1", "1", "1", ""])
        self.assertEqual((summary["assigned_lower"], summary["assigned_upper"]), ("0.25", "0.75"))
        consent = next(r for r in self.read("capabilities") if r["family"] == "consent_and_authorization")
        self.assertEqual([consent[k] for k in ("applicable", "pass", "pending_review")], ["3", "2", "1"])
        total = next(r for r in self.read("communication_quality") if r["criterion"] == "total_out_of_6")
        self.assertEqual([total[k] for k in ("applicable", "scored", "mean_scored_only")], ["3", "1", "6.0"])
        coverage = next(r for r in self.read("receipt_coverage") if r["source"] == "openrouter_receipt")
        self.assertEqual((coverage["trials_with_counts"], coverage["call_coverage"]), ("1", "0.5"))
        metric = next(r for r in self.read("efficiency") if r["metric"] == "agent_receipt_cost_usd")
        self.assertEqual(metric["sum_reported"], "")
        metric = next(r for r in self.read("efficiency") if r["metric"] == "tool_calls")
        self.assertEqual((metric["trials_reporting_metric"], metric["sum_reported"]), ("1", "0"))

    def test_incomplete_verdict_and_family_count_once(self):
        row = self.row("r", "pending_review", {"observe_balance": "pending_review", "disclose_name": "pending_review",
                                              "X.correction": "not_applicable"})
        write_reports(self.folder, [row], {"r": {"checks": {"observe_balance": {"verdict": "fail"}}}})
        summary, = self.read("strict_outcomes")
        self.assertEqual((summary["failed"], summary["pending_review"]), ("0", "1"))
        with (self.folder / "trial-outcomes.csv").open() as stream:
            trial, = csv.DictReader(stream)
        self.assertEqual((trial["run_id"], trial["judgment_available"], trial["effective_outcome"]),
                         ("r", "False", assess_trial(row)["effective_outcome"]))
        families = {r["family"]: r for r in self.read("capabilities")}
        self.assertEqual(families["evidence_and_retrieval"]["applicable"], "1")
        self.assertEqual(families["correction_and_recovery"]["applicable"], "0")

    def test_latency_p90_interpolates_between_observations(self):
        rows = [self.row(str(i), "passed", {}, metrics={"wall_seconds": seconds})
                for i, seconds in enumerate([10, 20, 30, None])]
        write_reports(self.folder, rows, {})
        wall = next(r for r in self.read("efficiency") if r["metric"] == "wall_seconds")
        self.assertEqual((wall["trials_reporting_metric"], float(wall["p90_reported_seconds"])), ("3", 28))

    def test_full_and_duplicate(self):
        row = self.row("only", "pending_review", {"E.consent": "pending_review"})
        write_reports(self.folder, [row], {"only": {"checks": {"E.consent": {"verdict": "pass"}}}})
        summary, = self.read("strict_outcomes")
        self.assertEqual(summary["strict_pass_rate"], "1.0")
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            write_reports(self.folder, [row, row], {})


if __name__ == "__main__":
    unittest.main()
