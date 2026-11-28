import csv
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from evaluation import offline_audit_sampling as audit
from evaluation import offline_validation as validation


def trials():
    return [
        dict(run_id=f"r-{model}-{domain}-{task}", task_id=f"t-{domain}-{task}", model=str(model), domain=str(domain),
             outcome="failed" if task < 22 else "pending_review", quality_applicable=domain > 0,
             checks={"consent": "fail" if task < 22 else "pending_review", "scope": "pass", "quality": "not_applicable"})
        for model in range(3) for domain in range(5) for task in range(100)
    ]


def read(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


class AllTrialValidation(unittest.TestCase):
    def test_stratified_disjoint_and_reproducible(self):
        rows = trials()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            splits = audit.prepare_audit_review(rows, path, 42)
            self.assertEqual(audit.prepare_audit_review(reversed(rows), path, 42), splits)
            self.assertEqual(Counter(splits.values()), {"main": 1345, "validation": 120, "pilot": 35})
            held = [r for r in rows if splits[r["run_id"]] == "validation"]
            pilot = [r for r in rows if splits[r["run_id"]] == "pilot"]
            strat = lambda rs: Counter((r["model"], r["domain"], r["outcome"]) for r in rs)
            self.assertEqual(set(strat(held).values()), {4})
            self.assertEqual(set(strat(pilot).values()), {1, 2})
            self.assertEqual(len({r["task_id"] for r in pilot}), 35)
            self.assertFalse({r["task_id"] for r in held} & {r["task_id"] for r in pilot})
            manifest = read(path / "validation-sample.csv")
            strict = [r for r in manifest if r["check_id"] == validation.STRICT]
            self.assertAlmostEqual(sum(float(r["weight"]) for r in strict), len(rows))
            self.assertEqual({r["check_id"] for r in manifest}, {validation.STRICT, audit.COMPLETION, "consent", "scope"})
            blank = read(path / "validation-human-a.csv")
            self.assertEqual(set(blank[0]), set(validation.ANSWER_FIELDS))
            self.assertTrue(all(not r["verdict"] for r in blank))
            self.assertEqual(len(read(path / "validation-quality-human-b.csv")), 96 * 3)
            with self.assertRaisesRegex(ValueError, "unique"):
                audit.prepare_audit_review([rows[0], rows[0]], path)

    def test_sampling_short_stratum_and_explicit_packet_checks(self):
        rows = trials()[:20]
        for i, row in enumerate(rows):
            row.update(outcome="failed" if i == 0 else "pending_review", audit_checks=["action", audit.COMPLETION])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            audit.prepare_audit_review(rows, path, 1)
            strict = [r for r in read(path / "validation-sample.csv") if r["check_id"] == validation.STRICT]
            self.assertEqual(Counter(r["original_outcome"] for r in strict), {"failed": 1, "pending_review": 7})
            self.assertEqual({r["check_id"] for r in read(path / "validation-human-b.csv")},
                             {"action", validation.STRICT, audit.COMPLETION})

    def test_weighted_outcome_report_and_blanks(self):
        rows = trials()[:100]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            audit.prepare_audit_review(rows, path, 42)
            manifest = path / "validation-sample.csv"
            a, b, judge = [path / name for name in ("validation-human-a.csv", "validation-human-b.csv", "judge.csv")]
            strict = [r for r in read(manifest) if r["check_id"] == validation.STRICT]
            for name, file in (("a", a), ("b", b), ("judge", judge)):
                with file.open("w", newline="") as f:
                    w = csv.DictWriter(f, fieldnames=validation.ANSWER_FIELDS)
                    w.writeheader()
                    for r in strict:
                        score = "pass" if r["original_outcome"] == "pending_review" or name == "judge" else "fail"
                        w.writerow(dict(sample_id=r["sample_id"], check_id=validation.STRICT, verdict=score,
                                        reviewer_id=name))
            report = audit.audit_validation_report(manifest, judge, a, b)
            self.assertEqual(report["strict_trials"]["reference_vs_judge"]["agreement"], .5)
            weighted = report["weighted_trial_estimates"]
            self.assertAlmostEqual(weighted["agreement_among_comparable"], .78)
            self.assertEqual(weighted["estimated_trial_population"], 100)
            self.assertEqual(report["weighted_trial_estimates_by_original_outcome"]["failed"]["estimated_trial_population"], 22)
            self.assertEqual(report["by_check_sample"][audit.COMPLETION]["judge"]["missing"], 8)
            with self.assertRaisesRegex(ValueError, "different reviewers"):
                audit.audit_validation_report(manifest, judge, a, a)


if __name__ == "__main__":
    unittest.main()
