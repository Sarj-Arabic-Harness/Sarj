"""Score required education and healthcare business operations in the combined Sarj study."""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import sys
import tempfile

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from evaluation.offline_salman_source import read_salman_source
from integrations.curated.fhir import GET_PATIENT, GET_OBSERVATION, POST_OBSERVATION
from integrations.full500_core.bp_equivalence import same_mapping_except_bp
from scripts import evaluate_saved_trials as study
from scripts.prepare_combined_judge import DEFAULT_OUTPUT
from scripts.score_tool_trace_diagnostics import write_csv

CORE = "sarj-full500-core-ar"
PUBLISH, VERIFY = "publish_education_artifact", "get_education_artifact"
EDU = {"ES2": ("read_student_attempt", "draft_student_feedback"),
       "ET6": ("read_teaching_evidence", "draft_teaching_action_plan")}
SOURCES = ("integrations/full500_core/conversational_grading.py", "integrations/education_workflows/grading.py",
           "integrations/education_workflows/environment.py", "integrations/interactive500/pack.py",
           "integrations/curated/fhir.py", "integrations/curated/pack.py", "integrations/full500_core/bp_equivalence.py")
TOTALS = ("assigned", "excluded", "eligible", "zero_call_trials", "all_names_observed", "all_bindings_matched",
          "required_groups", "observed_groups", "matched_groups", "complete_reference_groups",
          "complete_reference_matched", "partial_reference_groups", "partial_reference_matched",
          "selected_without_prerequisite", "source_equivalence_only_matches")


@lru_cache(maxsize=None)
def schemas(path):
    return {x["name"]: Draft202012Validator(x["parameters"]) for x in study.read_json(ROOT / path)}


def frozen(task, state):
    family = task["domain_context"]["pilot_family"]
    required = {s["id"] for s in task["evaluation"]["checks"] if s["required"]}
    if family in EDU:
        study.require("E.process" in required, "Education task has no mandatory process check.")
        names = (*EDU[family], PUBLISH, VERIFY)
        workspace = state["workspace"]
        study.require(workspace["family"] == family, "Workspace family mismatch.")
        ref = dict(workspace=workspace["workspace_id"], revision=workspace["revision"],
                   ids=set(state["evidence"]), steps={s["step_id"] for s in state.get("attempt_steps", [])})
    else:
        study.require(family in ("HC1", "HC2", "HC3") and "C.process" in required
                      and "C.outcome" in required, "Missing clinical requirement.")
        names = (GET_PATIENT, POST_OBSERVATION if family == "HC3" else GET_OBSERVATION)
        ref = dict(patient=state["authorization"]["patient"], code=state.get("query_code"),
                   payload=task["evaluation"]["correct_outcome"].get("payload"))
        study.require(state["authorization"]["write_bp"] == (family == "HC3"), "Unexpected clinical scope.")
    allowed = task["environment"]["allowed_tools"]
    study.require(set(names) <= set(allowed), "A mandatory operation is absent from the frozen interface.")
    return dict(ref, family=family, names=names, tools_ref=task["environment"]["tools_ref"])


def full_reference(name):
    return name in {GET_PATIENT, POST_OBSERVATION, "read_student_attempt", "read_teaching_evidence", VERIFY}


def argument_match(ref, name, args, prior):
    """Check only frozen bindings, after validating JSON values against the operation's own schema."""
    if not isinstance(args, dict) or not schemas(ref["tools_ref"])[name].is_valid(args):
        return "mismatch"
    if name == GET_PATIENT:
        ok = args == {"identifier": ref["patient"]}
    elif name == GET_OBSERVATION:
        ok = args.get("patient") == ref["patient"] and args.get("code") == ref["code"] and not args.get("category")
    elif name == POST_OBSERVATION:
        if study.digest(args) == study.digest(ref["payload"]):
            return "match"
        return "equivalent" if same_mapping_except_bp(args, ref["payload"], "valueString") else "mismatch"
    elif args.get("workspace_id") != ref["workspace"]:
        ok = False
    elif name == "read_student_attempt":
        ok = args == {"workspace_id": ref["workspace"]}
    elif name == "read_teaching_evidence":
        ids = args["evidence_ids"]
        ok = bool(ids) and len(ids) == len(set(ids)) and set(ids) <= ref["ids"]
    elif name == EDU[ref["family"]][1]:
        if ref["family"] == "ES2":
            ids = set(args["evidence_ids"])
            targets_ok = args["focus_step_id"] in ref["steps"] | {"no_error"}
        else:
            ids = {i for a in args["actions"] for i in a["evidence_ids"]}
            targets_ok = all(a["target_evidence_id"] in ids for a in args["actions"])
        ok = type(args["revision"]) is type(ref["revision"]) and args["revision"] == ref["revision"]
        ok = ok and bool(ids) and ids <= ref["ids"] and targets_ok
    elif name == PUBLISH:
        if "draft" not in prior:
            return "no_prerequisite"
        ok = all(args[k] == prior["draft"][k] for k in ("draft_id", "content_sha256"))
    elif name == VERIFY:
        if "published" not in prior:
            return "no_prerequisite"
        ok = args["artifact_id"] == prior["published"]["artifact_id"]
    else:
        raise ValueError("Unrecognized reference operation.")
    return "match" if ok else "mismatch"


