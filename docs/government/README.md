# Arabic government benchmark

**Ten executable development tasks across six countries.** The working branch is
`government-domain`. The task set is ready for construction review; independent
source/Arabic review, formal model grading and admission remain pending.

| Start here | Purpose |
|---|---|
| **[Task catalog](tasks.md)** | All ten Arabic requests, full sources, tools, references, evaluation protocols and selected model outputs. |
| **[Evaluation guide](evaluation.md)** | Automatic checks, human criteria, strict success, Quality and frozen-run grading. |
| **[Review of the ten tasks](review_10_tasks.md)** | Task-specific strengths, limitations, cleanup findings and the boundary before expanding to 100. |
| [Human review workflow](human_review_guide.md) | Exact frozen materials, answer locations, blank forms and how to submit judgments. |
| [Package layout](package_layout.md) | Where task content, sources, code, evaluation and experiments belong. |
| **[100-task construction plan](expansion_plan.md)** | Eight-country sourcing policy, varied deliverables, evidence/review gates and evaluation-driven harness development. |
| [Expansion research](expansion_research/README.md) | Ten-task deliverable audit, actual form constraints, benchmark-method inspection and Qatar/Kuwait access evidence. |
| [Coverage matrix](coverage_matrix.md) | Current countries, task families, elicited capabilities and gaps. |
| [Construction decisions](construction_batch.md) | Why these procedures and task structures were selected. |
| [Candidate shortlist](candidate_shortlist.md) | Selected candidates and remaining reserves. |
| [Construction blueprint](benchmark_construction_plan.md) / [selection protocol](task_selection_protocol.md) | Source-backed authoring, benchmark reuse, complexity and split methodology. |
| [Review archive](review_archive.md) / [checksum manifest](review_archive.json) | Preserved experiments, failed attempts, software controls and original source captures. |
| [Review register](review_register.json) | Explicit status and dated decisions; software evidence is separate from human approval. |

The model gets a natural Arabic request, minimal Arabic evidence instruction,
execution limits and the offered tools. It retrieves complete retained documents
and chooses its own answer and citations. The reference answer, rubric, source
map and future user updates stay private until an update is actually delivered.
No invented citizen records, government decisions or unavailable source content
are substituted for missing evidence.

Arabic/English conditions change tool documentation and ordinary error prose.
Tool names, schemas, source text, task and grading stay fixed. See
[tool-language conditions](tool_language_conditions.md).

For local maintenance, run `python scripts/audit_government_tasks.py --check-index`
and `python scripts/validate.py`. These make no model calls and do not supply human
ratings. Exact API instructions and results remain linked from each task.

The ten tasks are the current development set. The [100-task allocation](expansion_plan.md)
sets quality-gated construction targets including Qatar and Kuwait; the next step is
source/reuse and legitimate case-input auditing for its ten research slots. These are not 90 approved paraphrases or an already completed benchmark. Historical design packets and experiments remain
available for provenance; the catalog identifies each active package.
