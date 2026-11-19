#!/usr/bin/env python3
"""Inspect independent family packs; optionally render their exact public pairs."""
import argparse
from html import escape
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from integrations.curated.family_packs import FAMILIES, register
from runtime.packs import PackRegistry
from scripts.render_curated_review import CSS, pair_table, public_pairs
from runtime.paths import current_benchmark, benchmark_config, read_config


def current_inventory(root=ROOT):
    """Read the current registry; retain inventory() for baseline reproductions."""
    from collections import Counter
    from copy import deepcopy
    from runtime.experiments import registry_for,resolve_config,select_tasks
    root=Path(root);entry=current_benchmark(root);versions={}
    for language in entry['configs']:
        config=read_config(benchmark_config(language,root=root),root)
        config['agent']={'type':'reference'}
        config['user_simulator']={'mode':'scripted'}
        rows=select_tasks(config,registry_for(resolve_config(config,root),root))
        versions[language]={t['benchmark_metadata']['underlying_case_id']:t for _,t in rows}
        if len(versions[language])!=entry['underlying_cases'] or Counter(t['domain_context']['pilot_family'] for _,t in rows)!=Counter(entry['families']):
            raise ValueError('Current registry differs from actual task membership')
    first=next(iter(versions.values()))
    if any(tasks.keys()!=first.keys() for tasks in versions.values()):raise ValueError('Current language pairing differs')
    result=deepcopy(json.loads((root/entry['catalog']).read_text()))
    for family,value in result['families'].items():
        value['configs']={lang:str(Path(entry['family_configs'])/(family.lower()+'.'+lang+'.json')) for lang in versions}
    result.update(population_id=entry['benchmark_id'],registry='benchmark.current.json',
        aggregate_configs=entry['configs'],selection_manifest=entry['data_manifest'],
        underlying_cases=len(first),language_versions=sum(map(len,versions.values())),
        human_validation='pending')
    if entry.get('translation_revision'):
        result.update(translation_revision=entry['translation_revision'],inspection=entry['inspection'],translation_review=entry['translation_review'])
    return result


