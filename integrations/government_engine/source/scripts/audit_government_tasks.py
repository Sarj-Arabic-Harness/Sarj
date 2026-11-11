#!/usr/bin/env python3
"""Inspect every current government package; no model calls or semantic ratings.

The scenario manifest owns navigation. Task files own requests and scoring;
verified corpora own source counts. --write-index regenerates the reading index;
--check-index detects documentation drift without writing it.
"""
import argparse
from copy import deepcopy
import importlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from runtime.catalog import get_profile
from domains.government.shared.conditions import structure
from domains.government.shared.grading import read_json, safe_path

MANIFEST = ROOT / "domains/government/scenarios/manifest.json"
INDEX = ROOT / "docs/government/tasks.md"


def audit():
    rows = []
    for entry in read_json(MANIFEST)["tasks"]:
        profile = get_profile(entry["task_id"])
        if profile["package"] != entry["path"]:
            raise ValueError("Registry package mismatch: " + entry["task_id"])
        task = profile["task"]
        package = safe_path(ROOT, entry["path"])
        if entry.get("task_version") != task.get("task_version"):
            raise ValueError("Registry/task revision mismatch: " + entry["task_id"])
        for key in ("evaluation_protocol_ref", "grader_ref", "control_runner_ref"):
            if not safe_path(ROOT, entry[key]).is_file():
                raise ValueError("Missing review component: " + entry[key])
        for name in ("task.json", "policy.md", "conditions.json",
                     "db.json", "full_sources.json", "source_notes.json", "reference.json",
                     "reference_answer.md", "tools.py", "checks.py"):
            if not (package / name).is_file():
                raise ValueError("Incomplete task package: " + entry["path"] + "/" + name)
        module = entry["path"].replace("/", ".")
        conditions = importlib.import_module(module + ".conditions")
        tools = importlib.import_module(module + ".tools")
        corpus = tools.trusted_corpus()
        left, right = (conditions.task_for_condition(language) for language in ("ar", "en"))
        for variant in (left, right):
            variant["language"].pop("tool_descriptions")
            variant["language"].pop("tool_error_messages")
            variant["environment"].pop("tools_ref")
        if left != right or structure(conditions.tools_for_condition("ar")) != structure(conditions.tools_for_condition("en")):
            raise ValueError("Tool-language conditions change executable behavior")
        checks = task["evaluation"]["checks"]
        if len({check["id"] for check in checks}) != len(checks):
            raise ValueError("Duplicate evaluation checks")
        pair_path = frozen_commit = None
        if entry.get("pilot_report_ref"):
            report_path = safe_path(ROOT, entry["pilot_report_ref"])
            if not report_path.is_file():
                raise ValueError("Selected pilot report is missing")
            report = read_json(report_path.with_suffix(".json"))
            pair_path = report.get("pair_path", report.get("pair"))
            if not safe_path(ROOT, pair_path).is_dir():
                raise ValueError("Selected pilot evidence is missing")
            frozen_commit = report["frozen_commit"]
        row = deepcopy(entry)
        row.update(track=task["track"], abilities=task["abilities"],
                   user_request=task["agent_input"]["user_request"],
                   documents=len(corpus["documents"]),
                   pages=sum(len(d["pages"]) for d in corpus["documents"]),
                   lines=sum(len(p["lines"]) for d in corpus["documents"] for p in d["pages"]),
                   source_integrity="verified", language_structure="matched",
                   deterministic_checks=[c["id"] for c in checks if c["method"] == "deterministic"],
                   reviewed_checks=[c["id"] for c in checks if c["method"] == "rubric"],
                   limits=task["protocol"]["limits"], pair_path=pair_path,
                   frozen_commit=frozen_commit, human_review=entry.get("human_review", "pending"))
        rows.append(row)
    return {"kind": "construction_and_software_audit_not_human_review",
            "tasks": rows, "task_count": len(rows), "model_API_calls": 0,
            "human_reviews_performed": 0}


