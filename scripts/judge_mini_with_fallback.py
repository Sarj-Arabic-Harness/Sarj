"""Judge the combined Sarj cohort with GPT-5.4 mini, switching only on billing exhaustion."""

import argparse
from collections import deque
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from contextlib import ExitStack, contextmanager, nullcontext
from dataclasses import dataclass
from decimal import Decimal
import fcntl
from functools import partial
import hashlib
import os
from pathlib import Path
import re
import signal
import socket
import sys
import threading

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dotenv import dotenv_values
from evaluation import offline_judge
from evaluation.offline_rejected_receipts import rejected_costs, save_rejected_receipt
from evaluation.offline_billing_transport import (
    BillingExhausted, TemporaryProviderError, checked_judge_connection,
)
from scripts import evaluate_saved_trials as study


MODELS = {"openrouter": "openai/gpt-5.4-mini", "openai": "gpt-5.4-mini"}
COMBINED_OUTPUT = ROOT / "runs/offline-eval-combined-all-trials-20261126"
REPORT_PROVIDER = "openrouter-then-openai"
RETRY_DELAYS = (5, 15, 45)
DEFAULT_WORKERS = 3


class MissingCredential(RuntimeError):
    pass


class InvalidJudgeVerdict(RuntimeError):
    @classmethod
    def from_validation_error(cls, error):
        # The local validator can append a private check ID to its field error.
        message = str(error)
        if message.startswith("Unexpected or missing fields in "):
            return cls("missing or unexpected verdict fields")
        category = {
            "Unknown check verdict": "unrecognized check verdict",
            "Score has no matching native rubric anchor": "score outside the supplied rubric",
            "Every decision requires a reason": "missing or blank reason",
            "Expected a list of evidence IDs present in the packet": "malformed or unknown evidence IDs",
            "Non-abstaining decisions require evidence; citations must be unique":
                "repeated citations or an uncited decision",
        }.get(message)
        return cls(category) if category else None


def credential(provider):
    name = study.JUDGE_KEYS[provider]
    value = os.environ.get(name)
    if not value:
        value = dotenv_values(ROOT / ".env", interpolate=False).get(name)
    if not value:
        raise MissingCredential(f"Missing {name} for {provider}.")
    return value


def result_folders(output):
    return {provider: output / "judgments" / study.revision(model, provider)
            for provider, model in MODELS.items()}


def load_results(output, rows, folders, local_ids, local_folders, *, sync):
    verdicts = {}
    receipts = {}
    owners = {}
    for row in rows:
        run_id = row["run_id"]
        for provider, folder in folders.items():
            path = folder / (run_id + ".json")
            paths = [path]
            if run_id in local_ids:
                paths.append(local_folders[provider] / path.name)
            existing = [candidate for candidate in paths if candidate.is_file()]
            if not existing:
                continue
            if run_id in owners:
                raise ValueError("Duplicate GPT-5.4 mini verdicts across providers.")
            if len(existing) == 2 and study.read_json(existing[0]) != study.read_json(existing[1]):
                raise ValueError("Conflicting saved verdicts for the same trial.")
            receipt = {}
            verdicts[run_id] = study.validated_result(
                output, row, MODELS[provider], existing[0], provider, receipt_out=receipt,
            )
            if sync and len(existing) < len(paths):
                # Also repairs an interruption between publishing the two copies.
                other = next(candidate for candidate in paths if candidate not in existing)
                study.atomic_json(other, study.read_json(existing[0]))
            owners[run_id] = provider
            receipts[run_id] = receipt
    return verdicts, receipts, owners


def write_report(output, rows, verdicts, receipts, owners):
    costs = []
    for receipt in receipts.values():
        price = receipt.get("cost_usd")
        if price is not None:
            value = Decimal(str(price))
            if not value.is_finite() or value < 0:
                raise ValueError("Invalid judge receipt cost.")
            costs.append(value)
    report_path = output / "reports" / study.revision(MODELS["openai"], REPORT_PROVIDER)
    report_path.mkdir(parents=True, exist_ok=True)
    with (report_path / "report.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        study.publish_report(
            output, rows, verdicts, MODELS["openai"], "all", REPORT_PROVIDER, costs,
        )
        path = report_path / "judge-protocol.json"
        protocol = study.read_json(path)
        protocol["assigned_trials"] = len(rows)
        protocol["eligible_trials"] = sum(bool(row.get("packet_sha256")) for row in rows)
        protocol["infrastructure_excluded"] = sum(row["termination"] == "infrastructure_error" for row in rows)
        protocol["providers"] = {
            provider: {"model": model, "revision": study.revision(model, provider),
                       "evaluated": sum(owner == provider for owner in owners.values())}
            for provider, model in MODELS.items()
        }
        rejected = []
        for provider, details in protocol["providers"].items():
            accepted_ids = {receipt.get("id") for trial, receipt in receipts.items() if owners[trial] == provider}
            ledger = output / "rejected-receipts" / details["revision"]
            rejected.extend(rejected_costs(ledger, accepted_ids))
        protocol["priced_rejected_calls"] = len(rejected)
        protocol["receipted_rejected_cost_usd"] = float(sum(rejected))
        protocol["receipted_total_cost_usd"] = float(sum(costs) + sum(rejected)) if costs or rejected else None
        study.atomic_json(path, protocol)
    return report_path


