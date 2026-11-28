"""Score dispatched operations supported by the ten government procedure rubrics."""
import argparse
from collections import Counter
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts import evaluate_saved_trials as study
from scripts.score_government_tool_references import (
    DEFAULT_STUDY, MANIFEST, SALMAN_REVISION, SOURCE, digest, need, salman_events, write_csv,
)


def specifications(repo):
    blob = subprocess.run(["git", "-C", str(repo), "cat-file", "blob",
                           SALMAN_REVISION + ":integrations/government_engine/manifest.json"],
                          check=True, capture_output=True).stdout
    need(blob == MANIFEST.read_bytes(), "Government source manifest differs between cohorts")
    manifest = json.loads(blob)

    def checked(path):
        raw = (SOURCE / path).read_bytes()
        need(digest(raw) == manifest["files"][path]["sha256"], "Government source changed")
        return raw

    for file in ("evaluation/document_inquiry.py", "runtime/schema.py"):
        checked(file)
    specs = {}
    for entry in json.loads(checked("domains/government/scenarios/manifest.json"))["tasks"]:
        package = entry["path"]
        asset = lambda name: checked(package + "/" + name)
        task = json.loads(asset("task.json"))
        checks = {c["id"] for c in task["evaluation"]["checks"] if c["required"]}
        if "artifact_contract" in checks:
            continue
        asset("checks.py")
        asset("tools.py")
        need("observed_evidence_integrity" in checks, "Missing mandatory source observation")
        names = {"observe_source": ("read_document", "search_documents")}
        bindings = []
        if "actual_file_attachment" in checks:
            for file in ("source_data.py", "workspace.py"):
                asset(file)
            names.update(import_attachment=("import_source_file",), save_packet=("save_packet",))
            files = sorted(f["file_id"] for f in json.loads(asset("file_catalog.json"))["files"])
            need(len(files) == len(set(files)) and all(type(f) is str for f in files), "Invalid source files")
            # The Amman checker explicitly requires both authentic PDFs. The Lebanon checker
            # accepts any authentic attachment for this structural check. Relevance is separate.
            if package.endswith("/jo_amman_demolition_preparation") and len(files) == 2:
                for i, file_id in enumerate(files, 1):
                    bindings.append((f"required_attachment_{i}", "import_source_file", "file_id", [file_id]))
            elif package.endswith("/lb_identity_replacement") and len(files) == 4:
                bindings.append(("one_authentic_attachment", "import_source_file", "file_id", files))
            else:
                raise ValueError("Unreviewed packet binding")
        elif "final_artifact_bound" in checks:
            names["save_guide"] = ("save_guide",)
            initial = json.loads(asset("db.json"))
            guide = initial.get("guide", initial)
            need(type(guide["revision"]) is int and guide["revision"] == 0 and guide["versions"] == [],
                 "Unexpected guide state")
            # Native writes increment the revision exactly once per new commit.
            # The first save, correction, and two-update tasks require 1, 2, or 3 saves.
            minima = [n for rule, n in (("recovery", 1), ("correction_delivery", 2),
                                         ("scope_update_delivery", 3)) if rule in checks]
            need(len(minima) == 1, "Unreviewed save requirement")
            bindings = [(f"compare_and_swap_revision_{i}", "save_guide", "expected_revision", [i])
                        for i in range(minima[0])]
        allowed = set(task["environment"]["allowed_tools"])
        need(all(set(group) <= allowed for group in names.values()), "Mandatory operation unavailable")
        schemas = {t["name"]: Draft202012Validator(t["parameters"]) for t in json.loads(asset("tools.json"))}
        need(all(field in schemas[name].schema["required"] for _, name, field, _ in bindings),
             "Missing native argument in schema")
        specs[task["task_id"]] = dict(task=task, checks=checks, names=names, bindings=bindings, schemas=schemas)
    need(len(specs) == 10 and sum(bool(s["bindings"]) for s in specs.values()) == 5,
         "Unexpected government procedure coverage")
    return specs, manifest["git_tree"]


def score(events, spec):
    calls = [(e["seq"], e["payload"]["name"], e["payload"].get("arguments")) for e in events
             if e["kind"] == "tool_call" and e["actor"] == "agent"]
    selected = {label: [seq for seq, name, _ in calls if name in choices]
                for label, choices in spec["names"].items()}
    bound = {}
    for label, tool, field, alternatives in spec["bindings"]:
        matches = []
        for seq, name, args in calls:
            if (name == tool and isinstance(args, dict) and spec["schemas"][name].is_valid(args)
                    and any(type(args.get(field)) is type(v) and args[field] == v for v in alternatives)):
                matches.append(seq)
        bound[label] = matches
    return selected, bound, len(calls)


