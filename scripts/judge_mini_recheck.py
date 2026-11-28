"""Recheck the five audited verdicts before continuing the combined Mini study."""

import fcntl
from contextlib import ExitStack
from pathlib import Path

from evaluation import offline_judge
from scripts import evaluate_saved_trials as study
from scripts import judge_mini_with_fallback as worker


# The analyst's private manifest binds the five cases, old verdicts and rubric expectations.
# It stays outside the prompts and the source repository.
MANIFEST_SHA256 = "1cd16afa81470cae0a193b32694cbcc0ee76189114c8161ea6f2da426f4d632c"


def assess(verdict, expectations):
    results = []
    for expectation in expectations:
        section = expectation["section"]
        decision = verdict[section][expectation["key"]]
        actual = decision["verdict" if section == "checks" else "score"]
        citations = set(decision["evidence_ids"])
        supported = all(citations.intersection(allowed) for allowed in expectation["citation_sets"])
        results.append({
            "item": expectation["label"], "expected": expectation["expected"], "actual": actual,
            "citation_supported": supported, "matched": actual == expectation["expected"] and supported,
        })
    return results


def load_baseline(output):
    path = output / "recheck" / "baseline-five.json"
    study.require(path.is_file() and study.file_hash(path) == MANIFEST_SHA256,
                  "Missing or changed five-case audit manifest.")
    baseline = study.read_json(path)
    rows = {row["run_id"]: row for row in study.load_rows(output)}
    cases = baseline["cases"]
    ids = {case["run_id"] for case in cases}
    study.require(len(cases) == len(ids) == 5 and ids.issubset(rows), "Invalid five-case selection.")
    study.require(study.revision(baseline["model"], baseline["provider"]) != baseline["revision"],
                  "The recheck must use a revised judging protocol.")
    for case in cases:
        row = rows[case["run_id"]]
        path = output / "judgments" / baseline["revision"] / (case["run_id"] + ".json")
        study.require(study.file_hash(path) == case["baseline_sha256"], "Original judgment changed.")
        original = study.read_json(path)
        study.require(original["packet_sha256"] == case["packet_sha256"] == row["packet_sha256"] and
                      original["run_id"] == case["run_id"] and original["model"] == baseline["model"]
                      and original["provider"] == baseline["provider"] and original["revision"] == baseline["revision"],
                      "Original judgment does not match the frozen audit.")
        packet = study.load_packet(output, row)
        old_verdict = offline_judge.validate_verdict(packet, original["verdict"])
        for expected in case["expectations"]:
            study.require(all(group and set(group).issubset(packet["evidence"])
                              for group in expected["citation_sets"]), "Invalid audit evidence reference.")
        case["original_audit"] = assess(old_verdict, case["expectations"])
    return cases, [rows[case["run_id"]] for case in cases]


def read_revised(output, rows):
    source = study.read_json(output / "study.json").get("local_study")
    local_ids = {row["run_id"] for row in rows if source and row["cohort"] == "Mohamad"}
    local_folders = worker.result_folders(Path(source)) if local_ids else {}
    return worker.load_results(output, rows, worker.result_folders(output), local_ids,
                               local_folders, sync=False)[0]


def review_revised(output, cases, revised, *, save):
    details = []
    for case in cases:
        verdict = revised.get(case["run_id"])
        details.append({
            "case": case["case"], "original": case["original_audit"],
            "revised": None if verdict is None else assess(verdict, case["expectations"]),
        })
    disagreements = sum(not item["matched"] for case in details for item in (case["revised"] or []))
    pending_trials = sum(case["revised"] is None for case in details)
    reviewed_items = sum(len(case["revised"] or []) for case in details)
    if disagreements:
        status = "review_required"
        print(f"Five-case review: {len(details) - pending_trials}/{len(details)} verdicts saved "
              f"with {pending_trials} outstanding. {disagreements} of {reviewed_items} "
              "reviewed items disagree. Further submissions are paused.", flush=True)
    elif pending_trials:
        status = "pending"
    else:
        status = "passed"
    if save:
        dest = output / "reports" / study.revision(worker.MODELS["openai"], worker.REPORT_PROVIDER)
        dest.mkdir(parents=True, exist_ok=True)
        study.atomic_json(dest / "five-case-recheck.json", {
            "baseline_manifest_sha256": MANIFEST_SHA256, "saved": len(revised), "status": status,
            "revised_protocols": {p: study.revision(m, p) for p, m in worker.MODELS.items()},
            "selected_items": sum(len(case["original"]) for case in details),
            "pending_trials": pending_trials, "reviewed_items": reviewed_items,
            "remaining_disagreements": disagreements, "cases": details,
        })
    return status, disagreements


def run_gated(output, *, execute=False, workers=3, limit=None):
    cases, rows = load_baseline(output)
    with ExitStack() as locks:
        if execute:
            lock = locks.enter_context((output / "recheck" / "gate-run.lock").open("a"))
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return run_stages(output, cases, rows, execute=execute, workers=workers, limit=limit)


def run_stages(output, cases, rows, *, execute, workers, limit):
    provider_state = worker.ProviderState()
    ids = frozenset(row["run_id"] for row in rows)
    original_failures = sum(not finding["matched"] for case in cases for finding in case["original_audit"])
    before = read_revised(output, rows)
    print(f"Five audited trials: {len(before)}/5 revised verdicts saved. "
          f"Original disagreements on the selected items: {original_failures}.", flush=True)
    status, _ = review_revised(output, cases, before, save=execute and bool(before))

    if status == "pending":
        if not execute:
            print("The remaining trials follow only after the five-case review passes.", flush=True)
            return worker.run(output, execute=False, limit=limit, workers=workers, only_run_ids=ids,
                              provider_state=provider_state)
        try:
            result = worker.run(output, execute=True, limit=limit, workers=workers, only_run_ids=ids,
                                provider_state=provider_state)
        finally:
            after = read_revised(output, rows)
            status, _ = review_revised(output, cases, after, save=True)
        if result:
            return result
        if status == "pending":
            return 2 if limit is None else 0
        if limit is not None:
            limit -= len(after) - len(before)
    if status == "review_required":
        return 3
    print("The revised judge passed the five-case review.", flush=True)
    if limit is not None and limit <= 0:
        return 0
    return worker.run(output, execute=execute, limit=limit, workers=workers, provider_state=provider_state)
