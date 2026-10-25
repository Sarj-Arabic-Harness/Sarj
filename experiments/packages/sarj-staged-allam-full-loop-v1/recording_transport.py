"""Single-attempt, private recording transport for the OpenAI interpreter.

Only request/response bodies and an allowlist of transport metadata are saved.
Authorization headers, other headers, environment variables and provider error
messages are never copied into metadata or exception text. Raw response bodies
are evidence files and are not printed or parsed by this module.
"""
from datetime import datetime, timezone
from http.client import HTTPException
import json
import math
from pathlib import Path
import re
import time
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

from runtime.semantic_interpreter import MAX_REQUEST_BYTES, MAX_RESPONSE_BYTES, RESPONSES_URL
from runtime.types import SimulatorError


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf-8")


class RecordedResponseReader:
    """Callable replacement for _read_response, with exactly one attempt.

    Each interpretation needs a fresh instance and output directory. An opener
    can be injected for offline tests; production uses a no-proxy/no-redirect
    urllib opener. A single overflow-detection byte may be read beyond the body
    cap, matching the vendored reader; retained bytes never exceed that cap.
    """

    def __init__(self, output_dir, opener=None):
        self.output_dir = Path(output_dir)
        self._opener = opener
        self._used = False

    def __call__(self, request, timeout_seconds):
        if self._used:
            raise SimulatorError("Interpreter recording attempt cannot be reused")
        self._used = True
        try:
            self.output_dir.mkdir(parents=True, exist_ok=True)
            # Exclusive claiming prevents two instances from reusing a folder.
            with (self.output_dir / ".attempt.lock").open("x", encoding="utf-8") as lock:
                lock.write("Single interpreter request attempt; do not reuse.\n")
            for name in ("request.json", "response.raw.json", "transport.json", "error.json"):
                if (self.output_dir / name).exists():
                    raise SimulatorError("Interpreter recording directory contains existing evidence")
        except SimulatorError:
            raise
        except (FileExistsError, OSError):
            raise SimulatorError("Interpreter recording directory is unavailable or already used") from None

        started = time.monotonic()
        metadata = {
            "url": RESPONSES_URL, "method": "POST",
            "started_at": datetime.now(timezone.utc).isoformat(),
            "automatic_retries": 0, "proxies_enabled": False, "redirects_enabled": False,
            "status": "started", "http_status": None, "request_id": None,
            "request_bytes": 0, "response_bytes": 0, "observed_response_bytes": 0,
            "response_complete": False,
        }
        response = None
        outgoing_http_error = None

        def fail(status, message, exception):
            metadata["status"] = status
            _write_json(self.output_dir / "error.json", {"status": status, "message": message})
            return exception

        try:
            if (not isinstance(request, Request) or request.full_url != RESPONSES_URL
                    or request.get_method() != "POST" or request.type != "https"
                    or request.host != "api.openai.com" or request.selector != "/v1/responses"
                    or request.has_proxy()
                    or request.get_header("Host", "api.openai.com") != "api.openai.com"):
                raise fail("invalid_request", "Interpreter transport accepts only the fixed HTTPS Responses endpoint",
                           SimulatorError("Interpreter transport accepts only the fixed HTTPS Responses endpoint"))
            if type(request.data) is not bytes or len(request.data) > MAX_REQUEST_BYTES:
                raise fail("invalid_request", "Interpreter request body is invalid or exceeds its size limit",
                           SimulatorError("Interpreter request body is invalid or exceeds its size limit"))
            if (type(timeout_seconds) not in (int, float) or not math.isfinite(timeout_seconds)
                    or not 1 <= timeout_seconds <= 300):
                raise fail("invalid_request", "Interpreter timeout must be between 1 and 300 seconds",
                           SimulatorError("Interpreter timeout must be between 1 and 300 seconds"))

            metadata["request_bytes"] = len(request.data)
            metadata["timeout_seconds"] = timeout_seconds
            with (self.output_dir / "request.json").open("xb") as target:
                target.write(request.data)
                target.flush()
            # Create the raw evidence file even if opening the connection fails.
            with (self.output_dir / "response.raw.json").open("xb") as target:
                _write_json(self.output_dir / "transport.json", metadata)
                deadline = started + timeout_seconds
                opener = self._opener or build_opener(ProxyHandler({}), _NoRedirect())
                try:
                    response = opener.open(request, timeout=timeout_seconds)
                except HTTPError as error:
                    response = error
                    outgoing_http_error = error.code

                status = getattr(response, "status", getattr(response, "code", None))
                if type(status) is not int or not 100 <= status <= 599:
                    raise fail("invalid_metadata", "Interpreter returned invalid HTTP metadata",
                               SimulatorError("Interpreter returned invalid HTTP metadata"))
                metadata["http_status"] = status
                if response.geturl() != RESPONSES_URL:
                    raise fail("unexpected_response", "Interpreter returned an unexpected response endpoint",
                               SimulatorError("Interpreter returned an unexpected response endpoint"))
                request_id = response.headers.get("x-request-id")
                if isinstance(request_id, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,199}", request_id):
                    metadata["request_id"] = request_id
                length = response.headers.get("Content-Length")
                if length is not None:
                    try:
                        if isinstance(length, bool):
                            raise ValueError
                        length = int(length)
                    except (TypeError, ValueError):
                        raise fail("invalid_metadata", "Interpreter returned invalid response length",
                                   SimulatorError("Interpreter returned invalid response length")) from None
                    if not 0 <= length <= MAX_RESPONSE_BYTES:
                        raise fail("size_limit", "Interpreter response exceeded its size limit",
                                   SimulatorError("Interpreter response exceeded its size limit"))
                    metadata["declared_response_bytes"] = length
                body = bytearray()
                reader = getattr(response, "read1", None) or response.read
                while True:
                    if time.monotonic() >= deadline:
                        raise TimeoutError
                    chunk = reader(min(65536, MAX_RESPONSE_BYTES + 1 - len(body)))
                    if type(chunk) is not bytes:
                        raise fail("invalid_metadata", "Interpreter returned invalid response bytes",
                                   SimulatorError("Interpreter returned invalid response bytes"))
                    metadata["observed_response_bytes"] += len(chunk)
                    retained = chunk[:max(0, MAX_RESPONSE_BYTES - len(body))]
                    if retained:
                        target.write(retained)
                        target.flush()
                        body.extend(retained)
                        metadata["response_bytes"] = len(body)
                    if len(retained) != len(chunk):
                        raise fail("size_limit", "Interpreter response exceeded its size limit",
                                   SimulatorError("Interpreter response exceeded its size limit"))
                    if time.monotonic() >= deadline:
                        raise TimeoutError
                    if not chunk:
                        break
                metadata["response_complete"] = True
                if length is not None and length != len(body):
                    metadata["response_complete"] = False
                    raise fail("invalid_metadata", "Interpreter response length did not match its metadata",
                               SimulatorError("Interpreter response length did not match its metadata"))
                if outgoing_http_error is not None or status != 200:
                    raise fail("http_error", "OpenAI interpreter request failed; check access or quota separately",
                               HTTPError(RESPONSES_URL, status, "OpenAI interpreter request failed", {}, None))
                metadata["status"] = "ok"
                return bytes(body)
        except HTTPError as error:
            # Sanitize even an unusual HTTPError raised during a body read.
            status = error.code if type(error.code) is int and 100 <= error.code <= 599 else 502
            raise fail("http_error", "OpenAI interpreter request failed; check access or quota separately",
                       HTTPError(RESPONSES_URL, status, "OpenAI interpreter request failed", {}, None)) from None
        except TimeoutError:
            raise fail("timeout", "OpenAI interpretation exceeded its time budget", TimeoutError()) from None
        except URLError as error:
            timed_out = isinstance(error.reason, TimeoutError)
            if timed_out:
                raise fail("timeout", "OpenAI interpretation exceeded its time budget", URLError(TimeoutError())) from None
            raise fail("connection_error", "OpenAI interpreter could not connect",
                       URLError("OpenAI interpreter could not connect")) from None
        except SimulatorError:
            raise
        except (OSError, HTTPException):
            raise fail("connection_error", "OpenAI interpreter could not connect",
                       URLError("OpenAI interpreter could not connect")) from None
        except Exception:
            raise fail("transport_error", "Interpreter recording transport failed",
                       SimulatorError("Interpreter recording transport failed")) from None
        finally:
            if response is not None:
                try:
                    response.close()
                except Exception:
                    pass
            metadata["elapsed_seconds"] = round(time.monotonic() - started, 6)
            _write_json(self.output_dir / "transport.json", metadata)
