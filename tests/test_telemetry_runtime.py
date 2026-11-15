"""Telemetry observes the portable runner without changing its evidence or actions.

These checks use authored controls and local mock inference only. They do not
require credentials, a model server, or an external telemetry collector.
"""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from inspect_ai.model import ModelOutput, ChatCompletionChoice, ChatMessageAssistant, ModelUsage
from inspect_ai.tool import ToolCall

from runtime.adapters import ModelAgent
from runtime.experiments import run_experiment
from runtime.lifecycle import run_session
from runtime.native_tools import NativeToolAgent
from runtime.telemetry import span, telemetry_session


TELEMETRY = {"enabled": True, "service_name": "sarj-test"}
MARKERS = ("PUBLIC-REQUEST-CONTENT", "PUBLIC-POLICY-CONTENT", "ORDER-PRIVATE-440",
           "TOOL-RESPONSE-CONTENT", "USER-REPLY-CONTENT", "FINAL-RESPONSE-CONTENT")


def public_view():
    return {"agent_input": {"user_request": MARKERS[0]}, "policy": MARKERS[1],
            "tools": [{"name": "get_refund", "description": "Read the refund record",
                       "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}},
                                      "required": ["order_id"], "additionalProperties": False}}],
            "conversation": [], "protocol": {"allowed_actions": ["tool_call", "ask_user", "final"],
                "response_schema": {"type": "string"}, "limits": {"max_wall_seconds": 30}}}


class Session:
    backend_id = "telemetry-test"

    def __init__(self):
        self.actions, self.receipts, self.conversation = [], [], []
        self.termination, self.final = None, None
        self.closed = False

    def advance(self):
        return self.termination is None

    def public_view(self):
        view = public_view()
        view["conversation"] = deepcopy(self.conversation)
        return view

    def step(self, action):
        self.actions.append(deepcopy(action))
        if action["type"] == "tool_call":
            self.conversation.append({"role": "tool", "name": action["name"], "call_id": "call-1",
                                      "content": {"result": MARKERS[3]}})
        elif action["type"] == "ask_user":
            self.conversation.append({"role": "user", "content": MARKERS[4]})
        elif action["type"] == "final":
            self.termination, self.final = "final", action["content"]

    def observe_agent_call(self, receipt):
        self.receipts.append(deepcopy(receipt))

    def stop(self, status, reason, **kwargs):
        self.termination = status

    def record(self):
        return {"termination": self.termination, "final_response": self.final,
                "initial_state": {"orders": [MARKERS[2]]}, "final_state": {"orders": [MARKERS[2]]},
                "metrics": {"tool_calls": sum(a["type"] == "tool_call" for a in self.actions),
                            "user_turns": sum(a["type"] == "ask_user" for a in self.actions)}}

    def close(self):
        self.closed = True


class Transport:
    model_id = "mockllm/telemetry-control"
    generation = {}

    def __init__(self, outputs):
        self.outputs = iter(outputs)
        self.requests = []

    def generate(self, messages, timeout):
        self.requests.append({"messages": [m.model_dump(mode="json", exclude_none=True) for m in messages]})
        value = next(self.outputs)
        if isinstance(value, Exception):
            raise value
        output = ModelOutput.from_content(self.model_id, value)
        output.usage = ModelUsage(input_tokens=100, output_tokens=10, total_tokens=110)
        return output

    def generate_tools(self, messages, tools, timeout):
        self.requests.append({"messages": [m.model_dump(mode="json", exclude_none=True) for m in messages],
                              "tools": [t.model_dump(mode="json", exclude_none=True) for t in tools]})
        return next(self.outputs)

    def close(self):
        pass


