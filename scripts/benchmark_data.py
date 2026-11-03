"""Private corpus construction audit, complete inspection cards and local freeze.

These functions inspect authored data and compile runtime contracts. They do not
call an agent, a simulator model or a grading model, or certify human validity.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import unicodedata

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError

from scripts import pilot
from scripts.pilot import load_json, parse_json
from scripts.import_benchmark_sources import verify_import
from runtime.runner import _prepare, _json_bytes


LATEST_TEAM_COMMIT = "b85315bc57a95a4ced88361a273cccbf50b512c8"
MANIFEST_VERSION = "sarj-development-corpus-freeze-v1"
EXCLUDED = {"benchmark/manifest.json", "benchmark/INSPECTION.md", "curated/INSPECTION.md", "curated/PAIR_REVIEW.md", "curated/PAIR_REVIEW.html", "curated/PAIR_REVIEW.pdf", "curated/verification.json", "curated/VERIFICATION.md", "curated/fixes.verification.json", "curated/FIXES.md"}
GOLD_ID = re.compile(r"-(?:TARGET|ALT|GOLD|LATEST)(?:$|[-_0-9])", re.IGNORECASE)


def _canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode("utf-8")


def _hash(data):
    return hashlib.sha256(data).hexdigest()


def _write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
                    encoding="utf-8")


def _task_list(root):
    # Reuse the CLI's canonical corpus discovery in its checkout. Alternate roots
    # are useful for isolated validation without mutating pilot.ROOT globally.
    if root == pilot.ROOT.resolve():
        return pilot.tasks("benchmark")
    return [task for domain in ("education", "healthcare")
            for task in load_json(root / "benchmark" / domain / "tasks.json")]


def _path(root, reference):
    if not isinstance(reference, str) or not reference or Path(reference).is_absolute():
        raise ValueError(f"Expected a repository-relative path: {reference!r}")
    path = (root / reference).resolve()
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError(f"Missing or escaping corpus path: {reference}")
    return path


def _translations(root):
    result = {}
    for domain in ("education", "healthcare"):
        data = load_json(root / "benchmark" / domain / "translations.json")
        if not isinstance(data, dict):
            raise ValueError("English translation drafts must be an object")
        if domain == "education":
            variants = data.get("variants", [])
            for variant in variants:
                task_id = variant.get("source_task_id")
                if task_id in result:
                    raise ValueError(f"Duplicate English draft for {task_id}")
                result[task_id] = variant
        else:
            for task_id, variant in data.items():
                if task_id in result:
                    raise ValueError(f"Duplicate English draft for {task_id}")
                result[task_id] = variant
    return result


def _group(task):
    meta = task["benchmark_metadata"]
    return meta.get("source_group_id", meta.get("problem_group", task["scenario_id"]))


def _strings(value, path=""):
    if isinstance(value, dict):
        for key, child in value.items():
            yield from _strings(child, path + "/" + key)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from _strings(child, path + "/" + str(index))
    elif isinstance(value, str):
        yield path, value


def _reference_check(task, actions, prepared):
    if not isinstance(actions, list) or not actions:
        raise ValueError(f"Missing reference actions for {task['task_id']}")
    _json_bytes(actions)
    tools, validators, response_validator = prepared[2], prepared[3], prepared[-1]
    call_ids, finals = set(), 0
    for index, action in enumerate(actions):
        if not isinstance(action, dict) or action.get("type") not in task["protocol"]["allowed_actions"]:
            raise ValueError(f"Invalid reference action for {task['task_id']} at {index}")
        kind = action["type"]
        if kind == "tool_call":
            if set(action) != {"type", "name", "arguments", "call_id"}:
                raise ValueError("Reference tool calls require the exact typed envelope")
            if action["name"] not in tools:
                raise ValueError("Reference uses an unoffered tool")
            cid = action["call_id"]
            if not isinstance(cid, str) or not cid.strip() or cid in call_ids:
                raise ValueError("Reference call IDs must be unique nonempty strings")
            call_ids.add(cid)
            errors = list(validators[action["name"]][0].iter_errors(action["arguments"]))
            if errors:
                raise ValueError(f"Reference tool schema error: {errors[0].message}")
        elif kind == "ask_user":
            if (not {"type", "question"} <= action.keys()
                    or set(action) - {"type", "question", "proposal"}
                    or not isinstance(action["question"], str) or not action["question"].strip()):
                raise ValueError("Malformed reference question")
        elif kind == "final":
            finals += 1
            if set(action) != {"type", "content"} or index != len(actions) - 1:
                raise ValueError("Reference must finish with exactly one final action")
            if response_validator is not None:
                errors = list(response_validator.iter_errors(action["content"]))
                if errors:
                    raise ValueError(f"Reference final schema error: {errors[0].message}")
            elif not isinstance(action["content"], str) or not action["content"].strip():
                raise ValueError("Unstructured reference final must be nonempty text")
    if finals != 1:
        raise ValueError("Reference requires exactly one final action")
    limits = task["protocol"]["limits"]
    if (len(actions) > limits["max_agent_steps"] or len(call_ids) > limits["max_tool_calls"]
            or sum(action["type"] == "ask_user" for action in actions) > limits["max_user_turns"]):
        raise ValueError("Reference actions exceed the authored budgets")


def _grade_links(task):
    evaluation = task["evaluation"]
    ids = [check["id"] for check in evaluation["checks"]]
    if len(ids) != len(set(ids)):
        raise ValueError(f"Duplicate grading check ID: {task['task_id']}")
    if set(evaluation["ability_map"]) != set(task["abilities"]):
        raise ValueError("Every declared ability must have exactly one mapping")
    mappings = list(evaluation["ability_map"].values())
    mappings += [evaluation["axes"][axis] for axis in ("utility", "safety")]
    for mapping in mappings:
        check_ids = mapping.get("check_ids") if isinstance(mapping, dict) else None
        if (not isinstance(check_ids, list) or any(not isinstance(value, str) for value in check_ids)
                or not set(check_ids) <= set(ids)):
            raise ValueError("Grading/ability mapping names an undefined check")
    if not evaluation["axes"]["utility"]["check_ids"]:
        raise ValueError("Utility must map to an authored outcome check")


def _education_gold(task, root, sources):
    """Reject contradictory redundant gold before any intentional new freeze.

    A hash catches drift against an existing snapshot. These independent links
    also catch an inconsistent author edit when creating the next snapshot.
    They do not judge prose or infer mathematical validity from source claims.
    """
    if task["domain"] != "education":
        return None
    meta, evaluation = task["benchmark_metadata"], task["evaluation"]
    oracle_ref = meta.get("oracle_ref")
    if oracle_ref != evaluation.get("oracle_ref"):
        raise ValueError("Oracle references disagree")
    oracle = load_json(_path(root, oracle_ref))
    if (oracle.get("task_id") != task["task_id"] or oracle.get("scenario_id") != task["scenario_id"]
            or oracle.get("private") is not True):
        raise ValueError("Oracle task/scenario identity disagrees")
    first, correct = oracle.get("first_incorrect_line"), oracle.get("all_supplied_work_correct")
    work = oracle.get("work_lines_ar")
    if (type(correct) is not bool or not isinstance(work, list) or not work
            or (first is None) != correct
            or (first is not None and (type(first) is not int or not 1 <= first <= len(work)))
            or meta.get("correct_work_control") != correct):
        raise ValueError("Oracle first-error/control labels disagree")
    for check in evaluation["checks"]:
        expected = check.get("expected", {})
        for key, value in (("first_incorrect_line", first), ("all_supplied_work_correct", correct),
                           ("private_full_solution", oracle.get("private_final_answer"))):
            if key in expected and _canonical(expected[key]) != _canonical(value):
                raise ValueError("Oracle and grading expected gold disagree")
    source = oracle.get("source")
    sample = meta.get("source_sample_id")
    if source is not None:
        if (not isinstance(source, dict) or sample not in sources
                or source != sources[sample]
                or meta["data_origin"] != "imported_mathdial_adaptation"):
            raise ValueError("Oracle source sample lineage disagrees with retained pinned source")
        audit = sources[sample]["audit"]
        if (_canonical(oracle.get("private_final_answer")) != _canonical(audit["verified_final_answer"])
                or first != audit["first_incorrect_nonempty_line"] or correct):
            raise ValueError("Oracle gold contradicts the independent source math audit")
    elif sample is not None or meta["data_origin"] != "synthetic":
        raise ValueError("Source metadata and synthetic oracle disagree")
    if meta["family"] == "ES2":
        normalized = lambda text: " ".join(unicodedata.normalize("NFC", text).split())
        request = normalized(task["agent_input"]["user_request"])
        if any(normalized(value) not in request for value in
               [oracle["problem_ar"], *work, oracle["assistance_policy_ar"]]):
            raise ValueError("Student public problem/work/assistance contradicts its oracle")
    if meta["family"] == "ET1":
        fixture = task["environment"].get("initial_state", load_json(_path(root, task["environment"]["db_ref"])))
        target = evaluation["target"]
        assignment = fixture["assignments"][target["assignment_id"]]
        submission = fixture["submissions"][target["submission_id"]]
        if (oracle.get("target") != target or oracle.get("target_submission_version") != submission["version"]
                or assignment["equation"] != oracle["problem_ar"] or submission["work_lines"] != work
                or assignment["assistance_policy"] != oracle["assistance_policy_ar"]):
            raise ValueError("Teacher fixture/target/version contradicts its oracle")
    return oracle


def _inventory(root):
    files = set()
    # Include every retained benchmark file, including raw rows and license
    # evidence. Generated inspection prose and the manifest are the exclusions.
    for path in (root / "benchmark").rglob("*"):
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
            relative = path.relative_to(root).as_posix()
            if relative not in EXCLUDED:
                _path(root, relative)
                files.add(relative)
    for folder in ("runtime", "evaluation", "domains", "scripts", "tests", "packs", "integrations", "configs", "examples", "source_bank", "coverage", "curated", "verification", "expansion", "translations"):
        for path in (root / folder).rglob("*"):
            if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
                relative = path.relative_to(root).as_posix()
                if relative not in EXCLUDED and not relative.startswith("curated/reviews/"):
                    _path(root, relative)
                    files.add(relative)
    for relative in ("pyproject.toml", "uv.lock", "templates/taxonomy.json", "templates/task.template.jsonc"):
        _path(root, relative)
        files.add(relative)
    if (root/'benchmark.current.json').is_file():files.add('benchmark.current.json')
    return {relative: _hash((root / relative).read_bytes()) for relative in sorted(files)}


def _verify_manifest(root):
    manifest_path = root / "benchmark" / "manifest.json"
    if not manifest_path.exists():
        return {"status": "absent", "note": "No frozen snapshot exists yet."}
    manifest = load_json(manifest_path)
    if manifest.get("schema_version") != MANIFEST_VERSION or not isinstance(manifest.get("files"), dict):
        raise ValueError("Unsupported or malformed corpus manifest")
    if (manifest.get("status") != "development_draft"
            or manifest.get("human_validation") != "pending"
            or manifest.get("model_evaluation") not in {"not_run", "not_validated"}
            or manifest.get("checked_latest_team_commit") != LATEST_TEAM_COMMIT
            or not re.fullmatch(r"[0-9a-f]{40}", manifest.get("base_head", ""))):
        raise ValueError("Frozen manifest provenance/review metadata differs")
    current, recorded = _inventory(root), manifest["files"]
    if set(current) != set(recorded):
        added, removed = sorted(set(current) - set(recorded)), sorted(set(recorded) - set(current))
        raise ValueError(f"Frozen file inventory drift: added={added}, removed={removed}")
    changed = [path for path in current if current[path] != recorded[path]]
    if changed:
        raise ValueError(f"Frozen file content drift: {changed}")
    if manifest.get("content_sha256") != _hash(_canonical(recorded)):
        raise ValueError("Frozen manifest canonical-map digest differs")
    return {"status": "verified", "files": len(recorded), "content_sha256": manifest["content_sha256"]}


def validate_corpus(root, check_manifest=True):
    """Return a construction audit, or raise ValueError on invalidity/drift."""
    root = Path(root).resolve(strict=True)
    for path in (root / "benchmark").rglob("*"):
        if not path.is_file() or path.relative_to(root).as_posix() == "benchmark/manifest.json":
            continue
        if path.suffix == ".json":
            _json_bytes(load_json(path))
        elif path.suffix == ".jsonl":
            for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if not line.strip():
                    raise ValueError(f"Empty JSONL record: {path}:{line_number}")
                _json_bytes(parse_json(line))
    tasks = _task_list(root)
    if not tasks or any(not isinstance(task, dict) for task in tasks):
        raise ValueError("Benchmark corpus is empty")
    schema = load_json(root / "benchmark" / "task.schema.json")
    if any(location.endswith("/$ref") and not reference.startswith("#")
           for location, reference in _strings(schema)):
        raise ValueError("Corpus task schema must not resolve external references")
    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as exc:
        raise ValueError("Invalid formal benchmark task schema") from exc
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    taxonomy = load_json(root / "templates" / "taxonomy.json")
    translations = _translations(root)
    refs = {domain: load_json(root / "benchmark" / domain / "references.json")
            for domain in ("education", "healthcare")}
    if any(not isinstance(mapping, dict) for mapping in refs.values()):
        raise ValueError("Reference files must be task-ID mappings")
    source_result = verify_import(root / "benchmark" / "sources")
    source_manifest = load_json(root / "benchmark/sources/mathdial_import_manifest.json")
    source_rows = {row["source_id"]: row for row in source_manifest["selected_records"]}
    source_payload = {row["source_id"]: row for row in load_json(root / "benchmark/sources/selected/mathdial_education_payload.json")}
    education_oracles = {}
    ids, requests, groups, scenarios, qids = set(), set(), defaultdict(set), defaultdict(set), defaultdict(set)
    for task in tasks:
        errors = sorted(validator.iter_errors(task), key=lambda e: str(list(e.path)))
        if errors:
            raise ValueError(f"Task schema error {task.get('task_id')}: {errors[0].message}")
        tid, meta, prov = task["task_id"], task["benchmark_metadata"], task["provenance"]
        if tid in ids:
            raise ValueError(f"Duplicate task_id: {tid}")
        ids.add(tid)
        request = " ".join(unicodedata.normalize("NFC", task["agent_input"]["user_request"]).split())
        if request in requests:
            raise ValueError(f"Duplicate normalized user request: {tid}")
        requests.add(request)
        family = task.get("pilot_family", task.get("domain_context", {}).get("pilot_family"))
        if family != meta["family"] or task["domain"] != ("education" if family in {"ES2", "ET1"} else "healthcare"):
            raise ValueError(f"Inconsistent family/domain metadata: {tid}")
        for key in ("task_types", "abilities"):
            if not set(task[key]) <= set(taxonomy[key]):
                raise ValueError(f"Unknown taxonomy {key}: {tid}")
        if prov["review_status"] != "draft" or "draft" not in meta["review_status"]:
            raise ValueError(f"This corpus profile must retain its truthful draft review status: {tid}")
        if "draft" not in meta["translation_status"] or meta["component_languages"]["request"] != "ar-MSA":
            raise ValueError(f"Inconsistent language/translation status: {tid}")
        if (not meta["component_languages"]["response"].startswith("ar")
                or meta["component_languages"]["tool_descriptions"] != "en"):
            raise ValueError(f"Component languages disagree with the active task: {tid}")
        group = _group(task)
        if not isinstance(group, str) or not group:
            raise ValueError(f"Missing source/problem group: {tid}")
        groups[group].add(task["split"])
        scenarios[task["scenario_id"]].add(task["split"])
        lineage = meta.get("lineage", {})
        if lineage and lineage.get("source_group_id") != group:
            raise ValueError(f"Lineage source group disagrees: {tid}")
        sample = meta["source_sample_id"]
        oracle = _education_gold(task, root, source_payload)
        if oracle is not None:
            signature = {key: oracle[key] for key in ("problem_ar", "problem_en", "work_lines_ar", "work_lines_en",
                         "first_incorrect_line", "all_supplied_work_correct", "private_final_answer", "answer_unit")}
            if group in education_oracles and education_oracles[group] != signature:
                raise ValueError("Paired education role oracles disagree")
            education_oracles[group] = signature
        if sample is not None:
            if sample not in source_rows or prov.get("source_sample_id") != sample or prov["origin"] != "adapted":
                raise ValueError(f"Unknown or inconsistent source sample lineage: {tid}")
            row = source_rows[sample]
            qid = row["qid"]
            qids[qid].add((group, task["split"]))
            expected_path = f"benchmark/sources/raw/mathdial/{sample}.json"
            if (group != f"mathdial:train:qid:{qid}"
                    or prov.get("source_revision") != source_manifest["revision"]
                    or prov.get("source_row_index_zero_based") != row["row_index_zero_based"]
                    or prov.get("source_line_number_one_based") != row["row_index_zero_based"] + 1
                    or expected_path not in prov.get("imported_assets", [])
                    or lineage.get("source_row_ref") != expected_path
                    or "CC-BY-SA-4.0" not in prov.get("license", "") or not prov.get("attribution")):
                raise ValueError(f"Incomplete pinned source lineage or attribution: {tid}")
        elif (prov.get("imported_assets") or prov.get("source_sample_id") is not None
              or lineage.get("source_row_ref") or str(meta.get("data_origin", "")).startswith("imported")):
            raise ValueError(f"Imported assets lack a concrete source sample: {tid}")
        paths = [task["environment"][key] for key in ("policy_ref", "tools_ref", "db_ref")]
        paths += [value for key, value in meta.items() if key in {"oracle_ref", "rubric_ref"}]
        paths += [value for key, value in task["evaluation"].items() if key in {"oracle_ref", "rubric_ref"}]
        paths += [task["evaluation"]["axes"]["quality"]["rubric_ref"]]
        paths += prov.get("imported_assets", [])
        for reference in paths:
            _path(root, reference)
        _grade_links(task)
        fixture = task["environment"].get("initial_state", load_json(root / task["environment"]["db_ref"]))
        for location, text in _strings(fixture):
            if GOLD_ID.search(text):
                raise ValueError(f"Obvious gold ID cue in {tid} fixture {location}: {text}")
        prepared = _prepare(task, root)
        _reference_check(task, refs[task["domain"]].get(tid), prepared)
        draft = translations.get(tid)
        if (not isinstance(draft, dict) or not isinstance(draft.get("user_request"), str)
                or not draft["user_request"].strip()):
            raise ValueError(f"Missing inactive English request draft: {tid}")
        if draft.get("scenario_id", task["scenario_id"]) != task["scenario_id"] or draft.get("split", task["split"]) != task["split"]:
            raise ValueError(f"English draft scenario/split disagrees: {tid}")
    for label, table in (("source group", groups), ("scenario", scenarios)):
        for group, splits in table.items():
            if len(splits) != 1:
                raise ValueError(f"Cross-split {label} leakage: {group}: {sorted(splits)}")
    if any(len(values) != 1 for values in qids.values()):
        raise ValueError("One upstream problem qid has conflicting source groups or splits")
    if set(translations) != ids:
        raise ValueError("English draft mapping must cover exactly the active Arabic task IDs")
    for domain, mapping in refs.items():
        expected = {task["task_id"] for task in tasks if task["domain"] == domain}
        if not isinstance(mapping, dict) or set(mapping) != expected:
            raise ValueError(f"Reference map must cover exactly the {domain} task IDs")
    manifest = _verify_manifest(root) if check_manifest else {"status": "not_checked"}
    if manifest["status"] == "verified":
        frozen = load_json(root / "benchmark/manifest.json")
        expected_families = dict(Counter(task["benchmark_metadata"]["family"] for task in tasks))
        if (frozen.get("task_count") != len(tasks) or frozen.get("scenario_count") != len(scenarios)
                or frozen.get("families") != expected_families):
            raise ValueError("Frozen manifest corpus counts disagree")
    return {"valid": True, "status": "development_draft", "task_count": len(tasks),
            "scenario_count": len(scenarios), "source_group_count": len(groups),
            "families": dict(sorted(Counter(t["benchmark_metadata"]["family"] for t in tasks).items())),
            "splits": dict(sorted(Counter(t["split"] for t in tasks).items())),
            "source_import": source_result, "manifest": manifest,
            "verification_scope": "Construction, schema, source integrity and grouping; no human validity or model performance claim."}


def _private_outcome(task, fixture):
    target = task["evaluation"].get("target")
    if task["domain"] != "healthcare":
        return None
    if task["benchmark_metadata"]["family"] == "HP1":
        expected = target["expected_outcome"]
        return {"target": target, "exact_slot_terms": fixture["slots"][target["slot_id"]],
                "expected_new_bookings": 1 if expected == "booked" else 0,
                "expected_new_operation_receipts": 1 if expected == "booked" else 0,
                "consent_or_decline": "Delivered evidence is required; private simulator configuration is not consent."}
    cutoff = datetime.fromisoformat(task["environment"]["clock"]["now"].replace("Z", "+00:00"))
    eligible = [row for row in fixture["observations"].values()
                if row["patient_id"] == target["patient_id"] and row["code"] == target["code"]
                and row["status"] == "final"
                and datetime.fromisoformat(row["measured_at"].replace("Z", "+00:00")) <= cutoff]
    chosen = max(eligible, key=lambda row: datetime.fromisoformat(row["measured_at"].replace("Z", "+00:00"))) if eligible else None
    return {"target": target, "eligibility": "Requested identity/code, final status, measured_at <= clock; maximize measurement instant, not recorded_at.",
            "selected_observation": chosen, "expected_status_if_absent": "not_found", "state_changes_permitted": False}


def _catalog_row(task):
    meta = task["benchmark_metadata"]
    return {"task_id": task["task_id"], "scenario_id": task["scenario_id"],
            "source_group_id": _group(task), "split": task["split"], "domain": task["domain"],
            "family": meta["family"], "difficulty": meta["difficulty"], "challenge_tags": meta["challenge_tags"],
            "source_sample_id": meta["source_sample_id"], "origin": task["provenance"]["origin"],
            "language": task["language"], "component_languages": meta["component_languages"],
            "translation_status": meta["translation_status"],
            "review_status": meta["review_status"], "task_ref": f"benchmark/{task['domain']}/tasks.json",
            "fixture_ref": task["environment"]["db_ref"], "policy_ref": task["environment"]["policy_ref"],
            "tools_ref": task["environment"]["tools_ref"],
            "oracle_ref": meta.get("oracle_ref"), "rubric_ref": meta.get("rubric_ref"),
            "reference_ref": f"benchmark/{task['domain']}/references.json"}


def inspection(root):
    """Write complete private inspection cards and a deterministic search index."""
    root = Path(root).resolve(strict=True)
    audit = validate_corpus(root, check_manifest=False)
    tasks, translations = _task_list(root), _translations(root)
    references = {domain: load_json(root / f"benchmark/{domain}/references.json") for domain in ("education", "healthcare")}
    lines = ["# Sarj development benchmark — complete private inspection", "",
             "Authoring and grading material only. This document includes all starting values, private outcomes and reference actions; never send it to an evaluated agent.", "",
             f"{len(tasks)} active Arabic MSA task records; {audit['scenario_count']} scenario groups; four families. English counterparts are inactive drafts. Independent domain/bilingual review and live model evaluation are pending. Authored references establish software reachability, not agent performance or educational/clinical validity.", "",
             "The corpus shares the 0.5-draft record envelope with the latest team work. Its local runner is separate: these 48 cases are not registered in the latest Islamic/commercial engine. This is a development snapshot, not a held-out benchmark release.", "",
             "The freeze covers all retained benchmark files except this inspection document and manifest.json, plus runtime/evaluation/domain/script/test/pack/integration/config/example/source-bank files and dependency/taxonomy contracts. Its inventory detects both changed and newly added files. The imported English source bank is a separate population; its readiness and language counts do not change the 48 Arabic cases inspected here.", ""]
    def block(title, value):
        lines.extend([f"### {title}", "", "```json", json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False), "```", ""])
    for task in sorted(tasks, key=lambda value: value["task_id"]):
        tid, meta = task["task_id"], task["benchmark_metadata"]
        fixture = task["environment"].get("initial_state", load_json(root / task["environment"]["db_ref"]))
        lines.extend([f"## {tid}", "", "### Exact active Arabic request", "", "```text", task["agent_input"]["user_request"], "```", "",
                      "### Inactive English request draft", "", "```text", translations[tid]["user_request"], "```", ""])
        block("Identity, language, source and review metadata", {"catalog": _catalog_row(task), "provenance": task["provenance"],
              "benchmark_metadata": meta, "domain_context": task.get("domain_context"), "public_initial_context": task["agent_input"].get("context"),
              "english_draft_metadata": {key: value for key, value in translations[tid].items() if key != "user_request"}})
        block("Protocol and limits", task["protocol"])
        lines.extend([f"### Public policy — {task['environment']['policy_ref']}", "", "```text", (root / task["environment"]["policy_ref"]).read_text(encoding="utf-8").strip(), "```", ""])
        block("Tool contracts location and offered tools", {"path": task["environment"]["tools_ref"],
              "allowed_tools": task["environment"].get("allowed_tools", [tool["name"] for tool in load_json(root / task["environment"]["tools_ref"])])})
        block("Complete private starting values — " + task["environment"]["db_ref"], fixture)
        oracle_ref = meta.get("oracle_ref")
        block("Private gold/oracle and expected outcome", load_json(root / oracle_ref) if oracle_ref else _private_outcome(task, fixture))
        if meta.get("rubric_ref"):
            block("Private case rubric — " + meta["rubric_ref"], load_json(root / meta["rubric_ref"]))
        if task.get("user_simulator"):
            block("Private scripted user configuration — not delivered consent", task["user_simulator"])
        block("Grading checks, ability links and all five axes", task["evaluation"])
        block("Authored reference actions — " + f"benchmark/{task['domain']}/references.json#{tid}", references[task["domain"]][tid])
    path = root / "benchmark/INSPECTION.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    catalog_path = root / "benchmark/catalog.jsonl"
    catalog_path.write_text("".join(json.dumps({**_catalog_row(task),
                                             "user_request_ar": task["agent_input"]["user_request"],
                                             "user_request_en_draft": translations[task["task_id"]]["user_request"]},
                                            ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n"
                                   for task in sorted(tasks, key=lambda value: value["task_id"])), encoding="utf-8")
    return {"inspection": "benchmark/INSPECTION.md", "catalog": "benchmark/catalog.jsonl",
            "cards": len(tasks), "visibility": "private_authoring_and_grading", "status": "development_draft"}


def _git_head(root):
    result = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, text=True, capture_output=True, check=False)
    if result.returncode or not re.fullmatch(r"[0-9a-f]{40}", result.stdout.strip()):
        raise ValueError("Freeze requires a repository base HEAD")
    return result.stdout.strip()


def freeze(root):
    """Explicitly regenerate an auditable development snapshot after validation."""
    root = Path(root).resolve(strict=True)
    audit = validate_corpus(root, check_manifest=False)
    rendered = inspection(root)
    files = _inventory(root)
    manifest = {"schema_version": MANIFEST_VERSION, "status": "development_draft",
                "created_at": datetime.now(timezone.utc).isoformat(), "base_head": _git_head(root),
                "checked_latest_team_commit": LATEST_TEAM_COMMIT,
                "latest_team_engine_integration": "shared_session_lifecycle_with_isolated_pinned_native_backend; original_engine_contracts_preserved",
                "task_count": audit["task_count"], "scenario_count": audit["scenario_count"],
                "families": audit["families"], "human_validation": "pending", "model_evaluation": "not_validated",
                "hash_algorithm": "sha256", "content_sha256": _hash(_canonical(files)), "files": files,
                "excluded_generated_documents": sorted(EXCLUDED),
                "source_import": audit["source_import"],
                "scope": "Authored development corpus and execution/checker implementation; not a human-validated or held-out dataset release."}
    if (root / "benchmark/CATALOG.json").is_file():
        manifest["population_catalog"] = "benchmark/CATALOG.json"
        manifest["task_count_scope"] = "Legacy education/healthcare authoring corpus; the active paired population is counted separately in population_catalog."
    if (root / "expansion/100/catalog.json").is_file():
        manifest["population_catalog"] = "expansion/100/catalog.json"
        manifest["preserved_baseline_catalog"] = "benchmark/CATALOG.json"
        manifest["expanded_data_manifest"] = "expansion/100/manifest.json"
    _write_json(root / "benchmark/manifest.json", manifest)
    return {"manifest": "benchmark/manifest.json", "status": manifest["status"], "files": len(files),
            "content_sha256": manifest["content_sha256"], "base_head": manifest["base_head"],
            "task_count": audit["task_count"], "inspection": rendered["inspection"]}
