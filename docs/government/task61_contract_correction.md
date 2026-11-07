# Task 61 output-field correction

During the initial Tasks 61–70 pilot on 2026-11-07, an authoring review found that a readability edit had inserted spaces into two public JSON field names. The frozen request says `school_or_under 6_first 3_mad` and `father_orphan_first 3_mad`; the private contract and authored controls use `school_or_under6_first3_mad` and `father_orphan_first3_mad`.

This is a construction defect. A model must not be penalized for following the spaced public names. The initial pair remains retained as a development trial with this limitation. Neither condition is selected as the current Task 61 pilot.

Before any corrective inference, the plan is to restore the exact names in the public request, add a regression check tying those names to the private contract, and run one new Arabic/English pair with the same model, sources, tools, limits and evaluation. The original cohort's frozen inputs remain unchanged while it runs. No response or artifact will be edited. The corrective pair is selected because the public contract changes, regardless of its outcome.

Correction, verification and new pilot evidence will be appended here after completion. No human approval is claimed.
