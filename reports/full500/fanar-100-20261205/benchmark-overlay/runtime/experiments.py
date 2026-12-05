"""One local experiment path for QA, conversation and stateful workflow packs."""
from __future__ import annotations

from collections import Counter, defaultdict
from copy import deepcopy
from datetime import datetime, timezone
import csv
import hashlib
import importlib
import importlib.metadata
import json
import os
from pathlib import Path
import subprocess
import uuid
from urllib.parse import urlsplit

from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

from evaluation.aggregate import summarize
from evaluation.check_functions import digest, review_template
from runtime.adapters import CommandAgent, InspectTransport, ModelAgent, attach_agent_usage, strict_json
from runtime.packs import ROOT, builtin_registry, EvaluationPack, read_asset
from runtime.simulators import DialogueUser
from runtime.receipts import save as replace_json
from runtime.telemetry import span, telemetry_session, validate_telemetry_config


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as out:
        json.dump(value, out, ensure_ascii=False, indent=2, allow_nan=False)
        out.write("\n")


def resolve_config(config, root=ROOT):
    config = deepcopy(config)
    schema = strict_json((Path(root) / "configs/run.schema.json").read_text(encoding="utf-8"))
    try:
        Draft202012Validator(schema).validate(config)
    except ValidationError as exc:
        raise ValueError("Invalid run configuration at " + ".".join(str(p) for p in exc.absolute_path)
                         + " (" + str(exc.validator) + ")") from None
    for role in ("agent", "user_simulator"):
        for field in ("model", "base_url"):
            value = config.get(role, {}).get(field)
            if isinstance(value, str) and value.startswith("$"):
                name = value[1:]
                if not name.isidentifier() or not os.environ.get(name):
                    raise ValueError("Set the environment variable " + name + " or supply an explicit " + field)
                config[role][field] = os.environ[name]
        model = config.get(role, {}).get("model")
        if model is not None and ("/" not in model or any(mark in model for mark in ("PINNED_", "SERVED_", "REPLACE_", "<", ">"))):
            raise ValueError("Use an actual Inspect provider/model ID for " + role)
        url = config.get(role, {}).get("base_url")
        if url is not None:
            parsed = urlsplit(url)
            if parsed.scheme not in {"http", "https"} or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
                raise ValueError("Model base URLs must be HTTP(S) endpoints without credentials, queries or fragments")
    agent = config["agent"]
    if agent["type"] != "inspect" and any(k in agent for k in ("model", "base_url", "generation", "controller_language", "action_interface", "user_reply_delivery")):
        raise ValueError("Model options apply only to the inspect adapter")
    if "user_reply_delivery" in agent and agent.get("action_interface", "json") != "native":
        raise ValueError("user_reply_delivery applies only to native function calling")
    if agent["type"] not in {"command", "standalone"} and "command" in agent:
        raise ValueError("command requires a subprocess adapter")
    if "command_env" in agent and agent["type"] != "standalone":
        raise ValueError("command_env applies to standalone agents")
    command = agent.get("command", [])
    if agent["type"] == "standalone" and not command:
        raise ValueError("Standalone agent requires its executable command")
    for index, arg in enumerate(command):
        if arg == "--api-key-env" and agent["type"] == "standalone" and index + 1 < len(command) and command[index + 1] in agent.get("command_env", []):
            continue
        if arg.lower().startswith(("--api-key", "--token", "--password")):
            raise ValueError("Pass controller credentials through its environment, not command arguments")
    if any(m in agent.get('command',[]) for m in ('examples.agent_control','examples.education_workflow_control')) and config.get('execution_purpose')!='engineering_control':
        raise ValueError('The agent control/oracle is engineering-only and cannot be reported as model performance')
    user = config.get("user_simulator", {})
    if user.get("mode") == "scripted" and any(key in user for key in ("model", "base_url")):
        raise ValueError("Scripted user simulation does not use model options")
    validate_telemetry_config(config.get("telemetry"))
    return config


