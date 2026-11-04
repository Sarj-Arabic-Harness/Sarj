#!/usr/bin/env python3
"""Expand supported sources first; curate coverage and outliers afterwards.

All task text and gold for this mixed public/gated collection stay in ignored
runs/. Public indexes contain identities/counts, never Oxford examples or keys.
Imported code and evaluation expressions are data, never executed here.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import json
import math
from pathlib import Path
import re
import statistics
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.source_bank import canonical, dump, jsonl, sha

PUBLIC = ROOT / "coverage"
LOCAL = ROOT / "runs/coverage-curated"
CACHE = ROOT / "runs/coverage-expansion-discovery"
L2 = ROOT / "runs/local_sources/l2bench"
VERSION = "sarj-coverage-v1"
FAMILIES = {
    "ES1": "Grounded and adaptive explanations", "ES2": "Work checking, feedback and hints",
    "ES3": "Programming tasks", "ES4": "Source-grounded humanities inquiry",
    "ES5": "Multi-turn tutoring", "ES6": "Language conversation practice",
    "ES7": "Learner motivation and emotional support",
    "ET1": "Assessment and feedback", "ET2": "Assessment design",
    "ET3": "Course, lesson and activity planning", "ET4": "Classroom communication",
    "ET5": "Progress analysis and reporting", "ET6": "Pedagogical judgment and teacher development",
    "HP1": "Appointment workflows", "HP3": "Service guidance and appointment preparation",
    "HC1": "Identity and recorded-value lookup", "HC2": "Time-windowed aggregation",
    "HC3": "Record supplied measurements", "HC4": "Demographic calculation",
    "HC5": "Prior authorization administration", "HC6": "Appeals and denial administration",
    "HC7": "DME order administration",
}
# Native competencies are preserved separately; these are Sarj functional maps.
L2_FAMILY = {1: "ET3", 2: "ET3", 3: "ET3", 4: "ET4", 5: "ES1", 6: "ES6",
             7: "ET1", 8: "ET1", 9: "ET5", 10: "ES7", 11: "ET2", 12: "ET6"}
HUMANITIES = {
    "Normans", "Southern_California", "Victoria_(Australia)", "Huguenot", "1973_oil_crisis",
    "European_Union_law", "Fresno,_California", "Black_Death", "Civil_disobedience",
    "Private_school", "Harvard_University", "Jacksonville,_Florida", "Economic_inequality",
    "University_of_Chicago", "Yuan_dynasty", "Rhine", "Scottish_Parliament", "Islamism",
    "Imperialism", "Warsaw", "French_and_Indian_War",
}


def rows(path):
    # JSON strings may legally contain U+2028/U+2029/NEL; str.splitlines()
    # would incorrectly treat those characters as JSONL record delimiters.
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").split("\n") if line.strip()]


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def safe_path(root, ref):
    path = (Path(root) / ref).resolve(strict=True)
    if Path(ref).is_absolute() or not path.is_relative_to(Path(root).resolve()) or not path.is_file():
        raise ValueError("Missing or escaping source artifact")
    return path


def make(source, native_id, family, task_type, group, original, public, grading, *,
         ready=True, mode="qa", features=(), artifacts=(), origin="released_source",
         revision="", terms="", role=None, local_only=False):
    identifier = source + "--" + re.sub(r"[^A-Za-z0-9_.-]", "-", str(native_id))
    return {
        "schema_version": VERSION, "case_id": identifier, "source": source,
        "source_id": str(native_id), "source_revision": revision,
        "family": family, "family_name": FAMILIES[family], "task_type": task_type,
        "requester_role": role or ("student" if family.startswith("ES") else "teacher" if family.startswith("ET")
                                   else "patient" if family.startswith("HP") else "clinic_staff"),
        "source_group_id": group, "evaluation_mode": mode,
        "readiness": "runnable_english_qa" if ready else "source_environment_or_modality_required",
        "source_language": "en", "target_language": "ar", "translation_status": "not_translated",
        "review_status": "unreviewed", "origin": origin, "terms": terms,
        "local_only": local_only, "source_artifacts": list(artifacts),
        "source_record_sha256": sha(canonical(original)), "original": original,
        "public_input": public, "grading_material": grading,
        "coverage_features": sorted(set(["source:" + source, "type:" + task_type, *features])),
        "notice": "Host-only author/evaluator record. Never send original, grading material or coverage features to the evaluated model.",
    }


def base_records():
    result = []
    for row in rows(ROOT / "source_bank/records.jsonl"):
        source = row["source"]; original = row["original"]
        native_type = (original["BATCH"] if source == "tutorbench" else
                       original["id"].split("_")[0] if source == "medagentbench" else
                       "stage" + row["source_artifact"][7] if source == "teacharena" else
                       str(original["type"]) if source == "cekura" else row["family"])
        features = []
        if source == "teacharena":
            features.append("native_family:" + original["id"].rsplit("-", 1)[0])
        if source == "tutorbench":
            features += ["subject:" + original["SUBJECT"], "bloom:" + str(original.get("bloom_taxonomy"))]
        if source == "mathdial":
            features += ["subject:Mathematics", "scenario:" + str(original["scenario"])]
        item = make(source, row["source_record_id"], row["family"], source + ":" + native_type,
                    row["source_group_id"], original, row["public_input"], row["grading_material"],
                    ready=row["readiness"] == "runnable_english_qa", mode=row["evaluation_mode"],
                    features=features, origin=row["origin"], revision=row["source_revision"],
                    artifacts=["source_bank/artifacts/" + row["source_artifact"]], terms=row["license_declaration"])
        item["base_source_record"] = row
        result.append(item)
    return result


def l2_records():
    manifest = read(L2 / "download_manifest.json")
    for artifact in manifest["files"]:
        if sha(safe_path(L2, artifact["path"]).read_bytes()) != artifact["sha256"]:
            raise ValueError("Oxford source/resource hash mismatch")
    result = []
    with (L2 / "l2-bench_tasks.csv").open(encoding="utf-8", newline="") as handle:
        source_rows = list(csv.DictReader(handle))
    for original in source_rows:
        number = int(original["competency"].split(".", 1)[0]); resources = []
        for key, value in original.items():
            if key.startswith("task_resource_file_link_") and value.strip():
                name = Path(value.strip()).name
                path = safe_path(L2, "resources_for_tasks/" + name)
                resources.append({"name": name, "text": path.read_text(encoding="utf-8"), "sha256": sha(path.read_bytes())})
        criteria = []
        for layer in ("task_criteria", "consensus_criteria", "universal_criteria"):
            for text in original[layer].split("|"):
                if not text.strip(): continue
                match = re.fullmatch(r"\s*(.*?)\s*==\s*(-?\d+)\s*", text, re.S)
                if not match or not match[1].strip() or int(match[2]) == 0:
                    raise ValueError("Unrecognized Oxford weighted criterion encoding")
                criteria.append({"layer": layer, "criterion": match[1].strip(), "weight": int(match[2])})
        variables = original["task_variables"]
        features = ["competency:" + str(number)]
        features += ["subcompetency:" + original[k] for k in original if k.startswith("subcompetency_") and original[k]]
        for level in re.findall(r"\b[A-C][12]\b", variables): features.append("cefr:" + level)
        result.append(make("l2bench", original["task_key"], L2_FAMILY[number], "l2bench:" + f"{number:02d}",
                           "l2bench:context:" + sha(canonical([original["task"], resources]))[:24], original,
                           {"user_request": original["task"], "source_system_context": original["task_system_prompt"], "resources": resources},
                           {"criteria": criteria, "reference_answer": original["reference_answer"], "native_competency": original["competency"],
                            "grading_adaptation": "Weighted positive requirements and negative penalty conditions retained; independent human adapter."},
                           features=features, artifacts=[str((L2 / "l2-bench_tasks.csv").relative_to(ROOT))] +
                           [str((L2 / "resources_for_tasks" / r["name"]).relative_to(ROOT)) for r in resources],
                           origin="expert_authored_language_education_tasks", revision=manifest["revision"],
                           terms="CC-BY-SA-4.0; source access conditions prohibit training and request no public example publication.", local_only=True))
    for row in result:
        row["role_mapping"] = {"source_requester_role": None, "status": "unreviewed_functional_mapping",
                               "basis": "Sarj maps native learning competencies to functional families. The source context can address a teacher or learner; this is not a source-authored requester-role annotation."}
    return result


def tutor_records():
    result = []
    revision = read(CACHE / "tutorbench_full_projection.json")["revision"]
    for original in rows(CACHE / "tutorbench_full_text.jsonl"):
        family = "ES1" if original["BATCH"].startswith("USE_CASE_1") else "ES2"
        multimodal = "MULTIMODAL" in original["BATCH"]
        result.append(make("tutorbench_full", original["TASK_ID"], family, "tutorbench:" + original["BATCH"],
                           "tutorbench:problem:" + sha(original["PROMPT"].strip().encode())[:24], original,
                           {k: original.get(k) for k in ["PROMPT", "UC1_INITIAL_EXPLANATION", "FOLLOW_UP_PROMPT", "IMAGE_URL"]},
                           {"rubrics": json.loads(original["RUBRICS"])}, ready=not multimodal,
                           features=["subject:" + original["SUBJECT"], "bloom:" + str(original.get("bloom_taxonomy"))],
                           artifacts=[str((CACHE / "tutorbench_full_text.jsonl").relative_to(ROOT))],
                           origin="expert_authored_tutoring_tasks", revision=revision,
                           terms="Official full release card does not declare a license. The sample's CC-BY-NC terms are not assumed to cover the full release. Local research only; redistribution review pending.", local_only=True))
    # Independent expert questions; chapter text and key points remain local.
    try: import pyarrow.parquet as pq
    except ImportError: raise ValueError("Source rebuilding requires uv sync --locked --extra source-import") from None
    for index, original in enumerate(pq.read_table(CACHE / "tutoreval.parquet").to_pylist()):
        result.append(make("tutoreval", index, "ES1", "tutoreval:open_book", "tutoreval:chapter:" + original["path_to_chapter"], original,
                           {"user_request": original["question"], "chapter": original["chapter"]},
                           {"key_points": original["key_points"]},
                           features=["subject:" + original["domain"], "difficulty:" + original["difficulty"],
                                     "misleading:" + str(original["misleading_question"]), "closed_book:" + str(original["closed_book"])],
                           artifacts=[str((CACHE / "tutoreval.parquet").relative_to(ROOT))], origin="expert_authored_science_questions",
                           revision="aafd8c96c506f11755c005842c893677b76f20ca",
                           terms="Dataset card/repository has no blanket dataset license declaration; textbook component rights vary. Local research only; redistribution review pending.", local_only=True))
    return result


def public_records():
    result = []; artifacts = PUBLIC / "artifacts"
    with zipfile.ZipFile(artifacts / "semeval.zip") as archive:
        for name in sorted(archive.namelist()):
            if not name.endswith(".xml") or "/test/3way/" not in name: continue
            corpus = "beetle" if "/beetle/" in name else "scientsbank"
            question = ET.fromstring(archive.read(name)); text = question.findtext("questionText", "").strip()
            references = [{"text": "".join(x.itertext()).strip(), **x.attrib} for x in question.findall("./referenceAnswers/referenceAnswer")]
            missing_context = corpus == "beetle" or bool(re.search(r"\b(figure|diagram|shown|picture|above|below)\b", text, re.I))
            for answer in question.findall("./studentAnswers/studentAnswer"):
                original = {"archive_path": name, "question_attributes": question.attrib, "question": text,
                            "reference_answers": references, "student_answer": "".join(answer.itertext()).strip(), "answer_attributes": answer.attrib}
                label = answer.get("accuracy")
                if label not in {"correct", "contradictory", "incorrect"}: raise ValueError("Unknown native SemEval label")
                uid = sha(canonical([name, answer.attrib]))[:24]
                item = make("semeval", uid, "ET1", "semeval:" + corpus + ":3way",
                                   "semeval:question:" + corpus + ":" + question.get("id"), original,
                                   {"question": text, "student_answer": original["student_answer"], "reference_answers": references},
                                   {"label": label, "native_labels": ["correct", "contradictory", "incorrect"]}, ready=not missing_context,
                                   features=["corpus:" + corpus, "label:" + label, "question_type:" + question.get("qtype", "unspecified"),
                                             "split:" + question.get("testSet", "unspecified")],
                                   artifacts=["coverage/artifacts/semeval.zip"], origin="human_annotated_student_responses",
                                   revision="semeval-version-11", terms="CC-BY-SA-3.0 per retained archive declaration")
                if missing_context:
                    item["readiness"] = "source_context_review_required"
                    item["quality_issue"] = "Circuit/experimental or visual context needs review before standalone Sarj assessment; original annotation retained without inventing context."
                result.append(item)
    data = read(artifacts / "squad-dev-v2.json")
    for article in data["data"]:
        if article["title"] not in HUMANITIES: continue
        for paragraph in article["paragraphs"]:
            for q in paragraph["qas"]:
                original = {"title": article["title"], "context": paragraph["context"], **q}
                result.append(make("squad", q["id"], "ES4", "squad:humanities", "squad:paragraph:" + sha(paragraph["context"].encode())[:24], original,
                                   {"passage": paragraph["context"], "user_request": q["question"], "title": article["title"]},
                                   {"answers": q["answers"], "unanswerable": q["is_impossible"]},
                                   features=["topic:" + article["title"], "answerable:" + str(not q["is_impossible"])],
                                   artifacts=["coverage/artifacts/squad-dev-v2.json"], origin="human_authored_reading_questions",
                                   revision="SQuAD-2.0-dev", terms="CC-BY-SA-4.0"))
    for line in gzip.decompress((artifacts / "humaneval_HumanEval.jsonl.gz").read_bytes()).splitlines():
        original = json.loads(line)
        result.append(make("humaneval", original["task_id"].split("/")[-1], "ES3", "humaneval:python_function", "humaneval:" + original["task_id"], original,
                           {"code_prompt": original["prompt"]}, {"canonical_solution": original["canonical_solution"], "tests": original["test"], "entry_point": original["entry_point"]},
                           ready=False, features=["has_examples:" + str(">>>" in original["prompt"])],
                           artifacts=["coverage/artifacts/humaneval_HumanEval.jsonl.gz"], origin="hand_written_programming_tasks",
                           revision="b9453e8f1865df0a0057a1383767caa400acfbcf", terms="MIT"))
    for path in sorted((artifacts / "healthadmin/benchmark/v3/tasks").rglob("*.json")):
        original = read(path); parent = path.parent.name
        family = {"prior_auth": "HC5", "appeals_denials": "HC6", "dme": "HC7"}[parent]
        result.append(make("healthadmin", original["id"], family, "healthadmin:" + parent,
                           "healthadmin:case:" + original["id"], original, {"user_request": original["goal"]},
                           {"native_evals": original["evals"], "points": original.get("points"), "config": original.get("config")},
                           ready=False, mode="agent_workflow", features=["difficulty:" + str(original.get("difficulty", "not_declared")), "category:" + str(original.get("category", "not_declared"))],
                           artifacts=[path.relative_to(ROOT).as_posix()], origin="expert_designed_tasks_with_upstream_synthetic_portals",
                           revision="b88844c8c3e42af717742d795b2c100e646b9b2b", terms="Apache-2.0"))
    for original in rows(artifacts / "england_patient_guidance.jsonl"):
        uid = sha(canonical([original["source_url"], original["heading"]]))[:24]
        item = make("england_guidance", uid, "HP3", "england_guidance:service_qa",
                           "england_guidance:section:" + uid, original,
                           {"heading": original["heading"], "passage": original["text"], "page_title": original["page_title"],
                            "source_url": original["source_url"], "as_of": original["retrieved_date"], "jurisdiction": "England"},
                           {"source_section": original["text"], "rubric_origin": "New Sarj source-grounded guidance adaptation; not a released NHS benchmark item"},
                           features=["service_page:" + original["source_url"]], artifacts=["coverage/artifacts/england_patient_guidance.jsonl"],
                           origin="authoritative_service_guidance_with_sarj_qa_wrapper", revision=original["retrieved_date"], terms=original["attribution"])
        if original["heading"] == "More information":
            item["readiness"] = "source_context_review_required"
            item["quality_issue"] = "Navigation section, not a sufficiently specific patient-service task."
        result.append(item)
    return result


def duplicate_key(row):
    # Match official/sample task IDs without conflating separate questions.
    if row["source"] in {"tutorbench", "tutorbench_full"}: return ("tutorbench", row["source_id"])
    if row["evaluation_mode"] != "qa":
        # Two callers may have the same opening but different permissions,
        # hidden facts, tools or starting state. Preserve those source cases.
        return (row["source"], row["source_id"])
    return (row["family"], row["task_type"], sha(canonical([row["public_input"], row["grading_material"]])))


def select(pool):
    if not pool: raise ValueError("Coverage selection requires at least one source case")
    outcomes = defaultdict(set); native_keys = {}
    for row in pool:
        if row["source"] == "semeval": outcome = row["grading_material"]["label"]
        elif row["source"] == "squad": outcome = row["grading_material"]["unanswerable"]
        else: continue
        key = (row["source"], sha(canonical(row["public_input"])))
        outcomes[key].add(outcome); native_keys[row["case_id"]] = key
    conflicts = {key for key, values in outcomes.items() if len(values) > 1}
    preferred = sorted(pool, key=lambda r: (r["source"] != "tutorbench_full", r["case_id"]))
    distinct = {}; duplicates = []
    for row in preferred:
        if native_keys.get(row["case_id"]) in conflicts:
            duplicates.append({"case_id": row["case_id"], "reason": "Conflicting native labels for identical public input; original annotations retained for adjudication"})
            continue
        if row["readiness"] == "source_context_review_required":
            duplicates.append({"case_id": row["case_id"], "reason": row["quality_issue"]})
            continue
        key = duplicate_key(row)
        if key in distinct:
            duplicates.append({"case_id": row["case_id"], "kept_equivalent": distinct[key]["case_id"], "reason": "duplicate source identity/public task"})
        else: distinct[key] = row
    families = defaultdict(list)
    for row in distinct.values(): families[row["family"]].append(row)
    # Assess outliers only after adding the new sources. This is an explicit
    # development heuristic, not a power calculation or equal-count mandate.
    groups = {f: len({r["source_group_id"] for r in rr}) for f, rr in families.items()}
    supported = [n for n in groups.values() if n >= 10] or list(groups.values())
    ceiling = max(30, 2 * math.ceil(statistics.median(supported)))
    selected = []; reserve = list(duplicates); detail = {}
    for family, candidates in sorted(families.items()):
        counts = Counter(); group_counts = Counter(); remaining = {r["case_id"]: r for r in candidates}; chosen = []
        while remaining and len(chosen) < ceiling:
            def group_limit(row):
                if row["source"] == "semeval": return 3
                if row["source"] in {"squad", "tutoreval", "tutorbench", "tutorbench_full"}: return 2
                return len(candidates)
            allowed = [r for r in remaining.values() if group_counts[(r["task_type"], r["source_group_id"]) ] < group_limit(r)]
            if not allowed: break
            def score(row):
                return (sum(1 / (1 + counts[f]) for f in row["coverage_features"]), sha(row["case_id"].encode()))
            row = max(allowed, key=score); chosen.append(row); remaining.pop(row["case_id"])
            counts.update(row["coverage_features"]); group_counts[(row["task_type"], row["source_group_id"])] += 1
        selected.extend(chosen)
        reserve += [{"case_id": r["case_id"], "reason": "coverage-preserving outlier ceiling or repeated source problem"} for r in remaining.values()]
        detail[family] = {"available_distinct": len(candidates), "source_groups": groups[family], "selected": len(chosen),
                          "runnable_english_qa": sum(r["readiness"] == "runnable_english_qa" for r in chosen),
                          "task_types": dict(Counter(r["task_type"] for r in chosen))}
    return sorted(selected, key=lambda r: r["case_id"]), reserve, {"ceiling": ceiling, "family_details": detail,
        "policy": "Expand sources, deduplicate, retain rare task coverage, then limit oversized families at twice the median supported-family source-group count. Greedy coverage preserves native type, subject, difficulty, source, label and context diversity; source labels never reach the evaluated model. Nothing is padded or deleted from source archives."}


def artifact_locks():
    locks = []
    for item in read(PUBLIC / "artifacts.json")["artifacts"]:
        path = safe_path(ROOT, item["path"])
        if sha(path.read_bytes()) != item["sha256"]: raise ValueError("Public artifact changed")
        locks.append({"path": item["path"], "sha256": item["sha256"]})
    for path in [CACHE / "tutoreval.parquet", CACHE / "tutoreval_README.md", CACHE / "tutorbench_full_text.jsonl", CACHE / "tutorbench_full_projection.json", L2 / "download_manifest.json"]:
        locks.append({"path": path.relative_to(ROOT).as_posix(), "sha256": sha(path.read_bytes())})
    for item in read(L2 / "download_manifest.json")["files"]:
        locks.append({"path": (L2 / item["path"]).relative_to(ROOT).as_posix(), "sha256": item["sha256"]})
    return locks


def build():
    from scripts.source_bank import verify
    verify()
    pool = base_records() + l2_records() + tutor_records() + public_records()
    ids = [r["case_id"] for r in pool]
    if len(ids) != len(set(ids)): raise ValueError("Duplicate imported case ID")
    chosen, reserve, policy = select(pool)
    LOCAL.mkdir(parents=True, exist_ok=True)
    raw = jsonl(pool); (LOCAL / "pool.jsonl").write_bytes(raw)
    selected_raw = jsonl(chosen); (LOCAL / "selected.jsonl").write_bytes(selected_raw)
    manifest = {"schema_version": VERSION, "status": "unreviewed_local_development_selection", "source_language": "en",
                "translation_status": "not_translated", "human_validation": "pending", "pool_records": len(pool),
                "pool_by_family": dict(Counter(r["family"] for r in pool)), "pool_by_source": dict(Counter(r["source"] for r in pool)),
                "selected_records": len(chosen), "selected_by_family": dict(Counter(r["family"] for r in chosen)),
                "selected_by_task_type": dict(Counter(r["task_type"] for r in chosen)),
                "runnable_english_qa": sum(r["readiness"] == "runnable_english_qa" for r in chosen),
                "staged": sum(r["readiness"] != "runnable_english_qa" for r in chosen),
                "pool_ref": "runs/coverage-curated/pool.jsonl", "pool_sha256": sha(raw),
                "selection_ref": "runs/coverage-curated/selected.jsonl", "selection_sha256": sha(selected_raw),
                "case_digests": {r["case_id"]: sha(canonical(r)) for r in chosen},
                "selected_ids": [r["case_id"] for r in chosen], "reserve": reserve, "curation": policy,
                "artifacts": artifact_locks(), "public_output_rule": "This public metadata must not contain task examples, answers, source rubrics or tokens. Oxford and undeclared-license text projections stay local."}
    dump(PUBLIC / "manifest.json", manifest)
    with (PUBLIC / "index.csv").open("w", encoding="utf-8", newline="") as handle:
        fields = ["case_id", "family", "family_name", "requester_role", "task_type", "source", "source_id", "readiness", "source_language", "translation_status", "local_only"]
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore"); writer.writeheader(); writer.writerows(chosen)
    manifest["index_sha256"] = sha((PUBLIC / "index.csv").read_bytes())
    dump(PUBLIC / "manifest.json", manifest)
    return verify_selection()


def verify_selection(root=ROOT):
    root = Path(root).resolve(); public = root / "coverage"
    manifest = read(public / "manifest.json")
    if manifest["schema_version"] != VERSION: raise ValueError("Unsupported coverage selection")
    for item in manifest["artifacts"]:
        if sha(safe_path(root, item["path"]).read_bytes()) != item["sha256"]: raise ValueError("Coverage source/resource hash mismatch")
    pool_path = safe_path(root, manifest["pool_ref"]); selected_path = safe_path(root, manifest["selection_ref"])
    if sha(pool_path.read_bytes()) != manifest["pool_sha256"] or sha(selected_path.read_bytes()) != manifest["selection_sha256"]:
        raise ValueError("Local coverage corpus changed; rebuild explicitly")
    pool = rows(pool_path); chosen = rows(selected_path)
    from jsonschema import Draft202012Validator
    from jsonschema.exceptions import ValidationError
    validator = Draft202012Validator(read(public / "record.schema.json"))
    for record in pool:
        try: validator.validate(record)
        except ValidationError: raise ValueError("Coverage record violates its author/evaluator schema") from None
    if len(pool) != manifest["pool_records"] or len({r["case_id"] for r in pool}) != len(pool): raise ValueError("Pool identity/count drift")
    if sha((public / "index.csv").read_bytes()) != manifest["index_sha256"]: raise ValueError("Coverage index changed")
    for records, field, key in [(pool, "family", "pool_by_family"), (pool, "source", "pool_by_source"),
                                (chosen, "family", "selected_by_family"), (chosen, "task_type", "selected_by_task_type")]:
        if dict(Counter(r[field] for r in records)) != manifest[key]: raise ValueError("Coverage count metadata disagrees with records")
    ready = sum(r["readiness"] == "runnable_english_qa" for r in chosen)
    if ready != manifest["runnable_english_qa"] or len(chosen) - ready != manifest["staged"] or len(chosen) != manifest["selected_records"]:
        raise ValueError("Coverage readiness totals disagree")
    if [r["case_id"] for r in chosen] != manifest["selected_ids"]: raise ValueError("Coverage selection ID list changed")
    for row in pool:
        if row["source_record_sha256"] != sha(canonical(row["original"])): raise ValueError("Original source record changed")
        if row["review_status"] != "unreviewed" or row["translation_status"] != "not_translated": raise ValueError("Import cannot certify human validity or translation")
    rebuilt, reserve, policy = select(pool)
    if jsonl(rebuilt) != selected_path.read_bytes() or reserve != manifest["reserve"] or policy != manifest["curation"]:
        raise ValueError("Coverage selection does not reproduce its frozen policy")
    if {r["case_id"]: sha(canonical(r)) for r in chosen} != manifest["case_digests"]: raise ValueError("Selected case identity changed")
    return {k: manifest[k] for k in ["pool_records", "pool_by_source", "selected_records", "selected_by_family", "runnable_english_qa", "staged"]} | {
        "valid": True, "network_used": False, "human_validation": "pending", "family_outlier_ceiling": policy["ceiling"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__); parser.add_argument("command", choices=["build", "verify", "inspect"]); parser.add_argument("case_id", nargs="?")
    args = parser.parse_args()
    if args.command == "build": result = build()
    elif args.command == "verify": result = verify_selection()
    else:
        result = next((r for r in rows(LOCAL / "pool.jsonl") if r["case_id"] == args.case_id), None)
        if result is None: raise ValueError("Unknown case ID")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try: main()
    except (ValueError, OSError, KeyError) as exc: raise SystemExit("Coverage error: " + str(exc)) from exc
