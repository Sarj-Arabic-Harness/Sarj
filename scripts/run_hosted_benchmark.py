#!/usr/bin/env python3
"""Bounded hosted verification through Sarj's existing experiment runner.

No local weights, local inference server, action repair or semantic auto-scoring.
The native user interpreter has an independent configuration and shared cost cap.
"""
import argparse
from copy import deepcopy
import getpass
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from runtime.adapters import InspectTransport, reported_usage
from runtime.experiments import registry_for, resolve_config, run_experiment, select_tasks
from runtime.hosted_budget import HostedBudget, HostedBudgetExceeded, MODEL
from runtime.native_tools import NativeToolAgent
from runtime.paths import benchmark_config, current_benchmark, read_config
from verification.reporting import failure_kind


class BudgetTransport(InspectTransport):
    def __init__(self, ledger, *args, **kwargs):
        self.ledger = ledger
        super().__init__(*args, **kwargs)

    def generate_tools(self, messages, tools, timeout):
        from inspect_ai.model._openai import openai_chat_tools
        encoded = json.dumps({"messages": [m.model_dump(exclude_none=True) for m in messages],
                              "tools": openai_chat_tools(tools)}, ensure_ascii=False).encode()
        ticket = self.ledger.reserve(role="agent", model=self.model_id, request_bytes=len(encoded),
                                     max_output_tokens=self.generation["max_tokens"])
        try:
            output = super().generate_tools(messages, tools, timeout)
            usage = reported_usage(output.usage)
            self.ledger.settle(ticket, usage["input_tokens"], usage["output_tokens"])
            return output
        except BaseException:
            self.ledger.uncertain(ticket)
            raise


class BudgetInterpreterTransport(InspectTransport):
    """Separate user-role requests reserve against the same spend ceiling."""
    def __init__(self, ledger, *args, **kwargs):
        self.ledger=ledger
        super().__init__(*args, **kwargs)

    def generate(self, messages, timeout):
        encoded=json.dumps([m.model_dump(exclude_none=True) for m in messages],ensure_ascii=False).encode()
        ticket=self.ledger.reserve(role='simulator',model=self.model_id,request_bytes=len(encoded),max_output_tokens=self.generation['max_tokens'])
        try:
            output=super().generate(messages,timeout)
            usage=reported_usage(output.usage)
            self.ledger.settle(ticket,usage['input_tokens'],usage['output_tokens'])
            return output
        except BaseException:
            self.ledger.uncertain(ticket)
            raise


def configurations(cohort="expanded100"):
    result = []
    if cohort == "expanded100":
        for language in current_benchmark()['configs']:
            config = read_config(benchmark_config(language))
            config["execution_purpose"] = "model_evaluation"
            config["agent"]["model"] = "openai/" + MODEL
            config["agent"]["base_url"] = "https://api.openai.com/v1"
            config["infrastructure_retries"] = 0
            if config.get('user_simulator',{}).get('mode')=='hybrid':
                config['user_simulator'].update(model='openai/'+MODEL,base_url='https://api.openai.com/v1')
            result.append(("arabic-" + language, config))
        return result
    for language in ("en", "ar"):
        config = json.loads((ROOT / f"configs/archive/baseline150/run.organized.{language}.json").read_text())
        result.append(("paired-" + language, config))
    team = json.loads((ROOT / "configs/native/team.json").read_text())
    team["agent"] = {"type": "inspect", "model": "openai/" + MODEL,
                     "action_interface": "native", "controller_language": "ar",
                     "request_timeout": 90, "generation": {"temperature": 0, "max_tokens": 4000}}
    team["user_simulator"] = {"mode": "hybrid", "model": "openai/" + MODEL,
                              "request_timeout": 60, "max_output_tokens": 1024}
    result.append(("team-hybrid", team))
    government = json.loads((ROOT / "configs/native/government.json").read_text())
    government["agent"] = deepcopy(team["agent"])
    result.append(("government", government))
    for _, config in result:
        config["execution_purpose"] = "model_evaluation"
        config["agent"]["model"] = "openai/" + MODEL
        config["agent"]["base_url"] = "https://api.openai.com/v1"
        config["infrastructure_retries"] = 0
    return result


def smoke_selection(config, name, *, new_cases_only=False):
    registry = registry_for(resolve_config(config))
    tasks = [task for _,task in select_tasks(config,registry)]
    if new_cases_only:
        baseline = {r["underlying_case_id"] for r in json.loads((ROOT / "curated/index.json").read_text())}
        tasks = [t for t in tasks if t.get("benchmark_metadata", {}).get("underlying_case_id") not in baseline]
    if name.startswith(("paired", "arabic")):
        seen = set()
        selected = []
        for task in tasks:
            family = task["domain_context"]["pilot_family"]
            profile=task.get('benchmark_metadata',{}).get('capability_profile',{}).get('kind')
            coverage_key=(family,profile) if profile is not None else family
            if coverage_key not in seen:
                selected.append(task["task_id"])
                seen.add(coverage_key)
        return selected
    if name == "team-hybrid":
        return [next(t["task_id"] for t in tasks if t["domain"] == domain) for domain in ("islamic", "commercial")]
    return [tasks[0]["task_id"]]


