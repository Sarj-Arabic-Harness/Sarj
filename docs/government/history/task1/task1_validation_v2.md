# Task 1 revision 2.0 validation

Historical v2 validation. See the [current Task 1 design](../../task1_design.md) and [current validation](../../task1_validation.md). These old results do not test the full-document interface.

Validated on 25 October 2026 on branch `government-benchmark-lebanon`. Task `GOV-GI-LB-001-ar` remains one development task with two tool-language conditions. This validation used no hosted-model calls and supplies no independent human grades.

| Check | Observed result |
| --- | --- |
| Construction validation | Passed; zero errors after the revision documentation was completed. |
| Full unit suite | 387 tests passed; zero failures, errors or skips. |
| Government software replay | 11 fixtures per language; all 22 case-condition checks passed with fresh states. |
| Original ten-scenario replay | All 77 cases passed: 61 executed authored scripts and 16 altered evaluator inputs. |
| Government unit coverage | 8 source-tool, 14 evaluation, 9 condition, 18 mocked API and 17 grading tests. |
| Source preservation | All 13 source/provenance files compared byte-for-byte and by SHA-256 against the frozen guided-v1 inputs are unchanged, including all six original HTML/PDF resources, the source database and passage notes. |
| Run input stability | Both government replays report unchanged inputs throughout execution. |
| Prompt boundary | Plain Arabic question, shared Arabic instruction once per request, neutral Arabic runtime limits and native tool contracts; no extra context, private answer or required reading list. |
| Condition isolation | Same facts, source results, question, instruction, budgets and scoring; only declared tool documentation/error prose varies. |

Preserved evidence in the [Git-tracked government review archive](../../review_archive.md):

- [Arabic replay summary](../../../../runs/government-software-ar-20261025T204030.102364Z/summary.json).
- [English replay summary](../../../../runs/government-software-en-20261025T204030.476957Z/summary.json).
- [Original batch report](../../../../runs/batch-software-20261025T204030.106659Z/report.txt).
- [Source preservation and offline prompt-preview audit](../../../../runs/government-v2-prompt-preview-20261025T204125.465228Z/summary.json).
- [Arabic-tool request preview](../../../../runs/government-v2-prompt-preview-20261025T204125.465228Z/ar.request-preview.json) and [English-tool request preview](../../../../runs/government-v2-prompt-preview-20261025T204125.465228Z/en.request-preview.json). These exact-format requests were generated locally and were **not submitted** to an API.

## What the fixtures establish

Three positive examples cover the full-source reference and sufficient subsets omitting either the introduction or form. Negative cases cover missing evidence, listing only, incomplete answering with a valid citation, missing citations, unobserved citations, unsupported fee/deadline claims, inappropriate personal-data collection and deliberate evaluator-state alteration.

`observed_evidence_integrity` accepts authentic reads without a fixed source set or order. Citation integrity checks observed references. Completeness and semantic entailment remain separate private rubric judgments. For example, a short supported one-source answer can pass integrity and citations while failing answer correctness. Labelled fixture scores test the evaluator; they are not calibrated human judgments or model performance.

The API tests use fake provider responses with real local source handlers. They verify that only the declared functions can execute, return/error documentation reaches the model in the selected language, the question is supplied as plain text, and private grading information stays outside requests. The condition loader rejects a task revision that does not match its language-condition revision.

## Historical results and remaining work

The previous validation had 382 passing unit tests and eight fixtures per language. Those entries remain in the [review register](../../review_register.json). The [guided-v1 live pilot](live_pilot_01.md) completed two actual `gpt-6-astra` episodes after the earlier network restriction was resolved; those historical artifacts remain unchanged. They used a different prompt and rubric and do not establish v2 performance. Historical grading requires the corresponding captured code/task/source revision.

After this offline validation, the separately authorized [actual v2 API pair](live_pilot_02.md) completed both episodes with all automatic checks passed. Its semantic and Quality judgments remain pending human review. Independent administrative, Arabic, PDF-transcription, bilingual-equivalence and source-release reviews remain pending. Citation integrity cannot prove semantic support, and preserved source hashes cannot certify transcription accuracy or current legal applicability. This is a curated-document development task, not an admitted benchmark release.
