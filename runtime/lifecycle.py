"""One sequential agent loop over trusted, independently versioned trial sessions.

Sessions own domain state, action contracts, event ordering and native evidence.
This driver owns model invocation, failure attribution, cleanup and call accounting.
It never converts one pack's permission or grading semantics into another's.
"""

from runtime.contracts import (
    AgentBudgetExceeded,
    AgentProtocolError,
    TaskDefinitionError,
    TrialSession,
)


DRIVER_VERSION = "sarj-sequential-session-v2"


def run_session(session: TrialSession, agent):
    """Drive a fresh session once; retain actual state even after agent failures.

    Transport retries are outside this loop. A rejected action is never repaired
    or replayed here. Native sessions remain responsible for post-inference and
    pre-dispatch budget checks, including committed-but-unobserved writes.
    """
    calls, record, epoch = 0, None, None
    try:
        if not callable(agent):
            raise TaskDefinitionError("agent must be callable")
        while True:
            try:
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
            try:
                action = agent(view)
            except AgentBudgetExceeded as exc:
                session.stop("budget_exhausted", str(exc), origin="agent_budget")
                break
            except AgentProtocolError as exc:
                session.stop("agent_error", str(exc), origin="agent_protocol")
                break
            except Exception as exc:
                session.stop("infrastructure_error", str(exc), origin="agent_adapter")
                break
            try:
                session.step(action)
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
            retain(agent)
        record = session.record()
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
