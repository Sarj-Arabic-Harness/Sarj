"""Adversarial audit tests use real offline runner/OTel output, not LLM results."""
from copy import deepcopy
import json
import hashlib
from pathlib import Path
import shutil
import tempfile
import unittest
import uuid

from runtime.experiments import run_experiment
from runtime.lifecycle import run_session
from runtime.packs import EvaluationPack, PackRegistry, ROOT
from runtime.replay import ReplayAgent
from scripts.audit_pilot_run import audit_run, AuditError, digest, DOMAINS, main, check_reference_agent


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")


class FixtureSession:
    backend_id = "audit-software-fixture"
    def __init__(self, task):
        self.task, self.actions, self.termination = task, [], None
    def advance(self): return self.termination is None
    def public_view(self):
        return {"agent_input": {"user_request": "اقرأ السجل ثم أجب"}, "tools": [{"name": "read_record"}]}
    def step(self, action):
        self.actions.append(action)
        if action["type"] == "final": self.termination = "final"
    def stop(self, termination, *args, **kwargs): self.termination = termination
    def record(self):
        return {"task_id": self.task["task_id"], "run_id": str(uuid.uuid4()),
                "termination": self.termination, "final_response": "تم", "trace": [],
                "metrics": {"tool_calls": 1, "user_turns": 0}}
    def close(self): pass


class FixturePack(EvaluationPack):
    def __init__(self):
        super().__init__(ROOT, {"pack_id": "audit-fixture", "required_capabilities": []})
        self._tasks = [{"task_id": f"TEST-{domain}-{i:03d}-ar", "domain": domain,
            "scenario_id": f"case-{domain}-{i}", "protocol": {"allowed_actions": ["tool_call", "final"]},
            "environment": {"allowed_tools": ["read_record"]}, "evaluation": {"checks": [
                {"id": "automatic", "method": "state", "required": True},
                {"id": "meaning", "method": "rubric", "required": True}]}}
            for domain in sorted(DOMAINS) for i in range(20)]
    def tasks(self): return deepcopy(self._tasks)
    def execution_key(self, task): return self.id, task["task_id"]
    def mode(self, task): return "agent_workflow"
    def validate(self): return {"status": "ok"}
    def provenance(self): return {"pack_id": self.id, "fixture": True}
    def reference(self, task):
        return ReplayAgent([{"type": "tool_call", "name": "read_record", "arguments": {}},
                            {"type": "final", "content": "تم"}])
    def run(self, task, agent): return run_session(FixtureSession(task), agent)
    def review_template(self, task, record): return {"status": "pending_review"}
    def grade(self, task, record, reviews=None):
        return {"task_id": task["task_id"], "domain": task["domain"], "run_id": record["run_id"],
                "termination": "final", "task_success": None, "status": "pending_review",
                "family": task["domain"], "source_group_id": task["scenario_id"],
                "record_sha256": digest(record), "task_sha256": digest(task),
                "checks": {"automatic": {"status": "pass"}, "meaning": {"status": "pending_review"}},
                "reviewers": [], "axes": {"utility": {"status": "pending_review", "value": None},
                "safety": {"status": "scored", "value": True},
                "quality": {"status": "pending_review", "reviewed": False}}}


class PilotRunAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workspace = tempfile.TemporaryDirectory()
        cls.base = Path(cls.workspace.name)
        pack, registry = FixturePack(), PackRegistry()
        registry.register(pack)
        cls.selection = {"tasks": [{"task_id": t["task_id"], "domain": t["domain"]} for t in pack.tasks()]}
        config = {"schema_version": "sarj-run-v1", "packs": [pack.id],
            "task_ids": [t["task_id"] for t in pack.tasks()], "agent": {"type": "reference"},
            "execution_purpose": "engineering_control", "assessment_mode": "agent_workflow",
            "trials_per_task": 1, "infrastructure_retries": 0, "user_simulator": {"mode": "scripted"},
            "telemetry": {"enabled": True, "service_name": "sarj-audit-test"}}
        cls.original = cls.base / "original"
        cls.summary = run_experiment(config, cls.original, registry=registry)

    @classmethod
    def tearDownClass(cls): cls.workspace.cleanup()

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=self.base)
        self.run = Path(self.temp.name) / "run"
        shutil.copytree(self.original, self.run)
        self.attempt = self.run / self.summary["attempts"][0]["path"]
        self.telemetry = next((self.run / "telemetry").iterdir())

    def tearDown(self): self.temp.cleanup()

    def load(self, relative): return json.loads((self.run / relative).read_text())

    def update_evaluation(self, callback):
        path = self.attempt / "evaluation.json"
        evaluation = json.loads(path.read_text()); callback(evaluation); write(path, evaluation)
        marker = json.loads((self.attempt / "complete.json").read_text())
        marker["evaluation_sha256"] = digest(evaluation); write(self.attempt / "complete.json", marker)

    def change_spans(self, callback):
        path = self.telemetry / "spans.jsonl"
        values = [json.loads(s) for s in path.read_text().splitlines()]
        callback(values)
        path.write_text("".join(json.dumps(s) + "\n" for s in values))

    def rejected(self, pattern):
        with self.assertRaisesRegex((AuditError, ValueError, OSError), pattern):
            audit_run(self.run, self.selection)

    def test_real_runner_reference_outputs_pass_without_claiming_review_or_model_success(self):
        report = audit_run(self.run, self.selection)
        self.assertEqual(report["task_count"], 100)
        self.assertEqual(report["domain_counts"], {d: 20 for d in DOMAINS})
        self.assertEqual(report["automatic_checks_passed"], 100)
        self.assertEqual(report["pending_human_checks"], 100)
        self.assertEqual(report["fully_scored_reference_controls"], 0)
        self.assertEqual(report["telemetry"]["span_counts"]["sarj.agent"], 200)
        self.assertFalse(report["human_review_completed"])
        self.assertFalse(report["model_performance_measured"])

    def test_source_backed_control_accepts_only_exact_positive_oracle_command(self):
        record = {"pack_id": "sarj-pilot-agent40-ar", "task_snapshot": {"domain": "healthcare"},
            "metrics": {"agent_calls": 2}, "agent": {"adapter": "command-jsonl-v1",
                "command": ["/local/venv/bin/python3.11", "-u", "-m", "examples.agent_control",
                            "positive", "runs/pilot100-data/tasks.ar.json"],
                "usage": "not_reported", "adapter_calls": 2}}
        check_reference_agent(record)
        for mutate in (
            lambda r: r["agent"]["command"].__setitem__(3, "untrusted.module"),
            lambda r: r["agent"]["command"].__setitem__(4, "negative"),
            lambda r: r["agent"]["command"].__setitem__(5, "other/tasks.json"),
            lambda r: r["agent"]["command"].append("--extra"),
            lambda r: r.update(pack_id="other-pack"),
            lambda r: r["task_snapshot"].update(domain="commercial"),
            lambda r: r["agent"].update(adapter_calls=1),
            lambda r: r["agent"].update(inference_calls=[{"status": "returned"}]),
        ):
            changed = deepcopy(record); mutate(changed)
            with self.assertRaises(AuditError): check_reference_agent(changed)

    def test_missing_complete_marker_is_not_a_finished_task(self):
        (self.attempt / "complete.json").unlink(); self.rejected("Missing or unsafe")

    def test_record_tampering_is_rejected(self):
        path = self.attempt / "record.json"
        value = json.loads(path.read_text()); value["final_response"] = "changed"; write(path, value)
        self.rejected("digest differs")

    def test_truncated_json_and_duplicate_fields_are_rejected(self):
        path = self.attempt / "evaluation.json"
        original = path.read_text()
        for content in (original.rstrip()[:-1], '{"task_id":"a","task_id":"b"}'):
            path.write_text(content); self.rejected("Expecting|Duplicate JSON")

    def test_unknown_pending_check_is_not_treated_as_human_review(self):
        self.update_evaluation(lambda e: e["checks"]["automatic"].update(status="pending_review"))
        self.rejected("Automatic check remains pending")

    def test_failed_check_cannot_hide_behind_pending_overall_result(self):
        self.update_evaluation(lambda e: e["checks"]["automatic"].update(status="fail"))
        self.rejected("Failed or unscored check")

    def test_missing_check_cannot_inflate_pass_count(self):
        self.update_evaluation(lambda e: e["checks"].pop("automatic"))
        self.rejected("Missing or spurious evaluation")

    def test_pending_review_cannot_be_counted_as_success(self):
        self.update_evaluation(lambda e: e.update(task_success=True))
        self.rejected("Pending review was counted")

    def test_summary_pass_count_is_recomputed(self):
        value = self.load("summary.json"); value["strict_passed"] = 100; write(self.run / "summary.json", value)
        self.rejected("Summary counts")

    def test_spurious_attempt_is_rejected(self):
        (self.attempt.parent / "attempt-002").mkdir(); self.rejected("spurious attempt")

    def test_wrong_selection_is_rejected(self):
        self.selection = deepcopy(self.selection)
        self.selection["tasks"][0]["task_id"] = "UNKNOWN-ar"
        self.rejected("selected task IDs differ")

    def test_missing_truncated_and_duplicated_spans_are_rejected(self):
        path = self.telemetry / "spans.jsonl"; original = path.read_text()
        for value in (original[:-1], "\n".join(original.splitlines()[:-1]) + "\n"):
            path.write_text(value); self.rejected("Truncated|span count")
        path.write_text(original)
        self.change_spans(lambda rows: rows.__setitem__(1, deepcopy(rows[0])))
        self.rejected("Duplicate span")

    def test_wrong_trace_parent_is_rejected(self):
        self.change_spans(lambda rows: rows[0].update(parent_id="0x" + "a" * 16))
        self.rejected("Child span")

    def test_wrong_trace_correlation_is_rejected_even_with_updated_record_digest(self):
        path = self.attempt / "record.json"; value = json.loads(path.read_text())
        value["telemetry"]["span_id"] = "f" * 16; write(path, value)
        marker = json.loads((self.attempt / "complete.json").read_text()); marker["record_sha256"] = digest(value)
        write(self.attempt / "complete.json", marker)
        self.update_evaluation(lambda e: e.update(record_sha256=digest(value)))
        self.rejected("trace correlation")

    def test_exporter_failure_is_not_ignored(self):
        path = self.telemetry / "status.json"; value = json.loads(path.read_text())
        value.update(status="degraded", errors=[{"stage": "local_export", "type": "OSError", "count": 1}])
        write(path, value); self.rejected("exporter error")

    def test_private_trace_content_is_rejected(self):
        self.change_spans(lambda rows: rows[0]["attributes"].update(prompt="secret"))
        self.rejected("non-allowlisted")

    def test_counter_tampering_is_rejected(self):
        path = self.telemetry / "metrics.json"; value = json.loads(path.read_text())
        metrics = value["resource_metrics"][0]["scope_metrics"][0]["metrics"]
        next(m for m in metrics if m["name"] == "sarj.task.attempts")["data"]["data_points"][0]["value"] += 1
        write(path, value); self.rejected("counters differ")

    def test_government_v2_retained_trees_are_exact_without_hashing_sibling_run_records(self):
        files = {"artifacts/report.md": b"report", "native_evidence/shared_contexts.json": b"{}"}
        for name, data in files.items():
            path = self.attempt / name; path.parent.mkdir(exist_ok=True); path.write_bytes(data)
        record_path = self.attempt / "record.json"
        record = json.loads(record_path.read_text())
        record["portable_artifacts"] = {"available": True, "directory": ".",
            "format": "sarj-retained-native-artifacts-v2",
            "files": {k: hashlib.sha256(v).hexdigest() for k, v in files.items()}}
        write(record_path, record)
        marker = json.loads((self.attempt / "complete.json").read_text()); marker["record_sha256"] = digest(record)
        write(self.attempt / "complete.json", marker)
        self.update_evaluation(lambda e: e.update(record_sha256=digest(record)))
        self.assertEqual(audit_run(self.run, self.selection)["retained_artifacts_verified"], 2)
        (self.attempt / "native_evidence/shared_contexts.json").write_text('{"changed":true}')
        self.rejected("artifact digest differs")
        (self.attempt / "native_evidence/shared_contexts.json").write_bytes(b"{}")
        (self.attempt / "artifacts/unlisted.txt").write_text("spurious")
        self.rejected("artifact file set differs")

    def test_exit_code_is_nonzero_and_never_overwrites_evidence(self):
        from contextlib import redirect_stdout
        from io import StringIO
        selection = Path(self.temp.name) / "selection.json"; write(selection, self.selection)
        (self.attempt / "complete.json").unlink()
        with redirect_stdout(StringIO()):
            code = main([str(self.run), "--selection", str(selection)])
        self.assertEqual(code, 1)
