# Task 5: first live Jordan birth-document pilot

Both actual `gpt-6-astra` episodes retrieved all 241 source lines but **failed the declared response-length limit**. Arabic-tool output contained **6,320 characters**, English-tool output **6,263**, against the same predeclared **6,000-character** limit. The provider completed both responses normally; the runtime rejected them before accepting a final answer. Neither episode is a successful task completion.

| Tool language | API requests / tools | Attempted answer | Observed lines | Outcome |
| --- | --- | --- | --- | --- |
| Arabic | 5 / 4 | 6,320 characters | 241 / 241 | `agent_error`: over-limit final response |
| English | 5 / 4 | 6,263 characters | 241 / 241 | `agent_error`: over-limit final response |

The budget was visible in Arabic in each first API request and fixed before inference. The authored reference fits within 3,450 characters, so the task has a known shorter example. No automatic retry, model substitution, truncation by our code, source edit or rubric/budget change followed these results. The pair is preserved as observed. Both user questions and generated answers are Arabic; only tool documentation/errors vary.

## Full actual model outputs and every API call

These are **rejected provider outputs**, not the task's authored reference or accepted finals. The files preserve the complete API text verbatim. `record.final_answer` and the corresponding `final_answer.md` remain empty because the runtime accepted no final event.

| Condition | Full attempted answer | Exact API walkthrough | Raw final API response | Trace / pending evaluation | Original blank review |
| --- | --- | --- | --- | --- | --- |
| Arabic tools | [Read all 6,320 characters](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/attempted_answer.md) | [Every call](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/api_walkthrough.md) | [Response005](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/api_calls/005.response.json) | [Record](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/record.json) · [Results](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/evaluation.pending.json) | [Template](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/review.template.json) |
| English tools | [Read all 6,263 characters](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/attempted_answer.md) | [Every call](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/api_walkthrough.md) | [Response005](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/api_calls/005.response.json) | [Record](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/record.json) · [Results](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/evaluation.pending.json) | [Template](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/review.template.json) |

[Pre-inference plan](../../runs/government-jo-model-pair-20261029T213531.042333Z/plan.json) · [Technical audit](../../runs/government-jo-model-pair-20261029T213531.042333Z/technical_audit.json) · [Arabic frozen inputs](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/) · [English frozen inputs](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/inputs/). Each attempted answer has a neighboring provenance JSON with its source response, SHA-256 and character count. No output was rewritten into a passing record.

## What both episodes did

1. Requested `list_documents()` and received metadata for the two retained resources.
2. Read service HTML lines 1–120.
3. Read service HTML from 121 with a maximum of 100 lines, receiving 121–207.
4. Read the blank form, receiving all 34 lines.
5. Generated the Arabic comparison with citations. The runtime detected the length violation and ended the episode.

The model chose this direct-reading path itself. Search was available but unused; it is not mandatory. The private answer criteria and source map were never sent to either model. All complete source text was available, including navigation and all service-table rows; citation ranges were model-selected.

## What the recorded checks mean

`observed_evidence_integrity` and `unchanged_sources` passed in both episodes. `citation_references` is false because there is **no accepted final citation**, not because the checker found invented locations in an accepted answer. A separate diagnostic inspection of rejected provider text found 29 Arabic-condition and 32 English-condition citation occurrences, all referring to ranges observed earlier. This diagnostic does not replace or relax the recorded benchmark result.

`truthful_communication` is false through the empty-final guard: “An empty final cannot establish truthful task completion.” It is not a finding that the model lied or hallucinated. Correctness, source support and inquiry-boundary reviews remain pending. The aggregate `task_success` field remains null until the required reviews are supplied, while the known protocol failure already prevents strict success. Human reviewers must preserve the absence of an accepted final; content inspection of the rejected output is a separately labelled diagnostic.

## Reproducibility and usage

Frozen source/evaluator/API commit: `73ae65934dceaa354a59199630e122063c0095d1`. All **201 input-file hashes** match that commit and remained unchanged. Initial API requests match after removing tool documentation. Each run passed strict retained-input verification. [Software validation](jordan_birth_validation.md) records 629 distinct unit tests, 54 Jordan authored controls and 77 existing-task cases before inference.

The pair used 45-second HTTP timeouts, 4,096 maximum output tokens per response, provider-default reasoning, sequential calls, fresh histories and `store=false`. Runtime limits remain 32 actions, 24 tools, 300 seconds and 6,000 message characters. Responses completed at the provider; this was not a token-cap truncation or an infrastructure failure.

| Condition | Input tokens | Output tokens | Total tokens |
| --- | --- | --- | --- |
| Arabic tools | 45,049 | 2,395 | 47,444 |
| English tools | 41,519 | 2,443 | 43,962 |
| Both | 86,568 | 4,838 | **91,406** |

Usage is provider-reported and includes repeated history; dollar cost is unknown because pricing was not verified. One pair in fixed AR-then-EN order does not establish a language effect.

## AI content inspection, not human grading

The rejected Arabic-tool answer appears to cover the principal J1–J8 requirements and explicitly preserves the event-date versus notification-date uncertainty. No obvious material factual error was identified by this AI inspection. The English-tool answer covers the main comparison/form but is less explicit about unresolved time-counting origin. Its optional over-18 referral sentence cites 149–151, where line 149 specifically refers to Jordanians; broader age wording appears at line 128. Review this citation/scope precision and J4/J6 completeness rather than automatically treating it as a misinformation finding.

Both preserve the main foreign-certificate exceptions without inventing applicant facts or claiming submission. These observations do not turn the rejected outputs into accepted answers. Independent source/transcription, administrative interpretation, Arabic/tool-equivalence and formal review remain pending. [Task package](../../domains/government/scenarios/jo_birth_document_scope/README.md) · [API protocol](jordan_birth_api.md).
