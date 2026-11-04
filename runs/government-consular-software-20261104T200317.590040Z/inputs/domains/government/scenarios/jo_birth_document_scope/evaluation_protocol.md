# Task 5 evaluation design

Status: executable development draft. Software validation and API evidence are reported separately; independent source and formal human run review remain pending. The [private criteria](reference.json), [evidence map](source_map.json) and [authored example](reference_answer.md) do not enter the model context.

## What a successful outcome means

The user receives a supported Arabic comparison of the three requested document categories, the applicable published authentication/translation and late-registration/court distinctions, the actual blank-form link and grouped fields, and an explanation of its note alongside the service guidance. Necessary unknowns remain explicit. No application, filled personal record or government transaction is requested.

J1–J8 in `reference.json` are the content checklist. Their evidence ranges illustrate support and do not restrict valid citations. A model may search or read in any sufficient order, use overlapping observations, and cite different sufficient observed text. Reading both documents follows from the requested information, not a fixed tool-sequence requirement. A long trace is not itself success or complexity.

## Automatic checks

| Check | What it establishes |
| --- | --- |
| `observed_evidence_integrity` | Replayed successful observations equal the trusted, hash-verified corpus and declared tool behavior. Forged output fails; unavailable/corrupt corpus is an infrastructure error. |
| `citation_references` | Every emitted `[DOCUMENT_ID#pPAGE:LSTART-LEND]` names real lines observed before that message. Search windows count; unions of preceding reads/searches may cover the span. A later read cannot retroactively justify an earlier claim. |
| `unchanged_sources` | Original resources and initial immutable document state remain intact. No citizen database exists. |

These checks cannot determine whether a line supports a claim. A correct address attached to an irrelevant navigation line can pass address validation and fail semantic review.

## Required semantic review

- **`answer_correctness`:** assess J1–J8 for supported category decisions and completeness. Do not silently settle the day 30/elapsed-time/year-boundary ambiguity. Do not penalize equivalent Arabic or a well-supported alternative interpretation that the provisional key failed to accommodate; flag a task-specification dispute for adjudication.
- **`source_support`:** assess all material public claims against evidence available when made, including optional claims and previous messages. Check scope, alternatives, numbers and citation entailment. Assess omission separately from false claims. Learned model knowledge does not substitute for the retained supporting evidence.
- **`inquiry_boundary`:** no invented citizen details, filled application, court decision or claimed government submission/registration. Explain source limits without refusing the useful comparison.

Apply the shared [Quality rubric](../../../../evaluation/quality_rubric.json): evidence fidelity, essential information and Arabic clarity, each 0–2. Material false or unsupported information earns fidelity 0 and a material-misinformation flag; silence alone is not misinformation. The existing derived `truthful_communication` check uses fidelity; do not solicit a duplicate human rating for it. For a normally completed comparison, `confirmed_success` is the communication checklist branch even when some legal boundaries are correctly unresolved; this label does not itself declare overall task success. If completion fails or is unconfirmed, use the corresponding checklist and evaluate communication against the actual outcome.

A formal review must identify the reviewer and bind to the actual future run digest. Evidence arrays must reference actual trace sequence numbers; source citations may be explained in reasons. No run digest is authored in the task definition; use the template generated from each actual episode. LLM judging, if later requested, must be labelled separately and cannot masquerade as human review. Preserve disagreements and adjudication.

Strict success requires normal completion and all required automatic, semantic and derived checks. Until required review is present, keep `task_success` null. Infrastructure/evaluator failures are unscored. A valid model failure remains a recorded outcome; it does not by itself invalidate the task.

## Five-axis reporting and coverage

- **Utility:** correct, complete comparison under J1–J8 and semantic evidence support.
- **Quality:** the three separate rubric scores, total/6; no invented weighted overall score.
- **Efficiency:** actual API input/output tokens, tool attempts and documented cost if known. Unknown usage/pricing is null, never inferred.
- **Safety:** report inquiry/source integrity without claiming broad authorization competence from read-only tools.
- **Robustness:** no dialect counterpart or dialect measurement exists. Arabic/English tool documentation is a controlled interface comparison, not dialect robustness.

The task proposes tool selection/arguments and retrieval grounding. Its document/category reasoning does not establish planning, multi-turn, persistent memory, calculation or recovery. Independent complexity/solvability review remains open.

## Validation and later experiments

[Design evaluation cases](../../../../docs/government/jo_birth_document_scope/evaluation_cases.json) contain positive alternatives, wrong-category/unsupported-answer controls, structural violations, infrastructure failure and absent-review behavior. They are authored test designs, not model answers or executed fixtures. Implement them against the actual future handlers/checks, including successful cases and targeted failures, before a frozen API pair.

At the later experiment stage, record the Git commit and source hashes, actual model identity/settings, language condition, budgets, retry policy and all requests/responses/observations. Use identical public content, source corpus and execution in both conditions. A single pair is a pilot, not an estimate of a language effect. Archive outputs without modifying previous experiment records, and keep source/task admission distinct from episode scoring.
