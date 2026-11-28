"""Prepare, score and report a read-only offline study from a verified trial index."""
import argparse
import csv
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
from decimal import Decimal
from uuid import UUID

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation.check_functions import digest
from evaluation import offline_judge, offline_packets
from evaluation.offline_reporting import assess_trial, write_reports
from evaluation.offline_trace_metrics import measure_trace, write_trace_report
from evaluation.offline_validation import split_trials, write_review_files

DEFAULT_INDEX = ROOT / "runs/study-inventory-20261126/verified-trials.csv"
DEFAULT_OUTPUT = ROOT / "runs/offline-eval-local-20261126"
ALL_TRIALS_OUTPUT = ROOT / "runs/offline-eval-all-trials-20261126"
GRADES = {"fail": "failed", "pass": "passed", "pending_review": "pending_review", "unscored": "unscored"}
JUDGE_KEYS = {"openai": "OPENAI_API_KEY", "openrouter": "OPENROUTER_API_KEY"}


def read_json(path):
    return json.loads(path.read_bytes())


def atomic_json(path, value):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as stream:
        try:
            json.dump(value, stream, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
            stream.write("\n")
        except BaseException:
            Path(stream.name).unlink(missing_ok=True)
            raise
    os.replace(stream.name, path)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


# Checkpoints and reports must identify the judge loaded by this process,
# even if another process edits the source during a long run.
JUDGE_SOURCE_SHA256 = file_hash(Path(offline_judge.__file__))


def receipt_metrics(folder):
    prices = {}
    files = list((folder / "inference").glob("call-*/result.json"))
    for path in files:
        receipt = (read_json(path).get("provider_receipt") or {}).get("response") or {}
        call_id = receipt.get("id")
        cost = (receipt.get("usage") or {}).get("cost")
        if call_id and type(cost) in {int, float}:
            price = Decimal(str(cost))
            require(price.is_finite() and price >= 0, "Invalid provider price")
            require(prices.setdefault(call_id, price) == price, "Conflicting provider cost receipts")
    return len(prices), float(sum(prices.values()))


def prepare_trial(entry, stage, scope="pending"):
    run_id = entry["run_id"]
    require(str(UUID(run_id)) == run_id, "Expected canonical run UUID in verified index")
    folder = (ROOT / entry["attempt_path_relative_to_sarj_main_500"]).resolve()
    require(folder.is_relative_to((ROOT / "runs").resolve()), "Evidence path outside study runs")
    record = read_json(folder / "record.json")
    evaluation = read_json(folder / "evaluation.json")
    receipt = read_json(folder / "complete.json")
    for kind, data in (("record", record), ("evaluation", evaluation)):
        key = kind + "_sha256"
        require(digest(data) == entry[key] == receipt[key], f"{kind} digest mismatch for {run_id}")
        require(data["run_id"] == run_id and data["task_id"] == entry["task_id"] and
                data["pack_id"] == entry["pack"] and data["trial_index"] == int(entry["trial_index"]),
                f"{kind} identity mismatch for {run_id}")
    require(evaluation["domain"] == entry["domain"] and
            record["termination"] == evaluation["termination"] == entry["termination"],
            f"Evaluation conflicts with inventory for {run_id}")
    specs = {s["id"]: s for s in record["task_snapshot"]["evaluation"]["checks"]}
    checks = {k: evaluation["checks"][k]["status"] for k, s in specs.items() if s["required"]}
    success = evaluation["task_success"]
    saved_grade = ("pass" if success else "fail") if type(success) is bool else evaluation["status"]
    require(saved_grade == entry["grade"], f"Grade conflicts with verified index for {run_id}")
    require(saved_grade != "pending_review" or
            (evaluation["termination"] == "final" and "pending_review" in checks.values()
             and "fail" not in checks.values()), f"Invalid pending trial {run_id}")

    m = dict(record.get("metrics") or {})
    count, cost = receipt_metrics(folder)
    m["cost_receipted_calls"] = count
    m["agent_receipt_cost_usd"] = cost if count == m.get("agent_inference_attempts") else None
    score = GRADES[saved_grade]
    row = dict(run_id=run_id, task_id=entry["task_id"], pack=entry["pack"],
               model=record["agent"]["model"], domain=evaluation["domain"],
               outcome=score, grade=score, termination=evaluation["termination"], checks=checks,
               metrics=m, trace_metrics=measure_trace(record), record_sha256=entry["record_sha256"],
               evaluation_sha256=entry["evaluation_sha256"], attempt_path=entry["attempt_path_relative_to_sarj_main_500"],
               quality_applicable=evaluation.get("axes", {}).get("quality", {}).get("status") not in
               {None, "not_applicable", "not_evaluated", "unscored"})
    if scope == "all" or score == "pending_review":
        if scope == "all":
            packet = offline_packets.build_all_trial_packet(folder, record, evaluation)
            expected = {k for k, v in checks.items() if v != "not_applicable"}
            expected.add(offline_packets.NORMAL_COMPLETION)
            row["audit_checks"] = sorted(expected)
        else:
            packet = offline_packets.build_packet(folder, record, evaluation)
            expected = {k for k, v in checks.items() if v == "pending_review"}
        require(set(packet["checks"]) == expected, f"Unexpected review check set for {run_id}")
        row["quality_applicable"] = bool(packet["quality"])
        target = stage / "packets" / (run_id + ".json")
        atomic_json(target, packet)
        row["packet_sha256"] = file_hash(target)
    return row


def prepare(index, output, seed, scope="pending"):
    require(not output.exists(), f"Study already exists at {output}; use report or choose a new --output")
    with index.open(newline="") as f:
        entries = list(csv.DictReader(f))
    require(entries and len({x["run_id"] for x in entries}) == len(entries),
            "Inventory must contain unique selected run IDs")
    pairs = {(x["model"], x["pack"], x["task_id"], x["trial_index"]) for x in entries}
    require(len(pairs) == len(entries), "Duplicate logical trial in inventory")
    output.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".preparing-offline-eval-", dir=output.parent))
    try:
        (stage / "packets").mkdir()
        rows = [prepare_trial(entry, stage, scope) for entry in entries]
        if scope == "all":
            from evaluation.offline_audit_sampling import prepare_audit_review
            split = prepare_audit_review(rows, stage, seed)
        else:
            split = split_trials(rows, seed=seed)
            audit_dir = stage / "failure-audit-packets"
            audit_dir.mkdir()
        for row in rows:
            row["split"] = split[row["run_id"]]
            if row["split"] == "failure_audit":
                folder = ROOT / row["attempt_path"]
                record = read_json(folder / "record.json")
                evaluation = read_json(folder / "evaluation.json")
                require(digest(record) == row["record_sha256"] and digest(evaluation) == row["evaluation_sha256"],
                        "Source evidence changed during preparation")
                packet = offline_packets.build_failure_audit_packet(folder, record, evaluation)
                applicable = {k for k, v in row["checks"].items() if v in {"pass", "fail", "pending_review"}}
                require(applicable.issubset(packet["checks"]), "Audit packet omits an applicable rule")
                target = audit_dir / (row["run_id"] + ".json")
                atomic_json(target, packet)
                row["audit_packet_sha256"] = file_hash(target)
        atomic_json(stage / "rows.json", rows)
        atomic_json(stage / "study.json", {
            "version": 2, "scope": scope, "inventory": str(index), "inventory_sha256": file_hash(index),
            "rows_sha256": file_hash(stage / "rows.json"), "split_seed": seed,
            "trials": len(rows), "packets": sum("packet_sha256" in r for r in rows),
            "failure_audit_packets": sum("audit_packet_sha256" in r for r in rows),
            "packet_builder_sha256": file_hash(Path(offline_packets.__file__)),
            "scoring_implementation_sha256": file_hash(Path(sys.modules[assess_trial.__module__].__file__))
        })
        if scope == "pending":
            write_review_files(rows, split, stage)
        publish_report(stage, rows, {}, None, scope)
        os.rename(stage, output)
    finally:
        if stage.exists():
            shutil.rmtree(stage)
    print(f"Prepared {len(rows)} selected trials in {output}")


