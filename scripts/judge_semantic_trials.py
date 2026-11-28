"""Judge only the semantic items in the combined Sarj study."""

import argparse
from collections import Counter, defaultdict
from contextlib import nullcontext
from datetime import datetime, timezone
from decimal import Decimal
import fcntl
import hashlib
import json
from pathlib import Path
import re
import socket
import sys
import uuid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation import offline_judge, offline_semantic_review, offline_semantic_scope
from evaluation.offline_billing_transport import (
    AmbiguousSubmissionError, AmbiguousSubmissionTimeout, TransientConnectionError,
)
from evaluation.offline_rejected_receipts import rejected_costs
from scripts import evaluate_saved_trials as study, judge_mini_with_fallback as worker


# Keep raw semantic reviews separate from all-rule reviews and from released grades.
PROTOCOL = {
    "campaign": "semantic-items-v1",
    "models": dict(worker.MODELS),
    "judge_sha256": study.JUDGE_SOURCE_SHA256,
    "scope_sha256": study.file_hash(Path(offline_semantic_scope.__file__)),
}
REVIEW_FLAGS_SHA256 = study.file_hash(Path(offline_semantic_review.__file__))
MAX_INVALID_TRIALS_IN_A_ROW = 5
MAX_UNCONFIRMED_IN_A_ROW = 3
OVERNIGHT_RETRY_DELAYS = (60, 120, 300, 600, 1200, 1800, 1800, 1800)
_UNCONFIRMED = object()


class SystemicInvalidResponses(RuntimeError):
    pass


class RepeatedSubmissionTimeouts(RuntimeError):
    pass


def restartable_error(exc):
    if isinstance(exc, TransientConnectionError):
        return True
    return isinstance(exc, worker.TemporaryProviderError) and bool(re.fullmatch(
        r"(?:openrouter|openai) judge returned HTTP (?:429|503|402 \(temporary credit reservation\))", str(exc)))


def output_problem(exc):
    local = worker.InvalidJudgeVerdict.from_validation_error(exc)
    if local:
        return str(local)
    if isinstance(exc, (json.JSONDecodeError, UnicodeDecodeError)):
        return "malformed judge JSON"
    return {
        "Duplicate JSON field in judge response": "duplicate judge JSON field",
        "Expected exactly one judge completion": "missing or ambiguous judge completion",
        "The judge did not finish a verdict": "incomplete judge verdict",
        "Missing judge JSON content": "missing judge JSON",
    }.get(str(exc))


