# Reviewing samples and executed responses

Translation-pair review and response grading are separate decisions. Executing
a case or passing a structural check approves neither.

The [latest prepared review queue](../../runs/post-hosted-audit-20261028/final/human-review/INDEX.md)
contains links to all 150 pair forms and 133 unfilled response-semantic templates
from the hosted GPT-4.1 mini run. Its viewer includes full text and actual model
responses. No reviews have been submitted by the automated preparation.

1. Inspect actual public text in the [family pages](../../packs/curated/families/INDEX.md)
   or `curated/PAIR_REVIEW.html`. Complete authoring/review documents include
   private source evidence and grading expectations.
2. Record bilingual equivalence and terminology findings in the existing
   hash-bound forms under `curated/reviews/`. Preparation preserves these notes.
3. Inspect each run's `record.json` and `evaluation.json`. Local traces are in
   `trace`; native team evidence is in `team_record.trace`.
   The [completed full run's response pages](../../runs/full-system-20261026/execution-002/review/INDEX.md)
   contain all 150 actual prompt pairs and 300 actual model outputs, with rejected
   generations clearly distinguished from delivered responses. The public policy,
   tool contracts, budgets and response schemas are included. These private local
   pages include source outcomes and must stay out of evaluated-model inputs.
4. Follow the generated `review_template.json` and cite actual trace indices.
   Curated/local semantic grading requires two independent human reviews; the
   native team pack retains its own review contract.
5. Use `scripts/sarj.py grade` with the appropriate config. Preserve previous
   results and reviewer provenance. Never replay a potentially committed action
   to reconstruct evidence or alter gold criteria to fit a model's response.

Simulator validity needs separate review: check interpretation and authored
learner replies/transitions. A simulator error must not become an evaluated-tutor
failure. Authored state transitions do not establish actual learning gains.

The pre-review report is an execution audit. Semantic and translation decisions
remain pending until genuine human review is supplied.
