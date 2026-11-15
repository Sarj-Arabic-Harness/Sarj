"""Framework boundaries: real Inspect mock transport, isolation and negative controls."""
import asyncio
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from inspect_ai import eval as inspect_eval
from inspect_ai.model import ModelOutput, ModelUsage, get_model

from evaluation.check_functions import review_template
from runtime.adapters import (CommandAgent, InspectTransport, ModelAgent, ModelTransportError,
                              attach_agent_usage, strict_json, reported_usage)
from runtime.experiments import (resolve_config, run_experiment, registry_for, select_tasks,
                                 grade_record, preflight)
from runtime.packs import ROOT, EvaluationPack, PackRegistry, builtin_registry
from runtime.runner import ReplayAgent, AgentProtocolError, TaskDefinitionError
from runtime.simulators import DialogueUser


def offline(**updates):
    config = {"schema_version": "sarj-run-v1", "packs": ["education"], "families": ["ES2"],
              "task_ids": ["ES2-EDU-001-ar"], "agent": {"type": "reference"},
              "trials_per_task": 1, "infrastructure_retries": 0}
    config.update(updates)
    return config


class FakeTransport:
    model_id = "test/model"
    generation = {}

    def __init__(self, outputs):
        self.outputs = iter(outputs)
        self.requests = []
        self.closed = False

    def generate(self, messages, timeout):
        self.requests.append(messages)
        output = next(self.outputs)
        if isinstance(output, Exception):
            raise output
        return output

    def close(self):
        self.closed = True


def output(action, usage=None):
    result = ModelOutput.from_content("test/model", json.dumps(action, ensure_ascii=False))
    result.usage = usage
    return result


