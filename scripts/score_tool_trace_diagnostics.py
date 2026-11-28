"""Audit dispatched business tool calls and terminal adapter rejections in the seven-model study."""
import argparse
import csv
import hashlib
import json
import os
from collections import Counter, defaultdict, deque
from functools import lru_cache
from pathlib import Path
import subprocess
import sys

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluation.check_functions import digest
from evaluation.offline_salman_source import read_salman_source
from evaluation.offline_trace_metrics import _calls
from integrations.pilot_curation import discovery_repair
from scripts import evaluate_saved_trials as study
from scripts.prepare_combined_judge import DEFAULT_OUTPUT

# All names are matched to the original error emitted by the native adapter.
# Unknown and absent reasons are counted separately, never inferred from agent_error alone.
ADAPTER_REASONS = {
    "Return exactly one native function call and no free text": "mixed_text_or_multiple_calls",
    "Business function requires its exact arguments wrapper": "business_argument_wrapper",
    "Native final answer violates public response schema": "final_answer_schema",
    "Native action violates public schema": "communication_action_schema",
    "Native response has no call or final answer": "empty_model_response",
    "Invalid native function arguments": "invalid_native_arguments",
    "Non-JSON native arguments": "invalid_native_arguments",
    "Native arguments must be an object": "invalid_native_arguments",
}
FIELDS = """assigned excluded eligible call_count_available nonempty_ordered_trace empty_trace_verified_zero zero_dispatched_calls trials_with_calls
dispatched offered unoffered name_unassessable args_valid args_invalid args_unassessable
normal_return error_return unknown_return runtime_budget_refusals all_dispatched_structurally_valid
terminal_agent_error terminal_adapter_rejection terminal_reason_unknown terminal_capture_available
terminal_attempted_functions terminal_noncommunication_functions terminal_attempted_parse_errors""".split()
# Execution revision recorded in the pinned four-model export README.
SALMAN_EXECUTION = "343720447fe35034a2daa805e5faa6e8a4adced8"
DISCOVERY_FILE = "integrations/pilot_curation/discovery_repair.py"
COMMUNICATION = {"sarj_final", "sarj_ask_user", "sarj_assistant_message"}


def need(condition, message):
    if not condition:
        raise ValueError(message)


def salman_trace(source):
    events = source["events"]
    origin = source["trace_source"]
    if origin == "trace":
        return {"trace": [dict(e["payload"], type=e["kind"]) for e in events]}
    need(origin in {"team_record.trace", "curation_record.trace"}, "Unknown export trace type")
    return {origin.split(".")[0]: {"trace": events}}


def trace_calls(record):
    calls = _calls(record)
    need(calls is not None, "Selected trial trace unavailable")
    key = next((key for key in ("curation_record", "team_record") if key in record), None)
    events = (record[key] if key else record)["trace"]
    for call in calls:
        event = events[call.position]
        payload = event["payload"] if key else event
        yield payload, call.result, call.position


