# Tasks 71–73 retained development evidence

[Review report](../../docs/government/forms71_73_live_pilot.md) · [Private evaluator correction](../../docs/government/forms71_73_layout_correction/README.md) · [Archive verification](../../docs/government/forms71_73_review_archive.json)

`initial/` contains the six first API trials, including the original Task71 Arabic request rejected before a model response. `followups/` contains the six single bounded repeats selected before followup inference. The original plan and input hashes stayed unchanged through the campaign; `continuation.json` records the owner's refreshed key/environment. The separate one-token access diagnostic is not a benchmark episode.

Within each episode, `api_calls/` contains exact native inputs/outputs, `api_walkthrough.md` explains the sequence, `record.json` binds the trace and state, `inputs/` freezes all source/code inputs, and `artifacts/` contains actual saved files. `final_answer.md` is a readable copy of the literal final model answer, when one exists. PNG previews are derived renderings of the actual latest PDF, not additional model outputs. Original automatic evaluations and blank `review.template.json` files remain unchanged.

`controls/` and `controls_after_correction/` are authored software fixtures, not model answers. They prove a route is executable but do not establish task correctness or government acceptance. The separate correction directory retains original and corrected automatic evaluations with strict replay/overlay provenance. No human review is fabricated and `task_success` remains null.

Official forms/instructions are retained authentic bytes. `case_fixture.json` values are explicitly fictional and authorized by the task owner. They are kept separate from government sources. The model has no government submission, signature or approval operation.
