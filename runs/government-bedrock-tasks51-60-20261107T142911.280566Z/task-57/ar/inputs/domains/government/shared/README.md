# Shared government utilities

These modules remove repeated infrastructure across the government task packages. They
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

Tasks 11–20 and 22–30 use [workspace.py](workspace.py), [workspace_checks.py](workspace_checks.py), [workspace_conditions.py](workspace_conditions.py) and [workspace_snapshot.py](workspace_snapshot.py). The shared bilingual catalogs expose generic document reads, workbook inspection and actual immutable bundles. No tool reads private expected results. Dependencies: [pinned versions](../../../configs/government-workspace-requirements.txt).
