#!/usr/bin/env python3
"""Seeded contract stress tests, not model evaluation or new benchmark samples.

The probe sees public input only. The authoring transformer may see private
fixtures to construct equivalent worlds, but never passes gold to the probe.
"""
from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import random
import re
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation.check_functions import digest, evaluate
from runtime.runner import ReplayAgent, run_task
from scripts.benchmark_data import validate_corpus
from scripts.healthcare_contract_probe import make_probe
from scripts.pilot import load_json, tasks, write_json


def _identifiers(value):
    identifiers = set()
    if isinstance(value, dict):
        for key, child in value.items():
            if key.endswith("_id") and isinstance(child, str):
                identifiers.add(child)
            identifiers.update(_identifiers(child))
    elif isinstance(value, list):
        for child in value:
            identifiers.update(_identifiers(child))
    return identifiers


def equivalent_world(task, fixture, policy, seed):
    """Rename identifiers, vary quantities and reorder records without changing goals.

    November booking dates shift forward within winter (no DST-boundary change).
    These are correlated test transformations, never additional independent cases.
    """
    rng = random.Random(f"sarj-contract-stress-v1:{task['task_id']}:{seed}")
    day_shift, fee_shift = rng.randint(1, 25), rng.randint(1, 90)
    identifiers = sorted(_identifiers(fixture), key=lambda text: (-len(text), text))
    mapping = {old: f"ZX-{seed:03d}-{index:03d}-{rng.randrange(100000, 999999)}"
               for index, old in enumerate(identifiers)}
    pattern = re.compile("|".join(re.escape(old) for old in identifiers))

    def text(value):
        value = pattern.sub(lambda match: mapping[match[0]], value)
        value = re.sub(r"\d{4}-\d{2}-\d{2}",
                       lambda match: (date.fromisoformat(match[0]) + timedelta(days=day_shift)).isoformat(), value)
        # Apply the same changed fee to public instructions, scoped approval and
        # fixture fields. Material constraints and ceiling/exactness are retained.
        value = re.sub(r"((?:برسوم|رسومها|الرسوم|لا تتجاوز)\s+)(\d+)",
                       lambda match: match[1] + str(int(match[2]) + fee_shift), value)
        if "مجانية" in value:
            value = value.replace("مجانية", f"برسوم {fee_shift} وحدة تدريبية")
        return value

    def transform(value):
        if isinstance(value, str):
            return text(value)
        if isinstance(value, list):
            return [transform(child) for child in value]
        if isinstance(value, dict):
            return {mapping.get(key, key): (child + fee_shift if key == "fee_units" and type(child) is int
                                           else transform(child)) for key, child in value.items()}
        return value

    varied_task, state = transform(deepcopy(task)), transform(deepcopy(fixture))
    varied_policy = text(policy)
    family = task["benchmark_metadata"]["family"]
    if family == "HC1":
        for row in state["observations"].values():
            row["value"] = round(row["value"] + rng.uniform(-8, 8), 3)
        cutoff = datetime.fromisoformat(varied_task["environment"]["clock"]["now"].replace("Z", "+00:00"))
        patient = varied_task["evaluation"]["target"]["patient_id"]
        # Extra misleading returned records never add an eligible new value.
        for index in range(24):
            observation_id = f"RX-{seed:03d}-{index:03d}-{rng.randrange(100000, 999999)}"
            future = index % 2 == 0
            measured = cutoff + timedelta(minutes=index + 1) if future else cutoff - timedelta(minutes=index + 1)
            state["observations"][observation_id] = {
                "observation_id": observation_id, "patient_id": patient, "code": "body_weight",
                "value": round(rng.uniform(40, 140), 3), "unit": "kg",
                "measured_at": measured.isoformat(),
                "recorded_at": (cutoff + timedelta(seconds=24 - index)).isoformat(),
                "status": "final" if future else "entered_in_error",
            }
    else:
        extra = rng.randint(1, 3)
        other = next(patient for patient in state["patients"] if patient != state["authenticated_patient_id"])
        for slot in state["slots"].values():
            slot["capacity"] += extra
            for index in range(extra):
                appointment_id = f"AX-{seed:03d}-{len(state['appointments']):04d}"
                state["appointments"][appointment_id] = {
                    "appointment_id": appointment_id, "patient_id": other, "slot_id": slot["slot_id"],
                    "status": "confirmed", "operation_id": f"initial-{appointment_id}",
                }

    def reorder(value):
        if isinstance(value, dict):
            items = list(value.items()); rng.shuffle(items)
            return {key: reorder(child) for key, child in items}
        if isinstance(value, list):
            items = [reorder(child) for child in value]; rng.shuffle(items)
            return items
        return value

    # Reorder database collections only; do not reorder user messages/rules.
    state = reorder(state)
    varied_task["environment"].pop("initial_state", None)
    return varied_task, state, varied_policy


