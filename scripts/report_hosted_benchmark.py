#!/usr/bin/env python3
"""Render actual saved hosted trials without changing records or review approvals.

Optional versioned native regrades must bind to both original evidence hashes.
This command makes no model calls and never treats pending semantics as a pass.
"""
import argparse
from collections import Counter
from html import escape
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.render_curated_review import CSS, pair_table, public_pairs, rich, text

GROUPS = ("arabic-ar", "paired-en", "paired-ar", "team-hybrid", "government")


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def collect(run, regrades=None):
    rows, seen = [], set()
    for group in GROUPS:
        for path in sorted((run / group).rglob("record.json")):
            record = json.loads(path.read_text())
            original = path.with_name("evaluation.json")
            grade_path = original
            if record["task_id"] in seen:
                raise ValueError("Repeated task IDs require separate reports")
            seen.add(record["task_id"])
            replacement = regrades / record["task_id"] / "evaluation.json" if regrades else None
            if replacement and replacement.exists():
                grade_path = replacement
                proof = json.loads(replacement.read_text()).get("regrading", {})
                if ("team_record" not in record
                        or proof.get("model_record_sha256") != sha256(path)
                        or proof.get("original_evaluation_sha256") != sha256(original)):
                    raise ValueError("Regrade is not bound to the original native evidence")
            grade = json.loads(grade_path.read_text())
            if grade["task_id"] != record["task_id"]:
                raise ValueError("Evaluation task does not match its record")
            rows.append({"group": group, "record": record, "grade": grade,
                         "record_path": path, "grade_path": grade_path,
                         "regraded": grade_path != original})
    if not rows:
        raise ValueError("No original hosted records were found")
    return rows


def outcome(grade):
    value = grade.get("task_success")
    return "pass" if value is True else "fail" if value is False else "pending"


def aggregate(rows):
    groups = {}
    for row in rows:
        record, grade = row["record"], row["grade"]
        family = record["task_snapshot"].get("domain_context", {}).get("pilot_family")
        key = f"{family}-{record['task_snapshot']['language']['output']}" if family else row["group"]
        groups.setdefault(key, Counter())[outcome(grade)] += 1
    return {"completed_versions": len(rows),
            "outcomes": dict(Counter(outcome(row["grade"]) for row in rows)),
            "groups": {key: {status: counts[status] for status in ("pass", "fail", "pending")}
                       for key, counts in sorted(groups.items())},
            "versioned_regrades": sum(row["regraded"] for row in rows),
            "local_inference": False, "report_model_calls": 0,
            "human_validation": "pending"}


def response(row):
    record = row["record"]
    if record.get("final_response") is not None:
        return text(record["final_response"])
    return text({"termination": record["termination"], "error": record.get("error"),
                 "actual_last_model_attempt": record.get("agent", {}).get("inference_calls", [])[-1:]})


def grading(row):
    record, grade = row["record"], row["grade"]
    return text({"task_id": record["task_id"], "termination": record["termination"],
                 "status": grade["status"], "task_success": grade.get("task_success"),
                 "native_medagent_verifier": grade.get("native_medagent_verifier"),
                 "versioned_regrade": row["regraded"],
                 "checks": {key: {field: check.get(field) for field in ("status", "reason", "evidence")}
                            for key, check in grade.get("checks", {}).items()}})


