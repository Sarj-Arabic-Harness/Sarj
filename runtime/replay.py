"""Authored action controls, independent of any domain execution backend."""

from copy import deepcopy

from runtime.contracts import AgentProtocolError


class ReplayAgent:
    """Replay authored actions; this neither invokes nor evaluates an LLM."""

    def __init__(self, actions):
        self._actions = iter(deepcopy(actions))

    def __call__(self, public_view):
        try:
            return deepcopy(next(self._actions))
        except StopIteration as exc:
            raise AgentProtocolError("Replay exhausted before a final action") from exc

    def reset_context(self):
        """Authored controls keep their action cursor, not model memory."""
        pass
