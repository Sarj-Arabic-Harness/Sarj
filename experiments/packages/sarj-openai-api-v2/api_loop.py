"""Responses API loop; frozen Trial continues to own all task semantics."""
from copy import deepcopy
import hashlib
import json
import math
from pathlib import Path

from combined_protocol import (CONTINUATION_MESSAGE, LIMIT_KEYS, OBSERVATION_PREFIX,
                               build_initial_messages,
                               public_feedback, feedback_message)
from api_protocol import (build_payload, assess_response, extract_text, extract_messages,
                          phase_aware_messages, validate_usage)
from api_budget import BudgetExceeded, BudgetUncertain
from validate import strict_json


ENDPOINT = "https://api.openai.com/v1/responses"
VERSION = "sarj-openai-responses-json-v2"


def _write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf-8")


def _same(left, right):
    options = dict(sort_keys=True, ensure_ascii=False, allow_nan=False)
    return json.dumps(left, **options) == json.dumps(right, **options)


def _saved_matches(path, value):
    try:
        return path.is_file() and _same(strict_json(path.read_text(encoding="utf-8")), value)
    except (OSError, ValueError, TypeError, UnicodeError, RecursionError):
        return False


def _usage(response, model):
    if type(response) is not dict or response.get("model") != model:
        return None
    return validate_usage(response)


def public_case(trial):
    """Select only public inputs; task facts, receipts and checks stay private."""
    view = trial.public_view()
    return {"task_id": trial.task["task_id"], "agent_input": deepcopy(view["agent_input"]),
            "policy_text": view["policy"], "tools": deepcopy(view["tools"]),
            "protocol": deepcopy(view["protocol"])}


