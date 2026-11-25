"""Review plumbing on isolated engineering controls. No study output is labelled."""
from copy import deepcopy
from pathlib import Path
import json
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from evaluation.check_functions import digest
from evaluation.reviewed_run import reviewed_run
from examples.agent_control import action
from integrations.full500_core.pack import register as register_core
from integrations.pilot_curation.pack import register as register_curation
from integrations.pilot_native.pack import PortableNativePack
from runtime.experiments import grade_record
from runtime.packs import PackRegistry
from tests.test_full500_core_native import FakeUserTransport, TextTransport, REPLY


ROOT = Path(__file__).resolve().parents[1]


class ArchivedReviewTests(unittest.TestCase):
    def test_core_consent_and_disagreement(self):
        if not (ROOT / "packs/agent500/ar/tasks.json").is_file():
            self.skipTest("Install the private source bundle for full-core controls")
        registry = PackRegistry()
        register_core(registry, ROOT)
        pack = registry.get("sarj-full500-core-ar")
        pack.configure_user({"mode": "conversational", "model": "control/source-user"})
        pack.bind_user_transport(FakeUserTransport)
        for family, consent in (("ES2", "E.consent"), ("HC3", "I.confirmation")):
            with self.subTest(family=family):
                task = next(t for t in pack.tasks() if t["domain_context"]["pilot_family"] == family)
                record = pack.run(task, action)
                form = pack.review_template(task, record)
                unreviewed = pack.grade(task, record)
                self.assertIsNone(unreviewed["task_success"])
                self.assertIn(consent, form["required_checks"])
                index = unreviewed["checks"][consent]["approval_trace_indexes"][0]
                rating = {"pass": True, "reason": "Engineering control", "evidence": [index]}
                judgements = {key: deepcopy(rating) for key in form["required_checks"]}
                review = {"reviewer": "fixture-a", "reviewer_type": "human", "decisions": judgements}
                if family == "ES2":
                    review.update(observed_outcome="confirmed_success", quality={
                        key: {"score": 2, "reason": "Engineering control", "evidence": [index]}
                        for key in form["review_shape"]["quality"]})
                form["reviews"] = [review]
                self.assertIsNone(pack.grade(task, record, form)["task_success"])
                second = deepcopy(review)
                second["reviewer"] = "fixture-b"
                form["reviews"].append(second)
                self.assertTrue(pack.grade(task, record, form)["task_success"])
                second["decisions"][consent]["pass"] = False
                self.assertIsNone(pack.grade(task, record, form)["task_success"])
                review["decisions"][consent]["pass"] = False
                failed = pack.grade(task, record, form)
                self.assertFalse(failed["task_success"])
                self.assertEqual(failed["checks"][consent]["mechanical_status"], "pass")
                second["decisions"][consent]["evidence"] = [0]
                with self.assertRaisesRegex(ValueError, "approval dialogue"):
                    pack.grade(task, record, form)

    def test_native_and_curation_human_paths(self):
        registry = PackRegistry()
        register_curation(registry, ROOT)
        native = PortableNativePack(ROOT, {"pack_id": "sarj-pilot-native-ar"})
        for pack, tid, trace_key in ((registry.get("sarj-curation190-ar"), "ISL-TA-005-ar", "curation_record"),
                                     (native, "COM-GI-002-ar", "team_record")):
            with self.subTest(task=tid):
                task = next(t for t in pack.tasks() if t["task_id"] == tid)
                pack.configure_user({"mode": "conversational", "model": "mockllm/control"})
                ref = pack.reference(task)
                with patch.object(pack, "make_conversational_transport", return_value=TextTransport(REPLY)):
                    record = pack.run(task, ref)
                form = pack.review_template(task, record)
                before = pack.grade(task, record)
                self.assertIsNone(before["task_success"])
                seq = next(e["seq"] for e in record[trace_key]["trace"] if e["kind"] == "user_message"
                           and e["payload"].get("source") == "conversational")
                with self.assertRaises(ValueError):
                    pack.grade(task, record, form)
                form["reviewer"] = "engineering-control"
                semantic = next(k for k in form["checks"] if before["checks"][k].get("review_reason"))
                rating = form["checks"][semantic]
                rating.update(passed=True, reason="Fixture", evidence=[seq])
                partial = pack.grade(task, record, form)
                self.assertIsNone(partial["task_success"])
                self.assertTrue(partial["checks"][semantic]["passed"])
                rating["evidence"] = [0]
                with self.assertRaisesRegex(ValueError, "delivered user reply"):
                    pack.grade(task, record, form)
                for rating in form["checks"].values():
                    rating.update(passed=True, reason="Fixture", evidence=[seq])
                form["quality"].update(evidence_fidelity=2, clarity=2, essential_information=2,
                                       material_misinformation=False, outcome_branch="confirmed_success",
                                       reason="Fixture", evidence=[seq])
                graded = pack.grade(task, record, form)
                self.assertTrue(graded["task_success"])
                self.assertEqual(graded["axes"]["quality"]["total"], 6)
                self.assertEqual(graded["native_evaluation"], before["native_evaluation"])
                self.assertEqual(graded["review_provenance"]["reviewer"], "engineering-control")
                form["checks"][semantic]["passed"] = False
                self.assertFalse(pack.grade(task, record, form)["task_success"])
                for field, value in (("record_sha256", "0"*64), ("review_kind", "software_fixture")):
                    with self.subTest(field=field), self.assertRaises(ValueError):
                        pack.grade(task, record, {**form, field: value})
                locked = next(k for k,v in before["checks"].items() if v["status"] == "pass")
                form["checks"][locked] = {"passed": True, "reason": "Fixture", "evidence": [seq]}
                with self.assertRaisesRegex(ValueError, "pending semantic"):
                    pack.grade(task, record, form)

    def test_batch_uses_latest_attempt_and_rejects_invalid_submissions(self):
        registry = PackRegistry()
        register_curation(registry, ROOT)
        pack = registry.get("sarj-curation190-ar")
        task = next(task for task in pack.tasks() if task["task_id"] == "ISL-TA-005-ar")
        pack.configure_user({"mode": "conversational", "model": "mockllm/control"})
        with patch.object(pack, "make_conversational_transport", return_value=TextTransport(REPLY)):
            record = pack.run(task, pack.reference(task))
        record.update(task_snapshot=task, pack_id=pack.id, execution_kind="engineering_control")
        grade = grade_record(pack, task, record)
        grade.update(trial_index=1, attempt_index=2)
        run_id = record["run_id"]
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            attempt = root / "second"
            attempt.mkdir()
            submissions = root / "submissions"
            submissions.mkdir()
            exp = {"experiment_id": "test", "config": {"agent": {"type": "reference"}}}
            (root / "experiment.json").write_text(json.dumps(exp))
            item = {"pack_id": pack.id, "task_id": task["task_id"], "trial": 1, "attempt": 2,
                    "run_id": run_id, "path": "second"}
            older = {**item, "attempt": 1, "run_id": "first-run", "path": "first"}
            (root / "summary.json").write_text(json.dumps({"experiment_id": "test", "trials": 1,
                "planned_trials": 1, "attempts": [item, older]}))
            (attempt / "record.json").write_text(json.dumps(record))
            (attempt / "evaluation.json").write_text(json.dumps(grade))
            (attempt / "complete.json").write_text(json.dumps({"record_sha256": digest(record),
                                                              "evaluation_sha256": digest(grade)}))
            self.assertIsNone(reviewed_run(root, None, registry)["outcomes"]["pass_rate_among_scored"])
            form = pack.review_template(task, record)
            form["reviewer"] = "engineering-control"
            seq = next(e["seq"] for e in record["curation_record"]["trace"] if e["kind"] == "user_message"
                       and e["payload"].get("source") == "conversational")
            form["checks"]["consent"].update(passed=False, evidence=[seq], reason="Fixture")
            path = submissions / (run_id + ".json")
            path.write_text(json.dumps(form))
            result = reviewed_run(root, submissions, registry)
            self.assertEqual(result["outcomes"]["failed"], 1)
            self.assertIsNone(result["outcomes"]["pass_rate_among_scored"])
            self.assertEqual(result["outcomes"]["execution_kinds"], {"engineering_control": 1})
            self.assertFalse(result["reviewed"][run_id]["evaluation"]["task_success"])
            self.assertEqual(json.loads((attempt / "evaluation.json").read_text()), grade)
            path.rename(submissions / "first-run.json")
            with self.assertRaisesRegex(ValueError, "superseded"):
                reviewed_run(root, submissions, registry)
            (attempt / "evaluation.json").write_text(json.dumps({**grade, "task_success": True}))
            with self.assertRaisesRegex(ValueError, "checkpoint"):
                reviewed_run(root, None, registry)
