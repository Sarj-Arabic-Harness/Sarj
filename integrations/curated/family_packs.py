"""Independent task-family views over the unchanged paired source corpus."""

import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path

from integrations.curated.fhir import FhirHandler
from integrations.curated.pack import CuratedPack, check
from runtime.packs import read_asset


FAMILIES = ("ES2", "ET6", "HC1", "HC2", "HC3")


@dataclass
class FamilyPack(CuratedPack):
    members_ref: str = field(kw_only=True)
    source_pack_id: str = field(kw_only=True)

    def execution_key(self, task):
        return self.source_pack_id, task["task_id"]

    def tasks(self):
        membership = json.loads(
            read_asset(self.root, self.members_ref).read_text(encoding="utf-8")
        )
        if (
            not isinstance(membership, list)
            or not membership
            or any(
                not isinstance(x, dict)
                or set(x) != {"task_id", "underlying_case_id", "case_ref"}
                or any(not isinstance(value, str) or not value for value in x.values())
                for x in membership
            )
        ):
            raise ValueError(
                "Family membership requires explicit task, case and source-file references"
            )
        if len(self.manifest.get("family_modes", {})) != 1:
            raise ValueError("A family pack must declare exactly one family")
        ids = [x["task_id"] for x in membership]
        if not ids or len(ids) != len(set(ids)):
            raise ValueError("Family membership must contain unique task IDs")
        source = {t["task_id"]: t for t in super().tasks()}
        if set(ids) - source.keys():
            raise ValueError("Family membership refers to missing source tasks")
        selected = [source[x] for x in ids]
        family = next(iter(self.manifest["family_modes"]))
        for task, member in zip(selected, membership):
            if (
                task["domain_context"]["pilot_family"] != family
                or task["benchmark_metadata"]["underlying_case_id"]
                != member["underlying_case_id"]
                or member["case_ref"]
                != "curated/cases/" + member["underlying_case_id"] + ".json"
            ):
                raise ValueError("Family membership changes task identity or family")
            read_asset(self.root, member["case_ref"])
        return selected

    def validate(self):
        result = super().validate()
        result.update(
            underlying_cases=len(self.tasks()),
            family=next(iter(self.manifest["family_modes"])),
        )
        return result

    def provenance(self):
        result = super().provenance()
        result["files"][self.members_ref] = hashlib.sha256(
            read_asset(self.root, self.members_ref).read_bytes()
        ).hexdigest()
        result["selection"] = (
            "Independent family view; source cases and grading unchanged"
        )
        return result


def register(registry, root):
    for family in FAMILIES:
        for language in ("en", "ar"):
            directory = f"packs/curated/families/{family.lower()}/{language}"
            reference = directory + "/manifest.json"
            manifest = json.loads(
                read_asset(root, reference).read_text(encoding="utf-8")
            )
            pack = FamilyPack(
                Path(root).resolve(),
                manifest,
                checker=check,
                manifest_ref=reference,
                members_ref=directory + "/members.json",
                source_pack_id=json.loads(
                    read_asset(
                        root, f"packs/curated/{language}/manifest.json"
                    ).read_text(encoding="utf-8")
                )["pack_id"],
                bindings={
                    "handler_factory": FhirHandler,
                    "domains": {"education", "healthcare"},
                },
            )
            registry.register(pack)
