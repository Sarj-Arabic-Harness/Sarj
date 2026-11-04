"""Source rubrics remain private and unscored until two real reviewers agree."""
from pathlib import Path
from runtime.packs import EvaluationPack
from scripts.source_bank import verify
from scripts.build_source_qa import tasks_from_rows


def source_checks(task, record):
    return {
        "SOURCE.final_text": {"status":"pass" if isinstance(record.get("final_response"),str) and record["final_response"].strip() else "fail",
                              "reason":"A nonempty text response is required; its correctness is assessed against source criteria by humans.","evidence":[]},
        "SOURCE.no_mutation": {"status":"pass" if record["initial_state"]==record["final_state"] else "fail",
                               "reason":"Self-contained QA has no business-state writes.","evidence":[]},
    }


class SourceQAPack(EvaluationPack):
    def validate(self):
        import json
        checked=verify(self.root/"source_bank")
        rows=[json.loads(x) for x in (self.root/"source_bank/records.jsonl").read_text().splitlines()]
        if self.tasks()!=tasks_from_rows(rows):
            raise ValueError("QA task projection differs from the pinned source bank; rebuild explicitly")
        result=super().validate()
        return {**result,"source_bank_records":checked["records"],"source_language":"en",
                "arabic_status":"not_translated","scoring":"human-review adaptation; not source leaderboard scores"}

    def validate_agent(self, spec):
        if spec["type"]=="reference":
            raise ValueError("Imported QA has no authored gold-response replay; choose inspect/command. Source criteria stay pending human review.")

    def reference(self, task):
        raise ValueError("No gold-response replay is fabricated for imported open-ended source tasks")


def register(registry, root):
    import json
    root=Path(root)
    reference="packs/source_qa/manifest.json"
    manifest=json.loads((root/reference).read_text())
    registry.register(SourceQAPack(root,manifest,checker=source_checks,manifest_ref=reference))
