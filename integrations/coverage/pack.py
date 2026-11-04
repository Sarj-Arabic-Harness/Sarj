"""Trusted source QA projection with native label/span checks and human rubrics."""
from collections import Counter
import json
import re
import string

from runtime.packs import EvaluationPack
from integrations.source_qa.pack import source_checks
from scripts.coverage_corpus import rows, verify_selection
from scripts.build_coverage_pack import project


def normalize_answer(text):
    text = text.lower()
    text = "".join(c for c in text if c not in string.punctuation)
    return " ".join(re.sub(r"\b(a|an|the)\b", " ", text).split())


def span_metrics(answer, references):
    answer = normalize_answer(answer)
    references = [normalize_answer(r) for r in references] or [""]
    def one(reference):
        exact = answer == reference
        a, b = answer.split(), reference.split()
        if not a or not b: return int(exact), float(exact)
        overlap = sum((Counter(a) & Counter(b)).values())
        return int(exact), (2 * overlap / (len(a) + len(b))) if overlap else 0.0
    scores = [one(r) for r in references]
    return {"exact_match": max(x[0] for x in scores), "token_f1": max(x[1] for x in scores)}


def native_metrics(task, response):
    data = task["evaluation"]["coverage_source"]; source = data["source"]; gold = data.get("grading_material", {})
    if source == "semeval":
        return {"label_correct": isinstance(response, dict) and response.get("label") == gold["label"]}
    if source == "squad":
        if not isinstance(response, dict) or not isinstance(response.get("answer"), str):
            return {"exact_match": 0, "token_f1": 0.0, "answerability_correct": False}
        score = span_metrics(response["answer"], [x["text"] for x in gold["answers"]])
        score["answerability_correct"] = response.get("answerable") is (not gold["unanswerable"])
        return score
    return None


def checks(task, record):
    source = task["evaluation"]["coverage_source"]
    if source.get("base_pack_adapter"): return source_checks(task, record)
    def result(ok, reason): return {"status": "pass" if ok else "fail", "reason": reason, "evidence": []}
    response = record.get("final_response")
    output = {"COV.response": result(record.get("termination") == "final" and response is not None, "A schema-valid final response was delivered"),
              "COV.no_mutation": result(record["initial_state"] == record["final_state"], "QA has no business-state writes")}
    metrics = native_metrics(task, response)
    if metrics is not None:
        ok = metrics.get("label_correct", bool(metrics.get("exact_match")) and metrics.get("answerability_correct", False))
        output["COV.native_outcome"] = result(ok, "Compare with original source annotation; this is a native label/span check, not prose judging")
    return output


def weighted_points(criteria, statuses):
    if len(criteria) != len(statuses) or not all(s in {"pass", "fail"} for s in statuses): return None
    return sum(c["weight"] for c, s in zip(criteria, statuses)
               if (c["weight"] > 0 and s == "pass") or (c["weight"] < 0 and s == "fail"))


class CoveragePack(EvaluationPack):
    def validate(self):
        verified = verify_selection(self.root)
        expected = []; policies = {}
        for row in rows(self.root / "runs/coverage-curated/selected.jsonl"):
            if row["readiness"] != "runnable_english_qa": continue
            task, ref, text = project(row); expected.append(task)
            if ref.startswith("runs/") or ref == "packs/coverage/policy.md": policies[ref] = text
        if self.tasks() != expected: raise ValueError("Curated task projection differs from selected source records")
        for ref, text in policies.items():
            if (self.root / ref).read_text(encoding="utf-8") != text: raise ValueError("Source role/context policy changed")
        return {**super().validate(), "selected_source_cases": verified["selected_records"], "source_language": "en",
                "arabic_translation": "not_performed", "human_validation": "pending"}

    def validate_agent(self, spec):
        if spec["type"] == "reference": raise ValueError("Curated open-ended tasks have no gold prose replay; select a model or engineering controller")

    def reference(self, task): raise ValueError("No fabricated gold-response replay for curated source tasks")

    def grade(self, task, record, reviews=None):
        result = super().grade(task, record, reviews)
        result["native_task_type"] = task["benchmark_metadata"]["native_task_type"]
        result["native_source_metrics"] = native_metrics(task, record.get("final_response"))
        source = task["evaluation"]["coverage_source"]
        if source["source"] == "l2bench":
            criteria = source["grading_material"]["criteria"]
            statuses = [result["checks"][f"COV.content_{i:03d}"]["status"] for i in range(len(criteria))]
            complete = all(s in {"pass", "fail"} for s in statuses)
            points = weighted_points(criteria, statuses)
            result["source_weighted_review"] = {"status": "reviewed" if complete else "pending_review", "raw_points": points,
                "positive_maximum": sum(c["weight"] for c in criteria if c["weight"] > 0),
                "notice": "Human rubric adaptation. Negative source weights apply when a penalty condition occurs; no automated Oxford leaderboard score is claimed."}
        return result


def register(registry, root):
    ref = "packs/coverage/manifest.json"
    registry.register(CoveragePack(root, json.loads((root / ref).read_text()), checker=checks, manifest_ref=ref))