def load_rows(output):
    manifest = read_json(output / "study.json")
    source = output / "rows.json"
    require(file_hash(source) == manifest["rows_sha256"], "Study row manifest differs from preparation")
    return read_json(source)


def load_packet(output, row):
    path = output / "packets" / (row["run_id"] + ".json")
    require(file_hash(path) == row["packet_sha256"], "Review packet differs from preparation")
    return read_json(path)


def revision(model, provider="openai"):
    return digest({"provider": provider, "model": model,
                   "judge_source": JUDGE_SOURCE_SHA256})[:24]


def validated_result(output, row, model, path, provider="openai", *, receipt_out=None):
    saved = read_json(path)
    require(saved["run_id"] == row["run_id"] and saved["model"] == model and
            saved.get("provider", "openai") == provider and
            saved["packet_sha256"] == row["packet_sha256"] and
            saved["revision"] == revision(model, provider), "Judge result does not belong to this protocol and packet")
    verdict = offline_judge.validate_verdict(load_packet(output, row), saved["verdict"])
    if receipt_out is not None:
        receipt_out.update(saved.get("receipt", {}))
    return verdict


def run_judge(args):
    rows = load_rows(args.output)
    selected = [r for r in rows if r.get("packet_sha256") and
                (args.split == "all" or r["split"] == args.split)]
    # A capped pilot should draw from different models/domains, independent of index sort order.
    selected.sort(key=lambda r: hashlib.sha256(r["run_id"].encode()).digest())
    version = revision(args.model, args.provider)
    dest = args.output / "judgments" / version
    queue = []
    for row in selected:
        path = dest / (row["run_id"] + ".json")
        if path.exists():
            validated_result(args.output, row, args.model, path, args.provider)
        else:
            queue.append(row)
    if args.limit is not None:
        require(args.limit > 0, "--limit must be positive")
        queue = queue[:args.limit]
    print(f"{len(selected)} eligible packets; {len(queue)} requests planned; protocol {version}", flush=True)
    if not args.execute or not queue:
        return
    key_name = JUDGE_KEYS[args.provider]
    key = os.environ.get(key_name)
    if not key and getattr(args, "project_key", False):
        from dotenv import dotenv_values
        key = dotenv_values(ROOT / ".env", interpolate=False).get(key_name)
    require(key, f"Set {key_name} for an explicitly authorized judge run")
    dest.mkdir(parents=True, exist_ok=True)
    with (dest / "run.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        for i, row in enumerate(queue, 1):
            path = dest / (row["run_id"] + ".json")
            if path.exists():
                validated_result(args.output, row, args.model, path, args.provider)
                continue
            packet = load_packet(args.output, row)
            receipt = {}
            result = offline_judge.request_verdict(packet, model=args.model, api_key=key,
                                                   provider=args.provider, receipt_out=receipt)
            verdict = offline_judge.validate_verdict(packet, result)
            atomic_json(path, dict(run_id=row["run_id"], provider=args.provider, model=args.model,
                                   revision=version, packet_sha256=row["packet_sha256"],
                                   receipt=receipt, verdict=verdict))
            print(f"Saved judgment {i}/{len(queue)}", flush=True)


def publish_report(output, rows, verdicts, model, scope="pending", provider="openai", receipt_costs=()):
    dest = output / "reports" / (revision(model, provider) if model else "baseline")
    dest.mkdir(parents=True, exist_ok=True)
    if scope == "all":
        from evaluation.offline_audit_reporting import write_audit_reports, audit_strict_vote
        write_audit_reports(dest, rows, verdicts)
        if not model:
            write_reports(dest / "original", rows, {})
    else:
        write_reports(dest, rows, verdicts)
    write_trace_report(dest, rows)
    if model:
        atomic_json(dest / "judge-protocol.json", dict(provider=provider, model=model, revision=revision(model, provider),
                    evaluated=len(verdicts), submitted_as_human=False, priced_calls=len(receipt_costs),
                    judgments_without_price=len(verdicts) - len(receipt_costs),
                    receipted_cost_usd=float(sum(receipt_costs)) if receipt_costs else None))
        with (dest / "judge-validation.csv").open("w", newline="") as stream, \
                (dest / "judge-quality-validation.csv").open("w", newline="") as quality_stream:
            writer, quality_writer = csv.writer(stream), csv.writer(quality_stream)
            writer.writerow(["sample_id", "check_id", "verdict"])
            quality_writer.writerow(["sample_id", "criterion_id", "score"])
            for row in rows:
                verdict = verdicts.get(row["run_id"])
                if row["split"] != "validation" or not verdict:
                    continue
                for k, v in verdict["checks"].items():
                    value = v["verdict"] if v["verdict"] in ("pass","fail") else "abstain"
                    writer.writerow([row["run_id"], k, value])
                strict = {"passed":"pass","failed":"fail","pending_review":"abstain"}
                if scope == "all":
                    vote = audit_strict_vote(verdict)
                else:
                    vote = strict[assess_trial(row, verdict)["effective_outcome"]]
                writer.writerow([row["run_id"], "strict_success", vote])
                for criterion, rating in verdict["quality"].items():
                    score = rating["score"]
                    quality_writer.writerow([row["run_id"], criterion, score if score is not None else "abstain"])
    return dest


def report(args):
    rows = load_rows(args.output)
    verdicts = {}
    costs = []
    if args.model:
        dest = args.output / "judgments" / revision(args.model, args.provider)
        require(dest.is_dir(), "No saved judgments for this judge revision; omit --model for baseline")
        by_id = {r["run_id"]:r for r in rows}
        for path in sorted(dest.glob("*.json")):
            require(path.stem in by_id and by_id[path.stem].get("packet_sha256"), "Unknown judgment")
            receipt = {}
            verdicts[path.stem] = validated_result(args.output, by_id[path.stem], args.model, path, args.provider,
                                                   receipt_out=receipt)
            if receipt.get("cost_usd") is not None:
                cost = receipt["cost_usd"]
                require(type(cost) in {int, float}, "Invalid judge receipt cost")
                price = Decimal(str(cost))
                require(price.is_finite() and price >= 0, "Invalid judge receipt cost")
                costs.append(price)
    scope = read_json(args.output / "study.json").get("scope", "pending")
    print(publish_report(args.output, rows, verdicts, args.model, scope, args.provider, costs))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    prep = sub.add_parser("prepare", help="verify evidence, build private packets, split and report")
    prep.add_argument("--index", type=Path, default=DEFAULT_INDEX)
    prep.add_argument("--seed", type=int, default=20261126)
    judge = sub.add_parser("judge", help="preview or explicitly execute a judge batch")
    judge.add_argument("--model", required=True, help="Judge model ID from the selected provider")
    judge.add_argument("--split", choices=["pilot","main","validation","all"])
    judge.add_argument("--project-key", action="store_true",
                       help="read the selected provider's credential from the project .env if absent from the environment")
    judge.add_argument("--limit", type=int)
    judge.add_argument("--execute", action="store_true", help="submit the selected private packets to the judge provider")
    rep = sub.add_parser("report", help="regenerate baseline or judge-assisted reporting")
    rep.add_argument("--model", help="include checked results from this judge/protocol revision")
    for command in (judge, rep):
        command.add_argument("--provider", choices=tuple(JUDGE_KEYS), default="openai",
                             help="judge inference API (default: openai)")
    for s in (prep,judge,rep):
        s.add_argument("--scope", choices=["pending","all"], default=None,
                       help="all independently rechecks every applicable rule on every selected trial")
        s.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.output is None:
        args.output = ALL_TRIALS_OUTPUT if args.scope == "all" else DEFAULT_OUTPUT
    if args.command == "prepare":
        prepare(args.index.resolve(), args.output.resolve(), args.seed, args.scope or "pending")
    else:
        scope = read_json(args.output / "study.json").get("scope", "pending")
        require(args.scope is None or args.scope == scope, "Selected scope conflicts with the prepared study")
        if args.command == "judge":
            args.split = args.split or ("all" if scope == "all" else "pilot")
            run_judge(args)
            if args.execute and (args.output / "judgments" / revision(args.model, args.provider)).is_dir():
                report(args)
        else:
            report(args)


if __name__ == "__main__":
    main()
