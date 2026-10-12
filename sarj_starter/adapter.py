"""Example adapter contract. No model API, hidden gold, or sandbox is supplied.

An adapter receives only detached public observations. Implement next_call with
your chosen model/provider later. Tool call parsing is the adapter's job. This
module supplies no LLM and makes no claim about model tool-calling quality.
"""

from typing import Any, Protocol
from .engine import Environment, grade


class AgentAdapter(Protocol):
    def next_call(self, public_view: dict[str, Any]) -> dict[str, Any]:
        """Return {tool: name, args: object}; the public conversation has tool outputs."""
        ...


def run_agent(task, adapter: AgentAdapter, max_steps=30):
    if not isinstance(max_steps, int) or isinstance(max_steps, bool) or max_steps <= 0:
        raise ValueError("max_steps must be a positive integer")
    env = Environment(task)
    terminated = False
    for _ in range(max_steps):
        call = adapter.next_call(env.public_view())
        if not isinstance(call, dict) or not isinstance(call.get("tool"), str):
            raise ValueError("Adapter must return an object with a string tool name")
        env.call(call["tool"], call.get("args", {}))
        if env.public_view()["terminated"]:
            terminated = True
            break
    result = grade(env)
    result["termination"] = "final_answer" if terminated else "budget_exhausted"
    return env, result
