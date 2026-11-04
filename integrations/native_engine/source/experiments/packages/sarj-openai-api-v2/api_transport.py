"""Single-attempt recorded Responses transport with a shared spending ledger."""
import hashlib
import json
import math
from pathlib import Path
import sys
from urllib.request import Request

SNAPSHOT = Path(__file__).resolve().parent / "snapshot"
if str(SNAPSHOT) not in sys.path:
    sys.path.insert(0, str(SNAPSHOT))
from recording_transport import RecordedResponseReader
from runtime.semantic_interpreter import RESPONSES_URL, MAX_REQUEST_BYTES, MAX_RESPONSE_BYTES
from api_budget import BudgetUncertain, encode_payload


def _write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def _json(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError("Duplicate JSON key")
            result[key] = value
        return result
    def constant(_):
        raise ValueError("Nonfinite JSON")
    value = json.loads(raw, object_pairs_hook=pairs, parse_constant=constant)
    json.dumps(value, allow_nan=False)
    return value


class BudgetedReader:
    """Works for both agent requests and the unchanged interpreter's requests."""
    def __init__(self, folder, ledger, role="agent", reader_factory=RecordedResponseReader):
        if role not in ("agent", "interpreter", "smoke"):
            raise ValueError("Unknown API accounting role")
        self.folder, self.ledger, self.role = Path(folder), ledger, role
        self.reader_factory = reader_factory
        self._used = False

    def __call__(self, request, timeout_seconds):
        if self._used:
            raise ValueError("An API recording attempt cannot be reused")
        self._used = True
        if (type(timeout_seconds) not in (int, float) or not math.isfinite(timeout_seconds)
                or not 1 <= timeout_seconds <= 300):
            raise ValueError("API timeout must be between 1 and 300 seconds")
        if (not isinstance(request, Request) or request.full_url != RESPONSES_URL
                or request.get_method() != "POST" or request.has_proxy()
                or request.get_header("Host", "api.openai.com") != "api.openai.com"
                or type(request.data) is not bytes or len(request.data) > MAX_REQUEST_BYTES):
            raise ValueError("Only the fixed Responses HTTPS endpoint and bounded JSON body are allowed")
        try:
            payload = _json(request.data)
            if type(payload) is not dict:
                raise ValueError
        except (ValueError, TypeError, UnicodeError, RecursionError):
            raise ValueError("Invalid outgoing JSON body") from None
        original_body = request.data
        normalized_tier = self.role == "interpreter" and "service_tier" not in payload
        if normalized_tier:
            # The frozen interpreter omits this transport option. Select the
            # priced Standard tier without changing its prompt, facts or model.
            payload["service_tier"] = "default"
            request = Request(RESPONSES_URL, data=encode_payload(payload), method="POST",
                              headers=dict(request.header_items()))
        # Persist the reservation before handing a credential-bearing request to transport.
        self.folder.mkdir(parents=True, exist_ok=True)
        reservation_file = self.folder / "budget.reservation.json"
        if reservation_file.exists() or any((self.folder / name).exists() for name in ("request.json", "response.raw.json", ".attempt.lock")):
            raise ValueError("Use a fresh API request directory")
        ticket = self.ledger.reserve(payload.get("model"), payload, self.role + ":" + self.folder.name)
        try:
            if normalized_tier:
                (self.folder / "request.before-tier-normalization.json").write_bytes(original_body)
                _write(self.folder / "request.normalization.json", {
                    "changed_fields": ["service_tier"], "original_field_present": False,
                    "service_tier": "default", "reason": "Explicit Standard processing for the shared pricing guard",
                    "original_body_sha256": hashlib.sha256(original_body).hexdigest(),
                    "actual_body_sha256": hashlib.sha256(request.data).hexdigest(),
                    "prompt_model_facts_and_other_fields_unchanged": True})
            preview = self.folder / "request.preview.json"
            if preview.exists() and _json(preview.read_bytes()) != payload:
                raise ValueError("Request differs from its recorded preview")
            if not preview.exists():
                preview.write_bytes(request.data)
            _write(reservation_file, {"ticket": ticket, "role": self.role,
                "request_sha256": hashlib.sha256(request.data).hexdigest(),
                "authorization_recorded": False, "automatic_retries": 0})
            raw = self.reader_factory(self.folder)(request, timeout_seconds)
        except BaseException:
            self.ledger.mark_uncertain(ticket, "transport_outcome_unknown")
            # Do not repeat a provider exception that might include a header or secret.
            raise BudgetUncertain("API request outcome is unknown; reservation retained and batch halted") from None
        try:
            if type(raw) is not bytes or len(raw) > MAX_RESPONSE_BYTES:
                raise ValueError
            if ((self.folder / "request.json").read_bytes() != request.data
                    or (self.folder / "response.raw.json").read_bytes() != raw):
                self.ledger.mark_uncertain(ticket, "recording_mismatch")
                raise BudgetUncertain("Saved API evidence does not match transport; batch halted")
            response = _json(raw)
        except BudgetUncertain:
            raise
        except (ValueError, TypeError, UnicodeError, OSError, RecursionError):
            self.ledger.mark_uncertain(ticket, "invalid_response_json")
            raise BudgetUncertain("Response or recording is incomplete; batch halted") from None
        try:
            settled = self.ledger.settle(ticket, response)
            _write(self.folder / "budget.settlement.json", settled)
        except BudgetUncertain:
            raise
        except BaseException:
            self.ledger.mark_uncertain(ticket, "settlement_failed")
            raise BudgetUncertain("API accounting could not be saved; batch halted") from None
        return raw


def post_response(payload, folder, api_key, ledger, timeout=180, *, role="agent", reader_factory=RecordedResponseReader):
    """Return the untouched decoded response; exact request/raw bytes stay on disk."""
    if (type(api_key) is not str or not api_key or len(api_key) > 1024
            or not api_key.isascii() or any(c.isspace() for c in api_key)):
        raise ValueError("Configure a nonempty OPENAI_API_KEY locally")
    root = Path(folder)
    root.mkdir(parents=True, exist_ok=True)
    body = encode_payload(payload)
    preview = root / "request.preview.json"
    if preview.exists():
        if _json(preview.read_bytes()) != payload:
            raise ValueError("Request differs from its recorded preview")
    else:
        preview.write_bytes(body)
    request = Request(RESPONSES_URL, data=body, method="POST", headers={
        "Authorization": "Bearer " + api_key, "Content-Type": "application/json", "Accept": "application/json"})
    raw = BudgetedReader(root, ledger, role=role, reader_factory=reader_factory)(request, timeout)
    return {"status": "response_received", "response": _json(raw)}
