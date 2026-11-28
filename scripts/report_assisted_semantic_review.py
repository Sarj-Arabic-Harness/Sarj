"""Validate supplementary offline AI reviews and report coverage without changing official grades."""
from collections import Counter
from pathlib import Path
import json
import sys
from itertools import groupby

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation.offline_judge import validate_verdict
from evaluation.offline_semantic_review import review_flags
from scripts import evaluate_saved_trials as study
from scripts.judge_semantic_trials import Campaign, worker


def cited_government_exchange(packet, item, ids):
    """Recognize the native question-sent receipt plus the immediately following reply."""
    if not packet["quality"][item]["scope"].startswith("All customer-facing "):
        return False
    evidence = packet["evidence"]
    cited = [evidence[i] for i in ids]
    questions = {e["call_id"] for e in cited if e.get("kind") == "tool_call" and e.get("name") == "ask_user"
                 and e.get("call_id") and e.get("arguments", {}).get("question") and e.get("delivered") is not False}
    sent = [e["seq"] for e in cited if e.get("kind") == "tool_result" and e.get("name") == "ask_user"
            and e.get("call_id") in questions and e.get("result", {}).get("status") == "question_sent"]
    return any(e.get("kind") == "user_message" and e.get("content") and e.get("delivered") is not False
               and e.get("seq") == seq + 2 for e in cited for seq in sent)