def inventory(root=ROOT, *, render=False):
    registry = PackRegistry()
    register(registry, root)
    result = {
        "status": "runnable_development_draft",
        "human_validation": "pending",
        "families": {},
    }
    seen = {"en": set(), "ar": set()}
    for family in FAMILIES:
        packs = {
            language: registry.get(f"sarj-{family.lower()}-{language}")
            for language in seen
        }
        tasks = {
            language: {
                t["benchmark_metadata"]["underlying_case_id"]: t for t in pack.tasks()
            }
            for language, pack in packs.items()
        }
        if set(tasks["en"]) != set(tasks["ar"]):
            raise ValueError("Family language pairing changed")
        for language in seen:
            if seen[language] & tasks[language].keys():
                raise ValueError("A case is counted in multiple family packs")
            seen[language].update(tasks[language])
        rows = []
        html = [
            '<!doctype html><html><head><meta charset="utf-8"><title>'
            + family
            + " sample pairs</title><style>"
            + CSS
            + "</style></head><body><h1>"
            + family
            + " — complete public sample pairs</h1><p>30 underlying development cases; English and Arabic drafts. Independent review pending. These pages are inspection copies; execution reads the original pack data.</p>"
        ]
        for case_id, en in tasks["en"].items():
            ar = tasks["ar"][case_id]
            if (
                en["protocol"] != ar["protocol"]
                or en["evaluation"]["correct_outcome"]
                != ar["evaluation"]["correct_outcome"]
            ):
                raise ValueError("Paired protocol or correct-outcome mismatch")
            rows.append(
                {
                    "underlying_case_id": case_id,
                    "case_ref": "curated/cases/" + case_id + ".json",
                    "task_ids": {"en": en["task_id"], "ar": ar["task_id"]},
                }
            )
            html.append(
                '<section class="case" id="'
                + escape(case_id)
                + '"><h2>'
                + escape(case_id)
                + "</h2>"
                + pair_table(public_pairs(en["agent_input"], ar["agent_input"]))
                + "</section>"
            )
        result["families"][family] = {
            "underlying_cases": len(rows),
            "versions": {"en": len(rows), "ar": len(rows)},
            "mode": packs["en"].mode(next(iter(tasks["en"].values()))),
            "capability_scope": (
                "single-response reasoning"
                if family in {"ES2", "ET6"}
                else "narrow EHR tool workflow"
            ),
            "independent_translation_approvals": 0,
            "cases": rows,
            "configs": {
                language: f"configs/archive/baseline150/tasks/{family.lower()}.{language}.json"
                for language in seen
            },
            "samples": f"packs/curated/families/{family.lower()}/SAMPLES.html",
        }
        if render:
            path = root / result["families"][family]["samples"]
            path.write_text("".join(html) + "</body></html>\n", encoding="utf-8")
    result.update(
        population_id="sarj-focused-paired-development",
        selection_manifest="curated/manifest.json",
        aggregate_configs={
            "en": "configs/archive/baseline150/run.organized.en.json",
            "ar": "configs/archive/baseline150/run.organized.ar.json",
        },
        underlying_cases=len(seen["en"]),
        language_versions=sum(len(x) for x in seen.values()),
        engineering_fixtures_in_population=0,
        exclusions="Source-bank imports, legacy packs and tutoring-contract fixtures are separate populations.",
        other_populations={
            "legacy_regression": {
                "config": "configs/archive/framework/run.offline.json",
                "included_in_active_count": False,
            },
            "pinned_team_workflows": {
                "config": "configs/archive/team-reviewed/run.team.json",
                "included_in_active_count": False,
            },
            "learner_engineering_fixture": {
                "configs": [
                    "configs/fixtures/learner.en.controls.json",
                    "configs/fixtures/learner.ar.controls.json",
                ],
                "underlying_fixtures": 1,
                "included_in_active_count": False,
            },
            "unselected_imports": {
                "paths": ["source_bank/", "coverage/"],
                "included_in_active_count": False,
            },
        },
    )
    if render:
        index = root / "packs/curated/families/INDEX.md"
        index.write_text(
            "# Separate task families\n\n150 underlying cases, 300 language versions. No human translation approvals.\n\n"
            + "\n".join(
                f"- [{family}: 30 English–Arabic pairs]({family.lower()}/SAMPLES.html) — {result['families'][family]['capability_scope']}."
                for family in FAMILIES
            )
            + "\n\nEach family has separate EN/AR manifests, membership lists and run configurations. Source payloads and graders are shared by reference, without duplication.\n",
            encoding="utf-8",
        )
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--render",
        action="store_true",
        help="Write per-family public sample inspection pages",
    )
    parser.add_argument("--output", type=Path)
    parser.add_argument("--baseline150", action="store_true", help="Explicit preserved 30-per-family baseline")
    args = parser.parse_args()
    if args.baseline150:result=inventory(render=args.render)
    else:
        result=current_inventory()
        if args.render:
            from contextlib import redirect_stdout
            if current_benchmark().get('data_manifest') == 'benchmark/domain200/manifest.json':
                from scripts.prepare_domain_benchmark import load, render
                selection = load('benchmark/domain200/manifest.json')
                selected_ids = {row['task_id'] for row in selection['cases']}
                render([t for t in load(selection['source_task_array']) if t['task_id'] in selected_ids], selection)
            elif current_benchmark().get('translation_revision'):
                from scripts.build_arabic_review import build
                with redirect_stdout(sys.stderr):
                    build()
                    if set(current_benchmark()['configs']) == {'ar'}:
                        from scripts.inspect_arabic_benchmark import render
                        render()
                    else:
                        import runpy
                        runpy.run_module("scripts.inspect_final_translations", run_name="__main__")
            else:
                from scripts.inspect_expanded100 import main as render_current
                with redirect_stdout(sys.stderr):render_current()
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        with args.output.open("x", encoding="utf-8") as out:
            out.write(text)
    else:
        print(text, end="")
