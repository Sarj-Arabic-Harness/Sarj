import csv
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from evaluation.offline_audit_reporting import NORMAL_COMPLETION, audit_strict_vote, write_audit_reports


class AllTrialAuditReports(unittest.TestCase):
    def setUp(self):
        self.work = TemporaryDirectory()
        self.addCleanup(self.work.cleanup)
        self.folder = Path(self.work.name)

    def row(self, run, outcome="failed", termination="final", **checks):
        return dict(run_id=run, task_id=run, model="agent", domain="education", termination=termination,
                    outcome=outcome, checks=checks)

    def review(self, gate="pass", **checks):
        return {"checks": {key: {"verdict": value, "evidence_ids": ["ev.1"]}
                           for key, value in {**checks, NORMAL_COMPLETION: gate}.items()}}

    def read(self, name):
        with (self.folder / (name + ".csv")).open() as stream:
            return list(csv.DictReader(stream))

    def test_disputed_rule_can_coexist_with_confirmed_trial_failure(self):
        rows = [self.row("a", x="fail", y="pass", z="not_applicable"),
                self.row("b", x="fail", y="pass"), self.row("c", termination="agent_error", x="pass")]
        verdicts = {"a": self.review(x="pass", y="pass"), "b": self.review(x="pass", y="fail"),
                    "c": self.review(gate="fail", x="pass")}
        write_audit_reports(self.folder, rows, verdicts)
        a, b, c = self.read("audit-trials")
        self.assertEqual((a["native_outcome"], a["judge_outcome"], a["comparison"]),
                         ("failed", "passed", "possible_false_failure"))
        self.assertEqual((b["comparison"], b["disputed_failed_requirements"], b["judge_failed_native_passes"]),
                         ("both_failed", "1", "1"))
        self.assertEqual((c["comparison"], c["native_failed_requirements"], c["gate_comparison"]),
                         ("both_failed", "0", "upheld_failure"))
        self.assertEqual({r["run_id"] for r in self.read("audit-human-review-queue")}, {"a", "b"})
        self.assertEqual(len(self.read("audit-checks")), 8)
        totals = [r for r in self.read("audit-check-totals-cross-tab")
                  if r["model"] == r["domain"] == "" and r["check_type"] == "required_check"]
        self.assertEqual({r["comparison"]: r["count"] for r in totals},
                         {"new_failure_on_native_pass": "1", "disputed_failure": "2", "agreed_pass": "2"})

    def test_not_reviewed_abstained_resolved_pending_and_infrastructure(self):
        rows = [self.row("a", x="fail"), self.row("b", x="fail"), self.row("c", outcome="pending_review", x="pending_review"),
                self.row("d", outcome="unscored", termination="infrastructure_error", x="pending_review")]
        verdicts = {"b": self.review(x="insufficient_evidence"), "c": self.review(x="fail"),
                    "d": self.review(gate="insufficient_evidence", x="insufficient_evidence")}
        write_audit_reports(self.folder, rows, verdicts)
        a, b, c, d = self.read("audit-trials")
        self.assertEqual((a["judge_outcome"], a["unreviewed_failed_requirements"]), ("not_reviewed", "1"))
        self.assertEqual((b["judge_outcome"], b["inconclusive_failed_requirements"]), ("inconclusive", "1"))
        self.assertEqual((c["native_outcome"], c["judge_outcome"], c["judge_failed_native_pending"]),
                         ("pending_review", "failed", "1"))
        self.assertEqual(d["comparison"], "native_unscored")
        self.assertEqual(b["human_review_reason"], "unresolved_evidence")

    def test_incomplete_extra_check_unknown_trial_and_duplicates_rejected(self):
        row = self.row("a", x="fail")
        for cases, verdicts in [
            ([row], {"a": self.review()}), ([row], {"a": self.review(x="pass", y="fail")}),
            ([row], {"a": self.review(x="maybe")}), ([row], {"b": self.review(x="fail")}), ([row, row], {}),
        ]:
            with self.subTest(cases=cases, verdicts=verdicts), self.assertRaises(ValueError):
                write_audit_reports(self.folder, cases, verdicts)

    def test_infrastructure_without_packet_is_excluded_from_remaining_judge_work(self):
        rows = [self.row("a", outcome="unscored", termination="infrastructure_error", x="pending_review")]
        write_audit_reports(self.folder, rows, {})
        trial, = self.read("audit-trials")
        self.assertEqual(trial["judge_outcome"], "excluded_infrastructure")
        self.assertEqual(trial["human_review_requested"], "False")
        self.assertEqual({c["comparison"] for c in self.read("audit-checks")}, {"excluded_infrastructure"})

    def test_strict_vote_and_all_trial_quality_coverage(self):
        self.assertEqual(audit_strict_vote(None), "abstain")
        with self.assertRaises(ValueError):
            audit_strict_vote({"checks": {"x": {"verdict": "pass"}}})
        rows = [dict(self.row("a", x="fail"), quality_applicable=True),
                dict(self.row("b", outcome="pending_review", x="pending_review"), quality_applicable=True),
                dict(self.row("c", outcome="passed", x="pass"), quality_applicable=True),
                dict(self.row("d", x="fail"), quality_applicable=False)]
        judgment = self.review(x="fail")
        judgment["quality"] = {"clarity": {"score": 0}, "evidence_fidelity": {"score": 1},
                               "essential_information": {"score": 2}}
        self.assertEqual(audit_strict_vote(judgment), "fail")
        write_audit_reports(self.folder, rows, {"a": judgment})
        quality = {r["criterion"]: r for r in self.read("audit-communication-quality") if r["model"] == r["domain"] == ""}
        total = quality["total_out_of_6"]
        self.assertEqual([total[k] for k in ("assigned", "eligible_for_judge", "applicable", "scored", "mean_scored_only")],
                         ["4", "3", "3", "1", "3.0"])
        self.assertEqual(quality["clarity"]["mean_scored_only"], "0.0")

    def test_empty_queue_has_header(self):
        write_audit_reports(self.folder, [self.row("a", x="fail")], {})
        self.assertEqual(self.read("audit-human-review-queue"), [])
        self.assertIn("human_review_reason", (self.folder / "audit-human-review-queue.csv").read_text())


if __name__ == "__main__":
    unittest.main()
