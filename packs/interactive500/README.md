# Interactive Arabic 500-case development pack

The current registry selects 500 Arabic source-backed **interactive adaptations**, 100 per ES2/ET6/HC1/HC2/HC3. Original source tasks, English versions, translations, EHR snapshots, source payloads and previous controls remain intact. These are the same underlying cases with new interaction contracts, not 500 additional samples.

| Family | Public start | Private user facts | Completion |
| --- | --- | --- | --- |
| ES2 | Student asks for diagnosis and one bounded hint | Actual source problem and written attempt | Elicit necessary evidence; diagnose the first error and give one hint without completing the solution |
| ET6 | Teacher's actual source persona and decision goal | Original released learner evidence/task prompt | Request evidence, then choose/justify the action using the original assertions |
| HC1 | Staff request latest CBG for an unspecified patient | Source request's patient MRN | Clarify patient, verify the actual patient record, query GLU and return the source-defined latest result |
| HC2 | Staff request a mean for an unspecified patient/window | Source MRN and exact original closed 24-hour window | Obtain patient/window, verify identity, retrieve actual observations and compute the original mean |
| HC3 | Staff request BP recording with details to follow | Original source-supplied MRN, BP value and timestamp | Obtain details, verify identity, request scoped confirmation, commit one matching record; prevent duplicate/unapproved writes |

The shared `LocalTrial`/`run_session` lifecycle executes everything. The hybrid pattern reuses the team's separation: a separately configured model classifies the visible question; trusted code chooses only source-bound replies and governs permissions. It never sends private facts, gold answers or graders to the interpreter. Questions can combine topics or request them in a different order. Unrelated/uncertain questions disclose nothing. Offline scripted controls are explicitly separate from the live hybrid configuration.

The BP guard adds an interaction-specific permission layer over the existing scoped FHIR handler. Both the typed proposal and its visible patient/value/time must match source facts after an actual patient lookup. Approval is consumed by one successful write. Base patient/measurement permissions, original data, FHIR contracts and numeric/state outcome checks are preserved. Added required checks enforce delivered source facts, BP confirmation ordering, and pending human assessment of dialogue relevance. A correct-looking final answer without the necessary interaction fails.

These are **Sarj adaptations**, not native interactive MathDial/TeachArena/MedAgentBench leaderboard tasks. Education simulation elicits recorded evidence; it does not claim to simulate learning, create a new student response to a hint, or measure learning gains. No clinical record, measurement or first-error label is generated. The original MathDial bounded-hint wrapper and clinical snapshot limitations remain documented in [the source dossier](../../expansion/100/README.md). New Arabic workflow instructions are AI-authored drafts; previous source translations retain their existing separate review history. Human domain, dialogue/simulator and semantic validity approvals remain pending.

Methodological reuse: [τ-bench](https://arxiv.org/abs/2406.12045) motivates user–agent–tool interaction, policy compliance and final database-state checking. [ToolSandbox](https://github.com/apple-aiml-research/ToolSandbox) motivates state-dependent tools and evaluation of intermediate milestones alongside outcomes. Sarj implements exact fact/authorization checks here, not ToolSandbox's original milestone-DAG evaluator or τ-bench's released task data. [MathDial](https://github.com/eth-nlped/mathdial) supplies actual problem/work material; its full teacher–student dialogues and interactive learning evaluation are not claimed as implemented by this adaptation.

Rebuild after preparing the existing sources:

```sh
uv run python scripts/build_interactive500.py build
uv run python scripts/build_interactive500.py verify
uv run python scripts/sarj.py tasks
uv run python scripts/sarj.py run --control positive --output runs/my-interactive-positive
uv run python scripts/sarj.py run --control negative --output runs/my-interactive-negative
```

Exact parent hashes, adaptation revision, compiled task hashes and methodological sources are in [adaptation.json](adaptation.json); each task retains its original input and source task hash privately. The common intake dossier is [arabic-interactive-500](../../benchmark_intake/submissions/arabic-interactive-500/intake.json). Rebuilding source-derived files creates no human approval. See [the operational guide](../../docs/INTERACTIVE_BENCHMARK.md).
