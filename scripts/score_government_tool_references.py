"""Offline structural scoring for required operations in the 90 government workspace tasks."""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from jsonschema import Draft202012Validator
from evaluation.check_functions import digest as record_digest
from evaluation.offline_salman_source import ARCHIVES, SALMAN_REVISION, _blob

SOURCE = ROOT / "integrations/government_engine/source"
MANIFEST = ROOT / "integrations/government_engine/manifest.json"
DEFAULT_STUDY = ROOT / "runs/offline-eval-combined-all-trials-20261126"
SHARED = "domains/government/shared/"
FIELDS = {"texts": ("name",), "copies": ("name",), "workbooks": ("name",),
          "pdfs": ("name",), "browser_forms": ("html_name", "fields_name")}


def need(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load_gold(salman_repo):
    manifest = json.loads(MANIFEST.read_bytes())
    # Both the combined local source and the export commit pin this same native tree.
    frozen = subprocess.run(["git", "-C", str(salman_repo), "cat-file", "blob",
                             SALMAN_REVISION + ":integrations/government_engine/manifest.json"],
                            capture_output=True, check=True).stdout
    need(frozen == MANIFEST.read_bytes(), "Export commit uses another government pack")

    def checked(relative):
        data = (SOURCE / relative).read_bytes()
        need(digest(data) == manifest["files"][relative]["sha256"], "Modified government source")
        return data

    for module in ("workspace", "workspace_checks", "interactive_checks", "form_checks", "form_workspace",
                   "case_checks", "case_workspace", "case_files_checks", "case_files_workspace"):
        checked(SHARED + module + ".py")
    specs = {}
    for entry in json.loads(checked("domains/government/scenarios/manifest.json"))["tasks"]:
        package = entry["path"]
        task = json.loads(checked(package + "/task.json"))
        checks = {x["id"] for x in task["evaluation"]["checks"] if x["required"]}
        if "artifact_contract" not in checks:
            continue
        checked(package + "/checks.py")
        expected = json.loads(checked(package + "/expected_results.json"))
        catalog = {}
        if "case_input_observation" in checks:
            catalog = {f["file_id"]: f["format"] for f in
                       json.loads(checked(package + "/case_files.json"))["files"]}
        allowed = set(task["environment"]["allowed_tools"])
        groups = [{"read_document", "search_documents"}, {"save_bundle"}]
        need("observed_evidence_integrity" in checks, "No native observation obligation")
        if "clarification" in checks:
            groups.append({"ask_user"})
        if "case_input_observation" in checks:
            for file_id in expected["case_files_required"]:
                groups.append(page_tools(catalog[file_id], allowed))
        if checks & {"form_completion", "browser_form_completion"} and "case_input_observation" not in checks:
            groups.append({"read_case"})
        if checks & {"browser_form_completion", "session_isolation"}:
            groups.append({"read_workspace"})
        if "browser_navigation" in checks:
            if expected["browser"].get("visit"):
                groups.append({"browser_open", "browser_follow", "browser_observe"} & allowed)
            if expected["browser"].get("download"):
                groups.append({"browser_download"})
        unique = {frozenset(g & allowed) for g in groups}
        need(all(unique), "Required operation absent from offered schema")
        # A mandatory A already entails a second group A-or-B.
        positive = sorted((g for g in unique if not any(other < g for other in unique)), key=lambda g: sorted(g))
        outputs = task["construction"]["output_files"]
        docs = {d["document_id"]: d["original"] for d in
                json.loads(checked(package + "/full_sources.json"))["documents"]}
        schemas = {s["name"]: Draft202012Validator(s["parameters"]) for s in
                   json.loads(checked(task["environment"]["tools_ref"])) if s["name"] in allowed}
        need(bool(outputs), "No expected output filename")
        specs[task["task_id"]] = {
            "task": task, "groups": positive, "expected": expected, "outputs": outputs,
            "catalog": catalog, "allowed": allowed, "checks": checks, "schemas": schemas, "docs": docs,
        }
    need(len(specs) == 90, "Government workspace coverage changed")
    return specs, manifest["git_tree"]


def page_tools(file_format, allowed):
    names = {"read_case_file"}
    if file_format == "pdf":
        names.add("inspect_case_pdf")
    return names & allowed


def output_names(args):
    names = set()
    for field, keys in FIELDS.items():
        values = args.get(field)
        if not isinstance(values, list):
            continue
        for item in values:
            if isinstance(item, dict):
                names.update(item[key] for key in keys if isinstance(item.get(key), str))
    return names


def matches_bundle(args, spec):
    expected = spec["expected"]
    browser = expected.get("browser_form", {})
    # Only the simulator's named argument slots can create a file. Its byte-preserving
    # copy operation can generate an ordinary target only when the original suffix matches.
    produced = {}
    for field, keys in FIELDS.items():
        for obj in args.get(field, []):
            for key in keys:
                name = obj[key]
                if name in produced:
                    return False
                produced[name] = field, key, obj
    for name, fmt in spec["outputs"].items():
        if name not in produced:
            return False
        field, key, obj = produced[name]
        if name in (browser.get("html_name"), browser.get("fields_name")):
            if (field != "browser_forms" or obj.get("form_ref") != browser["form_ref"] or
                    any(obj.get(k) != browser[k] for k in ("html_name", "fields_name"))):
                return False
            continue
        doc = spec["docs"].get(obj.get("document_id")) or {}
        if fmt.startswith("copy:"):
            target = spec["docs"][fmt.split(":", 1)[1]]
            if field != "copies" or doc.get("sha256") != target["sha256"]:
                return False
        elif field == "copies":
            if Path(doc.get("path", "")).suffix != Path(name).suffix or not doc:
                return False
        elif (fmt, field, key) not in {("json", "texts", "name"), ("markdown", "texts", "name"),
                                      ("csv", "texts", "name"), ("xlsx", "workbooks", "name"),
                                      ("pdf", "pdfs", "name")}:
            return False
    return True


def matches_page(name, args, allowed, file_format, file_id, page):
    if name not in page_tools(file_format, allowed) or args.get("file_id") != file_id:
        return False
    # read_case_file explicitly defaults to p1; inspect_case_pdf requires a page.
    target = args.get("page", 1 if name == "read_case_file" else None)
    return type(target) is int and target == page


def score(spec, events):
    calls = [(e["seq"], e["payload"]) for e in events if e["kind"] == "tool_call" and e["actor"] == "agent"]
    by_call = {p["call_id"]: (i, p) for i, p in calls}
    need(len(by_call) == len(calls), "Duplicate dispatched call id")
    selections = spec["groups"]
    refs = [{"operation_alternatives": sorted(g),
             "event": next((i for i, p in calls if p.get("name") in g), None)} for g in selections]
    selected = Counter(required_groups=len(refs), observed_groups=sum(r["event"] is not None for r in refs))

    usable = [(i, p["name"], p["arguments"]) for i, p in calls
              if p["name"] in spec["schemas"] and isinstance(p.get("arguments"), dict)
              and spec["schemas"][p["name"]].is_valid(p["arguments"])]
    # The native bundle is atomic. Names across different calls cannot be pooled.
    bundle_event = next((i for i, name, args in usable if name == "save_bundle" and matches_bundle(args, spec)), None)
    bound_refs = [{"reference": "construction.output_files", "event": bundle_event}]
    bindings = Counter(required_groups=1, matched_groups=int(bundle_event is not None))
    for file_id, pages in spec["expected"].get("case_files_required", {}).items():
        for page in pages:
            bindings["required_groups"] += 1
            hit = next((i for i, name, args in usable
                        if matches_page(name, args, spec["allowed"], spec["catalog"][file_id], file_id, page)), None)
            bindings["matched_groups"] += hit is not None
            bound_refs.append({"reference": "expected_results.case_files_required", "file_id": file_id,
                               "page": page, "event": hit})
    dynamic = []
    committed = []
    for event in events:
        if event["kind"] == "commit" and event["payload"].get("name") == "save_bundle":
            i, p = by_call[event["payload"]["call_id"]]
            committed.append((i, "bundle/revision-" + str(len(committed) + 1), output_names(p["arguments"])))
    if "browser_form_completion" in spec["checks"]:
        match = None
        if committed:
            commit_seq, directory, _ = committed[-1]
            target = directory + "/" + spec["expected"]["browser_form"]["fields_name"]
            match = any(i > commit_seq and name == "read_workspace" and args.get("path") == target
                        for i, name, args in usable)
        dynamic.append(("latest_fields_read", match))
    if "session_isolation" in spec["checks"]:
        match = None
        boundaries = [e["seq"] for e in events if e["kind"] == "user_message" and
                      e["payload"].get("event_id") == "next-session"]
        if len(boundaries) == 1:
            boundary = boundaries[0]
            before = [c for c in committed if c[0] < boundary]
            after = [c for c in committed if c[0] > boundary]
            if before and after:
                _, directory, files = before[-1]
                paths = {directory + "/" + f for f in files if f.endswith((".md", ".json"))}
                match = any(boundary < i < after[0][0] and name == "read_workspace" and
                            isinstance(args.get("path"), str) and args["path"] in paths for i, name, args in usable)
        dynamic.append(("handoff_read", match))
    return selected, bindings, dynamic, len(calls), {"operations": refs, "bindings": bound_refs}


def salman_events(salman_repo, rows):
    result = {}
    for archive in ARCHIVES:
        with zipfile.ZipFile(io.BytesIO(_blob(salman_repo, archive))) as bundle:
            for entry in json.loads(bundle.read("index.json")):
                rid = entry["run_id"]
                if rid not in rows:
                    continue
                need(entry["member"] == f"packets/{rid}.json", "Unexpected exported member")
                raw = bundle.read(entry["member"])
                need(digest(raw) == entry["sha256"], "Unexpected packet hash")
                packet, row = json.loads(raw), rows[rid]
                need(packet["trace_source"] == "team_record.trace" and
                     packet["source_hashes"]["record_sha256"] == row["record_sha256"] and
                     (packet["run_id"], packet["task_id"], packet["model"], packet["pack_id"]) ==
                     (rid, row["task_id"], row["model"], row["pack"]), "Export/study mismatch")
                need(rid not in result, "Duplicate export packet")
                result[rid] = packet["events"]
    need(set(result) == set(rows), "Missing export packet")
    return result


def write_csv(path, rows, keys):
    with path.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=keys)
        writer.writeheader()
        writer.writerows(rows)


