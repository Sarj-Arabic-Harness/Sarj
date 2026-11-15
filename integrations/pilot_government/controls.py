"""Offline end-to-end government controls; never model or human scores."""
from copy import deepcopy
from datetime import datetime, timezone
import json
from pathlib import Path

from runtime.runner import ReplayAgent
from .bridge import GovernmentPack, register, verify_source


def save(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def run_controls(root, output, task_ids=None):
    """Drive each selected task through the shared loop and original graders.

    Positive authored controls preserve unresolved prose/source human review.
    A separate immediate-final control verifies that skipping work is rejected.
    """
    from runtime.packs import PackRegistry
    registry = PackRegistry()
    register(registry, root)
    pack = registry.packs()[0]
    pack.validate()
    output = Path(output).resolve()
    output.mkdir(parents=True, exist_ok=False)
    tasks = pack.tasks()
    if task_ids is not None:
        if not set(task_ids) <= {t["task_id"] for t in tasks}:
            raise ValueError("Control ID is outside selected government tasks")
        tasks = [t for t in tasks if t["task_id"] in task_ids]
    rows = []
    save(output / "provenance.json", pack.provenance())
    for task in tasks:
        directory = output / task["task_id"]
        directory.mkdir()
        reference = pack.reference(task)
        try:
            record = pack.run(task, reference)
        finally:
            close = getattr(reference, "close", None)
            if callable(close):
                close()
        record["execution_kind"] = "reference"
        evaluation = pack.grade(task, record)
        save(directory / "positive.record.json", record)
        save(directory / "positive.evaluation.json", evaluation)
        failed = [key for key, value in evaluation["checks"].items() if value["passed"] is False]
        positive = record["termination"] == "final" and not failed and evaluation["task_success"] is None
        negative = pack.run(task, ReplayAgent([{"type": "final", "content": "انتهى الاختبار دون قراءة مصادر أو إعداد ملفات."}]))
        negative["execution_kind"] = "reference"
        negative_eval = pack.grade(task, negative)
        save(directory / "negative.record.json", negative)
        save(directory / "negative.evaluation.json", negative_eval)
        rejected = negative_eval["task_success"] is False and any(v["passed"] is False for v in negative_eval["checks"].values())
        row = {"task_id": task["task_id"], "positive_software_control_passed": positive,
            "positive_deterministic_failures": failed, "negative_skipped_work_rejected": rejected,
            "semantic_review": "pending", "model_calls": 0, "human_reviews": 0}
        rows.append(row)
        save(output / "summary.json", {"kind": "authored_software_controls_only", "rows": rows,
            "passed": all(x["positive_software_control_passed"] and x["negative_skipped_work_rejected"] for x in rows),
            "expected_task_count": len(tasks), "finished": len(rows) == len(tasks)})
        print(task["task_id"], "PASS" if positive and rejected else "FAIL", failed, flush=True)
    verify_source()
    return {"kind": "authored_software_controls_only", "rows": rows,
            "passed": all(x["positive_software_control_passed"] and x["negative_skipped_work_rejected"] for x in rows),
            "output": str(output), "model_calls": 0, "human_reviews": 0}