@dataclass
class QueuedTrial:
    row: dict
    temporary_failures: int = 0
    rate_backoff: float = RETRY_DELAYS[0]
    retried_invalid: bool = False

    def retry_delay(self, provider, exc, *, bound_rate_retries=False):
        if str(exc) in (f"{provider} judge returned HTTP 429",
                        f"{provider} judge returned HTTP 402 (temporary credit reservation)"):
            delay = max(self.rate_backoff, exc.retry_after or 0)
            self.rate_backoff = min(300, self.rate_backoff * 2)
            if bound_rate_retries:
                if self.temporary_failures >= len(RETRY_DELAYS) or delay > 300:
                    return None
                self.temporary_failures += 1
            return delay
        if self.temporary_failures == len(RETRY_DELAYS):
            return None
        delay = max(RETRY_DELAYS[self.temporary_failures], exc.retry_after or 0)
        self.temporary_failures += 1
        return delay if delay <= 300 else None


def request_one(output, row, provider, key):
    packet = study.load_packet(output, row)
    ledger = output / "rejected-receipts" / study.revision(MODELS[provider], provider)
    return request_packet(packet, provider, key, ledger)


def request_packet(packet, provider, key, ledger, *, classify_timeouts=False):
    receipt = {}
    observed = {}
    connection = partial(checked_judge_connection, api_key=key, attempt_receipt=observed,
                         classify_timeouts=classify_timeouts)
    try:
        result = offline_judge.request_verdict(
            packet, model=MODELS[provider], api_key=key, provider=provider, timeout=300,
            receipt_out=receipt, connection_factory=connection,
        )
        return offline_judge.validate_verdict(packet, result), receipt
    except ValueError:
        save_rejected_receipt(ledger, observed)
        raise


def pause_for_retry(delay, stop):
    stop.wait(delay)


@contextmanager
def stop_signals():
    stop = threading.Event()
    old_handlers = {}
    try:
        if threading.current_thread() is threading.main_thread():
            def stop_after_active(signum, frame):
                stop.set()

            for sig in (signal.SIGINT, signal.SIGTERM):
                old_handlers[sig] = signal.signal(sig, stop_after_active)
        yield stop
    finally:
        for sig, handler in old_handlers.items():
            signal.signal(sig, handler)


@dataclass
class ProviderState:
    provider: str = "openrouter"


