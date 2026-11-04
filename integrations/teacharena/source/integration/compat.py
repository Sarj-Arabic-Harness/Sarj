"""Compatibility shim between the released TeachArena evaluator and upstream tau²-bench.

The released ``evaluator/`` modules were written against an earlier tau² API. Current
upstream (``tau2/runner/simulation.py``) calls::

    evaluate_simulation(simulation=..., task=..., evaluation_type=...,
                        solo_mode=..., domain=..., mode=..., env_kwargs=...)

while the released ``evaluate_simulation`` takes ``environment_db`` and knows nothing
about ``mode`` / ``env_kwargs`` / ``strict_replay``. Without this shim the dialogue runs
to completion and then dies at scoring with::

    TypeError: evaluate_simulation() got an unexpected keyword argument 'mode'

so the task is recorded as ``infrastructure_error`` and no reward is produced.

What the extra arguments mean upstream, and what this shim does with them:

``mode``
    HALF_DUPLEX or FULL_DUPLEX. TeachArena is a half-duplex benchmark and every
    reported number was produced that way, so HALF_DUPLEX is passed through as a
    no-op. FULL_DUPLEX is **rejected loudly** rather than silently ignored: the
    released evaluator has no full-duplex trajectory handling, and quietly scoring a
    full-duplex run with half-duplex logic would produce a number that looks valid
    and is not comparable to anything.

``env_kwargs``
    Forwarded to the environment constructor upstream. The released evaluator builds
    its environment from ``environment_db`` instead, so a non-empty ``env_kwargs`` is
    surfaced as a warning — it means the caller wanted an environment variant this
    evaluator will not honour.

``strict_replay``
    Controls whether environment replay raises on a mismatch. The released evaluator
    always replays strictly, so ``strict_replay=False`` is reported as unsupported
    rather than pretended.

Install by importing this module once before any run; it patches
``tau2.evaluator.evaluator.evaluate_simulation`` in place.
"""

from __future__ import annotations

import functools
import inspect

from loguru import logger

_PATCH_FLAG = "_teacharena_compat_wrapped"


def install() -> bool:
    """Wrap the released ``evaluate_simulation`` so upstream can call it.

    Returns True if a wrapper was installed, False if it was already present or the
    released evaluator already accepts the upstream signature (nothing to do).
    """
    from tau2.evaluator import evaluator as ev

    target = getattr(ev, "evaluate_simulation", None)
    if target is None:
        raise RuntimeError(
            "tau2.evaluator.evaluator.evaluate_simulation not found; the released "
            "evaluator files are probably not installed under src/tau2/evaluator/"
        )
    if getattr(target, _PATCH_FLAG, False):
        return False

    params = inspect.signature(target).parameters
    # Already upstream-shaped (a future release may ship it) — leave it alone.
    if "mode" in params and "env_kwargs" in params:
        return False

    accepts_env_db = "environment_db" in params

    @functools.wraps(target)
    def evaluate_simulation(*args, **kwargs):
        mode = kwargs.pop("mode", None)
        env_kwargs = kwargs.pop("env_kwargs", None)
        strict_replay = kwargs.pop("strict_replay", None)

        # Current tau² also permits the three compatibility arguments to be passed
        # positionally after ``domain``. The released evaluator's sixth positional
        # argument is ``environment_db``, so peel off an upstream-shaped tail rather
        # than accidentally binding ``mode`` as the database.
        if len(args) > 5:
            tail = list(args[5:])
            first = tail[0]
            first_name = getattr(first, "name", str(first)).upper()
            upstream_tail = len(tail) > 1 or "DUPLEX" in first_name
            if upstream_tail:
                if len(tail) > 3:
                    raise TypeError(
                        "evaluate_simulation received more positional arguments "
                        "than the current tau² signature supports"
                    )
                args = args[:5]
                mode = tail[0]
                if len(tail) >= 2:
                    env_kwargs = tail[1]
                if len(tail) >= 3:
                    strict_replay = tail[2]

        if mode is not None:
            name = getattr(mode, "name", str(mode)).upper()
            if "FULL_DUPLEX" in name:
                raise NotImplementedError(
                    "TeachArena's released evaluator only implements half-duplex "
                    "scoring, which is how every reported number was produced. "
                    "Re-run with the default HALF_DUPLEX communication mode; a "
                    "full-duplex trajectory scored by this evaluator would not be "
                    "comparable to the published results."
                )

        if env_kwargs:
            logger.warning(
                "TeachArena compat: ignoring env_kwargs={} — the released evaluator "
                "builds its environment from environment_db, so this variant will "
                "not be applied.",
                env_kwargs,
            )
        if strict_replay is False:
            logger.warning(
                "TeachArena compat: strict_replay=False requested but the released "
                "evaluator always replays strictly; proceeding strictly."
            )
        if not accepts_env_db:
            kwargs.pop("environment_db", None)
        return target(*args, **kwargs)

    setattr(evaluate_simulation, _PATCH_FLAG, True)
    ev.evaluate_simulation = evaluate_simulation

    # tau2/__init__.py and the gym re-export the symbol; rebind those too so a
    # caller that imported it early does not keep the unwrapped version.
    for mod_name in ("tau2", "tau2.runner.simulation", "tau2.gym.gym_agent"):
        import sys

        mod = sys.modules.get(mod_name)
        if mod is not None and hasattr(mod, "evaluate_simulation"):
            mod.evaluate_simulation = evaluate_simulation

    logger.info("TeachArena compat: evaluate_simulation wrapped for upstream tau²")
    return True