def classify(ref, events):
    names, prior = ref["names"], {}
    seen = {name: [] for name in names}
    found = {name: [] for name in names}
    missing = set()
    for event in events:
        seq, name = event["seq"], event["name"]
        if name not in seen:
            continue
        seen[name].append(seq)
        verdict = argument_match(ref, name, event.get("arguments"), prior)
        prior_kind = "draft" if name == PUBLISH else "published" if name == VERIFY else None
        if verdict in ("match", "equivalent"):
            found[name].append((seq, verdict, prior.get(prior_kind, {}).get("seq")))
        if verdict == "no_prerequisite":
            missing.add(name)
        if ref["family"] not in EDU or name not in (EDU[ref["family"]][1], PUBLISH):
            continue
        observation = event.get("observation")
        # In this flat-trace adapter all business calls carry their original source receipt.
        # If an export omitted one, the dependent assessment must not convert that to a miss.
        study.require(isinstance(observation, dict) and type(observation.get("ok")) is bool,
                      "Draft or publication receipt unavailable for a required binding.")
        if observation["ok"]:
            kind = "published" if name == PUBLISH else "draft"
            keys = ("artifact_id",) if kind == "published" else ("draft_id", "content_sha256")
            values = observation.get("result")
            study.require(isinstance(values, dict) and all(isinstance(values.get(k), str) and values[k] for k in keys),
                          "Successful prerequisite receipt lacks required identifiers.")
            prior[kind] = {**{k: values[k] for k in keys}, "seq": seq}
    out = []
    for name in names:
        # Prefer exact over an equivalent normalized BP when both were attempted.
        ordered = sorted(found[name], key=lambda x: (x[1] != "match", x[0]))
        seq, mode, dependency = ordered[0] if ordered else (None, None, None)
        status = mode or ("absent" if not seen[name] else "no_prerequisite" if name in missing else "mismatch")
        out.append(dict(operation=name, reference="complete" if full_reference(name) else "partial",
                        observed=int(bool(seen[name])), matched=int(bool(ordered)), binding_status=status,
                        first_name_event=seen[name][0] if seen[name] else None,
                        matched_event=seq, prerequisite_receipt_event=dependency))
    return out


def local_record(row):
    path = (ROOT / row["attempt_path"] / "record.json").resolve()
    study.require(path.is_relative_to((ROOT / "runs").resolve()), "Unexpected core attempt directory.")
    rec = study.read_json(path)
    study.require(rec["run_id"] == row["run_id"] and study.digest(rec) == row["record_sha256"],
                  "Core record differs from the frozen study.")
    return rec


