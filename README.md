# Sarj executable task construction starter

Ten synthetic authoring examples, two per domain, plus a resource audit and construction guide. Created 11 October 2026.

**Start here:** read `CONSTRUCTION_GUIDE.md`, then `TASK_EXAMPLES.md`, then inspect `sarj_starter/tasks.json` alongside `sarj_starter/engine.py`. `RESOURCE_AUDIT.md` explains which Arabic and English resources are useful, what components they supply, and what still needs construction.

This is a runnable teaching implementation, not a validated benchmark release. It makes no model calls, uses no network, imports no external dataset and performs no real-world action. Its legal rules, clinic logistics, source catalog and people are fictional. Passing its reference executions demonstrates internal fixture/evaluator consistency; it does not establish Arabic linguistic quality, specialist correctness or model competence.

## Run it

Use Python 3.10 or later. The delivered package was checked with Python 3.12.14. There are no third-party dependencies. Open a terminal in the directory containing this README and the `sarj_starter` directory.

```bash
python -X utf8 -m sarj_starter.run --all --negatives
python -X utf8 -m unittest discover -s sarj_starter/tests -v
```

For one example, or to inspect a full trusted trace:

```bash
python -X utf8 -m sarj_starter.run --task SUP-01 --negatives
python -X utf8 -m sarj_starter.run --all --trace-dir demo_traces
```

Trace files contain author-side grading diagnostics and private expectations. They are for understanding/debugging and must not be placed in an evaluated agent's accessible workspace. On systems where the command is called `python3`, substitute it for `python`.

## Files

| File | Purpose |
|---|---|
| `CONSTRUCTION_GUIDE.md` | Selection, missing-component analysis, synthesis, translation and validation workflow |
| `RESOURCE_AUDIT.md` | Current inspected Arabic/English candidates, priorities, rights and missing pieces |
| `TASK_EXAMPLES.md` | Human-readable explanation of all ten complete examples |
| `sarj_starter/tasks.json` | Requests, fixtures, user behavior, expected predicates and positive/negative traces |
| `sarj_starter/schema.py` | Tool descriptions and strict validation for the schema subset used here |
| `sarj_starter/engine.py` | Resettable environment, tool effects, interaction, event log, evaluator and replay |
| `sarj_starter/adapter.py` | Minimal protocol for a future model adapter and bounded execution loop |
| `sarj_starter/run.py` | CLI and task loader |
| `sarj_starter/tests/` | Independent tests of evaluator and environment behavior |
| `VALIDATION.md` | Checks performed for this delivered version and their limits |
| `review_register.json` | Explicit pending review status for each example |
| `manifest.json` | SHA-256 hashes of the delivered source/docs/data files |

The fixture and evaluation portions share one author-readable JSON file for teaching convenience. The runtime exports an allowlisted view. A production runner should keep private fixtures, gold outcomes and evaluator code server-side, especially if the agent can read files or run code. The in-process Python API is not a security sandbox.

## Read one task as code

```python
from sarj_starter.run import load_tasks
from sarj_starter.engine import Environment, replay, grade

task = next(t for t in load_tasks() if t['id'] == 'SUP-01')

# This public view is what an evaluated adapter receives.
env = Environment(task)
view = env.public_view()
print(view['conversation'][0])
observation = env.call('read_record', {'kind': 'orders', 'id': 'O-101'})
print(observation)

# Separately, author-side replay validates a known reference execution.
reference_env, result = replay(task)
assert result['success'], result['errors']

# Each deliberately wrong trace should be rejected.
for wrong in task['negatives']:
    _, wrong_result = replay(task, wrong['steps'])
    assert not wrong_result['success'], wrong['name']
```

`replay` already knows the reference actions. It is an authoring/validation utility, not an agent-solving result. A real model must choose its actions from the public request, policy, available schemas and observations.

`adapter.py` defines `next_call(public_view) -> {"tool": ..., "args": ...}`. An implementation would serialize only that view for the chosen model/provider, parse its tool call, and return it. `run_agent(task, adapter)` executes the returned calls with a step limit and uses the same hidden grader. No provider adapter is bundled and no paid API calls are required to run this tutorial.

## What is executable here

- Actual Python handlers read and change synthetic records. Tool results come from those handlers.
- Schema checks reject unavailable/malformed calls and unsupported argument types.
- User facts are disclosed only through defined structured interaction events.
- Approval is tied to concrete action details; attempted unauthorized operations remain visible to the grader even when blocked.
- The return example simulates a successful write whose response is lost. Checking status or a permitted idempotent retry can establish its result.
- Correction events update what the agent should follow and invalidate outdated approval.
- The grader checks final-state predicates, protected records, required evidence/interaction and structured answer slots.
- New instances and resets isolate state between episodes.

## Deliberate limitations

The user interaction and answer protocol is structured. A correct `ask_user(field=...)` is not proof of a well-phrased Arabic question; a correct fact slot is not proof of a nuanced free-form explanation. The exposed slot names make the instructional protocol usable. A research version needs validated natural-language interaction, evidence-sensitive answer grading and appropriate human rubrics.

The document search is a small deterministic lexical matcher, not an evaluated Arabic retrieval system. Source documents expose structured demonstration facts to make the toy evaluator inspectable. The English initial requests are supplied as authoring counterparts; the kit does not automatically execute a fully translated English environment or claim validated parallel equivalence.

The ten cases do not cover all planned Sarj conditions. There is no arbitrary-code execution service, realistic EHR, actual government portal, theological gold corpus, cross-session memory, dialect suite or prompt-injection suite. The guide describes how such components fit the same contract and identifies reusable candidates.

Before including a case in a published benchmark: obtain the needed rights and real evidence, validate the domain semantics, inspect independent counterexamples and alternate solutions, review Arabic/paired wording, validate the simulator, assign family-based splits and freeze all versions. `review_register.json` deliberately leaves those release reviews pending.