def _evaluation_type_for(task, EvaluationType):
    """Pick the EvaluationType that actually covers a task's reward_basis.

    Upstream's runner defaults to ``EvaluationType.ALL``, which evaluates ENV +
    ACTION + COMMUNICATE. Every TeachArena task lists NL_ASSERTION in its
    reward_basis, and most also list CONTENT_QUALITY, so ALL makes the evaluator
    raise "NL assertions are part of the reward basis, but they are not being
    evaluated" — the run dies at scoring with no reward. Choose per task instead of
    forcing one type on the whole set, because the three stages differ.
    """
    basis = set()
    crit = getattr(task, "evaluation_criteria", None)
    if crit is not None:
        basis = {str(getattr(b, "value", b)).upper() for b in (getattr(crit, "reward_basis", None) or [])}
    task_type = str(getattr(task, "task_type", "") or "")

    if task_type == "situated_tutoring" or "TUTORING_NL_ASSERTIONS" in basis:
        return EvaluationType.SITUATED_TUTORING
    if "CONTENT_QUALITY" in basis:
        return EvaluationType.ALL_WITH_CONTENT_QUALITY
    if "NL_ASSERTION" in basis:
        return EvaluationType.ALL_WITH_NL_ASSERTIONS
    return None


def install_evaluation_type_selection() -> bool:
    """Route each task to an EvaluationType that covers its reward_basis."""
    from tau2.evaluator import evaluator as ev

    target = ev.evaluate_simulation
    if getattr(target, "_teacharena_evaltype", False):
        return False
    EvaluationType = ev.EvaluationType

    @functools.wraps(target)
    def evaluate_simulation(*args, **kwargs):
        task = kwargs.get("task")
        if task is None and len(args) >= 2:
            task = args[1]
        given = kwargs.get("evaluation_type")
        if given is None and len(args) >= 3:
            given = args[2]
        # Only override the upstream default; an explicit non-ALL choice is respected.
        if task is not None and given == EvaluationType.ALL:
            picked = _evaluation_type_for(task, EvaluationType)
            if picked is not None and picked != given:
                logger.debug("TeachArena compat: task {} -> {}",
                             getattr(task, "id", "?"), picked)
                if "evaluation_type" in kwargs or len(args) < 3:
                    kwargs["evaluation_type"] = picked
                else:
                    args = args[:2] + (picked,) + args[3:]
        return target(*args, **kwargs)

    setattr(evaluate_simulation, "_teacharena_evaltype", True)
    setattr(evaluate_simulation, _PATCH_FLAG, getattr(target, _PATCH_FLAG, False))
    ev.evaluate_simulation = evaluate_simulation
    import sys
    for mod_name in ("tau2", "tau2.runner.simulation", "tau2.gym.gym_agent"):
        mod = sys.modules.get(mod_name)
        if mod is not None and hasattr(mod, "evaluate_simulation"):
            mod.evaluate_simulation = evaluate_simulation
    return True


# --- tool-schema normalisation -------------------------------------------------

def _collapse_anyof(node):
    """Give every ``anyOf`` node an explicit type by dropping its null branch.

    Pydantic renders ``Optional[int]`` as ``{"anyOf": [{"type":"integer"},
    {"type":"null"}]}`` with no top-level ``type``. Twenty of the EduAgent tool
    parameters are optional, and Gemini refuses the *entire request* when a function
    declaration contains such a node ("schema didn't specify the schema type field"),
    so no task can run at all. Collapsing to the single non-null branch keeps the
    parameter optional (it stays out of ``required``) while giving the schema the
    concrete type every provider expects.
    """
    if isinstance(node, list):
        return [_collapse_anyof(x) for x in node]
    if not isinstance(node, dict):
        return node
    node = {k: _collapse_anyof(v) for k, v in node.items()}
    if "anyOf" in node and "type" not in node:
        branches = [b for b in node["anyOf"]
                    if isinstance(b, dict) and b.get("type") != "null"]
        if len(branches) == 1:
            merged = dict(branches[0])
            for k, v in node.items():
                if k != "anyOf" and k not in merged:
                    merged[k] = v
            return merged
    return node


def install_tool_schema_normalisation() -> bool:
    """Normalise every tool's OpenAI schema as it is produced."""
    try:
        from tau2.environment.tool import Tool
    except Exception as exc:  # pragma: no cover
        logger.warning("TeachArena compat: tool schema normalisation skipped: {}", exc)
        return False

    prop = getattr(Tool, "openai_schema", None)
    if prop is None:
        return False

    inner = prop.fget if isinstance(prop, property) else prop
    if getattr(inner, "_teacharena_normalised", False):
        return False

    def openai_schema(self):
        return _collapse_anyof(inner(self))

    openai_schema._teacharena_normalised = True
    Tool.openai_schema = property(openai_schema)
    return True