class Campaign:
    def __init__(self, source):
        self.source = source
        self.router = offline_semantic_scope.SemanticScope(source)
        manifest = study.read_json(source / "study.json")
        self.protocol = dict(PROTOCOL, rows_sha256=manifest["rows_sha256"])
        self.coverage = Counter()
        self.model_coverage = defaultdict(Counter)
        self.jobs = {}
        rows = study.load_rows(source)
        study.require(manifest.get("scope") == "all" and manifest["assigned_trials"] == len(rows),
                      "Expected the verified combined all-trial study")
        ids = [row["run_id"] for row in rows]
        study.require(len(ids) == len(set(ids)) and all(name and name not in (".", "..") and
                      Path(name).name == name for name in ids), "Invalid trial identifiers")
        self.coverage["assigned_trials"] = len(rows)
        for row in rows:
            model = self.model_coverage[row["model"]]
            model["assigned_trials"] += 1
            if not row.get("packet_sha256"):
                study.require(row["termination"] == "infrastructure_error", "Missing eligible input packet")
                self.coverage["infrastructure_excluded"] += 1
                model["infrastructure_excluded"] += 1
                continue
            study.require(row["termination"] != "infrastructure_error", "Unexpected infrastructure packet")
            packet = study.load_packet(source, row)
            scoped = self.router.project(row, packet)
            self.coverage["eligible_trials"] += 1
            model["eligible_trials"] += 1
            n = 0
            for section in ("checks", "quality"):
                count = len(scoped[section])
                self.coverage["semantic_" + section] += count
                self.coverage["deferred_" + section] += len(packet[section]) - count
                model["semantic_" + section] += count
                model["deferred_" + section] += len(packet[section]) - count
                n += count
            if n:
                model["semantic_trials"] += 1
                self.jobs[row["run_id"]] = {
                    "row": row, "scoped_sha256": study.digest(scoped), "items": n,
                }
        self.coverage["semantic_trials"] = len(self.jobs)
        self.coverage["all_items_deferred_trials"] = self.coverage["eligible_trials"] - len(self.jobs)
        study.require(self.coverage["eligible_trials"] == manifest["packets"] and
                      self.coverage["infrastructure_excluded"] == manifest["infrastructure_excluded"],
                      "Study coverage differs from its manifest")
        self.protocol["semantic_inputs_sha256"] = study.digest(
            {name: job["scoped_sha256"] for name, job in self.jobs.items()})
        self.revision = study.digest(self.protocol)
        self.folder = source / "semantic-judge" / self.revision

    def packet(self, job):
        row = job["row"]
        scoped = self.router.project(row, study.load_packet(self.source, row))
        study.require(study.digest(scoped) == job["scoped_sha256"], "Semantic packet changed")
        return scoped

    def identity(self, job):
        return {"run_id": job["row"]["run_id"], "packet_sha256": job["row"]["packet_sha256"],
                "semantic_packet_sha256": job["scoped_sha256"], "protocol": self.revision}

    def record_path(self, job):
        return self.folder / "judgments" / (job["row"]["run_id"] + ".json")

    def attempts_path(self, job):
        directory = "retry-invalid-attempts" if job.get("retry_rejected") else "invalid-attempts"
        return self.folder / directory / (job["row"]["run_id"] + ".json")

    def invalid_attempts(self, job):
        path = self.attempts_path(job)
        if not path.exists():
            return []
        entry = study.read_json(path)
        study.require(entry["identity"] == self.identity(job), "Invalid attempt journal identity")
        attempts = entry["attempts"]
        study.require(isinstance(attempts, list) and 0 < len(attempts) <= 2 and
                      all(a["provider"] in worker.MODELS and isinstance(a["reason"], str) for a in attempts),
                      "Invalid attempt history")
        return attempts

    def request(self, output, job, provider, key):
        if job.get("retry_rejected"):
            archive = self.folder / "original-rejections" / self.record_path(job).name
            original = study.read_json(self.record_path(job))
            study.require(original["status"] == "invalid_for_human_review" and "retry_round" not in original,
                          "Only original rejected verdicts may enter the retry pass")
            if archive.exists():
                study.require(study.read_json(archive) == original, "Original rejection archive mismatch")
            else:
                study.atomic_json(archive, original)
        attempts = self.invalid_attempts(job)
        if len(attempts) == 2:
            # A previous process may have stopped between the journal and terminal checkpoint.
            return None, {}
        packet = self.packet(job)
        started = datetime.now(timezone.utc)
        try:
            return worker.request_packet(packet, provider, key, self.folder / "rejected-receipts" / provider,
                                         classify_timeouts=True)
        except AmbiguousSubmissionError:
            # A charged generation may exist. Persist the hold before handing
            # control back to the scheduler, even if it is draining during a stop.
            record = dict(self.identity(job), status="timeout_unconfirmed", provider=provider,
                          model=worker.MODELS[provider], started_at=started.isoformat(),
                          timed_out_at=datetime.now(timezone.utc).isoformat())
            if job.get("retry_rejected"):
                record["retry_round"] = 1
            study.atomic_json(self.record_path(job), record)
            return _UNCONFIRMED, {}
        except ValueError as exc:
            problem = output_problem(exc)
            if problem is None:
                raise
            attempts.append({"provider": provider, "reason": problem})
            study.atomic_json(self.attempts_path(job), {"identity": self.identity(job), "attempts": attempts})
            if len(attempts) == 2:
                return None, {}
            raise worker.InvalidJudgeVerdict(problem) from None

    def checkpoint(self, job, provider, verdict, receipt):
        if verdict is _UNCONFIRMED:
            return study.read_json(self.record_path(job))
        record = self.identity(job)
        if job.get("retry_rejected"):
            record["retry_round"] = 1
        if verdict is None:
            attempts = self.invalid_attempts(job)
            study.require(len(attempts) == 2, "Expected two invalid judge attempts")
            provider = attempts[-1]["provider"]
            record.update(status="invalid_for_human_review", attempts=attempts)
        else:
            packet = self.packet(job)
            offline_judge.validate_verdict(packet, verdict)
            flags = offline_semantic_review.review_flags(packet, verdict)
            record.update(status="provisional", verdict=verdict, receipt=receipt, review_flags=flags,
                          review_flags_sha256=REVIEW_FLAGS_SHA256)
        record.update(provider=provider, model=worker.MODELS[provider])
        study.atomic_json(self.record_path(job), record)
        return record

    def load_records(self):
        records = {}
        for path in (self.folder / "judgments").glob("*.json"):
            job = self.jobs.get(path.stem)
            study.require(job is not None, "Unexpected semantic checkpoint")
            record = study.read_json(path)
            study.require(all(record.get(k) == v for k, v in self.identity(job).items()) and
                          record["provider"] in worker.MODELS and
                          record["model"] == worker.MODELS[record["provider"]], "Incorrect checkpoint identity")
            if "retry_round" in record:
                original = study.read_json(self.folder / "original-rejections" / path.name)
                study.require(record["retry_round"] == 1 and original["status"] == "invalid_for_human_review"
                              and all(original.get(k) == v for k, v in self.identity(job).items())
                              and len(original["attempts"]) == 2 and original["attempts"] == self.invalid_attempts(job),
                              "Invalid retry origin")
                job = dict(job, retry_rejected=True)
            if record["status"] == "provisional":
                packet = self.packet(job)
                verdict = offline_judge.validate_verdict(packet, record["verdict"])
                flags = offline_semantic_review.review_flags(packet, verdict)
                if record.get("review_flags_sha256") == REVIEW_FLAGS_SHA256:
                    study.require(record["review_flags"] == flags, "Incorrect review flags")
                else:
                    # Local review policy can evolve without buying another model judgment.
                    record.update(review_flags=flags, review_flags_sha256=REVIEW_FLAGS_SHA256)
            elif record["status"] == "timeout_unconfirmed":
                start, end = (datetime.fromisoformat(record[k]) for k in ("started_at", "timed_out_at"))
                study.require(start.tzinfo is not None and end.tzinfo is not None
                              and "verdict" not in record and "receipt" not in record,
                              "Incorrect unconfirmed submission checkpoint")
            else:
                study.require(record["status"] == "invalid_for_human_review" and
                              len(record["attempts"]) == 2 and record["attempts"] == self.invalid_attempts(job),
                              "Incorrect human-review checkpoint")
            records[path.stem] = record
        return records

    def summary(self, records):
        counts = Counter(dict.fromkeys(("invalid_trials_for_human_review", "items_for_human_review",
                                        "unconfirmed_timeout_trials", "items_awaiting_reconciliation",
                                        "provisional_verdicts", "provisional_unflagged_items"), 0))
        accepted = []
        accepted_ids = {provider: set() for provider in worker.MODELS}
        for name, record in records.items():
            if record["status"] == "timeout_unconfirmed":
                counts["unconfirmed_timeout_trials"] += 1
                counts["items_awaiting_reconciliation"] += self.jobs[name]["items"]
                continue
            if record["status"] == "invalid_for_human_review":
                counts["invalid_trials_for_human_review"] += 1
                counts["items_for_human_review"] += self.jobs[name]["items"]
                continue
            counts["provisional_verdicts"] += 1
            counts["items_for_human_review"] += len(record["review_flags"])
            counts["provisional_unflagged_items"] += self.jobs[name]["items"] - len(record["review_flags"])
            receipt = record["receipt"]
            provider = record["provider"]
            if receipt.get("id"):
                study.require(receipt["id"] not in accepted_ids[provider], "Duplicate accepted generation receipt")
                accepted_ids[provider].add(receipt["id"])
            if receipt.get("cost_usd") is not None:
                cost = Decimal(str(receipt["cost_usd"]))
                study.require(cost.is_finite() and cost >= 0, "Invalid receipt price")
                accepted.append(cost)
        rejected = [cost for provider, ids in accepted_ids.items()
                    for cost in rejected_costs(self.folder / "rejected-receipts" / provider, ids)]
        models = {name: dict(values) for name, values in self.model_coverage.items()}
        model_counts = Counter(self.jobs[name]["row"]["model"] for name in records)
        for name, values in models.items():
            values["processed_trials"] = model_counts[name]
        return {**self.coverage, **counts, "by_model": models, "review_flags_sha256": REVIEW_FLAGS_SHA256,
                "processed_trials": len(records), "pending_trials": len(self.jobs) - len(records),
                "priced_accepted_calls": len(accepted), "priced_rejected_calls": len(rejected),
                "accepted_calls_without_price": counts["provisional_verdicts"]-len(accepted),
                "receipted_accepted_cost_usd": float(sum(accepted)), "receipted_rejected_cost_usd": float(sum(rejected)),
                "receipted_total_cost_usd": float(sum(accepted) + sum(rejected))}

    def run(self, execute, workers, limit=None, *, overnight=False, resume_transient=None, retry_rejected=False):
        if execute:
            self.folder.parent.mkdir(parents=True, exist_ok=True)
        lock = (self.folder.parent / "run.lock").open("a") if execute else nullcontext()
        with lock as opened:
            if execute:
                fcntl.flock(opened, fcntl.LOCK_EX | fcntl.LOCK_NB)
                for name in ("judgments", "invalid-attempts"):
                    (self.folder / name).mkdir(mode=0o700, exist_ok=True, parents=True)
                if retry_rejected:
                    for name in ("original-rejections", "retry-invalid-attempts"):
                        (self.folder / name).mkdir(mode=0o700, exist_ok=True)
                path = self.folder / "protocol.json"
                if path.exists():
                    study.require(study.read_json(path) == self.protocol, "Semantic protocol mismatch")
                else:
                    study.atomic_json(path, self.protocol)
            status_path = self.folder / "worker-status.json"
            provider_state = worker.ProviderState()
            run_token = uuid.uuid4().hex
            records = self.load_records()
            if resume_transient:
                previous = study.read_json(status_path) if status_path.is_file() else {}
                study.require(previous.get("protocol") == self.revision
                              and previous.get("run_token") == resume_transient
                              and previous.get("status") == "retryable_stop"
                              and not previous.get("retry_rejected")
                              and previous.get("processed") == len(records)
                              and previous.get("provider") in worker.MODELS,
                              "This worker stop is not eligible for automatic resumption.")
                age = (datetime.now(timezone.utc) - datetime.fromisoformat(previous["updated_at"])).total_seconds()
                study.require(previous.get("retry_after_seconds", 0) <= age <= 12 * 3600,
                              "The automatic resumption window is not open.")
                provider_state.provider = previous["provider"]

            def write_status(status, processed, **more):
                study.atomic_json(status_path, {
                    "protocol": self.revision, "run_token": run_token, "status": status, "processed": processed,
                    "provider": provider_state.provider, "overnight": overnight, "retry_rejected": retry_rejected,
                    "updated_at": datetime.now(timezone.utc).isoformat(), **more,
                })

            if execute:
                write_status("starting", len(records))
            pending = sorted(set(self.jobs) - records.keys(), key=lambda name: hashlib.sha256(name.encode()).digest())
            selected = [self.jobs[name] for name in pending]
            if retry_rejected:
                rejected = sorted(name for name, rec in records.items()
                                  if rec["status"] == "invalid_for_human_review" and "retry_round" not in rec)
                selected.extend(dict(self.jobs[name], retry_rejected=True) for name in rejected)
            selected = selected[:limit]
            print(f"Semantic queue: {len(self.jobs)} trials, {self.coverage['semantic_checks']} task checks, "
                  f"{self.coverage['semantic_quality']} communication scores. "
                  f"{self.coverage['all_items_deferred_trials']} trials have no semantic items. "
                  f"{self.coverage['infrastructure_excluded']} infrastructure exclusions.", flush=True)
            print(f"Processed {len(records)}/{len(self.jobs)}; {len(selected)} selected; up to {workers} concurrent calls.",
                  flush=True)
            invalid_streak = 0
            timeout_streak = 0
            accepted_spend = Decimal(str(self.summary(records)["receipted_accepted_cost_usd"]))

            finished_this_run = set()

            def save(job, provider, verdict, receipt):
                nonlocal invalid_streak, timeout_streak, accepted_spend
                record = self.checkpoint(job, provider, verdict, receipt)
                records[job["row"]["run_id"]] = record
                finished_this_run.add(job["row"]["run_id"])
                invalid_streak = invalid_streak + 1 if verdict is None else 0
                timeout_streak = timeout_streak + 1 if verdict is _UNCONFIRMED else 0
                if receipt.get("cost_usd") is not None:
                    accepted_spend += Decimal(str(receipt["cost_usd"]))
                if verdict is _UNCONFIRMED:
                    text = "submission timed out; held for reconciliation"
                elif verdict is None:
                    text = "invalid twice; queued for human review"
                else:
                    text = f"{len(record['review_flags'])} flagged items"
                action = f"Retried rejection ({len(finished_this_run)} done this run)" if job.get("retry_rejected") else "Processed"
                print(f"{action} {len(records)}/{len(self.jobs)} ({record['provider']}, {text}). "
                      f"Accepted receipts: ${accepted_spend:.5f}.", flush=True)
                if invalid_streak >= MAX_INVALID_TRIALS_IN_A_ROW:
                    raise SystemicInvalidResponses()
                if timeout_streak >= MAX_UNCONFIRMED_IN_A_ROW:
                    raise RepeatedSubmissionTimeouts()

            try:
                if not execute:
                    return 0
                with worker.stop_signals() as stop:
                    recovery_round = 0
                    while selected and not stop.is_set():
                        before = len(finished_this_run)
                        write_status("active", len(records))
                        try:
                            result = worker.run_parallel(
                                self.source, selected, workers, save, provider_state, request=self.request,
                                stop_event=stop, restartable=restartable_error, bound_rate_retries=overnight)
                        except Exception as exc:
                            if stop.is_set():
                                break
                            if not restartable_error(exc):
                                cause = {
                                    SystemicInvalidResponses: "repeated_invalid_verdicts",
                                    RepeatedSubmissionTimeouts: "repeated_unconfirmed_submissions",
                                    worker.MissingCredential: "missing_credential",
                                }.get(type(exc), "unclassified_error")
                                write_status("review_required", len(records), cause=cause)
                                raise
                            if len(finished_this_run) > before:
                                recovery_round = 0
                            after = getattr(exc, "retry_after", None) or 0
                            if not overnight or recovery_round >= len(OVERNIGHT_RETRY_DELAYS) or after > 3600:
                                status = "retryable_stop" if not overnight and after <= 3600 else "recovery_exhausted"
                                write_status(status, len(records), retry_after_seconds=after)
                                raise
                            delay = max(OVERNIGHT_RETRY_DELAYS[recovery_round], after)
                            recovery_round += 1
                            write_status("backoff", len(records), retry_after_seconds=delay)
                            print(f"Temporary {provider_state.provider} outage. Resuming in {delay:g}s "
                                  f"(recovery {recovery_round}/{len(OVERNIGHT_RETRY_DELAYS)}).", flush=True)
                            worker.pause_for_retry(delay, stop)
                            selected = [job for job in selected if job["row"]["run_id"] not in finished_this_run]
                            continue
                        if result:
                            status = {2: "funds_exhausted", 130: "stopped_by_signal"}.get(result, "review_required")
                            write_status(status, len(records))
                            return result
                        break
                    if stop.is_set():
                        write_status("stopped_by_signal", len(records))
                        return 130
                write_status("completed" if len(records) == len(self.jobs) else "limit_reached", len(records))
                return 0
            finally:
                report = self.summary(records)
                if execute:
                    study.atomic_json(self.folder / "summary.json", report)
                print(f"{report['provisional_verdicts']} provisional verdicts. "
                      f"{report['invalid_trials_for_human_review']} trials invalid twice. "
                      f"{report['items_for_human_review']} items need human review.", flush=True)
                if report["unconfirmed_timeout_trials"]:
                    print(f"{report['unconfirmed_timeout_trials']} timed-out submissions are held for "
                          "reconciliation. Their billing is unknown.", flush=True)
                print(f"Saved receipt spend ${report['receipted_total_cost_usd']:.5f}; "
                      f"{report['priced_accepted_calls']} priced accepted and {report['priced_rejected_calls']} "
                      "priced rejected calls.", flush=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study", type=Path, default=worker.COMBINED_OUTPUT)
    parser.add_argument("--execute", action="store_true")
    parser.add_argument("--workers", type=int, default=worker.DEFAULT_WORKERS)
    parser.add_argument("--limit", type=int, help="Maximum new trials for this invocation")
    parser.add_argument("--overnight", action="store_true", help="Resume automatically after temporary outages")
    parser.add_argument("--resume-transient", metavar="RUN_TOKEN", help="Resume a specific verified transient stop")
    parser.add_argument("--retry-rejected", action="store_true",
                        help="Also give original twice-rejected trials one additional review pass")
    args = parser.parse_args(argv)
    if args.retry_rejected and args.resume_transient:
        parser.error("--retry-rejected is a manual pass and cannot be combined with --resume-transient")
    if args.workers < 1 or (args.limit is not None and args.limit < 1):
        parser.error("Workers and limit must be positive")
    if (args.overnight and not args.execute) or (args.resume_transient and not args.overnight):
        parser.error("--overnight requires --execute, and --resume-transient requires --overnight")
    try:
        return Campaign(args.study).run(args.execute, args.workers, args.limit, overnight=args.overnight,
                                        resume_transient=args.resume_transient, retry_rejected=args.retry_rejected)
    except BlockingIOError:
        message = "Another semantic judge is active."
    except socket.gaierror:
        message = "Could not resolve the judge provider. Saved results can resume."
    except worker.MissingCredential as exc:
        message = str(exc)
    except SystemicInvalidResponses:
        message = "Five consecutive trials returned invalid judgments twice. Paused for provider review."
    except RepeatedSubmissionTimeouts:
        message = "Three consecutive submissions timed out with billing unknown. Provider run paused."
    except worker.TemporaryProviderError:
        message = "Temporary provider failures persisted. Saved results can resume."
    except RuntimeError as exc:
        summary = str(exc)
        if not re.fullmatch(r"(?:openrouter|openai) judge returned HTTP [0-9]{3}", summary):
            summary = "Judge request failed"
        message = f"{summary}. Saved results can resume."
    except Exception as exc:
        # Provider exceptions can contain trials or private response text.
        message = f"Semantic run stopped ({type(exc).__name__}). Saved results can resume."
    print(message, file=sys.stderr, flush=True)
    return 1


if __name__ == "__main__":
    sys.exit(main())
