"""Join offline Sarj task outcomes, structural call matches, and dispatch diagnostics."""

import argparse
import csv
import json
from pathlib import Path


DEFAULT_STUDY = (
    Path(__file__).resolve().parents[1] / "runs/offline-eval-combined-all-trials-20261126"
)
REFERENCE_PACKS = {
    "gold-reference": {"sarj-curation190-ar", "sarj-pilot-native-ar"},
    "government-reference": {"government-100-tools-ar"},
    "government-procedures-reference": {"government-100-tools-ar"},
    "core-reference": {"sarj-full500-core-ar"},
}

DISPLAY_NAMES = {
    "openrouter/anthropic/claude-sonnet-5.5": "Claude Sonnet 5.5",
    "openrouter/openai/gpt-6.1-sol": "GPT-6.1 Sol",
    "openrouter/qwen/qwen4-max": "Qwen4 Max",
    "vllm/IFM/K2-Horizon-7B": "K2-Horizon-7B",
    "vllm/QCRI/Fanar-2-27B-Instruct": "Fanar-2-27B-Instruct",
    "vllm/Qwen/Qwen3.8-27B": "Qwen3.8-27B",
    "vllm/inception42/Jais-3-32B": "Jais-3-32B",
    "all": "All models",
}


def indexed_csv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    indexed = {row["run_id"]: row for row in rows}
    if len(indexed) != len(rows):
        raise ValueError(f"Duplicate trial in {path}")
    return indexed


def reference_groups(reports, roster, metric, numerator):
    references = {}
    for module, packs in REFERENCE_PACKS.items():
        rows = indexed_csv(reports / "tool-calling" / module / f"{metric}.csv")
        for run_id, row in rows.items():
            trial = roster[run_id]
            total, matched = int(row["required_groups"]), int(row[numerator])
            if (run_id in references or trial["pack"] not in packs
                    or trial["strict_outcome"] == "excluded_infrastructure"
                    or not (total > 0 and 0 <= matched <= total)):
                raise ValueError(f"Inconsistent {module} reference counts")
            references[run_id] = (matched, total)
    return references


def fully_covered_tasks(roster, references, models):
    covered = {}
    model_set = set(models)
    for run_id in references:
        trial = roster[run_id]
        covered.setdefault(trial["task_id"], set()).add(trial["model"])
    return {task for task, observed in covered.items() if observed == model_set}


def tally(trial_ids, roster, diagnostics, selection, bindings):
    eligible = [i for i in trial_ids if roster[i]["strict_outcome"] != "excluded_infrastructure"]
    cells = {
        "assigned": len(trial_ids),
        "eligible": len(eligible),
        "excluded_infrastructure": len(trial_ids) - len(eligible),
        "task_passed": sum(roster[i]["strict_outcome"] == "passed" for i in eligible),
        "task_failed": sum(roster[i]["strict_outcome"] == "failed" for i in eligible),
    }
    if cells["task_passed"] + cells["task_failed"] != cells["eligible"]:
        raise ValueError("Unresolved eligible outcome")
    for name, refs in [("tool_names", selection), ("tool_names_and_values", bindings)]:
        pairs = [refs[i] for i in eligible if i in refs]
        cells[f"{name}_trials_matched"] = sum(matched == total for matched, total in pairs)
        cells[f"{name}_trials_covered"] = len(pairs)
        cells[f"{name}_groups_matched"] = sum(matched for matched, _ in pairs)
        cells[f"{name}_groups_covered"] = sum(total for _, total in pairs)
        cells[f"{name}_miss_on_strict_pass"] = sum(
            roster[i]["strict_outcome"] == "passed" and refs[i][0] != refs[i][1]
            for i in eligible if i in refs
        )
    for field in ("nonempty_ordered_trace", "empty_trace_verified_zero",
                  "zero_dispatched_calls", "dispatched", "offered", "args_valid", "args_invalid",
                  "args_unassessable", "normal_return", "error_return", "unknown_return"):
        cells[field] = sum(int(diagnostics[i][field]) for i in eligible)
    return cells


def format_rate(passed, total):
    if total == 0:
        return "—"
    return f"{passed:,}/{total:,} ({100 * passed / total:.1f}%)"


