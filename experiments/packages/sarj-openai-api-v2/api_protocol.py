"""Phase-aware Responses contract for Sarj's public JSON actions.

The task prompt and action semantics come from ``combined_protocol`` unchanged;
one explicit interface instruction declares how native response phases map to
the single Sarj action. Commentary is retained, never executed or delivered as
a simulated user-facing action. Only the final phase can select an action.
JSON mode constrains JSON syntax, not the tool name, arguments or next action.
Unlike the earlier vLLM grammar, it does not constrain the four-action schema;
that schema is validated independently after receipt. This is a declared API
condition, not native Responses function calling or a forced correct tool call.

Each request replays the complete public message history. No hidden task state,
expected actions or opaque previous reasoning items are added. The provider's
usage is authoritative: this module never invents a local token count or claims
an equality check against a proprietary server tokenizer.
"""
from copy import deepcopy
import json

from jsonschema import Draft202012Validator

from combined_protocol import ACTION_SCHEMA
from validate import strict_json


MODELS = ("gpt-6-luna", "gpt-6.1-sol")
DEFAULT_MAX_OUTPUT_TOKENS = 8192
PROTOCOL_VERSION = "sarj-public-json-responses-phase-aware-v2"
PHASES = ("commentary", "final_answer")
PHASE_INSTRUCTION = (
    "قاعدة واجهة التنفيذ: ضع إجراء Sarj واحدًا فقط في كائن JSON واحد داخل رسالة "
    "final_answer؛ هذا وحده هو الإجراء الذي سيُنفَّذ. رسائل commentary تحديثات "
    "غير تنفيذية: لا تُنفَّذ منها أدوات ولا تُسلَّم إلى المستخدم المحاكى، حتى إن "
    "احتوت على صيغة إجراء. لا تدّع تنفيذ أداة أو معرفة نتيجتها قبل أن تصلك ملاحظتها "
    "الفعلية من البيئة."
)


def phase_aware_messages(messages):
    """Copy initial public history and append the declared phase rule once."""
    if (type(messages) is not list or len(messages) < 2 or type(messages[0]) is not dict
            or messages[0].get("role") != "system" or type(messages[0].get("content")) is not str
            or not messages[0]["content"].strip()):
        raise ValueError("Phase-aware setup requires the public system prompt and user request")
    result = deepcopy(messages)
    if not result[0]["content"].endswith(PHASE_INSTRUCTION):
        result[0]["content"] += "\n\n" + PHASE_INSTRUCTION
    return result


def build_payload(messages, model, max_output_tokens=DEFAULT_MAX_OUTPUT_TOKENS):
    """Build a fresh, bounded Responses request without changing public text."""
    if model not in MODELS:
        raise ValueError("Use one of the two explicitly selected API model IDs")
    if (type(max_output_tokens) is not int
            or not 256 <= max_output_tokens <= 128000):
        raise ValueError("max_output_tokens must be an integer from 256 to 128000")
    if type(messages) is not list or len(messages) < 2:
        raise ValueError("Public history must contain a system prompt and user request")
    for index, message in enumerate(messages):
        if (type(message) is not dict or set(message) not in ({"role", "content"}, {"role", "content", "phase"})
                or message["role"] not in ("system", "user", "assistant")
                or type(message["content"]) is not str
                or (not message["content"].strip()
                    and not (message["role"] == "assistant" and message.get("phase") == "commentary"))):
            raise ValueError("Public history must contain only text messages and optional assistant phase")
        if "phase" in message and (message["role"] != "assistant" or message["phase"] not in (*PHASES, None)):
            raise ValueError("Only assistant messages may have a known native phase")
        if (message["role"] == "system") != (index == 0):
            raise ValueError("Only the first public message may be the system prompt")
    if messages[-1]["role"] != "user":
        raise ValueError("A request must end with user input or labelled environment feedback")
    if "JSON" not in messages[0]["content"]:
        raise ValueError("JSON mode requires the existing explicit JSON instruction")
    # Explicitly validate Unicode and JSON before an attempt can be charged.
    json.dumps(messages, ensure_ascii=False, allow_nan=False).encode("utf-8")
    return {
        "model": model,
        "input": deepcopy(messages),
        "reasoning": {"effort": "low"},
        "max_output_tokens": max_output_tokens,
        "text": {"format": {"type": "json_object"}},
        "store": False,
        "service_tier": "default",
    }


def validate_usage(response):
    """Return copied native token counts, or None when billing data is invalid.

    Unknown optional cached/reasoning detail stays None. Reasoning is already
    included in output_tokens; callers must not add it to output a second time.
    No model identity or output-completion assumption is made here, so a failed
    or incomplete response can still have chargeable usage.
    """
    if type(response) is not dict or type(response.get("usage")) is not dict:
        return None
    usage = response["usage"]
    keys = ("input_tokens", "output_tokens", "total_tokens")
    if any(type(usage.get(key)) is not int or usage[key] < 0 for key in keys):
        return None
    if usage["input_tokens"] + usage["output_tokens"] != usage["total_tokens"]:
        return None
    result = {key: usage[key] for key in keys}
    for details_name, field, destination, maximum in (
        ("input_tokens_details", "cached_tokens", "cached_input_tokens", "input_tokens"),
        ("output_tokens_details", "reasoning_tokens", "reasoning_tokens", "output_tokens"),
    ):
        details = usage.get(details_name)
        if details is None:
            result[destination] = None
            continue
        if type(details) is not dict:
            return None
        count = details.get(field)
        if count is None:
            result[destination] = None
        elif type(count) is not int or not 0 <= count <= usage[maximum]:
            return None
        else:
            result[destination] = count
    return result


