"""Check the published SARJ-500 comparison using only saved outcomes."""

import csv
import hashlib
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
BASELINE = HERE.parents[2] / "runs/offline-eval-combined-all-trials-20261126/reports/combined-strict/per-trial.csv"
PAIRS = HERE / "paired-trials.csv"
PAIRS_SHA256 = "74919430c8ca889798d2bf486ad393e5c45f51900b994c0ea1da4d9b316ac25c"
SOL = "GPT-6.1 Sol"
MODELS = {
    "openrouter/openai/gpt-6.1-sol": SOL,
    "openrouter/anthropic/claude-sonnet-5.5": "Claude Sonnet 5.5",
    "openrouter/qwen/qwen4-max": "Qwen4-Max",
}
REVIEWS = {
    "GOV-GI-SA-001-ar": "passed",
    "GOV-TA-LB-002-ar": "passed",
    "SARJ-ES2-MD-5000112-ar": "failed",
    "SARJ-ES2-MD-5000298-ar": "passed",
    "SARJ-ES2-MD-5000318-ar": "failed",
    "SARJ-ES2-MD-5000593-ar": "failed",
}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def main():
    check(hashlib.sha256(PAIRS.read_bytes()).hexdigest() == PAIRS_SHA256, "Paired CSV changed")
    baseline = {}
    for row in read_csv(BASELINE):
        if row["model"] in MODELS:
            key = MODELS[row["model"]], row["task_id"]
            check(key not in baseline, f"Duplicate basic runner trial {key}")
            baseline[key] = row["domain"], row["strict_outcome"]

    rows = read_csv(PAIRS)
    tasks = {row["public_task_id"] for row in rows}
    check(len(tasks) == 500 and len(rows) == len(baseline) == 1500, "Unexpected coverage")
    reviewed = {}
    for row in rows:
        model, task = row["model"], row["public_task_id"]
        default = row["default_strict"]
        initial = row["arabic_initial_strict"]
        review = row["gpt_5_4_mini_rejudgment"]
        check(baseline.pop((model, task), None) == (row["domain"], default),
              f"Missing, mismatched or duplicate pair {model} {task}")
        check({default, initial} <= {"passed", "failed"}, f"Unscored pair {model} {task}")
        if review:
            check(model == SOL and initial == "failed" and default == "passed",
                  f"Unexpected review {model} {task}")
            reviewed[task] = review
        check(row["arabic_final_strict"] == (review or initial), f"Wrong verdict {model} {task}")
    check(not baseline and reviewed == REVIEWS, "Missing pairs or incorrect Sol reviews")

    print("Model | Arabic initial | Arabic final | Basic runner | Difference")
    for model in [*MODELS.values(), "Overall"]:
        group = [row for row in rows if row["model"] == model or model == "Overall"]
        n = len(group)
        if model != "Overall":
            domains = Counter(row["domain"] for row in group)
            check(n == 500 and len(domains) == 5 and set(domains.values()) == {100},
                  f"Uneven task coverage for {model}")
        initial, final, basic = (
            sum(row[field] == "passed" for row in group)
            for field in ("arabic_initial_strict", "arabic_final_strict", "default_strict")
        )
        print(f"{model} | {initial}/{n} | {final}/{n} | {basic}/{n} | {(final-basic)*100/n:+.1f} pp")


if __name__ == "__main__":
    main()