def write_overview(reports, summaries, roster, selection, bindings):
    overall = summaries[-1]
    protocol = json.loads((reports / "semantic-human-validation/summary.json").read_text())
    with (reports / "tool-calling/core-reference/by-model.csv").open() as stream:
        core = list(csv.DictReader(stream))
    full_argument_rate = format_rate(sum(int(row["complete_reference_matched"]) for row in core),
                                     sum(int(row["complete_reference_groups"]) for row in core))
    partial_argument_rate = format_rate(sum(int(row["partial_reference_matched"]) for row in core),
                                        sum(int(row["partial_reference_groups"]) for row in core))
    semantic_trials = sum(r["semantic_routed"] == "True" for r in roster.values())
    lines = [
        "# Seven-model Sarj evaluation",
        "",
        f"Of {overall['assigned']:,} assigned trials, {overall['eligible']:,} were eligible, "
        f"{overall['task_passed']:,} passed every required check and completed normally, "
        f"and {overall['task_failed']:,} failed. The remaining "
        f"{overall['excluded_infrastructure']} ended with infrastructure errors.",
        "",
        f"{semantic_trials:,} eligible trials included semantic criteria. Each semantic score "
        f"identifies its source as GPT-5.4 mini or AI-assisted review. The remaining "
        f"{overall['eligible'] - semantic_trials:,} were graded using deferred criteria. "
        "Original grades and judge records are kept with their provenance.",
        "",
        "| Model | Strict task success | All required tool names called | All tool-and-value requirements matched | Recorded calls with valid arguments | Trials with zero recorded calls |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for row in summaries:
        cells = [
            DISPLAY_NAMES.get(row["model"], row["model"]),
            format_rate(row["task_passed"], row["eligible"]),
            format_rate(row["tool_names_trials_matched"], row["tool_names_trials_covered"]),
            format_rate(row["tool_names_and_values_trials_matched"],
                        row["tool_names_and_values_trials_covered"]),
            format_rate(row["args_valid"], row["dispatched"]),
            f"{row['zero_dispatched_calls']:,}",
        ]
        lines.append("| " + " | ".join(cells) + " |")
    lines.extend([
        "",
        "## Reading the tool scores",
        "",
        "The first two tool columns count trials. A trial passes the name check when its trace "
        "contains every supported operation required by its task. Where the rubric permits a choice, "
        "any permitted function can meet that requirement. A trial passes the value check when it "
        "contains a call matching the tool and the specified argument constraints for every group "
        "with a positive, value-bearing reference. A name-only requirement contributes to the "
        "name column. A missing required call is a miss. Extra calls "
        "do not automatically make a trial fail these two checks. Unspecified arguments and steps "
        "have no gold label in these columns.",
        "",
        "Sarj stores function names and arguments as structured data. They can be matched directly. "
        "For example, when an education task requires a verification read, the returned artifact "
        "identifier tells us which object the later read should retrieve. Passing a different "
        "identifier of the same type can satisfy the function schema and still miss that reference.",
        "",
        "BFCL compares parsed function names and permitted argument values in its single-turn AST "
        "evaluation. For multi-turn tasks it also checks state and required execution paths. The "
        "scores here use Sarj’s own task references and saved trajectories. "
        "[BFCL paper](https://proceedings.mlr.press/v267/patil25a.html) · "
        "[BFCL multi-turn evaluation](https://gorilla.cs.berkeley.edu/blogs/13_bfcl_v3_multi_turn.html)",
        "",
        "In education and healthcare, the tool and argument values matched for "
        f"{full_argument_rate} required operations with a complete argument reference. "
        f"The corresponding rate for operations with partially specified arguments was {partial_argument_rate}. "
        "[Education and healthcare reference counts](tool-calling/core-reference/by-model.csv) · "
        "[Commercial and Islamic matching rules](tool-calling/gold-reference/method.md) · "
        "[Government workspace rules](tool-calling/government-reference/method.json) · "
        "[Government procedure rules](tool-calling/government-procedures-reference/summary.json)",
        "",
        "| Domain | Eligible trials | With required-name references | With required-value references |",
        "|---|---:|---:|---:|",
    ])
    for domain in sorted({r["domain"] for r in roster.values()}):
        ids = {i for i, r in roster.items()
               if r["domain"] == domain and r["strict_outcome"] != "excluded_infrastructure"}
        lines.append(f"| {domain.title()} | {len(ids):,} | {len(ids & selection.keys()):,} | "
                     f"{len(ids & bindings.keys()):,} |")
    lines.extend([
        "",
        f"The traces contain {overall['dispatched']:,} recorded business-tool attempts. "
        f"{overall['args_invalid']:,} had schema-invalid arguments. "
        f"{overall['error_return']:,} returned an error and {overall['normal_return']:,} returned "
        f"normally. Error returns include budget refusals before the tool handler ran. "
        f"The {overall['zero_dispatched_calls']:,} trials with zero recorded calls contribute "
        "to trial-level metrics whenever their rubric requires an operation. Adapter rejections "
        "before a business-tool attempt are tracked separately. "
        f"{overall['empty_trace_verified_zero']} records had empty event lists and a native counter "
        "confirming zero business-tool attempts. The local cohort has per-turn tool declarations. "
        "The second cohort uses the catalogue matched to the same benchmark task and checked against "
        "its execution revision.",
        "",
        "[Per-model counts](tool-calling/by-model-combined.csv) · "
        "[Dispatch and terminal diagnostics](tool-calling/trace-diagnostics/by-model.csv) · "
        "[Task outcomes and common-task comparison](combined-strict/per-model.csv) · "
        "[Strict grading rules](combined-strict/README.md)",
        "",
        "For comparisons on identical task sets, the per-model CSV files also give matched-set counts. "
        "Their shared-set columns use only tasks with coverage for all seven models on that metric.",
        "",
        "## Human validation",
        "",
        f"The blinded sample contains {protocol['sampled_items']} semantic judgments from "
        f"{protocol['sampled_trials']} trials across the seven models. It includes original GPT-5.4 "
        "mini judgments and AI-assisted reviews. Two Arabic-speaking reviewers can score the "
        "packets independently. The analyst can then measure agreement and route disagreements "
        "for adjudication. Human agreement requires completed reviewer forms.",
        "",
        " · ".join(f"[{label}]({path})" for label, path in (
            ("Reviewer A", "semantic-human-validation/reviewer-A.zip"),
            ("Reviewer B", "semantic-human-validation/reviewer-B.zip"),
            ("Analyst instructions", "semantic-human-validation/README.md"),
        ) if (reports / path).is_file()),
        "",
        "Three additional evidence-fidelity ratings received conflicting scores in earlier reviews. "
        "They have separate blinded packets and contribute no weight to the validation sample.",
        ("[Targeted review instructions](targeted-fidelity-validation/README.md)"
         if (reports / "targeted-fidelity-validation/README.md").is_file() else ""),
        "",
    ])
    (reports / "Seven-model-results.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study", type=Path, default=DEFAULT_STUDY)
    args = parser.parse_args()
    reports = args.study / "reports"
    roster = indexed_csv(reports / "combined-strict/per-trial.csv")
    traces = indexed_csv(reports / "tool-calling/trace-diagnostics/by-trial.csv")
    if roster.keys() != traces.keys():
        raise ValueError("The dispatch records and strict outcome roster differ")
    for i, trial in roster.items():
        if (trial["model"] != traces[i]["model"] or
                (trial["strict_outcome"] == "excluded_infrastructure") != bool(int(traces[i]["excluded"]))):
            raise ValueError("The dispatch records and strict outcome roster disagree on eligibility or model")
    selection = reference_groups(reports, roster, "selection", "observed_groups")
    bindings = reference_groups(reports, roster, "binding", "matched_groups")
    models = sorted({r["model"] for r in roster.values()})
    shared_selection = fully_covered_tasks(roster, selection, models)
    shared_bindings = fully_covered_tasks(roster, bindings, models)
    summaries = []
    for model in [*models, "all"]:
        ids = [i for i, r in roster.items() if model == "all" or r["model"] == model]
        counts = tally(ids, roster, traces, selection, bindings)
        for key, refs, tasks in (("tool_names", selection, shared_selection),
                                 ("tool_names_and_values", bindings, shared_bindings)):
            pairs = [refs[i] for i in ids if roster[i]["task_id"] in tasks]
            counts[f"{key}_shared_set_matched"] = sum(m == n for m, n in pairs)
            counts[f"{key}_shared_set_covered"] = len(pairs)
        summaries.append({"model": model, **counts})
    summaries.sort(key=lambda s: (s["model"] == "all", -s["task_passed"] / s["eligible"]))
    path = reports / "tool-calling/by-model-combined.csv"
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=summaries[0].keys())
        writer.writeheader()
        writer.writerows(summaries)
    write_overview(reports, summaries, roster, selection, bindings)
    print(path)


if __name__ == "__main__":
    main()
