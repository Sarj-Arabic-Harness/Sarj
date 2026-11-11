#!/usr/bin/env python3
"""Install TeachArena into a tau²-bench checkout so Stage 3 actually runs.

``REPRODUCTION_STAGE3.md`` says to drop ``runtime/`` into ``src/tau2/domains/``. That
is necessary but not sufficient: a clean upstream checkout is missing four things the
released code needs, and each one fails at a different point.

1. ``RewardType`` upstream has 5 members; the released evaluator references 16.
2. Upstream's task models omit TeachArena metadata stored under structured user
   instructions, evaluation criteria, and the task itself. Pydantic otherwise drops
   those fields silently when the released JSON is loaded.
3. ``edu_agent`` is never registered, so ``--domain edu_agent`` cannot be resolved.
4. Upstream calls ``evaluate_simulation(..., mode=, env_kwargs=)``; the released
   evaluator has neither parameter, so scoring raises ``TypeError`` and the task is
   recorded as ``infrastructure_error`` *after* the dialogue has already run.

This script applies all four, idempotently, and verifies the result. Every edit to an
upstream file is additive and marked with a ``TEACHARENA`` comment so it can be found
and reverted.

    python3 install.py --tau2 /path/to/tau2-bench            # plan only
    python3 install.py --tau2 /path/to/tau2-bench --execute
    python3 install.py --tau2 /path/to/tau2-bench --verify
"""

from __future__ import annotations

import argparse
import ast
import importlib.util
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RELEASE = HERE.parent  # the downloaded TeachArena release root

MARK = "TEACHARENA"

RUNTIME_DEPENDENCIES = {
    "websockets": "websockets>=13",
    "docx": "python-docx",
    "pptx": "python-pptx",
    "openpyxl": "openpyxl",
}

# RewardType members the released evaluator uses that upstream may not define.
REWARD_TYPES = [
    "TUTORING_NL_ASSERTIONS", "TRAJECTORY_METRICS", "TURN_DENSE", "STUDENT_OUTCOME",
    "WEAK_MODEL_OUTCOME", "CONTENT_QUALITY", "PROCESS", "RESPONSE_CHECK",
    "GOAL_STATE", "INSIGHT_ACCURACY", "VISIBLE_TOOL_API_LEAK",
]

# Extra fields in the released JSON must be added to the model where they actually
# occur. Pydantic otherwise drops them silently, leaving the evaluators with no
# process constraints, goal state, rubric metadata, or tutoring state.
STRUCTURED_INSTRUCTION_FIELDS = '''
    # --- TEACHARENA: released structured-instruction fields ---
    student_model: Optional[dict] = Field(
        default=None,
        description=(
            "Situated-tutoring student model: persona, cognitive/metacognitive/"
            "noncognitive traits and knowledge_profile."
        ),
    )
    post_quiz: Optional[dict] = Field(
        default=None,
        description="Post-quiz concept check for situated_tutoring tasks.",
    )
    # --- end TEACHARENA ---
'''

EVALUATION_CRITERIA_FIELDS = '''
    # --- TEACHARENA: released evaluation-criteria fields ---
    process_constraints: Optional[list] = Field(
        default=None,
        description="Ordered process constraints scored by the PROCESS evaluator.",
    )
    expected_goal_state: Optional[dict] = Field(
        default=None,
        description="Target environment state scored by the GOAL_STATE evaluator.",
    )
    response_checks: Optional[list] = Field(
        default=None,
        description="Deterministic response checks scored by RESPONSE_CHECK.",
    )
    artifact_type: Optional[str] = Field(
        default=None,
        description="Artifact kind (quiz / slides / document) for CONTENT_QUALITY.",
    )
    task_specific_assertion_weight: Optional[float] = Field(
        default=None,
        description="Weight of task-specific NL assertions within the NL component.",
    )
    gold_trajectory: Optional[list] = Field(
        default=None, description="Reference trajectory, when provided."
    )
    # --- end TEACHARENA ---
'''

TASK_FIELDS = '''
    # --- TEACHARENA: released task fields ---
    task_type: Optional[str] = Field(
        default=None,
        description="TeachArena task family used to select evaluation behavior.",
    )
    # --- end TEACHARENA ---
'''