def render_index(result):
    lines = ["# Government tasks", "",
             "Generated from the [scenario manifest](../../domains/government/scenarios/manifest.json) and actual task/source files by `python scripts/audit_government_tasks.py --write-index`.", "",
             "Every task is an executable development draft. Source/Arabic review, semantic grading and admission remain pending. Start with the package for the task itself; use the selected pilot for the exact frozen model input/output and blank run reviews.", "",
             "| Task | Family | Sources (documents / pages) | Automatic / reviewed checks | Selected pilot |",
             "|---|---|---:|---:|---|"]
    for row in result["tasks"]:
        pilot = (f"[Outputs and reviews](../../{row['pilot_report_ref']})"
                 if row.get("pilot_report_ref") else "Not run")
        lines.append(f"| {row['number']}. [{row['title']}](../../{row['path']}/README.md) | {row['family_id']} | {row['documents']} / {row['pages']} | {len(row['deterministic_checks'])} / {len(row['reviewed_checks'])} | {pilot} |")
    lines += ["", "Families: F01 source inquiry; F02 consequential scope correction; F03 local packet preparation; F05 numerical consistency; F06 local recovery. F04 cross-authority preparation is not implemented. Task 1 is a baseline, not an admitted complex-core sample.", "",
              "Task 5's selected pair ended at the declared response-length limit; its full rejected outputs are retained. Task 7's original citation-parser failure and the [separate corrected-checker result](amman_citation_reevaluation.md) both remain visible.", "",
              "## Inspect a task", "",
              "The following links are **reviewer material**, not a payload to send wholesale to an evaluated model. `task.json` includes private events and checks; the runtime exposes only its public projection.", ""]
    for row in result["tasks"]:
        p = "../../" + row["path"]
        pilot_note = (f"[Selected model outputs](../../{row['pilot_report_ref']}) retain their own frozen inputs and grading code. Use each run’s captured files, including earlier results linked by a follow-up report."
                      if row.get("pilot_report_ref") else "No selected API pilot. Task construction and software validation do not require a model call.")
        lines += [f"### {row['number']}. {row['title']}", "", f"`{row['task_id']}` · `{row['track']}` · source lines: {row['lines']}", "",
                  "**Arabic request:** " + row["user_request"], "",
                  f"[Task definition]({p}/task.json) · [Full source text]({p}/full_sources.json) · [Provenance/originals]({p}/source_notes.json) · " +
                  ("[Arabic tools](../../domains/government/shared/workspace_tools.ar.json) · [English tools](../../domains/government/shared/workspace_tools.json)" if row.get('runtime_profile') == 'document_workspace' else f"[Arabic tools]({p}/tools.ar.json) · [English tools]({p}/tools.json)"), "",
                  f"[Evaluation protocol](../../{row['evaluation_protocol_ref']}) · [Private criteria]({p}/reference.json) · [Reference example]({p}/reference_answer.md) · [Automatic checks]({p}/checks.py) · [Grader](../../{row['grader_ref']}) · [Authored controls](../../{row['control_runner_ref']})", "",
                  "Automatic checks: " + ", ".join("`"+c+"`" for c in row["deterministic_checks"]) + ".", "",
                  "Reviewed checks: " + ", ".join("`"+c+"`" for c in row["reviewed_checks"]) + ". Shared Quality ratings are additional.", "",
                  pilot_note, ""]
    lines += ["[How evaluation works](evaluation.md) · [Human review workflow](human_review_guide.md) · [Ten-task review](review_10_tasks.md) · [Coverage matrix](coverage_matrix.md)", ""]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write a new machine-readable audit")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--write-index", action="store_true")
    action.add_argument("--check-index", action="store_true")
    args = parser.parse_args(argv)
    try:
        result = audit()
        rendered = render_index(result)
        if args.write_index:
            INDEX.write_text(rendered, encoding="utf-8")
        if args.check_index and INDEX.read_text(encoding="utf-8") != rendered:
            raise ValueError("Task index is stale; inspect the change then regenerate --write-index")
        if args.output:
            with args.output.open("x", encoding="utf-8") as stream:
                stream.write(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    except (OSError, ValueError, KeyError, RuntimeError) as exc:
        parser.error(str(exc))
    print(f"Verified {result['task_count']} government packages, full sources and matched interfaces; no model calls or human ratings.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
