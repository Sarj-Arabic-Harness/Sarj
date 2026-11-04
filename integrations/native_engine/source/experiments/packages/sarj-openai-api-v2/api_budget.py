"""Persistent, conservative spending guard for the sequential Colab pilot.

This is a local pricing envelope, not an OpenAI invoice or account spending cap.
No API credentials or prompt/response bodies are written to this ledger.
"""
from contextlib import contextmanager
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation, ROUND_CEILING, ROUND_FLOOR
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import uuid


PRICING_DATE = "2026-10-25"
PRICING_URL = "https://developers.openai.com/api/docs/pricing"
RATES = {
    "gpt-6-luna": {"input": "0.10", "cached": "0.01", "output": "0.50", "input_bound": "0.25", "context": 1050000},
    "gpt-6.1-sol": {"input": "2.00", "cached": "0.10", "output": "10.00", "input_bound": "5.00", "context": 1050000},
    "gpt-5.4-mini-2026-03-17": {"input": "0.75", "cached": "0.075", "output": "4.50", "input_bound": "0.75", "context": 400000},
}
MAX_REQUEST_BYTES = 500000
FRAMING_TOKEN_ALLOWANCE = 8192
MAX_INPUT_TOKEN_BOUND = 200000


class BudgetExceeded(ValueError):
    """A request was not sent because its reservation would exceed the budget."""


class BudgetUncertain(ValueError):
    """Further requests are blocked because earlier cost/evidence is unresolved."""


def _now():
    return datetime.now(timezone.utc).isoformat()


def encode_payload(payload):
    return json.dumps(payload, ensure_ascii=False, allow_nan=False).encode("utf-8")


def _micro(tokens, rate):
    # (tokens * USD per million) is also the number of micro-dollars.
    return int((Decimal(tokens) * Decimal(rate)).to_integral_value(rounding=ROUND_CEILING))


def _usd(micro):
    return float(Decimal(micro) / Decimal(1000000))


def _count(value):
    return type(value) is int and 0 <= value <= 10**9


def model_matches(requested, returned):
    """Require the exact configured model identity; never silently substitute."""
    return type(returned) is str and returned == requested


def request_envelope(model, payload):
    """Price a generous byte-based input bound, never pretending it is tokenization."""
    if model not in RATES or type(payload) is not dict or payload.get("model") != model:
        raise ValueError("Unsupported or inconsistent priced model")
    if payload.get("service_tier") != "default":
        raise ValueError("The spending guard supports Standard processing only")
    if payload.get("store") is not False:
        raise ValueError("The pilot requires store=false")
    if payload.get("stream", False) is not False:
        raise ValueError("Streaming is not supported by this recorded pilot")
    if payload.get("previous_response_id") is not None or payload.get("conversation") is not None:
        raise ValueError("Opaque server-side history cannot be priced by this guard")
    if payload.get("prompt") is not None:
        raise ValueError("Server-side prompt references cannot be priced by this guard")
    content = payload.get("input")
    def inline_message(item):
        if (type(item) is not dict or not {"role", "content"}.issubset(item)
                or set(item) - {"role", "content", "phase"}
                or item["role"] not in ("system", "developer", "user", "assistant")
                or type(item["content"]) is not str):
            return False
        return "phase" not in item or (item["role"] == "assistant"
                and item["phase"] in (None, "commentary", "final_answer"))
    inline_text = type(content) is str or (type(content) is list and bool(content)
        and all(inline_message(item) for item in content))
    if not inline_text or (payload.get("instructions") is not None and type(payload["instructions"]) is not str):
        raise ValueError("The byte-based budget guard supports inline text input only")
    # No hosted tools have a separate invocation charge in this experiment.
    if payload.get("tools", []) != []:
        raise ValueError("Only locally dispatched Sarj tools are covered by this guard")
    if payload.get("prompt_cache_retention") not in (None, "in_memory", "30m", "12h"):
        raise ValueError("Unpriced cache-retention mode")
    reasoning = payload.get("reasoning", {})
    if type(reasoning) is not dict or reasoning.get("mode", "standard") != "standard":
        raise ValueError("Pro reasoning mode is not covered by this guard")
    output_limit = payload.get("max_output_tokens")
    if type(output_limit) is not int or not 1 <= output_limit <= 128000:
        raise ValueError("A valid explicit output-token limit is required")
    body = encode_payload(payload)
    if len(body) > MAX_REQUEST_BYTES:
        raise ValueError("Request exceeds the recording byte limit")
    input_bound = len(body) + FRAMING_TOKEN_ALLOWANCE
    if input_bound > MAX_INPUT_TOKEN_BOUND:
        raise BudgetExceeded("Request exceeds this pilot's conservative input bound; request not sent")
    rates = RATES[model]
    if input_bound + output_limit > rates["context"]:
        raise BudgetExceeded("Conservative input bound plus output reserve exceeds model context; request not sent")
    # GPT-6 long-context charges apply to the complete request above272K input.
    long_context = model.startswith("gpt-6") and input_bound > 272000
    input_multiplier = Decimal(2) if long_context else Decimal(1)
    output_multiplier = Decimal("1.5") if long_context else Decimal(1)
    input_rate = Decimal(rates["input_bound"]) * input_multiplier
    output_rate = Decimal(rates["output"]) * output_multiplier
    reservation = _micro(input_bound, input_rate) + _micro(output_limit, output_rate)
    return {
        "request_sha256": hashlib.sha256(body).hexdigest(), "request_bytes": len(body),
        "input_token_upper_estimate": input_bound, "framing_token_allowance": FRAMING_TOKEN_ALLOWANCE,
        "max_output_tokens": output_limit, "long_context_reservation": long_context,
        "input_bound_rate_per_million": str(input_rate), "output_bound_rate_per_million": str(output_rate),
        "reserved_micro_usd": reservation,
        "bound_basis": "UTF-8 serialized request bytes plus framing allowance; conservative estimate, not measured tokenization",
    }


