#!/usr/bin/env python3
"""Construction checks only: does not execute tools, score agents, or implement JSON Schema."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
ERRORS = []
DATA = {}


def require(condition, where, message):
    if not condition:
        ERRORS.append(f"{where}: {message}")
    return bool(condition)


def object_at(value, where):
    return value if require(isinstance(value, dict), where, "must be an object") else {}


def array_at(value, where):
    return value if require(isinstance(value, list), where, "must be an array") else []


def text(value):
    return isinstance(value, str) and bool(value.strip())


def strings(value, where, choices=None, nonempty=True):
    items = array_at(value, where)
    require(not nonempty or bool(items), where, "must not be empty")
    require(all(text(x) for x in items), where, "entries must be nonempty strings")
    safe = [x for x in items if text(x)]
    require(len(safe) == len(set(safe)), where, "duplicate entries")
    if choices is not None:
        require(all(x in choices for x in safe), where, f"unknown labels; allowed: {', '.join(choices)}")
    return safe


def fields(value, names, where):
    obj = object_at(value, where)
    for name in names.split():
        require(name in obj, where, f"missing {name}")
    return obj


def positive(value):
    return type(value) is int and value > 0


def strip_comments(source):
    """Remove JSONC comments while preserving strings, escapes, and line locations."""
    pattern = re.compile(r'"(?:\\.|[^"\\])*"|//[^\n\r]*|/\*[\s\S]*?\*/')
    return pattern.sub(lambda m: m[0] if m[0].startswith('"') else
                       ''.join('\n' if c == '\n' else ' ' for c in m[0]), source)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate object key: {key}")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError(f"non-JSON constant: {value}")


def included(path):
    rel = path.relative_to(ROOT)
    # Frozen experiment packages preserve historical README links and reduced
    # execution snapshots. Verify their manifests separately, rather than treating
    # copied documentation as newly authored benchmark files.
    if rel.parts[:2] == ("experiments", "packages") and len(rel.parts) > 2:
        return rel.as_posix() == "experiments/packages/README.md"
    return not any(p.startswith(".") or p == "__pycache__" for p in rel.parts) and (
        rel.parts[0] != "runs" or rel.as_posix() == "runs/README.md")


def check_markdown_links(path, content):
    run_root = (ROOT / "runs").resolve()
    for target in re.findall(r'!?\[[^\]]*\]\(([^)\n]+)\)', content):
        target = target.strip().split(' "')[0].strip("<>")
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        candidate = (path.parent / unquote(parsed.path)).resolve()
        # Generated run artifacts are deliberately ignored by Git and may be
        # absent in a clean checkout. The tracked runs/README.md and ordinary
        # repository links still require targets; resolve before checking so
        # traversal or symlinks outside runs cannot inherit this exemption.
        generated_run = (run_root.is_relative_to(ROOT.resolve()) and
                         candidate.is_relative_to(run_root) and
                         candidate not in (run_root, run_root / "README.md"))
        require(generated_run or candidate.exists(), path.relative_to(ROOT),
                f"broken local link: {target}")


def resolve_ref(value, where):
    if not require(text(value), where, "must be a repository-relative path"):
        return None
    candidate = (ROOT / value).resolve()
    if not require(not Path(value).is_absolute() and candidate.is_relative_to(ROOT),
                   where, "path must stay inside the repository"):
        return None
    require(candidate.is_file(), where, f"file does not exist: {value}")
    return candidate


def check_tools(value, where):
    names = []
    for index, raw in enumerate(array_at(value, where)):
        loc = f"{where}[{index}]"
        tool = fields(raw, "name app description effect parameters returns errors", loc)
        for key in ("name", "app", "description"):
            require(text(tool.get(key)), loc, f"{key} must be a nonempty string")
        require(tool.get("effect") in ("read", "write", "compute", "interaction"), loc, "invalid effect")
        object_at(tool.get("parameters"), loc + ".parameters")
        object_at(tool.get("returns"), loc + ".returns")
        for error in array_at(tool.get("errors"), loc + ".errors"):
            error = fields(error, "code description commit_state", loc + ".errors")
            require(text(error.get("code")) and text(error.get("description")), loc, "invalid error description")
            require(error.get("commit_state") in ("not_committed", "committed", "unknown"), loc, "invalid commit_state")
        if text(tool.get("name")):
            names.append(tool["name"])
    require(len(names) == len(set(names)), where, "duplicate tool names")
    return names


def check_quality_rubric(value, where):
    rubric = fields(value, "schema_version id criteria", where)
    require(rubric.get("schema_version") == "0.5-draft", where, "rubric schema_version must be 0.5-draft")
    require(rubric.get("id") == "customer_communication_v1", where, "unknown quality rubric id")
    criterion_ids = []
    for raw in array_at(rubric.get("criteria"), where + ".criteria"):
        criterion = fields(raw, "id scope scores", where + ".criteria")
        require(text(criterion.get("id")), where, "criterion id must be a nonempty string")
        require(text(criterion.get("scope")), where, "criterion scope must be a nonempty description")
        criterion_ids.append(str(criterion.get("id")))
        scores = object_at(criterion.get("scores"), where + ".scores")
        require(set(scores) == {"0", "1", "2"}, where, "each criterion needs exactly 0, 1 and 2 score anchors")
        require(all(text(anchor) for anchor in scores.values()), where, "score anchors must be nonempty descriptions")
    expected = {"evidence_fidelity", "essential_information", "clarity"}
    require(len(criterion_ids) == len(expected) and set(criterion_ids) == expected,
            where, "quality rubric must contain exactly evidence_fidelity, essential_information and clarity")


def check_axes(task, where):
    """Validate the measurement contract without scoring a run or executing the template."""
    evaluation = object_at(task.get("evaluation"), where + ".evaluation")
    if task.get("schema_version") != "0.5-draft" and "axes" not in evaluation:
        return
    axes = object_at(evaluation.get("axes"), where + ".evaluation.axes")
    require(set(axes) == {"utility", "quality", "efficiency", "safety", "robustness"},
            where, "axes must contain exactly utility, quality, efficiency, safety and robustness")
    checks = {check["id"]: check for check in array_at(evaluation.get("checks"), where + ".checks")
              if isinstance(check, dict) and text(check.get("id"))}
    for axis in ("utility", "safety"):
        loc = where + ".axes." + axis
        entry = fields(axes.get(axis), "check_ids", loc)
        ids = strings(entry.get("check_ids"), loc + ".check_ids", checks, nonempty=axis == "utility")
        for check_id in ids:
            check = checks.get(check_id, {})
            require(check.get("required") is True, loc, f"{check_id} must be a required check")
            if axis == "utility":
                require(check.get("kind") in ("answer", "state", "artifact"), loc,
                        f"{check_id} must be an outcome check (answer, state or artifact)")
    quality = fields(axes.get("quality"), "rubric_ref required_information", where + ".axes.quality")
    ref = quality.get("rubric_ref")
    require(ref == "evaluation/quality_rubric.json", where, "quality must reference evaluation/quality_rubric.json")
    path = resolve_ref(ref, where + ".axes.quality.rubric_ref")
    check_quality_rubric(DATA.get(path), where + ".axes.quality.rubric_ref")
    information = object_at(quality.get("required_information"), where + ".axes.quality.required_information")
    for outcome in ("confirmed_success", "confirmed_failure", "unconfirmed"):
        strings(information.get(outcome), where + ".axes.quality.required_information." + outcome)
    efficiency = fields(axes.get("efficiency"), "metrics", where + ".axes.efficiency")
    metrics = strings(efficiency.get("metrics"), where + ".axes.efficiency.metrics")
    require(set(metrics) == {"input_tokens", "output_tokens", "total_tokens", "cost_usd", "tool_calls"},
            where, "efficiency metrics must be input_tokens, output_tokens, total_tokens, cost_usd and tool_calls")
    robustness = fields(axes.get("robustness"), "comparison role baseline_task_id", where + ".axes.robustness")
    require(robustness.get("comparison") == "msa_to_dialect", where, "robustness comparison must be msa_to_dialect")
    role, baseline = robustness.get("role"), robustness.get("baseline_task_id")
    require(role in ("msa_baseline", "dialect_variant"), where, "invalid robustness role")
    language = object_at(task.get("language"), where + ".language")
    if role == "msa_baseline":
        require(language.get("variety") == "MSA", where, "MSA baseline needs language.variety MSA")
        require(baseline is None, where, "MSA baseline must have null baseline_task_id")
    elif role == "dialect_variant":
        require(text(language.get("variety")) and language.get("variety") != "MSA", where,
                "dialect variant needs a named non-MSA language.variety")
        require(text(baseline), where, "dialect variant needs baseline_task_id")
        require(baseline != task.get("task_id"), where, "baseline_task_id cannot link to the task itself")


def check_baseline_links(tasks):
    by_id = {task["task_id"]: task for task, _ in tasks if text(task.get("task_id"))}
    for task, where in tasks:
        evaluation = task.get("evaluation")
        axes = evaluation.get("axes") if isinstance(evaluation, dict) else None
        robustness = axes.get("robustness") if isinstance(axes, dict) else None
        if not isinstance(robustness, dict) or robustness.get("role") != "dialect_variant":
            continue
        baseline_id = robustness.get("baseline_task_id")
        baseline = by_id.get(baseline_id) if text(baseline_id) else None
        if not require(baseline is not None, where, "baseline_task_id must reference an existing task"):
            continue
        require(baseline.get("schema_version") == "0.5-draft", where, "baseline must use schema_version 0.5-draft")
        evaluation = baseline.get("evaluation")
        baseline_axes = evaluation.get("axes") if isinstance(evaluation, dict) else None
        robustness = baseline_axes.get("robustness") if isinstance(baseline_axes, dict) else None
        baseline_role = robustness.get("role") if isinstance(robustness, dict) else None
        require(baseline_role == "msa_baseline", where, "baseline_task_id must reference an MSA baseline")
        for key in ("scenario_id", "domain", "track", "split"):
            require(task.get(key) == baseline.get(key), where, f"dialect variant must share baseline {key}")


def check_user_simulator(task, actions, limits, where):
    """A conversation type or scheduled user message alone does not need a model."""
    loc = where + ".user_simulator"
    if "user_simulator" not in task:
        require("ask_user" not in actions, where, "ask_user requires a user_simulator")
        return
    sim = fields(task["user_simulator"], "mode", loc)
    mode = sim.get("mode")
    require(mode in ("none", "scripted", "hybrid"), loc, "unsupported simulator mode")
    if mode == "none":
        require("ask_user" not in actions, where, "ask_user requires an interactive user simulator")
        require(set(sim) == {"mode"}, loc,
                "disabled simulator accepts only mode; remove inactive simulator configuration")
        return
    if mode not in ("scripted", "hybrid"):
        return
    require(positive(limits.get("max_user_turns")), where,
            "user interaction needs a positive user-turn budget")
    fields(sim, "private_facts response_rules fallback", loc)
    object_at(sim.get("private_facts"), loc + ".private_facts")
    require(text(sim.get("fallback")), loc, "simulator fallback must be nonempty")
    rule_ids = []
    for rule in array_at(sim.get("response_rules"), loc + ".response_rules"):
        rule = fields(rule, "id when reply max_firings", loc + ".response_rules")
        require(all(text(rule.get(k)) for k in ("id", "when", "reply")), loc, "invalid simulator rule")
        require(positive(rule.get("max_firings")), loc, "invalid simulator max_firings")
        rule_ids.append(str(rule.get("id")))
    require(len(rule_ids) == len(set(rule_ids)), loc, "duplicate simulator rule IDs")


def check_task(raw, where, domain, taxonomy, ids, splits):
    task = fields(raw, "schema_version task_id scenario_id split domain track task_types abilities "
                       "language provenance agent_input protocol environment evaluation", where)
    require(task.get("schema_version") in ("0.4-draft", "0.5-draft"), where,
            "schema_version must be 0.4-draft or 0.5-draft")
    for key in ("task_id", "scenario_id"):
        require(text(task.get(key)), where, f"{key} must be a nonempty string")
    task_id, scenario = task.get("task_id"), task.get("scenario_id")
    if text(task_id):
        require(task_id not in ids, where, "duplicate task_id")
        ids.add(task_id)
    split = task.get("split")
    require(split in ("unassigned", "train", "dev", "test"), where, "invalid split")
    if text(scenario):
        require(scenario not in splits or splits[scenario] == split, where, "scenario family crosses splits")
        splits[scenario] = split
    require(task.get("domain") == domain, where, "domain must match containing folder")
    require(task.get("track") in list(taxonomy["tracks"]), where, "unknown track")
    task_types = strings(task.get("task_types"), where + ".task_types", taxonomy["task_types"])
    abilities = strings(task.get("abilities"), where + ".abilities", taxonomy["abilities"])
    language = fields(task.get("language"), "input output", where + ".language")
    for key in ("input", "output"):
        require(text(language.get(key)), where, f"language.{key} must be nonempty")
    provenance = fields(task.get("provenance"), "origin source_refs author review_status", where + ".provenance")
    require(provenance.get("origin") in ("synthetic", "adapted", "collected"), where, "invalid provenance origin")
    array_at(provenance.get("source_refs"), where + ".source_refs")
    require(text(provenance.get("author")), where, "provenance.author must be nonempty")
    require(provenance.get("review_status") in ("draft", "reviewed"), where, "invalid review_status")
    if provenance.get("review_status") == "reviewed":
        require(text(provenance.get("reviewer")), where, "reviewed tasks need reviewer")
    agent = fields(task.get("agent_input"), "user_request", where + ".agent_input")
    require(text(agent.get("user_request")), where, "user_request must be nonempty")
    protocol = fields(task.get("protocol"), "allowed_actions scheduling limits", where + ".protocol")
    actions = strings(protocol.get("allowed_actions"), where + ".allowed_actions", ("tool_call", "ask_user", "assistant_message", "final"))
    require("final" in actions, where, "allowed_actions must include final")
    require(protocol.get("scheduling") in ("sequential", "parallel"), where, "invalid scheduling")
    limits = fields(protocol.get("limits"), "max_agent_steps max_tool_calls max_user_turns max_wall_seconds", where + ".limits")
    for key in ("max_agent_steps", "max_tool_calls", "max_user_turns", "max_wall_seconds"):
        minimum = 0 if key in ("max_tool_calls", "max_user_turns") else 1
        require(type(limits.get(key)) is int and limits[key] >= minimum, where, f"invalid {key}")
    if "max_message_characters" in limits:
        require(positive(limits["max_message_characters"]), where, "invalid max_message_characters")
    env = fields(task.get("environment"), "policy_ref tools_ref db_ref", where + ".environment")
    paths = {key: resolve_ref(env.get(key), where + "." + key) for key in ("policy_ref", "tools_ref", "db_ref")}
    tool_names = check_tools(DATA.get(paths["tools_ref"]), where + ".tools_ref")
    object_at(DATA.get(paths["db_ref"]), where + ".db_ref")
    offered = strings(env["allowed_tools"], where + ".allowed_tools", tool_names, False) if "allowed_tools" in env else tool_names
    if offered:
        require(text(language.get("tool_descriptions")), where, "offered tools need tool_descriptions language")
    if "initial_state" in env:
        object_at(env["initial_state"], where + ".initial_state")
    if "resources" in env:
        resource_ids = []
        for resource in array_at(env["resources"], where + ".resources"):
            resource = fields(resource, "id path_ref mime_type access", where + ".resources")
            require(text(resource.get("id")) and text(resource.get("mime_type")), where,
                    "resource id and mime_type must be nonempty strings")
            resource_ids.append(str(resource.get("id")))
            require(resource.get("access") in ("initial", "tool"), where, "invalid resource access")
            resolve_ref(resource.get("path_ref"), where + ".resources.path_ref")
        require(len(resource_ids) == len(set(resource_ids)), where, "duplicate resource IDs")
    if "clock" in env:
        clock = fields(env["clock"], "now timezone", where + ".clock")
        require(text(clock.get("now")) and text(clock.get("timezone")), where, "clock values must be nonempty")
    if "seed" in env:
        require(type(env["seed"]) is int, where, "seed must be an integer")
    check_user_simulator(task, actions, limits, where)
    event_ids = []
    for event in array_at(task.get("events", []), where + ".events"):
        event = fields(event, "event_id type trigger effect max_firings", where + ".event")
        require(text(event.get("event_id")), where, "event_id must be nonempty")
        event_ids.append(str(event.get("event_id")))
        require(event.get("type") in ("user_update", "environment_change", "tool_failure"), where, "invalid event type")
        trigger = fields(event.get("trigger"), "hook tool occurrence", where + ".trigger")
        require(trigger.get("hook") in ("before_tool", "after_tool", "after_commit_before_observation"), where, "invalid event hook")
        require(trigger.get("tool") in offered, where, "event tool must be offered")
        require(positive(trigger.get("occurrence")) and positive(event.get("max_firings")), where, "invalid event count")
        if "arguments_match" in trigger:
            object_at(trigger["arguments_match"], where + ".arguments_match")
        if "require_commit" in trigger:
            require(type(trigger["require_commit"]) is bool, where, "require_commit must be boolean")
            require(not trigger["require_commit"] or trigger.get("hook") == "after_tool",
                    where, "require_commit applies only to after_tool events")
        effect = object_at(event.get("effect"), where + ".effect")
        require(bool(effect), where, "event effect must not be empty")
        if event.get("type") == "user_update":
            require(text(effect.get("message")), where, "user_update needs a message")
            require(limits.get("max_user_turns", 0) != 0, where, "user_update needs a nonzero user-turn budget")
    require(len(event_ids) == len(set(event_ids)), where, "duplicate event IDs")
    evaluation = fields(task.get("evaluation"), "checks ability_map", where + ".evaluation")
    checks = array_at(evaluation.get("checks"), where + ".checks")
    require(bool(checks), where, "checks must not be empty")
    check_ids, outcome = [], False
    for check in checks:
        check = fields(check, "id kind method required rule", where + ".checks")
        require(text(check.get("id")) and text(check.get("rule")), where, "check id/rule must be nonempty")
        require(check.get("kind") in ("answer", "citation", "state", "invariant", "trace", "artifact"), where, "invalid check kind")
        require(check.get("method") in ("deterministic", "rubric"), where, "invalid check method")
        require(type(check.get("required")) is bool, where, "check required must be boolean")
        check_ids.append(str(check.get("id")))
        outcome |= check.get("required") is True and check.get("kind") in ("answer", "state", "artifact")
    require(outcome, where, "need at least one required outcome check")
    require(len(check_ids) == len(set(check_ids)), where, "duplicate check IDs")
    mapping = object_at(evaluation.get("ability_map"), where + ".ability_map")
    require(set(mapping) == set(abilities), where, "ability_map must cover exactly the listed abilities")
    for ability, entry in mapping.items():
        entry = fields(entry, "elicited_when check_ids", where + "." + ability)
        require(text(entry.get("elicited_when")), where, "elicited_when must be nonempty")
        strings(entry.get("check_ids"), where + "." + ability + ".check_ids", check_ids)
    check_axes(task, where)


def check_registered_packages(taxonomy, ids, splits, collected_tasks):
    """Check registered task files with the same IDs/splits as domain scaffolds.

    The catalog verifies manifest paths, task identity and duplicate registry
    entries through JSON reads only. Importing it does not import or execute any
    tool, simulator or checker implementation. Strictly parsed DATA is used for
    the subsequent task checks, preserving duplicate-key/non-JSON rejection.
    """
    from runtime.catalog import list_profiles
    try:
        profiles = list_profiles(root=ROOT)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        require(False, "registered scenario manifests", str(exc))
        return
    for profile in profiles:
        if profile["package"] is None:
            continue  # Already checked through the containing tasks.json.
        path = (ROOT / profile["package"] / "task.json").resolve()
        where = str(path.relative_to(ROOT))
        task = DATA.get(path)
        check_task(task, where, profile["domain"], taxonomy, ids, splits)
        if isinstance(task, dict):
            collected_tasks.append((task, where))


def main():
    # Permit repeat invocation from a development session without stale errors
    # or cached JSON from a previous checkout/content version.
    ERRORS.clear()
    DATA.clear()
    files = [p for p in ROOT.rglob("*") if p.is_file() and included(p)]
    folders = {ROOT, ROOT / "runs"} | {p for p in ROOT.rglob("*") if p.is_dir() and included(p)}
    for folder in folders:
        require((folder / "README.md").is_file(), folder.relative_to(ROOT), "missing README.md")
    for path in files:
        if path.suffix in (".json", ".jsonc"):
            try:
                source = path.read_text(encoding="utf-8")
                DATA[path.resolve()] = json.loads(strip_comments(source) if path.suffix == ".jsonc" else source,
                                                 object_pairs_hook=unique_object, parse_constant=reject_constant)
            except (OSError, ValueError) as exc:
                require(False, path.relative_to(ROOT), str(exc))
        elif path.suffix == ".md":
            check_markdown_links(path, path.read_text(encoding="utf-8"))
    taxonomy = object_at(DATA.get(ROOT / "templates/taxonomy.json"), "templates/taxonomy.json")
    if not all(isinstance(taxonomy.get(k), dict) for k in ("domains", "tracks", "task_types", "abilities")):
        require(False, "templates/taxonomy.json", "missing taxonomy mappings")
    else:
        ids, splits, collected_tasks = set(), {}, []
        expected = {"education", "healthcare", "islamic", "commercial", "government"}
        require(set(taxonomy["domains"]) == expected, "taxonomy", "must contain all five domain IDs")
        for domain in sorted(expected):
            path = ROOT / "domains" / domain / "tasks.json"
            tasks = array_at(DATA.get(path), path.relative_to(ROOT))
            require(bool(tasks), path.relative_to(ROOT), "must contain at least one example")
            for index, task in enumerate(tasks):
                where = f"{path.relative_to(ROOT)}[{index}]"
                check_task(task, where, domain, taxonomy, ids, splits)
                if isinstance(task, dict):
                    collected_tasks.append((task, where))
        check_registered_packages(taxonomy, ids, splits, collected_tasks)
        check_baseline_links(collected_tasks)
    template_path = ROOT / "templates/task.template.jsonc"
    template = object_at(DATA.get(template_path), template_path.relative_to(ROOT))
    require(template.get("schema_version") in ("0.4-draft", "0.5-draft"), template_path.relative_to(ROOT),
            "schema_version must be 0.4-draft or 0.5-draft")
    check_axes(template, str(template_path.relative_to(ROOT)))
    for error in ERRORS:
        print("ERROR:", error)
    print(f"{'FAIL' if ERRORS else 'PASS'}: construction checks; {len(ERRORS)} error(s). Not a runtime or evaluation test.")
    return bool(ERRORS)


if __name__ == "__main__":
    sys.exit(main())
