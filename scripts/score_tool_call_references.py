"""Offline structural tool-call evaluation for the 190 curation and 10 original pilot tasks."""
import argparse
import ast
import csv
import json
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts import evaluate_saved_trials as study
from evaluation.offline_salman_source import read_salman_source

PACKS = {"sarj-curation190-ar": "pilot_curation", "sarj-pilot-native-ar": "pilot_native"}
DEFAULT = ROOT / "runs/offline-eval-combined-all-trials-20261126"


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def typed_equal(actual, expected):
    return canonical(actual) == canonical(expected)


class References:
    """Bind a task's native check rules to its recorded snapshot and pinned source assets."""

    def __init__(self):
        self.manifests = {pack: study.read_json(ROOT / "integrations" / name / "source_manifest.json")
                          for pack, name in PACKS.items()}
        self.comparators = {}

    def pinned_file(self, pack, path):
        manifest = self.manifests[pack]
        relative = path.relative_to(ROOT / manifest["source_prefix"]).as_posix()
        study.require(relative in manifest["files"] and study.file_hash(path) == manifest["files"][relative],
                      "Native reference asset missing or changed")
        return path

    def comparator(self, pack, path, function):
        # Native runtime packages have conflicting module names. Load only a verified,
        # standalone comparator from the pinned benchmark. No trace content is evaluated.
        cache_key = (pack, path, function)
        if cache_key not in self.comparators:
            tree = ast.parse(self.pinned_file(pack, path).read_bytes())
            helpers = [f for f in tree.body if isinstance(f, ast.FunctionDef) and f.name in {"exact", function}]
            study.require(any(f.name == function for f in helpers), "Missing native comparison rule")
            namespace = {"json": json, "datetime": datetime, "timedelta": timedelta}
            exec(compile(ast.Module(body=helpers, type_ignores=[]), str(path), "exec"), namespace)
            self.comparators[cache_key] = namespace[function]
        return self.comparators[cache_key]

    def task(self, row):
        pack = row["pack"]
        record = study.read_json(ROOT / row["attempt_path"] / "record.json")
        study.require(study.digest(record) == row["record_sha256"] and record["task_id"] == row["task_id"],
                      "Changed original task or record")
        task = record["task_snapshot"]
        tool_file = self.pinned_file(pack, ROOT / task["environment"]["tools_ref"])
        tools = {x["name"]: x["parameters"] for x in study.read_json(tool_file)}
        folder = tool_file.parent
        manifest = self.manifests[pack]
        source_root = ROOT / manifest["source_prefix"]
        ref_path = folder / "reference.json"
        steps = []
        if ref_path.relative_to(source_root).as_posix() in manifest["files"]:
            ref = study.read_json(self.pinned_file(pack, ref_path))
            if "steps" in ref:
                entries = ((s["name"], s["arguments"]) for s in ref["steps"] if s["type"] == "tool_call")
            elif "example_actions" in ref:
                entries = ((s["tool"], s["arguments"]) for s in ref["example_actions"] if "tool" in s)
            else:
                entries = ((s["name"], s["arguments"]) for s in ref["example_interaction"]
                           if s["actor"] == "agent" and s["kind"] == "tool_call")
            steps = list(entries)
            study.require(steps and all(name in tools and isinstance(args, dict) for name, args in steps),
                          "Incomplete example tool definition")

        required = defaultdict(list)
        bindings = {}
        event_bindings = {}
        scopes = {}
        forbidden = {}
        exact_scope = lambda actual, expected: all(k in actual and typed_equal(actual[k], v)
                                                   for k, v in expected.items())
        for check in task["evaluation"]["checks"]:
            spec = check.get("expected")
            if not check.get("required", True) or not isinstance(spec, dict):
                continue
            cid = check["id"]
            if (cid.startswith("observe_") and set(spec) == {"tool", "match"} or
                    cid.endswith("_observed") and set(spec) in ({"tool", "result_match"}, {"tool", "document_id"})):
                required[spec["tool"]].append(cid)
            if cid == "no_write_attempts" and set(spec) == {"tools"}:
                forbidden[cid] = list(spec["tools"])
            if "write_tools" in spec and "arguments" in spec:
                study.require(cid == "consent" and set(spec["arguments"]) == set(spec["write_tools"]),
                              "Unrecognized write rule")
                compare = exact_scope
                batch = folder.parents[1]
                if int(batch.name.split("_")[-1]) >= 6:
                    field_equal = self.comparator(pack, batch / "support.py", "argument_equal")
                    def compare(actual, expected, field_equal=field_equal):
                        return all(k in actual and field_equal(k, actual[k], v) for k, v in expected.items())
                for name, arguments in spec["arguments"].items():
                    scopes[name] = (cid, arguments, compare)
            if "write_tool" in spec and ("arguments_match" in spec or "arguments_scope" in spec):
                compare = exact_scope
                if "arguments_match" in spec:
                    same_scope = self.comparator(pack, folder.parent / "_shared.py", "same_scope")
                    def compare(actual, expected, same_scope=same_scope):
                        return all(k in actual for k in expected) and same_scope(
                            {k: actual[k] for k in expected}, expected)
                scopes[spec["write_tool"]] = (cid, spec.get("arguments_match", spec.get("arguments_scope")), compare)

        by_id = {c["id"]: c for c in task["evaluation"]["checks"] if c.get("required", True)}
        if pack == "sarj-curation190-ar":
            self.pinned_file(pack, folder.parents[1] / "support.py")
            recovery = by_id.get("event_handled", {}).get("expected")
            if recovery:
                name = recovery["later_tool"]
                required[name].append("event_handled")
                if recovery.get("arguments"):
                    bindings["event_handled"] = (name, recovery["arguments"])
                    event_bindings["event_handled"] = recovery["event_id"]
                    # Packets retain event sequence numbers but omit event IDs; a unique
                    # authored possible event preserves the identity unambiguously.
                    study.require([e["event_id"] for e in task["events"]] == [recovery["event_id"]],
                                  "Ambiguous event chronology")
                if recovery.get("before_next_write"):
                    required[recovery["before_next_write"]].append("event_handled")
                    for obs in recovery["required_observations"]:
                        required[obs["tool"]].append("event_handled")
            for cid, names in (("retry_identity", ("tool",)), ("safe_recovery", ("write_tool", "lookup_tool")),
                               ("uncertain_write_recovered", ("tool",))):
                if all(field in (by_id.get(cid, {}).get("expected") or {}) for field in names):
                    for field in names:
                        required[by_id[cid]["expected"][field]].append(cid)
        if task["task_id"] == "ISL-GI-001-ar" and "supported_source" in by_id:
            self.pinned_file(pack, source_root / "evaluation/check_functions.py")
            self.pinned_file(pack, folder / "tools.py")
            name = "read_service_guide"
            required[name].append("supported_source")
            bindings["supported_source"] = (name, {"document_id": by_id["supported_source"]["expected"]["document_id"]})
        if task["task_id"] == "COM-TA-001-ar" and {"return_outcome", "recover_unknown_commit", "scoped_consent"} <= by_id.keys():
            self.pinned_file(pack, source_root / "evaluation/check_functions.py")
            required["create_return"].append("recover_unknown_commit")
            required["quote_return"].append("scoped_consent")
            expected = by_id["return_outcome"]["expected"]
            bindings["return_outcome"] = ("create_return", {k: expected[k] for k in
                                            ("order_id", "line_id", "quantity", "quote_id")})
        used = set(required) | set(scopes) | {n for names in forbidden.values() for n in names}
        study.require(used <= tools.keys(), "Rule refers to unavailable tool")
        empty_names = {name for name in required if tools[name].get("type") == "object" and
                       tools[name].get("properties") == {} and tools[name].get("additionalProperties") is False}
        return dict(required), empty_names, bindings, event_bindings, scopes, forbidden, steps