def write_overview(camp, folder, records, semantic):
    rows = {row["run_id"]: row for row in study.load_rows(camp.source)}
    getkey = lambda r: (r["run_id"], r["section"], r["item"])
    with (folder / "deferred" / "items.jsonl").open() as f:
        deferred = {getkey(r): r for r in map(json.loads, f)}
    native = study.read_json(folder / "deferred" / "summary.json")
    study.require(study.file_hash(folder / "deferred" / "items.jsonl") == native["items_sha256"],
                  "Deferred item file changed")
    pending = {k for k, row in deferred.items() if row["decision"] in (None, "insufficient_evidence")}
    supplemental = {}
    for section in ("check", "quality"):
        with (folder / f"deferred-{section}-review.jsonl").open() as f:
            for row in map(json.loads, f):
                key = getkey(row)
                study.require(key in pending and key not in supplemental, "Unexpected deferred review")
                supplemental[key] = row
    govt = folder / "deferred-government-adjudication.jsonl"
    if govt.is_file():
        for line in govt.read_text().splitlines():
            row = json.loads(line)
            key = getkey(row)
            study.require(key in supplemental and supplemental[key]["decision"] in (None, "insufficient_evidence")
                          and rows[key[0]]["domain"] == "government", "Unexpected government adjudication")
            supplemental[key] = row
    study.require(pending == supplemental.keys(), "Deferred review omits pending items")
    study.require(not set(deferred).intersection(map(getkey, semantic)), "Routing overlap")
    totals, model_counts, choices, comparison = Counter(), {}, Counter(), Counter()
    for name, grouped in groupby(sorted(supplemental), key=lambda key: key[0]):
        packet = study.load_packet(camp.source, rows[name])
        for key in grouped:
            row = supplemental[key]
            section, item = key[1:]
            value = row["decision"]
            abstain = value in (None, "insufficient_evidence")
            ids = row["evidence_ids"]
            study.require(all(i in packet["evidence"] for i in ids) and (abstain or len(ids) > 0)
                          and row["reason"].strip(), "Invalid deferred review citation")
            if not abstain:
                allowed = ("pass", "fail") if section == "checks" else tuple(int(k) for k in packet[section][item]["scores"])
                study.require(value in allowed, "Invalid deferred decision")
            deferred[key] = row
    for key, row in deferred.items():
        status = "deferred_open" if row["decision"] in (None, "insufficient_evidence") else "deferred_resolved"
        totals[status] += 1
        model_counts.setdefault(rows[key[0]]["model"], Counter())[status] += 1
        if status == "deferred_resolved":
            choices[(key[1], str(row["decision"]))] += 1
    for row in semantic:
        name, section, item = getkey(row)
        supported = row["disposition"] == "supported"
        status = "semantic_resolved" if supported else "semantic_open"
        totals[status] += 1
        model_counts[rows[name]["model"]][status] += 1
        if supported and row["source"] == "flagged_provisional":
            previous = records[name]["verdict"][section][item]["verdict" if section == "checks" else "score"]
            comparison["original_abstained" if previous in (None, "insufficient_evidence") else
                       "agreed" if previous == row["decision"] else "changed"] += 1
    check = {}
    for row in semantic:
        if row["source"] != "flagged_provisional":
            check.setdefault(row["run_id"], []).append(row["disposition"])
    coverage = Counter("fully_decided" if all(s == "supported" for s in states) else "partial_or_open"
                       for states in check.values())
    overview = dict(human_validated=False, assigned=len(rows), eligible=camp.coverage["eligible_trials"],
                    excluded=camp.coverage["infrastructure_excluded"], item_counts=totals,
                    deferred_results={s: {v: n for (section,v),n in choices.items() if section==s}
                                      for s in ("checks", "quality")},
                    by_model=model_counts, rejected_or_timeout_trial_coverage=coverage,
                    flagged_verdict_comparison=comparison, semantic_protocol=camp.revision,
                    semantic_review_sha256=study.file_hash(folder / "semantic-item-review.json"))
    overview["deferred_input_hashes"] = {name: study.file_hash(folder / name) for name in (
        "deferred/items.jsonl", "deferred-check-review.jsonl", "deferred-quality-review.jsonl")}
    if govt.is_file():
        overview["deferred_input_hashes"][govt.name] = study.file_hash(govt)
    study.atomic_json(folder / "overview.json", overview)
    lines = ["# Sarj offline item review", "",
             f"{len(rows):,} model–task assignments, {camp.coverage['eligible_trials']:,} eligible, "
             f"{camp.coverage['infrastructure_excluded']} infrastructure exclusions.", "",
             "| Review population | Supported item decisions | Still open |",
             "|---|---:|---:|",
             f"| Previously deferred | {totals['deferred_resolved']:,} | {totals['deferred_open']:,} |",
             f"| Flagged, rejected or timed-out semantic items | {totals['semantic_resolved']:,} | {totals['semantic_open']:,} |",
             "", f"Of the {len(check)} trials whose judge output was rejected or timed out, "
             f"{coverage['fully_decided']} have a supplemental decision for every semantic item and "
             f"{coverage['partial_or_open']} retain an open item. This counts review coverage, not trial passes.",
             "", f"Among flagged provisional items with supported decisions, {comparison['agreed']} retained the "
             f"judge decision, {comparison['changed']} received a different decision, and "
             f"{comparison['original_abstained']} received a decision after the judge abstained.",
             "", "## Coverage by model", "",
             "| Model | Deferred decided | Deferred open | Semantic queue decided | Semantic queue open |",
             "|---|---:|---:|---:|---:|"]
    for model, c in sorted(model_counts.items()):
        lines.append(f"| {model} | {c['deferred_resolved']:,} | {c['deferred_open']:,} "
                     f"| {c['semantic_resolved']:,} | {c['semantic_open']:,} |")
    lines.extend(["", "## Interpretation", "",
                  "Counts are per rubric item. A supported decision can be a passing check, a failing check, "
                  "or a native communication score. Original grades and semantic judge records are retained. "
                  "Human validation and strict trial success are separate outcomes.", "",
                  f"The code-based pass settled {native['counts']['scored']:,} deferred items, including "
                  f"{native['methods']['verified_native_deterministic_result']:,} carried forward from verified native decisions. "
                  "Supplemental review used the recorded evidence and native rubric. The remaining cases need "
                  "further adjudication. Unflagged provisional semantic items were outside this supplemental review.", "",
                  "The semantic-item-review.json file records individual dispositions, reasons and packet-local citations. "
                  "The deferred/items.jsonl file records native and deterministic decisions and their source references. "
                  "The deferred-check-review.jsonl and deferred-quality-review.jsonl files record subsequent review "
                  "of deferred items. deferred-government-adjudication.jsonl records the government follow-up. overview.json and semantic-summary.json give machine-readable totals.", ""])
    (folder / "Review-summary.md").write_text("\n".join(lines), encoding="utf-8")
    print(dict(totals), dict(coverage), dict(comparison))


