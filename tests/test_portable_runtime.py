"""Portable lifecycle evidence and interruption semantics, without paid calls."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from inspect_ai.model import ModelOutput, ChatCompletionChoice, ChatMessageAssistant
from inspect_ai.tool import ToolCall
from runtime.adapters import ModelAgent
from runtime.native_tools import NativeToolAgent
from runtime.lifecycle import run_session
from runtime.experiments import run_experiment


def public():
    return {"agent_input": {"user_request": "أجب"}, "policy": "قاعدة عامة", "tools": [],
            "conversation": [], "protocol": {"allowed_actions": ["final"],
            "response_schema": {"type": "string"}, "limits": {"max_wall_seconds": 30}}}


class Transport:
    model_id = "control/offline"
    generation = {}
    def __init__(self, callback): self.callback = callback
    def generate(self, messages, timeout): return self.callback(messages)
    def generate_tools(self, messages, tools, timeout): return self.callback(messages)
    def close(self): pass


class RecordingTests(unittest.TestCase):
    def test_truncated_valid_json_or_native_action_is_not_executable(self):
        from runtime.contracts import AgentBudgetExceeded
        action = '{"type":"final","content":"complete JSON but truncated response"}'
        for adapter in (ModelAgent, NativeToolAgent):
            value = ModelOutput.from_content("control/offline", action)
            value.choices[0].stop_reason = "max_tokens"
            agent = adapter(Transport(lambda messages: value))
            with self.assertRaises(AgentBudgetExceeded): agent(public())
            self.assertEqual(agent.calls[0]["status"], "budget_exhausted")
            self.assertEqual(agent.calls[0]["raw_response"], action)

    def test_provider_headers_are_removed_without_rewriting_task_content(self):
        from types import SimpleNamespace
        from runtime.receipts import ProviderReceiptSink
        transport = SimpleNamespace()
        sink = ProviderReceiptSink(transport)
        request = {"messages":[{"content":{"api_key":"literal-task-data"}}],
                   "extra_headers":{"Authorization":"PRIVATE-CREDENTIAL"},"api_key":"PRIVATE-KEY"}
        sink.on_complete(SimpleNamespace(call=SimpleNamespace(request=request,response={"answer":"ok"}),error=None))
        value = transport.provider_receipt
        self.assertNotIn("PRIVATE",json.dumps(value))
        self.assertEqual(value["request"]["messages"],request["messages"])
        self.assertIn("extra_headers",value["removed_transport_fields"]["request"])

    def test_request_is_durable_before_inference_and_output_is_unchanged(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            raw = '{"type":"final","content":"لا أعرف"}'
            def respond(messages):
                saved = json.loads((folder / "call-0001/request.json").read_text())
                self.assertEqual(saved["messages"], [m.model_dump(mode="json", exclude_none=True) for m in messages])
                return ModelOutput.from_content("control/offline", raw)
            agent = ModelAgent(Transport(respond)); agent.receipt_dir = folder
            self.assertEqual(agent(public())["content"], "لا أعرف")
            result = json.loads((folder / "call-0001/result.json").read_text())
            self.assertEqual(result["raw_response"], raw)
            self.assertEqual(result["status"], "returned")
            self.assertIsNone(result["provider_receipt"])

    def test_error_retains_input_without_provider_error_text(self):
        with tempfile.TemporaryDirectory() as temp:
            def fail(messages): raise RuntimeError("secret-provider-body")
            agent = ModelAgent(Transport(fail)); agent.receipt_dir = Path(temp)
            with self.assertRaises(RuntimeError): agent(public())
            result = (Path(temp) / "call-0001/result.json").read_text()
            self.assertNotIn("secret-provider-body", result)
            self.assertIn('"infrastructure_error"', result)

    def test_native_reset_clears_history_but_preserves_cumulative_budget_and_usage(self):
        sent = []
        def respond(messages):
            sent.append(deepcopy(messages))
            return ModelOutput.from_content("control/offline", "تم")
        agent = NativeToolAgent(Transport(respond))
        first = public(); first["conversation"] = [{"role": "user", "content": "OLD-SESSION-SECRET"}]
        agent(first); deadline = agent.deadline
        agent.reset_session({"session_number": 2})
        second = public(); second["agent_input"]["user_request"] = "NEW-REQUEST"
        agent(second)
        self.assertNotIn("OLD-SESSION-SECRET", json.dumps([m.model_dump(mode="json") for m in sent[-1]]))
        self.assertEqual([m.role for m in sent[-1]], ["system", "user"])
        self.assertEqual(agent.deadline, deadline)
        self.assertEqual(len(agent.calls), 2)

    def test_shared_loop_resets_before_next_call_and_records_actual_receipt(self):
        class Session:
            backend_id = "test"
            n = 0; reset = None; receipts = []
            def advance(self): return self.n < 2
            def public_view(self): return public()
            def step(self, action): self.n += 1; self.reset = {"session_number": 2} if self.n == 1 else None
            def consume_session_reset(self): value,self.reset=self.reset,None; return value
            def observe_agent_call(self, receipt): self.receipts.append(receipt)
            def stop(self,*a,**k): self.n=2
            def record(self): return {"termination":"final"}
            def close(self): pass
        agent = ModelAgent(Transport(lambda messages: ModelOutput.from_content("control/offline", '{"type":"final","content":"تم"}')))
        session = Session()
        with patch.object(agent, "reset_session", wraps=agent.reset_session) as reset:
            record = run_session(session, agent)
        reset.assert_called_once_with({"session_number":2})
        self.assertEqual(record["metrics"]["agent_calls"],2)
        self.assertEqual(len(session.receipts),2)
        self.assertIsNotNone(session.receipts[0]["request_messages"])

    def test_receipt_failure_preserves_actual_state_and_does_not_execute_next_action(self):
        class Session:
            backend_id = "test"
            writes = 1
            status = None
            def advance(self): return self.status is None
            def public_view(self): return public()
            def step(self, action): self.writes += 1
            def observe_agent_call(self, receipt): raise OSError("disk full")
            def stop(self, status, *args, **kwargs): self.status = status
            def record(self): return {"termination":self.status,"final_state":{"committed_writes":self.writes}}
            def close(self): pass
        record = run_session(Session(), lambda view: {"type":"final","content":"done"})
        self.assertEqual(record["termination"],"infrastructure_error")
        self.assertEqual(record["final_state"],{"committed_writes":1})

    def test_context_evidence_failure_retains_committed_state_and_prevents_scoring(self):
        class Session:
            backend_id = "test"
            status, writes, closed = None, 0, False
            def advance(self): return self.status is None
            def public_view(self): return public()
            def step(self, action): self.writes += 1; self.status = "final"
            def retain_agent_evidence(self, agent): raise OSError("private storage error")
            def stop(self, status, *args, **kwargs): self.status = status
            def record(self):
                return {"termination": self.status, "task_success": True,
                        "final_state": {"committed_writes": self.writes}}
            def close(self): self.closed = True
        session = Session()
        record = run_session(session, lambda view: {"type": "final", "content": "done"})
        self.assertEqual(record["termination"], "infrastructure_error")
        self.assertIsNone(record["task_success"])
        self.assertEqual(record["final_state"], {"committed_writes": 1})
        self.assertEqual(record["metrics"]["agent_calls"], 1)
        self.assertNotIn("private storage error", json.dumps(record))
        self.assertTrue(session.closed)


def config():
    return {"schema_version":"sarj-run-v1","packs":["education"],
            "task_ids":["ES2-EDU-001-ar","ES2-EDU-002-ar"], "agent":{"type":"reference"},
            "trials_per_task":1,"infrastructure_retries":0}


class ContinuationTests(unittest.TestCase):
    def test_retained_file_tampering_is_rejected(self):
        import hashlib
        from runtime.experiments import verify_retained_artifacts
        folder = Path(self.temp.name)
        (folder / "artifacts").mkdir()
        path = folder / "artifacts/receipt.txt"; path.write_bytes(b"original")
        record={"portable_artifacts":{"available":True,"directory":"artifacts",
            "files":{"receipt.txt":hashlib.sha256(b"original").hexdigest()}}}
        verify_retained_artifacts(record,folder)
        path.write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError,"artifact evidence changed"):
            verify_retained_artifacts(record,folder)

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name) / "run"
        self.provenance = {"working_files_sha256":{"code":"same"},"inspect_ai_version":"test","git_revision":None}
        self.patch = patch("runtime.experiments.provenance",return_value=self.provenance)
        self.patch.start(); self.addCleanup(self.patch.stop)

    def test_finished_failure_is_not_rerun_and_missing_tasks_continue(self):
        def failing(spec,pack,task,folder): return lambda view: {"type":"final","content":"wrong"}
        first=run_experiment(config(),self.folder,agent_factory=failing,trial_observer=lambda r,g:"pause")
        retained=next(self.folder.glob("*/ES2-EDU-001-ar/trial-001/attempt-001/record.json")).read_bytes()
        seen=[]
        def factory(spec,pack,task,folder): seen.append(task["task_id"]);return pack.reference(task)
        second=run_experiment(config(),self.folder,resume=True,agent_factory=factory)
        self.assertEqual(seen,["ES2-EDU-002-ar"])
        self.assertEqual(first["trials"],1);self.assertEqual(second["trials"],2)
        self.assertEqual(retained,next(self.folder.glob("*/ES2-EDU-001-ar/trial-001/attempt-001/record.json")).read_bytes())

    def test_interrupted_attempt_is_unscored_and_not_replayed(self):
        run_experiment(config(),self.folder,trial_observer=lambda r,g:"pause")
        attempt=self.folder/"education/ES2-EDU-002-ar/trial-001/attempt-001"
        attempt.mkdir(parents=True);(attempt/"inflight.json").write_text('{"state":"unknown"}')
        def forbidden(*args): raise AssertionError("interrupted trial replayed")
        summary=run_experiment(config(),self.folder,resume=True,agent_factory=forbidden)
        self.assertEqual(summary["trials"],2)
        recovered=json.loads((attempt/"interruption.json").read_text())
        self.assertIsNone(recovered["evaluation"]["task_success"])
        self.assertEqual(recovered["evaluation"]["status"],"unscored")
        recovered["evaluation"].update(status="scored", task_success=True)
        (attempt/"interruption.json").write_text(json.dumps(recovered))
        with self.assertRaisesRegex(ValueError,"interruption evidence changed"):
            run_experiment(config(),self.folder,resume=True,agent_factory=forbidden)

    def test_changed_configuration_source_or_retained_record_is_rejected(self):
        run_experiment(config(),self.folder,trial_observer=lambda r,g:"pause")
        changed=config();changed["trials_per_task"]=2
        with self.assertRaisesRegex(ValueError,"changed run configuration"):
            run_experiment(changed,self.folder,resume=True)
        self.provenance["working_files_sha256"]["code"]="different"
        with self.assertRaisesRegex(ValueError,"changed source"):
            run_experiment(config(),self.folder,resume=True)
        self.provenance["working_files_sha256"]["code"]="same"
        path=next(self.folder.glob("*/ES2-EDU-001-ar/trial-001/attempt-001/record.json"))
        value=json.loads(path.read_text());value["final_response"]="altered";path.write_text(json.dumps(value))
        with self.assertRaisesRegex(ValueError,"evidence changed"):
            run_experiment(config(),self.folder,resume=True)


if __name__ == "__main__": unittest.main()
