"""Optional OpenTelemetry metadata alongside Sarj's authoritative run records.

Private prompts, actions, user replies, database contents and exception text never
enter this module. It uses its own SDK providers, so ambient instrumentation,
exporter environment settings and sampling settings do not alter this export.
"""
from __future__ import annotations

from contextlib import contextmanager
from contextvars import ContextVar
from datetime import datetime, timezone
import importlib.util
import json
import math
from pathlib import Path
import queue
import re
import threading
import time
from urllib.parse import urlsplit
import uuid

_CURRENT = ContextVar("sarj_telemetry", default=None)
_IDENTIFIER = re.compile(r"^[A-Za-z0-9_.:/+-]{1,200}$")
_SPAN_NAMES = frozenset({"sarj.task", "sarj.agent", "sarj.model", "sarj.tool", "sarj.user",
                        "sarj.evaluation", "sarj.environment", "sarj.action", "sarj.session",
                        "sarj.session_reset", "sarj.setup", "sarj.artifacts", "sarj.cleanup"})
_TEXT_FIELDS = frozenset({"sarj.task_id", "sarj.domain", "sarj.pack_id", "sarj.execution_kind",
    "sarj.model", "sarj.tool_name", "sarj.action_type", "sarj.backend", "sarj.termination",
    "sarj.evaluation_status", "sarj.adapter", "sarj.status", "sarj.failure_attribution",
    "sarj.stop_reason", "sarj.measurement_status", "sarj.user_mode", "sarj.role", "error.type",
    "sarj.task.id", "sarj.pack.id", "sarj.agent.type", "sarj.execution.kind", "sarj.evaluation.status",
    "sarj.action.type", "sarj.tool.name", "sarj.operation.scope", "sarj.model.status", "sarj.model.stop_reason"})
_NUMBER_FIELDS = frozenset({"sarj.trial", "sarj.attempt", "sarj.agent_call", "sarj.step", "sarj.call",
    "sarj.input_tokens", "sarj.output_tokens", "sarj.total_tokens", "sarj.cost_usd",
    "sarj.tool_calls", "sarj.user_turns", "sarj.agent_calls", "sarj.model_calls",
    "sarj.session_number", "sarj.wall_seconds", "sarj.sequence", "sarj.trial.index", "sarj.attempt.index",
    "sarj.agent.call", "sarj.model.call", "sarj.model.input_tokens", "sarj.model.output_tokens",
    "sarj.model.total_tokens", "sarj.model.cost_usd"})
_BOOL_FIELDS = frozenset({"sarj.task_success", "sarj.synthetic", "sarj.engineering_control",
                         "sarj.reset", "sarj.executed", "sarj.task.success"})


def _number(value):
    return type(value) in (int, float) and math.isfinite(value) and value >= 0


def _safe_attributes(attributes):
    """Allow metadata fields, never arbitrary attributes or value containers."""
    result = {}
    for key, value in (attributes or {}).items():
        if key in _TEXT_FIELDS and isinstance(value, str) and _IDENTIFIER.fullmatch(value):
            result[key] = value
        elif key in _NUMBER_FIELDS and _number(value):
            result[key] = value
        elif key in _BOOL_FIELDS and type(value) is bool:
            result[key] = value
    return result


def validate_telemetry_config(spec):
    """Validate configuration before any paid call. Runtime export errors fail open."""
    if spec is None:
        return
    if not isinstance(spec, dict) or set(spec) - {"enabled", "service_name", "otlp_endpoint"}:
        raise ValueError("Invalid telemetry configuration")
    if type(spec.get("enabled", False)) is not bool:
        raise ValueError("telemetry.enabled must be a boolean")
    service = spec.get("service_name", "sarj-runner")
    if not isinstance(service, str) or not re.fullmatch(r"[A-Za-z0-9_.-]{1,80}", service):
        raise ValueError("Telemetry service_name must be a short identifier")
    endpoint = spec.get("otlp_endpoint")
    if endpoint is not None:
        if not isinstance(endpoint, str):
            raise ValueError("Telemetry OTLP endpoint must be an HTTP(S) URL")
        try:
            url = urlsplit(endpoint)
            _ = url.port
        except ValueError:
            raise ValueError("Invalid telemetry OTLP endpoint") from None
        if (url.scheme not in {"http", "https"} or not url.hostname or url.username is not None
                or url.password is not None or url.query or url.fragment
                or any(character.isspace() for character in endpoint)):
            raise ValueError("Telemetry endpoint must be HTTP(S), without credentials, query or fragment")
        if not spec.get("enabled", False):
            raise ValueError("An OTLP endpoint requires enabled telemetry")
    if spec.get("enabled", False):
        modules = ["opentelemetry.sdk.trace", "opentelemetry.sdk.metrics"]
        if endpoint:
            modules.append("opentelemetry.exporter.otlp.proto.common.trace_encoder")
        try:
            ready = all(importlib.util.find_spec(name) is not None for name in modules)
        except (ImportError, ModuleNotFoundError, ValueError):
            ready = False
        if not ready:
            raise ValueError("OpenTelemetry dependencies are missing; install the locked project environment")