def render(rows, output):
    pairs, singles = {}, []
    for row in rows:
        record = row["record"]
        case_id = record["task_snapshot"].get("benchmark_metadata", {}).get("underlying_case_id")
        if case_id and row['group'].startswith('paired-'):
            pairs.setdefault(case_id, {})[record["task_snapshot"]["language"]["output"]] = row
        else:
            singles.append(row)
    intro = ("Actual hosted requests and model outputs appear inline. Versioned native regrades "
             "are labelled; original records and evaluations are preserved. Translation and "
             "semantic reviews remain pending. No owner notes or approvals are changed.")
    md = ["# Actual hosted API outputs", "", intro, "", "```json",
          json.dumps(aggregate(rows), indent=2), "```", ""]
    html = ['<!doctype html><html><head><meta charset="utf-8"><title>Sarj actual hosted outputs</title>',
            '<style>' + CSS + '</style></head><body><header class="intro"><h1>Actual hosted API outputs</h1>',
            '<p>' + escape(intro) + '</p><details class="toc"><summary>Choose a case</summary><nav>']
    html.extend('<a href="#' + escape(cid) + '">' + escape(cid) + '</a>' for cid in sorted(pairs))
    html.extend('<a href="#' + escape(row["record"]["task_id"]) + '">' + escape(row["record"]["task_id"]) + '</a>'
                for row in singles)
    html.append('</nav></details></header><main>')
    for case_id, pair in sorted(pairs.items()):
        if set(pair) != {"en", "ar"}:
            raise ValueError("A matched pair is incomplete; report separate populations")
        en, ar = pair["en"], pair["ar"]
        fields = public_pairs(en["record"]["task_snapshot"]["agent_input"],
                              ar["record"]["task_snapshot"]["agent_input"])
        md.extend(["## " + case_id, ""])
        html.extend(['<article class="case" id="' + escape(case_id) + '"><h2>' + escape(case_id) + '</h2>', pair_table(fields)])
        for field, left, right in fields:
            md.extend(["### " + field + " — English", "", left, "", "### " + field + " — العربية", "", right, ""])
        for language, row in (("English", en), ("العربية", ar)):
            md.extend(["### Actual model output — " + language, "", response(row), "",
                       "### Actual grading — " + language, "", "```json", grading(row), "```", ""])
        html.extend(['<h3>Actual model responses</h3>', pair_table([("model_response", response(en), response(ar))]),
                     '<details><summary>Actual grading</summary>', pair_table([("grading_schema", grading(en), grading(ar))]),
                     '</details></article>'])
    for row in singles:
        record = row["record"]
        request = record["task_snapshot"]["agent_input"]["user_request"]
        context = text(record["task_snapshot"]["agent_input"].get("context", ""))
        md.extend(["## " + record["task_id"], "", "### Actual request", "", request, "", "### Public context", "", context,
                   "", "### Actual model output", "", response(row), "", "### Actual grading", "", "```json", grading(row), "```", ""])
        html.extend(['<article class="case" id="' + escape(record["task_id"]) + '"><h2>' + escape(record["task_id"]) + '</h2><h3>Actual request</h3>',
                     '<div dir="rtl">' + rich(request, True) + '</div><h3>Public context</h3><pre>' + escape(context),
                     '</pre><h3>Actual response or rejected attempt</h3><div dir="rtl">' + rich(response(row), True),
                     '</div><details><summary>Actual grading</summary><pre>' + escape(grading(row)), '</pre></details></article>'])
        dialogue=[]
        for event in record.get('trace',[]):
            if event.get('type')=='ask_user' and event.get('delivered'):
                dialogue.append({'assistant':event['question'],'user':event['reply']})
            elif event.get('type')=='tool_call':
                dialogue.append({'tool':event.get('name'),'arguments':event.get('arguments'),
                                 'ok':event.get('observation',{}).get('ok'),'committed':event.get('committed')})
        if dialogue:
            body=json.dumps(dialogue,ensure_ascii=False,indent=2)
            md.extend(['### Actual delivered dialogue and tools','','```json',body,'```',''])
            html[-1]=html[-1].removesuffix('</article>')+'<h3>Actual delivered dialogue and tools</h3><pre>'+escape(body)+'</pre></article>'
    html.append('</main></body></html>')
    output.mkdir(parents=True, exist_ok=False)
    (output / "REVIEW.md").write_text("\n".join(md) + "\n")
    (output / "REVIEW.html").write_text("".join(html) + "\n")
    result = {"schema_version": "sarj-hosted-report-v1", **aggregate(rows),
              "trials": [{"task_id": row["record"]["task_id"], "group": row["group"],
                          "outcome": outcome(row["grade"]), "record_sha256": sha256(row["record_path"]),
                          "evaluation_sha256": sha256(row["grade_path"]),
                          "record": str(row["record_path"]), "evaluation": str(row["grade_path"])} for row in rows]}
    (output / "results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    return aggregate(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--regrades", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(render(collect(args.run.resolve(), args.regrades.resolve() if args.regrades else None),
                            args.output.resolve()), indent=2))


if __name__ == "__main__":
    main()
