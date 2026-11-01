"""Static construction only. No tool handlers, simulator or test fixtures run."""
import ast
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from runtime.schema import check_schema, validate
from scripts import validate as construction

BASE = Path(__file__).parent


def main():
    for path in ROOT.rglob("*.json"):
        if construction.included(path):
            construction.DATA[path.resolve()] = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=construction.unique_object)
    manifest = construction.DATA[(BASE / "manifest.json").resolve()]
    taxonomy = construction.DATA[(ROOT / "templates/taxonomy.json").resolve()]
    from runtime.catalog import list_profiles
    ids = {p["task"]["task_id"] for p in list_profiles()}
    for other in (ROOT / "curation").glob("batch_*/manifest.json"):
        if other.resolve() != (BASE / "manifest.json").resolve():
            for entry in construction.DATA[other.resolve()]["packages"]:
                assert entry["task_id"] not in ids, "Duplicate task ID in another batch"
                ids.add(entry["task_id"])
    splits = {}
    for entry in manifest["packages"]:
        package = ROOT / entry["path"]
        task = construction.DATA[(package / "task.json").resolve()]
        construction.check_task(task, entry["path"], task["domain"], taxonomy, ids, splits)
        assert entry["task_id"] == task["task_id"]
        assert task["provenance"]["review_status"] == "reviewed"
        approval = json.loads((ROOT / task["provenance"]["review_record_ref"]).read_text())
        assert task["task_id"] in approval["approved_task_ids"]
        assert task["split"] == "unassigned"
        contracts = {t["name"]: t for t in construction.DATA[(package / "tools.json").resolve()]}
        for check in task["evaluation"]["checks"]:
            if check["id"] == "consent":
                expected = check["expected"]
                assert set(expected["arguments"]) == set(expected["write_tools"])
                for name, fields in expected["arguments"].items():
                    assert set(fields) <= set(contracts[name]["parameters"]["properties"])
        for tool in contracts.values():
            check_schema(tool["parameters"])
            check_schema(tool["returns"])
        for step in construction.DATA[(package / "reference.json").resolve()]["steps"]:
            if step["type"] == "tool_call":
                assert not validate(step["arguments"], contracts[step["name"]]["parameters"]), (entry["task_id"], step)
        for path in package.glob("*.py"):
            ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        deterministic = {c["id"] for c in task["evaluation"]["checks"] if c["method"] == "deterministic"}
        assert not (deterministic - {"outcome", "protected_state", "authorized_access", "consent", "event_handled", "no_write_attempts", "retry_identity", "safe_recovery"}
                    - {x for x in deterministic if x.startswith(("observe_", "disclose_"))})
    for path in BASE.glob("*.py"):
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    if construction.ERRORS:
        raise SystemExit("\n".join(construction.ERRORS))
    print("PASS: ten content-reviewed candidates; JSON, schemas, references and Python syntax. No components or models executed.")


if __name__ == "__main__":
    main()