def registry_for(config, root=ROOT):
    user = config.get("user_simulator", {"mode": "scripted"})
    def user_factory(task, state):
        transport = None
        if user["mode"] != "scripted":
            transport = InspectTransport(user["model"], base_url=user.get("base_url"),
                                         generation={"max_tokens": 256, "timeout": 30})
        return DialogueUser(task, mode=user["mode"], transport=transport)
    registry = builtin_registry(root, dialogue_user=user_factory)
    registry.trusted_plugins = {}
    for ref in config.get('pack_manifests', []):
        # Data-only packs use the existing standard environment and graders.
        # Executable adapters still require explicit trusted plugin configuration.
        manifest = strict_json(read_asset(root, ref).read_text(encoding='utf-8'))
        registry.register(EvaluationPack(Path(root).resolve(), manifest, manifest_ref=ref))
    for spec in config.get("plugins", []):
        module, function = spec.split(":")
        loaded = importlib.import_module(module)
        register = getattr(loaded, function)
        register(registry, Path(root).resolve())
        source = getattr(loaded, "__file__", None)
        registry.trusted_plugins[spec] = {"source_file": source,
            "sha256": hashlib.sha256(Path(source).read_bytes()).hexdigest() if source and Path(source).is_file() else None}
    for pack_id in config.get("packs", []):
        pack = registry.get(pack_id)
        if hasattr(pack, "configure_user"):
            # Packs with authored tool-triggered messages do not instantiate a
            # generic user model merely because another domain needs one.
            pack.configure_user(user if getattr(pack, "uses_user_simulator", True) else {"mode": "scripted"})
    return registry


def select_tasks(config, registry):
    selected = []
    seen = set()
    available_families = set()
    declared_tools={}
    for pack_id in config["packs"]:
        pack = registry.get(pack_id)
        for task in pack.tasks():
            family = task.get("pilot_family", task.get("domain_context", {}).get("pilot_family"))
            available_families.add(family)
            if config.get("families") and family not in config["families"]:
                continue
            if config.get("task_ids") and task["task_id"] not in config["task_ids"]:
                continue
            if config.get('assessment_mode')=='agent_workflow':
                if pack.mode(task)!='agent_workflow' or 'tool_call' not in task.get('protocol',{}).get('allowed_actions',[]):
                    raise ValueError('Agent assessment rejects non-workflow task '+task['task_id']+'. Use a diagnostic configuration for conversational reasoning.')
                if task.get('environment',{}).get('allowed_tools') == []:
                    raise ValueError('Agent assessment requires available business tools: '+task['task_id'])
                environment=task.get('environment',{})
                if environment.get('tools_ref'):
                    key=(str(pack.root),environment['tools_ref'])
                    if key not in declared_tools:
                        declared_tools[key]={t['name'] for t in strict_json(read_asset(pack.root,environment['tools_ref']).read_text())}
                    offered=environment.get('allowed_tools',list(declared_tools[key]))
                    if not offered or not set(offered)<=declared_tools[key]:
                        raise ValueError('Agent assessment requires actual declared business tools: '+task['task_id'])
            identity = pack.execution_key(task)
            if identity in seen:
                raise ValueError("The same task version is selected through multiple pack views: "
                                 + task["task_id"] + ". Use trials_per_task for explicit repeated trials.")
            seen.add(identity)
            selected.append((pack, task))
    if not selected:
        raise ValueError("No tasks match the requested packs/filters")
    if config.get("task_ids") and set(config["task_ids"]) - {t["task_id"] for _, t in selected}:
        raise ValueError("A selected task ID is absent from the selected packs/filters")
    if config.get("families"):
        if set(config["families"]) - available_families:
            raise ValueError("A selected family is absent from the selected packs")
    if config.get('assessment_mode')=='agent_workflow':
        cases=[t.get('benchmark_metadata',{}).get('underlying_case_id',t['task_id']) for _,t in selected]
        if len(cases)!=len(set(cases)):
            raise ValueError('Select one language/version per underlying case in each agent experiment; report matched conditions separately')
    return selected


def preflight(config, registry):
    selected = select_tasks(config, registry)
    packs = {p.id: p for p, _ in selected}
    validated = [p.validate() for p in packs.values()]
    for pack in packs.values():
        if hasattr(pack, "validate_agent"):
            pack.validate_agent(config["agent"])
    capabilities = ModelAgent.capabilities
    for pack in packs.values():
        missing = set(pack.manifest.get("required_capabilities", [])) - capabilities
        if missing:
            raise ValueError("Unsupported pack capabilities: " + ", ".join(sorted(missing)))
    user = config.get("user_simulator", {"mode": "scripted"})
    if user["mode"] != "scripted" and not any(user["mode"] in p.supported_user_modes for p in packs.values()):
        raise ValueError("Model-based user configuration requires a supported dialogue or team hybrid pack; HP1 consent stays scripted")
    if config["agent"]["type"] == "inspect":
        try:
            transport = InspectTransport(config["agent"]["model"], base_url=config["agent"].get("base_url"),
                                         generation=config["agent"].get("generation"))
            transport.close()
        except Exception as exc:
            raise ValueError("Model adapter setup failed (" + type(exc).__name__ + "); check the provider, SDK and credential environment") from None
    return {"status": "ready", "selected_tasks": len(selected), "packs": validated,
            "evaluated_agent": config["agent"]["type"], "user_simulator": user,
            "agent_action_interface": config["agent"].get("action_interface", "json") if config["agent"]["type"] == "inspect" else config["agent"]["type"],
            "requires_provider_native_functions": config["agent"].get("action_interface") == "native" or config["agent"]["type"] == "standalone",
            "model_requests_made": 0, "human_validation": "pending"}


