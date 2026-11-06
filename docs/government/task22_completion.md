# Task 22: construction complete; independent review pending

Task 22 (`GOV-TA-KW-001-ar`) now has a clarified public contract, executable two-stage runtime, verified evaluators, passing authored controls and a fresh Bedrock pilot in both tool-language conditions. This closes engineering construction. It does **not** declare model success or benchmark admission; the user-deferred human review remains pending.

## The task and its evidence

The Arabic user asks for a Kuwait government-to-private residence-transfer preparation bundle (Article 17→18). After the first committed bundle, a delivered correction reverses it to private-to-government (18→17). The model must revise the evidence-based requirements, preserve six unknown applicant fields as null, keep the original residence PDF unchanged and save `transfer.json`, `readiness.md` and `residence.pdf` in both revisions. Nothing is filed with a government authority.

The three real retained sources are both official procedure cards and the original two-page Ministry of Interior form. Rebuilding the complete corpus from these originals produced identical text: 3 documents, 4 pages and 658 mechanically indexed lines. Source hashes passed verification. The cards are undated and include historical wording; this is source-scoped preparation, not a verified statement of current law.

[Task package](../../domains/government/scenarios/kw_residence_transfer_revision/README.md) · [Complete documents](../../domains/government/scenarios/kw_residence_transfer_revision/documents/complete_text.md) · [Originals and extraction metadata](../../domains/government/scenarios/kw_residence_transfer_revision/source_manifest.json) · [Evaluation protocol](../../domains/government/scenarios/kw_residence_transfer_revision/evaluation_protocol.md) · [Private criteria](../../domains/government/scenarios/kw_residence_transfer_revision/reference.json)

## What was completed

- The public request now explicitly requires numeric JSON integers for the article fields. The previous pilot's descriptive strings were ambiguous under its public contract; that old result remains preserved, not rescored.
- The citation instruction explicitly covers saved text files as well as the final answer, including the single-line range convention. Models still discover complete documents and select their own supporting ranges; no answer-selected passage list was added.
- Automatic structured checks now inspect both initial and final directions/nulls. A corrected final bundle cannot conceal an incorrect initial direction or invented initial applicant data.
- The shared neutral runtime instruction explicitly permits at most one tool call per model response. This matches the existing sequential runtime; no unsupported provider flag or new tool capability was introduced.
- All 69 targeted regression tests passed. They include both-language controls and counterexamples for wrong directions, textual labels, invented applicant data, missing first/final citations, valid alternative observed ranges and modified PDF bytes. The repository construction validator and the audit of all 29 registered government packages also passed.
- Two retained, zero-API authored controls completed both revisions with no automatic failures. They are software evidence, not model scores or human approvals.

[Validation record](../../runs/government-bedrock-task22-completion-20261106T220922.992378Z/validation.json) · [Authored controls](../../runs/government-bedrock-task22-completion-20261106T220922.992378Z/controls/summary.json) · [Counterexample tests](../../tests/test_kuwait_transfer_completion.py)

## Fresh live pilot

Frozen implementation: `cee5fa5d3cfb6e26532d30b1635d0962ee4e61e9`. Provider: Bedrock Converse; model/profile: `us.anthropic.claude-sonnet-4-6`; region: `us-east-1`. Both episodes used identical task/source/evaluator inputs, 180-second request timeout, 16,384 maximum output tokens per response, 5-minute caching and provider-default thinking. Task step/tool/wall-clock/character budgets were unchanged. Only tool documentation and normal error language differ; the question, policy and answer language are Arabic.

The prospective plan selected one fresh AR episode followed by one EN episode, without concurrency, automatic retries or selection by score. All input hashes matched that plan and remained unchanged during each episode. Actual exported files and frozen inputs passed strict verification. No credentials or authorization headers are archived.

| Tool language | Termination | API requests | Tool calls | Saved revisions | Automatic failures |
|---|---|---:|---:|---:|---|
| AR | final | 14 | 13 | 2 | citation_references |
| EN | final | 24 | 23 | 2 | citation_references, stage_changes, source_file_integrity, structured_results |