def say(msg: str) -> None:
    print(msg, flush=True)


def child_env(tau2: Path, **overrides: str) -> dict:
    """Preserve caller configuration while importing tau2 from this checkout."""
    env = os.environ.copy()
    env["PYTHONPATH"] = str(tau2 / "src")
    env.update(overrides)
    return env


def tau2_import_error(tau2: Path) -> str | None:
    """Return an actionable import error before any checkout is modified."""
    result = subprocess.run(
        [sys.executable, "-c", "import tau2"],
        cwd=str(tau2),
        env=child_env(tau2),
        capture_output=True,
        text=True,
    )
    if result.returncode == 0:
        return None
    lines = (result.stderr or result.stdout or "unknown import error").splitlines()
    return lines[-1] if lines else "unknown import error"


def missing_runtime_dependencies() -> list[str]:
    """Packages needed by upstream imports and all released Stage 3 tasks."""
    return [
        package
        for module, package in RUNTIME_DEPENDENCIES.items()
        if importlib.util.find_spec(module) is None
    ]


def scan_enum_refs(enum_name: str) -> list:
    """Enum members the released code references, in first-seen order."""
    seen, out = set(), []
    for root in (RELEASE / "runtime", RELEASE / "evaluator"):
        if not root.exists():
            continue
        for f in sorted(root.rglob("*.py")):
            for m in re.finditer(rf"{enum_name}\.([A-Z_]+)", f.read_text(encoding="utf-8")):
                if m.group(1) not in seen:
                    seen.add(m.group(1)); out.append(m.group(1))
    return out


def patch_enum(path: Path, enum_name: str, wanted: list, execute: bool) -> str:
    """Append missing members to an enum, preserving whatever upstream already has."""
    src = path.read_text(encoding="utf-8")
    try:
        tree = ast.parse(src)
    except SyntaxError as exc:
        return f"SKIP: cannot parse {path.name}: {exc}"
    cls = next(
        (node for node in tree.body
         if isinstance(node, ast.ClassDef) and node.name == enum_name),
        None,
    )
    if cls is None:
        return f"SKIP: {enum_name} not found in {path.name}"
    member_nodes = []
    existing = set()
    for node in cls.body:
        target = None
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            target = node.targets[0]
        elif isinstance(node, ast.AnnAssign):
            target = node.target
        if isinstance(target, ast.Name) and target.id.isupper():
            existing.add(target.id)
            member_nodes.append(node)
    if not member_nodes:
        return f"SKIP: {enum_name} has no member block"
    missing = [name for name in wanted if name not in existing]
    if not missing:
        return f"ok: {enum_name} already complete"
    values = {
        name: (name.lower() if enum_name == "TerminationReason" else name)
        for name in missing
    }
    add = "".join(
        f'    {name} = "{values[name]}"  # {MARK}\n' for name in missing
    )
    if execute:
        lines = src.splitlines(keepends=True)
        last_member_line = max(node.end_lineno for node in member_nodes)
        insert_at = sum(len(line) for line in lines[:last_member_line])
        path.write_text(src[:insert_at] + add + src[insert_at:], encoding="utf-8")
    return f"{enum_name}: added {len(missing)} ({', '.join(missing)})"


def patch_reward_type(path: Path, execute: bool) -> str:
    src = path.read_text(encoding="utf-8")
    # The enum may carry a docstring before its members, so anchor on the class and
    # then take the first run of member assignments inside it.
    cls = re.search(r"class RewardType\(str, Enum\):\n", src)
    if not cls:
        return "SKIP: could not locate the RewardType enum"
    tail = src[cls.end():]
    mem = re.search(r"((?:    [A-Z_]+ = \"[^\"]+\"\n)+)", tail)
    if not mem:
        return "SKIP: RewardType has no member block"
    block = mem.group(1)
    missing = [r for r in REWARD_TYPES if f"{r} = " not in block]
    if not missing:
        return "ok: RewardType already complete"
    add = "".join(f'    {r} = "{r}"  # {MARK}\n' for r in missing)
    if execute:
        path.write_text(src.replace(block, block + add, 1), encoding="utf-8")
    return f"added {len(missing)} RewardType members: {', '.join(missing)}"