def report(output, ledger):
    rows, groups = [], {}
    for name in ("arabic-ar", "paired-en", "paired-ar", "team-hybrid", "government"):
        folder = output / name
        if not folder.exists():
            continue
        summary = folder / "summary.json"
        if summary.exists():
            groups[name] = json.loads(summary.read_text())
        for path in sorted(folder.rglob("evaluation.json")):
            value = json.loads(path.read_text())
            record_path = path.with_name("record.json")
            record = json.loads(record_path.read_text())
            rows.append({"group": name, "pack": value["pack_id"], "task_id": value["task_id"],
                         "status": value["status"], "task_success": value.get("task_success"),
                         "termination": value["termination"], "family": value.get("family"),
                         "classification": failure_kind(record, value),
                         "failed_checks": [key for key, check in value.get("checks", {}).items() if check.get("status") == "fail"],
                         "native_source_outcome": value.get("native_medagent_verifier"),
                         "record": str(record_path.relative_to(output)), "evaluation": str(path.relative_to(output))})
    result = {"schema_version": "sarj-hosted-run-v1", "model": MODEL,
              "run_kind": "smoke" if json.loads((output / "run.json").read_text())["smoke"] else "full",
              "trials_completed": len(rows), "groups": {name: {key: value for key, value in summary.items() if key != "attempts"} for name,summary in groups.items()},
              "budget": ledger.summary(), "trials": rows,
              "human_validation": "pending", "local_inference": False}
    (output / "results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--api-key-stdin", action="store_true")
    parser.add_argument("--smoke", action="store_true")
    parser.add_argument('--task',action='append',help='Explicit bounded case rerun; repeat for multiple task IDs')
    parser.add_argument("--cohort", choices=("baseline", "expanded100"), default="expanded100")
    parser.add_argument("--max-usd", type=float, default=5)
    parser.add_argument("--budget-db", type=Path, help="Reuse a smoke run's ledger so the total cap spans both runs")
    args = parser.parse_args()
    if args.api_key_stdin:
        os.environ["OPENAI_API_KEY"] = getpass.getpass("API credential (hidden): ")
    if not os.environ.get("OPENAI_API_KEY"):
        parser.error("OPENAI_API_KEY must be configured outside repository files")
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    ledger = HostedBudget(args.budget_db.resolve()) if args.budget_db else HostedBudget.create(output / "budget.sqlite", args.max_usd)
    os.environ["SARJ_HOSTED_BUDGET_DB"] = ledger.path
    (output / "run.json").write_text(json.dumps({"model": MODEL, "smoke": args.smoke,
        "cohort": args.cohort, "requested_task_ids":args.task, "smoke_selection": "explicit tasks" if args.task else "new cases and all family/profile combinations" if args.smoke and args.cohort == "expanded100" else "full selection or baseline smoke",
        "api_endpoint": "https://api.openai.com/v1", "agent_max_output_tokens": 4000,
        "simulator_max_output_tokens": 512 if args.cohort=='expanded100' else 1024, "simulator_model": MODEL,
        "max_retries": 0, "local_inference": False, "budget": ledger.summary()}, indent=2) + "\n")
    def factory(spec, pack, task, folder):
        transport = BudgetTransport(ledger, spec["model"], base_url=spec["base_url"],
            generation={**spec["generation"], "timeout": spec["request_timeout"]},
            model_args={"responses_api": False, "responses_store": False, "streaming": False})
        return NativeToolAgent(transport, controller_language=spec["controller_language"], request_timeout=spec["request_timeout"])
    stopped = None
    try:
        for name, config in configurations(args.cohort):
            if args.task:
                if config.get('task_ids') and not set(args.task) <= set(config['task_ids']):
                    raise ValueError('Requested task is outside this cohort; use its explicit preserved configuration')
                config['task_ids']=args.task
            elif args.smoke:
                config["task_ids"] = smoke_selection(config, name, new_cases_only=args.cohort == "expanded100")
            count = 0
            def observer(record, grade):
                nonlocal count
                count += 1
                print(json.dumps({"event": "trial_completed", "group": name, "trial": count,
                    "task": record["task_id"], "status": grade["status"], "success": grade.get("task_success"),
                    "termination": record["termination"], "usd_upper_estimate": ledger.summary()["charged_or_reserved_usd"]}), flush=True)
                if record["termination"] == "infrastructure_error" or grade["termination"] == "evaluator_error":
                    return "Stop after an infrastructure/grader issue; preserve the actual trial without filling the remaining population."
                return None
            registry=registry_for(resolve_config(config))
            for pack_id in config['packs']:
                pack=registry.get(pack_id)
                if config.get('user_simulator',{}).get('mode')=='hybrid' and hasattr(pack,'bind_user_transport'):
                    settings=config['user_simulator']
                    pack.bind_user_transport(lambda settings=settings: BudgetInterpreterTransport(ledger,settings['model'],
                        base_url=settings.get('base_url'),generation={'max_tokens':settings.get('max_output_tokens',512),'temperature':0},
                        model_args={'responses_api':False,'responses_store':False,'streaming':False}))
            summary = run_experiment(config, output / name, registry=registry, agent_factory=factory, trial_observer=observer)
            report(output, ledger)
            if summary.get("stop_reason"):
                stopped = summary["stop_reason"]
                break
    finally:
        result = report(output, ledger)
        result["stop_reason"] = stopped
        (output / "results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
        print(json.dumps({"event": "run_finished", "trials": result["trials_completed"], "budget": result["budget"], "stop_reason": stopped}), flush=True)
        os.environ.pop("OPENAI_API_KEY", None)
        os.environ.pop("SARJ_HOSTED_BUDGET_DB", None)


if __name__ == "__main__":
    main()