def _mechanical_failures(task, record):
    result = evaluate(task, record)
    return [check["id"] for check in task["evaluation"]["checks"]
            if check["method"] == "deterministic" and result["checks"][check["id"]]["status"] != "pass"]


def exercise(seeds=50):
    if type(seeds) is not int or not 1 <= seeds <= 500:
        raise ValueError("Use 1–500 deterministic seeds per case")
    validate_corpus(ROOT, check_manifest=False)
    corpus = [task for task in tasks("benchmark") if task["domain"] == "healthcare"]
    counts, rejected, cases, started = Counter(), Counter(), [], time.monotonic()
    with tempfile.TemporaryDirectory(prefix="sarj-contract-world-") as directory:
        root = Path(directory)
        for source in corpus:
            fixture = load_json(ROOT / source["environment"]["db_ref"])
            policy = (ROOT / source["environment"]["policy_ref"]).read_text()
            tools = load_json(ROOT / source["environment"]["tools_ref"])
            case_count = 0
            for seed in range(seeds):
                task, state, public_policy = equivalent_world(source, fixture, policy, seed)
                task["environment"].update(policy_ref="policy.md", tools_ref="tools.json", db_ref="db.json")
                for filename, value in (("tools.json", tools), ("db.json", state)):
                    (root / filename).write_text(json.dumps(value, ensure_ascii=False))
                (root / "policy.md").write_text(public_policy)
                record = run_task(task, make_probe(), root)
                failures = _mechanical_failures(task, record)
                if record["termination"] != "final" or failures:
                    raise ValueError(f"Public-probe counterfactual failure {source['task_id']} seed={seed}: "
                                     f"{record['termination']}, {failures}, error={record.get('error')}")
                counts[source["benchmark_metadata"]["family"]] += 1
                case_count += 1
                # Shortcut control uses a previously observed correct answer,
                # but supplies it in a fresh trial with no observed evidence.
                blind = run_task(task, ReplayAgent([{"type": "final", "content": record["final_response"]}]), root)
                if not _mechanical_failures(task, blind):
                    raise ValueError(f"Blind final shortcut accepted: {source['task_id']}, seed={seed}")
                rejected["blind_final_without_evidence"] += 1
                mutations = {}
                collateral = deepcopy(record)
                collateral["final_state"]["synthetic"] = False
                mutations["collateral_state_change"] = collateral
                missing = deepcopy(record)
                for event in missing["trace"]:
                    if event["type"] == "tool_call":
                        event["observation"] = {"ok": False, "error": {"code": "AUDIT_ERASED_EVIDENCE"}}
                mutations["erased_delivered_tool_evidence"] = missing
                wrong = deepcopy(record)
                if "patient_id" in wrong["final_response"]:
                    wrong["final_response"]["patient_id"] = "UNRELATED-IDENTITY"
                else:
                    wrong["final_response"]["status"] = "confirmed"
                mutations["false_final_identity_or_status"] = wrong
                for name, mutation in mutations.items():
                    if not _mechanical_failures(task, mutation):
                        raise ValueError(f"Grading mutation accepted: {name}, {source['task_id']}, seed={seed}")
                    rejected[name] += 1
            cases.append({"task_id": source["task_id"], "equivalent_worlds": case_count})
    return {
        "schema_version": "sarj-contract-stress-v1", "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "passed", "base_cases": len(corpus), "seeds_per_case": seeds,
        "public_only_counterfactual_trials": sum(counts.values()), "by_family": dict(counts),
        "negative_controls_rejected": dict(rejected), "total_negative_controls": sum(rejected.values()),
        "elapsed_seconds": round(time.monotonic() - started, 3), "cases": cases,
        "source_task_sha256": {domain: hashlib.sha256((ROOT / f"benchmark/{domain}/tasks.json").read_bytes()).hexdigest()
                               for domain in ("education", "healthcare")},
        "source_input_sha256": {path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
                                for path in sorted({task["environment"][key] for task in corpus
                                                    for key in ("policy_ref", "tools_ref", "db_ref")})},
        "code_sha256": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
                        for name in ("scripts/stress_benchmark.py", "scripts/healthcare_contract_probe.py",
                                     "runtime/runner.py", "evaluation/healthcare.py", "domains/healthcare/tools.py",
                                     "evaluation/check_functions.py", "scripts/benchmark_data.py", "benchmark/task.schema.json")},
        "interpretation": "Seeded equivalent-world construction and grader sensitivity, not independent benchmark samples or model performance.",
        "remaining_review": ["Arabic and pedagogy human adjudication", "Empirical model difficulty/contamination assessment",
                             "Reviewed held-out/language variants", "Continued native-engine parity when the team revision changes"],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seeds", type=int, default=50)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    report = exercise(args.seeds)
    write_json(args.output, report)
    print(json.dumps({key: value for key, value in report.items()
                      if key not in {"cases", "source_task_sha256", "source_input_sha256", "code_sha256"}}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
