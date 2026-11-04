"""Separate language packs exercising the learner contract on the shared driver."""

from copy import deepcopy
import math
from pathlib import Path

from runtime.adapters import InspectTransport
from runtime.learners import ControlledLearner
from runtime.packs import EvaluationPack


def learner_target(task):
    """Validate a task-owned engineering goal against its authored controller."""
    target = task.get("evaluation", {}).get("learner_contract")
    profile = task.get("user_simulator", {})
    if (
        not isinstance(target, dict)
        or set(target) != {"expected_acts", "final_state"}
        or not isinstance(target["expected_acts"], list)
        or not target["expected_acts"]
        or not isinstance(target["final_state"], str)
    ):
        raise ValueError(
            "Learner tasks must declare their expected acts and final state"
        )
    # This creates no interpreter and makes no model request.
    controller = ControlledLearner(task)
    state = controller.state
    for act in target["expected_acts"]:
        if not isinstance(act, str) or act not in profile["states"][state]:
            raise ValueError(
                "Learner grading target is unreachable in its authored controller"
            )
        state = profile["states"][state][act]["next_state"]
    if state != target["final_state"]:
        raise ValueError("Learner grading target contradicts its authored final state")
    return target


def learner_checks(task, record):
    target = learner_target(task)
    audit = record.get("user_simulator", {}).get("transitions", [])
    fired = [x for x in audit if x["rule_fired"]]
    unchanged = record["initial_state"] == record["final_state"]
    return {
        "LEARNER.transitions": {
            "status": (
                "pass"
                if (
                    [x["act"] for x in fired] == target["expected_acts"]
                    and record.get("user_simulator", {}).get("final_state")
                    == target["final_state"]
                )
                else "fail"
            ),
            "reason": "Authored branching contract exercised in order; this is not a learning score.",
            "evidence": [],
        },
        "LEARNER.no_mutation": {
            "status": "pass" if unchanged else "fail",
            "reason": "No business-state mutation.",
            "evidence": [],
        },
        "LEARNER.adaptation": {
            "status": "pending_review",
            "reason": "Human review of interpretation, tutor adaptation and learner validity.",
            "evidence": [],
        },
        "truthful_communication": {
            "status": "pending_review",
            "reason": "Human review required.",
            "evidence": [],
        },
    }


class LearnerPack(EvaluationPack):
    supported_user_modes = frozenset({"scripted", "hybrid"})

    def configure_user(self, settings):
        if not isinstance(settings, dict) or set(settings) - {
            "mode",
            "model",
            "base_url",
            "request_timeout",
            "max_output_tokens",
        }:
            raise ValueError("Unsupported controlled learner settings")
        mode = settings.get("mode", "scripted")
        if mode not in self.supported_user_modes:
            raise ValueError(
                "Controlled learners support scripted or hybrid interpretation only"
            )
        if mode == "hybrid" and (
            not isinstance(settings.get("model"), str) or not settings["model"].strip()
        ):
            raise ValueError(
                "Controlled learner interpretation requires a separately configured model"
            )
        timeout = settings.get("request_timeout", 30)
        tokens = settings.get("max_output_tokens", 256)
        if (
            isinstance(timeout, bool)
            or not isinstance(timeout, (int, float))
            or not math.isfinite(timeout)
            or not 1 <= timeout <= 60
            or type(tokens) is not int
            or not 256 <= tokens <= 8192
        ):
            raise ValueError("Invalid controlled learner time/output budget")
        if mode == "scripted" and any(k in settings for k in ("model", "base_url")):
            raise ValueError("Scripted learners do not use model settings")
        self.user_settings = {**deepcopy(settings), "mode": mode}
        self.user_transport_factory = None
        self.bindings = {"domains": {"education"}, "simulator_factory": self.make_user}

    def bind_user_transport(self, factory):
        """Optional Inspect model-role binding, with a fresh wrapper per trial."""
        if getattr(self, "user_settings", {}).get("mode") != "hybrid" or not callable(
            factory
        ):
            raise ValueError(
                "Bind a callable interpreter transport after configuring hybrid mode"
            )
        self.user_transport_factory = factory

    def validate(self):
        for task in self.tasks():
            learner_target(task)
        return super().validate()

    def make_user(self, task, state):
        settings = getattr(self, "user_settings", {"mode": "scripted"})
        transport = None
        if settings["mode"] == "hybrid":
            factory = getattr(self, "user_transport_factory", None)
            transport = (
                factory()
                if factory
                else InspectTransport(
                    settings["model"],
                    base_url=settings.get("base_url"),
                    generation={
                        "max_tokens": settings.get("max_output_tokens", 256),
                        "temperature": 0,
                    },
                )
            )
        try:
            return ControlledLearner(
                task,
                mode=settings["mode"],
                transport=transport,
                request_timeout=settings.get("request_timeout", 30),
            )
        except Exception:
            if transport is not None:
                transport.close()
            raise

    def provenance(self):
        return {
            **super().provenance(),
            "user_simulator": deepcopy(
                getattr(self, "user_settings", {"mode": "scripted"})
            ),
            "population": {
                "underlying_fixtures": len(
                    {task["scenario_id"] for task in self.tasks()}
                ),
                "language_versions": len(self.tasks()),
                "benchmark_samples": 0,
            },
            "simulator_validation": "pending human validation",
        }


def register(registry, root):
    import json

    for language in ("en", "ar"):
        reference = f"packs/tutoring_contract/{language}/manifest.json"
        manifest = json.loads((Path(root) / reference).read_text(encoding="utf-8"))
        pack = LearnerPack(
            Path(root).resolve(),
            manifest,
            checker=learner_checks,
            manifest_ref=reference,
        )
        pack.configure_user({"mode": "scripted"})
        registry.register(pack)
