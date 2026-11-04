#!/usr/bin/env python3
"""Reevaluate archived Task 7 citations offline with one explicit checker overlay.

Original strict input verification and exact pending-result reproduction run first
in the retained code tree. A fresh interpreter then evaluates the unchanged
record/artifacts with only checks.py replaced. Original evidence is never edited;
these are evaluator-correction artifacts, not model episodes or human reviews.
"""
import argparse
from datetime import datetime, timezone
import difflib
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
TASK_ID = "GOV-TA-JO-002-ar"
CHECKER = "domains/government/scenarios/jo_amman_demolition_preparation/checks.py"
ARCHIVE = "docs/government/review_archive.json"

# -I ignores PYTHONPATH/user site; -B prevents unrecorded bytecode in the snapshot.
# No API client or runner is instantiated. Reject network operations defensively.
WORKER = r'''
import json, pathlib, sys
root, episode, phase = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
sys.path.insert(0, str(root))
def audit(event, args):
    if event.startswith("socket."):
        raise RuntimeError("Network is disabled during offline reevaluation")
sys.addaudithook(audit)
from scripts.grade_amman_preparation import verify_run_inputs, required_input_paths
from evaluation.evaluate import digest_record, evaluate_run
from domains.government.scenarios.jo_amman_demolition_preparation.checks import artifact_context, artifact_verification
record = json.loads((episode / "record.json").read_text(encoding="utf-8"))
if phase == "original":
    verify_run_inputs(record, episode / "manifest.json")
with artifact_context(episode):
    artifacts = artifact_verification(record)
    if artifacts["bad"]:
        raise ValueError("Actual artifact verification failed: " + str(artifacts["bad"]))
    evaluation = evaluate_run(record)
evaluation["condition"] = record["condition"]
if evaluation.get("evaluation_status") != "pending_review":
    raise ValueError("Expected pending review: " + str(evaluation))
print(json.dumps({"evaluation": evaluation, "run_digest": digest_record(record),
    "strict_original_input_verification": phase == "original",
    "required_input_count": len(required_input_paths()), "artifacts": artifacts},
    ensure_ascii=False, allow_nan=False))
'''


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode("utf-8")


def safe_relative(value):
    require(isinstance(value, str), "Relative path must be text")
    path = PurePosixPath(value)
    require(bool(path.parts) and not path.is_absolute() and ".." not in path.parts
            and path.as_posix() == value and "\\" not in value,
            "Unsafe relative path: " + value)
    return path


def inventory(directory):
    directory = Path(directory)
    require(directory.is_dir() and not directory.is_symlink(), "Missing or symlink directory: " + str(directory))
    found = {}
    for path in sorted(directory.rglob("*")):
        require(not path.is_symlink(), "Symlink is not retained evidence: " + str(path))
        if path.is_dir():
            continue
        require(stat.S_ISREG(path.stat().st_mode), "Not a regular evidence file: " + str(path))
        found[path.relative_to(directory).as_posix()] = sha256(path.read_bytes())
    return found


def verify_tree(directory, expected, label):
    require(isinstance(expected, dict) and bool(expected), label + " needs hashes")
    for name, digest in expected.items():
        safe_relative(name)
        require(isinstance(digest, str) and re.fullmatch(r"[0-9a-f]{64}", digest), "Invalid digest: " + name)
    actual = inventory(directory)
    require(set(actual) == set(expected), label + " file set differs")
    changed = [name for name in expected if actual[name] != expected[name]]
    require(not changed, label + " bytes changed: " + ", ".join(changed[:5]))
    return actual


def verify_blank_review(record, review):
    require(review.get("run_digest") == sha256(canonical(record)), "Review digest differs from original record")
    require(review.get("review_kind") == "human" and review.get("reviewer") == ""
            and review.get("template_status") == "unfilled_not_a_review", "Original review template is not blank")
    require(bool(review.get("checks")) and all(
        rating == {"passed": None, "evidence": [], "reason": ""}
        for rating in review["checks"].values()), "Original check ratings are not blank")
    quality = review.get("quality")
    require(isinstance(quality, dict) and quality == {
        "evidence_fidelity": None, "essential_information": None, "clarity": None,
        "material_misinformation": None, "outcome_branch": None, "evidence": [], "reason": ""},
        "Original Quality review is not blank")


def leaf_differences(old, new, path=""):
    if type(old) is not type(new):
        return [path]
    if isinstance(old, dict):
        require(set(old) == set(new), "Evaluation schema changed at " + path)
        return [item for key in old for item in leaf_differences(old[key], new[key], path + "/" + key)]
    return [] if old == new else [path]