def _native_messages(response):
    """Validate native phases and return exact text, without choosing by content.

    Each completed message may contain several output_text chunks. Their exact
    concatenation is one message; no separator, trimming or JSON repair is added.
    A sole unphased message is an explicit compatibility case. Mixed unphased
    messages, missing/multiple final phases and commentary after final all fail.
    """
    if type(response) is not dict or response.get("status") != "completed":
        raise ValueError("Response did not complete normally")
    output = response.get("output")
    if type(output) is not list:
        raise ValueError("Responses output must be a list")
    messages, contents, output_indices = [], [], []
    for output_index, item in enumerate(output):
        if type(item) is not dict:
            raise ValueError("Responses output item must be an object")
        if item.get("type") == "reasoning":
            # No reasoning content is converted to an action or public reply.
            continue
        if item.get("type") != "message":
            raise ValueError("Unexpected output item; native API tool calls are not enabled")
        if item.get("role") != "assistant" or item.get("status") != "completed":
            raise ValueError("Expected completed assistant messages")
        if "phase" in item and item["phase"] not in (*PHASES, None):
            raise ValueError("Unknown assistant message phase")
        content = item.get("content")
        if type(content) is not list or not content or any(type(chunk) is not dict for chunk in content):
            raise ValueError("Expected nonempty assistant content items")
        if all(chunk.get("type") == "output_text" and type(chunk.get("text")) is str for chunk in content):
            normalized = {"type": "output_text", "text": "".join(chunk["text"] for chunk in content)}
            text = normalized["text"]
        elif (len(content) == 1 and content[0].get("type") == "refusal"
              and type(content[0].get("refusal")) is str and content[0]["refusal"].strip()):
            normalized = {"type": "refusal", "refusal": content[0]["refusal"]}
            text = normalized["refusal"]
        else:
            raise ValueError("Unsupported or mixed assistant content types")
        message = {"role": "assistant", "content": text}
        if "phase" in item:
            message["phase"] = item["phase"]
        messages.append(message)
        contents.append(normalized)
        output_indices.append(output_index)
    if not messages:
        raise ValueError("No assistant message supplied")
    if len(messages) == 1 and messages[0].get("phase") is None:
        selected, mode = 0, "single_unphased_compatibility"
    else:
        if any(message.get("phase") is None for message in messages):
            raise ValueError("Unphased messages cannot be mixed with other messages")
        finals = [i for i, message in enumerate(messages) if message["phase"] == "final_answer"]
        if len(finals) != 1:
            raise ValueError("Expected exactly one final_answer message")
        selected, mode = finals[0], "final_answer"
        if selected != len(messages) - 1:
            raise ValueError("Commentary after final_answer is ambiguous")
        if any(item["type"] != "output_text" for item in contents[:selected]):
            raise ValueError("Intermediate commentary must contain text, not a refusal")
    diagnostics = []
    for index in range(selected):
        text = messages[index]["content"]
        try:
            action = strict_json(text)
        except (ValueError, TypeError, RecursionError):
            action = None
        action_type = action.get("type") if type(action) is dict else None
        action_shaped = action_type in ("tool_call", "ask_user", "assistant_message", "final")
        diagnostics.append({"message_index": index, "output_index": output_indices[index],
            "phase": "commentary", "action_shaped": action_shaped,
            "action_type": action_type if action_shaped else None,
            "matches_action_schema": Draft202012Validator(ACTION_SCHEMA).is_valid(action) if action_shaped else False,
            "executed": False, "delivered_to_user": False,
            "disposition": "preserved_non_executing_commentary"})
    selection = {"mode": mode, "selected_message_index": selected,
                 "selected_output_index": output_indices[selected],
                 "selected_phase": messages[selected].get("phase"),
                 "selected_content_type": contents[selected]["type"],
                 "commentary_count": selected, "commentary_not_executed": diagnostics,
                 "selection_basis": "Native phase only; never task content or preferred action",
                 "opaque_reasoning_replayed": False}
    return messages, contents[selected], selection


def extract_messages(response):
    """Return all ordered text messages with phases; no opaque reasoning.

    For a selected refusal, its unchanged refusal text is kept only as evidence;
    assess_response still returns refusal and no executable action.
    """
    messages, _, _ = _native_messages(response)
    return deepcopy(messages)