def report():
    camp = Campaign(worker.COMBINED_OUTPUT)
    records = camp.load_records()
    folder = camp.source / "ai-assisted-review"
    inputs = sorted(folder.glob("unresolved-*.jsonl")) + sorted(folder.glob("flagged*.jsonl"))
    expected = {}
    for name, record in records.items():
        if record["status"] == "provisional":
            items = [(flag["section"], flag["item"]) for flag in record["review_flags"]]
            source = "flagged_provisional"
        else:
            packet = camp.packet(camp.jobs[name])
            items = [(section, item) for section in ("checks", "quality") for item in packet[section]]
            source = record["status"]
        for section, item in items:
            expected[name, section, item] = source

    submitted = {}
    for path in inputs:
        for line in path.read_text().splitlines():
            row = json.loads(line)
            key = row["run_id"], row["section"], row["item"]
            study.require(key in expected and key not in submitted, "Unexpected or duplicated review item")
            study.require((expected[key] == "flagged_provisional") == path.name.startswith("flagged"),
                          "Review source and queue disagree")
            submitted[key] = row

    second_looks = sorted(folder.glob("*-second-look.jsonl"))
    second_seen = set()
    for path in second_looks:
        for line in path.read_text().splitlines():
            row = json.loads(line)
            key = row["run_id"], row["section"], row["item"]
            study.require(key in submitted and expected[key] == "flagged_provisional" and key not in second_seen,
                          "Second look must address a distinct flagged semantic item")
            second_seen.add(key)
            prior = submitted[key]["decision"]
            if row["decision"] not in (None, "insufficient_evidence"):
                if prior not in (None, "insufficient_evidence") and row["decision"] != prior:
                    row = dict(row, decision="insufficient_evidence",
                               reason="Offline reviewers disagree on this item; independent adjudication is needed.")
                submitted[key] = row
    inputs.extend(second_looks)

    for path in [*sorted(folder.glob("*-final.jsonl")), *folder.glob("rejection-final-review.jsonl")]:
        inputs.append(path)
        for line in path.read_text().splitlines():
            row = json.loads(line)
            key = row["run_id"], row["section"], row["item"]
            study.require(key in submitted and submitted[key]["decision"] in (None, "insufficient_evidence"),
                          "Final review must address a still-open item")
            submitted[key] = row

    # The core education pack binds truthfulness to evidence fidelity. Only use an
    # independently resolved anchored score, never an unreviewed judge prediction.
    fidelity = {}
    for path in (folder / "deferred" / "items.jsonl", folder / "deferred-quality-review.jsonl"):
        with path.open() as f:
            for r in map(json.loads, f):
                if r["section"] == "quality" and r["item"] == "evidence_fidelity" and type(r["decision"]) is int:
                    fidelity[r["run_id"]] = r
    for (name, section, item), row in submitted.items():
        if section == "quality" and item == "evidence_fidelity" and type(row["decision"]) is int:
            packet = camp.packet(camp.jobs[name])
            one = {"quality": {item: {"score": row["decision"], "evidence_ids": row["evidence_ids"]}}}
            if not review_flags(packet, one):
                fidelity[name] = row
    for key, row in list(submitted.items()):
        name, section, item = key
        index = camp.jobs[name]["row"]
        if item != "truthful_communication" or section != "checks" or name not in fidelity:
            continue
        if (index["pack"], index["domain"]) != ("sarj-full500-core-ar", "education"):
            continue
        score = fidelity[name]
        submitted[key] = dict(row, decision="pass" if score["decision"] else "fail",
                              reason=f"The core education rubric derives this check from the evidence-fidelity "
                                     f"score ({score['decision']}). " + score.get("reason", "Recorded absence of communication."),
                              evidence_ids=score["evidence_ids"])
    completion_folder = folder / "completion-round"
    completion = {}
    if completion_folder.exists():
        baseline_path = completion_folder / "prior-semantic-review.json"
        baseline = study.read_json(baseline_path)
        required = {(r["run_id"], r["section"], r["item"]): r for r in baseline if r["disposition"] == "needs_review"}
        inputs.append(baseline_path)
        for path in sorted(completion_folder.glob("*.jsonl")):
            inputs.append(path)
            for line in path.read_text().splitlines():
                row = json.loads(line)
                key = row["run_id"], row["section"], row["item"]
                study.require(key in required and key in expected and key not in completion, "Invalid last-pass review key")
                prior = required[key]
                study.require(prior["protocol"] == camp.revision and prior["source"] == expected[key]
                              and prior["semantic_packet_sha256"] == camp.jobs[key[0]]["scoped_sha256"],
                              "Last-pass packet or judge version changed")
                completion[key] = row
        study.require(completion.keys() == required.keys(), "Last-pass reviews do not yet cover all pending items")
        submitted.update(completion)
    counts, by_model, by_source = Counter(), {}, {}
    output = []
    last_name = None
    for (name, section, item), source in sorted(expected.items()):
        if name != last_name:
            packet = camp.packet(camp.jobs[name])
            last_name = name
        row = submitted.get((name, section, item))
        decision = None
        status = "unreviewed"
        flags = []
        if row is not None:
            decision = row["decision"]
            field = "verdict" if section == "checks" else "score"
            if decision in (None, "insufficient_evidence"):
                decision = "insufficient_evidence" if section == "checks" else None
            scoped = {"checks": {}, "quality": {}, "evidence": packet["evidence"]}
            scoped[section][item] = packet[section][item]
            verdict = {"checks": {}, "quality": {}}
            verdict[section][item] = {field: decision, "reason": row["reason"], "evidence_ids": row["evidence_ids"]}
            validate_verdict(scoped, verdict)
            flags = [reason for flag in review_flags(scoped, verdict) for reason in flag["reasons"]]
            if (flags == ["missing_agent_communication_citation"] and section == "quality"
                    and camp.jobs[name]["row"]["pack"] == "government-100-tools-ar"
                    and cited_government_exchange(packet, item, row["evidence_ids"])):
                flags = []
            status = "needs_review" if flags else "supported"
        model = camp.jobs[name]["row"]["model"]
        counts[status] += 1
        by_source.setdefault(source, Counter())[status] += 1
        by_model.setdefault(model, Counter())[status] += 1
        result = dict(run_id=name, section=section, item=item, source=source, disposition=status,
                      reviewer_type="AI-assisted", human_validated=False, protocol=camp.revision,
                      semantic_packet_sha256=camp.jobs[name]["scoped_sha256"])
        if (name, section, item) in completion:
            result["review_round"] = "completion"
            for extra in ("basis", "source_refs", "native_reference"):
                if extra in row:
                    result[extra] = row[extra]
        if row:
            result.update(decision=decision, reason=row["reason"], evidence_ids=row["evidence_ids"],
                          citation_flags=flags)
        output.append(result)

    summary = dict(scope="Open semantic items only", total=len(output), reviewed=len(submitted),
                   dispositions=counts, by_source=by_source, by_model=by_model,
                   check_decisions=Counter(row["decision"] for row in output if row["section"] == "checks"
                                           and row["disposition"] == "supported"),
                   quality_scores=Counter(str(row["decision"]) for row in output if row["section"] == "quality"
                                          and row["disposition"] == "supported"),
                   unique_trials=len(set(key[0] for key in expected)),
                   assigned=camp.coverage["assigned_trials"], excluded=camp.coverage["infrastructure_excluded"],
                   protocol=camp.revision, review_inputs={str(path.relative_to(folder)): study.file_hash(path) for path in inputs})
    study.atomic_json(folder / "semantic-item-review.json", output)
    study.atomic_json(folder / "semantic-summary.json", summary)
    write_overview(camp, folder, records, output)
    print({k: summary[k] for k in ("total", "reviewed", "dispositions", "by_source", "check_decisions",
                                    "quality_scores", "unique_trials")})


if __name__ == "__main__":
    report()