class _NoSpan:
    def set_attributes(self, attributes):
        pass

    def correlation(self):
        return {}


class _SafeSpan:
    def __init__(self, raw, owner):
        self.raw, self.owner = raw, owner

    def set_attributes(self, attributes):
        try:
            self.raw.set_attributes(_safe_attributes(attributes))
        except Exception as exc:
            self.owner._fault("span_attributes", exc)

    def correlation(self):
        try:
            context = self.raw.get_span_context()
            if context.is_valid:
                return {"trace_id": f"{context.trace_id:032x}", "span_id": f"{context.span_id:016x}"}
        except Exception as exc:
            self.owner._fault("span_context", exc)
        return {}


class _Disabled:
    def record_trial(self, record, evaluation):
        pass

    def summary(self):
        return {"enabled": False, "status": "disabled", "span_count": 0}

    def close(self):
        pass


class _Collector:
    def __init__(self, spec, output_dir, experiment_id):
        self.spec = dict(spec)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
        self.directory = Path(output_dir) / (stamp + "-" + uuid.uuid4().hex[:12])
        self._faults = {}
        self._lock = threading.RLock()
        self._closed = False
        self._span_count = 0
        self._trial_count = 0
        self._remote = None
        self._provider = self._meter_provider = self._reader = self._tracer = None
        self._counters = {}
        self._coverage = None
        self._duration = None
        try:
            self.directory.mkdir(parents=True, exist_ok=False)
            self._build(spec, experiment_id)
        except Exception as exc:
            self._fault("initialization", exc)
        self._save_status()

    def _fault(self, stage, error):
        name = type(error).__name__ if isinstance(error, BaseException) else str(error)
        name = name if re.fullmatch(r"[A-Za-z0-9_.]{1,100}", name) else "TelemetryError"
        with self._lock:
            key = (stage, name)
            self._faults[key] = self._faults.get(key, 0) + 1

    def _build(self, spec, experiment_id):
        from opentelemetry.sdk.resources import Resource
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.sampling import ALWAYS_ON
        from opentelemetry.sdk.trace.export import SimpleSpanProcessor, SpanExporter, SpanExportResult
        from opentelemetry.sdk.metrics import MeterProvider
        from opentelemetry.sdk.metrics.export import InMemoryMetricReader
        owner = self

        class LocalExporter(SpanExporter):
            def export(self, spans):
                try:
                    with owner._lock:
                        with (owner.directory / "spans.jsonl").open("a", encoding="utf-8") as stream:
                            for item in spans:
                                # ReadableSpan.to_json() contains SDK metadata only;
                                # all caller attributes passed the whitelist first.
                                stream.write(json.dumps(json.loads(item.to_json()), ensure_ascii=False, allow_nan=False) + "\n")
                                owner._span_count += 1
                            stream.flush()
                    return SpanExportResult.SUCCESS
                except Exception as exc:
                    owner._fault("local_export", exc)
                    return SpanExportResult.FAILURE

            def shutdown(self):
                pass

        resource_attrs = {"service.name": spec.get("service_name", "sarj-runner"),
                          "service.version": "sarj-telemetry-v1"}
        if isinstance(experiment_id, str) and _IDENTIFIER.fullmatch(experiment_id):
            resource_attrs["sarj.experiment_id"] = experiment_id
        # Construct directly: Resource.create() would merge environment detectors.
        resource = Resource(resource_attrs)
        self._provider = TracerProvider(resource=resource, sampler=ALWAYS_ON, shutdown_on_exit=False)
        self._provider.add_span_processor(SimpleSpanProcessor(LocalExporter()))
        if spec.get("otlp_endpoint"):
            self._remote = _RemoteExporter(spec["otlp_endpoint"], self)
            self._provider.add_span_processor(SimpleSpanProcessor(self._remote))
        self._tracer = self._provider.get_tracer("sarj.runtime", "1")
        self._reader = InMemoryMetricReader()
        self._meter_provider = MeterProvider(resource=resource, metric_readers=[self._reader], shutdown_on_exit=False)
        meter = self._meter_provider.get_meter("sarj.runtime", "1")
        units = {"task.attempts": "{attempt}", "agent.calls": "{call}", "model.calls": "{call}",
                 "tool.calls": "{call}", "user.turns": "{turn}", "tokens.input": "{token}",
                 "tokens.output": "{token}", "tokens.total": "{token}", "cost": "USD"}
        self._counters = {name: meter.create_counter("sarj." + name, unit=unit) for name, unit in units.items()}
        self._coverage = meter.create_counter("sarj.measurements", unit="{measurement}")
        self._duration = meter.create_histogram("sarj.task.duration", unit="s")

    def record_trial(self, record, evaluation):
        """Aggregate only finite, explicitly reported counters; no inferred costs."""
        try:
            if self._closed or not self._counters:
                return
            task = record.get("task_snapshot", {})
            attrs = _safe_attributes({"sarj.domain": task.get("domain", record.get("domain")),
                "sarj.execution_kind": record.get("execution_kind"),
                "sarj.termination": record.get("termination"),
                "sarj.evaluation_status": evaluation.get("status")})
            self._counters["task.attempts"].add(1, attrs)
            self._trial_count += 1
            metrics = record.get("metrics", {})
            mapping = {"agent_calls": "agent.calls", "agent_inference_attempts": "model.calls",
                "tool_calls": "tool.calls", "user_turns": "user.turns", "input_tokens": "tokens.input",
                "output_tokens": "tokens.output", "total_tokens": "tokens.total", "cost_usd": "cost"}
            for field, name in mapping.items():
                value = metrics.get(field)
                known = _number(value)
                self._coverage.add(1, {**attrs, "sarj.measurement": field, "sarj.known": known})
                if known:
                    self._counters[name].add(value, attrs)
            if _number(metrics.get("wall_seconds")):
                self._duration.record(metrics["wall_seconds"], attrs)
        except Exception as exc:
            self._fault("metrics", exc)

    def summary(self):
        with self._lock:
            value = {"enabled": True, "status": "degraded" if self._faults else "ok",
                "directory": str(self.directory), "span_count": self._span_count,
                "trial_count": self._trial_count, "closed": self._closed,
                "local_export": True, "remote_export": self._remote is not None,
                "content_capture": False,
                "errors": [{"stage": stage, "type": name, "count": count}
                           for (stage, name), count in sorted(self._faults.items())]}
            if self._remote is not None:
                value["remote"] = self._remote.summary()
            return value

    def _write_json(self, name, value):
        temporary = self.directory / (name + ".tmp")
        temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        temporary.replace(self.directory / name)

    def _save_status(self):
        try:
            self._write_json("status.json", self.summary())
        except Exception as exc:
            self._fault("status_write", exc)

    def close(self):
        if self._closed:
            return
        try:
            if self._reader is not None:
                data = self._reader.get_metrics_data()
                self._write_json("metrics.json", json.loads(data.to_json()) if data is not None else {"resource_metrics": []})
        except Exception as exc:
            self._fault("metrics_export", exc)
        for name, provider in (("tracer_shutdown", self._provider), ("meter_shutdown", self._meter_provider)):
            if provider is not None:
                try:
                    provider.shutdown()
                except Exception as exc:
                    self._fault(name, exc)
        self._closed = True
        self._save_status()


