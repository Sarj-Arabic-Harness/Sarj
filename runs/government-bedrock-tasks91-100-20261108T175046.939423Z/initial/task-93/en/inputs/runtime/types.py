"""Small shared interface between the runtime and domain tool implementations."""
from dataclasses import dataclass


class ToolError(Exception):
    """A documented rejection which must not change business state."""

    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code
        self.message = message


@dataclass(frozen=True)
class ToolResult:
    data: dict
    committed: bool = False


class ConstructionError(ValueError):
    """Unsupported or inconsistent task configuration; reject before execution."""


class TrialFinished(RuntimeError):
    """The trial has already ended; further actions are forbidden."""


class SimulatorError(RuntimeError):
    """Simulator infrastructure or interpretation failure; never an agent failure."""
