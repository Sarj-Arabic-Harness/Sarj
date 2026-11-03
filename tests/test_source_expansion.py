"""Source imports, private projections, translation locks and honest pending scores."""
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from scripts import source_bank as sb
from scripts.build_source_qa import tasks_from_rows
from runtime.experiments import resolve_config, registry_for, preflight, grade_record
from evaluation.check_functions import task_dimensions

ROOT=Path(__file__).resolve().parents[1]


def read_rows():
    return [json.loads(x) for x in (sb.BANK/"records.jsonl").read_text().splitlines()]


class SourceBankTests(unittest.TestCase):
    def test_complete_pinned_inventory_and_honest_readiness(self):
        checked=sb.verify()
        self.assertEqual(checked["by_source"],{"mathdial":200,"tutorbench":30,"teacharena":354,"medagentbench":180,"cekura":59})
        self.assertEqual(checked["records"],823)
        self.assertEqual(checked["readiness"]["runnable_english_qa"],332)
        self.assertEqual(len(checked["families"]),15)
        rows=read_rows()
        self.assertTrue(all(r["source_language"]=="en" and r["translation_status"]=="not_translated" and r["review_status"]=="unreviewed" for r in rows))
        math=[r for r in rows if r["source"]=="mathdial"]
        qids={r["original"]["qid"] for r in math}
        old=sb.load(ROOT/"benchmark/sources/mathdial_selection.json")
        self.assertEqual(len(qids),200)
        self.assertFalse(qids & {x["qid"] for x in old["items"]})
        med=[r for r in rows if r["source"]=="medagentbench"]
        self.assertEqual(Counter(r["original"]["id"].split("_")[0] for r in med),{f"task{i}":30 for i in [1,2,3,4,6,7]})

    def test_normalization_reproduces_imported_bytes(self):
        try:
            import pyarrow.parquet  # optional: only source rebuilding needs Arrow
        except ImportError:
            self.skipTest("Install the source-import extra to rebuild the Parquet projection")
        with tempfile.TemporaryDirectory() as temp:
            bank=Path(temp)
            (bank/"artifacts").symlink_to(sb.BANK/"artifacts",target_is_directory=True)
            self.assertEqual(sb.jsonl(sb.normalized(bank)),(sb.BANK/"records.jsonl").read_bytes())

    def test_translation_units_are_order_stable_and_keep_machine_fields_private(self):
        rows=read_rows()
        original=sb.jsonl([u for r in rows for u in sb.source_units(r)])
        reordered=json.loads(sb.canonical(rows))
        self.assertEqual(original,sb.jsonl([u for r in reordered for u in sb.source_units(r)]))
        units=[json.loads(x) for x in original.splitlines()]
        self.assertTrue(all(u["target_text"] is None and u["review_status"]=="unreviewed" for u in units))
        self.assertFalse(any(u["source_pointer"].endswith("/condition") for u in units))
        callers=[u for u in units if u["source"]=="cekura" and "/caller_instructions" in u["source_pointer"]]
        self.assertTrue(callers)
        self.assertTrue(all(u["visibility"]=="simulator_private" for u in callers))

    def test_translation_handoff_rejects_source_edits_duplicates_and_number_substitution(self):
        units=[json.loads(x) for x in (sb.BANK/"translation_template.jsonl").read_text().splitlines()]
        unit=next(u for u in units if "1" in u["preserved_tokens"])
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/"draft.jsonl"
            def check(value):
                path.write_bytes(sb.jsonl(value));return sb.check_translation(path)
            draft=deepcopy(unit);draft["target_text"]=unit["source_text"]
            result=check([draft])
            self.assertEqual(result["promoted_cases"],0)
            self.assertEqual(result["semantic_review"],"pending")
            self.assertEqual(result["translated_units"],1)
            for change in [{"source_text":"edited"},{"review_status":"reviewed"},{"case_id":"wrong"}]:
                with self.assertRaises(ValueError):check([{**draft,**change}])
            with self.assertRaises(ValueError):check([draft,draft])
            draft["target_text"]=" ".join("10" if t=="1" else t for t in unit["preserved_tokens"])
            with self.assertRaisesRegex(ValueError,"protected"):check([draft])

    def test_source_and_catalog_tampering_are_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            bank=Path(temp)/"source_bank"
            shutil.copytree(sb.BANK,bank,copy_function=lambda src,dst:Path(dst).symlink_to(src))
            def replace(name,value):
                path=bank/name;path.unlink();path.write_bytes(value)
            replace("catalog.csv",b"altered index\n")
            with self.assertRaisesRegex(ValueError,"Catalog"):sb.verify(bank)
            replace("catalog.csv",(sb.BANK/"catalog.csv").read_bytes())
            manifest=sb.load(bank/"manifest.json");manifest["families"]["ES2"]+=1
            replace("manifest.json",json.dumps(manifest).encode())
            with self.assertRaisesRegex(ValueError,"count mismatch"):sb.verify(bank)
            replace("manifest.json",(sb.BANK/"manifest.json").read_bytes())
            replace("artifacts/cekura.jsonl",b"[]\n")
            with self.assertRaisesRegex(ValueError,"source hash"):sb.verify(bank)


