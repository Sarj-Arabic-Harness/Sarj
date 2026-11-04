"""Backend-independent execution and simulation contracts.

Importing these interfaces does not load a domain handler, model SDK or engine.
Trusted packs supply implementations; task data never selects executable code.
"""

from typing import Protocol


class TaskDefinitionError(ValueError):
    """An unsupported or invalid task must not start an agent trial."""


class AgentProtocolError(ValueError):
    """An adapter cannot supply a valid next action."""


class AgentBudgetExceeded(RuntimeError):
    """An adapter reached this trial's public wall-clock budget."""


class TrialSession(Protocol):
    backend_id: str

    def advance(self) -> bool:
        """Check native termination/budgets before another agent decision."""
        ...

    def public_view(self) -> dict: ...
    def step(self, action: dict) -> None: ...
    def stop(
        self, termination: str, reason: str | None = None, *, origin: str
    ) -> None: ...
    def record(self) -> dict: ...
    def close(self) -> None: ...


class UserSimulator(Protocol):
    def respond(self, action: dict, conversation: list) -> dict:
        """Return only a reply; permission grants belong to domain controllers."""
        ...

    def metadata(self) -> dict:
        """Host-only audit and separately measured simulator inference usage."""
        ...

    def close(self) -> None: ...