class _RemoteExporter:
    """Bounded best-effort OTLP/HTTP traces; exporter delays are off the agent path.

    The official OpenTelemetry encoder creates the protobuf. A dedicated session
    disables ambient proxy, netrc and authorization configuration. There are no
    redirects or automatic retries, and no environment variable enables export.
    """
    def __init__(self, endpoint, owner):
        self.endpoint, self.owner = endpoint, owner
        self._queue = queue.Queue(maxsize=2048)
        self._stop = threading.Event()
        self._delivered = self._dropped = self._failed = 0
        self._thread = threading.Thread(target=self._worker, name="sarj-otlp-export", daemon=True)
        self._thread.start()

    def export(self, spans):
        from opentelemetry.sdk.trace.export import SpanExportResult
        try:
            self._queue.put_nowait(tuple(spans))
            return SpanExportResult.SUCCESS
        except queue.Full:
            self._dropped += len(spans)
            self.owner._fault("remote_queue", "QueueFull")
            return SpanExportResult.FAILURE

    def _worker(self):
        import requests
        from opentelemetry.exporter.otlp.proto.common.trace_encoder import encode_spans
        session = requests.Session()
        session.trust_env = False
        try:
            while not self._stop.is_set() or not self._queue.empty():
                try:
                    batch = list(self._queue.get(timeout=0.1))
                except queue.Empty:
                    continue
                while len(batch) < 128:
                    try:
                        batch.extend(self._queue.get_nowait())
                    except queue.Empty:
                        break
                try:
                    payload = encode_spans(batch).SerializeToString()
                    response = session.post(self.endpoint, data=payload, headers={"Content-Type": "application/x-protobuf"},
                                            timeout=(1.0, 1.0), allow_redirects=False)
                    try:
                        if 200 <= response.status_code < 300:
                            from opentelemetry.proto.collector.trace.v1.trace_service_pb2 import ExportTraceServiceResponse
                            result = ExportTraceServiceResponse()
                            body = getattr(response, "content", b"")
                            if len(body) > 65536:
                                raise ValueError("OTLP response exceeds the metadata limit")
                            result.ParseFromString(body)
                            rejected = result.partial_success.rejected_spans
                            if rejected < 0 or rejected > len(batch):
                                raise ValueError("Invalid OTLP rejected span count")
                            self._delivered += len(batch) - rejected
                            self._failed += rejected
                            if rejected:
                                self.owner._fault("remote_export", "RejectedSpans")
                            elif result.partial_success.error_message:
                                # Collector prose can contain content/credentials.
                                self.owner._fault("remote_export", "PartialSuccessWarning")
                        else:
                            self._failed += len(batch)
                            self.owner._fault("remote_export", "HTTPFailure")
                    finally:
                        response.close()
                except Exception as exc:
                    self._failed += len(batch)
                    self.owner._fault("remote_export", exc)
                if self._stop.is_set():
                    break
        finally:
            while True:
                try:
                    self._dropped += len(self._queue.get_nowait())
                except queue.Empty:
                    break
            if self._dropped:
                self.owner._fault("remote_shutdown", "UndeliveredSpans")
            session.close()

    def shutdown(self):
        # Flush after the benchmark, with a fixed wait ceiling even if DNS stalls.
        deadline = time.monotonic() + 2.0
        while not self._queue.empty() and time.monotonic() < deadline:
            time.sleep(0.01)
        self._stop.set()
        self._thread.join(timeout=max(0.0, 2.5 - (time.monotonic() - (deadline - 2.0))))
        if self._thread.is_alive():
            self.owner._fault("remote_shutdown", "Timeout")

    def force_flush(self, timeout_millis=30000):
        return self._queue.empty()

    def summary(self):
        return {"delivered_spans": self._delivered, "failed_spans": self._failed,
                "dropped_spans": self._dropped, "pending_batches": self._queue.qsize()}


