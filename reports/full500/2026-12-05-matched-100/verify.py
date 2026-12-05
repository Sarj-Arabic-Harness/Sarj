"""Verify the published files and reproduce all four metrics tables offline."""

import csv
from collections import defaultdict
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
FANAR, QWEN = "Fanar-2-27B-Instruct", "Qwen3.8-27B"
BASIC, ARABIC = "Sarj basic runner", "Arabic-Harness"
DOMAINS = ("education", "healthcare", "islamic", "commercial", "government")
EXCLUDED = "excluded_infrastructure"
TOOL_FIELDS = ("args_valid", "dispatched", "invalid", "unassessable", "names_seen",
               "names_required", "values_matched", "values_required")
FAMILIES = ("consent_and_authorization", "correction_and_recovery")
QUALITY = ("evidence_fidelity", "essential_information", "clarity")
GROUP_ID = {FANAR: "QCRI/Fanar-2-27B-Instruct", QWEN: "Qwen/Qwen3.8-27B"}


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def read_csv(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def verify_hashes():
    files = set()
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = line.split(maxsplit=1)
        name = name.removeprefix("*")
        path = (ROOT / name).resolve()
        check(ROOT in path.parents and name not in files, f"Invalid manifest path: {name}")
        check(hashlib.sha256(path.read_bytes()).hexdigest() == digest, f"Hash mismatch: {name}")
        files.add(name)
    required = {"selection.csv", "per-trial.csv", "metrics.json", "Sarj-100-Fanar-Qwen-Metrics.xlsx",
                "Fanar-100-Judged-Results.csv", "Qwen-100-Judged-Results.csv", "judgment-items.csv",
                "provenance/fanar-strict-summary.json", "provenance/qwen-strict-summary.json"}
    check(required <= files, f"Missing manifest entries: {required - files}")


def task_index(rows):
    result = {r["study_index"]: r for r in rows}
    check(len(rows) == len(result) == 100, "Expected 100 distinct study IDs")
    return result


def verify_trial(row, task):
    model, runner = row["model"], row["runner"]
    check(runner in (BASIC, ARABIC) and model in GROUP_ID, "Unexpected model or runner")
    check(row["model_id"] == ("vllm/" if runner == BASIC else "") + GROUP_ID[model], "Model ID mismatch")
    check(all(row[k] == task[k] for k in ("hf_task_id", "old_public_task_id", "domain")), "Task ID mismatch")
    status = row["strict_outcome"]
    check(status in ("passed", "failed", EXCLUDED), f"Unexpected outcome: {status}")
    check((status == EXCLUDED) == (row["termination"] == "infrastructure_error"), "Exclusion mismatch")
    check(row["final_answer"] == str(row["termination"] == "final").lower(), "Final-answer flag mismatch")
    applicable = status != EXCLUDED and row["domain"] != "healthcare"
    check(row["quality_applicable"] == str(applicable).lower(), "Quality applicability mismatch")
    for key in QUALITY:
        check(row[key] in (("0", "1", "2") if applicable else ("",)), f"Invalid {key}")
    for key in FAMILIES:
        expected = (EXCLUDED,) if status == EXCLUDED else ("pass", "fail", "not_applicable")
        check(row[key] in expected, f"Invalid {key}")
    if status == EXCLUDED:
        check(all(row[k] == "" for k in TOOL_FIELDS), "Excluded trial has tool counts")
        return
    for k in TOOL_FIELDS:
        row[k] = int(row[k])
        check(row[k] >= 0, f"Negative {k}")
    check(row["dispatched"] == row["args_valid"] + row["invalid"] + row["unassessable"], "Call totals differ")
    check(row["names_seen"] <= row["names_required"] and row["values_matched"] <= row["values_required"],
          "Matched operations exceed reference counts")


def rate(num, den):
    return f"{num}/{den} ({num / den:.1%})" if den else "—"


def aggregate(rows):
    def passes(items):
        return sum(r["strict_outcome"] == "passed" for r in items)

    eligible = [r for r in rows if r["strict_outcome"] != EXCLUDED]
    strict = []
    for domain in DOMAINS:
        subset = [r for r in eligible if r["domain"] == domain]
        strict.append(f"{passes(subset)}/{len(subset)}")
    strict.extend((rate(passes(eligible), len(eligible)), len(rows) - len(eligible)))

    name_ref = [r for r in eligible if r["names_required"]]
    all_names = [r for r in name_ref if r["names_seen"] == r["names_required"]]
    value_ref = [r for r in eligible if r["values_required"]]
    tool = [rate(sum(r["args_valid"] for r in eligible), sum(r["dispatched"] for r in eligible)),
            rate(len(all_names), len(name_ref)),
            rate(sum(r["values_matched"] == r["values_required"] for r in value_ref), len(value_ref)),
            rate(passes(all_names), len(all_names))]

    families = [rate(sum(r[k] == "pass" for r in eligible),
                     sum(r[k] in ("pass", "fail") for r in eligible)) for k in FAMILIES]
    scored = [r for r in eligible if r["quality_applicable"] == "true"]
    final = [r for r in scored if r["final_answer"] == "true"]

    def mean(items, keys):
        return round(sum(int(r[k]) for r in items for k in keys) / len(items), 2)

    quality = [len(scored), *(mean(scored, [k]) for k in QUALITY),
               mean(scored, QUALITY), mean(final, QUALITY), len(final)]
    return strict, tool, families, quality


def verify_december_items(rows):
    trials = {r["run_id"]: r for r in rows if r["runner"] == ARABIC and r["strict_outcome"] != EXCLUDED}
    decisions = defaultdict(dict)
    for item in read_csv("judgment-items.csv"):
        run = item["run_id"]
        trial = trials[run]
        check((item["study_index"], item["model"]) == (trial["study_index"], trial["model"]), "Decision join mismatch")
        section, key, value = item["section"], item["item"], item["effective"]
        check((section, key) not in decisions[run], "Duplicate decision")
        if section == "quality":
            check(key in QUALITY and value == trial[key] and value in ("0", "1", "2"), "Quality score mismatch")
        else:
            check(section == "checks" and value in ("pass", "fail"), "Unknown required check decision")
        decisions[run][section, key] = value

    check(decisions.keys() == trials.keys(), "Missing December decisions")
    for run, trial in trials.items():
        checks = [v for (section, key), v in decisions[run].items() if section == "checks"]
        check(bool(checks) and (trial["strict_outcome"] == "passed") == all(v == "pass" for v in checks),
              "Check decisions disagree with strict outcome")
        expected = set(QUALITY) if trial["quality_applicable"] == "true" else set()
        check({key for section, key in decisions[run] if section == "quality"} == expected, "Missing quality decision")


def main():
    verify_hashes()
    tasks = task_index(read_csv("selection.csv"))
    for k in ("hf_task_id", "old_public_task_id"):
        check(len({r[k] for r in tasks.values()}) == 100, f"Non-unique {k} in cohort")
    check(all((t["fanar_2_27b"], t["qwen3_8_27b"], t["qwen4_max"], t["gpt_6_1_sol"]) ==
              ("failed", "failed", "passed", "passed") for t in tasks.values()), "Invalid selection")
    rows = read_csv("per-trial.csv")
    check(len(rows) == len({r["run_id"] for r in rows}) == 400, "Expected 400 distinct runs")
    groups = defaultdict(list)
    for row in rows:
        verify_trial(row, tasks[row["study_index"]])
        groups[row["model"], row["runner"]].append(row)

    verify_december_items(rows)
    judged = {}
    for model, short in ((FANAR, "Fanar"), (QWEN, "Qwen")):
        judged[model] = task_index(read_csv(f"{short}-100-Judged-Results.csv"))
        for runner in (BASIC, ARABIC):
            trials = task_index(groups[model, runner])
            check(trials.keys() == tasks.keys() == judged[model].keys(), "Study assignment mismatch")
            for index, trial in trials.items():
                verdict = judged[model][index]
                if runner == BASIC:
                    field = f"november_{short.lower()}_strict"
                else:
                    field = "december_strict_outcome" if model == FANAR else "december_qwen_strict"
                    check(all(verdict[k] == trial[k] for k in (
                        "hf_task_id", "old_public_task_id", "domain", "run_id", "termination")), "Judge join mismatch")
                check(verdict[field] == trial["strict_outcome"], "Strict verdict mismatch")
        check(all(judged[model][i]["runner_pack"] == tasks[i]["runner_pack"] for i in tasks),
              "Source task pack mismatch")
    check(all(judged[QWEN][i]["december_fanar_strict"] == judged[FANAR][i]["december_strict_outcome"]
              for i in tasks), "Cross-model comparison mismatch")

    tables = json.loads((ROOT / "metrics.json").read_text(encoding="utf-8"))["tables"]
    check(len(tables) == 4, "Expected four metric tables")
    for table_index, table in enumerate(tables):
        published = {(r[0], r[1]): r[2:] for r in table["rows"]}
        check(len(table["rows"]) == 4 and published.keys() == groups.keys(), "Missing model/runner comparison")
        for group, group_rows in groups.items():
            check(published[group] == aggregate(group_rows)[table_index], f"{table['title']}: {group}")
    print("Verified file hashes, 100 task identities, 400 unique runs, 200 joined judge results, December check and quality decisions, and four metric tables.")


if __name__ == "__main__":
    main()
