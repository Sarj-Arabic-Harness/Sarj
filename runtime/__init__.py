"""Execution contracts with lazy compatibility exports for the local backend."""

from .contracts import AgentProtocolError, TaskDefinitionError

__all__ = ["AgentProtocolError", "ReplayAgent", "TaskDefinitionError", "run_task"]


def __getattr__(name):
    if name == "ReplayAgent":
        from .replay import ReplayAgent

        globals()[name] = ReplayAgent
        return ReplayAgent
    if name == "run_task":
        from . import runner

        value = getattr(runner, name)
        globals()[name] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