@contextmanager
def telemetry_session(spec, output_dir, experiment_id):
    """One export folder per invocation, including resumed experiments."""
    validate_telemetry_config(spec)
    collector = _Collector(spec, output_dir, experiment_id) if spec and spec.get("enabled") else _Disabled()
    token = _CURRENT.set(collector)
    try:
        yield collector
    finally:
        _CURRENT.reset(token)
        collector.close()


@contextmanager
def span(name, attributes=None, root=False):
    """Nested spans are optional; execution exceptions retain their exact behavior."""
    owner = _CURRENT.get()
    if not isinstance(owner, _Collector) or owner._tracer is None:
        yield _NoSpan()
        return
    raw, attached = None, None
    safe = _NoSpan()
    try:
        from opentelemetry import trace, context
        from opentelemetry.context import Context
        raw = owner._tracer.start_span(name if name in _SPAN_NAMES else "sarj.action",
                                      context=Context() if root else None,
                                      attributes=_safe_attributes(attributes))
        safe = _SafeSpan(raw, owner)
        attached = context.attach(trace.set_span_in_context(raw))
    except Exception as exc:
        owner._fault("span_start", exc)
    try:
        yield safe
    except BaseException as exc:
        if raw is not None:
            try:
                from opentelemetry.trace import Status, StatusCode
                raw.set_attribute("error.type", type(exc).__name__)
                raw.set_status(Status(StatusCode.ERROR))
            except Exception as telemetry_error:
                owner._fault("span_error", telemetry_error)
        raise
    finally:
        try:
            if attached is not None:
                from opentelemetry import context
                context.detach(attached)
            if raw is not None:
                raw.end()
        except Exception as exc:
            owner._fault("span_end", exc)