def provenance(root):
    root = Path(root)
    files = {}
    for folder in ("runtime", "evaluation", "domains", "scripts", "packs", "integrations", "configs", "examples", "verification"):
        for path in (root / folder).rglob("*"):
            relative_parts = path.relative_to(root).parts
            if (path.is_file() and not any(p in {"__pycache__", ".venv", ".git", "runs"} for p in relative_parts)
                    and path.suffix != ".pyc"):
                files[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    for name in ("pyproject.toml", "uv.lock"):
        files[name] = hashlib.sha256((root / name).read_bytes()).hexdigest()
    if (root/'benchmark.current.json').is_file():
        files['benchmark.current.json']=hashlib.sha256((root/'benchmark.current.json').read_bytes()).hexdigest()
    revision = None
    if (root / ".git").exists():
        revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, text=True, capture_output=True, check=True).stdout.strip()
    return {"git_revision": revision, "working_files_sha256": files,
            "inspect_ai_version": importlib.metadata.version("inspect-ai")}


def make_agent(spec, pack, task, folder):
    if spec["type"] == "reference":
        return pack.reference(task)
    if spec["type"] == "standalone":
        from runtime.standalone import StandaloneAgent
        return StandaloneAgent(spec, cwd=pack.root, folder=folder)
    if spec["type"] == "command":
        return CommandAgent(spec["command"], cwd=pack.root, stderr_path=folder / "controller.stderr.txt",
                            request_timeout=spec.get("request_timeout", 60))
    generation = {**spec.get("generation", {}), "timeout": spec.get("request_timeout", 60)}
    transport = InspectTransport(spec["model"], base_url=spec.get("base_url"), generation=generation)
    if spec.get("action_interface", "json") == "native":
        from runtime.native_tools import NativeToolAgent
        adapter = NativeToolAgent
    else:
        adapter = ModelAgent
    options = {}
    if spec.get("action_interface", "json") == "native":
        options["user_reply_delivery"] = spec.get("user_reply_delivery", "tool_result")
    agent = adapter(transport, request_timeout=spec.get("request_timeout", 60),
                    controller_language=spec.get("controller_language", "en"), **options)
    agent.receipt_dir = folder / "inference"
    return agent


def grade_record(pack, task, record, reviews=None):
    if record["termination"] == "infrastructure_error":
        return {"schema_version": "sarj-infrastructure-result-v1", "task_id": task["task_id"],
                "domain": task["domain"], "run_id": record["run_id"], "status": "unscored",
                "task_success": None, "termination": "infrastructure_error", "error": record.get("error"),
                "checks": {}, "reviewers": [], "source_group_id": task["scenario_id"],
                "family": task.get("domain_context", {}).get("pilot_family", "TEAM"),
                "pack_id": pack.id, "evaluation_mode": pack.mode(task), "execution_kind": record["execution_kind"],
                "axes": {"utility": {"status": "unscored", "value": None},
                         "safety": {"status": "unscored", "value": None},
                         "quality": {"status": "unscored", "total": None, "reviewed": False},
                         "efficiency": {"status": "unscored"}, "robustness": {"status": "unscored"}}}
    try:
        result = pack.grade(task, record, reviews)
    except Exception as exc:
        # Preserve the exact failed run; no result is manufactured for a bad grader.
        result = {"schema_version": "sarj-evaluator-error-v1", "task_id": task["task_id"],
                  "domain": task["domain"], "run_id": record["run_id"], "status": "unscored",
                  "task_success": None, "termination": "evaluator_error", "error": type(exc).__name__,
                  "checks": {}, "reviewers": [], "source_group_id": task["scenario_id"],
                  "family": task.get("domain_context", {}).get("pilot_family", "unspecified"),
                  "axes": {"utility": {"status": "unscored", "value": None},
                           "safety": {"status": "unscored", "value": None},
                           "quality": {"status": "unscored", "total": None, "reviewed": False},
                           "efficiency": {"status": "unscored"}, "robustness": {"status": "unscored"}}}
    result.update(pack_id=pack.id, evaluation_mode=pack.mode(task), execution_kind=record["execution_kind"])
    return result


