import csv
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from evaluation import offline_validation as validation


def trials():
    return [
        {
            "model": str(model), "domain": str(domain), "task_id": f"{domain}-{task}",
            "run_id": f"run-{model}-{domain}-{task}",
            "checks": {"x": "pending_review", "y": "pass"},
            "grade": "pending_review" if task < 32 + model else "failed",
        }
        for model in range(3) for domain in range(5) for task in range(60)
    ]


def write_votes(path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["sample_id", "check_id", "reviewer_id", "verdict"])
        writer.writeheader()
        writer.writerows(rows)


class ValidationTest(unittest.TestCase):
    def test_independent_stratified_holdout(self):
        rows = trials()
        splits = validation.split_trials(rows)
        self.assertEqual(splits, validation.split_trials(reversed(rows)))
        self.assertNotEqual(splits, validation.split_trials(rows, seed=1))
        self.assertEqual(Counter(splits.values()), {"main":710, "validation":120, "pilot":35, "failure_audit":35})
        held = [r for r in rows if splits[r["run_id"]] == "validation"]
        pilot = [r for r in rows if splits[r["run_id"]] == "pilot"]
        self.assertEqual(set(Counter((r["model"], r["domain"]) for r in held).values()), {8})
        self.assertEqual(len({r["task_id"] for r in pilot}), len(pilot))
        self.assertFalse({r["task_id"] for r in pilot}.intersection(r["task_id"] for r in held))
        self.assertTrue(all(r["grade"] == "pending_review" for r in held+pilot))
        weights = validation.validation_weights(rows, splits)
        self.assertAlmostEqual(sum(weights.values()), sum(r["grade"] == "pending_review" for r in rows))
        self.assertEqual(validation.split_trials([]), {})
        with self.assertRaisesRegex(ValueError, "unique"):
            validation.split_trials([rows[0], rows[0]])

    def test_blind_export_weighted_report_and_review_integrity(self):
        rows = [r for r in trials() if r["domain"] == "0" and r["model"] == "0"][:12]
        splits = validation.split_trials(rows)
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            validation.write_review_files(rows, splits, folder)
            manifest = folder / "validation-sample.csv"
            a, b, judge, arb = [folder / n for n in ("validation-human-a.csv", "validation-human-b.csv",
                                                       "judge.csv", "adjudicated.csv")]
            with a.open() as stream:
                template = csv.DictReader(stream)
                self.assertEqual(tuple(template.fieldnames), validation.ANSWER_FIELDS)
                blank = list(template)
            self.assertEqual(len(blank), 16)
            self.assertEqual({r["check_id"] for r in blank}, {"strict_success", "x"})
            self.assertTrue(all(not (r["reviewer_id"] or r["verdict"]) for r in blank))
            strict_ids = [r["sample_id"] for r in blank if r["check_id"] == "strict_success"]

            def vote(index, who, verdict):
                return dict(sample_id=strict_ids[index], check_id="strict_success", reviewer_id=who, verdict=verdict)

            write_votes(a, [vote(0,"A","pass"), vote(1,"A","fail"), vote(2,"A","abstain")])
            write_votes(b, [vote(0,"B","pass"), vote(1,"B","pass"), vote(2,"B","pass")])
            write_votes(judge, [vote(0,"","fail"), vote(1,"","pass"), vote(2,"","abstain")])
            write_votes(arb, [vote(1,"C","fail")])
            report = validation.validation_report(manifest, judge, a, b, arb)
            trial = report["trials"]
            self.assertEqual(trial["n_expected"], 8)
            self.assertEqual(trial["n_human_disagreements"], 1)
            self.assertEqual(trial["n_adjudicated"], 1)
            self.assertEqual(trial["human_agreement"]["agreement"], 0.5)
            self.assertEqual(trial["reference_vs_judge"]["n_comparable"], 2)
            self.assertEqual(trial["reference_vs_judge"]["agreement"], 0)
            self.assertEqual(trial["judge"]["abstain"], 1)
            w = report["weighted_pending_trial_estimates"]
            self.assertEqual(w["pending_population"], 12)
            self.assertEqual(w["reference_vs_judge"]["agreement_bounds_for_missing_or_abstained"], [0, .75])
            self.assertEqual(w["reference_vs_judge"]["confusion_row_reference_column_prediction"]["pass"]["fail"], 1.5)
            with self.assertRaisesRegex(ValueError, "different reviewers"):
                validation.validation_report(manifest, judge, a, a)
            write_votes(arb, [vote(1,"A","fail")])
            with self.assertRaisesRegex(ValueError, "third reviewer"):
                validation.validation_report(manifest, judge, a, b, arb)
            write_votes(judge, [vote(0,"","pass"), vote(0,"","pass")])
            with self.assertRaisesRegex(ValueError, "duplicate"):
                validation.validation_report(manifest, judge, a, b)
            write_votes(judge, [dict(vote(0,"","pass"), check_id="wrong")])
            with self.assertRaisesRegex(ValueError, "out-of-sample"):
                validation.validation_report(manifest, judge, a, b)

    def test_quality_forms_and_numeric_agreement(self):
        rows = [dict(r, quality_applicable=i < 3) for i, r in enumerate(trials()[:5])]
        splits = {r["run_id"]: "validation" for r in rows}
        splits[rows[2]["run_id"]] = "pilot"
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            validation.write_review_files(rows, splits, folder)
            sample = folder / "validation-quality-sample.csv"
            a, b = (folder / f"validation-quality-human-{name}.csv" for name in ("a", "b"))
            judge = folder / "judge-quality-validation.csv"
            with a.open() as stream:
                reader = csv.DictReader(stream)
                self.assertEqual(tuple(reader.fieldnames), validation.QUALITY_ANSWER_FIELDS)
                blank = list(reader)
            ids = [row["run_id"] for row in rows[:2]]
            self.assertEqual({r["sample_id"] for r in blank}, set(ids))
            self.assertEqual(len(blank), 6)
            self.assertTrue(all(not r["score"] and not r["reviewer_id"] for r in blank))
            def ratings(path, reviewer, criterion_scores):
                fields = ["sample_id", "criterion_id", "score"] + (["reviewer_id"] if reviewer else [])
                with path.open("w", newline="") as stream:
                    writer = csv.DictWriter(stream, fieldnames=fields)
                    writer.writeheader()
                    for (idx, criterion), value in criterion_scores.items():
                        record = dict(sample_id=ids[idx], criterion_id=criterion, score=value)
                        if reviewer:
                            record["reviewer_id"] = reviewer
                        writer.writerow(record)

            ratings(a, "first", {(0, "clarity"): 0, (1, "clarity"): 2,
                                 (0, "evidence_fidelity"): "abstain"})
            ratings(b, "second", {(0, "clarity"): 0, (1, "clarity"): 1,
                                  (0, "evidence_fidelity"): 2})
            ratings(judge, None, {(0, "clarity"): 2, (1, "clarity"): 2,
                                  (0, "evidence_fidelity"): "abstain"})
            report = validation.quality_validation_report(sample, a, b, judge)
            self.assertEqual(report["n_eligible_validation_trials"], 2)
            clarity = report["by_criterion"]["clarity"]
            self.assertEqual(clarity["human_a_vs_human_b"]["exact_agreement"], 0.5)
            self.assertEqual(clarity["human_a_vs_human_b"]["within_one_agreement"], 1.0)
            self.assertEqual(clarity["human_a_vs_human_b"]["mean_absolute_error"], 0.5)
            self.assertEqual(clarity["human_a_vs_judge"]["mean_absolute_error"], 1)
            self.assertEqual(clarity["human_b_vs_judge"]["mean_absolute_error"], 1.5)
            self.assertEqual(clarity["reference_vs_judge"]["paired_coverage"], 0.5)
            self.assertEqual(clarity["reference_vs_judge"]["within_one_agreement"], 0)
            missing = report["by_criterion"]["essential_information"]
            self.assertEqual(missing["judge"]["n_missing"], 2)
            self.assertIsNone(missing["human_a_vs_judge"]["mean_absolute_error"])
            self.assertEqual(report["by_criterion"]["evidence_fidelity"]["human_a"]["n_abstained"], 1)
            without = validation.quality_validation_report(sample, a, b)
            self.assertNotIn("judge", without["by_criterion"]["clarity"])
            ratings(judge, None, {(0, "clarity"): 3})
            with self.assertRaisesRegex(ValueError, "invalid score"):
                validation.quality_validation_report(sample, a, b, judge)
            with self.assertRaisesRegex(ValueError, "different reviewers"):
                validation.quality_validation_report(sample, a, a)

    def test_reexport_preserves_completed_form(self):
        rows = trials()
        splits = validation.split_trials(rows)
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            validation.write_review_files(rows, splits, folder)
            path = folder / "validation-human-a.csv"
            with path.open() as stream:
                answers = list(csv.DictReader(stream))
            answers[0].update(reviewer_id="reader", verdict="fail")
            with path.open("w", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=validation.ANSWER_FIELDS)
                writer.writeheader()
                writer.writerows(reversed(answers))
            body = path.read_bytes()
            validation.write_review_files(rows, splits, folder)
            self.assertEqual(body, path.read_bytes())


if __name__ == "__main__":
    unittest.main()
