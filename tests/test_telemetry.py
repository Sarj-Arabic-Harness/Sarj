"""Real SDK telemetry checks; no paid model calls or benchmark score changes."""
from copy import deepcopy
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, HTTPServer
import threading
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from runtime import telemetry
from runtime.telemetry import span, telemetry_session, validate_telemetry_config


def spans(folder):
    path = Path(folder) / "spans.jsonl"
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []


def metrics(folder):
    data = json.loads((Path(folder) / "metrics.json").read_text())
    return {metric["name"]: metric for resource in data["resource_metrics"]
            for scope in resource["scope_metrics"] for metric in scope["metrics"]}


@contextmanager
def collector_server(status=200, rejected=0):
    from opentelemetry.proto.collector.trace.v1.trace_service_pb2 import ExportTraceServiceRequest, ExportTraceServiceResponse
    captured = []
    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            message = ExportTraceServiceRequest()
            message.ParseFromString(self.rfile.read(int(self.headers["Content-Length"])))
            captured.append({"path": self.path, "headers": dict(self.headers), "message": message})
            response = ExportTraceServiceResponse()
            if rejected:
                response.partial_success.rejected_spans = rejected
                response.partial_success.error_message = "PRIVATE-COLLECTOR-ERROR"
            body = response.SerializeToString() if status == 200 else b"PRIVATE-HTTP-ERROR"
            self.send_response(status)
            self.send_header("Content-Type", "application/x-protobuf")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        def log_message(self, *args):
            pass
    server = HTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield "http://127.0.0.1:%d/v1/traces" % server.server_port, captured
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)


class TelemetryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)
        self.spec = {"enabled": True, "service_name": "sarj-test"}

    def test_sdk_parentage_correlations_and_independent_task_roots(self):
        with telemetry_session(self.spec, self.folder, "test-experiment") as collector:
            with span("sarj.task", {"sarj.task.id": "COM-001"}, root=True) as task:
                with span("sarj.model", {"sarj.model": "provider/model"}) as model:
                    task_ids, model_ids = task.correlation(), model.correlation()
            with span("sarj.task", root=True) as second:
                second_ids = second.correlation()
        saved = spans(collector.directory)
        self.assertEqual(len(saved), 3)
        model_saved = next(item for item in saved if item["name"] == "sarj.model")
        self.assertEqual(model_saved["parent_id"], "0x" + task_ids["span_id"])
        self.assertEqual(model_saved["context"]["trace_id"], "0x" + task_ids["trace_id"])
        self.assertEqual(task_ids["trace_id"], model_ids["trace_id"])
        self.assertNotEqual(task_ids["trace_id"], second_ids["trace_id"])
        self.assertEqual(collector.summary()["status"], "ok")
        self.assertTrue(collector.summary()["closed"])

    def test_privacy_whitelist_and_exception_body_are_not_exported(self):
        secrets = ["PROMPT_SECRET", "REPLY_SECRET", "ARGUMENT_SECRET", "STATE_SECRET", "KEY_SECRET"]
        with telemetry_session(self.spec, self.folder, "experiment") as collector:
            with self.assertRaisesRegex(RuntimeError, "KEY_SECRET"):
                with span("sarj.model", {"messages": secrets[0], "response": secrets[1],
                    "arguments": {"private": secrets[2]}, "state": secrets[3],
                    "sarj.model": "safe/model", "sarj.input_tokens": 5,
                    "sarj.task.id": {"secret": secrets[4]}}) as current:
                    current.set_attributes({"sarj.output_tokens": 2, "api_key": secrets[4]})
                    raise RuntimeError(secrets[4])
        content = "\n".join(path.read_text() for path in collector.directory.iterdir() if path.is_file())
        for secret in secrets:
            self.assertNotIn(secret, content)
        saved = spans(collector.directory)[0]
        self.assertEqual(saved["attributes"]["error.type"], "RuntimeError")
        self.assertEqual(saved["status"]["status_code"], "ERROR")
        self.assertEqual(saved["events"], [])
        self.assertEqual(saved["attributes"]["sarj.output_tokens"], 2)

    def test_disabled_emits_nothing_and_propagates_body_exception(self):
        output = self.folder / "unused"
        with telemetry_session({"enabled": False}, output, "test") as collector:
            with self.assertRaisesRegex(ValueError, "body stays"):
                with span("sarj.task") as current:
                    self.assertEqual(current.correlation(), {})
                    raise ValueError("body stays")
            collector.record_trial({}, {})
        self.assertEqual(collector.summary()["status"], "disabled")
        self.assertFalse(output.exists())

    def test_nested_sessions_restore_context(self):
        with telemetry_session(self.spec, self.folder, "outer") as outer:
            with span("sarj.task", root=True) as task:
                outer_trace = task.correlation()["trace_id"]
                with telemetry_session(self.spec, self.folder, "inner") as inner:
                    with span("sarj.task", root=True): pass
                with span("sarj.agent"): pass
        outer_spans, inner_spans = spans(outer.directory), spans(inner.directory)
        self.assertEqual(len(outer_spans), 2)
        self.assertEqual(len(inner_spans), 1)
        self.assertEqual(outer_spans[0]["context"]["trace_id"], "0x" + outer_trace)
        self.assertNotEqual(inner_spans[0]["context"]["trace_id"], "0x" + outer_trace)

    def test_resume_invocations_preserve_old_exports(self):
        with telemetry_session(self.spec, self.folder, "same-experiment") as first:
            with span("sarj.task", root=True): pass
        old = (first.directory / "spans.jsonl").read_bytes()
        with telemetry_session(self.spec, self.folder, "same-experiment") as second:
            with span("sarj.task", root=True): pass
        self.assertNotEqual(first.directory, second.directory)
        self.assertEqual((first.directory / "spans.jsonl").read_bytes(), old)

    def test_local_export_failure_is_nonfatal_and_sanitized(self):
        original_open = Path.open
        def fail_jsonl(path, *args, **kwargs):
            if path.name == "spans.jsonl":
                raise OSError("PRIVATE-DISK-PATH")
            return original_open(path, *args, **kwargs)
        with telemetry_session(self.spec, self.folder, "test") as collector:
            with patch.object(Path, "open", fail_jsonl):
                with span("sarj.task", root=True):
                    action = {"type": "final", "content": "unchanged"}
            self.assertEqual(action["content"], "unchanged")
        self.assertEqual(collector.summary()["status"], "degraded")
        self.assertNotIn("PRIVATE-DISK-PATH", json.dumps(collector.summary()))
        self.assertEqual(collector.summary()["errors"][0]["type"], "OSError")

    def test_directory_failure_is_nonfatal(self):
        invalid = self.folder / "file"
        invalid.write_text("already a file")
        with telemetry_session(self.spec, invalid, "test") as collector:
            with span("sarj.task") as current:
                self.assertEqual(current.correlation(), {})
        self.assertEqual(collector.summary()["status"], "degraded")

    def test_known_metrics_preserve_missing_usage_and_do_not_mutate_record(self):
        record = {"termination": "final", "execution_kind": "engineering_control",
            "task_snapshot": {"domain": "commercial"},
            "metrics": {"agent_calls": 4, "agent_inference_attempts": 0, "tool_calls": 2,
                        "user_turns": 1, "input_tokens": None, "output_tokens": None,
                        "total_tokens": None, "cost_usd": None, "wall_seconds": 0.1}}
        before = deepcopy(record)
        with telemetry_session(self.spec, self.folder, "test") as collector:
            collector.record_trial(record, {"status": "pending_review"})
        data = metrics(collector.directory)
        self.assertEqual(data["sarj.model.calls"]["data"]["data_points"][0]["value"], 0)
        self.assertEqual(data["sarj.tool.calls"]["data"]["data_points"][0]["value"], 2)
        self.assertNotIn("sarj.cost", data)
        self.assertNotIn("sarj.tokens.total", data)
        self.assertEqual(record, before)
        unknown = [point for point in data["sarj.measurements"]["data"]["data_points"]
                   if point["attributes"]["sarj.measurement"] == "cost_usd"]
        self.assertEqual(unknown[0]["attributes"]["sarj.known"], False)

    def test_known_usage_cost_aggregates_only_finite_numbers(self):
        with telemetry_session(self.spec, self.folder, "test") as collector:
            collector.record_trial({"metrics": {"input_tokens": 3, "output_tokens": 2, "total_tokens": 5,
                "cost_usd": 0.005, "tool_calls": float("nan"), "user_turns": True}}, {})
        data = metrics(collector.directory)
        self.assertEqual(data["sarj.tokens.total"]["data"]["data_points"][0]["value"], 5)
        self.assertEqual(data["sarj.cost"]["data"]["data_points"][0]["value"], .005)
        self.assertNotIn("sarj.tool.calls", data)
        self.assertNotIn("sarj.user.turns", data)

    def test_global_provider_and_ambient_export_settings_unchanged(self):
        from opentelemetry import trace
        provider = trace.get_tracer_provider()
        with patch.dict("os.environ", {"OTEL_EXPORTER_OTLP_ENDPOINT": "http://unwanted.example",
                "OTEL_RESOURCE_ATTRIBUTES": "secret=AMBIENT-SECRET", "OTEL_TRACES_SAMPLER": "always_off"}):
            with telemetry_session(self.spec, self.folder, "test") as collector:
                with span("sarj.task", root=True): pass
        self.assertIs(trace.get_tracer_provider(), provider)
        self.assertFalse(collector.summary()["remote_export"])
        saved = spans(collector.directory)
        self.assertEqual(len(saved), 1)
        self.assertNotIn("AMBIENT-SECRET", json.dumps(saved))

    def test_bad_config_rejected_before_calls(self):
        bad = [{"enabled": "true"}, {"enabled": True, "service_name": "name with spaces"},
               {"enabled": True, "headers": {"Authorization": "secret"}},
               {"enabled": True, "otlp_endpoint": "https://user:secret@example.com/v1/traces"},
               {"enabled": True, "otlp_endpoint": "https://example.com/v1/traces?token=secret"},
               {"enabled": True, "otlp_endpoint": "https://example.com/#secret"},
               {"enabled": False, "otlp_endpoint": "http://localhost:4318/v1/traces"}]
        for spec in bad:
            with self.subTest(spec=spec), self.assertRaises(ValueError):
                validate_telemetry_config(spec)

    def test_missing_sdk_is_clear_preflight_error(self):
        with patch("runtime.telemetry.importlib.util.find_spec", return_value=None):
            with self.assertRaisesRegex(ValueError, "dependencies are missing"):
                validate_telemetry_config(self.spec)

    def test_remote_outage_preserves_local_trace(self):
        with patch("requests.Session.post", side_effect=RuntimeError("PRIVATE-NETWORK-DETAIL")):
            with telemetry_session({**self.spec, "otlp_endpoint": "http://collector.invalid/v1/traces"},
                                   self.folder, "test") as collector:
                with span("sarj.task", root=True): pass
        self.assertEqual(len(spans(collector.directory)), 1)
        self.assertEqual(collector.summary()["status"], "degraded")
        self.assertEqual(collector.summary()["remote"]["failed_spans"], 1)
        self.assertNotIn("PRIVATE-NETWORK-DETAIL", json.dumps(collector.summary()))

    def test_remote_uses_otlp_protobuf_without_ambient_credentials(self):
        from opentelemetry.proto.collector.trace.v1.trace_service_pb2 import ExportTraceServiceRequest
        class Response:
            status_code = 200
            def close(self): pass
        captures = []
        def post(session, endpoint, **kwargs):
            self.assertFalse(session.trust_env)
            self.assertEqual(kwargs["headers"], {"Content-Type": "application/x-protobuf"})
            self.assertFalse(kwargs["allow_redirects"])
            message = ExportTraceServiceRequest()
            message.ParseFromString(kwargs["data"])
            captures.append((endpoint, message))
            return Response()
        with patch("requests.Session.post", post), patch.dict("os.environ", {
                "OTEL_EXPORTER_OTLP_HEADERS": "Authorization=PRIVATE-TOKEN"}):
            with telemetry_session({**self.spec, "otlp_endpoint": "http://collector.invalid/v1/traces"},
                                   self.folder, "test") as collector:
                with span("sarj.task", {"sarj.task.id": "COM-001"}, root=True): pass
        self.assertEqual(len(captures), 1)
        self.assertEqual(captures[0][0], "http://collector.invalid/v1/traces")
        self.assertEqual(captures[0][1].resource_spans[0].scope_spans[0].spans[0].name, "sarj.task")
        self.assertEqual(collector.summary()["remote"]["delivered_spans"], 1)
        self.assertEqual(collector.summary()["status"], "ok")


    def test_real_local_otlp_http_receives_protobuf_without_auth(self):
        with collector_server() as (endpoint, captured), patch.dict("os.environ", {
                "OTEL_EXPORTER_OTLP_HEADERS": "Authorization=PRIVATE-TOKEN",
                "HTTP_PROXY": "http://proxy.invalid:8080", "HTTPS_PROXY": "http://proxy.invalid:8080"}):
            with telemetry_session({**self.spec, "otlp_endpoint": endpoint}, self.folder, "test") as collector:
                with span("sarj.task", {"sarj.task.id": "COM-001"}, root=True) as task:
                    task_ids = task.correlation()
        self.assertEqual(len(captured), 1)
        self.assertEqual(captured[0]["path"], "/v1/traces")
        self.assertNotIn("Authorization", captured[0]["headers"])
        self.assertNotIn("PRIVATE-TOKEN", json.dumps(captured[0]["headers"]))
        saved = captured[0]["message"].resource_spans[0].scope_spans[0].spans[0]
        self.assertEqual(saved.trace_id.hex(), task_ids["trace_id"])
        self.assertEqual(collector.summary()["remote"]["delivered_spans"], 1)
        self.assertEqual(len(spans(collector.directory)), 1)

    def test_real_otlp_partial_rejection_is_not_reported_as_delivered(self):
        with collector_server(rejected=1) as (endpoint, captured):
            with telemetry_session({**self.spec, "otlp_endpoint": endpoint}, self.folder, "test") as collector:
                with span("sarj.task", root=True): pass
        self.assertEqual(len(captured), 1)
        self.assertEqual(collector.summary()["remote"]["delivered_spans"], 0)
        self.assertEqual(collector.summary()["remote"]["failed_spans"], 1)
        self.assertEqual(collector.summary()["status"], "degraded")
        self.assertNotIn("PRIVATE-COLLECTOR-ERROR", json.dumps(collector.summary()))
        self.assertEqual(len(spans(collector.directory)), 1)

    def test_real_otlp_http_failure_keeps_local_spans_without_body(self):
        with collector_server(status=503) as (endpoint, captured):
            with telemetry_session({**self.spec, "otlp_endpoint": endpoint}, self.folder, "test") as collector:
                with span("sarj.task", root=True): pass
        self.assertEqual(len(captured), 1)  # No automatic retries.
        self.assertEqual(collector.summary()["remote"]["failed_spans"], 1)
        self.assertEqual(len(spans(collector.directory)), 1)
        self.assertNotIn("PRIVATE-HTTP-ERROR", json.dumps(collector.summary()))


if __name__ == "__main__":
    unittest.main()