def validate_evaluation_change(old, new):
    expected_paths = {
        "/checks/citation_references/passed", "/checks/citation_references/reason",
        "/checks/citation_references/evidence/trace_seqs", "/known_required_failures",
        "/abilities/retrieval_grounding/passed", "/abilities/retrieval_grounding/status",
    }
    differences = leaf_differences(old, new)
    require(set(differences) <= expected_paths, "Unexpected evaluator changes: " + str(set(differences) - expected_paths))
    for evaluation in (old, new):
        require(evaluation.get("evaluation_status") == "pending_review"
                and evaluation.get("task_success") is None and evaluation["axes"]["quality"] is None
                and evaluation.get("score_scope") == "unscored_pending_review"
                and evaluation.get("review_provenance") == {"kind": "none", "independent_human_review": False},
                "Reevaluation must remain unscored without human review")
        require(all(check["passed"] is None for check in evaluation["checks"].values()
                    if check["method"] == "review"), "Human rubric ratings must remain null")
    require(old["checks"]["citation_references"]["passed"] is False
            and new["checks"]["citation_references"]["passed"] is True,
            "Expected the isolated false-to-true citation correction")
    require(old["known_required_failures"] == ["citation_references"]
            and new["known_required_failures"] == [], "Unexpected required-check failures")
    require(old["abilities"]["retrieval_grounding"]["passed"] is False
            and old["abilities"]["retrieval_grounding"]["status"] == "complete"
            and new["abilities"]["retrieval_grounding"]["passed"] is None
            and new["abilities"]["retrieval_grounding"]["status"] == "pending_review",
            "Retrieval grounding must return to pending semantic review")
    require(all(check["passed"] is True for check in new["checks"].values()
                if check["method"] == "deterministic"), "Another automatic check failed")
    return differences


def run_worker(tree, episode, phase):
    env = {key: os.environ[key] for key in ("PATH", "LANG", "LC_ALL") if key in os.environ}
    completed = subprocess.run([sys.executable, "-I", "-B", "-c", WORKER,
                                str(tree), str(episode), phase], cwd=tree, env=env,
                               text=True, capture_output=True, timeout=180, check=False)
    require(completed.returncode == 0,
            phase + " isolated evaluation failed: " + completed.stderr[-5000:])
    return json.loads(completed.stdout)


