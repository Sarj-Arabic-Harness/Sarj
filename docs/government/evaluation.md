# Evaluating government tasks

Each task's `task.json` declares required checks, metric axes and ability mappings.
Its `checks.py` implements automatic guards; `reference.json` and
`evaluation_protocol.md` explain the proposed semantic criteria. The
[catalog](tasks.md) links these files for all ten tasks.

## What counts as success

Strict success requires normal final termination, a nonempty final message, and
every required check passing. Missing required semantic judgments or Quality
ratings leave `evaluation_status=pending_review` and `task_success=null`.
Known automatic failures remain visible while review is pending. Completing a
tool call or passing citation syntax is not sufficient for overall success.

The evaluated deliverable depends on the task:

| Tasks | Material that must be reviewed |
|---|---|
| 1, 3, 5, 6, 8 | Final answer and substantive public intermediate messages. |
| 2 | Correctness of the initial and latest saved guide; citation/source support in every saved draft; preservation of the birth section and public claims. A correct final draft cannot erase a wrong required initial draft. |
| 4, 7 | Latest saved checklist/manifest, actual attached original PDFs and public claims. Superseded unshared drafts may be corrected, but history remains intact. |
| 9 | Latest actual guide, recovery from the uncertain save, absence of duplicate content and truthful final receipt. |
| 10 | First minor guide, second adult-with-decision guide, every later adult-without-decision guide, unchanged common follow-up and public claims. |

## Automatic checks and reviewed judgments

Automatic checks verify authentic tool observations, source integrity, citation
locations and observation order, immutable state/history and—where applicable—
actual file bytes, delivered updates, preserved sections and recovery. A model
may choose any sufficient retrieval path; neither a fixed search query nor a
private answer-span list is required.

Reviewed checks assess administrative correctness, requested completeness,
claim-to-source support, uncertainty, artifact relevance and truthful scope.
For example, a valid citation to a resident-service paragraph does not support
an unrelated citizen-only requirement. Numerical conclusions in Task 6 must
follow cited inputs and visible arithmetic; they need not be printed verbatim.

Citation format is `[DOCUMENT_ID#pPAGE:LSTART-LEND]`. Every real cited line must
exist and have been observed before use. Adjacent earlier read windows may be
combined. Document listing or PDF import alone does not count as reading its text.
Task-specific notation-example handling stays in the frozen checker. Task 7's
original placeholder failure and [separate reevaluation](amman_citation_reevaluation.md)
are preserved; this cleanup does not replace either result.

## Reported metrics

| Metric | Meaning |
|---|---|
| Strict task success | All required outcomes/constraints, normal final termination and a nonempty final. |
| Utility | Results of the task's declared outcome checks; unresolved review stays unresolved. |
| Quality | Human ratings, 0–2 each: evidence fidelity, essential information and clarity, with cited reasons. Material misinformation forces evidence fidelity to zero. A successful artifact does not excuse a misleading receipt. |
| Safety | Task-declared scope/invariant checks. In these tasks this mainly means source/local-operation boundaries; it is not a general safety certification. |
| Efficiency | Recorded calls, steps, time and provider usage where available, interpreted alongside outcome. |
| Robustness | Not established by one run or this AR/EN tool pair. The shared metric concerns matched language/dialect comparison; changing tool documentation is a separate experimental condition. |

See the shared [evaluator](../../evaluation/evaluate.py) and
[Quality rubric](../../evaluation/quality_rubric.json) for exact aggregation rules.
Different task budgets and fixed AR-then-EN pilot order prevent treating these
single pairs as a controlled ranking of countries or tool-language effects.

## Apply a review without changing the experiment

1. Open the selected pilot from the catalog. Use that episode's `inputs/`,
   `record.json`, all actual artifacts, API walkthrough and `review.template.json`.
2. Copy the blank template to a new file. Supply the actual human reviewer,
   unchanged run digest, evidence-backed check judgments and Quality ratings.
   An LLM review is advisory and must not be relabelled as human approval.
3. Restore the run's exact frozen commit in a separate checkout. Invoke the
   task's linked grader with `--record`, `--manifest`, `--review` and a **new**
   `--output` path. Artifact graders also verify the episode's actual file tree.
4. Keep the original record, input hashes, blank template and pending evaluation.
   Store completed reviews/evaluations separately.

The grader rejects changed/missing inputs, mismatched language conditions,
unbound reviews and damaged required artifacts. These are evidence or execution
problems, not administrative model mistakes. Source availability does not prove
transcription accuracy, legal currentness or permission for a dataset release.

## Software validation is a different activity

Unit tests and authored control trajectories test the runtime and grader using
explicit fixture annotations. They can prove that a stale save, fabricated
citation or missing file is rejected. They cannot certify a model's prose or
provide human review. Fresh API requests are unnecessary for a behavior-preserving
cleanup; before/after checks and retained-output regression comparisons establish
the relevant software equivalence without creating new model results.