def patch_model_fields(
    path: Path,
    class_name: str,
    fields: tuple[str, ...],
    field_block: str,
    execute: bool,
) -> str:
    """Append released JSON fields to their owning Pydantic model."""
    src = path.read_text(encoding="utf-8")
    try:
        tree = ast.parse(src)
    except SyntaxError as exc:
        return f"SKIP: cannot parse {path.name}: {exc}"
    cls = next(
        (node for node in tree.body
         if isinstance(node, ast.ClassDef) and node.name == class_name),
        None,
    )
    if cls is None or cls.end_lineno is None:
        return f"SKIP: could not locate class {class_name}"
    existing = {
        node.target.id
        for node in cls.body
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name)
    }
    wanted = set(fields)
    if wanted <= existing:
        return f"ok: {class_name} fields already present"
    partial = sorted(wanted & existing)
    if partial:
        missing = sorted(wanted - existing)
        return (f"SKIP: {class_name} has a partial TeachArena field set; "
                f"present={partial}, missing={missing}")
    lines = src.splitlines(keepends=True)
    insert_at = sum(len(line) for line in lines[:cls.end_lineno])
    if execute:
        path.write_text(
            src[:insert_at] + "\n" + field_block + src[insert_at:],
            encoding="utf-8",
        )
    return f"added {class_name} fields: {', '.join(fields)}"


def patch_registry(path: Path, execute: bool) -> str:
    src = path.read_text(encoding="utf-8")
    if "edu_agent_domain_get_environment" in src:
        return "ok: edu_agent already registered"
    anchor_import = "from tau2.domains.mock.environment import get_environment as mock_domain_get_environment"
    if anchor_import not in src:
        return "SKIP: could not locate the import anchor"
    imports = (
        f"# {MARK}: EduAgent domain\n"
        "from tau2.domains.edu_agent.environment import (\n"
        "    get_environment as edu_agent_domain_get_environment,\n"
        ")\n"
        "from tau2.domains.edu_agent.environment import get_tasks as edu_agent_domain_get_tasks\n"
    )
    src = src.replace(anchor_import, imports + anchor_import, 1)
    m = re.search(r"( *)registry\.register_domain\(mock_domain_get_environment, \"mock\"\)", src)
    if not m:
        return "SKIP: could not locate the registration anchor"
    ind = m.group(1)
    reg = (
        f'{ind}# {MARK}\n'
        f'{ind}registry.register_domain(edu_agent_domain_get_environment, "edu_agent")\n'
        f'{ind}registry.register_tasks(edu_agent_domain_get_tasks, "edu_agent")\n'
    )
    src = src.replace(m.group(0), reg + m.group(0), 1)
    if execute:
        path.write_text(src, encoding="utf-8")
    return "registered the edu_agent domain and task set"


def patch_compat_hook(path: Path, execute: bool) -> str:
    """Import the evaluate_simulation shim from tau2/__init__.py."""
    src = path.read_text(encoding="utf-8")
    if "teacharena_compat" in src:
        return "ok: compat hook already installed"
    hook = (
        f"\n# {MARK}: adapt the released evaluator to this tau² version's\n"
        f"# evaluate_simulation signature. Safe no-op if already compatible.\n"
        "try:\n"
        "    from tau2.evaluator import teacharena_compat as _ta_compat\n"
        "    _ta_compat.install()\n"
        "    _ta_compat.install_evaluation_type_selection()\n"
        "    _ta_compat.install_tool_schema_normalisation()\n"
        "except Exception as _e:  # pragma: no cover\n"
        "    import logging\n"
        "    logging.getLogger(__name__).warning(\n"
        "        'TeachArena compat hook not installed: %s', _e)\n"
    )
    if execute:
        path.write_text(src + hook, encoding="utf-8")
    return "added the compat hook to tau2/__init__.py"


def copy_tree(src: Path, dst: Path, execute: bool) -> str:
    if not src.exists():
        return f"SKIP: {src} not found"
    n = 0
    for f in sorted(src.rglob("*.py")):
        rel = f.relative_to(src)
        out = dst / rel
        if execute:
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, out)
        n += 1
    return f"{'copied' if execute else 'would copy'} {n} files -> {dst}"


