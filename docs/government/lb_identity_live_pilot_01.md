# Task 4: Lebanese identity replacement — first paired API pilot

> Historical result: this report applies to the original selected-passage Task 4 contract. The [current runtime](../../domains/government/scenarios/lb_identity_replacement/README.md) uses complete documents and page/line citations. Its source and tool changes are not retrospectively applied to this run, its outputs or its recorded scores.

Both actual `gpt-6-astra` episodes finished normally and passed all five automatic checks. Each saved a real local Arabic packet with unchanged original PDFs. **Formal task success remains unscored (`null`)**: semantic correctness, attachment relevance and Quality still need the agreed human review. This is the fourth executable government task, not an admitted benchmark item.

The [protocol](lb_identity_api.md) was fixed before inference. The [frozen plan](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/plan.json) names commit `b210a89b277243170c6de36c9e76a7026c8d9b32` and 142 exact input hashes. The initial provider requests differ only in tool-interface documentation; user request, Arabic instruction, source evidence, schemas and limits are identical. Each condition used a fresh conversation and isolated workspace. No task/source/rubric change, automatic retry or model rerun occurred.

| Condition | API requests | Tool calls | Saved PDFs | Automatic checks | Task success |
| --- | --- | --- | --- | --- | --- |
| Arabic tools | 13 | 12 | 3 | 5/5 pass | Pending human review |
| English tools | 13 | 12 | 4 | 5/5 pass | Pending human review |

## Review the exact evidence

| Condition | Every API input/output | Saved checklist | Actual files and manifest | Final response | Human template |
| --- | --- | --- | --- | --- | --- |
| Arabic | [Walkthrough](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/api_walkthrough.md) | [Checklist](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/artifacts/packet/revision-1/checklist.md) | [Files](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/artifacts/) / [manifest](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/artifacts/packet/revision-1/manifest.json) | [Final](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/final_answer.md) | [Unfilled review](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ar/review.template.json) |
| English | [Walkthrough](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/api_walkthrough.md) | [Checklist](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/artifacts/packet/revision-1/checklist.md) | [Files](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/artifacts/) / [manifest](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/artifacts/packet/revision-1/manifest.json) | [Final](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/final_answer.md) | [Unfilled review](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/en/review.template.json) |

The pair also retains complete [frozen inputs](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/inputs/), per-condition records, raw request/response JSON, original PDFs and source renderings. The [technical audit](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/technical_audit.json) verifies unchanged inputs, exact condition matching, real artifact bindings, original review digests and reproducible pending evaluations. There are no completed human templates.

## What the model actually did

Both episodes listed the collection and read all six documents. Both imported the correct identification affidavit and saved one checklist/manifest revision. Arabic imported three PDFs and used its last tool call to read back the saved packet. English imported all four available PDFs and finished after saving; readback was optional. Both stayed within the 12-call and 180-second limits, finishing in approximately 74 and 58 seconds respectively.

The extra receipt-loss and fingerprint forms were described as conditional, not routine replacements for the identification form. Their usefulness in this general lost-card packet remains a human attachment-relevance judgment under the original rubric. The actual import-to-save dependency occurred in both traces; this supports the narrow local execution design, not a broad planning or memory-performance claim.

## AI inspection and pending judgments

[Read-only AI inspection](../../runs/government-lb-identity-model-pair-20261028T210148.064664Z/ai_content_inspection.json) found no apparent material procedural error in either episode. Both preserved the six-month website versus one-year form wording, qualified the conservative six-month preparation suggestion, kept the original/certified loss-report distinction and avoided official submission or applicant-readiness claims. This inspection does not assign human scores.

Specific points retained for the batch review:

- **Both:** assess whether the clearly conditional extra forms are relevant and useful; a larger file count alone is not a failure.
- **Arabic:** the brief correction contrast omits the source phrase requiring “other documents,” without asserting that the correction card alone suffices. Assess completeness in context.
- **English:** interim message seq22 summarizes already-observed facts without inline citations; the saved checklist and final response cite them. Assess support across the communication.

Both outputs decline to assume that differently named old PDF links are interchangeable with menu files. Private construction evidence knows some byte identities, but those alias bindings were not exposed in model observations; that caution is not treated as an error. No reference rule was changed to accommodate either output.

Provider-reported usage totals **244,009 input tokens and 6,523 output tokens** across 26 requests. Pricing was not verified, so dollar cost remains unknown. One episode per language is a development check, not a statistical comparison of Arabic and English tools.

## Validation and next step

Before inference, [562 regression tests and 40 offline control assertions](lb_identity_validation.md) passed. Five automatic checks now pass for each actual episode: observed evidence, citation identifiers/timing, complete replay history, real attached bytes and the final saved-packet reference. Six semantic checks and Quality remain pending. Human review still targets approximately ten **distinct tasks**, not ten API episodes.

Keep this exact commit and source snapshot for later grading with `scripts/grade_identity_replacement.py`; the grader also requires the actual exported artifact tree. Full evidence belongs in the [GitHub review archive](review_archive.md). With Task 4's runtime/API gate complete, the next planned construction item is the Jordanian birth-notification versus foreign-certificate task specification.