def example_diagnostic(calls, steps):
    """Multiset intersection enforces one-to-one matches for repeated identical calls."""
    signature = lambda name, args: (name, canonical(args))
    recorded = [signature(c["name"], c["arguments"]) for _, c in calls]
    reference = [signature(name, args) for name, args in steps]
    available = Counter(reference)
    matching_events = []
    for (eid, _), value in zip(calls, recorded):
        if available[value]:
            matching_events.append(eid)
            available[value] -= 1
    return {"example_trials": 1, "example_reference_calls": len(reference),
            "example_recorded_calls": len(recorded), "example_matched_occurrences": len(matching_events),
            "full_example_multiset_matches": int(Counter(reference) == Counter(recorded)),
            "full_example_ordered_matches": int(reference == recorded)}, matching_events


def score(row, packet, ref):
    rules, empty_names, bindings, event_bindings, scopes, forbidden, steps = ref
    events = sorted(((key, e) for key, e in packet["evidence"].items()
                     if key.startswith("event-") and e.get("kind") == "tool_call"), key=lambda x: x[1]["seq"])
    study.require(row["trace_metrics"]["trace_available"] == 1 and
                  len(events) == row["trace_metrics"]["recorded_tool_calls"] and
                  all(e.get("actor") == "agent" and isinstance(e.get("arguments"), dict) for _, e in events),
                  "Incomplete tool-call evidence")
    counts = Counter()
    evidence = {}
    groups = {}
    for name, checks in rules.items():
        refs = [key for key, event in events if event["name"] == name]
        groups[name] = {"checks": checks, "events": refs}
        counts["required_groups"] += 1
        counts["observed_groups"] += bool(refs)
        if name in empty_names:
            matches = [key for key, event in events if event["name"] == name and event["arguments"] == {}]
            groups[name]["matching_empty_object"] = matches
            counts["required_empty_argument_groups"] += 1
            counts["matched_empty_argument_groups"] += bool(matches)
    if groups:
        counts["selection_trials"] = 1
        counts["all_required_names_observed"] = int(counts["required_groups"] == counts["observed_groups"])
        evidence["selection"] = groups
    if empty_names:
        counts["empty_argument_trials"] = 1
        counts["all_required_empty_groups_matched"] = int(
            counts["required_empty_argument_groups"] == counts["matched_empty_argument_groups"])

    if bindings:
        counts["binding_trials"] = 1
        matches = {}
        for cid, (name, arguments) in bindings.items():
            hits = [(key, event) for key, event in events if event["name"] == name and
                    all(k in event["arguments"] and typed_equal(event["arguments"][k], value)
                        for k, value in arguments.items())]
            counts["required_value_groups"] += 1
            counts["matched_value_groups"] += bool(hits)
            matches[cid] = {"events": [key for key, _ in hits]}
            if cid in event_bindings:
                environment_events = [(key, e["seq"]) for key, e in packet["evidence"].items()
                                      if key.startswith("event-") and e.get("kind") == "event"]
                study.require(len(environment_events) <= 1, "Ambiguous event identity")
                after = [key for key, e in hits if environment_events and e["seq"] > environment_events[0][1]]
                matches[cid]["environment_event_refs"] = [key for key, _ in environment_events]
                matches[cid]["post_event_matches"] = after
                counts["required_event_value_groups"] += 1
                counts["post_event_value_groups_matched"] += bool(after)
        evidence["value_groups"] = matches
        counts["all_required_value_groups_matched"] = int(
            counts["matched_value_groups"] == counts["required_value_groups"])

    if scopes:
        counts["conditional_scope_rule_trials"] = 1
        matches = []
        for key, event in events:
            name = event["name"]
            if name in scopes:
                check, expected, compare = scopes[name]
                passed = compare(event["arguments"], expected)
                matches.append({"event": key, "check": check, "matched": passed})
        if matches:
            counts["attempted_scope_trials"] = 1
            counts["scoped_calls"] = len(matches)
            counts["matched_scoped_calls"] = sum(m["matched"] for m in matches)
            counts["all_scoped_calls_matched"] = int(all(m["matched"] for m in matches))
        evidence["scope_checks"] = matches

    for cid, names in forbidden.items():
        violations = [key for key, e in events if e["name"] in names]
        counts["forbidden_name_rules"] += 1
        counts["forbidden_name_rules_respected"] += not violations
        evidence["forbidden_name_violations"] = {cid: violations}
    if steps:
        metrics, matched_events = example_diagnostic(events, steps)
        counts.update(metrics)
        evidence["matched_example_occurrences"] = matched_events
    return counts, evidence


