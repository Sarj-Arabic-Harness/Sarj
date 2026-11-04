# Shared government utilities

These modules remove repeated infrastructure from the ten task packages. They
do not hold administrative facts or choose which answer should pass.

| Module | Responsibility |
|---|---|
| [conditions.py](conditions.py) | Compare Arabic/English catalogs, description coverage, executable schemas and error translations. Task modules keep their own identities, allowed tools, resource bindings and metadata. |
| [grading.py](grading.py) | Verify retained/current input hashes and safe paths; validate supplied human-review identity/digest; run the common grading CLI without overwriting results. Task graders retain source/condition/artifact verification. |

The helpers are included in each strict grader's required input snapshot. Moving
a check into this directory must not remove it from captured dependencies.
Software exporters reuse their grader's input list so the two cannot silently
drift. No helper fabricates ratings or treats AI/fixture labels as human review.

Source-specific HTML/PDF verification remains in each package: different DOM
categories, table layouts and visual transcriptions cannot safely be flattened
into one generic verification rule. The generic document tools and inquiry checks
are already shared in the common runtime/evaluator.