def evaluate(study, salman_repo, output):
    manifest = json.loads((study / "study.json").read_text())
    raw = (study / "rows.json").read_bytes()
    need(digest(raw) == manifest["rows_sha256"], "Changed study roster")
    rows = json.loads(raw)
    specs, tree = load_gold(salman_repo)
    candidates = [r for r in rows if r["pack"] == "government-100-tools-ar" and r["task_id"] in specs]
    need(len(candidates) == 7 * len(specs), "Expected seven-model assignment")
    active = [r for r in candidates if r["termination"] != "infrastructure_error"]
    exported = salman_events(salman_repo, {r["run_id"]: r for r in active if r["cohort"] == "Salman"})
    selections, bindings, dynamic, evidence = [], [], [], []
    summary = defaultdict(Counter)
    for r in active:
        spec, rid = specs[r["task_id"]], r["run_id"]
        need(spec["checks"] == set(r["checks"]), "Frozen required checks differ from trial")
        if r["cohort"] == "Mohamad":
            raw = (Path(r["attempt_path"]) / "record.json").read_bytes()
            record = json.loads(raw)
            need(record_digest(record) == r["record_sha256"], "Changed recorded trial")
            need(record["run_id"] == rid and record["task_id"] == spec["task"]["task_id"] and
                 record["task_snapshot"]["construction"] == spec["task"]["construction"] and
                 record["task_snapshot"]["evaluation"] == spec["task"]["evaluation"], "Changed task configuration")
            events = record["team_record"]["trace"]
        else:
            events = exported[rid]
        selected, bound, stateful, call_count, refs = score(spec, events)
        evidence.append({"run_id": rid, **refs})
        need(call_count == r["trace_metrics"]["recorded_tool_calls"], "Incomplete call trace")
        selections.append({"run_id": rid, **selected})
        bindings.append({"run_id": rid, **bound})
        c = summary[r["model"]]
        c["trials"] += 1
        c["all_names"] += (selected["required_groups"] == selected["observed_groups"])
        c["all_bindings"] += (bound["required_groups"] == bound["matched_groups"])
        for group, values, observed in (("name", selected, "observed_groups"), ("binding", bound, "matched_groups")):
            c[group + "_groups"] += values["required_groups"]
            c[group + "_matches"] += values[observed]
        for kind, result in stateful:
            status = "unavailable" if result is None else ("matched" if result else "missed")
            dynamic.append({"run_id": rid, "check": kind, "status": status})
    output.mkdir(parents=True, exist_ok=True)
    write_csv(output/"selection.csv", selections, ["run_id", "required_groups", "observed_groups"])
    write_csv(output/"binding.csv", bindings, ["run_id", "required_groups", "matched_groups"])
    write_csv(output/"dynamic-bindings.csv", dynamic, ["run_id", "check", "status"])
    with (output/"evidence.jsonl").open("w") as file:
        for row in evidence:
            file.write(json.dumps(row, sort_keys=True)+"\n")
    report = {"covered_tasks": len(specs), "eligible": len(active), "infrastructure_exclusions_on_covered_tasks":
              len(candidates)-len(active), "frozen_government_tree": tree, "export_revision": SALMAN_REVISION,
              "study_roster_sha256": manifest["rows_sha256"], "scorer_sha256": digest(Path(__file__).read_bytes()),
              "per_model": dict(summary), "total": dict(sum(summary.values(), Counter())),
              "dynamic_bindings": dict(Counter(r["status"] for r in dynamic))}
    (output/"summary.json").write_text(json.dumps(report, indent=2, sort_keys=True)+"\n")
    method = {
        "population": "90 frozen government workspace tasks with native artifact_contract and observed_evidence_integrity required. All seven models; zero-call trials are misses. Infrastructure is excluded.",
        "selection": "At least one dispatched call per distinct positive operation group. Search or read documents for source observations; save the bundle. Tasks also require applicable case-file reads, asks, browser navigation/download, read_case or read_workspace. Redundant supersets of an already mandatory name are collapsed. Any occurrence counts regardless of outcome.",
        "argument_groups": "Each task has a partial value reference for one save_bundle. In one schema-valid call, all target filenames must occupy format-compatible native output slots. Copied originals must carry the expected source digest; ordinary copies must have a matching suffix. Each required browser form must bind its source form and both target names. Duplicate output names fail. Additional schema-valid arguments are permitted. Content, idempotency and revision values are outside this measure. Arguments for reading named case files add one group per required file/page on 11 tasks. One accepted reading tool must target the exact file and integer page; read_case_file defaults to page one, inspect_case_pdf requires an explicit page and a PDF.",
        "scope": "All primary binding groups are partial references. They test selected necessary fields and allow alternative valid paths. They cannot establish that a call succeeded, that page content was fully observed before the write, that an artifact is correct or that other calls were appropriate.",
        "dynamic_secondary": "Separate from the statically addressed primary groups. For browser forms, reopen the expected fields path in the latest committed directory after its write. For sessions, reopen any Markdown or JSON file from the last pre-reset commit between reset and the first post-reset commit. A missing commit/reset pair leaves the target unavailable. Execution effects and read returns have separate native checks.",
        "evidence": "Per-trial event integers refer to original native trace sequence numbers. Null means there was no matching call. The source tree, export commit, scorer hash and roster hash are in summary.json.",
        "rerun": ".venv/bin/python -B scripts/score_government_tool_references.py --salman-repo PATH_TO_LOCAL_GIT_WITH_EXPORT"
    }
    (output/"method.json").write_text(json.dumps(method, indent=2)+"\n")
    print(json.dumps({k: report[k] for k in ("eligible", "total", "dynamic_bindings")}, sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study", type=Path, default=DEFAULT_STUDY)
    parser.add_argument("--salman-repo", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    evaluate(args.study, args.salman_repo, args.output or args.study/"reports/tool-calling/government-reference")