def run_parallel(output, selected, workers, save, provider_state=None, *, request=None,
                 stop_event=None, restartable=None, bound_rate_retries=False):
    # Workers perform one request each. The coordinator owns dispatch, retries, and disk writes.
    queue = deque(QueuedTrial(row) for row in selected)
    if request is None:
        request = request_one
    active = {}
    state = provider_state if provider_state is not None else ProviderState()
    provider = state.provider
    keys = {}
    delay = 0
    first_error = None
    exit_code = 0

    def remember_error(exc):
        nonlocal first_error
        if first_error is None or (restartable and restartable(first_error) and not restartable(exc)):
            first_error = exc

    stop_context = stop_signals() if stop_event is None else nullcontext(stop_event)
    with stop_context as stop, ThreadPoolExecutor(max_workers=workers) as pool:
        while queue or active:
            if stop.is_set() and not exit_code and first_error is None:
                exit_code = 130
                print("Stop requested. Saving outstanding judgments.", flush=True)
            if not exit_code and first_error is None:
                if delay and not active:
                    print(f"Temporary {provider} error. Retrying in {delay:g}s.", flush=True)
                    pause_for_retry(delay, stop)
                    delay = 0
                    continue
                try:
                    while queue and not delay and len(active) < workers and not stop.is_set():
                        if provider not in keys:
                            keys[provider] = credential(provider)
                        trial = queue.popleft()
                        future = pool.submit(request, output, trial.row, provider, keys[provider])
                        active[future] = (trial, provider)
                except Exception as exc:
                    first_error = exc
            if not active:
                if stop.is_set() and not exit_code and first_error is None:
                    exit_code = 130
                break
            ready, _ = wait(active, return_when=FIRST_COMPLETED)
            for future in ready:
                trial, origin = active.pop(future)
                try:
                    verdict, receipt = future.result()
                except BillingExhausted:
                    if exit_code or stop.is_set():
                        continue
                    if origin == "openai":
                        exit_code = 2
                        print("Both providers reported exhausted funds. Paused.", flush=True)
                        continue
                    if provider == "openrouter":
                        provider = state.provider = "openai"
                        # Rejected trials get the direct provider's own retry allowance.
                        queue = deque(QueuedTrial(pending.row) for pending in queue)
                        delay = 0
                        print("OpenRouter reported exhausted funds. Switching to OpenAI.", flush=True)
                    queue.appendleft(QueuedTrial(trial.row))
                except TemporaryProviderError as exc:
                    if origin != provider:
                        queue.appendleft(QueuedTrial(trial.row))
                        continue
                    wait_seconds = trial.retry_delay(origin, exc, bound_rate_retries=bound_rate_retries)
                    if wait_seconds is None:
                        remember_error(exc)
                    else:
                        delay = max(delay, wait_seconds)
                        queue.appendleft(trial)
                except (ValueError, InvalidJudgeVerdict) as exc:
                    problem = exc if isinstance(exc, InvalidJudgeVerdict) else InvalidJudgeVerdict.from_validation_error(exc)
                    if problem is None:
                        remember_error(exc)
                    elif trial.retried_invalid:
                        remember_error(problem)
                    else:
                        trial.retried_invalid = True
                        queue.appendleft(trial)
                        print(f"{origin} returned an invalid verdict ({problem}). One retry is pending.",
                              flush=True)
                except Exception as exc:
                    remember_error(exc)
                else:
                    try:
                        save(trial.row, origin, verdict, receipt)
                    except Exception as exc:
                        remember_error(exc)
    if stop.is_set():
        return 130
    if exit_code == 2:
        return exit_code
    if first_error is not None:
        raise first_error
    return exit_code


