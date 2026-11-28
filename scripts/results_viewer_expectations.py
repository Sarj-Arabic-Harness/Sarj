"""Display labels and post-trial requirements from the seven-model release.

The released projections contain the authored rubric. Private answer keys,
simulator constraints, clinical narratives and observed answers are never used
as substitute reference answers.
"""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path


COUNTRIES = {
    "ae": "UAE", "uae": "UAE", "eg": "Egypt", "egypt": "Egypt",
    "iq": "Iraq", "iraq": "Iraq", "jo": "Jordan", "kw": "Kuwait",
    "lb": "Lebanon", "lebanon": "Lebanon", "ma": "Morocco", "om": "Oman",
    "sa": "Saudi Arabia",
}
PROCEDURE_OPERATIONS = {
    "observe_source": ["read_document", "search_documents"],
    "import_attachment": ["import_source_file"], "save_packet": ["save_packet"],
    "save_guide": ["save_guide"],
}


def load_json(path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def json_lines(path):
    with path.open(encoding="utf-8") as stream:
        yield from map(json.loads, stream)


def scenario_label(package):
    words = Path(package).name.split("_")
    country = COUNTRIES.get(words[0])
    phrase = " ".join(words[1:] if country else words)
    return phrase[:1].upper() + phrase[1:] + (f" · {country}" if country else "")


def public_excerpt(value, limit=86):
    words = " ".join(value.split())
    if len(words) <= limit:
        return words
    return words[:limit].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def task_titles(repo):
    # Only authored display titles, public education prompt excerpts and scenario
    # slugs are used. No reference answer, private case, or simulator file is read.
    native = repo / "integrations/native_engine/source/domains"
    curation = load_json(repo / "integrations/pilot_curation/source_manifest.json")
    titles = {entry["task_id"]: scenario_label(entry["package"]) for entry in curation["tasks"]}
    for domain in ("commercial", "islamic"):
        manifest = load_json(native / domain / "scenarios/manifest.json")
        for entry in manifest.get("tasks", manifest.get("packages", [])):
            titles[entry["task_id"]] = scenario_label(entry["path"])
    # Both original domain-wide tasks predate the scenario package manifests.
    titles.update({"COM-TA-001-ar": "Headphones return and refund preview",
                   "ISL-GI-001-ar": "Follow up on an unanswered religious inquiry"})
    government = repo / "integrations/government_engine/source/domains/government/scenarios/manifest.json"
    titles.update({entry["task_id"]: entry["title"] for entry in load_json(government)["tasks"]})

    teaching_prompts = {}
    for catalog in ("curated/translation_inputs.json", "expansion/100/translation_inputs.json"):
        for reference, value in load_json(repo / catalog).items():
            case, _, field = reference.partition("/")
            if not (case.startswith("SARJ-ES2-") or case.startswith("SARJ-ET6-")):
                continue
            if field in ("public/problem", "public/reason_for_call", "public/task_instructions"):
                excerpt = public_excerpt(value["source"] if isinstance(value, dict) else value)
                if field == "public/task_instructions":
                    teaching_prompts[case + "-ar"] = excerpt
                else:
                    titles[case + "-ar"] = excerpt
    counts = Counter(titles.values())
    for task_id, excerpt in teaching_prompts.items():
        if counts[titles.get(task_id)] > 1:
            titles[task_id] = excerpt
    return titles


def requirement(key, rule, kind):
    return {"id": key, "rule": rule, "kind": kind}


def tool_requirement(names, empty_arguments=False):
    operation = " or ".join(names)
    suffix = " with an empty argument object ({})." if empty_arguments else "."
    return requirement("tool:" + "|".join(names), "Call " + operation + suffix, "tool")


class ReferenceCatalog:
    def __init__(self, study_dir):
        study = Path(study_dir)
        self.titles = task_titles(study.parent.parent)
        self.operations = defaultdict(list)
        reports = study / "reports/tool-calling"
        for rec in json_lines(reports / "gold-reference/trials.jsonl"):
            operations = self.operations[rec["run_id"]]
            for name, evidence in rec.get("evidence_refs", {}).get("selection", {}).items():
                operations.append(tool_requirement([name], "matching_empty_object" in evidence))

        for rec in json_lines(reports / "government-reference/evidence.jsonl"):
            operations = self.operations[rec["run_id"]]
            for op in rec["operations"]:
                operations.append(tool_requirement(op["operation_alternatives"]))
            for binding in rec["bindings"]:
                ref = binding["reference"]
                operations.append(requirement("binding:" + ref, "Match the native argument reference " + ref + ".", "binding"))

        for rec in json_lines(reports / "government-procedures-reference/evidence.jsonl"):
            operations = self.operations[rec["run_id"]]
            for name in rec["selection_event_seqs"]:
                operations.append(tool_requirement(PROCEDURE_OPERATIONS[name]))
            for binding in rec["binding_event_seqs"]:
                if binding.startswith("compare_and_swap_revision_"):
                    revision = int(binding.rsplit("_", 1)[-1])
                    description = f"Call save_guide with expected_revision equal to {revision}."
                elif binding == "one_authentic_attachment":
                    description = "Import an authentic attachment from the task’s file catalog."
                elif binding.startswith("required_attachment_"):
                    description = "Import the required authentic attachment " + binding.rsplit("_", 1)[-1] + "."
                else:
                    raise ValueError("Unrecognized government binding group")
                operations.append(requirement("binding:" + binding, description, "binding"))

        with (reports / "core-reference/operation-evidence.csv").open(encoding="utf-8", newline="") as stream:
            for row in csv.DictReader(stream):
                # The released operation is a name or route template, including
                # for clinical trials. The source arguments stay out of the site.
                self.operations[row["run_id"]].append(tool_requirement([row["operation"]]))

    def describe(self, row, packet, number):
        clinical = row["domain"] == "healthcare"
        task_id = row["task_id"]
        title = f"Clinical task {number:03d}" if clinical else self.titles[task_id]
        result = list(self.operations.get(row["run_id"], ()))
        if not clinical and packet is not None:
            if packet["domain"] != row["domain"]:
                raise ValueError("Expectation packet belongs to a different domain")
            for criterion, spec in packet["checks"].items():
                result.append(requirement(criterion, spec["rule"], "rubric"))
        # A native answer key or example can exist separately from this
        # projection. The public criteria are evidence, not a canonical answer.
        return {"title": title, "groundTruth": None, "expectations": result}