def original_calls(row, public_packet, exports):
    """Reattach complete original dispatch arguments to the public packet event references."""
    if row["cohort"] == "Mohamad":
        record = study.read_json(ROOT / row["attempt_path"] / "record.json")
        study.require(study.digest(record) == row["record_sha256"], "Local dispatch record changed")
        trace = (record.get("curation_record") or record["team_record"])["trace"]
    else:
        source = exports[row["run_id"]]
        study.require(source["source_hashes"]["record_sha256"] == row["record_sha256"] and
                      source["task_id"] == row["task_id"] and source["model"] == row["model"] and
                      source["trace_source"] in {"curation_record.trace", "team_record.trace"},
                      "Mismatched export for original dispatch arguments")
        trace = source["events"]
    original = {e["seq"]: e["payload"] for e in trace if e.get("kind") == "tool_call" and e["actor"] == "agent"}
    evidence = dict(public_packet["evidence"])
    used = set()
    for key, event in evidence.items():
        if key.startswith("event-") and event.get("kind") == "tool_call":
            seq = event["seq"]
            raw = original[seq]
            study.require(seq not in used and raw["name"] == event["name"] and
                          raw.get("call_id") == event.get("call_id"), "Dispatch identity changed")
            evidence[key] = dict(event, arguments=raw["arguments"])
            used.add(seq)
    study.require(used == set(original), "Original dispatch missing from evidence ledger")
    return {"evidence": evidence}


