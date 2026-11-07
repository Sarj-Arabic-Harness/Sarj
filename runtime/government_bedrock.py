"""Bedrock Converse boundary for the government runner (no task knowledge).

Keep native requests/responses as evidence. Normalization only bridges the
existing action dispatcher; it never executes tools, adds answers or retries.
"""
from copy import deepcopy
import json
import os
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, build_opener

from runtime.semantic_interpreter import MAX_REQUEST_BYTES, MAX_RESPONSE_BYTES, _NoRedirect

ADAPTER_VERSION = "government-bedrock-converse-v2"
USAGE_FIELDS = ("uncached_input_tokens", "cache_read_input_tokens",
                "cache_write_input_tokens", "output_tokens")
ERROR_TYPES = frozenset({"AccessDeniedException", "ThrottlingException",
    "ResourceNotFoundException", "ModelTimeoutException", "InternalServerException",
    "ServiceUnavailableException", "ValidationException", "ModelNotReadyException",
    "ModelErrorException", "ExpiredTokenException", "UnrecognizedClientException"})


class BedrockError(Exception):
    def __init__(self, category, http_status=None, provider_code=None):
        super().__init__(category)
        self.category, self.http_status = category, http_status
        self.provider_code = provider_code if provider_code in ERROR_TYPES else None

    def public(self):
        return {"category": self.category, "http_status": self.http_status,
                "provider_code": self.provider_code}


