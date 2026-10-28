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
                language: f"configs/tasks/{family.lower()}.{language}.json"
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
            "en": "configs/run.organized.en.json",
            "ar": "configs/run.organized.ar.json",
        },
        underlying_cases=len(seen["en"]),
        language_versions=sum(len(x) for x in seen.values()),
        engineering_fixtures_in_population=0,
        exclusions="Source-bank imports, legacy packs and tutoring-contract fixtures are separate populations.",
        other_populations={
            "legacy_regression": {
                "config": "configs/run.offline.json",
                "included_in_active_count": False,
            },
            "pinned_team_workflows": {
                "config": "configs/run.team.json",
                "included_in_active_count": False,
            },
            "learner_engineering_fixture": {
                "configs": [
                    "configs/tasks/learner.en.controls.json",
                    "configs/tasks/learner.ar.controls.json",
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
    args = parser.parse_args()
    result = inventory(render=args.render)
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        with args.output.open("x", encoding="utf-8") as out:
            out.write(text)
    else:
        print(text, end="")