def copy_optional_http(src: Path, execute: bool) -> str:
    f = RELEASE / "optional_http_mode" / "canvas_http_tools.py"
    if not f.exists():
        return "SKIP: optional_http_mode/canvas_http_tools.py not found"
    dst = src / "domains" / "edu_agent" / "tools" / "canvas_http_tools.py"
    if execute:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, dst)
    return f"{'placed' if execute else 'would place'} canvas_http_tools.py (imported by tools/__init__)"


def place_data(tau2: Path, execute: bool) -> str:
    out = subprocess.run(
        [sys.executable, "-c",
         "from pathlib import Path; from tau2.utils.utils import DATA_DIR; "
         "print('<<DATA_DIR>>'+str(Path(DATA_DIR).resolve()))"],
        cwd=str(tau2), capture_output=True, text=True,
        env=child_env(tau2),
    )
    hits = [l.split("<<DATA_DIR>>", 1)[1].strip()
            for l in out.stdout.splitlines() if "<<DATA_DIR>>" in l]
    if not hits:
        return f"SKIP: could not resolve DATA_DIR ({(out.stderr or '').strip()[-160:]})"
    data_dir = Path(hits[-1]) / "tau2" / "domains" / "edu_agent"
    # The LLM-judge rubrics live under skills/, not the domain dir; without them the
    # content-quality judge is given no rubric, returns free-form dimension names, and
    # every CQ score parses to 0.
    skills_src = RELEASE / "skills"
    if skills_src.is_dir() and execute:
        skills_dst = data_dir.parents[1] / "skills"
        skills_dst.mkdir(parents=True, exist_ok=True)
        for f in sorted(skills_src.glob("*.md")):
            shutil.copy2(f, skills_dst / f.name)

    mapping = {
        RELEASE / "environment_db.json": "edu_agent_db_v1.json",
        RELEASE / "tasks" / "stage2_teaching_workflows.json": "tasks_v1.json",
        RELEASE / "policy.md": "policy.md",
        RELEASE / "policy_situated_tutoring.md": "policy_situated_tutoring.md",
    }
    missing = [str(s) for s in mapping if not s.exists()]
    if missing:
        return f"SKIP: release files not found: {missing}"
    if execute:
        data_dir.mkdir(parents=True, exist_ok=True)
        for s, name in mapping.items():
            shutil.copy2(s, data_dir / name)
    n_skills = len(list((RELEASE / "skills").glob("*.md"))) if (RELEASE / "skills").is_dir() else 0
    return (f"{'placed' if execute else 'would place'} 4 data files + {n_skills} judge "
            f"rubrics -> {data_dir}")


