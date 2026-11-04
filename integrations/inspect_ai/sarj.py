"""Native Inspect tasks using Sarj's existing execution and grading contracts."""
from __future__ import annotations

import asyncio
from copy import deepcopy
import json
import importlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from inspect_ai import Task, task
from inspect_ai.dataset import Sample
from inspect_ai.model import ModelOutput, get_model
from inspect_ai.scorer import Score, accuracy, scorer
from inspect_ai.solver import solver
from inspect_ai.util import store

from evaluation.check_functions import review_template
from runtime.adapters import BorrowedInspectTransport, ModelAgent, attach_agent_usage
from runtime.experiments import grade_record, provenance
from runtime.packs import builtin_registry
from runtime.simulators import DialogueUser


@task
def sarj(pack: str = "education", family: str | None = None, task_id: str | None = None,
         user_mode: str = "scripted", plugins: str = "") -> Task:
    """Select a trusted pack; model IDs/epochs are standard Inspect options."""
    if user_mode not in {"scripted", "hybrid", "llm"}:
        raise ValueError("Unsupported user mode")
    def user_factory(task, state):
        return DialogueUser(task)  # Overridden within each active sample if a model role is required.
    registry = builtin_registry(ROOT, dialogue_user=user_factory)
    for spec in filter(None, plugins.split(",")):
        module, function = spec.split(":")
        getattr(importlib.import_module(module), function)(registry, ROOT)
    selected_pack = registry.get(pack)
    if user_mode not in selected_pack.supported_user_modes:
        raise ValueError("Requested user mode is unsupported by this pack; HP1 permissions stay scripted")
    selected_pack.validate()
    selected = {t["task_id"]: t for t in selected_pack.tasks()
                if (not family or t.get("domain_context", {}).get("pilot_family") == family)
                and (not task_id or t["task_id"] == task_id)}
    if not selected:
        raise ValueError("No matching Sarj tasks")

    @solver
    def run_sarj():
        async def solve(state, generate):
            task_record = deepcopy(selected[str(state.sample_id)])
            loop = asyncio.get_running_loop()
            model = get_model()
            agent = ModelAgent(BorrowedInspectTransport(model, loop), request_timeout=60)
            trial_pack = deepcopy(selected_pack)
            if user_mode != "scripted":
                # required=True prevents Inspect's default-role fallback to the evaluated model.
                user_model = get_model(role="user_simulator", required=True)
                if hasattr(trial_pack, "configure_user"):
                    trial_pack.configure_user({"mode": user_mode, "model": str(user_model),
                                               "base_url": user_model.api.base_url})
                    if hasattr(trial_pack, "bind_user_transport"):
                        trial_pack.bind_user_transport(lambda: BorrowedInspectTransport(user_model, loop, {"max_tokens": 256}))
                else:
                    trial_pack.bindings["simulator_factory"] = lambda task, initial: DialogueUser(
                        task, mode=user_mode,
                        transport=BorrowedInspectTransport(user_model, loop, {"max_tokens": 256}))
            record = await asyncio.to_thread(trial_pack.run, task_record, agent)
            attach_agent_usage(record, agent)
            kind = "mock_model_integration" if str(model).startswith("mockllm/") else "evaluated_agent"
            record.update(task_snapshot=task_record, execution_kind=kind, pack_id=pack,
                          evaluation_mode=trial_pack.mode(task_record))
            result = grade_record(trial_pack, task_record, record)
            store().set("sarj.record", record)
            store().set("sarj.evaluation", result)
            final = record.get("final_response")
            state.output = ModelOutput.from_content(str(model), final if isinstance(final, str) else json.dumps(final, ensure_ascii=False))
            state.completed = True
            return state
        return solve

    @scorer(metrics=[accuracy()])
    def sarj_grade():
        async def score(state, target):
            record = store().get("sarj.record")
            result = store().get("sarj.evaluation")
            metadata = {"sarj_evaluation": result, "sarj_record": record,
                        "review_template": selected_pack.review_template(record["task_snapshot"], record)}
            if type(result["task_success"]) is not bool:
                return Score.unscored(reason=result["status"], explanation="Required human review pending or infrastructure failure.", metadata=metadata)
            return Score(value=int(result["task_success"]), explanation="Sarj strict task success.", metadata=metadata)
        return score

    pack_provenance = selected_pack.provenance()
    if user_mode != "scripted" and hasattr(selected_pack, "configure_user"):
        pack_provenance["user_simulator"] = {"mode": user_mode,
            "model_selection": "required Inspect user_simulator role; exact model recorded per sample"}
    return Task(dataset=[Sample(id=key, input=t["agent_input"]["user_request"]) for key, t in selected.items()],
                solver=run_sarj(), scorer=sarj_grade(), version="sarj-framework-v1",
                metadata={"pack": pack, "pack_version": selected_pack.manifest["pack_version"],
                          "status": selected_pack.manifest["status"], "user_mode": user_mode,
                          "framework_provenance": provenance(ROOT), "pack_provenance": pack_provenance})
