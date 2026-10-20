#!/usr/bin/env python3
"""Construction checks only: does not execute tools, score agents, or implement JSON Schema."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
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
    return not any(p.startswith(".") or p == "__pycache__" for p in rel.parts) and (
        rel.parts[0] != "runs" or rel.as_posix() == "runs/README.md")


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


def check_task(raw, where, domain, taxonomy, ids, splits):
    task = fields(raw, "schema_version task_id scenario_id split domain track task_types abilities "
                       "language provenance agent_input protocol environment evaluation", where)
    require(task.get("schema_version") == "0.4-draft", where, "schema_version must be 0.4-draft")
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
    actions = strings(protocol.get("allowed_actions"), where + ".allowed_actions", ("tool_call", "ask_user", "final"))
    require("final" in actions, where, "allowed_actions must include final")
    require(protocol.get("scheduling") in ("sequential", "parallel"), where, "invalid scheduling")
    limits = fields(protocol.get("limits"), "max_agent_steps max_tool_calls max_user_turns max_wall_seconds", where + ".limits")
    for key in ("max_agent_steps", "max_tool_calls", "max_user_turns", "max_wall_seconds"):
        minimum = 0 if key in ("max_tool_calls", "max_user_turns") else 1
        require(type(limits.get(key)) is int and limits[key] >= minimum, where, f"invalid {key}")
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
    if "ask_user" in actions or "multi_turn_interaction" in task_types or "user_simulator" in task:
        require(limits.get("max_user_turns", 0) != 0, where, "user interaction needs a nonzero user-turn budget")
        sim = fields(task.get("user_simulator"), "mode private_facts response_rules fallback", where + ".user_simulator")
        require(sim.get("mode") == "scripted", where, "unsupported simulator mode")
        object_at(sim.get("private_facts"), where + ".private_facts")
        require(text(sim.get("fallback")), where, "simulator fallback must be nonempty")
        rule_ids = []
        for rule in array_at(sim.get("response_rules"), where + ".response_rules"):
            rule = fields(rule, "id when reply max_firings", where + ".response_rules")
            require(all(text(rule.get(k)) for k in ("id", "when", "reply")), where, "invalid simulator rule")
            require(positive(rule.get("max_firings")), where, "invalid simulator max_firings")
            rule_ids.append(str(rule.get("id")))
        require(len(rule_ids) == len(set(rule_ids)), where, "duplicate simulator rule IDs")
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


def main():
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
            for target in re.findall(r'!?\[[^\]]*\]\(([^)\n]+)\)', path.read_text(encoding="utf-8")):
                target = target.strip().split(' "')[0].strip("<>")
                parsed = urlsplit(target)
                if not parsed.scheme and not parsed.netloc and parsed.path:
                    require((path.parent / unquote(parsed.path)).exists(), path.relative_to(ROOT), f"broken local link: {target}")
    taxonomy = object_at(DATA.get(ROOT / "templates/taxonomy.json"), "templates/taxonomy.json")
    if not all(isinstance(taxonomy.get(k), dict) for k in ("domains", "tracks", "task_types", "abilities")):
        require(False, "templates/taxonomy.json", "missing taxonomy mappings")
    else:
        ids, splits = set(), {}
        expected = {"education", "healthcare", "islamic", "commercial", "government"}
        require(set(taxonomy["domains"]) == expected, "taxonomy", "must contain all five domain IDs")
        for domain in sorted(expected):
            path = ROOT / "domains" / domain / "tasks.json"
            tasks = array_at(DATA.get(path), path.relative_to(ROOT))
            require(bool(tasks), path.relative_to(ROOT), "must contain at least one example")
            for index, task in enumerate(tasks):
                check_task(task, f"{path.relative_to(ROOT)}[{index}]", domain, taxonomy, ids, splits)
    for error in ERRORS:
        print("ERROR:", error)
    print(f"{'FAIL' if ERRORS else 'PASS'}: construction checks; {len(ERRORS)} error(s). Not a runtime or evaluation test.")
    return bool(ERRORS)


if __name__ == "__main__":
    sys.exit(main())