def tool_map_key(tools):
    schemas = {tool["name"]: tool["parameters"] for tool in tools}
    need(len(schemas) == len(tools), "Duplicate canonical names in offered tools")
    return json.dumps(schemas, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def catalog_key(view):
    return tool_map_key(view["tools"] if "tool_call" in view["protocol"]["allowed_actions"] else [])


def declared_catalog(task, pack, source_files):
    env = task["environment"]
    relative = env["tools_ref"]
    path = (ROOT / relative).resolve()
    need(path.is_relative_to(ROOT) and not Path(relative).is_absolute(), "Tool definition outside repository")
    source_files.add(relative)
    tools = [tool for tool in study.read_json(path) if
             "allowed_tools" not in env or tool["name"] in env["allowed_tools"]]
    if pack == "sarj-curation190-ar":
        tools.extend(discovery_repair.contracts(task["task_id"]))
    return tool_map_key(tools)


def verify_original_declarations(source_files):
    # ls-tree reads existing tree entries. No provider or network asset is required.
    data = subprocess.run(
        ["git", "-C", str(ROOT), "ls-tree", "-r", "-z", SALMAN_EXECUTION, "--", *sorted(source_files)],
        check=True, capture_output=True, env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0"},
    ).stdout
    entries = {}
    for entry in filter(None, data.split(b"\0")):
        meta, name = entry.split(b"\t", 1)
        entries[name.decode()] = meta.split()[2].decode()
    need(source_files == entries.keys(), "Original tool declarations incomplete")
    for name, expected in entries.items():
        raw = (ROOT / name).read_bytes()
        actual = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
        need(actual == expected, "Tool contract source differs from the original Salman revision")


@lru_cache(maxsize=None)
def catalog(key):
    return {name: (Draft202012Validator(schema), digest(schema)) for name, schema in json.loads(key).items()}


def structure(name, args, keys):
    """Only assert a verdict when every possible same-task catalogue agrees."""
    if not keys or not isinstance(name, str):
        return "unassessable", "unassessable", None
    contracts = [catalog(key).get(name) for key in keys]
    if all(contract is None for contract in contracts):
        return "unoffered", "unassessable", None
    if any(contract is None for contract in contracts):
        return "unassessable", "unassessable", None
    hashes = {contract[1] for contract in contracts}
    if len(hashes) != 1:
        return "offered", "unassessable", None
    valid = isinstance(args, dict) and contracts[0][0].is_valid(args)
    return "offered", "valid" if valid else "invalid", hashes.pop()


def local_deliveries(path, catalogs):
    actions = deque()
    last_output = None
    files = sorted((path / "inference").glob("call-*/delivery.json"),
                   key=lambda f: int(f.parent.name.split("-")[1]))
    for path in files:
        data = json.loads(path.read_bytes())
        key = catalog_key(data["public_view"])
        catalogs.add(key)
        action = data.get("action") or {}
        if action.get("type") == "tool_call":
            actions.append((action, key))
        last_output = (data.get("inference") or {}).get("native_tool_calls")
    return actions, last_output, len(files)


def terminal(counter, reason, output, reasons):
    counter["terminal_agent_error"] = 1
    code = ADAPTER_REASONS.get(reason, "unknown_reason")
    counter["terminal_adapter_rejection" if code != "unknown_reason" else "terminal_reason_unknown"] = 1
    reasons[code] += 1
    if isinstance(output, list):
        counter["terminal_capture_available"] = 1
        counter["terminal_attempted_functions"] = len(output)
        counter["terminal_noncommunication_functions"] = sum(
            isinstance(call.get("function"), str) and call["function"] not in COMMUNICATION for call in output)
        counter["terminal_attempted_parse_errors"] = sum(bool(call.get("parse_error")) for call in output)


def write_csv(path, records, fields):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


def evaluate(study_dir, salman_repo, output):
    manifest = study.read_json(study_dir / "study.json")
    rows = study.load_rows(study_dir)
    diag, packets, _, provenance = read_salman_source(salman_repo)
    need(provenance == manifest["salman_source"], "Salman source differs from prepared study")
    catalogs = defaultdict(set)
    declared = {}
    source_files = {DISCOVERY_FILE}
    summaries = defaultdict(Counter)
    reasons = defaultdict(Counter)
    by_trial, refs = [], []
    local_delivery_count = 0
    # Learn available public catalogues from all three locally recorded agents before using
    # matching task identities to reconstruct the other four agents' dispatch-time contracts.
    for row in sorted(rows, key=lambda r: (r["cohort"] != "Mohamad", r["run_id"])):
        rid, model, task = row["run_id"], row["model"], (row["pack"], row["task_id"])
        counter = Counter(dict.fromkeys(FIELDS, 0))
        counter["assigned"] = 1
        remaining_deliveries = None
        if row["outcome"] == "unscored":
            need(row["termination"] == "infrastructure_error", "Unknown exclusion")
            counter["excluded"] = 1
        else:
            counter["eligible"] = 1
            actions = None
            if row["cohort"] == "Mohamad":
                path = (ROOT / row["attempt_path"]).resolve()
                need(path.is_relative_to((ROOT / "runs").resolve()), "Unexpected attempt directory")
                record = study.read_json(path / "record.json")
                need(digest(record) == row["record_sha256"] and record["run_id"] == rid, "Local source differs")
                if task not in declared:
                    declared[task] = declared_catalog(record["task_snapshot"], row["pack"], source_files)
                actions, output_calls, delivery_count = local_deliveries(path, catalogs[task])
                local_delivery_count += delivery_count
                terminal_reason = record.get("error")
                source = "same_turn_public_view"
            else:
                need(row["cohort"] == "Salman", "Unknown cohort")
                packet = packets[rid]
                need(packet["source_hashes"]["record_sha256"] == row["record_sha256"]
                     and packet["model"] == model and (packet["pack_id"], packet["task_id"]) == task,
                     "Exported record differs from study")
                record = salman_trace(packet)
                failure = diag[rid].get("failure_details") or {}
                turns = packet.get("model_turns") or []
                last = (turns[-1].get("output") if turns else None) or failure.get("rejected_agent_output") or {}
                output_calls = last.get("attempted_tool_calls")
                terminal_reason = failure.get("termination_error")
                source = "original_run_contracts_and_matched_task_views"
            raw_trace = (record.get("team_record") or record.get("curation_record") or record)["trace"]
            counter["call_count_available"] = 1
            if raw_trace:
                counter["nonempty_ordered_trace"] = 1
            else:
                need(row["metrics"]["tool_calls"] == 0 and row["trace_metrics"]["recorded_tool_calls"] == 0,
                     "Empty action history lacks independent zero-count confirmation")
                counter["empty_trace_verified_zero"] = 1
            for payload, result, position in trace_calls(record):
                name, args = payload.get("name"), payload.get("arguments")
                if actions is not None:
                    need(bool(actions), "A dispatched call lacks an adapter delivery")
                    action, key = actions.popleft()
                    need(name == action.get("name") and digest(args) == digest(action.get("arguments")),
                         "Dispatch order or content differs from adapter delivery")
                    candidate_keys = (key,)
                else:
                    candidate_keys = catalogs[task]
                    need(candidate_keys, "Missing matched-task tool catalogue")
                offered, arg_status, schema_hash = structure(name, args, candidate_keys)
                counter["dispatched"] += 1
                counter["name_unassessable" if offered == "unassessable" else offered] += 1
                counter[f"args_{arg_status}"] += 1
                counter[f"{result}_return"] += 1
                refused_by_budget = payload.get("rejected_by_budget") is True
                if refused_by_budget:
                    need(result == "error", "A budget-refused attempt lacks its expected error envelope")
                    counter["runtime_budget_refusals"] += 1
                refs.append(dict(run_id=rid, event_index=position, name_status=offered, argument_status=arg_status,
                                 return_status=result, refused_by_budget=int(refused_by_budget),
                                 schema_sha256=schema_hash, contract_source=source))
            # An accepted request can fail to dispatch if the execution budget intervenes.
            # The ordered prefix above must match the saved actions exactly.
            remaining_deliveries = len(actions) if actions is not None else None
            need(counter["dispatched"] == row["trace_metrics"]["recorded_tool_calls"]
                 == row["metrics"]["tool_calls"]
                 and all(counter[f"{result}_return"] == row["trace_metrics"][field]
                         for result, field in (("normal", "normal_returns"), ("error", "explicit_errors"),
                                               ("unknown", "unknown_returns"))),
                 "Trace metrics differ from frozen study")
            counter["trials_with_calls" if counter["dispatched"] else "zero_dispatched_calls"] = 1
            counter["all_dispatched_structurally_valid"] = int(
                bool(counter["dispatched"]) and counter["args_valid"] == counter["dispatched"])
            if row["termination"] == "agent_error":
                terminal(counter, terminal_reason, output_calls, reasons[model])
        by_trial.append(dict(run_id=rid, model=model, cohort=row["cohort"],
                             unmatched_local_business_deliveries=remaining_deliveries,
                             **counter))
        summaries[model].update(counter)
    verify_original_declarations(source_files)
    need(all(catalogs[task] == {key} for task, key in declared.items()),
         "Original contract and saved same-task local catalogues differ")
    need(len(rows) == 3500 and len(summaries) == 7 and sum(r["eligible"] for r in by_trial) == 3478,
         "Assignment denominator mismatch")
    for model, c in summaries.items():
        need(c["assigned"] == 500 and c["dispatched"] == c["offered"] + c["unoffered"] + c["name_unassessable"]
             == c["args_valid"] + c["args_invalid"] + c["args_unassessable"]
             and c["eligible"] == c["zero_dispatched_calls"] + c["trials_with_calls"]
             == c["call_count_available"] == c["nonempty_ordered_trace"] + c["empty_trace_verified_zero"],
             "Metric mismatch")
    output.mkdir(parents=True, exist_ok=True)
    write_csv(output / "by-model.csv", [dict(model=m, **summaries[m]) for m in sorted(summaries)], ["model", *FIELDS])
    write_csv(output / "by-trial.csv", by_trial, ["run_id", "model", "cohort", "unmatched_local_business_deliveries", *FIELDS])
    write_csv(output / "dispatch-evidence.csv", refs, ["run_id", "event_index", "name_status", "argument_status",
                                                       "return_status", "refused_by_budget", "schema_sha256", "contract_source"])
    write_csv(output / "terminal-rejections.csv", [dict(model=m, reason=k, trials=v) for m in sorted(reasons)
              for k, v in sorted(reasons[m].items())], ["model", "reason", "trials"])
    info = dict(rows_sha256=manifest["rows_sha256"], salman_revision=provenance["commit"],
                study_totals={field: sum(summary[field] for summary in summaries.values()) for field in FIELDS},
                local_delivery_count=local_delivery_count, salman_execution=SALMAN_EXECUTION,
                verified_declaration_files=len(source_files) - 1, verified_discovery_module=DISCOVERY_FILE,
                matched_tasks=len(catalogs), tasks_with_multiple_observed_catalogues=sum(len(v) > 1 for v in catalogs.values()),
                unmatched_local_business_deliveries=sum(r["unmatched_local_business_deliveries"] or 0 for r in by_trial),
                method=[
        "Dispatched counts are business call attempts forwarded to the task runtime and recorded in the original trace or pinned Salman export. Runtime budget refusals are counted explicitly within those attempts. Reaching the tool handler is not assumed. Event indices are zero-based within the respective trace array.",
        "Local dispatches are joined in order to saved same-turn offered tool definitions and canonical action arguments. Remaining undelivered actions are counted separately.",
        "For Salman, exports do not include same-turn offered schema lists. Reconstruct the declared business schemas from the recorded execution revision, the shared task tool allowlist and the verified curation discovery module. Require exact equality with every locally recorded public catalogue observed on the identical task. A name absent from all observed catalogues is unoffered. If catalogues disagree on presence or schema, the affected check is unassessable. These offer checks are task-matched reconstructions.",
        "Names are exact canonical dispatch names after adapter alias translation. Validate the JSON argument object using the offered Draft 2020-12 parameter schema, without optional format annotations. Only known names with available schemas enter conditional argument validity.",
        "Normal return, explicit error, and unknown are measured from the paired tool result. Success of the workflow, choice of an appropriate tool, and correctness of a schema-valid value require separate evidence.",
        "Terminal agent errors are classified by the recorded native adapter reason. Proposed native functions from that terminal output, including dialogue functions, are counted separately from dispatched business calls. Empty captures are distinguishable from missing records. A mixed-output rejection may involve business functions, communication functions, or both.",
        "An empty exported trace is usable for a zero business-call count only when the separately recorded native call counter corroborates zero. Empty histories do not supply ordered events.",
        "All-dispatched-valid trials require at least one recorded business tool call. No-call trials have no call-level denominator. Infrastructure exclusions remain in assignment counts only.",
    ])
    (output / "method.json").write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(info["study_totals"], sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--salman-repo", type=Path, required=True, help="Local clone with all pinned evidence objects")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    evaluate(args.study, args.salman_repo, args.output or args.study / "reports/tool-calling/trace-diagnostics")