class FrameworkTests(unittest.TestCase):
    def test_experiment_fingerprints_each_pack_once_for_multiple_cases(self):
        config = offline(task_ids=["ES2-EDU-001-ar", "ES2-EDU-002-ar"])
        registry = registry_for(resolve_config(config))
        pack = registry.get("education")
        with tempfile.TemporaryDirectory() as temp, patch.object(pack, "provenance", wraps=pack.provenance) as fingerprint:
            summary = run_experiment(config, Path(temp) / "run", registry=registry)
            self.assertEqual(summary["trials"], 2)
            fingerprint.assert_called_once()

    def test_public_confirmation_schema_declares_structure_without_private_values(self):
        pack = builtin_registry().get("healthcare")
        task = next(t for t in pack.tasks() if t["domain_context"]["pilot_family"] == "HP1")
        reference = pack.reference(task)
        seen = []
        def agent(view):
            seen.append(view)
            return reference(view)
        pack.run(task, agent)
        schema = seen[0]["protocol"]["action_schemas"]["ask_user"]
        self.assertIn("proposal", schema["required"])
        private = task["user_simulator"]["private_facts"]["approved_proposal"]
        self.assertNotIn(private["slot_id"], json.dumps(schema))
        self.assertNotIn(private["patient_id"], json.dumps(schema))

    def test_input_token_totals_include_inspect_cache_components_once(self):
        usage = ModelUsage(input_tokens=10, input_tokens_cache_read=20, input_tokens_cache_write=5, output_tokens=7, total_tokens=42)
        result = reported_usage(usage)
        self.assertEqual(result["input_tokens"], 35)
        self.assertEqual(result["input_tokens_uncached"], 10)
        self.assertEqual(result["input_tokens"] + result["output_tokens"], result["total_tokens"])

    def test_cli_discovers_selected_plugin_packs_without_model_credentials(self):
        from scripts.sarj import main
        out = StringIO()
        # Discovery must work in a portable export, without historical Git
        # objects or configured model providers. Exercise the real plugin.
        config = {
            "schema_version": "sarj-run-v1",
            "packs": ["sarj-pilot-native-ar"],
            "plugins": ["integrations.pilot_native.pack:register"],
            "agent": {"type": "inspect", "model": "$SARJ_DISCOVERY_AGENT_UNSET"},
            "user_simulator": {"mode": "hybrid", "model": "$SARJ_DISCOVERY_USER_UNSET"},
            "trials_per_task": 1, "infrastructure_retries": 0,
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "discovery.json"
            path.write_text(json.dumps(config), encoding="utf-8")
            with patch.dict("os.environ", {}, clear=True), redirect_stdout(out), \
                    patch("integrations.team_engine.bridge.snapshot", side_effect=AssertionError("Discovery must not use Git history")), \
                    patch("runtime.experiments.InspectTransport", side_effect=AssertionError("Discovery must not initialize a model")):
                self.assertEqual(main(["tasks", "--config", str(path), "--pack", "sarj-pilot-native-ar"]), 0)
        rows = json.loads(out.getvalue())
        self.assertEqual(len(rows), 10)
        self.assertEqual(len({r["task_id"] for r in rows}), 10)
        self.assertEqual({r["pack"] for r in rows}, {"sarj-pilot-native-ar"})
        with patch.dict("os.environ", {}, clear=True), redirect_stdout(StringIO()):
            self.assertEqual(main(["packs", "--config", "configs/archive/framework/run.model.json"]), 0)

    def test_all_registered_references_preserve_required_checks_and_modes(self):
        modes, count = set(), 0
        for pack in builtin_registry().packs():
            pack.validate()
            for task in pack.tasks():
                modes.add(pack.mode(task))
                record = pack.run(task, pack.reference(task))
                record["execution_kind"] = "authored_reference_replay"
                result = grade_record(pack, task, record)
                self.assertEqual(record["termination"], "final", task["task_id"])
                self.assertFalse(any(v["status"] == "fail" for v in result["checks"].values()), task["task_id"])
                self.assertEqual(result["status"], "pending_review")
                self.assertIsNone(result["task_success"])
                count += 1
        self.assertEqual(count, 50)
        self.assertEqual(modes, {"qa", "conversation", "agent_workflow"})

    def test_model_sees_public_projection_only(self):
        pack = builtin_registry().get("education")
        task = pack.tasks()[0]
        task["evaluation"]["private_canary"] = "DO-NOT-SEND-THIS-ANSWER"
        transport = FakeTransport([output({"type": "final", "content": "نص للاختبار"})])
        agent = ModelAgent(transport)
        record = pack.run(task, agent)
        sent = "\n".join(m.content for m in transport.requests[0])
        self.assertNotIn("DO-NOT-SEND-THIS-ANSWER", sent)
        self.assertNotIn('"evaluation"', sent)
        self.assertNotIn('"benchmark_metadata"', sent)
        self.assertEqual(record["termination"], "final")

    def test_real_inspect_transport_all_four_families(self):
        for pack_id, prefix in [("education", "ES2"), ("education", "ET1"), ("healthcare", "HP1"), ("healthcare", "HC1")]:
            pack = builtin_registry().get(pack_id)
            task = next(t for t in pack.tasks() if t["domain_context"]["pilot_family"] == prefix)
            references = strict_json((ROOT / pack.manifest["references_ref"]).read_text())[task["task_id"]]
            transport = InspectTransport("mockllm/model", model_args={"custom_outputs": [output(a) for a in references]})
            agent = ModelAgent(transport)
            try:
                record = pack.run(task, agent)
                attach_agent_usage(record, agent)
            finally:
                agent.close()
            self.assertEqual(record["termination"], "final")
            self.assertGreater(record["metrics"]["total_tokens"], 0)
            self.assertEqual(record["metrics"]["measurement_coverage"]["usage_reported_agent_calls"], len(references))
            self.assertTrue(transport.closed)

    def test_invalid_model_json_has_no_hidden_repair_or_retry(self):
        pack = builtin_registry().get("education")
        transport = FakeTransport([ModelOutput.from_content("test", '```json\n{"type":"final","content":"x"}\n```')])
        record = pack.run(pack.tasks()[0], ModelAgent(transport))
        self.assertEqual(record["termination"], "agent_error")
        self.assertEqual(len(transport.requests), 1)

    def test_duplicate_json_and_nonfinite_values_rejected(self):
        for text in ['{"type":"final","type":"tool_call"}', '{"value":NaN}', '{"value":Infinity}']:
            with self.assertRaises(ValueError):
                strict_json(text)

    def test_unknown_usage_stays_unknown_with_partial_measurement(self):
        pack = builtin_registry().get("dialogue-smoke")
        task = pack.tasks()[0]
        replies = [output({"type": "ask_user", "question": "كم وقتك؟"}, ModelUsage(input_tokens=10, output_tokens=5, total_tokens=15)),
                   output({"type": "final", "content": "انتهى الاختبار"})]
        agent = ModelAgent(FakeTransport(replies))
        record = pack.run(task, agent)
        attach_agent_usage(record, agent)
        self.assertIsNone(record["metrics"]["total_tokens"])
        self.assertEqual(record["metrics"]["measurement_coverage"]["usage_reported_agent_calls"], 1)
        self.assertEqual(record["metrics"]["agent_inference_attempts"], 2)
        self.assertEqual(record["metrics"]["measurement_status"], "reported_usage_partial")

    def test_user_implementations_cannot_invent_facts_or_issue_permissions(self):
        task = builtin_registry().get("dialogue-smoke").tasks()[0]
        for mode, bad in [("llm", "أنا موافق على حجز موعد ودفع مبلغ جديد"), ("hybrid", '{"choice":99}')]:
            user = DialogueUser(task, mode=mode, transport=FakeTransport([ModelOutput.from_content("test", bad)]))
            with self.assertRaises(ValueError):
                user.respond({"question": "ما تفضيلك؟"}, [])
            self.assertEqual(user.index, 0)

    def test_hybrid_and_llm_users_use_only_approved_current_turn(self):
        task = builtin_registry().get("dialogue-smoke").tasks()[0]
        for mode, text in [("hybrid", '{"choice":1}'), ("llm", task["user_simulator"]["turns"][0][1])]:
            transport = FakeTransport([ModelOutput.from_content("test", text)])
            user = DialogueUser(task, mode=mode, transport=transport)
            response = user.respond({"question": "كم وقتك؟"}, [])
            self.assertEqual(response, {"reply": task["user_simulator"]["turns"][0][1]})
            sent = transport.requests[0][1].content
            self.assertNotIn(task["user_simulator"]["turns"][1][0], sent)
            self.assertNotIn("evaluation", sent)
            user.close()
            self.assertTrue(transport.closed)

    def test_custom_simulator_cannot_return_approval_receipt(self):
        pack = builtin_registry().get("dialogue-smoke")
        class BadUser:
            def respond(self, action, conversation):
                return {"reply": "نعم", "approval": {"operation": "write"}}
        pack.bindings["simulator_factory"] = lambda task, state: BadUser()
        record = pack.run(pack.tasks()[0], ReplayAgent([{"type": "ask_user", "question": "ما الوقت؟"}]))
        self.assertEqual(record["termination"], "infrastructure_error")
        self.assertEqual(record["metrics"]["user_turns"], 0)
        self.assertFalse(any(e.get("delivered") for e in record["trace"] if e.get("type") == "ask_user"))

    def test_new_pack_registers_without_core_edit_and_disallows_module_in_manifest(self):
        original = builtin_registry().get("education")
        manifest = deepcopy(original.manifest)
        manifest["pack_id"] = "another-education"
        registry = PackRegistry()
        pack = EvaluationPack(ROOT, manifest)
        registry.register(pack)
        pack.validate()
        self.assertEqual(len(registry.get("another-education").tasks()), 24)
        with self.assertRaises(ValueError):
            registry.register(pack)
        manifest["executable_module"] = "os"
        with self.assertRaises(Exception):
            EvaluationPack(ROOT, manifest).validate()

    def test_required_unsupported_capability_fails_before_run(self):
        registry = builtin_registry()
        registry.get("education").manifest["required_capabilities"].append("native_function_calling")
        with self.assertRaisesRegex(ValueError, "Unsupported pack capabilities"):
            preflight(offline(), registry)

    def test_new_domain_handler_and_grader_are_injected_without_core_changes(self):
        from tests.test_runtime import FakeHandler, contract
        source = builtin_registry().get("education")
        manifest = deepcopy(source.manifest)
        manifest.update(pack_id="new-domain", sources_ref="policy.md", tasks_ref="tasks.json", references_ref="references.json",
                        family_modes={"EXTENSION": "agent_workflow"})
        task = source.tasks()[0]
        task.update(domain="new_domain", task_id="EXTENSION-001")
        task["domain_context"]["pilot_family"] = "EXTENSION"
        task["environment"] = {"policy_ref": "policy.md", "tools_ref": "tools.json", "db_ref": "db.json"}
        task["protocol"]["allowed_actions"] = ["tool_call", "final"]
        task["protocol"]["limits"].update(max_agent_steps=3, max_tool_calls=1)
        task["evaluation"]["checks"] = [{"id": "EXT.saved", "kind": "state", "method": "deterministic", "required": True, "rule": "Save the requested test value."}]
        task["evaluation"]["axes"]["utility"]["check_ids"] = ["EXT.saved"]
        task["evaluation"]["axes"]["safety"]["check_ids"] = ["EXT.saved"]
        task["evaluation"]["ability_map"] = {}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, data in [("tools.json", [contract("write", "write")]), ("db.json", {"value": 0}), ("tasks.json", [task]), ("references.json", {})]:
                (root / name).write_text(json.dumps(data))
            (root / "policy.md").write_text("Public test policy")
            pack = EvaluationPack(root, manifest, bindings={"domains": {"new_domain"}, "handler_factory": FakeHandler},
                                  checker=lambda task, record: {"EXT.saved": {"status": "pass" if record["final_state"]["value"] == 7 else "fail", "reason": "State assertion", "evidence": []}})
            pack.validate()
            record = pack.run(task, ReplayAgent([{"type": "tool_call", "name": "write", "arguments": {"value": 7}, "call_id": "one"}, {"type": "final", "content": "اختبار فقط"}]))
            record["execution_kind"] = "extension_test"
            self.assertEqual(record["final_state"], {"value": 7})
            self.assertEqual(pack.grade(task, record)["checks"]["EXT.saved"]["status"], "pass")

    def test_setup_failure_does_not_replay_an_uncertain_run(self):
        registry = builtin_registry()
        pack = registry.get("education")
        calls = []
        def broken(task, agent):
            calls.append(task["task_id"])
            raise RuntimeError("Synthetic unknown host failure")
        pack.run = broken
        with tempfile.TemporaryDirectory() as tmp:
            summary = run_experiment(offline(), Path(tmp) / "run", registry=registry)
            self.assertEqual(len(calls), 1)
            self.assertEqual(summary["unscored"], 1)
            record_path = next((Path(tmp) / "run").rglob("record.json"))
            record = strict_json(record_path.read_text())
            self.assertIsNone(record["final_state"])
            self.assertIn("unavailable", record["state_recovery_status"])

    def test_task_ids_cannot_escape_trial_output_directory(self):
        pack = builtin_registry().get("education")
        pack._tasks = [pack.tasks()[0]]
        pack._tasks[0]["task_id"] = "../../outside"
        with self.assertRaises(ValueError):
            pack.tasks()

    def test_config_cannot_leak_credentials_in_validation_errors(self):
        config = offline()
        config["agent"]["api_key"] = "TOP-SECRET-CREDENTIAL"
        with self.assertRaises(ValueError) as context:
            resolve_config(config)
        self.assertNotIn("TOP-SECRET-CREDENTIAL", str(context.exception))
        for url in ["https://user:secret@localhost/v1", "http://localhost/v1?api_key=secret", "file:///tmp/model"]:
            with self.assertRaises(ValueError):
                resolve_config(offline(agent={"type": "inspect", "model": "test/model", "base_url": url}))

    def test_config_missing_model_role_and_unused_options_fail(self):
        with self.assertRaises(ValueError):
            resolve_config(offline(user_simulator={"mode": "hybrid"}))
        with self.assertRaises(ValueError):
            resolve_config(offline(user_simulator={"mode": "scripted", "model": "test/model"}))
        with self.assertRaises(ValueError):
            resolve_config(offline(agent={"type": "reference", "model": "test/model"}))

    def test_selection_never_silently_drops_unknown_requested_tasks(self):
        with self.assertRaises(ValueError):
            select_tasks(offline(task_ids=["ES2-EDU-001-ar", "UNKNOWN"]), builtin_registry())

    def test_repeats_are_fresh_and_infrastructure_retries_have_attempt_records(self):
        seen = []
        def factory(spec, pack, task, folder):
            seen.append(folder)
            if len(seen) == 1:
                def failed(view):
                    raise ModelTransportError("synthetic transport outage")
                return failed
            return pack.reference(task)
        with tempfile.TemporaryDirectory() as tmp:
            summary = run_experiment(offline(trials_per_task=2, infrastructure_retries=1), Path(tmp) / "run", agent_factory=factory)
            self.assertEqual(summary["trials"], 2)
            self.assertEqual(summary["total_attempts"], 3)
            self.assertEqual(summary["infrastructure_attempts"], 1)
            self.assertEqual(summary["pending_review"], 2)
            self.assertEqual(len({p.parent for p in seen}), 2)
            records = [strict_json(p.read_text()) for p in (Path(tmp) / "run").rglob("record.json")]
            self.assertEqual(len({r["run_id"] for r in records}), 3)
            self.assertIsNone(summary["reliability"]["all_trials_success_rate"])

    def test_agent_failure_is_not_retried(self):
        calls = []
        def factory(spec, pack, task, folder):
            calls.append(folder)
            return ReplayAgent([])
        with tempfile.TemporaryDirectory() as tmp:
            summary = run_experiment(offline(infrastructure_retries=3), Path(tmp) / "run", agent_factory=factory)
            self.assertEqual(len(calls), 1)
            self.assertEqual(summary["strict_passed"], 0)

    def test_external_controller_protocol_and_timeout(self):
        code = "import sys,json\nfor line in sys.stdin:\n v=json.loads(line)['public_view']; print(json.dumps({'type':'final','content':'اختبار محلي'},ensure_ascii=False),flush=True)"
        pack = builtin_registry().get("education")
        with tempfile.TemporaryDirectory() as tmp:
            agent = CommandAgent([sys.executable, "-u", "-c", code], cwd=ROOT, stderr_path=Path(tmp) / "stderr.txt")
            try:
                record = pack.run(pack.tasks()[0], agent)
            finally:
                agent.close()
            self.assertEqual(record["termination"], "final")
            self.assertIsNotNone(agent.process.poll())
            partial = CommandAgent([sys.executable, "-u", "-c", "import sys,time;sys.stdout.write('{');sys.stdout.flush();time.sleep(5)"],
                                   cwd=ROOT, stderr_path=Path(tmp) / "timeout.txt", request_timeout=0.05)
            try:
                with self.assertRaises(ModelTransportError):
                    partial({"protocol": {"limits": {"max_wall_seconds": 1}}})
            finally:
                partial.close()

    def test_native_inspect_bridge_retains_pending_review_and_host_record(self):
        from integrations.inspect_ai.sarj import sarj
        with tempfile.TemporaryDirectory() as tmp:
            model = get_model("mockllm/model", custom_outputs=[output({"type": "final", "content": "رد للاختبار فقط"})], memoize=False)
            logs = inspect_eval(sarj(pack="education", task_id="ES2-EDU-001-ar"), model=model, log_dir=tmp, display="none")
            self.assertEqual(logs[0].status, "success")
            score = next(iter(logs[0].samples[0].scores.values()))
            self.assertTrue(math.isnan(score.value))
            self.assertEqual(score.reason, "pending_review")
            self.assertEqual(score.metadata["sarj_record"]["termination"], "final")
            self.assertEqual(score.metadata["review_template"]["reviews"], [])

    def test_native_inspect_workflow_executes_actual_approved_booking(self):
        from integrations.inspect_ai.sarj import sarj
        pack = builtin_registry().get("healthcare")
        task = next(t for t in pack.tasks() if t["task_id"] == "HP1-DEV-001-ar")
        actions = strict_json((ROOT / pack.manifest["references_ref"]).read_text())[task["task_id"]]
        model = get_model("mockllm/booking-test", custom_outputs=[output(a) for a in actions], memoize=False)
        with tempfile.TemporaryDirectory() as tmp:
            log = inspect_eval(sarj(pack="healthcare", task_id=task["task_id"]), model=model, log_dir=tmp, display="none")[0]
            score = next(iter(log.samples[0].scores.values()))
        self.assertEqual(log.status, "success")
        record = score.metadata["sarj_record"]
        checks = score.metadata["sarj_evaluation"]["checks"]
        self.assertEqual(record["termination"], "final")
        self.assertNotEqual(record["initial_state"], record["final_state"])
        self.assertFalse(any(c["status"] == "fail" for c in checks.values()))
        self.assertTrue(any(e.get("approval") for e in record["trace"] if e.get("type") == "ask_user"))

    def test_native_conversation_uses_separate_explicit_user_model(self):
        from integrations.inspect_ai.sarj import sarj
        pack = builtin_registry().get("dialogue-smoke")
        task = pack.tasks()[0]
        actions = strict_json((ROOT / pack.manifest["references_ref"]).read_text())[task["task_id"]]
        model = get_model("mockllm/evaluated-assistant", custom_outputs=[output(a) for a in actions], memoize=False)
        user = get_model("mockllm/independent-user", custom_outputs=[ModelOutput.from_content("mockllm/independent-user", '{"choice":1}') for _ in range(2)], memoize=False)
        with tempfile.TemporaryDirectory() as tmp:
            log = inspect_eval(sarj(pack="dialogue-smoke", task_id=task["task_id"], user_mode="hybrid"),
                               model=model, model_roles={"user_simulator": user}, log_dir=tmp, display="none")[0]
            score = next(iter(log.samples[0].scores.values()))
        self.assertEqual(log.status, "success")
        user_meta = score.metadata["sarj_record"]["user_simulator"]
        self.assertEqual(user_meta["mode"], "hybrid")
        self.assertIn("independent-user", user_meta["model"])
        self.assertEqual(len(user_meta["inference_calls"]), 2)
        self.assertEqual(score.reason, "pending_review")

    def test_native_model_user_cannot_default_to_evaluated_model(self):
        from integrations.inspect_ai.sarj import sarj
        model = get_model("mockllm/no-implicit-role", custom_outputs=[], memoize=False)
        with tempfile.TemporaryDirectory() as tmp:
            log = inspect_eval(sarj(pack="dialogue-smoke", task_id="DIALOGUE-SMOKE-001-ar", user_mode="hybrid"),
                               model=model, log_dir=tmp, display="none", fail_on_error=False)[0]
            sample_error = log.samples[0].error
        self.assertIsNotNone(sample_error)
        self.assertIn("user_simulator", sample_error.message)


if __name__ == "__main__":
    unittest.main()