def read_spans(folder):
    return [json.loads(line) for path in Path(folder).rglob("spans.jsonl")
            for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def hex_id(value):
    return value.removeprefix("0x") if isinstance(value, str) else value


def span_id(value):
    return hex_id(value["context"]["span_id"])


def trace_id(value):
    return hex_id(value["context"]["trace_id"])


def parent_id(value):
    return hex_id(value.get("parent_id"))


def comparable_requests(requests):
    # Inspect assigns a fresh internal message ID on each construction. Keep all
    # wire content, function schemas and provider tool-call IDs in this comparison.
    values = deepcopy(requests)
    for request in values:
        for message in request["messages"]:
            message.pop("id", None)
    return values


class LifecycleTelemetryTests(unittest.TestCase):
    def test_missing_optional_model_label_does_not_change_inference(self):
        class UnlabelledTransport:
            def generate(self, messages, timeout):
                return ModelOutput.from_content("control/test", '{"type":"final","content":"done"}')
        with tempfile.TemporaryDirectory() as tmp:
            for enabled in (False, True):
                agent = ModelAgent(UnlabelledTransport())
                folder = Path(tmp) / str(enabled)
                with telemetry_session({**TELEMETRY, "enabled": enabled}, folder, "missing-label"):
                    record = run_session(Session(), agent)
                self.assertEqual(record["termination"], "final")
                self.assertEqual(record["metrics"]["agent_calls"], 1)
                if enabled:
                    model = next(s for s in read_spans(folder) if s["name"] == "sarj.model")
                    self.assertNotIn("sarj.model", model["attributes"])
                    self.assertEqual(model["attributes"]["sarj.model.status"], "returned")

    def test_context_handoff_retains_actual_inputs_and_cumulative_traces(self):
        from integrations.government_engine.session_checks import valid_contexts

        new_request = "NEW-SESSION-REQUEST"

        class HandoffSession(Session):
            def __init__(self):
                super().__init__()
                self.epoch, self.contexts = 1, []
                self.conversation = [{"role": "user", "content": "OLD-SESSION-REPLY"}]

            def model_context_epoch(self):
                return self.epoch

            def public_view(self):
                view = super().public_view()
                if self.epoch == 2:
                    view["agent_input"] = {"user_request": new_request}
                if not self.contexts or self.contexts[-1]["epoch"] != self.epoch:
                    self.contexts.append({"epoch": self.epoch, "decision": len(self.actions) + 1,
                                          "public_view": deepcopy(view)})
                return view

            def step(self, action):
                self.actions.append(deepcopy(action))
                if action["type"] == "tool_call":
                    self.conversation.append({"role": "tool", "name": action["name"],
                        "call_id": action["call_id"], "content": {"result": MARKERS[3]}})
                elif action["type"] == "final" and self.epoch == 1:
                    self.epoch, self.conversation = 2, []
                else:
                    self.termination, self.final = "final", action["content"]

            def retain_agent_evidence(self, agent):
                self.evidence = {"kind": "inspect_model", "contexts": deepcopy(self.contexts)}
                for context in self.evidence["contexts"]:
                    context["model_request"] = deepcopy(agent.calls[context["decision"] - 1]["request"])

        with tempfile.TemporaryDirectory() as tmp:
            for native in (False, True):
                outcomes = []
                for enabled in (False, True):
                    with self.subTest(native=native, telemetry=enabled):
                        folder = Path(tmp) / str(native) / str(enabled)
                        if native:
                            outputs = [ModelOutput(model=Transport.model_id, choices=[ChatCompletionChoice(
                                message=ChatMessageAssistant(content="", tool_calls=[ToolCall(
                                    id="provider-call", function="get_refund",
                                    arguments={"arguments": {"order_id": MARKERS[2]}})]),
                                stop_reason="tool_calls")]),
                                ModelOutput.from_content(Transport.model_id, "OLD-SESSION-FINAL"),
                                ModelOutput.from_content(Transport.model_id, "NEW-SESSION-FINAL")]
                        else:
                            outputs = [json.dumps({"type": "tool_call", "name": "get_refund",
                                "arguments": {"order_id": MARKERS[2]}, "call_id": "call-1"}),
                                json.dumps({"type": "final", "content": "OLD-SESSION-FINAL"}),
                                json.dumps({"type": "final", "content": "NEW-SESSION-FINAL"})]
                        transport = Transport(outputs)
                        agent = (NativeToolAgent if native else ModelAgent)(transport)
                        agent.receipt_dir = folder / "inference"
                        session = HandoffSession()
                        with telemetry_session({**TELEMETRY, "enabled": enabled}, folder / "telemetry", "handoff"):
                            with span("sarj.task", {"sarj.task_id": "HANDOFF-001"}, root=True):
                                with patch.object(agent, "reset_context", wraps=agent.reset_context) as reset:
                                    record = run_session(session, agent)
                        reset.assert_called_once_with()
                        self.assertEqual(record["termination"], "final")
                        self.assertEqual(record["metrics"]["agent_calls"], 3)
                        self.assertEqual([c["attempt"] for c in agent.calls], [1, 2, 3])
                        self.assertTrue(valid_contexts(session.evidence, {"first_request": 3}, new_request))
                        self.assertTrue(session.closed)
                        actual = transport.requests[-1]
                        self.assertEqual([m["role"] for m in actual["messages"]], ["system", "user"])
                        self.assertNotIn("OLD-SESSION", json.dumps(actual))
                        self.assertNotIn(MARKERS[3], json.dumps(actual))
                        for index, call in enumerate(agent.calls, 1):
                            self.assertEqual(call["request"]["messages"], transport.requests[index - 1]["messages"])
                            self.assertEqual(call["request"]["messages"], call["request_messages"])
                            if native:
                                self.assertEqual(call["request"]["tools"], call["request_tools"])
                            durable = json.loads((agent.receipt_dir / f"call-{index:04d}" / "result.json").read_text())
                            self.assertEqual(durable["request"], call["request"])
                        spans = read_spans(folder)
                        if enabled:
                            resets = [s for s in spans if s["name"] == "sarj.session_reset"]
                            self.assertEqual(len(resets), 1)
                            self.assertEqual(resets[0]["attributes"]["sarj.session_number"], 2)
                            self.assertEqual(len({trace_id(s) for s in spans}), 1)
                            self.assertEqual(sum(s["name"] == "sarj.model" for s in spans), 3)
                            for marker in (*MARKERS, new_request, "OLD-SESSION", "NEW-SESSION-FINAL"):
                                self.assertNotIn(marker, json.dumps(spans))
                        else:
                            self.assertEqual(spans, [])
                        outcomes.append((comparable_requests(transport.requests), session.actions, record))
                self.assertEqual(outcomes[0], outcomes[1])

    def test_payload_delivery_and_actions_match_with_telemetry_on_and_off(self):
        outputs = [json.dumps({"type": "tool_call", "name": "get_refund", "arguments": {"order_id": MARKERS[2]}}),
                   json.dumps({"type": "ask_user", "question": "PUBLIC-QUESTION-CONTENT"}),
                   json.dumps({"type": "final", "content": MARKERS[5]})]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            outcomes = []
            for enabled in (False, True):
                transport = Transport(outputs)
                agent = ModelAgent(transport)
                agent.receipt_dir = root / str(enabled) / "inference"
                session = Session()
                with telemetry_session({**TELEMETRY, "enabled": enabled}, root / str(enabled) / "telemetry", "local-test"):
                    with span("sarj.task", {"sarj.task_id": "TEST-001"}, root=True):
                        record = run_session(session, agent)
                self.assertTrue(session.closed)
                self.assertEqual(record["termination"], "final")
                outcomes.append((comparable_requests(transport.requests), session.actions, record["final_response"]))
                self.assertEqual(len(session.receipts), 3)
                if enabled:
                    spans = read_spans(root / str(enabled))
                    task = next(s for s in spans if s["name"] == "sarj.task")
                    agents = [s for s in spans if s["name"] == "sarj.agent"]
                    models = [s for s in spans if s["name"] == "sarj.model"]
                    self.assertEqual(len(agents), 3)
                    self.assertEqual(len(models), 3)
                    self.assertEqual(sum(s["name"] == "sarj.tool" for s in spans), 1)
                    self.assertEqual(sum(s["name"] == "sarj.user" for s in spans), 1)
                    self.assertTrue(all(trace_id(s) == trace_id(task) for s in spans))
                    self.assertTrue(all(parent_id(s) == span_id(task) for s in agents))
                    self.assertTrue(all(parent_id(s) in {span_id(a) for a in agents} for s in models))
                    model_ids = {span_id(s) for s in models}
                    agent_ids = {span_id(s) for s in agents}
                    for index, receipt in enumerate(session.receipts, 1):
                        self.assertEqual(receipt["telemetry"]["trace_id"], trace_id(task))
                        self.assertIn(receipt["telemetry"]["span_id"], agent_ids)
                        call = agent.receipt_dir / f"call-{index:04d}"
                        request, result = [json.loads((call / name).read_text()) for name in ("request.json", "result.json")]
                        self.assertEqual(request["telemetry"], result["telemetry"])
                        self.assertIn(request["telemetry"]["span_id"], model_ids)
                        self.assertEqual(request["messages"], transport.requests[index - 1]["messages"])
                    text = "\n".join(path.read_text(encoding="utf-8") for path in
                                     (root / str(enabled) / "telemetry").rglob("*") if path.is_file())
                    for marker in (*MARKERS, "PUBLIC-QUESTION-CONTENT"):
                        self.assertNotIn(marker, text)
                else:
                    self.assertEqual(read_spans(root / str(enabled)), [])
            self.assertEqual(outcomes[0], outcomes[1])

    def test_native_tools_are_unchanged_and_still_correlate_to_model_span(self):
        expected = {"order_id": MARKERS[2]}
        output = ModelOutput(model=Transport.model_id, choices=[ChatCompletionChoice(
            message=ChatMessageAssistant(content="", tool_calls=[ToolCall(
                id="provider-call", function="get_refund", arguments={"arguments": expected})]), stop_reason="tool_calls")])
        with tempfile.TemporaryDirectory() as tmp:
            runs = []
            for enabled in (False, True):
                transport = Transport([deepcopy(output)])
                agent = NativeToolAgent(transport)
                agent.receipt_dir = Path(tmp) / str(enabled) / "inference"
                with telemetry_session({**TELEMETRY, "enabled": enabled}, Path(tmp) / str(enabled) / "telemetry", "native-test"):
                    action = agent(public_view())
                self.assertEqual(action["arguments"], expected)
                self.assertEqual(action["name"], "get_refund")
                runs.append(comparable_requests(transport.requests))
                if enabled:
                    spans = read_spans(Path(tmp) / str(enabled))
                    self.assertEqual(len([s for s in spans if s["name"] == "sarj.model"]), 1)
                    saved = json.loads((agent.receipt_dir / "call-0001/request.json").read_text())
                    self.assertEqual(saved["messages"], transport.requests[0]["messages"])
                    self.assertEqual(saved["tools"], transport.requests[0]["tools"])
                    self.assertIn("telemetry", saved)
            self.assertEqual(runs[0], runs[1])

    def test_bad_model_output_keeps_attribution_and_does_not_execute(self):
        with tempfile.TemporaryDirectory() as tmp:
            for enabled in (False, True):
                agent = ModelAgent(Transport(["PRIVATE-MALFORMED-OUTPUT"]))
                session = Session()
                with telemetry_session({**TELEMETRY, "enabled": enabled}, Path(tmp) / str(enabled), "bad-output"):
                    record = run_session(session, agent)
                self.assertEqual(record["termination"], "agent_error")
                self.assertEqual(session.actions, [])
                self.assertEqual(len(session.receipts), 1)
                spans = read_spans(Path(tmp) / str(enabled))
                self.assertNotIn("PRIVATE-MALFORMED-OUTPUT", json.dumps(spans))
                if enabled:
                    self.assertTrue(any(s["name"] == "sarj.model" and s["status"]["status_code"] == "ERROR" for s in spans))
                    decision = next(s for s in spans if s["name"] == "sarj.agent")
                    self.assertEqual(decision["attributes"]["sarj.status"], "error")
                    self.assertEqual(decision["attributes"]["sarj.failure_attribution"], "agent_protocol")

    def test_non_model_adapter_failure_is_visible_without_a_model_span(self):
        def broken_agent(view):
            raise RuntimeError("PRIVATE-ADAPTER-ERROR")
        with tempfile.TemporaryDirectory() as tmp:
            with telemetry_session(TELEMETRY, Path(tmp), "adapter-failure"):
                session = Session()
                record = run_session(session, broken_agent)
            self.assertEqual(record["termination"], "infrastructure_error")
            self.assertEqual(session.actions, [])
            spans = read_spans(tmp)
            self.assertFalse(any(s["name"] == "sarj.model" for s in spans))
            decision = next(s for s in spans if s["name"] == "sarj.agent")
            self.assertEqual(decision["attributes"]["sarj.failure_attribution"], "agent_adapter")
            self.assertNotIn("PRIVATE-ADAPTER-ERROR", json.dumps(spans))

    def test_malformed_action_metadata_never_bypasses_the_pack_validator(self):
        class RejectingSession(Session):
            def step(self, action):
                self.actions.append(deepcopy(action))
                self.termination = "agent_error"
        malformed = [{"type": [], "name": MARKERS[2]},
                     {"type": {"untrusted": MARKERS[2]}},
                     {"type": "tool_call", "name": MARKERS[2], "arguments": {}}]
        with tempfile.TemporaryDirectory() as tmp:
            for index, action in enumerate(malformed):
                with self.subTest(action=index):
                    for enabled in (False, True):
                        folder = Path(tmp) / str(index) / str(enabled)
                        session = RejectingSession()
                        agent = ModelAgent(Transport([json.dumps(action)]))
                        with telemetry_session({**TELEMETRY, "enabled": enabled}, folder, "invalid-action"):
                            record = run_session(session, agent)
                        self.assertEqual(session.actions, [action])
                        self.assertEqual(record["termination"], "agent_error")
                        self.assertEqual(record["initial_state"], record["final_state"])
                        self.assertNotIn(MARKERS[2], json.dumps(read_spans(folder)))


def reference_config():
    return {"schema_version": "sarj-run-v1", "packs": ["education"],
            "task_ids": ["ES2-EDU-001-ar", "ES2-EDU-002-ar"], "agent": {"type": "reference"},
            "trials_per_task": 1, "infrastructure_retries": 0,
            "telemetry": TELEMETRY}


class ExperimentTelemetryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        fixed = {"working_files_sha256": {"code": "same"}, "inspect_ai_version": "test", "git_revision": None}
        context = patch("runtime.experiments.provenance", return_value=fixed)
        context.start()
        self.addCleanup(context.stop)

    def test_reference_results_match_and_are_not_mislabeled_as_model_calls(self):
        records, results = [], []
        for enabled in (False, True):
            config = reference_config()
            config["task_ids"] = config["task_ids"][:1]
            config["telemetry"] = {**TELEMETRY, "enabled": enabled}
            folder = self.root / str(enabled)
            run_experiment(config, folder)
            record = json.loads(next(folder.glob("*/ES2-EDU-001-ar/trial-001/attempt-001/record.json")).read_text())
            result = json.loads(next(folder.glob("*/ES2-EDU-001-ar/trial-001/attempt-001/evaluation.json")).read_text())
            records.append({k: record[k] for k in ("termination", "final_response", "initial_state", "final_state")})
            results.append({k: result[k] for k in ("status", "task_success", "checks")})
            spans = read_spans(folder / "telemetry")
            if enabled:
                task = next(s for s in spans if s["name"] == "sarj.task")
                self.assertEqual(record["telemetry"]["trace_id"], trace_id(task))
                self.assertEqual(record["telemetry"]["span_id"], span_id(task))
                self.assertTrue(any(s["name"] == "sarj.evaluation" and parent_id(s) == span_id(task) for s in spans))
                self.assertFalse(any(s["name"] == "sarj.model" for s in spans))
                self.assertTrue(any(s["name"] == "sarj.agent" for s in spans))
            else:
                self.assertEqual(spans, [])
        self.assertEqual(records[0], records[1])
        self.assertEqual(results[0], results[1])

    def test_resume_retains_old_trace_and_only_traces_unfinished_task(self):
        folder = self.root / "resume"
        first = run_experiment(reference_config(), folder, trial_observer=lambda record, grade: "pause")
        self.assertEqual(first["trials"], 1)
        retained = next(folder.glob("*/ES2-EDU-001-ar/trial-001/attempt-001/record.json"))
        old_bytes = retained.read_bytes()
        old_spans = read_spans(folder / "telemetry")
        seen = []
        def factory(spec, pack, task, attempt):
            seen.append(task["task_id"])
            return pack.reference(task)
        result = run_experiment(reference_config(), folder, resume=True, agent_factory=factory)
        self.assertEqual(result["trials"], 2)
        self.assertEqual(seen, ["ES2-EDU-002-ar"])
        self.assertEqual(retained.read_bytes(), old_bytes)
        current = read_spans(folder / "telemetry")
        self.assertEqual(len([s for s in current if s["name"] == "sarj.task"]), 2)
        for old in old_spans:
            self.assertIn(old, current)
        before = {p: p.read_bytes() for p in (folder / "telemetry").rglob("spans.jsonl")}
        run_experiment(reference_config(), folder, resume=True, agent_factory=lambda *a: self.fail("A finished task was rerun"))
        self.assertEqual(len([s for s in read_spans(folder / "telemetry") if s["name"] == "sarj.task"]), 2)
        self.assertTrue(all(path.read_bytes() == value for path, value in before.items()))


if __name__ == "__main__":
    unittest.main()
