"""Private JSON-line worker. Imports only the pinned checkout's native modules."""
import argparse
from copy import deepcopy
import json
from pathlib import Path
import sys


def create_trial(task_id, settings, *, scripted_loader, hybrid_loader, interpreter_factory):
    """Only explicit settings select hybrid; task data never selects code."""
    mode = settings.get("mode", "scripted")
    if mode == "scripted":
        return scripted_loader(task_id)
    if mode != "hybrid" or set(settings) - {"mode", "model", "timeout_seconds", "max_output_tokens", "overlay"}:
        raise ValueError("Unsupported team simulator settings")
    factory = interpreter_factory
    if settings.get("overlay"):
        overlay = load_overlay()
        if settings["overlay"] != overlay.VERSION:
            raise ValueError("Unknown local simulator overlay")
        local_factory = overlay.install()
        factory = lambda task_id, **options: local_factory(task_id, interpreter_factory, **options)
    interpreter = factory(task_id, model=settings["model"],
        timeout_seconds=settings.get("timeout_seconds", 20),
        max_output_tokens=settings.get("max_output_tokens", 4096))
    return hybrid_loader(task_id, simulator_mode="hybrid", interpreter=interpreter)


def load_overlay():
    # This trusted local source is loaded explicitly after native module isolation.
    import importlib.util
    name = "sarj_team_simulator_overlay"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name("simulator_overlay.py"))
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


GOVERNMENT_PACKAGES = {
    "GOV-GI-LB-001-ar": "lb_civil_extract_inquiry",
    "GOV-TA-EG-001-ar": "eg_document_attestation",
    "GOV-GI-AE-001-ar": "ae_identity_service_routing",
}


def government_conditions(task_id):
    import importlib
    return importlib.import_module("domains.government.scenarios." + GOVERNMENT_PACKAGES[task_id] + ".conditions")


def native_reference(task_id, root, run_reference, load_scripted_trial):
    """Reuse the upstream authored government controls; never submit fixture labels."""
    if task_id == "GOV-TA-EG-001-ar":
        from scripts.run_attestation_software import make_case
        return make_case("reference", "en")[1]
    if task_id == "GOV-GI-AE-001-ar":
        from domains.government.scenarios.ae_identity_service_routing.fixtures import make_record
        return make_record(language="en")
    if task_id == "GOV-GI-LB-001-ar":
        from scripts.run_government_software import reference_answer
        package = root / "domains/government/scenarios/lb_civil_extract_inquiry"
        spec = json.loads((package / "reference.json").read_text())
        trial = government_conditions(task_id).load_condition_trial("en")
        trial.call("list_source_documents")
        for source_id in spec["reference_reads"]:
            trial.call("read_source_document", source_id=source_id)
        trial.finish(reference_answer())
        return trial.record()
    return run_reference(task_id).record()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True)
    args = parser.parse_args()
    root = Path(args.root).resolve(strict=True)
    # Remove the calling checkout from module search to avoid mixed runtime imports.
    caller = Path(__file__).resolve().parents[2]
    sys.path[:] = [str(root)] + [p for p in sys.path if p and Path(p).resolve() not in {caller, Path(__file__).parent}]
    from runtime.catalog import list_profiles
    from runtime.runner import load_scripted_trial, load_trial
    from runtime.interpreters import openai_interpreter_for
    from runtime.batch_reference import run_reference
    from evaluation.evaluate import evaluate_run as evaluate, digest_record
    def scripted_loader(task_id):
        if task_id in GOVERNMENT_PACKAGES:
            # Source tasks have no interactive caller. The authored en-tools
            # condition owns its error translations and event/state behavior.
            return government_conditions(task_id).load_condition_trial("en")
        return load_scripted_trial(task_id)
    trial = None
    for line in sys.stdin:
        try:
            request = json.loads(line)
            operation = request["op"]
            if operation == "catalog":
                result = [government_conditions(profile["task"]["task_id"]).task_for_condition("en")
                          if profile["task"]["task_id"] in GOVERNMENT_PACKAGES else profile["task"]
                          for profile in list_profiles()]
            elif operation == "start":
                trial = create_trial(request["task_id"], request.get("simulator", {"mode": "scripted"}),
                    scripted_loader=scripted_loader, hybrid_loader=load_trial,
                    interpreter_factory=openai_interpreter_for)
                result = {"public_view": trial.public_view(), "termination": trial.termination}
            elif operation == "step":
                trial.step(request["action"])
                result = {"public_view": trial.public_view(), "termination": trial.termination}
            elif operation == "terminate":
                trial._end(request["termination"], request.get("reason", "Bridge terminated trial"))
                result = None
            elif operation == "record":
                result = trial.record()
                if trial.interpreter is not None:
                    result["simulator"]["call_log"] = deepcopy(trial.interpreter.call_log)
            elif operation == "reference":
                result = native_reference(request["task_id"], root, run_reference, load_scripted_trial)
            elif operation == "grade":
                active = request["record"].get("simulator", {}).get("metadata", {}).get("local_overlay")
                if active:
                    overlay = load_overlay()
                    if active != overlay.metadata():
                        raise ValueError("Recorded simulator extension source/version does not match")
                    overlay.install()
                result = evaluate(request["record"], request.get("reviews"))
            elif operation == "review_template":
                record = request["record"]
                result = {"run_digest": digest_record(record), "review_kind": "human",
                          "reviewer": "REPLACE_WITH_REAL_REVIEWER", "checks": {}, "quality": None,
                          "instructions": "Use the original team evaluator review contract; cite native team_record.trace sequence IDs. Do not submit software-fixture ratings as human review.",
                          "required_checks": [c for c in record["task"]["evaluation"]["checks"] if c["method"] == "rubric"]}
            else:
                raise ValueError("Unknown worker operation")
            print(json.dumps({"ok": True, "result": result}, ensure_ascii=False, allow_nan=False), flush=True)
        except Exception as exc:
            print(json.dumps({"ok": False, "error_type": type(exc).__name__}), flush=True)


if __name__ == "__main__":
    main()