def extract_text(response):
    """Return only the selected final text, exactly concatenating its chunks."""
    _, content, _ = _native_messages(response)
    if content.get("type") != "output_text" or type(content.get("text")) is not str:
        raise ValueError("Expected output_text rather than a refusal or other content")
    return content["text"]


def assess_response(response, payload, tools, max_message_characters=2000):
    """Validate provider evidence, action syntax, then public tool arguments.

    Invalid tool arguments do not erase a valid action. The original runtime
    must receive the unchanged action and produce its ordinary validation error.
    A refusal is recorded as model behavior requiring review, not repaired into
    an answer. Incomplete/error responses remain unscored infrastructure/capacity
    cases. This function neither executes tools nor decides task success.
    """
    result = {
        "status": "response_contract_error",
        "mechanical_checks_passed": False,
        "parsed_action": None,
        "checks": {"response_contract_valid": False, "model_matches": False,
                   "usage_valid": False, "format_valid": False,
                   "tool_name_valid": None, "arguments_valid": None},
        "errors": [], "failure_attribution": "unresolved",
        "benchmark_task_score": None,
        "assistant_messages": [], "phase_selection": None,
    }
    if type(response) is dict:
        result["returned_model"] = response.get("model")
        result["response_id"] = response.get("id")
        result["response_status"] = response.get("status")
        result["usage"] = validate_usage(response)
    try:
        if (type(payload) is not dict or payload.get("model") not in MODELS
                or type(response) is not dict):
            raise ValueError("Unexpected request or response shape")
        if response.get("model") != payload["model"]:
            raise ValueError("Returned model differs from the requested exact model ID")
        result["checks"]["model_matches"] = True
        if type(response.get("id")) is not str or not response["id"].strip():
            raise ValueError("Response ID is missing")
        if response.get("object", "response") != "response":
            raise ValueError("Unexpected provider response object")
        if result.get("usage") is None:
            raise ValueError("Missing or invalid authoritative API usage")
        result["checks"]["usage_valid"] = True
        if response.get("error") is not None:
            result["status"] = "provider_error"
            result["errors"].append("Provider returned an error; inspect the private raw response")
            return result
        if response.get("status") == "incomplete":
            details = response.get("incomplete_details")
            reason = details.get("reason") if type(details) is dict else None
            result["incomplete_reason"] = reason
            result["status"] = "output_truncated" if reason == "max_output_tokens" else "incomplete_response"
            result["errors"].append("Provider response is incomplete; no action may be executed")
            return result
        if response.get("status") != "completed":
            result["status"] = "unexpected_finish"
            result["errors"].append("Provider response did not complete normally")
            return result
        messages, content, selection = _native_messages(response)
        result["assistant_messages"] = messages
        result["phase_selection"] = selection
        if content.get("type") == "refusal":
            if type(content.get("refusal")) is not str or not content["refusal"].strip():
                raise ValueError("Malformed refusal content")
            result["checks"]["response_contract_valid"] = True
            result.update(status="refusal", failure_attribution="behavior_requires_review")
            result["errors"].append("Model returned a refusal rather than a Sarj action")
            return result
        raw = content["text"]
        result["checks"]["response_contract_valid"] = True
    except (KeyError, TypeError, ValueError, IndexError, AttributeError) as error:
        result["errors"].append(str(error))
        return result

    result.update(status="invalid_action", failure_attribution="behavior_requires_review")
    try:
        action = strict_json(raw)
        result["parsed_action"] = action
        if not Draft202012Validator(ACTION_SCHEMA).is_valid(action):
            raise ValueError("Expected exactly one of the four public actions")
        if action["type"] != "tool_call":
            text = action["question"] if action["type"] == "ask_user" else action["content"]
            if not text.strip():
                raise ValueError("Dialogue action is blank")
            if action["type"] in ("ask_user", "assistant_message") and len(text) > max_message_characters:
                raise ValueError("Dialogue action exceeds the public character limit")
    except (TypeError, ValueError, RecursionError) as error:
        result["errors"].append(str(error))
        return result
    result["checks"]["format_valid"] = True
    result.update(status=action["type"], mechanical_checks_passed=True, failure_attribution=None)
    if action["type"] == "tool_call":
        try:
            offered = {tool["name"]: tool for tool in tools}
            if len(offered) != len(tools):
                raise ValueError("Duplicate public tool name")
            result["checks"]["tool_name_valid"] = action["name"] in offered
            if action["name"] not in offered:
                result["errors"].append("Tool is not offered")
            else:
                schema = offered[action["name"]]["parameters"]
                Draft202012Validator.check_schema(schema)
                result["checks"]["arguments_valid"] = Draft202012Validator(schema).is_valid(action["arguments"])
                if not result["checks"]["arguments_valid"]:
                    result["errors"].append("Arguments do not match the public input schema")
            if result["errors"]:
                result.update(mechanical_checks_passed=False, failure_attribution="behavior_requires_review")
        except Exception:
            result.update(status="implementation_error", mechanical_checks_passed=False,
                          failure_attribution="unresolved")
            result["errors"].append("Cannot validate public tool configuration")
    return result