def run(output, *, execute=False, limit=None, report_only=False, workers=DEFAULT_WORKERS,
        only_run_ids=None, provider_state=None):
    study.require(isinstance(workers, int) and workers >= 1, "Worker count must be positive.")
    manifest = study.read_json(output / "study.json")
    study.require(manifest.get("scope") == "all", "Expected the prepared all-trial study.")
    rows = study.load_rows(output)
    eligible = [row for row in rows if row["termination"] != "infrastructure_error"]
    excluded = len(rows) - len(eligible)
    study.require(all(bool(row.get("packet_sha256")) == (row["termination"] != "infrastructure_error")
                      for row in rows), "Incorrect prepared packet coverage.")
    study.require(len(rows) == manifest.get("assigned_trials", len(rows)) and
                  len(eligible) == manifest["packets"] and
                  excluded == manifest.get("infrastructure_excluded", excluded),
                  "Study counts disagree with its trial index.")
    folders = result_folders(output)
    local_ids = set()
    local_folders = {}
    if manifest.get("local_study"):
        local_output = Path(manifest["local_study"]).resolve()
        study.require(local_output != output.resolve(), "Cannot reuse this study as its own source.")
        local_rows = study.load_rows(local_output)
        source_hashes = {r["run_id"]: r["packet_sha256"] for r in local_rows}
        combined_hashes = {r["run_id"]: r["packet_sha256"] for r in eligible if r["cohort"] == "Mohamad"}
        study.require(source_hashes == combined_hashes, "Local trial membership or packet digest differs.")
        local_ids = set(source_hashes)
        local_folders = result_folders(local_output)
    requested_ids = None if only_run_ids is None else frozenset(only_run_ids)
    eligible_ids = {row["run_id"] for row in eligible}
    study.require(len(eligible_ids) == len(eligible), "Duplicate eligible trial identifiers.")
    if requested_ids is not None:
        study.require(requested_ids <= eligible_ids, "Requested trial is not eligible for judging.")
    with ExitStack() as locks:
        if execute or report_only:
            # Report writers take the same locks so an older snapshot cannot replace a final report.
            # Coordinate both versions of the fallback runner and native provider workers.
            lock_paths = {folder / "run.lock" for folder in (*folders.values(), *local_folders.values())}
            lock_paths.add(output / "mini-judge.lock")
            if local_folders:
                lock_paths.add(local_output / "mini-judge.lock")
            for path in sorted(lock_paths):
                path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
                lock = locks.enter_context(path.open("a"))
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        verdicts, receipts, owners = load_results(output, eligible, folders, local_ids, local_folders, sync=execute)
        pending = [row for row in eligible if row["run_id"] not in owners
                   and (requested_ids is None or row["run_id"] in requested_ids)]
        pending.sort(key=lambda row: hashlib.sha256(row["run_id"].encode()).digest())
        selected = pending[:limit]
        print(f"{len(rows)} assigned; {excluded} infrastructure exclusions. "
              f"{len(verdicts)}/{len(eligible)} GPT-5.4 mini verdicts saved. "
              f"{len(selected)} trials selected.", flush=True)
        if report_only or (execute and not selected):
            print(f"Combined report: {write_report(output, rows, verdicts, receipts, owners)}",
                  flush=True)
            return 0
        if not execute:
            return 0

        def save(row, provider, verdict, receipt):
            run_id = row["run_id"]
            saved = {
                "run_id": run_id, "provider": provider, "model": MODELS[provider],
                "revision": folders[provider].name, "packet_sha256": row["packet_sha256"],
                "receipt": receipt, "verdict": verdict,
            }
            name = run_id + ".json"
            if run_id in local_ids:
                study.atomic_json(local_folders[provider] / name, saved)
            study.atomic_json(folders[provider] / name, saved)
            verdicts[run_id], receipts[run_id], owners[run_id] = verdict, receipt, provider
            print(f"Saved {len(verdicts)}/{len(eligible)} judgments ({provider}).", flush=True)

        try:
            return run_parallel(output, selected, workers, save, provider_state)
        finally:
            print(f"Combined report: {write_report(output, rows, verdicts, receipts, owners)}",
                  flush=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=COMBINED_OUTPUT)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--execute", action="store_true", help="Submit the selected trials.")
    mode.add_argument("--report-only", action="store_true", help="Publish existing verdicts.")
    parser.add_argument("--limit", type=int, help="Maximum number of new trials to judge.")
    parser.add_argument("--workers", type=int, default=DEFAULT_WORKERS,
                        help="Maximum simultaneous judge requests (default: 3).")
    args = parser.parse_args(argv)
    if args.workers < 1:
        parser.error("--workers must be positive")
    if args.limit is not None and args.limit <= 0:
        parser.error("--limit must be positive")
    if not (args.output / "study.json").is_file():
        print("Prepared study missing. Run scripts/prepare_combined_judge.py first.",
              file=sys.stderr, flush=True)
        return 1
    try:
        if args.output.resolve() == COMBINED_OUTPUT.resolve() and not args.report_only:
            from scripts.judge_mini_recheck import run_gated
            return run_gated(args.output, execute=args.execute, workers=args.workers, limit=args.limit)
        return run(args.output, execute=args.execute, limit=args.limit, report_only=args.report_only,
                   workers=args.workers)
    except BlockingIOError:
        print("A judge worker already holds a run lock.", file=sys.stderr, flush=True)
    except socket.gaierror:
        print("Could not resolve the judge provider. Saved verdicts can resume.",
              file=sys.stderr, flush=True)
    except TemporaryProviderError:
        print("Temporary provider error persisted. The run can resume.", file=sys.stderr, flush=True)
    except MissingCredential as exc:
        print(str(exc), file=sys.stderr, flush=True)
    except InvalidJudgeVerdict as exc:
        print(f"Second verdict failed validation ({exc}). Paused on this trial.",
              file=sys.stderr, flush=True)
    except RuntimeError as exc:
        # The transport constructs this exact summary from an integer HTTP status.
        summary = str(exc)
        if not re.fullmatch(r"(openai|openrouter) judge returned HTTP [0-9]{3}", summary):
            summary = "Judge request failed"
        print(f"{summary}. Saved verdicts can resume.", file=sys.stderr, flush=True)
    except Exception as exc:
        # Provider payloads can contain private trial text; only expose the exception class.
        print(f"Run stopped ({type(exc).__name__}). Saved verdicts can resume.",
              file=sys.stderr, flush=True)
    return 1


if __name__ == "__main__":
    # The recheck imports this worker, including the exception types handled by main().
    sys.modules.setdefault("scripts.judge_mini_with_fallback", sys.modules[__name__])
    sys.exit(main())
