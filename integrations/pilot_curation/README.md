# Selected curation scenarios

This pack runs the 30 selected Islamic-services and commercial-support curation
tasks through the shared `runtime.lifecycle.run_session` driver. It complements
the ten original scenarios in `integrations/pilot_native`.

| File | Purpose |
|---|---|
| `pack.py` | Register `sarj-pilot-curation-ar`; expose sessions, controls, original graders and review templates. |
| `worker.py` | Execute one action at a time in a separate process using the original tools, fixed replies and events. It does not call the evaluated agent. |
| `interpreter.py` | Classify public Arabic questions into bounded intents and evidenced slots. It cannot generate user replies or authorize writes. |
| `source.py`, `source_manifest.json` | Verify selected original task packages and their batch helpers by content hash. |

The original files stay at `integrations/native_engine/source/curation/`.
Task text, database, policy, tool definitions, events, fixed simulator rules and
evaluation checks remain unchanged. Only public resource locations in the parent
catalog are projected to repository-relative paths. The worker/grader receives
the exact original task and database. No Git history, model server or Colab-specific
filesystem is required for software controls.

`scripted` user mode is for authored engineering controls. It accepts exact
reference questions and returns the original fixed replies; other questions get
the authored nonconsenting fallback. Evaluated Inspect agents require `hybrid`:
a separate interpreter receives only public dialogue, public tool contracts,
intent labels and slot types. Private expected values, answers, approval receipts,
rubrics and reference steps are withheld. The original controller independently
checks evidence, observed prerequisites, previous replies and event state before
issuing a fixed reply or consent receipt. Malformed interpretation or transport
failure is an infrastructure error, with no scripted retry.

Each run preserves original trace, state snapshots, event effects, private
interpretations and consent receipts in `curation_record`; interpreter requests,
responses and reported usage are recorded separately in `user_simulator`.
Agent-visible conversations contain only delivered text and tool observations.
Before-tool failures preserve authored event changes and suppress the handler;
after-tool changes are delivered in order. Committed-but-unacknowledged operations
retain their real state and require the agent to recover normally.

The original checks grade deterministic outcomes, constraints and evidence.
Language/quality rubrics remain pending. A known required failure fails the task;
an infrastructure failure stays unscored. Review templates list pending criteria
and bind the record digest, but automatic ingestion of human rubric decisions is
not implemented for this source format. Source content approvals are retained;
live interpreter language validation is still pending. Offline dialect tests use
fake typed interpretations and do not claim live-model robustness.

Run software controls with:

```bash
python -m unittest discover -s tests -p 'test_pilot_curation*.py'
```

These controls exercise all 30 positive trajectories and all 30 empty-answer
negatives, plus consent, event ordering, recovery, record integrity and visibility.
Authored controls are not model performance or human task approval.
