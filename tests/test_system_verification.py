"""Suite coverage, real entry-point configuration and observer boundaries."""

from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

from scripts.verify_system import LocalMLX, configure_model, load_plan
from verification.reporting import collect, failure_kind
from runtime.packs import ROOT


class VerificationTests(unittest.TestCase):
    def test_local_launcher_keeps_virtualenv_python_symlink(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "config.json").write_text("{}")
            python = root / "venv/bin/python"
            python.parent.mkdir(parents=True)
            python.symlink_to(sys.executable)
            server = LocalMLX(python, root, root)
            self.assertEqual(server.python, python.absolute())
            self.assertNotEqual(server.python, python.resolve())

    def test_whole_suite_separates_all_populations_without_sampling(self):
        plan = load_plan()
        self.assertEqual(plan["expected_trials"], 3141)
        active = [g for g in plan["groups"] if g["population"] == "active_benchmark"]
        self.assertEqual(len(active), 10)
        self.assertEqual(sum(g["expected_trials"] for g in active), 1000)
        self.assertEqual(len({t for g in active for t in g["task_ids"]}), 1000)
        self.assertEqual(
            sum(
                g["expected_trials"] for g in plan["groups"] if g["phase"] == "offline"
            ),
            2077,
        )
        self.assertFalse(
            any(
                "source_qa" in g["config"] or "coverage" in g["config"]
                for g in plan["groups"]
            )
        )

    def test_provider_override_preserves_language_interface_and_budgets(self):
        original = json.loads(
            (ROOT / "configs/fixtures/learner.ar.hybrid.json").read_text()
        )
        before = deepcopy(original)
        config = configure_model(
            original,
            "vllm/agent",
            "http://127.0.0.1:9000/v1",
            "vllm/user",
            "http://127.0.0.1:9001/v1",
        )
        self.assertEqual(original, before)
        self.assertEqual(config["agent"]["controller_language"], "ar")
        self.assertEqual(config["agent"]["action_interface"], "native")
        self.assertEqual(config["agent"]["generation"]["max_tokens"], 4000)
        self.assertEqual(config["user_simulator"]["model"], "vllm/user")
        with self.assertRaises(ValueError):
            configure_model(original, "vllm/agent", None, None, None)

    def test_existing_cli_model_override_keeps_native_arabic_settings(self):
        from scripts.sarj import main

        summary = {
            "trials": 1,
            "strict_scored": 0,
            "pending_review": 1,
            "infrastructure_attempts": 0,
            "execution_kinds": {},
            "unscored": 0,
        }
        with (
            patch("scripts.sarj.registry_for"),
            patch("scripts.sarj.run_experiment", return_value=summary) as run,
            redirect_stdout(StringIO()),
        ):
            self.assertEqual(
                main(
                    [
                        "run",
                        "--config",
                        str(ROOT / "configs/archive/baseline150/tasks/es2.ar.json"),
                        "--model",
                        "vllm/override",
                        "--output",
                        "/tmp/sarj-unit-unused",
                    ]
                ),
                0,
            )
        spec = run.call_args.args[0]["agent"]
        self.assertEqual(spec["controller_language"], "ar")
        self.assertEqual(spec["action_interface"], "native")
        self.assertEqual(spec["generation"]["max_tokens"], 4000)
        self.assertEqual(spec["request_timeout"], 180)

    def test_failure_classification_never_turns_pending_semantics_into_passes(self):
        self.assertEqual(
            failure_kind({"termination": "final"}, {"task_success": None}),
            "semantic_review_pending",
        )
        self.assertEqual(
            failure_kind({"termination": "agent_error"}, {}), "model_protocol"
        )
        self.assertEqual(
            failure_kind(
                {
                    "termination": "infrastructure_error",
                    "error": "User simulator failed",
                },
                {},
            ),
            "simulator_protocol_or_runtime",
        )
        self.assertEqual(
            failure_kind({"termination": "final"}, {"termination": "evaluator_error"}),
            "grader_error",
        )

    def test_report_reads_actual_receipts_and_keeps_population_identity(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            group = {
                "id": "unit",
                "phase": "model",
                "population": "active_benchmark",
                "expected_trials": 1,
            }
            (root / "plan.json").write_text(json.dumps({"groups": [group]}))
            folder = root / "trials/unit/pack/task/trial-001/attempt-001"
            folder.mkdir(parents=True)
            record = {
                "pack_id": "pack",
                "task_id": "task",
                "trial_index": 1,
                "task_snapshot": {
                    "scenario_id": "underlying",
                    "domain_context": {"pilot_family": "ES2"},
                    "language": {"output": "ar"},
                },
                "termination": "final",
                "metrics": {},
            }
            (folder / "record.json").write_text(json.dumps(record))
            (folder / "evaluation.json").write_text(
                json.dumps(
                    {"status": "pending_review", "task_success": None, "checks": {}}
                )
            )
            report = collect(root)
            self.assertTrue(report["complete"])
            self.assertEqual(
                report["trials"][0]["classification"], "semantic_review_pending"
            )
            self.assertEqual(report["active_benchmark"]["underlying_cases_observed"], 1)
            self.assertEqual(report["human_validation"], "pending")

    def test_failed_local_server_readiness_stops_only_the_owned_process(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "config.json").write_text("{}")
            process = Mock()
            process.pid = 1234
            process.poll.return_value = None
            process.terminate.side_effect = lambda: setattr(
                process.poll, "return_value", -15
            )
            with (
                patch("scripts.verify_system.subprocess.Popen", return_value=process),
                patch(
                    "scripts.verify_system.urllib.request.urlopen", side_effect=OSError
                ),
                patch("scripts.verify_system.time.monotonic", side_effect=[0, 61]),
            ):
                with self.assertRaises(TimeoutError):
                    with LocalMLX(sys.executable, root, root):
                        self.fail("Readiness must fail before yielding the server")
            process.terminate.assert_called_once()
            self.assertTrue(
                json.loads((root / "server-cleanup.json").read_text())["stopped"]
            )


if __name__ == "__main__":
    unittest.main()