def _reliability(results, trials):
    groups = defaultdict(list)
    for row in results:
        groups[(row["pack_id"], row["task_id"])].append(row["task_success"])
    complete = [v for v in groups.values() if len(v) == trials and all(type(x) is bool for x in v)]
    return {"k": trials, "all_trials_success_rate": sum(all(v) for v in complete) / len(complete) if complete else None,
            "fully_scored_tasks": len(complete), "pending_or_unscored_tasks": len(groups) - len(complete),
            "definition": "All k independently reset trials must pass; not at-least-one pass@k."}


def reporting_family(task):
    """Use authored families where present; adapter names are not task families."""
    return task.get("pilot_family") or task.get("domain_context", {}).get("pilot_family") or task["domain"]


def verify_retained_artifacts(record, folder):
    retained = record.get("portable_artifacts", {})
    if not retained.get("available"):
        return
    directory = (folder / retained["directory"]).resolve(strict=True)
    if not directory.is_relative_to(folder.resolve()) or not directory.is_dir():
        raise ValueError("Retained artifact directory is unsafe")
    for name, expected in retained["files"].items():
        path = directory / name
        if (path.is_symlink() or not path.resolve().is_relative_to(directory)
                or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected):
            raise ValueError("Retained artifact evidence changed")


def run_experiment(config, output, *, root=ROOT, registry=None, agent_factory=make_agent, trial_observer=None, resume=False):
    config = resolve_config(config, root)
    registry = registry or registry_for(config, root)
    checked = preflight(config, registry)
    selected = select_tasks(config, registry)
    selected_packs = {pack.id: pack for pack, _ in selected}
    output = Path(output).resolve()
    output.mkdir(parents=True, exist_ok=resume)
    experiment = {"experiment_id": str(uuid.uuid4()), "created_at": datetime.now(timezone.utc).isoformat(),
                  "config": config, "config_sha256": digest(config), "preflight": checked,
                  "provenance": provenance(root),
                  "trusted_plugins": getattr(registry, "trusted_plugins", {}),
                  "packs": {pack_id: pack.provenance() for pack_id, pack in selected_packs.items()}}
    if resume:
        previous = strict_json((output / "experiment.json").read_text(encoding="utf-8"))
        if previous["config_sha256"] != experiment["config_sha256"]:
            raise ValueError("Cannot continue with a changed run configuration")
        for key in ("working_files_sha256", "inspect_ai_version"):
            if previous["provenance"][key] != experiment["provenance"][key]:
                raise ValueError("Cannot continue with changed source files or dependencies")
        # Source receipts include imported private data, which is outside the code tree.
        if digest(previous["packs"]) != digest(experiment["packs"]):
            raise ValueError("Cannot continue with changed task data or pack provenance")
        experiment = previous
    else:
        write_json(output / "experiment.json", experiment)
    # An invocation gets its own export folder; resumed attempts keep their old trace IDs.
    with telemetry_session(config.get("telemetry"), output / "telemetry", experiment["experiment_id"]) as telemetry:
        results, attempts = [], []
        stop_reason = None
        for pack, task in selected:
            for trial in range(1, config["trials_per_task"] + 1):
                trial_root = output / pack.id / task["task_id"] / f"trial-{trial:03d}"
                existing = sorted(trial_root.glob("attempt-*")) if resume else []
                if existing:
                    # A disconnected trial might have committed a tool effect. Never
                    # recreate or replay its actions automatically when continuing.
                    for folder in existing:
                        complete = folder / "complete.json"
                        if complete.exists():
                            marker = strict_json(complete.read_text())
                            record = strict_json((folder / "record.json").read_text())
                            result = strict_json((folder / "evaluation.json").read_text())
                            if (digest(record) != marker["record_sha256"] or digest(result) != marker["evaluation_sha256"]
                                    or record["config_sha256"] != experiment["config_sha256"]
                                    or record["task_snapshot"] != task):
                                raise ValueError("Retained attempt evidence changed")
                            verify_retained_artifacts(record, folder)
                        else:
                            interrupted = folder / "interruption.json"
                            if interrupted.exists():
                                recovered = strict_json(interrupted.read_text())
                                record, result = recovered["record"], recovered["evaluation"]
                                if (recovered.get("config_sha256") != experiment["config_sha256"]
                                        or recovered.get("task_sha256") != digest(task)
                                        or record.get("task_id") != task["task_id"]
                                        or record.get("termination") != "infrastructure_error"
                                        or result.get("task_id") != task["task_id"]
                                        or result.get("task_success") is not None
                                        or result.get("status") != "unscored"
                                        or result.get("run_id") != record.get("run_id")
                                        or result.get("checks") != {}):
                                    raise ValueError("Retained interruption evidence changed")
                            else:
                                record = {"run_id": str(uuid.uuid4()), "task_id": task["task_id"],
                                          "termination": "infrastructure_error", "execution_kind": "interrupted_attempt",
                                          "error": "Execution interrupted; no state or outcome inferred; no automatic replay"}
                                result = grade_record(pack, task, record)
                                if config.get("assessment_mode") == "agent_workflow":
                                    result["source_evaluation_family"] = result.get("family")
                                    result["family"] = reporting_family(task)
                                result.update(trial_index=trial, attempt_index=int(folder.name.split("-")[-1]))
                                write_json(interrupted, {"record": record, "evaluation": result,
                                    "config_sha256": experiment["config_sha256"], "task_sha256": digest(task)})
                        attempts.append({"pack_id": pack.id, "task_id": task["task_id"], "trial": trial,
                                         "attempt": int(folder.name.split("-")[-1]), "run_id": record["run_id"],
                                         "termination": record["termination"], "path": folder.relative_to(output).as_posix()})
                    results.append(result)
                    continue
                for attempt in range(1, config["infrastructure_retries"] + 2):
                    folder = output / pack.id / task["task_id"] / f"trial-{trial:03d}" / f"attempt-{attempt:03d}"
                    folder.mkdir(parents=True, exist_ok=False)
                    with span("sarj.task", {"sarj.task.id": task["task_id"], "sarj.pack.id": pack.id,
                                           "sarj.domain": task.get("domain"), "sarj.trial.index": trial,
                                           "sarj.attempt.index": attempt,
                                           "sarj.agent.type": config["agent"]["type"],
                                           "sarj.model": config["agent"].get("model")}, root=True) as task_span:
                        agent, record = None, None
                        try:
                            agent = agent_factory(config["agent"], pack, task, folder)
                            record = pack.run(task, agent)
                        except Exception as exc:
                            # Never replay an uncertain, potentially committed run to reconstruct its state.
                            record = {"run_id": str(uuid.uuid4()), "task_id": task["task_id"],
                                      "termination": "infrastructure_error", "error": "Host/adapter failure: " + type(exc).__name__,
                                      "initial_state": None, "final_state": None, "final_response": None,
                                      "trace": [], "state_recovery_status": "unavailable; no state/outcome inferred",
                                      "metrics": {"agent_calls": len(getattr(agent, "calls", [])) if isinstance(getattr(agent, "calls", None), list) else 0,
                                                  "tool_calls": None, "measurement_coverage": {}}}
                        finally:
                            if agent is not None and hasattr(agent, "close"):
                                try:
                                    agent.close()
                                except Exception:
                                    if record is not None:
                                        record["termination"] = "infrastructure_error"
                                        record["error"] = "Adapter cleanup failed"
                        kind = ("engineering_control" if config.get("execution_purpose") == "engineering_control" else
                                "authored_reference_replay" if config["agent"]["type"] == "reference" else
                                "mock_model_integration" if config["agent"].get("model", "").startswith("mockllm/") else "evaluated_agent")
                        record.update(task_snapshot=deepcopy(task), execution_kind=kind,
                                      pack_id=pack.id, evaluation_mode=pack.mode(task), trial_index=trial,
                                      attempt_index=attempt, experiment_id=experiment["experiment_id"],
                                      config_sha256=experiment["config_sha256"],
                                      provenance_sha256=digest(experiment["provenance"]))
                        attach_agent_usage(record, agent)
                        if hasattr(pack, "retain_artifacts"):
                            try:
                                record["portable_artifacts"] = pack.retain_artifacts(record, folder)
                            except Exception as exc:
                                record.update(termination="infrastructure_error",
                                              error="Artifact retention failed: " + type(exc).__name__, task_success=None)
                        correlation = task_span.correlation()
                        if correlation:
                            record["telemetry"] = correlation
                        with span("sarj.evaluation") as evaluation_span:
                            result = grade_record(pack, task, record)
                            evaluation_span.set_attributes({"sarj.evaluation.status": result.get("status"),
                                                            "sarj.task.success": result.get("task_success")})
                        if config.get("assessment_mode") == "agent_workflow":
                            result["source_evaluation_family"] = result.get("family")
                            result["family"] = reporting_family(task)
                        result.update(trial_index=trial, attempt_index=attempt)
                        write_json(folder / "record.json", record)
                        write_json(folder / "evaluation.json", result)
                        write_json(folder / "review_template.json", pack.review_template(task, record))
                        write_json(folder / "complete.json", {"record_sha256": digest(record), "evaluation_sha256": digest(result)})
                        attempts.append({"pack_id": pack.id, "task_id": task["task_id"], "trial": trial,
                                         "attempt": attempt, "run_id": record["run_id"], "termination": record["termination"],
                                         "path": folder.relative_to(output).as_posix()})
                        task_span.set_attributes({"sarj.termination": record.get("termination"),
                                                  "sarj.execution.kind": record.get("execution_kind"),
                                                  "sarj.evaluation.status": result.get("status"),
                                                  "sarj.task.success": result.get("task_success")})
                        telemetry.record_trial(record, result)
                    if record["termination"] != "infrastructure_error" or attempt > config["infrastructure_retries"]:
                        results.append(result)
                        replace_json(output / "progress.json", {"completed_trials": len(results),
                            "planned_trials": len(selected) * config["trials_per_task"], "attempts": attempts})
                        if trial_observer is not None:
                            stop_reason = trial_observer(record, result)
                            if stop_reason is not None and not isinstance(stop_reason, str):
                                raise ValueError("A trial observer stop reason must be text")
                        break
                if stop_reason:
                    break
            if stop_reason:
                break
        summary = summarize(results)
        if config.get('assessment_mode')=='agent_workflow':
            from evaluation.agent_assessment import summarize_agents
            expected=[{'task_id':t['task_id'],'case_id':t.get('benchmark_metadata',{}).get('underlying_case_id',t['task_id']),
                       'domain':t['domain'],'family':reporting_family(t)} for _,t in selected]
            summary['agent_assessment']=summarize_agents(results,expected,trials=config['trials_per_task'])
            summary['score_interpretation']='Agent headline rates are in agent_assessment; pending/missing/unscored trials prevent a completed headline score.'
            if any(type(r.get('task_success')) is not bool for r in results) or len(results)!=len(selected)*config['trials_per_task']:
                summary['strict_pass_rate']=None
        summary.update(experiment_id=experiment["experiment_id"], total_attempts=len(attempts),
                       planned_trials=len(selected) * config["trials_per_task"], stop_reason=stop_reason,
                       infrastructure_attempts=sum(a["termination"] == "infrastructure_error" for a in attempts),
                       by_pack={p: summarize([r for r in results if r["pack_id"] == p]) for p in sorted({r["pack_id"] for r in results})},
                       by_evaluation_mode={mode: summarize([r for r in results if r["evaluation_mode"] == mode])
                                           for mode in sorted({r["evaluation_mode"] for r in results})},
                       reliability=_reliability(results, config["trials_per_task"]),
                       attempts=attempts, human_validation="pending",
                       notice="Reference/mock runs verify integration, not model performance; dialogue-smoke is excluded from benchmark claims.")
        replace_json(output / "summary.json", summary)
        with (output / "results.csv").open("w", encoding="utf-8", newline="") as out:
            fields = ["pack_id", "task_id", "evaluation_mode", "trial_index", "attempt_index", "execution_kind", "status", "task_success", "termination"]
            writer = csv.DictWriter(out, fieldnames=fields, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(results)
        report = f"# Sarj local run\n\nExperiment: {experiment['experiment_id']}\n\n" + "\n".join([
            f"- Logical trials: {summary['trials']}; retained attempts: {len(attempts)}.",
            f"- Strict scored: {summary['strict_scored']}; passed: {summary['strict_passed']}; pending review: {summary['pending_review']}.",
            f"- Execution kinds: {json.dumps(summary['execution_kinds'])}.",
            "- Per-pack results and attempt provenance: summary.json; flat results: results.csv.",
            "- Full records contain private state. Never send them to evaluated models.",
            "- Passing reference/mock runs establish software behavior only. Human validation remains pending."])
        (output / "REPORT.md").write_text(report + "\n", encoding="utf-8")
    if config.get("telemetry", {}).get("enabled"):
        summary["telemetry"] = telemetry.summary()
        replace_json(output / "summary.json", summary)
    return summary