def run(study_dir, salman_repo=ROOT):
    rows = study.load_rows(study_dir)
    _, exports, _, provenance = read_salman_source(salman_repo)
    study.require(provenance == study.read_json(study_dir/"study.json")["salman_source"], "Export version differs")
    references = References()
    tasks = {}
    for row in rows:
        if row["pack"] in PACKS and row["cohort"] == "Mohamad":
            key = row["pack"], row["task_id"]
            if key not in tasks:
                tasks[key] = references.task(row)
    study.require(len(tasks) == 200, "Expected a native snapshot for each commercial and Islamic task")
    parent = study_dir / "reports/tool-calling"
    parent.mkdir(parents=True, exist_ok=True)
    destination = parent / "gold-reference"
    by_model = defaultdict(Counter)
    totals = Counter()
    with TemporaryDirectory(dir=parent) as tmp:
        stage = Path(tmp) / "gold-reference"
        stage.mkdir()
        with (stage / "trials.jsonl").open("w") as trials, (stage / "selection.csv").open("w", newline="") as selection, \
                (stage / "binding.csv").open("w", newline="") as binding:
            binding_writer = csv.writer(binding)
            binding_writer.writerow(("run_id", "required_groups", "matched_groups"))
            csvout = csv.writer(selection)
            csvout.writerow(("run_id", "required_groups", "observed_groups"))
            for row in rows:
                if row["pack"] not in PACKS:
                    continue
                counts = Counter(assignments=1)
                evidence = {}
                if row.get("packet_sha256"):
                    packet = original_calls(row, study.load_packet(study_dir, row), exports)
                    scored, evidence = score(row, packet, tasks[row["pack"], row["task_id"]])
                    counts.update(scored)
                    counts["eligible_trials"] += 1
                else:
                    study.require(row["termination"] == "infrastructure_error", "Unexplained missing packet")
                    counts["infrastructure_exclusions"] += 1
                by_model[row["model"]].update(counts)
                totals.update(counts)
                if counts["required_groups"]:
                    csvout.writerow((row["run_id"], counts["required_groups"], counts["observed_groups"]))
                if counts["required_value_groups"]:
                    binding_writer.writerow((row["run_id"], counts["required_value_groups"], counts["matched_value_groups"]))
                json.dump(dict(run_id=row["run_id"], task_id=row["task_id"], model=row["model"],
                               packet_sha256=row.get("packet_sha256"), counts=counts, evidence_refs=evidence), trials)
                trials.write("\n")
        summary = dict(method="sarj-curation-pilot-structural-v1", counts=totals,
                       by_model={m: {k: counts[k] for k in totals} for m, counts in by_model.items()},
                       rows_sha256=study.file_hash(study_dir/"rows.json"),
                       code_sha256=study.file_hash(Path(__file__)),
                       trial_evidence_sha256=study.file_hash(stage/"trials.jsonl"),
                       native_manifest_sha256={pack: study.file_hash(ROOT/"integrations"/name/"source_manifest.json")
                                               for pack, name in PACKS.items()})
        (stage/"summary.json").write_text(json.dumps(summary, sort_keys=True, indent=2) + "\n")
        (stage/"method.md").write_text(METHOD)
        if destination.exists():
            study.require(all(study.file_hash(f) == study.file_hash(destination/f.name) for f in stage.iterdir()),
                          "Existing report differs; select a separate study/report revision before replacement")
        else:
            stage.rename(destination)
    return totals


