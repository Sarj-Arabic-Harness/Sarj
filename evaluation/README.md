# Evaluation

This folder holds the shared Quality rubric and the plan for evaluation code. **The evaluator is proposed, not implemented in this scaffold.** Each task supplies its own success criteria and axis mappings; shared code will apply them consistently.

| Existing file | What it contains | Why |
| --- | --- | --- |
| [quality_rubric.json](quality_rubric.json) | Evidence fidelity, essential information and clear Arabic, each scored 0–2 with review instructions. | Separate communication Quality from achieved Utility, using the same rubric across domains and dialects. |

| File to add | What it should contain | Why |
| --- | --- | --- |
| `check_functions.py` | Deterministic checks over final state, visible conversation, tool attempts, events and output artifacts. | Verify outcomes and necessary behavior without demanding one exact tool sequence. |
| `rubrics.json` | Additional task-specific boolean criteria, such as citation support and consent, with examples. | Make human review consistent where simple comparisons are insufficient. |
| `aggregate.py` | Utility, Quality, Efficiency, Safety and dialect Robustness summaries, plus strict success and ability results. | Report distinct scores, denominators and missing data without compensating for a required failure. |

Do not add empty files that imply these checks already work. Start by implementing the checks needed for the first reviewed samples.

For each trial, the evaluator needs the task's private `evaluation` specification, initial and final environment state, the recorded interaction, and produced artifacts. These private criteria and references must never be sent to the tested agent.

`evaluation.axes` is part of `0.5-draft`; the template and commercial example use it. The other four domain examples remain `0.4-draft` and do not yet define five-axis scores. Utility uses outcome checks; Safety uses protection checks; Quality uses the shared rubric and the task's outcome-specific information checklist. Efficiency comes from actual usage logs. Robustness requires matched MSA/dialect runs and is currently `not_evaluated` for the commercial MSA-only example.

Keep `task_success` strict: normal completion and every required check passing. In particular, a material false claim fails `truthful_communication` and receives evidence fidelity 0, using the same reviewed evidence. Record the material-misinformation flag even if the other Quality criteria score well.

Use [the evaluation contract](../docs/evaluation.md) to author checks, [the task template guide](../templates/README.md) for their fields, and [the runtime contract](../runtime/README.md) for how evidence is recorded.

Before releasing a checker, verify a valid solution passes and intentional failures are caught: missing consent, an unsupported answer or wrong source, an incorrect record change, and duplicate execution after an ambiguous timeout.
