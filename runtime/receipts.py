"""Durable, host-only inference evidence. Never feed these records to the agent."""
from copy import deepcopy
import json
import os
from pathlib import Path


def json_value(value):
    if hasattr(value, "model_dump"):
        return value.model_dump(mode="json", exclude_none=True)
    if isinstance(value, list):
        return [json_value(item) for item in value]
    if isinstance(value, dict):
        return {key: json_value(item) for key, item in value.items()}
    return value


def without_transport_secrets(value):
    """Strip transport options only; tool/message content is preserved verbatim."""
    if not isinstance(value, dict):
        return deepcopy(value), []
    forbidden = {"headers", "extra_headers", "authorization", "api_key", "x_api_key",
                 "access_token", "refresh_token", "password", "token"}
    removed = [k for k in value if k.lower().replace("-", "_") in forbidden]
    return {k: deepcopy(v) for k, v in value.items() if k not in removed}, removed


def save(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8") as stream:
        json.dump(json_value(value), stream, ensure_ascii=False, indent=2, allow_nan=False)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(path)


class ProviderReceiptSink:
    """Pinned Inspect hook retains provider bodies, never headers/errors/credentials.

    SDK input is saved before inference separately. Inspect provider call records
    can include normalized arguments and are not claimed to be HTTP byte captures.
    """
    def __init__(self, transport):
        self.transport = transport

    def on_pending(self, event):
        self.transport.provider_receipt = {"request": None, "response": None,
                                            "capture_level": "inspect_sdk_input"}

    def on_complete(self, event):
        call = event.call
        if call is None:
            return
        request, removed = without_transport_secrets(call.request)
        response, response_removed = without_transport_secrets(call.response) if not event.error else (None, [])
        value = {"request": request, "response": response,
                 "capture_level": "inspect_provider_call", "provider_error": bool(event.error),
                 "removed_transport_fields": {"request": removed, "response": response_removed}}
        self.transport.provider_receipt = value


def call_receipt(agent, view, *, action=None, error=None):
    calls = getattr(agent, "calls", None)
    last = deepcopy(calls[-1]) if isinstance(calls, list) and calls else {}
    return {"public_view": deepcopy(view), "action": deepcopy(action), "error": error,
            "request_messages": last.get("request_messages"),
            "request_tools": last.get("request_tools"),
            "provider_receipt": last.get("provider_receipt"),
            "execution_kind": "evaluated_agent" if last else "engineering_control",
            "synthetic": not bool(last), "inference": last}
