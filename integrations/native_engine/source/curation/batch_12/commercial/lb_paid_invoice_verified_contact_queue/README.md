# COM-TA-030-ar: إعادة نسخة فاتورة إلى البريد المؤكد دون إنشاء دين جديد

B12-v1 content reviewed by the project owner in chat on 2026-11-01. Integration and software validation remain pending.

- `task.json`: public request, private facts, budgets, events and five-axis checks.
- `policy.md`: public source scope, synthetic rules, limits and consent.
- `tools.json` / `tools.py`: public contracts and implemented local handlers.
- `db.json`: private reset snapshot; tools expose only allowed records.
- `source_notes.json`: inspected source, locator, paraphrase and reuse boundary.
- `simulator_rules.json` / `simulator.py`: fixed facts/replies and typed interpretation controller.
- `events.json` / `events.py`: one-shot events and hooks, if used.
- `checks.py`: deterministic checks; human semantic checks remain pending.
- `reference.json`: one acceptable authored path and sample answer, never an enforced sequence.
- `validation_cases.json`: positive, alternative and negative tests to perform after review.

Do not expose whole task/database, reference, source-review notes or evaluator to the agent.
The existing runner needs a deliberate adapter/registry change after approval.

Split remains unassigned; family review and protocol freeze precede evaluation use.