def verify(tau2: Path) -> int:
    script = """
import sys
import importlib.util
from pathlib import Path
from tau2.data_model.tasks import (
    EvaluationCriteria,
    RewardType,
    StructuredUserInstructions,
    Task,
)
from tau2.data_model.simulation import TerminationReason
need = %r
have = {m.name for m in RewardType}
missing = [n for n in need if n not in have]
print("RewardType:", len(have), "members; missing:", missing or "none")
termination_ok = (
    getattr(TerminationReason, "PROVIDER_EMPTY_RESPONSE", None) is not None
    and TerminationReason.PROVIDER_EMPTY_RESPONSE.value == "provider_empty_response"
)
print("provider-empty termination state:", termination_ok)
runtime_modules = %r
missing_runtime = sorted(name for name in runtime_modules
                         if importlib.util.find_spec(name) is None)
print("Stage 3 runtime dependencies:", "complete" if not missing_runtime else
      "missing " + ", ".join(missing_runtime))
required_model_fields = {
    StructuredUserInstructions: {"student_model", "post_quiz"},
    EvaluationCriteria: {
        "process_constraints", "expected_goal_state", "response_checks",
        "artifact_type", "task_specific_assertion_weight", "gold_trajectory",
    },
    Task: {"task_type"},
}
missing_model_fields = {
    model.__name__: sorted(names - set(model.model_fields))
    for model, names in required_model_fields.items()
    if names - set(model.model_fields)
}
print("TeachArena model fields:", "complete" if not missing_model_fields else
      missing_model_fields)
from tau2.registry import registry
doms = registry.get_domains()
print("edu_agent registered:", "edu_agent" in doms)
tasks = registry.get_tasks_loader("edu_agent")()
task_count = len(tasks)
print("tasks loaded:", task_count, "(expected 137)")
criteria_metadata_ok = all(
    any(getattr(task.evaluation_criteria, name, None) for task in tasks)
    for name in ("process_constraints", "expected_goal_state", "response_checks",
                 "artifact_type", "gold_trajectory")
)
print("evaluation metadata retained:", criteria_metadata_ok)
env = registry.get_env_constructor("edu_agent")()
tool_count = len(env.get_tools())
print("tools:", tool_count, "(expected 53)")
import inspect
from tau2.evaluator.evaluator import EvaluationType, evaluate_simulation as ev
p = inspect.signature(ev).parameters
signature_ok = (
    getattr(ev, "_teacharena_compat_wrapped", False)
    or ("mode" in p and "env_kwargs" in p)
)
required_eval_types = {
    "SITUATED_TUTORING",
    "ALL_WITH_CONTENT_QUALITY",
    "ALL_WITH_NL_ASSERTIONS",
}
missing_eval_types = sorted(name for name in required_eval_types
                            if not hasattr(EvaluationType, name))
evaltype_ok = (
    bool(getattr(ev, "_teacharena_evaltype", False))
    and not missing_eval_types
)
print("evaluate_simulation signature compatibility:", signature_ok)
print("per-task EvaluationType selection:", evaltype_ok,
      "; missing enum members:", missing_eval_types or "none")
from tau2.environment.tool import Tool
schema_getter = getattr(getattr(Tool, "openai_schema", None), "fget", None)
schema_ok = bool(getattr(schema_getter, "_teacharena_normalised", False))
print("tool schema normalisation:", schema_ok)
from tau2.utils.utils import DATA_DIR
domain_data_dir = Path(DATA_DIR) / "tau2" / "domains" / "edu_agent"
data_files = {
    "edu_agent_db_v1.json",
    "tasks_v1.json",
    "policy.md",
    "policy_situated_tutoring.md",
}
missing_data = sorted(name for name in data_files
                      if not (domain_data_dir / name).is_file())
print("domain data files:", "complete" if not missing_data else
      "missing " + ", ".join(missing_data))
rubric_dir = Path(DATA_DIR) / "tau2" / "skills"
rubrics = {
    "content_quality_evaluation_prompt_v2.md",
    "tutor_turn_dense_reward_final_v2.md",
    "tutor_evaluation_nl_assertions_final_v2.md",
}
missing_rubrics = sorted(name for name in rubrics if not (rubric_dir / name).is_file())
print("judge rubrics:", "complete" if not missing_rubrics else
      "missing " + ", ".join(missing_rubrics))
ok = (
    not missing
    and termination_ok
    and not missing_runtime
    and not missing_model_fields
    and "edu_agent" in doms
    and task_count == 137
    and criteria_metadata_ok
    and tool_count == 53
    and signature_ok
    and evaltype_ok
    and schema_ok
    and not missing_data
    and not missing_rubrics
)
sys.exit(0 if ok else 1)
""" % (REWARD_TYPES, tuple(RUNTIME_DEPENDENCIES))
    r = subprocess.run(
        [sys.executable, "-c", script], cwd=str(tau2),
        env=child_env(tau2, EDU_CANVAS_MODE="mock"),
        capture_output=True, text=True,
    )
    for line in (r.stdout or "").splitlines():
        if line.strip():
            say("  " + line)
    if r.returncode != 0 and r.stderr:
        say("  " + r.stderr.strip().splitlines()[-1][:200])
    return r.returncode


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tau2", type=Path, required=True,
                    help="path to a tau2-bench checkout (the dir containing src/tau2)")
    ap.add_argument("--execute", action="store_true", help="apply changes")
    ap.add_argument("--verify", action="store_true", help="only check an existing install")
    a = ap.parse_args()

    tau2 = a.tau2.expanduser().resolve()
    src = tau2 / "src" / "tau2"
    if not src.is_dir():
        say(f"not a tau2-bench checkout: {src} does not exist")
        return 2

    missing_dependencies = missing_runtime_dependencies()
    if missing_dependencies:
        say("missing dependencies required by the released Stage 3 tasks:")
        say("  " + " ".join(missing_dependencies))
        return 2

    import_error = tau2_import_error(tau2)
    if import_error:
        say("cannot import tau2 from this checkout; install its dependencies first")
        say(f"  {import_error[:300]}")
        return 2

    if a.verify:
        return verify(tau2)

    say(f"tau2-bench: {tau2}")
    say(f"release:    {RELEASE}")
    say("" if a.execute else "(dry run — pass --execute to apply)\n")

    steps = [
        ("domains", lambda: copy_tree(RELEASE / "runtime" / "tau2" / "domains",
                                      src / "domains", a.execute)),
        ("evaluator", lambda: copy_tree(RELEASE / "evaluator", src / "evaluator", a.execute)),
        # tools/__init__.py imports CanvasHTTPTools unconditionally, but the file ships
        # under optional_http_mode/ — without it the domain cannot even be imported,
        # in mock mode included.
        ("http tools", lambda: copy_optional_http(src, a.execute)),
        ("compat shim", lambda: (
            shutil.copy2(HERE / "compat.py", src / "evaluator" / "teacharena_compat.py")
            if a.execute else None,
            "installed evaluator/teacharena_compat.py")[1]),
        ("RewardType", lambda: patch_enum(
            src / "data_model" / "tasks.py", "RewardType",
            sorted(set(REWARD_TYPES) | set(scan_enum_refs("RewardType"))), a.execute)),
        # The released runtime also raises termination states this tau² version may
        # not define; scan for them rather than hard-coding a list that can drift.
        ("TerminationReason", lambda: patch_enum(
            src / "data_model" / "simulation.py", "TerminationReason",
            scan_enum_refs("TerminationReason"), a.execute)),
        ("instruction fields", lambda: patch_model_fields(
            src / "data_model" / "tasks.py", "StructuredUserInstructions",
            ("student_model", "post_quiz"), STRUCTURED_INSTRUCTION_FIELDS,
            a.execute)),
        ("criteria fields", lambda: patch_model_fields(
            src / "data_model" / "tasks.py", "EvaluationCriteria",
            ("process_constraints", "expected_goal_state", "response_checks",
             "artifact_type", "task_specific_assertion_weight", "gold_trajectory"),
            EVALUATION_CRITERIA_FIELDS, a.execute)),
        ("Task fields", lambda: patch_model_fields(
            src / "data_model" / "tasks.py", "Task", ("task_type",),
            TASK_FIELDS, a.execute)),
        ("registry", lambda: patch_registry(src / "registry.py", a.execute)),
        ("compat hook", lambda: patch_compat_hook(src / "__init__.py", a.execute)),
        ("data files", lambda: place_data(tau2, a.execute)),
    ]
    failed = False
    for name, fn in steps:
        try:
            msg = fn()
        except Exception as exc:  # keep going, report at the end
            msg = f"FAILED: {type(exc).__name__}: {exc}"
        if str(msg).startswith(("SKIP", "FAILED")):
            failed = True
        say(f"  [{name:12}] {msg}")

    if not a.execute:
        say("\ndry run complete; nothing was written")
        return 1 if failed else 0
    say("\nverifying:")
    rc = verify(tau2)
    if rc == 0 and not failed:
        say("\ninstall OK. Next:")
        say("  export EDU_CANVAS_MODE=mock")
        say("  export EDU_SEARCH_MODE=live  # required for 9 search-dependent tasks")
        if os.environ.get("TAU2_DATA_DIR"):
            say("  export TAU2_DATA_DIR=" + shlex.quote(os.environ["TAU2_DATA_DIR"]))
        say("  export OPENAI_API_KEY=...   OPENAI_BASE_URL=...   # your endpoint")
        say("  python -m tau2.cli run --domain edu_agent --agent llm_agent \\")
        say("    --agent-llm openai/<model> --user-llm openai/<model> \\")
        say("    --agent-llm-args '{\"temperature\":0.0}' --user-llm-args '{\"temperature\":0.0}' \\")
        say("    --max-concurrency 1 --max-steps 60 --save-to my_run")
    return rc if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
