# Evaluation

This folder holds the team's shared Quality rubric and the implemented evaluator for the four [local pilot cases](../pilot/README.md). `education.py` and `healthcare.py` bind deterministic assertions. `check_functions.py` combines those results with two independent evidence-cited human reviews; `aggregate.py` reports explicit denominators. Rule strings are never executed. Legacy examples do not acquire executable graders merely by sharing the format.

| Existing file | What it contains | Why |
| --- | --- | --- |
| [quality_rubric.json](quality_rubric.json) | Evidence fidelity, essential information and clear Arabic, each scored 0–2 with review instructions. | Separate communication Quality from achieved Utility, using the same rubric across domains and dialects. |

| Component | Responsibility | Why |
| --- | --- | --- |
| `check_functions.py` | Task/run binding, human-review validation, strict success and five-axis records. | Pending judgments stay pending; fidelity and truthfulness share one judgment. |
| `education.py`, `healthcare.py` | Explicit deterministic task bindings, with evidence for manual criteria. | Check actual state, attempted access and delivered observations; allow equivalent paths. |
| `aggregate.py` | Strict, Utility and Safety denominators plus reviewed Quality count. | No blended score; dialect Robustness remains not evaluated. |

The task-specific boolean rubrics are authored inside each pilot task; no uncalibrated automatic prose judge is used. Generated review forms have blank votes and bind to exact run/task hashes. Tests use explicitly synthetic review records only; those are not independent reviews of the pilot.

For each trial, the evaluator needs the task's private `evaluation` specification, initial and final environment state, the recorded interaction, and produced artifacts. These private criteria and references must never be sent to the tested agent.

`evaluation.axes` is part of `0.5-draft`; the template and commercial example use it. The other four domain examples remain `0.4-draft` and do not yet define five-axis scores. Utility uses outcome checks; Safety uses protection checks; Quality uses the shared rubric and the task's outcome-specific information checklist. Efficiency comes from actual usage logs. Robustness requires matched MSA/dialect runs and is currently `not_evaluated` for the commercial MSA-only example.

Keep `task_success` strict: normal completion and every required check passing. In particular, a material false claim fails `truthful_communication` and receives evidence fidelity 0, using the same reviewed evidence. Record the material-misinformation flag even if the other Quality criteria score well.

Use [the evaluation contract](../docs/evaluation.md) to author checks, [the task template guide](../templates/README.md) for their fields, and [the runtime contract](../runtime/README.md) for how evidence is recorded.

Before releasing a checker, verify a valid solution passes and intentional failures are caught: missing consent, an unsupported answer or wrong source, an incorrect record change, and duplicate execution after an ambiguous timeout.
