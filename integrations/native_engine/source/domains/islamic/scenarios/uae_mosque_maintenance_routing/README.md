# ISL-GI-003-ar: uae mosque maintenance routing

Status: human content approved; runtime/simulator/evaluator integrated; offline software tests passed. Evaluated-agent model runs remain pending. See [batch status](../../../../docs/batch_01.md).

| File | Purpose |
|---|---|
| `task.json` | Public request, private user rules, events, checks and five-axis configuration. |
| `policy.md` | Agent-visible scope and rules, distinguishing sourced facts from synthetic behavior. |
| `tools.json` | Agent-visible contracts for local tools. |
| `db.json` | Private initial state; deep-copy each trial, never expose the entire file. |
| `tools.py` | Local `execute(state, name, arguments) -> ToolResult`; no network. |
| `checks.py` | `CHECKS` mapping for deterministic checks only; rubric checks require human review. |
| `source_notes.json` | Exact official source, dated locator, paraphrases, limitations and synthetic additions. |
| `reference.json` | Private illustrative interaction, final answer and future validation cases. |

The shared `../_support.py` defines argument validation and trace-check helpers. See `../README.md` for the integration/receipt contract. Runtime dispatch, optional interpreter bindings and evaluation registration are deliberately deferred until review. User facts and consent come only from fixed rules; an interpreter can classify questions but cannot author replies or grant permission. Semantic consent/source claims remain human-graded.

MSA is the baseline only. Lebanese/Iraqi full-task variants and paired robustness results are not yet authored. Token usage, cost and call counts are measured from future runs, never filled from estimates here.