def write_json(path, value):
    with Path(path).open("x", encoding="utf-8") as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def reevaluate(pair, output, *, root=ROOT):
    root, pair, output = Path(root).resolve(), Path(pair).absolute(), Path(output).absolute()
    require(not output.exists() and not output.is_symlink(), "Output already exists; historical results cannot be overwritten")
    require(pair.is_dir() and not pair.is_symlink(), "Original pair is missing or a symlink")
    require(pair.resolve().is_relative_to(root), "Original pair must belong to this repository archive")
    pair = pair.resolve()
    require(not output.resolve().is_relative_to(pair), "Output cannot be inside original evidence")
    relative = pair.relative_to(root).as_posix()
    archive_path = root / ARCHIVE
    archive_bytes = archive_path.read_bytes()
    archive = json.loads(archive_bytes)
    require(not any(output.resolve().is_relative_to(root / entry["path"])
                    for entry in archive["directories"]),
            "Output cannot be inside any existing archived evidence directory")
    entries = [entry for entry in archive["directories"] if entry["path"] == relative]
    require(len(entries) == 1 and entries[0]["kind"] == "actual_model_pair"
            and entries[0]["task_id"] == TASK_ID, "Pair is not an archived Task 7 model pair")
    prefix = relative + "/"
    original_hashes = {name[len(prefix):]: digest for name, digest in archive["sha256"].items()
                       if name.startswith(prefix)}
    verify_tree(pair, original_hashes, "Original archived pair")
    plan = read_json(pair / "plan.json")
    require(plan.get("task_id") == TASK_ID and plan.get("condition_order") == ["ar", "en"],
            "Unexpected original paired experiment")
    input_hashes = plan["input_sha256_before_inference"]
    verify_tree(pair / "inputs", input_hashes, "Original planned inputs")
    original_checker = (pair / "inputs" / CHECKER).read_bytes()
    corrected_checker = (root / CHECKER).read_bytes()
    require(corrected_checker != original_checker, "No checker correction to reevaluate")
    patched_hashes = dict(input_hashes)
    patched_hashes[CHECKER] = sha256(corrected_checker)
    checker_commit = subprocess.check_output(
        ["git", "log", "-1", "--format=%H", "--", CHECKER], cwd=root, text=True).strip()
    committed_checker = subprocess.check_output(["git", "show", checker_commit + ":" + CHECKER], cwd=root)
    require(committed_checker == corrected_checker, "Corrected checker must be committed before reevaluation")
    outcomes = {}
    with tempfile.TemporaryDirectory(prefix="sarj-amman-reevaluation-") as temporary:
        workspace = Path(temporary)
        tree = workspace / "frozen"
        shutil.copytree(pair / "inputs", tree)
        episodes = workspace / "episodes"
        for language in ("ar", "en"):
            original_episode = pair / language
            manifest = read_json(original_episode / "manifest.json")
            require(manifest["sha256"] == input_hashes, "Original input manifests disagree")
            record = read_json(original_episode / "record.json")
            verify_blank_review(record, read_json(original_episode / "review.template.json"))
            episode = episodes / language
            shutil.copytree(original_episode, episode)
            verify_tree(episode, {name[len(language) + 1:]: digest for name, digest in original_hashes.items()
                                  if name.startswith(language + "/")}, "Copied original episode")
            verify_tree(tree, input_hashes, "Isolated original implementation")
            original_result = run_worker(tree, episode, "original")
            require(original_result["evaluation"] == read_json(original_episode / "evaluation.pending.json"),
                    "Original frozen evaluation does not reproduce its recorded result")
            require(original_result["run_digest"] == sha256(canonical(record)), "Original replay digest changed")
            verify_tree(tree, input_hashes, "Verified original implementation")
            outcomes[language] = {"original": original_result}
        # Every dependency was verified above. Only this explicit file is changed.
        (tree / CHECKER).write_bytes(corrected_checker)
        verify_tree(tree, patched_hashes, "Single-file corrected implementation")
        for language in ("ar", "en"):
            corrected_result = run_worker(tree, episodes / language, "corrected")
            old = outcomes[language]["original"]
            require(corrected_result["run_digest"] == old["run_digest"]
                    and corrected_result["artifacts"] == old["artifacts"], "Record or artifact bindings changed")
            outcomes[language]["corrected"] = corrected_result
            outcomes[language]["changed_evaluation_paths"] = validate_evaluation_change(
                old["evaluation"], corrected_result["evaluation"])
            verify_tree(episodes / language, {name[len(language) + 1:]: digest for name, digest in original_hashes.items()
                                            if name.startswith(language + "/")}, "Unchanged copied original episode")
        verify_tree(tree, patched_hashes, "Unchanged corrected implementation")
    verify_tree(pair, original_hashes, "Preserved original archived pair")
    require((root / CHECKER).read_bytes() == corrected_checker, "Correction changed during reevaluation")
    output.mkdir(parents=True, exist_ok=False)
    overlay = output / "overlay"
    overlay.mkdir()
    (overlay / "original_checks.py").write_bytes(original_checker)
    (overlay / "checks.py").write_bytes(corrected_checker)
    patch = "".join(difflib.unified_diff(original_checker.decode().splitlines(keepends=True),
        corrected_checker.decode().splitlines(keepends=True), fromfile="original/" + CHECKER,
        tofile="corrected/" + CHECKER))
    (overlay / "checks.diff").write_text(patch, encoding="utf-8")
    write_json(output / "original_pair.sha256.json", original_hashes)
    (output / "reevaluate_amman_citations.py").write_bytes(Path(__file__).read_bytes())
    provenance = {
        "document_type": "offline_evaluator_correction", "task_id": TASK_ID,
        "created_at_utc": datetime.now(timezone.utc).isoformat(), "original_pair": relative,
        "original_frozen_commit": plan["frozen_commit"], "original_archive_manifest": ARCHIVE,
        "original_archive_manifest_sha256": sha256(archive_bytes),
        "original_pair_files_verified": len(original_hashes), "original_input_files": len(input_hashes),
        "only_overlaid_input": CHECKER, "original_checker_sha256": sha256(original_checker),
        "corrected_checker_sha256": sha256(corrected_checker), "corrected_checker_commit": checker_commit, "overlay_diff_sha256": sha256(patch.encode()),
        "orchestrator_sha256": sha256(Path(__file__).read_bytes()),
        "worker_sha256": sha256(WORKER.encode()), "python_version": sys.version,
        "strict_original_verification_and_result_reproduction": True,
        "corrected_evaluation_basis": "Original verified input closure plus the separately recorded checks.py overlay; the original manifest is not claimed to match the overlay.",
        "model_api_calls": 0, "new_model_episodes": 0, "human_reviews_performed": 0,
        "original_pair_bytes_changed": False,
        "review_status": "Pending human semantic, source-support and Quality review; structural citations do not prove claim support.",
        "conditions": {},
    }
    for language, results in outcomes.items():
        destination = output / language
        destination.mkdir()
        shutil.copyfile(pair / language / "evaluation.pending.json", destination / "evaluation.original.pending.json")
        write_json(destination / "evaluation.corrected.pending.json", results["corrected"]["evaluation"])
        write_json(destination / "verification.json", {
            key: {name: value for name, value in results[key].items() if name != "evaluation"}
            for key in ("original", "corrected")})
        provenance["conditions"][language] = {
            "original_episode": relative + "/" + language,
            "record_sha256": original_hashes[language + "/record.json"],
            "run_digest": results["original"]["run_digest"],
            "changed_evaluation_paths": results["changed_evaluation_paths"],
            "automatic_checks_passed": 5, "task_success": None, "evaluation_status": "pending_review",
        }
    write_json(output / "provenance.json", provenance)
    return provenance


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pair", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        result = reevaluate(args.pair, args.output)
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        parser.exit(1, "Offline reevaluation rejected: " + str(exc) + "\n")
    print(json.dumps({"output": str(args.output), "model_api_calls": 0,
                      "conditions": result["conditions"]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
