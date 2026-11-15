"""One sequential agent loop over trusted, independently versioned trial sessions.

Sessions own domain state, action contracts, event ordering and native evidence.
This driver owns model invocation, failure attribution, cleanup and call accounting.
It never converts one pack's permission or grading semantics into another's.
"""

import time

from runtime.contracts import (
    AgentBudgetExceeded,
    AgentProtocolError,
    TaskDefinitionError,
    TrialSession,
)

from runtime.telemetry import span

DRIVER_VERSION = "sarj-sequential-session-v2"


def _dispatch_metadata(action, view):
    """Observability never validates or repairs the action submitted to a pack."""
    stage, attributes = "sarj.action", {"sarj.operation.scope": "parent_dispatch"}
    try:
        kind = action.get("type") if isinstance(action, dict) else None
        if not isinstance(kind, str):
            kind = "invalid"
        stage = {"tool_call": "sarj.tool", "ask_user": "sarj.user"}.get(kind, stage)
        attributes["sarj.action.type"] = kind if kind in {
            "tool_call", "ask_user", "assistant_message", "final"} else "invalid"
        declared = {t.get("name", t.get("function", {}).get("name"))
                    for t in view.get("tools", []) if isinstance(t, dict)}
        if kind == "tool_call" and isinstance(action.get("name"), str):
            attributes["sarj.tool.name"] = action["name"] if action["name"] in declared else "unknown"
    except Exception:
        # Malformed actions still go to the original pack's validator unchanged.
        pass
    return stage, attributes


def run_session(session: TrialSession, agent):
    """Drive a fresh session once; retain actual state even after agent failures.

    Transport retries are outside this loop. A rejected action is never repaired
    or replayed here. Native sessions remain responsible for post-inference and
    pre-dispatch budget checks, including committed-but-unobserved writes.
    """
    calls, record, epoch, recording_failure = 0, None, None, None
    try:
        if not callable(agent):
            raise TaskDefinitionError("agent must be callable")
        while True:
            try:
                consume = getattr(session, "consume_session_reset", None)
                boundary = consume() if consume else None
                if boundary is not None:
                    reset = getattr(agent, "reset_session", None)
                    if reset is None and hasattr(agent, "transport"):
                        raise TaskDefinitionError("Stateful model adapter cannot reset its conversation")
                    if reset is not None:
                        with span("sarj.session_reset"):
                            reset(boundary)
                if not session.advance():
                    break
                view = session.public_view()
                # A trusted backend, never model text, declares a fresh model
                # conversation. Budgets and audit accounting span the reset.
                current = getattr(session, "model_context_epoch", lambda: 1)()
                if epoch is not None and current != epoch:
                    reset = getattr(agent, "reset_context", None)
                    if not callable(reset):
                        raise TaskDefinitionError("Agent adapter cannot honor a fresh-session handoff")
                    with span("sarj.session_reset", {"sarj.session_number": current}):
                        reset()
                epoch = current
            except Exception as exc:
                session.stop(
                    "infrastructure_error",
                    "Trial backend failed: " + type(exc).__name__,
                    origin="backend",
                )
                break
            calls += 1
            action, failure, receipt_failed = None, None, False
            with span("sarj.agent", {"sarj.agent.call": calls, "sarj.backend": session.backend_id}) as agent_span:
                try:
                    action = agent(view)
                except AgentBudgetExceeded as exc:
                    failure = "agent_budget"
                    session.stop("budget_exhausted", str(exc), origin="agent_budget")
                    break
                except AgentProtocolError as exc:
                    failure = "agent_protocol"
                    session.stop("agent_error", str(exc), origin="agent_protocol")
                    break
                except Exception as exc:
                    failure = "agent_adapter"
                    session.stop("infrastructure_error", str(exc), origin="agent_adapter")
                    break
                finally:
                    agent_span.set_attributes({"sarj.status": "error" if failure else "returned",
                                               "sarj.failure_attribution": failure})
                    try:
                        from runtime.receipts import call_receipt, save
                        receipt = call_receipt(agent, view, action=action, error=failure)
                        correlation = agent_span.correlation()
                        if correlation:
                            receipt["telemetry"] = correlation
                        observer = getattr(session, "observe_agent_call", None)
                        if observer is not None:
                            observer(receipt)
                        receipt_dir = getattr(agent, "receipt_dir", None)
                        if receipt_dir is not None:
                            save(receipt_dir / f"call-{calls:04d}" / "delivery.json", receipt)
                    except Exception as exc:
                        receipt_failed = True
                        agent_span.set_attributes({"sarj.status": "error", "sarj.failure_attribution": "recording"})
                        recording_failure = "Inference recording failed: " + type(exc).__name__
                        session.stop("infrastructure_error", recording_failure, origin="recording")
            if receipt_failed:
                break
            try:
                stage, attributes = _dispatch_metadata(action, view)
                with span(stage, attributes):
                    started_dispatch = time.monotonic()
                    try:
                        session.step(action)
                    finally:
                        if isinstance(action, dict) and action.get("type") == "ask_user":
                            exclude = getattr(agent, "exclude_user_dispatch_time", None)
                            if callable(exclude):
                                exclude(time.monotonic() - started_dispatch)
            except Exception as exc:
                # No replay to reconstruct a potentially committed operation.
                session.stop(
                    "infrastructure_error",
                    "Trial backend failed: " + type(exc).__name__,
                    origin="backend",
                )
                break
        retain = getattr(session, 'retain_agent_evidence', None)
        if callable(retain):
            try:
                retain(agent)
            except Exception as exc:
                # A failed audit export must not discard already committed
                # state or accidentally turn incomplete evidence into a score.
                recording_failure = "Agent evidence recording failed: " + type(exc).__name__
                session.stop("infrastructure_error", recording_failure, origin="recording")
        record = session.record()
        if recording_failure is not None:
            record.update(termination="infrastructure_error", error=recording_failure, task_success=None)
        metrics = record.setdefault("metrics", {})
        metrics["agent_calls"] = calls
        coverage = metrics.setdefault("measurement_coverage", {})
        coverage["agent_calls"] = calls
        coverage.setdefault("usage_reported_agent_calls", 0)
        coverage.setdefault("cost_reported_agent_calls", 0)
        record["execution_runtime"] = {
            "driver": DRIVER_VERSION,
            "backend": session.backend_id,
        }
    finally:
        try:
            session.close()
        except Exception:
            if record is None:
                raise
            record.update(
                termination="infrastructure_error",
                error="Trial session cleanup failed",
                task_success=None,
            )
    return record