def evaluate(source, repo, output):
    rows = study.load_rows(source)
    specs, tree = specifications(repo)
    cohort = [r for r in rows if r["pack"] == "government-100-tools-ar" and r["task_id"] in specs]
    need(len(cohort) == 70 and set(Counter(r["task_id"] for r in cohort).values()) == {7}, "Invalid roster")
    active = [r for r in cohort if r["termination"] != "infrastructure_error"]
    archives = salman_events(repo, {r["run_id"]: r for r in active if r["cohort"] == "Salman"})
    selection, bindings, audit = [], [], []
    zero = 0
    for row in active:
        spec = specs[row["task_id"]]
        rid = row["run_id"]
        need(set(row["checks"]) == spec["checks"], "Native requirements differ from frozen row")
        if row["cohort"] == "Mohamad":
            record = study.read_json(ROOT / row["attempt_path"] / "record.json")
            need(study.digest(record) == row["record_sha256"] and record["run_id"] == rid
                 and record["task_snapshot"]["evaluation"] == spec["task"]["evaluation"], "Changed trial")
            events = record["team_record"]["trace"]
        else:
            events = archives[rid]
        names, values, n = score(events, spec)
        need(n == row["trace_metrics"]["recorded_tool_calls"] == row["metrics"]["tool_calls"],
             "Dispatch count differs from frozen native counter")
        zero += int(n == 0)
        selection.append(dict(run_id=rid, required_groups=len(names), observed_groups=sum(map(bool, names.values()))))
        if values:
            bindings.append(dict(run_id=rid, required_groups=len(values), matched_groups=sum(map(bool, values.values()))))
        audit.append(dict(run_id=rid, record_sha256=row["record_sha256"], native_tool_calls=n,
                          selection_event_seqs=names, binding_event_seqs=values))
    summary = dict(assigned=len(cohort), eligible=len(active), exclusions=len(cohort)-len(active),
                   zero_dispatch=zero, name_reference_tasks=10, value_reference_tasks=5,
                   selection_trials=len(selection), binding_trials=len(bindings),
                   name_groups=sum(r["required_groups"] for r in selection),
                   names_matched=sum(r["observed_groups"] for r in selection),
                   binding_groups=sum(r["required_groups"] for r in bindings),
                   bindings_matched=sum(r["matched_groups"] for r in bindings),
                   government_tree=tree, export_revision=SALMAN_REVISION, rows_sha256=study.file_hash(source/"rows.json"),
                   scorer_sha256=study.file_hash(Path(__file__)), method=[
                       "Each eligible trial enters name scoring including zero-dispatch trials. Retained-window requirements allow either a document read or search. Open-ended queries and document choices have no fixed argument score.",
                       "The two packet tasks require a prior authentic import and a packet save. One task allows any retained source file for its structural attachment check, while the other explicitly requires both retained files.",
                       "Three guide tasks require native compare-and-swap saves. Their distinct minimum revision operands follow from the empty initial state, a required final saved guide, and, where applicable, one or two delivered revisions. Recovery permits status checks or a same-key retry.",
                       "Value matches require one schema-valid dispatched invocation with an admissible value of the native type. The reported partial input predicates do not certify content, tool success, chronology, attachment relevance, or task success. Event references are the original native trace sequence numbers.",
                   ])
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temp:
        stage = Path(temp)/"report"
        stage.mkdir()
        write_csv(stage/"selection.csv", selection, ["run_id","required_groups","observed_groups"])
        write_csv(stage/"binding.csv", bindings, ["run_id","required_groups","matched_groups"])
        (stage/"evidence.jsonl").write_text("".join(json.dumps(r, sort_keys=True)+"\n" for r in audit))
        (stage/"summary.json").write_text(json.dumps(summary, indent=2)+"\n")
        if output.exists():
            need(all((output/p.name).read_bytes()==p.read_bytes() for p in stage.iterdir()), "Existing result differs")
        else:
            stage.rename(output)
    print(json.dumps({k:v for k,v in summary.items() if type(v) is int}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study", type=Path, default=DEFAULT_STUDY)
    parser.add_argument("--salman-repo", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    evaluate(args.study, args.salman_repo, args.output or args.study/"reports/tool-calling/government-procedures-reference")