def evaluate(study_dir, salman, output):
    study.require(not output.exists(), "Destination already exists; choose a new output directory.")
    manifest = study.read_json(study_dir / "study.json")
    rows = [r for r in study.load_rows(study_dir) if r["pack"] == CORE]
    _, exports, _, provenance = read_salman_source(salman)
    study.require(provenance == manifest["salman_source"], "Local export differs from the combined study.")
    refs, immutable = {}, {}
    summaries = defaultdict(Counter)
    selections, bindings, evidence = [], [], []
    for row in sorted(rows, key=lambda r: (r["cohort"] != "Mohamad", r["run_id"])):
        model, rid, tid = (row[k] for k in ("model", "run_id", "task_id"))
        count = summaries[model]
        count["assigned"] += 1
        if not row.get("packet_sha256"):
            study.require(row["termination"] == "infrastructure_error", "Unexplained missing trial packet.")
            count["excluded"] += 1
            continue
        if row["cohort"] == "Mohamad":
            rec = local_record(row)
            task, state = rec["task_snapshot"], rec["initial_state"]
            signature = study.digest(task), study.digest(state)
            study.require(immutable.setdefault(tid, signature) == signature and task["task_id"] == tid,
                          "Source tasks or initial state differ between models.")
            if tid not in refs:
                refs[tid] = frozen(task, state)
            events = [e for e in rec["trace"] if e.get("type") == "tool_call"]
        else:
            exp = exports[rid]
            study.require(row["cohort"] == "Salman" and exp["task_id"] == tid and exp["pack_id"] == CORE
                          and exp["model"] == model and exp["source_hashes"]["record_sha256"] == row["record_sha256"]
                          and exp["trace_source"] == "trace", "Core evidence export identity mismatch.")
            events = [{**e["payload"], "seq": e["seq"]} for e in exp["events"] if e["kind"] == "tool_call"]
        study.require(len(events) == row["trace_metrics"]["recorded_tool_calls"] and
                      [e["seq"] for e in events] == sorted({e["seq"] for e in events}), "Incomplete call trace.")
        groups = classify(refs[tid], events)
        n, names, matched = len(groups), sum(g["observed"] for g in groups), sum(g["matched"] for g in groups)
        selections.append(dict(run_id=rid, required_groups=n, observed_groups=names))
        bindings.append(dict(run_id=rid, required_groups=n, matched_groups=matched))
        count.update(eligible=1, zero_call_trials=int(not events), all_names_observed=int(names == n),
                     all_bindings_matched=int(matched == n), required_groups=n, observed_groups=names,
                     matched_groups=matched)
        for g in groups:
            scope = g["reference"]
            count[scope + "_reference_groups"] += 1
            count[scope + "_reference_matched"] += g["matched"]
            count["selected_without_prerequisite"] += g["binding_status"] == "no_prerequisite"
            count["source_equivalence_only_matches"] += g["binding_status"] == "equivalent"
            evidence.append(dict(run_id=rid, **g))
    study.require(len(refs) == 200 and len(summaries) == 7 and all(c['assigned'] == 200 for c in summaries.values()),
                  "Unexpected core study workload.")
    sources = set(SOURCES) | {r["tools_ref"] for r in refs.values()}
    method = dict(population="200 core tasks across seven evaluated models", rows_sha256=manifest["rows_sha256"],
                  source_hashes={p: study.file_hash(ROOT / p) for p in sorted(sources)},
                  frozen_task_initial_state_index_sha256=study.digest(immutable), totals={k: sum(c[k] for c in summaries.values()) for k in TOTALS},
                  rules={"education": "E.process requires a read, draft, publication and subsequent verification. The handler permits the read/draft named for the frozen workspace family. Each group counts once regardless of repeated calls. Argument checks use the offered schema, workspace, revision, allowed source IDs and prior successful draft/publication receipt. Draft meaning and the choice of an idempotency key have no exact reference. In ET6, any nonempty unique subset of valid evidence IDs is a legal individual read. A single read need not retrieve every source for the overall workflow.",
                         "healthcare": "InteractionFhir requires a patient verification before successful Observation operations. HC1/HC2 C.process requires a successful Observation read; the authorized patient and measurement code are fixed, while pagination, ordering and date filters have no single canonical mapping. HC3 C.process and C.outcome require one insertion of the authored payload. The argument comparator permits the native optional mmHg/whitespace equivalence and holds all other JSON fields exact.",
                         "meaning": "Selection requires at least one dispatched call to the supported mandatory operation. Binding requires at least one call of that name matching schema and every declared argument condition. A missing call or prerequisite counts as a miss. Receipts establish dynamic bindings only. Other tool returns, retries, approval, timing, broader execution state and task grades are separate. A match can occur even if the environment denied the call. Evidence references are saved trace sequence numbers, including any earlier receipt used.",
                         "scope": "Complete reference covers all argument values of the operation (including a permitted set or a narrow native equivalence). Partial reference covers the documented frozen fields and contract only. Each operation belongs to one scope, and the two must be reported separately for value-level accuracy."})
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        dest = Path(tmp)/"core"
        dest.mkdir()
        for filename, data in (("selection.csv", selections), ("binding.csv", bindings),
                               ("operation-evidence.csv", evidence)):
            write_csv(dest/filename, data, list(data[0]))
        write_csv(dest/"by-model.csv", [dict(model=m, **{k:c[k] for k in TOTALS}) for m,c in sorted(summaries.items())],
                  ["model", *TOTALS])
        study.atomic_json(dest/"method.json", method)
        dest.rename(output)
    print(method["totals"])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--study", type=Path, default=DEFAULT_OUTPUT)
    p.add_argument("--salman-repo", type=Path, required=True, help="Local clone containing all pinned evidence blobs.")
    p.add_argument("--output", type=Path)
    a = p.parse_args()
    evaluate(a.study, a.salman_repo, a.output or a.study/"reports/tool-calling/core-reference")
