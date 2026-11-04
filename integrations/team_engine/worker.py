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
    reader = None
    import os
    if os.environ.get("SARJ_HOSTED_BUDGET_DB"):
        # Trusted run orchestration enables a shared cost guard. The original
        # source transport is injected, never replaced by a simulator/model loop.
        from runtime.semantic_interpreter import _read_response
        import importlib.util
        budget_name = "sarj_hosted_budget"
        if budget_name not in sys.modules:
            source = Path(__file__).resolve().parents[2] / "runtime/hosted_budget.py"
            spec = importlib.util.spec_from_file_location(budget_name, source)
            module = importlib.util.module_from_spec(spec)
            sys.modules[budget_name] = module
            spec.loader.exec_module(module)
        module = sys.modules[budget_name]
        reader = module.guarded_reader(_read_response, module.HostedBudget(os.environ["SARJ_HOSTED_BUDGET_DB"]))
    if settings.get("overlay"):
        overlay = load_overlay()
        if settings["overlay"] != overlay.VERSION:
            raise ValueError("Unknown local simulator overlay")
        local_factory = overlay.install()
        factory = lambda task_id, **options: local_factory(task_id, interpreter_factory, **options)
    transport_options = {"response_reader": reader} if reader is not None else {}
    interpreter = factory(task_id, model=settings["model"],
        timeout_seconds=settings.get("timeout_seconds", 20),
        max_output_tokens=settings.get("max_output_tokens", 4096), **transport_options)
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


def restore_recorded_overlay(record):
    """Replay the exact declared controller extension, including fact-only profiles.

    The global controller extension annotates package receipts even when their
    interpreter is unchanged. Interpreter metadata alone is therefore not a
    complete declaration of the controller used to create a receipt.
    """
    simulator = record.get("simulator", {})
    claims = []
    for value in (simulator.get("controller_overlay"), simulator.get("metadata", {}).get("local_overlay")):
        if value is not None:
            claims.append(value)
    for event in record.get("trace", []):
        if event.get("kind") == "simulator_interpretation":
            value = event.get("payload", {}).get("local_overlay")
            if value is not None:
                claims.append(value)
    if not claims:
        return None
    overlay = load_overlay()
    if any(value != overlay.metadata() for value in claims):
        raise ValueError("Recorded controller extension source/version does not match")
    overlay.install()
    return overlay.metadata()


GOVERNMENT_PACKAGES = {
    "GOV-GI-LB-001-ar": "lb_civil_extract_inquiry",
    "GOV-TA-EG-001-ar": "eg_document_attestation",
    "GOV-GI-AE-001-ar": "ae_identity_service_routing",
    "GOV-TA-LB-002-ar": "lb_identity_replacement",
    "GOV-GI-JO-001-ar": "jo_birth_document_scope",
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
        from scripts.run_government_software import reference_answer, read_documents
        trial = government_conditions(task_id).load_condition_trial("en")
        read_documents(trial)
        trial.finish(reference_answer())
        return trial.record()
    if task_id == "GOV-GI-JO-001-ar":
        from scripts.run_jordan_birth_software import make_case
        return make_case("P1", "en")["record"]
    if task_id == "GOV-TA-LB-002-ar":
        import tempfile
        from scripts.run_lb_identity_software import build_case
        with tempfile.TemporaryDirectory(prefix="sarj-lb-reference-") as directory:
            return build_case(directory, language="en")[1]
    return run_reference(task_id).record()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True)
    parser.add_argument("--artifact-root", required=True)
    args = parser.parse_args()
    root = Path(args.root).resolve(strict=True)
    artifact_root = Path(args.artifact_root).resolve(strict=True)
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
    artifact_episode = None
    artifact_metadata = None
    active_overlay = None
    for line in sys.stdin:
        try:
            request = json.loads(line)
            operation = request["op"]
            if operation == "catalog":
                result = [government_conditions(profile["task"]["task_id"]).task_for_condition("en")
                          if profile["task"]["task_id"] in GOVERNMENT_PACKAGES else profile["task"]
                          for profile in list_profiles()]
            elif operation == "start":
                artifact_episode = None
                artifact_metadata = None
                active_overlay = request.get("simulator", {}).get("overlay")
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
                if result["task"]["task_id"] == "GOV-TA-LB-002-ar":
                    import uuid
                    if artifact_episode is None:
                        artifact_episode = artifact_root / str(uuid.uuid4())
                        artifact_episode.mkdir()
                        artifact_metadata = trial.handler.export_artifacts(artifact_episode / "artifacts")
                    result["artifacts"] = deepcopy(artifact_metadata)
                    result["artifact_episode"] = artifact_episode.name
                if active_overlay:
                    result["simulator"]["controller_overlay"] = load_overlay().metadata()
                if trial.interpreter is not None:
                    result["simulator"]["call_log"] = deepcopy(trial.interpreter.call_log)
            elif operation == "reference":
                result = native_reference(request["task_id"], root, run_reference, load_scripted_trial)
            elif operation == "grade":
                restore_recorded_overlay(request["record"])
                if request["record"]["task"]["task_id"] == "GOV-TA-LB-002-ar":
                    import re
                    from domains.government.scenarios.lb_identity_replacement.checks import artifact_context
                    name = request["record"].get("artifact_episode", "")
                    if not isinstance(name, str) or not re.fullmatch(r"[a-f0-9-]{36}", name):
                        raise ValueError("Retained native artifact episode is required")
                    episode = artifact_root / name
                    if episode.is_symlink() or episode.resolve().parent != artifact_root or not episode.is_dir():
                        raise ValueError("Retained native artifact episode is unavailable")
                    with artifact_context(episode):
                        result = evaluate(request["record"], request.get("reviews"))
                else:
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