The Arabic episode saved all three files in both revisions; numeric directions, null fields and original PDF bytes passed. Its citations used forms such as `[KW-MOI-TRANSFER-17-18#p1:95-97]`, omitting the required `L` prefixes. Some single-line markers also omitted the range end. This is a citation-format failure; it does not by itself prove unsupported administrative claims.

The English-tool episode made ten rejected `save_bundle` calls with string-valued fields where the native schema declares arrays. It then committed a one-file debugging bundle (`notes.txt` containing `test`), which triggered the declared user update after the first commit. Its second revision contained all three requested files, but the first revision never contained the requested JSON, readiness document or PDF. The stage, first-JSON and source-file checks therefore correctly failed. The PDF was missing in the first revision, not altered in the final revision. Its citations also omitted the `L` prefixes. A correct final bundle cannot erase an unfulfilled initial request. These are retained model behaviors; no additional episode was selected to obtain a pass.

The fresh pair made **38 API requests** and received 38 responses, with complete reported usage: 1,852,435 input tokens (including cache reads/writes) and 42,586 output tokens. Billing buckets are 46 ordinary input tokens, 1,649,363 cache-read input tokens and 203,026 cache-write input tokens. No transport failure or provider substitution occurred.

One episode per condition is a construction pilot, not evidence of a statistical Arabic/English performance difference. No human correctness, source-support, scope or Quality rating has been supplied. Raw provider usage and separate cache billing buckets are retained in the machine-readable report; USD cost remains unknown rather than applying the user's Sonnet 5.5 tariff to Sonnet 4.6.

## Review the actual model output

| Tools | Full output | Model inputs/outputs | Automatic evaluation | Human template |
|---|---|---|---|---|
| AR | [Answer + both bundles](../../runs/government-bedrock-task22-completion-20261106T220922.992378Z/ar/answer_and_artifacts.md) | [Exact exchanges](../../runs/government-bedrock-task22-completion-20261106T220922.992378Z/ar/api_walkthrough.md) | [Checks](../../runs/government-bedrock-task22-completion-20261106T220922.992378Z/ar/evaluation.pending.json) | [Blank review](../../runs/government-bedrock-task22-completion-20261106T220922.992378Z/ar/review.template.json) |
| EN | [Answer + both bundles](../../runs/government-bedrock-task22-completion-20261106T220922.992378Z/en/answer_and_artifacts.md) | [Exact exchanges](../../runs/government-bedrock-task22-completion-20261106T220922.992378Z/en/api_walkthrough.md) | [Checks](../../runs/government-bedrock-task22-completion-20261106T220922.992378Z/en/evaluation.pending.json) | [Blank review](../../runs/government-bedrock-task22-completion-20261106T220922.992378Z/en/review.template.json) |

Review **both** saved revisions, not just the final message. The private reference is an authored example and was not sent to the model. Cite any adequate observed range; the reference answer's exact ranges are not mandatory. Automatic checks establish file/trace integrity, requested structure and citation syntax/visibility. They cannot establish that all 11 initial and 9 revised requirements are accurately covered, that form responsibilities are interpreted correctly, or that every material claim follows from its citation. Those are the C1–C4 and Quality review duties.

Keep the original blank template unchanged; fill a copy with reviewer identity, evidence and ratings. Use the frozen grader under the episode's `inputs/scripts/grade_government_workspace.py`, passing the original record/manifest and the filled review, so later source-code or navigation changes cannot silently alter this cohort's evaluation. Never insert test-fixture labels as a human review.

[Prospective plan](../../runs/government-bedrock-task22-completion-20261106T220922.992378Z/plan.json) · [Raw cohort report](../../runs/government-bedrock-task22-completion-20261106T220922.992378Z/report.json) · [Completion report](task22_completion.json) · [Earlier Bedrock pilot and its failures](bedrock_task22_live_pilot_01.md) · [Earlier OpenAI batch](batch03_live_pilot.md)

[Archive checksums](task22_completion_archive.json) · [Archive verification](task22_completion_archive_validation.json)