class BudgetLedger:
    """Single sequential batch, persisted atomically and locked across processes."""

    def __init__(self, path, limit_usd=5):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        try:
            amount = Decimal(str(limit_usd))
            if not amount.is_finite() or amount <= 0:
                raise ValueError
            self.limit_micro = int((amount * 1000000).to_integral_value(rounding=ROUND_FLOOR))
            if self.limit_micro < 1:
                raise ValueError
        except (InvalidOperation, ValueError, TypeError):
            raise ValueError("Budget must be a positive finite USD amount") from None
        with self._locked():
            if self.path.exists():
                state = self._read()
                if state["limit_micro_usd"] != self.limit_micro:
                    raise ValueError("Existing ledger limit differs; do not silently reset its budget")
                # An unfinished reservation after recreation may already have incurred cost.
                if any(e["status"] == "reserved" for e in state["entries"]):
                    state["halted"] = True
                    state["halt_reason"] = "Existing reservation has no settled response; no automatic resume"
                    self._save(state)
            else:
                self._save({"schema_version": "sarj-api-budget-v1", "created_at": _now(),
                    "pricing_date": PRICING_DATE, "pricing_url": PRICING_URL,
                    "limit_micro_usd": self.limit_micro, "halted": False, "halt_reason": None,
                    "entries": [], "automatic_retries": 0,
                    "cost_basis": "Conservative local pricing envelope; not a provider invoice or account-wide spending limit"})

    @contextmanager
    def _locked(self):
        with self.path.with_suffix(self.path.suffix + ".lock").open("a+") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(lock, fcntl.LOCK_UN)

    def _read(self):
        try:
            state = json.loads(self.path.read_text(encoding="utf-8"))
            if (type(state) is not dict or state.get("schema_version") != "sarj-api-budget-v1"
                    or type(state.get("limit_micro_usd")) is not int
                    or type(state.get("entries")) is not list
                    or type(state.get("halted")) is not bool):
                raise ValueError
            for entry in state["entries"]:
                if type(entry) is not dict or entry["status"] not in ("reserved", "settled", "uncertain"):
                    raise ValueError
                for key in ("reserved_micro_usd", "accounted_micro_usd"):
                    if type(entry[key]) is not int or entry[key] < 0:
                        raise ValueError
            return state
        except (OSError, ValueError, KeyError, TypeError):
            raise BudgetUncertain("Budget ledger is unreadable or invalid; no further request is allowed") from None

    def _save(self, state):
        state["updated_at"] = _now()
        temporary = self.path.with_name(self.path.name + ".tmp-" + uuid.uuid4().hex)
        try:
            with temporary.open("x", encoding="utf-8") as target:
                json.dump(state, target, ensure_ascii=False, indent=2, allow_nan=False)
                target.write("\n")
                target.flush()
                os.fsync(target.fileno())
            os.replace(temporary, self.path)
        finally:
            temporary.unlink(missing_ok=True)

    def reserve(self, model, payload, label):
        try:
            envelope = request_envelope(model, payload)
        except BudgetExceeded:
            with self._locked():
                state = self._read()
                state.update(halted=True, halt_reason="request_exceeds_conservative_bound")
                self._save(state)
            raise
        if type(label) is not str or not re.fullmatch(r"[A-Za-z0-9_./:-]{1,300}", label):
            raise ValueError("Budget label must be a short nonsecret run identifier")
        with self._locked():
            state = self._read()
            if state["halted"] or any(e["status"] != "settled" for e in state["entries"]):
                raise BudgetUncertain("A previous API cost is unresolved; no further request is allowed")
            spent = sum(e["accounted_micro_usd"] for e in state["entries"])
            if spent + envelope["reserved_micro_usd"] > state["limit_micro_usd"]:
                state.update(halted=True, halt_reason="budget_exhausted")
                self._save(state)
                raise BudgetExceeded("Next request's conservative reservation exceeds the remaining budget; request not sent")
            ticket = uuid.uuid4().hex
            state["entries"].append({"ticket": ticket, "model": model, "label": label,
                "created_at": _now(), "status": "reserved", **envelope,
                "accounted_micro_usd": envelope["reserved_micro_usd"],
                "estimated_standard_micro_usd": None, "usage": None})
            self._save(state)
            return ticket

    def mark_uncertain(self, ticket, reason="API response or usage was not confirmed"):
        # Never persist provider errors, headers or exception reprs in this message.
        allowed = {"transport_outcome_unknown", "invalid_response_json", "recording_mismatch",
                   "invalid_usage", "unexpected_model", "usage_exceeds_reserved_bounds", "settlement_failed"}
        reason_code = reason if reason in allowed else "unresolved_api_outcome"
        with self._locked():
            state = self._read()
            entry = next((e for e in state["entries"] if e["ticket"] == ticket), None)
            if entry is None:
                raise BudgetUncertain("Unknown reservation; budget cannot be safely updated")
            if entry["status"] != "settled":
                entry.update(status="uncertain", reason=reason_code, updated_at=_now())
            state.update(halted=True, halt_reason=reason_code)
            self._save(state)

    def settle(self, ticket, response):
        with self._locked():
            state = self._read()
            entry = next((e for e in state["entries"] if e["ticket"] == ticket), None)
            if entry is None or entry["status"] != "reserved":
                raise BudgetUncertain("Reservation is missing or already settled")
            reason = None
            if type(response) is not dict or not model_matches(entry["model"], response.get("model")):
                reason = "unexpected_model"
            usage = response.get("usage") if type(response) is dict else None
            if type(usage) is not dict:
                reason = reason or "invalid_usage"
            if reason is None:
                input_details = usage.get("input_tokens_details")
                output_details = usage.get("output_tokens_details")
                input_tokens, output_tokens, total_tokens = (usage.get(k) for k in ("input_tokens", "output_tokens", "total_tokens"))
                cached = input_details.get("cached_tokens") if type(input_details) is dict else None
                reasoning = output_details.get("reasoning_tokens") if type(output_details) is dict else None
                if (not all(_count(v) for v in (input_tokens, output_tokens, total_tokens))
                        or (cached is not None and (not _count(cached) or cached > input_tokens))
                        or (reasoning is not None and (not _count(reasoning) or reasoning > output_tokens))
                        or total_tokens != input_tokens + output_tokens
                        or response.get("status") not in ("completed", "incomplete")
                        or response.get("service_tier", "default") not in (None, "default")):
                    reason = "invalid_usage"
                elif input_tokens > entry["input_token_upper_estimate"] or output_tokens > entry["max_output_tokens"]:
                    reason = "usage_exceeds_reserved_bounds"
            if reason is not None:
                entry.update(status="uncertain", reason=reason, updated_at=_now())
                state.update(halted=True, halt_reason=reason)
                self._save(state)
                raise BudgetUncertain("API cost could not be safely settled; reservation retained and further calls blocked")
            rates = RATES[entry["model"]]
            long_context = entry["model"].startswith("gpt-6") and input_tokens > 272000
            im, om = (Decimal(2), Decimal("1.5")) if long_context else (Decimal(1), Decimal(1))
            standard = None if cached is None else (_micro(input_tokens - cached, Decimal(rates["input"]) * im)
                        + _micro(cached, Decimal(rates["cached"]) * im)
                        + _micro(output_tokens, Decimal(rates["output"]) * om))
            bound = (_micro(input_tokens, Decimal(rates["input_bound"]) * im)
                     + _micro(output_tokens, Decimal(rates["output"]) * om))
            if bound > entry["reserved_micro_usd"]:
                entry.update(status="uncertain", reason="usage_exceeds_reserved_bounds", updated_at=_now())
                state.update(halted=True, halt_reason="usage_exceeds_reserved_bounds")
                self._save(state)
                raise BudgetUncertain("Measured usage exceeds the reserved cost envelope; further calls blocked")
            entry.update(status="settled", updated_at=_now(), returned_model=response["model"],
                response_id=response.get("id") if isinstance(response.get("id"), str) else None,
                accounted_micro_usd=bound, estimated_standard_micro_usd=standard,
                usage={"input_tokens": input_tokens, "cached_input_tokens": cached,
                       "output_tokens": output_tokens, "reasoning_tokens": reasoning, "total_tokens": total_tokens},
                estimate_basis="Standard token rates with cached reads; cache-write accounting may increase actual bill; guarded upper envelope retained")
            self._save(state)
            return {**entry, "conservative_cost_usd": _usd(bound),
                    "estimated_standard_cost_usd": None if standard is None else _usd(standard)}

    @property
    def halted(self):
        with self._locked():
            return self._read()["halted"]

    def summary(self):
        with self._locked():
            state = self._read()
        entries = state["entries"]
        accounted = sum(e["accounted_micro_usd"] for e in entries)
        settled = [e for e in entries if e["status"] == "settled"]
        pending = sum(e["accounted_micro_usd"] for e in entries if e["status"] != "settled")
        estimates = sum(e["estimated_standard_micro_usd"] or 0 for e in settled)
        estimate_complete = all(e["status"] == "settled" and e["estimated_standard_micro_usd"] is not None for e in entries)
        roles = {}
        for role in ("agent", "interpreter", "smoke"):
            selected = [e for e in entries if e["label"].split(":", 1)[0] == role]
            role_complete = all(e["status"] == "settled" and e["estimated_standard_micro_usd"] is not None for e in selected)
            role_estimate = _usd(sum(e["estimated_standard_micro_usd"] or 0 for e in selected))
            roles[role] = {"requests_reserved": len(selected),
                "settled_requests": sum(e["status"] == "settled" for e in selected),
                "conservative_accounted_usd": _usd(sum(e["accounted_micro_usd"] for e in selected)),
                "estimated_standard_usd": role_estimate if role_complete else None,
                "known_standard_estimate_usd": role_estimate, "estimate_complete": role_complete}
        return {"limit_usd": _usd(state["limit_micro_usd"]), "conservative_accounted_usd": _usd(accounted),
            "estimated_standard_usd": _usd(estimates) if estimate_complete else None,
            "known_standard_estimate_usd": _usd(estimates), "estimate_complete": estimate_complete,
            "pending_reserved_usd": _usd(pending),
            "remaining_usd": _usd(max(0, state["limit_micro_usd"] - accounted)),
            "halted": state["halted"], "halt_reason": state["halt_reason"],
            "requests_reserved": len(entries), "requests_settled": len(settled), "roles": roles,
            "pricing_date": PRICING_DATE, "automatic_retries": 0,
            "cost_basis": state["cost_basis"], "entries": entries}
