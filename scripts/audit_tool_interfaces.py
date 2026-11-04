#!/usr/bin/env python3
"""Audit active Arabic, preserved English reference and native public tools."""
import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from inspect_ai.model._openai import openai_chat_tools
from runtime.experiments import registry_for,select_tasks
from runtime.native_tools import functions
from runtime.tool_contracts import VERSION
from runtime.paths import current_benchmark, read_config

def audit(root=ROOT):
    entry = current_benchmark(root)
    refs = list(entry['configs'].values()) + list(entry.get('source_baseline', {}).get('configs', {}).values())
    configs = [read_config(ref, root) for ref in refs]
    packs = list(dict.fromkeys([p for config in configs for p in config['packs']] + ['team-current', 'government-development']))
    plugins = list(dict.fromkeys([p for config in configs for p in config['plugins']] + ['integrations.native_engine.bridge:register']))
    registry = registry_for({"packs": packs, "plugins": plugins}, root)
    rows = []
    populations = {}
    selected={}
    for config in configs+[{'packs':['team-current','government-development']}]:
        for pack,task in select_tasks(config,registry):selected.setdefault(pack.id,{})[task['task_id']]=task
    for pack_id, membership in selected.items():
        pack = registry.get(pack_id)
        tasks = list(membership.values())
        populations[pack_id] = len(tasks)
        for task in tasks:
            session = pack.open_session(task)
            try:
                view = session.public_view()
            finally:
                session.close()
            tools, aliases, _ = functions(view, task["language"]["output"])
            # Check the actual Inspect -> OpenAI serialization, not only a
            # hand-built substitute for the provider payload.
            wire = {entry["function"]["name"]: entry["function"] for entry in openai_chat_tools(tools)}
            for original in view["tools"]:
                name = next(alias for alias, canonical in aliases.items() if canonical == original["name"])
                expected = deepcopy(original["parameters"])
                # The nested arguments schema is preserved byte-for-byte as a
                # JSON value. Optional-only schemas legitimately omit required.
                # Adding defaults here falsely reported a provider mutation.
                if wire[name]["parameters"] != {"type": "object", "properties": {"arguments": expected}, "required": ["arguments"], "additionalProperties": False}:
                    raise ValueError("Provider changed a source argument schema: " + task["task_id"] + "/" + original["name"])
                for field in ("returns", "errors", "effect", "app"):
                    if field in original and field not in wire[name]["description"]:
                        raise ValueError("Public native tool metadata was dropped")
                rows.append({"pack": pack_id, "task_id": task["task_id"], "canonical_name": original["name"],
                             "wire_name": name, "schema_sha256": hashlib.sha256(json.dumps(expected, sort_keys=True).encode()).hexdigest(),
                             "effect": original.get("effect"), "return_schema_disclosed": "returns" in original,
                             "error_contract_disclosed": "errors" in original})
    return {"schema_version": "sarj-tool-interface-audit-v1", "interface": VERSION,
            "task_versions": sum(populations.values()), "populations": populations,
            "offered_tool_versions": len(rows), "schema_differences": 0, "wire_encoding": "sarj-arguments-wrapper-v1",
            "model_calls": 0, "mutations": 0, "tools": rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    if args.output:
        with args.output.open("x") as stream:
            json.dump(result, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
    print(json.dumps({key: value for key, value in result.items() if key != "tools"}))