def run_api_loop(trial, output_dir, *, model, post, max_tokens=8192):
    """One paid request per action, complete public history, no retries or repair.

    Full native Responses bodies and assistant phases are recorded; provider
    usage is authoritative. Only the unique selected answer dispatches an action.
    No local chat template or tokenizer is substituted for OpenAI's service.
    The original Trial retains task budgets, consent, tools, events and state.
    """
    if (trial.termination is not None or trial.steps or trial.tool_calls or trial.user_turns
            or any(entry.get("visibility") == "agent" for entry in trial.trace)):
        raise ValueError("Use a fresh original Trial")
    if type(max_tokens) is not int or not 256 <= max_tokens <= 32768:
        raise ValueError("Invalid API output token allowance")
    case = public_case(trial)
    if (case["protocol"].get("scheduling") != "sequential"
            or set(case["protocol"].get("allowed_actions", [])) != {
                "tool_call", "ask_user", "assistant_message", "final"}):
        raise ValueError("The adapter requires the original four sequential actions")
    messages = phase_aware_messages(build_initial_messages(case))
    limits = {key: case["protocol"]["limits"][key] for key in LIMIT_KEYS}
    root = Path(output_dir)
    root.mkdir(parents=True, exist_ok=True)
    if any((root / name).exists() for name in (
            "summary.json", "record.json", "trace.json", "adapter_trace.json", "inputs.json", "steps")):
        raise ValueError("Use a fresh transaction run directory")
    steps = root / "steps"
    steps.mkdir()
    private = root / "private"
    private.mkdir(exist_ok=True)
    _write(private / "state_initial.json", trial.initial_state)
    _write(root / "public_case.json", case)
    adapter_trace, inputs, inference = [], [], []
    model_calls = known_calls = prompt_tokens = completion_tokens = total_tokens = 0
    request_seconds = 0.0
    cached_tokens = reasoning_tokens = 0
    cached_known_calls = reasoning_known_calls = 0
    adapter_termination = None

    def remaining():
        return limits["max_wall_seconds"] - (trial.clock() - trial.started - trial.simulator_seconds)

    def checkpoint(folder=None):
        _write(root / "trace.json", trial.trace)
        _write(root / "adapter_trace.json", adapter_trace)
        _write(root / "inputs.json", inputs)
        interpreter = trial.interpreter
        values = {"state_current.json": trial.state, "trial.trace.json": trial.trace,
                  "interpreter.audit.json": getattr(interpreter, "call_log", []),
                  "interpreter.usage.json": getattr(interpreter, "usage", {}),
                  "interpreter.config.json": interpreter.metadata()
                  if callable(getattr(interpreter, "metadata", None)) else {}}
        for name, value in values.items():
            _write(private / name, value)
            if folder is not None:
                _write(folder / "private" / name, value)

    def terminate(status, reason, attribution, *, canonical="infrastructure_error"):
        nonlocal adapter_termination
        adapter_termination = {"status": status, "reason": reason, "failure_attribution": attribution}
        if trial.termination is None or canonical == "infrastructure_error":
            if trial.termination is not None:
                trial._log("runtime", "adapter_invalidated_termination", {
                    "prior_termination": trial.termination, "reason": reason}, "private")
            trial._log("runtime", "adapter_error", {"component": VERSION, "status": status,
                       "failure_attribution": attribution}, "private")
            trial._end(canonical, reason)

    def delivery(folder, payload, step, checked=None):
        evidence = {"saved_request_matches_payload": False,
                    "input_ids_in_request_attempt": [], "input_ids_processed": []}
        path = folder / "request.json"
        evidence["saved_request_matches_payload"] = _saved_matches(path, payload)
        if evidence["saved_request_matches_payload"]:
            actual = payload
            evidence["request_sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
            processed = (checked is not None and checked.get("checks", {}).get("response_contract_valid") is True
                         and checked.get("checks", {}).get("usage_valid") is True
                         and checked.get("checks", {}).get("saved_response_matches_returned_response") is True)
            for item in inputs:
                index = item["message_index"]
                if index >= len(actual["input"]):
                    continue
                message = actual["input"][index]
                if (message.get("role") != "user" or type(message.get("content")) is not str
                        or hashlib.sha256(message["content"].encode()).hexdigest() != item["content_sha256"]):
                    continue
                if step not in item["attempted_at_steps"]:
                    item["attempted_at_steps"].append(step)
                evidence["input_ids_in_request_attempt"].append(item["input_id"])
                if processed:
                    if step not in item["processed_at_steps"]:
                        item["processed_at_steps"].append(step)
                    evidence["input_ids_processed"].append(item["input_id"])
        _write(folder / "delivery_evidence.json", evidence)
        return evidence

    def feedback(projected, message, step, assistant_messages):
        ids = []
        for index, source in enumerate(projected):
            item = {"input_id": f"input-{len(inputs) + 1}", "kind": source["kind"],
                    "created_at_step": step, "message_index": len(messages) + len(assistant_messages),
                    "batch_index": index, "batch_size": len(projected),
                    "content_sha256": hashlib.sha256(message["content"].encode()).hexdigest(),
                    "public": deepcopy(source["public"]), "trace_seq": source["trace_seq"],
                    "attempted_at_steps": [], "processed_at_steps": []}
            inputs.append(item)
            ids.append(item["input_id"])
        # Provider commentary is preserved in provider history with its phase.
        # It never creates a canonical action, a user reply, or tool feedback.
        messages.extend(deepcopy(assistant_messages))
        messages.append(deepcopy(message))
        return ids

    checkpoint()
    while trial.termination is None:
        # The original runtime decides when step and agent-wall budgets expire.
        if not trial._budget():
            break
        step = model_calls + 1
        folder = steps / f"step-{step:03d}"
        folder.mkdir()
        (folder / "private").mkdir()
        before_seq = len(trial.trace)
        before_steps = trial.steps
        _write(folder / "private/state_before.json", trial.state)
        event = {"step": step, "type": "error", "action_applied": False,
                 "trace_start_seq": before_seq}
        attempt = {"step": step, "usage": None, "request_attempted": False}
        try:
            _write(folder / "budget.before_request.json", {"original_limits": limits,
                   "remaining_agent_wall_seconds": remaining(), "agent_steps": trial.steps,
                   "tool_calls": trial.tool_calls, "user_turns": trial.user_turns})
            payload = build_payload(messages, model, max_output_tokens=max_tokens)
            _write(folder / "public_messages.json", messages)
            _write(folder / "request.preview.json", payload)
            _write(folder / "context_check.json", {
                "input_tokens_before_request": None,
                "input_measurement": "OpenAI response usage is authoritative; no local tokenizer assertion",
                "public_request_utf8_bytes": len(json.dumps(payload, ensure_ascii=False).encode("utf-8")),
                "max_output_tokens_including_reasoning": max_tokens,
                "native_context_length": 1050000,
                "history_truncated": False,
                "budget_input_bound": "See per-request cost-reservation record; byte upper bound is not actual tokens",
            })
            if not trial._budget():
                break
            timeout = min(180.0, remaining())
            if timeout < 1:
                terminate("insufficient_request_time", "Less than the transport's one-second minimum remains; no request sent", "unresolved")
                break
            model_calls += 1
            inference.append(attempt)
            request_started = trial.clock()
            try:
                received = post(deepcopy(payload), folder, ENDPOINT, timeout=timeout)
            except (BudgetExceeded, BudgetUncertain) as error:
                attempt["error_type"] = type(error).__name__
                terminate("api_budget_stop", "Shared API budget guard stopped before further spending", "unresolved")
                event["delivery"] = delivery(folder, payload, step)
                break
            except Exception as error:
                attempt["error_type"] = type(error).__name__
                terminate("agent_transport_error", "Agent request did not complete; inspect transport records", "unresolved")
                event["delivery"] = delivery(folder, payload, step)
                break
            finally:
                attempt["request_attempted"] = (folder / "request.json").is_file()
                elapsed = max(0.0, trial.clock() - request_started)
                request_seconds += elapsed
                attempt["elapsed_seconds"] = elapsed
                _write(folder / "agent.request_timing.json", {"request_wall_seconds": elapsed,
                       "timeout_seconds": timeout, "includes_simulator_time": False})
            if type(received) is not dict or received.get("status") != "response_received":
                terminate("agent_transport_error", "Agent response did not arrive successfully; inspect transport records", "unresolved")
                event["delivery"] = delivery(folder, payload, step)
                break
            response = received.get("response")
            usage = _usage(response, model)
            attempt["usage"] = usage
            if usage is not None:
                known_calls += 1
                prompt_tokens += usage["input_tokens"]
                completion_tokens += usage["output_tokens"]
                total_tokens += usage["total_tokens"]
                if usage.get("cached_input_tokens") is not None:
                    cached_tokens += usage["cached_input_tokens"]
                    cached_known_calls += 1
                if usage.get("reasoning_tokens") is not None:
                    reasoning_tokens += usage["reasoning_tokens"]
                    reasoning_known_calls += 1
            # Original Responses bytes are saved by the transport before parsing.
            try:
                _write(folder / "assistant.messages.json", extract_messages(response))
            except (KeyError, IndexError, TypeError, ValueError):
                pass  # The original provider body remains the raw evidence.
            try:
                raw = extract_text(response)
                if type(raw) is str:
                    (folder / "assistant.raw.txt").write_text(raw, encoding="utf-8")
            except (KeyError, IndexError, TypeError, ValueError):
                raw = None
            checked = assess_response(response, payload, case["tools"], limits["max_message_characters"])
            checked["checks"]["saved_response_matches_returned_response"] = _saved_matches(
                folder / "response.raw.json", response)
            _write(folder / "response_check.json", checked)
            _write(folder / "phase_selection.json", checked.get("phase_selection"))
            event.update(response_status=checked["status"], delivery=delivery(folder, payload, step, checked))
            event["phase_selection"] = deepcopy(checked.get("phase_selection"))
            action = checked.get("parsed_action")
            if action is not None:
                _write(folder / "action.json", action)
                event["action"] = deepcopy(action)
            if (not event["delivery"]["saved_request_matches_payload"]
                    or not checked["checks"]["saved_response_matches_returned_response"]):
                terminate("recording_contract_error", "Saved request or raw response does not match the serving exchange", "unresolved")
                break
            valid = (checked["checks"]["response_contract_valid"] is True
                     and checked["checks"]["format_valid"] is True
                     and checked["status"] in case["protocol"]["allowed_actions"])
            if not valid:
                terminate(checked["status"], "; ".join(checked["errors"]) or "Agent output did not validate",
                          checked["failure_attribution"],
                          canonical="agent_error" if checked["status"] in ("invalid_action", "refusal") else "infrastructure_error")
                break
            assistant_messages = checked["assistant_messages"]
            if not assistant_messages or not _saved_matches(folder / "assistant.messages.json", assistant_messages):
                terminate("recording_contract_error", "Recorded assistant message phases differ from the validated response", "unresolved")
                break
            print("Action:", json.dumps(action, ensure_ascii=False), flush=True)
            _write(folder / "budget.before_action.json", {"remaining_agent_wall_seconds": remaining(),
                   "agent_steps": trial.steps, "tool_calls": trial.tool_calls, "user_turns": trial.user_turns})
            # Crucially, do not gate writes on private consent or inject arguments.
            trial.step(deepcopy(action))
            event.update(type=action["type"], action_applied=trial.steps > before_steps)
            delta = trial.trace[before_seq:]
            projected = public_feedback(delta)
            if projected:
                message = feedback_message(projected)
                _write(folder / "feedback.public.json", [item["public"] for item in projected])
                _write(folder / "feedback.transport.json", message)
                event["input_ids"] = feedback(projected, message, step, assistant_messages)
                if len(event["input_ids"]) == 1:
                    event["input_id"] = event["input_ids"][0]
                for item in projected:
                    public = item["public"]
                    if item["kind"] == "tool_result":
                        _write(folder / "observation.json", public)
                        event["observation"] = public
                        event["tool_error"] = type(public.get("result")) is dict and "error" in public["result"]
                        print("Tool result:", json.dumps(public["result"], ensure_ascii=False), flush=True)
                    else:
                        _write(folder / "reply.public.json", public)
                        event["reply"] = public
                        print("User reply:", public["content"], flush=True)
            elif event["action_applied"] and action["type"] == "assistant_message":
                message = {"role": "user", "content": CONTINUATION_MESSAGE}
                _write(folder / "controller_continuation.json", {**message,
                       "is_user_reply": False})
                event["input_ids"] = feedback([{"kind": "controller_signal", "trace_seq": None,
                                                 "public": message}], message, step, assistant_messages)
                event["input_id"] = event["input_ids"][0]
            elif trial.termination is None:
                raise RuntimeError("Accepted nonfinal action produced no public feedback")
        except Exception as error:
            # Preserve any already committed Trial state, never synthesize a tool error.
            _write(folder / "implementation_error.json", {"error_type": type(error).__name__})
            terminate("implementation_error", "Adapter could not complete recording or dispatch", "unresolved")
        finally:
            event["trace_end_seq"] = len(trial.trace)
            event["canonical_termination"] = trial.termination
            if adapter_termination is not None:
                event["termination"] = deepcopy(adapter_termination)
            adapter_trace.append(event)
            try:
                _write(folder / "private/state_after.json", trial.state)
                _write(folder / "private/trace.delta.json", trial.trace[before_seq:])
                _write(folder / "event.json", event)
                checkpoint(folder)
            except Exception as error:
                terminate("recording_error", "Step records could not be completed; run is ineligible for evaluation", "unresolved")
                event.update(termination=deepcopy(adapter_termination), canonical_termination=trial.termination,
                             trace_end_seq=len(trial.trace))
                _write(private / "recording_error.json", {"error_type": type(error).__name__, "step": step})
                # If storage remains unavailable, propagate without publishing an eligible record.
                checkpoint()

    checkpoint()
    raw_record = trial.record()
    _write(private / "record.original.json", raw_record)
    _write(private / "state_final.json", trial.state)
    recorded_requests = sum(item["request_attempted"] for item in inference)
    complete = bool(recorded_requests) and known_calls == recorded_requests
    coverage = "complete" if complete else "partial" if recorded_requests else "not_measured"
    end_to_end = max(0.0, trial.clock() - trial.started)
    agent_seconds = max(0.0, end_to_end - trial.simulator_seconds)
    usage = {"calls": recorded_requests, "adapter_request_attempts": model_calls, "known_usage_calls": known_calls,
             "input_tokens": prompt_tokens if complete else None,
             "output_tokens": completion_tokens if complete else None,
             "total_tokens": total_tokens if complete else None,
             "known_input_tokens": prompt_tokens, "known_output_tokens": completion_tokens,
             "known_total_tokens": total_tokens, "usage_coverage": coverage,
             "measurement_status": "measured" if complete else coverage,
             "cached_input_tokens": cached_tokens if recorded_requests and cached_known_calls == recorded_requests else None,
             "reasoning_tokens": reasoning_tokens if recorded_requests and reasoning_known_calls == recorded_requests else None,
             "known_cached_input_tokens": cached_tokens, "known_reasoning_tokens": reasoning_tokens,
             "cost_usd": None, "cost_basis": "API ledger records standard-rate estimate and conservative bound separately",
             "request_wall_seconds": request_seconds}
    record = deepcopy(raw_record)
    record.update(run_type="model_agent_with_hybrid_user" if trial.simulator_mode == "hybrid" else "model_agent_with_scripted_user",
                  model={"served_name": model}, agent_inference=inference,
                  agent_adapter={"version": VERSION, "native_context_length": 1050000,
                                 "max_output_tokens_including_reasoning": max_tokens,
                                 "endpoint": ENDPOINT, "reasoning_effort": "low",
                                 "public_history": "complete", "opaque_prior_reasoning_replayed": False,
                                 "provider_assistant_phases_preserved": True,
                                 "provider_commentary_executed_or_delivered": False,
                                 "action_selection": "unique final_answer or sole unphased message",
                                 "max_retries": 0, "json_repair": False,
                                 "history_truncation": False, "structured_decoding": "Responses JSON mode",
                                 "tool_interface": "Sarj four-action JSON in text, not native function calling"})
    record["metrics"].update({key: value for key, value in usage.items() if key not in ("calls", "known_usage_calls")},
                             agent_inference_attempts=model_calls, agent_wall_seconds=agent_seconds)
    record["adapter_termination"] = deepcopy(adapter_termination)
    end = next((entry["payload"] for entry in reversed(trial.trace) if entry["kind"] == "termination"), {})
    if adapter_termination is None:
        attribution = (None if trial.termination == "final" else "budget_exhausted" if trial.termination == "budget_exhausted"
                       else "behavior_requires_review" if trial.termination == "agent_error" else "unresolved")
        adapter_termination = {"status": trial.termination, "reason": end.get("reason", ""), "failure_attribution": attribution}
    input_evidence = {kind: {"created": sum(item["kind"] == kind for item in inputs),
                            "included_in_request_attempt": sum(item["kind"] == kind and bool(item["attempted_at_steps"]) for item in inputs),
                            "processed": sum(item["kind"] == kind and bool(item["processed_at_steps"]) for item in inputs)}
                      for kind in ("tool_result", "user_reply", "controller_signal")}
    summary = {"task_id": trial.task["task_id"], "adapter": VERSION, "termination": adapter_termination,
               "canonical_termination": trial.termination,
               "final_answer": trial.final_answer if trial.termination == "final" else None,
               "model_calls": recorded_requests, "adapter_request_attempts": model_calls,
               "model_responses_with_usage": known_calls, "agent_steps": trial.steps, "tool_calls": trial.tool_calls,
               "user_turns": trial.user_turns, "commit_count": sum(entry["kind"] == "commit" for entry in trial.trace),
               "state_unchanged": _same(trial.state, trial.initial_state), "agent_usage": usage,
               "interpreter_usage": deepcopy(getattr(trial.interpreter, "usage", {})),
               "end_to_end_wall_seconds": end_to_end, "agent_wall_seconds": agent_seconds,
               "simulator_wall_seconds": trial.simulator_seconds, "input_evidence": input_evidence,
               "automatic_retries": 0, "history_truncated": False, "json_repair": False,
               "provider_commentary_messages": sum((event.get("phase_selection") or {}).get("commentary_count", 0)
                                                    for event in adapter_trace),
               "provider_commentary_executed_or_delivered": False,
               "factual_grounding": None, "semantic_review": "pending", "benchmark_task_score": None,
               "canonical_record": "record.json"}
    eligible = trial.termination != "infrastructure_error"
    reason = "Recording complete; eligible for original checks, semantic review still required" if eligible else adapter_termination["reason"]
    summary.update(evaluation_eligible=eligible, evaluation_ineligibility_reason=None if eligible else reason)
    # Publish eligibility last: any failure before the final write leaves an
    # explicitly ineligible record (or no parseable record), never a scored one.
    record.update(evaluation_eligible=False, evaluation_ineligibility_reason="Recording completion pending")
    _write(root / "record.json", record)
    _write(root / "summary.json", summary)
    record.update(evaluation_eligible=eligible, evaluation_ineligibility_reason=None if eligible else reason)
    _write(root / "record.json", record)
    return summary