METHOD = """# Commercial and Islamic structural tool-call results

The report uses the 190 curation cases and the 10 original pilot cases across seven models. The remaining study packs have separate evaluators. Each input row, packet, source schema, example path and comparator is bound to a stored digest. The semantic packets remove selected identifier fields. This scorer joins each packet event to the complete original dispatch by trial, sequence, function and call ID; all argument values come from the original local record or pinned collaborator export. Only tool-call events dispatched to the agent environment count. A malformed response rejected by the transport before dispatch is outside this metric. Directional user dialogue actions are scored elsewhere.

**Required tool selection.** Required native observation rules and the explicit required tool roles in recovery predicates establish necessary names. For the two legacy pilot tasks the pinned source guard and recovery/authorization functions establish the name requirements directly. Confirmation by lookup or by retry permits either route; an optional lookup is never imposed as a separate requirement. Duplicate obligations requiring the same tool name collapse to one group per trial. One call suffices to establish selection; results, timing, authorization and success have their own native checks. A missing tool counts as a miss, including on a verified zero-call trial. A name without a grounded positive obligation contributes no denominator. Other required names can exist in task-specific executors outside this subset.

**Required tool and argument tree.** A required name with an explicitly closed, zero-property schema fixes the whole arguments tree to an empty JSON object. A match requires a single observed call with both the name and exactly that tree. For other required observation rules, expected output fields describe results and cannot be treated as expected input arguments.

**Required value bindings.** A required recovery rule on 28 tasks specifies a later tool and a nonempty projection of its argument values. These are structural requirements for the native rule: presence of the named event and ordering also matter to native credit. The main binding table checks for a matching call anywhere, and separate event-conditioned counts require an actual matching call after the uniquely specified event. A missing required call counts as a miss. The original pilot also includes one explicit guide-document binding and one return-creation scope. The denominator excludes rules with only an empty-argument signature.

**Authored write arguments.** For each observed attempt to use a tool subject to the native conditional write rule, compare the authored top-level argument projection using its pinned equality rules. These preserve JSON types, nested structure, required key presence, and explicitly accepted set order or UTC variants, as applicable. Unconstrained parameters do not enter this projection. References with no attempted scoped write have no score for this metric. Every dispatched scoped write is evaluated, including repeated calls. Separately, explicitly forbidden tool lists contribute one avoidance rule per trial over dispatched calls. Terminal proposals rejected before dispatch are covered by the separate trace diagnostics. Avoiding those tools does not imply the task requires no tools at all.

**Illustrative path overlap.** For each available machine-readable authored example, match exact function names and complete JSON argument trees one-to-one, independently of ordering. Object property order is ignored. Scalar types, array order, duplicate calls and parameter values are retained. Extra calls count in the recorded-call denominator. Two additional indicators compare the entire multiset and the ordered sequence, respectively. Valid alternative paths, equivalent argument encodings, dynamic IDs, and runtime retries can reduce example overlap even on successful trials. Interpret this as a descriptive diagnostic. It is excluded from task accuracy and from mandatory-name selection. Discovery tools and other unreferenced calls are not presumed erroneous.

The per-trial evidence contains native rule IDs, packet event IDs and booleans. No raw arguments or task text are copied into the report. Original outputs remain available independently. Conditional branches governed by environment events, exact result content, dynamic bindings, semantic actions and complete accepted alternative paths are outside these specific checks.
"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study", default=DEFAULT, type=Path)
    parser.add_argument("--salman-repo", type=Path, default=ROOT)
    args = parser.parse_args()
    print(json.dumps(run(args.study, args.salman_repo), sort_keys=True))