class SourceQATests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config=json.loads((ROOT/"configs/archive/source-staging/run.source_qa.reserve.probe.json").read_text())
        cls.pack=registry_for(resolve_config(cls.config)).get("source-qa-en")

    def test_only_self_contained_text_cases_are_executable(self):
        self.assertEqual(self.pack.validate()["tasks"],332)
        tasks=self.pack.tasks()
        self.assertEqual(Counter(t["domain_context"]["pilot_family"] for t in tasks),{"ES1":5,"ES2":210,"ET6":117})
        sources={r["case_id"]:r for r in read_rows()}
        for task in tasks:
            row=sources[task["domain_context"]["source_case_id"]]
            self.assertEqual(row["readiness"],"runnable_english_qa")
            self.assertEqual(task["protocol"]["allowed_actions"],["final"])
            self.assertFalse(row["public_input"].get("image_ref"))
            self.assertEqual(task_dimensions(task)["execution_mode"],"fixed_response")
            self.assertEqual(set(task["abilities"]),set(task["evaluation"]["ability_map"]))

    def test_private_source_answers_never_reach_the_agent_and_scores_stay_pending(self):
        for family in ["ES1","ES2","ET6"]:
            task=next(t for t in self.pack.tasks() if t["domain_context"]["pilot_family"]==family)
            task["evaluation"]["source_review_material"]["private_canary"]="PRIVATE-GOLD-MUST-NOT-LEAK"
            seen=[]
            def probe(view):
                seen.append(view);return {"type":"final","content":"Execution probe, not an answer."}
            record=self.pack.run(task,probe)
            record["execution_kind"]="engineering_probe"
            public=json.dumps(seen)
            for token in ["PRIVATE-GOLD-MUST-NOT-LEAK",'"evaluation"','"source_review_material"','"benchmark_metadata"']:
                self.assertNotIn(token,public)
            self.assertEqual(record["termination"],"final")
            graded=grade_record(self.pack,task,record)
            self.assertEqual(graded["checks"]["SOURCE.final_text"]["status"],"pass")
            self.assertEqual(graded["status"],"pending_review")
            self.assertIsNone(graded["task_success"])
            for check in task["evaluation"]["checks"]:
                if check["method"]=="rubric":self.assertEqual(graded["checks"][check["id"]]["status"],"pending_review")

    def test_reference_is_rejected_before_any_trial_and_projection_drift_fails(self):
        config=deepcopy(self.config);config["agent"]={"type":"reference"}
        with self.assertRaisesRegex(ValueError,"no authored gold"):
            preflight(resolve_config(config),registry_for(resolve_config(config)))
        bad=self.pack.tasks();bad[0]["agent_input"]["user_request"]+=" injected"
        with patch.object(self.pack,"_tasks",bad),self.assertRaisesRegex(ValueError,"projection differs"):
            self.pack.validate()
        with self.assertRaisesRegex(ValueError,"No gold-response"):
            self.pack.reference(self.pack.tasks()[0])

    def test_tutor_history_and_source_rubrics_are_preserved(self):
        rows=[r for r in read_rows() if r["source"]=="tutorbench" and r["readiness"]=="runnable_english_qa"]
        tasks=tasks_from_rows(rows)
        for row,task in zip(rows,tasks):
            self.assertEqual(task["agent_input"]["history"][0]["content"],row["public_input"]["PROMPT"])
            self.assertEqual(task["agent_input"]["user_request"],row["public_input"]["FOLLOW_UP_PROMPT"])
            rules=[c["rule"] for c in task["evaluation"]["checks"] if c["id"].startswith("SOURCE.content_")]
            self.assertEqual(rules,[r["criteria"] for r in row["grading_material"]["rubrics"]])


if __name__=="__main__":unittest.main()