def encode(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode("utf-8")


def decode(raw):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("Duplicate JSON key")
            result[key] = value
        return result

    def invalid(_):
        raise ValueError("Non-finite JSON number")
    return json.loads(raw, object_pairs_hook=unique, parse_constant=invalid)


def endpoint(region, model):
    # Build the HTTPS origin ourselves; model identifiers never choose a host.
    if not isinstance(region, str) or not re.fullmatch(r"(?:us|eu|ap|ca|sa|me|af|il|mx)-[a-z]+-\d+", region):
        raise ValueError("Supply a supported AWS region")
    if not isinstance(model, str) or not model.strip() or len(model) > 200 or any(ord(c) < 32 for c in model):
        raise ValueError("Supply the exact Bedrock model or inference-profile ID")
    return f"https://bedrock-runtime.{region}.amazonaws.com/model/{quote(model, safe='')}/converse"


def _read(request, timeout_seconds):
    deadline = time.monotonic() + timeout_seconds
    with build_opener(_NoRedirect()).open(request, timeout=timeout_seconds) as response:
        if response.geturl() != request.full_url or response.status != 200:
            raise BedrockError("unexpected_http_response")
        length = response.headers.get("Content-Length")
        if length is not None and not 0 <= int(length) <= MAX_RESPONSE_BYTES:
            raise BedrockError("response_size_limit")
        chunks = bytearray()
        while True:
            if time.monotonic() >= deadline:
                raise TimeoutError
            chunk = response.read1(min(65536, MAX_RESPONSE_BYTES + 1 - len(chunks)))
            if len(chunks) + len(chunk) > MAX_RESPONSE_BYTES:
                raise BedrockError("response_size_limit")
            chunks.extend(chunk)
            if not chunk:
                break
        if time.monotonic() >= deadline:
            raise TimeoutError
        return bytes(chunks)


class BedrockTransport:
    def __init__(self, api_key_env, region, model):
        self.endpoint = endpoint(region, model)
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", api_key_env):
            raise ValueError("Invalid API-key variable name")
        self._key = os.environ.get(api_key_env)
        if not self._key:
            raise ValueError(f"Set {api_key_env} securely before a live run; no value is displayed")

    def __call__(self, payload, timeout_seconds):
        body = encode(payload)
        if len(body) > MAX_REQUEST_BYTES:
            raise BedrockError("request_size_limit")
        request = Request(self.endpoint, data=body, method="POST", headers={
            "Authorization": "Bearer " + self._key, "Content-Type": "application/json"})
        try:
            value = decode(_read(request, timeout_seconds))
        except HTTPError as exc:
            # Fixed allowlisted codes only. Never save error text or headers.
            code = (exc.headers.get("x-amzn-errortype", "") if exc.headers else "").split(":")[0]
            exc.close()
            raise BedrockError("http_error", exc.code, code) from None
        except (TimeoutError, URLError):
            raise BedrockError("timeout_or_connection_error") from None
        except BedrockError:
            raise
        except Exception:
            raise BedrockError("invalid_provider_response") from None
        if not isinstance(value, dict) or "output" not in value:
            raise BedrockError("provider_response_error")
        return value


def usage(response):
    """Converse inputTokens excludes cache reads AND cache writes.

    Preserve provider totalTokens separately: historical providers differ in
    whether that field includes cache tokens. Normalized totals are explicit
    arithmetic over the reported billing buckets, never a token estimate.
    """
    raw = response.get("usage")
    if not isinstance(raw, dict):
        return None
    names = ("inputTokens", "outputTokens", "totalTokens")
    if any(type(raw.get(k)) is not int or raw[k] < 0 for k in names):
        return None
    read, write = raw.get("cacheReadInputTokens", 0), raw.get("cacheWriteInputTokens", 0)
    if any(type(n) is not int or n < 0 for n in (read, write)):
        return None
    inputs = raw["inputTokens"] + read + write
    return {"input_tokens": inputs, "output_tokens": raw["outputTokens"],
            "total_tokens": inputs + raw["outputTokens"],
            "provider_total_tokens": raw["totalTokens"],
            "uncached_input_tokens": raw["inputTokens"],
            "cache_read_input_tokens": read, "cache_write_input_tokens": write}


def named_claude_model(model):
    """Recognize explicit Claude model/profile IDs, without guessing ARN targets."""
    return bool(re.fullmatch(r"(?:(?:us|eu|apac|global)\.)?anthropic\.[A-Za-z0-9_.:-]+", model))


class ConverseSession:
    def __init__(self, policy, runtime_message, request, tools, prompt_cache="off",
                 *, disable_parallel_tool_use=False):
        if prompt_cache not in {"off", "5m"}:
            raise ValueError("Bedrock prompt_cache must be off or 5m")
        if type(disable_parallel_tool_use) is not bool:
            raise ValueError("disable_parallel_tool_use must be a boolean")
        self.prompt_cache = prompt_cache
        self.additional_model_request_fields = (
            {"tool_choice": {"disable_parallel_tool_use": True}}
            if disable_parallel_tool_use else {})
        self.system = [{"text": text} for text in (policy, runtime_message) if text]
        self.tools = [{"toolSpec": {"name": t["name"], "description": t["description"],
                       "inputSchema": {"json": deepcopy(t["parameters"])}}} for t in tools]
        self.messages = [{"role": "user", "content": [{"text": request}]}]

    def request(self, max_output_tokens):
        result = {"system": deepcopy(self.system), "messages": deepcopy(self.messages),
                  "toolConfig": {"tools": deepcopy(self.tools), "toolChoice": {"auto": {}}},
                  "inferenceConfig": {"maxTokens": max_output_tokens}}
        if self.additional_model_request_fields:
            # Converse merges this Claude-specific setting with toolChoice.auto.
            # Repeating tool_choice.type here is rejected as a field conflict.
            result["additionalModelRequestFields"] = deepcopy(self.additional_model_request_fields)
        if self.prompt_cache == "5m":
            point = {"cachePoint": {"type": "default", "ttl": "5m"}}
            result["toolConfig"]["tools"].append(deepcopy(point))
            result["system"].append(deepcopy(point))
            # At most four checkpoints; retain the preceding user/tool-result
            # boundary so the next request can reuse exactly that prefix.
            users = [m for m in result["messages"] if m["role"] == "user"]
            for message in users[-2:]:
                message["content"].append(deepcopy(point))
        return result

    def receive(self, response):
        message = response.get("output", {}).get("message")
        if not isinstance(message, dict) or message.get("role") != "assistant" or not isinstance(message.get("content"), list):
            raise BedrockError("malformed_response_output")
        output = []
        calls = 0
        for block in message["content"]:
            if not isinstance(block, dict) or len(block) != 1:
                raise BedrockError("malformed_response_content")
            if "text" in block and isinstance(block["text"], str):
                output.append({"type": "message", "role": "assistant",
                               "content": [{"type": "output_text", "text": block["text"]}]})
            elif "toolUse" in block:
                call = block["toolUse"]
                if not isinstance(call, dict) or not all(isinstance(call.get(k), str) and call[k] for k in ("name", "toolUseId")) or "input" not in call:
                    raise BedrockError("malformed_function_call")
                output.append({"type": "function_call", "name": call["name"],
                               "call_id": call["toolUseId"], "arguments": encode(call["input"]).decode("utf-8")})
                calls += 1
            elif "reasoningContent" in block:
                # Preserve signatures/redacted continuation in native history.
                # This is not a public message or a source of evaluator facts.
                output.append({"type": "reasoning"})
            else:
                raise BedrockError("unsupported_response_content")
        stop = response.get("stopReason")
        if stop in {"end_turn", "stop_sequence", "tool_use"}:
            if bool(calls) != (stop == "tool_use"):
                raise BedrockError("inconsistent_stop_reason")
            normalized = {"status": "completed", "output": output}
        elif stop in {"max_tokens", "model_context_window_exceeded"}:
            normalized = {"status": "incomplete", "output": output,
                          "incomplete_details": {"reason": "max_output_tokens" if stop == "max_tokens" else stop}}
        else:
            raise BedrockError("unsupported_stop_reason")
        normalized["usage"] = usage(response)
        self.messages.append(deepcopy(message))
        return normalized

    def observe(self, call_id, result, user_messages):
        content = [{"toolResult": {"toolUseId": call_id,
                    "content": [{"json": deepcopy(result)}],
                    "status": "error" if isinstance(result, dict) and result.get("error") else "success"}}]
        content.extend({"text": text} for text in user_messages)
        self.messages.append({"role": "user", "content": content})
