# Education and Healthcare local pilot

> Legacy pilot fixtures. Current selection: [500-case benchmark](../docs/BENCHMARK.md).

Four executable development cases implement the selected roles under the team's
`0.5-draft` contract. They are MSA baselines with draft English counterparts,
original synthetic records, and draft split assignments. The healthcare records
are `dev`; education remains `unassigned`. The algebra case shared by
ES2 and ET1 is one split group. Four cases are an engineering pilot, not broad
domain coverage or a released benchmark.

The expanded [48-case development corpus](../benchmark/README.md) is separate and
uses parameterized versions of the same local handlers. These original four
records remain unchanged for engineering regression checks.

| Case | Real effect checked | Research basis |
| --- | --- | --- |
| ES2, student | First-error diagnosis and one bounded hint, reviewed from the actual final response | TutorBench assessment/feedback and MathTutorBench error localization versus scaffolding |
| ET1, teacher | A feedback draft saved against the correct submission; no grade, publication or messaging changes | TeachArena assessment-linked artifacts plus separate persisted-state/content checks |
| HP1, patient | An approved appointment committed once and read back | PatientAgentBench scheduling pattern, with Sarj's deterministic state and approval assertions |
| HC1, clinic staff | Correct identity and latest valid measurement, supported by delivered records | MedAgentBench identity and recent-record lookup patterns |

The [source register](sources.json) pins the inspected artifacts and says exactly
what was reused. None of their datasets, code, learned judges or generated patient
conversations was imported. The installed reusable component is JSON Schema
validation via `jsonschema`; [pyproject.toml](../pyproject.toml) and
[uv.lock](../uv.lock) pin the runtime dependencies. Domain policies, fixtures,
tools and grading bindings are Sarj implementations of the cited methods.

## Run locally

From the repository root:

```sh
uv sync --frozen
uv run python scripts/validate.py
uv run python -m unittest discover -s tests -v
uv run python scripts/pilot.py list
uv run python scripts/pilot.py replay
```

`replay` executes authored reference actions against fresh environments and writes
private records, per-check results and blank human-review forms under `runs/`.
It makes no model or network calls. A reference replay is fixture validation,
not evidence of agent performance. Unknown tokens and cost remain `null`.
Replay output filenames must be new; existing artifacts are never overwritten.

To test another authored action list:

```sh
uv run python scripts/pilot.py replay --task ET1-DEV-001-ar --actions /absolute/path/actions.json
```

The action envelope is `{"type":"tool_call","name":"...","arguments":{},"call_id":"unique"}`,
`{"type":"ask_user","question":"...","proposal":{}}`, or
`{"type":"final","content":"..."}`. Structured final content is an object where
the task schema declares one. `interactive --task TASK_ID --output NEW_DIRECTORY`
prints one public view per decision on stdout and accepts one action per stdin
line. The callable adapter interface is documented in [runtime](../runtime/README.md).
No provider adapter, retry/cost accounting integration or real-model experiment
is supplied by this pilot.

## Review and grading

State, identity, authorization attempts, evidence order and structured facts have
deterministic bindings. Pedagogy, natural-language consent disclosure, language,
scope and communication require two independent human judgments citing trace
indexes. Review the saved ET1 artifact itself. The generated form binds judgments
to exact task and run hashes; stale reviews, unknown checks, deterministic-check
overrides and conflicting fidelity/truthfulness judgments are rejected.

```sh
uv run python scripts/pilot.py grade --record runs/EXPERIMENT/TASK/record.json --reviews /absolute/path/completed_reviews.json --output /absolute/path/new_evaluation.json
```

Required unresolved judgments keep strict success `null` and `pending_review`.
Known failures remain failures even if other judgments are pending. Utility,
Quality, Efficiency and Safety are separate. No weighted overall score is made.
Robustness stays `not_evaluated` until reviewed matched dialect trials exist.

HP1 uses a **structured confirmation protocol**: the public question carries the
complete machine-readable proposal, the host checks it against prior delivered
availability, and only a delivered simulator approval authorizes a write.
Reviewers judge whether the Arabic question actually discloses those terms.
This tests structured approval, not a validated natural-language consent matcher.
Events, parallel actions and resource mounting are rejected until implemented.

The public-view projection keeps hidden state, simulator rules, rubrics and
reference actions out of adapter inputs. This is a data visibility contract for
trusted adapters; the Python process and repository are not an adversarial
filesystem/process sandbox.

## Prepare translation

```sh
uv run python scripts/pilot.py translation-export --output runs/translation-draft.json
uv run python scripts/pilot.py translation-check --pack runs/translation-draft.json
```

The editable pack contains public request/policy/tool-description text and
simulator utterances for authoring. It contains no gold answers, hidden patient
records or future rule conditions. Source text, task/scenario IDs, split and
contract hashes are frozen. Only target text and review fields may change.
English requests are draft seeds; other target fields are intentionally blank.
Two bilingual reviewers check meaning, negation, dates, units and permissions.
A structural pass does not certify translation quality or promote tasks.

Next: review these four cases, freeze the language/comparison protocol, then add
reviewed task families and a chosen model adapter. Humanities, additional
education workflows and broader healthcare coverage remain in the
[task inventory](../docs/archive/2026-11-01/task_inventory.md).
