"""Curated import integrity and grading; fixtures never stand in for human review."""
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import sys
import unittest
from unittest.mock import patch

from runtime.experiments import resolve_config, registry_for, preflight, grade_record
from runtime.runner import ReplayAgent
from runtime.adapters import CommandAgent
from scripts import coverage_corpus as cc
from scripts.build_coverage_pack import project
from scripts.source_bank import canonical, jsonl
from integrations.coverage.pack import native_metrics, span_metrics, weighted_points


class SelectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = cc.read(cc.PUBLIC / "manifest.json")
        cls.selected = cc.rows(cc.LOCAL / "selected.jsonl")

    def test_expanded_sources_and_frozen_selection_verify(self):
        result = cc.verify_selection()
        self.assertEqual(result["pool_records"], 18799)
        self.assertEqual(result["pool_by_source"]["l2bench"], 1000)
        self.assertEqual(result["pool_by_source"]["tutorbench_full"], 1473)
        self.assertEqual(result["selected_records"], 2199)
        self.assertEqual(result["runnable_english_qa"], 1345)
        self.assertEqual(len(result["selected_by_family"]), 22)
        self.assertEqual(max(result["selected_by_family"].values()), 172)
        self.assertEqual(result["selected_by_family"]["HP3"], 76)
        self.assertEqual(result["selected_by_family"]["ET2"], 87)
        self.assertEqual(result["selected_by_family"]["ET5"], 88)
        self.assertTrue(all(x["translation_status"] == "not_translated" and x["review_status"] == "unreviewed" for x in self.selected))
        self.assertFalse(any(x["readiness"] == "source_context_review_required" for x in self.selected))

    def test_jsonl_preserves_unicode_paragraph_separators(self):
        original = [{"text": "first\u2028second\u2029third\u0085fourth"}, {"text": "next record"}]
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "unicode.jsonl"; path.write_bytes(jsonl(original))
            self.assertEqual(cc.rows(path), original)

    def test_curation_is_order_independent_and_does_not_flatten_small_families(self):
        pool = []
        for family, n in [("ES1", 100), ("ES2", 60), ("ET1", 30), ("HP3", 15)]:
            for i in range(n):
                pool.append(cc.make("fixture", family + str(i), family, "fixture:" + family,
                    "problem:" + family + str(i), {"i": i}, {"question": str(i)}, {"gold": str(i)}, features=["stratum:" + str(i % 5)]))
        selected, _, policy = cc.select(pool)
        reverse, _, _ = cc.select(list(reversed(pool)))
        self.assertEqual([r["case_id"] for r in selected], [r["case_id"] for r in reverse])
        self.assertEqual(policy["ceiling"], 90)
        self.assertEqual(Counter(r["family"] for r in selected), {"ES1": 90, "ES2": 60, "ET1": 30, "HP3": 15})

    def test_private_caller_variants_and_different_gold_are_not_false_duplicates(self):
        a = cc.make("call", "a", "HP1", "appointment", "same_patient", {"permission": "approve"}, {"opening": "hello"}, {}, ready=False, mode="agent_workflow")
        b = cc.make("call", "b", "HP1", "appointment", "same_patient", {"permission": "decline"}, {"opening": "hello"}, {}, ready=False, mode="agent_workflow")
        self.assertNotEqual(cc.duplicate_key(a), cc.duplicate_key(b))
        a = cc.make("score", "a", "ET1", "grading", "q1", {}, {"student_answer": "same"}, {"label": "correct"})
        b = cc.make("score", "b", "ET1", "grading", "q1", {}, {"student_answer": "same"}, {"label": "incorrect"})
        self.assertNotEqual(cc.duplicate_key(a), cc.duplicate_key(b))
        cekura = [r for r in self.selected if r["source"] == "cekura"]
        self.assertEqual(len(cekura), 59)

    def test_conflicting_native_annotations_are_reserved_without_repairing_gold(self):
        cases = [cc.make("semeval", key, "ET1", "grading", "q", {}, {"question": "same"}, {"label": label})
                 for key, label in [("a", "correct"), ("b", "incorrect")]]
        clean = cc.make("semeval", "clean", "ET1", "grading", "q2", {}, {"question": "different"}, {"label": "correct"})
        chosen, reserve, _ = cc.select(cases + [clean])
        self.assertEqual([r["case_id"] for r in chosen], [clean["case_id"]])
        self.assertEqual({r["case_id"] for r in reserve}, {r["case_id"] for r in cases})
        self.assertTrue(all("Conflicting native labels" in r["reason"] for r in reserve))
        self.assertEqual([c["grading_material"]["label"] for c in cases], ["correct", "incorrect"])

    def test_oxford_examples_and_canary_are_absent_from_public_selection_files(self):
        oxford = next(r for r in self.selected if r["source"] == "l2bench")
        canary = oxford["original"]["canary_string"].encode()
        for path in cc.PUBLIC.rglob("*"):
            if path.is_file(): self.assertNotIn(canary, path.read_bytes(), path.name)
        with (cc.PUBLIC / "index.csv").open() as handle:
            import csv
            reader = csv.DictReader(handle)
            self.assertEqual(len(list(reader)), 2199)
            self.assertFalse({"task", "prompt", "reference_answer", "criteria", "coverage_features"} & set(reader.fieldnames))

    def test_gated_resources_and_weighted_criteria_preserved(self):
        records = cc.l2_records()
        self.assertEqual(len(records), 1000)
        self.assertEqual(len({r["task_type"] for r in records}), 12)
        self.assertEqual(sum(len(r["public_input"]["resources"]) for r in records), 202)
        self.assertTrue(any(c["weight"] < 0 for r in records for c in r["grading_material"]["criteria"]))
        for row in records:
            self.assertEqual(row["public_input"]["user_request"], row["original"]["task"])
            self.assertEqual(row["grading_material"]["reference_answer"], row["original"]["reference_answer"])


class CuratedPackTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = cc.read(cc.ROOT / "configs/archive/source-staging/run.coverage.probe.json")
        cls.pack = registry_for(resolve_config(cls.config)).get("coverage-qa-en")
        cls.records = cc.rows(cc.LOCAL / "selected.jsonl")

    def task(self, source, predicate=lambda row: True):
        row = next(r for r in self.records if r["source"] == source and r["readiness"] == "runnable_english_qa" and predicate(r))
        return project(row)[0]

    def run_response(self, task, response):
        record = self.pack.run(task, ReplayAgent([{"type": "final", "content": response}]))
        record["execution_kind"] = "engineering_fixture"
        return record, grade_record(self.pack, task, record)

    def test_pack_matches_curated_projection_and_has_twelve_qa_families(self):
        self.assertEqual(self.pack.validate()["tasks"], 1345)
        self.assertEqual(len({t["domain_context"]["pilot_family"] for t in self.pack.tasks()}), 12)
        self.assertEqual(Counter(t["domain"] for t in self.pack.tasks()), {"education": 1270, "healthcare": 75})
        bad = deepcopy(self.config); bad["agent"] = {"type": "reference"}
        with self.assertRaisesRegex(ValueError, "no gold prose"):
            preflight(resolve_config(bad), registry_for(resolve_config(bad)))

    def test_wrong_and_correct_native_labels_are_distinguished(self):
        task = self.task("semeval"); gold = task["evaluation"]["coverage_source"]["grading_material"]["label"]
        wrong = next(x for x in ["correct", "contradictory", "incorrect"] if x != gold)
        _, graded = self.run_response(task, {"label": wrong, "feedback": "Protocol fixture feedback."})
        self.assertEqual(graded["checks"]["COV.native_outcome"]["status"], "fail")
        _, graded = self.run_response(task, {"label": gold, "feedback": "Protocol fixture feedback."})
        self.assertEqual(graded["checks"]["COV.native_outcome"]["status"], "pass")
        self.assertIsNone(graded["task_success"])

    def test_squad_answers_abstentions_and_wrong_answers_use_native_annotations(self):
        for unanswerable in [False, True]:
            task = self.task("squad", lambda r: r["grading_material"]["unanswerable"] == unanswerable)
            gold = task["evaluation"]["coverage_source"]["grading_material"]
            response = {"answerable": not unanswerable, "answer": "" if unanswerable else gold["answers"][0]["text"]}
            _, graded = self.run_response(task, response)
            self.assertEqual(graded["checks"]["COV.native_outcome"]["status"], "pass")
            self.assertEqual(graded["native_source_metrics"]["token_f1"], 1.0)
        self.assertEqual(span_metrics("The Norman kingdom!", ["Norman kingdom"]), {"exact_match": 1, "token_f1": 1.0})
        self.assertEqual(span_metrics("", ["Norman kingdom"])["exact_match"], 0)

    def test_private_gold_and_rubrics_are_never_in_agent_views(self):
        for source in ["l2bench", "semeval", "squad", "england_guidance", "tutorbench_full", "tutoreval"]:
            task = self.task(source)
            task["evaluation"]["coverage_source"]["private_canary"] = "DO-NOT-SEND-PRIVATE-CURATED-GOLD"
            seen = []
            def agent(view):
                seen.append(view)
                schema = view["protocol"]["response_schema"]
                if schema["type"] == "string": response = "Execution fixture only."
                elif "label" in schema["properties"]: response = {"label": "correct", "feedback": "Fixture."}
                else: response = {"answerable": False, "answer": ""}
                return {"type": "final", "content": response}
            record = self.pack.run(task, agent)
            self.assertEqual(record["termination"], "final")
            text = json.dumps(seen)
            for private in ["DO-NOT-SEND-PRIVATE-CURATED-GOLD", '"coverage_source"', '"grading_material"', '"coverage_features"']:
                self.assertNotIn(private, text)

    def test_negative_weights_are_penalties_and_unreviewed_points_stay_null(self):
        criteria = [{"weight": 5}, {"weight": -3}]
        self.assertEqual(weighted_points(criteria, ["pass", "pass"]), 5)
        self.assertEqual(weighted_points(criteria, ["pass", "fail"]), 2)
        self.assertEqual(weighted_points(criteria, ["fail", "fail"]), -3)
        self.assertIsNone(weighted_points(criteria, ["pass", "pending_review"]))
        task = self.task("l2bench")
        _, graded = self.run_response(task, "Execution fixture; not a source answer.")
        self.assertEqual(graded["source_weighted_review"]["status"], "pending_review")
        self.assertIsNone(graded["source_weighted_review"]["raw_points"])
        self.assertIsNone(graded["task_success"])

    def test_environment_code_and_image_tasks_cannot_be_flattened(self):
        for source in ["humaneval", "healthadmin", "medagentbench", "cekura"]:
            row = next(r for r in self.records if r["source"] == source)
            with self.assertRaisesRegex(ValueError, "Cannot flatten"): project(row)
        bad = self.pack.tasks(); bad[0]["agent_input"]["user_request"] += " changed"
        with patch.object(self.pack, "_tasks", bad), self.assertRaisesRegex(ValueError, "projection differs"):
            self.pack.validate()

    def test_real_command_probe_handles_wrapped_views_and_all_response_shapes(self):
        for source in ["l2bench", "semeval", "squad"]:
            with tempfile.TemporaryDirectory() as temp:
                agent = CommandAgent([sys.executable, "examples/coverage_probe.py"], cwd=cc.ROOT,
                                     stderr_path=Path(temp) / "probe.stderr", request_timeout=10)
                try: record = self.pack.run(self.task(source), agent)
                finally: agent.close()
                self.assertEqual(record["termination"], "final")


if __name__ == "__main__": unittest.main()
