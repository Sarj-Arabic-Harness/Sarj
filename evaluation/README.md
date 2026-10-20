# Evaluation

This folder is for the shared code that decides whether an agent completed a task. **The evaluator is proposed, not implemented in this scaffold.** Each task supplies its own success criteria; shared code will apply them consistently.

| File to add | What it should contain | Why |
| --- | --- | --- |
| `check_functions.py` | Deterministic checks over final state, visible conversation, tool attempts, events and output artifacts. | Verify outcomes and necessary behavior without demanding one exact tool sequence. |
| `rubrics.json` | Versioned criteria for answers and citation support, with pass/fail examples. | Make human review consistent where simple comparisons are insufficient. |
| `aggregate.py` | Completion, safety and ability summaries, with denominators and error counts. | Keep partial diagnostics separate from whether the task passed. |

Do not add empty files that imply these checks already work. Start by implementing the checks needed for the first reviewed samples.

For each trial, the evaluator needs the task's private `evaluation` specification, initial and final environment state, the recorded interaction, and produced artifacts. These private criteria and references must never be sent to the tested agent.

Use [the evaluation contract](../docs/evaluation.md) to author checks, [the task template guide](../templates/README.md) for their fields, and [the runtime contract](../runtime/README.md) for how evidence is recorded.

Before releasing a checker, verify a valid solution passes and intentional failures are caught: missing consent, an unsupported answer or wrong source, an incorrect record change, and duplicate execution after an ambiguous timeout.
