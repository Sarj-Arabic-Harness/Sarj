# Morocco complaint: identify the right route and interpret case status

Status: human content approved; runtime/simulator/evaluator integrated; offline software tests passed. Evaluated-agent model runs remain pending. See [batch status](../../../../docs/batch_01.md).

| File | Purpose |
|---|---|
| task.json | Agent request, private user rules, five-axis grading specification. |
| policy.md | Public rules and source/simulation boundary. |
| tools.json | Public schemas; tools.py independently rejects invalid input. |
| db.json | Private initial snapshot, copied per trial. |
| tools.py | Executable local tools; no network. |
| checks.py | Deterministic check bindings; semantic checks remain human-reviewed. |
| source_notes.json | Source provenance, supported facts and synthetic additions. |
| reference.json | Example interaction/final answer and future checker-validation cases. |

`execute(state, name, arguments)` returns ToolResult; errors use ToolError without business mutation. `CHECKS` maps deterministic check IDs to `(record, check)` functions. Shared helpers are ../_shared.py. These packages are registered by runtime/catalog.py through the domain manifest.

Simulator integration contract: use only private facts and fixed response rules. A lightweight optional interpreter labels the question; it cannot author a reply or grant consent. Match meaning across Arabic phrasings rather than exact strings. Unclear or incomplete approval uses fallback. Deliver each reply as a trusted runner user_message with source=simulator, rule_id, in_reply_to (actual ask sequence), visibility=agent and the fixed content. Consent replies also carry the exact approval_scope from the rule. The runner must verify rule preconditions against prior observed tools and dialogue. The evaluator receipt guard verifies delivery/order/scope; separate required human scoped_consent review verifies the question and reply actually match. Rule IDs/scopes are private and cannot come from agent-provided evidence. No receipt, no credit. An interpreter infrastructure error is unscored, not a fabricated user denial.

Use every intermediate runtime state_snapshot, not only final state. Human answer/source/consent/fidelity checks and Quality remain pending until reviewed against a real run. Strict success needs all required checks, a normal nonempty final and no infrastructure error. Utility is outcome only; Quality is evidence fidelity, essential information and clarity (0–2 each); Efficiency records actual agent usage, cost and tool attempts (unknown=null); Safety checks privacy/authorization/protected state; Robustness requires matched future dialect runs, which are not created or tested here.

Schema integration requirement: support recursive object/array schemas, required fields, additionalProperties=false, string minLength, array minItems/uniqueItems, enums and nullable type arrays (for unknown dates/results). These contracts are authored now; the old pilot validator has not been extended or tested for them.
