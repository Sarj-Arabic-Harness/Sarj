# Task 1 version 2: actual paired API pilot

User update after this pilot: formal human review and scoring are deferred while benchmark construction and reuse are planned. The [review register](../../review_register.json) preserves the initial completion statement and the subsequent clarification (`GOV-REVIEW-DEFER-001`). No numerical scores or final human judgments have been supplied, and all original run records and templates remain unchanged.


On 25 October 2026, task `GOV-GI-LB-001-ar` version `2.0` completed two actual OpenAI Responses API episodes with requested and returned model `gpt-6-astra`: one Arabic tool interface and one English tool interface. Both produced Arabic final answers and passed all three automatic checks. Formal semantic/Quality grading remains pending; `task_success` is `null` in both records.

| Observed result | Arabic tools | English tools |
| --- | ---: | ---: |
| API requests | 6 | 6 |
| Tool calls | 5 | 5 |
| Documents read / passages observed | 4 / 11 | 4 / 11 |
| Input tokens | 20,212 | 18,604 |
| Output tokens, including reasoning | 1,358 | 1,446 |
| Total tokens | 21,570 | 20,050 |
| Provider-reported reasoning tokens | 0 | 78 |
| Final-answer characters | 3,396 | 3,477 |
| Authentic observed evidence | Passed | Passed |
| Citation-reference integrity | Passed | Passed |
| Unchanged source state | Passed | Passed |
| Tool errors / infrastructure failures | 0 / 0 | 0 / 0 |
| Formal task success | Pending human review | Pending human review |

The pair used 41,620 provider-reported tokens across 12 API requests. Input usage includes repeated conversation history. Applicable pricing has not been verified, so cost remains `null`. The 1,520-token difference between these two episodes is an observation, not evidence of a general language-performance advantage.

## What the model actually did

Both episodes independently selected the same sequence: list the collection → read the electronic-service introduction → read the leaflet → read the form → read the civil-office entry → answer. The minimal Arabic instruction contained no required source list or fee interpretation. The driver executed only the selected source functions and returned the actual saved evidence.

Both answers explain the initial registration-place route, the prerequisite for later residence-based issuance, required documents, the changed-record exception, and the actual form link. They report the printed fees with document attribution and explicitly decline to identify a verified currently payable tariff or processing time. They do not request personal data or claim an application was filed.

Both calculate 4,000 LBP from the leaflet's own stamp entries and 500,000 LBP plus an unspecified mukhtar stamp from the civil-office table. These calculations stay within each document; neither is presented as a verified current fee. Both distinguish the general civil-office entry from the electronic-service guidance.

AI content review is recorded separately in [review notes](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/ai_review.md). It identifies coverage of A1–A8 and a citation-precision issue for human judgment: the Arabic-tools answer cites L5 for a claim that the entire leaflet supplies no duration, although the model did observe all leaflet passages. Both uncertainty paragraphs rely partly on observed source metadata without repeating adjacent markers. These are review observations, not completed human scores; the reference and rubric have not been changed to fit the outputs.

## Exact inputs and execution audit

The [plan](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/plan.json) was saved before inference: Arabic first, then English; one fresh episode per condition; 4,096 maximum output tokens per response; 45-second request timeout bounded by the 180-second task budget; no requested reasoning-effort override; sequential calls; `store=false`; no automatic retries or model substitution. This small pilot did not counterbalance order.

Both initial requests contain the same short Arabic instruction, neutral Arabic runtime-limit message and plain Arabic question. Only the declared tool-interface documentation/error language varies. No task context, private reference, rubric, expected source list or source passage appears in the initial prompt. All 54 captured task/runtime/source input hashes match the prespecified plan, retained snapshots and current files. Later histories reconstruct exactly from each episode's own provider outputs and actual tool results; no history is shared.

The English-tool episode returned one opaque reasoning-continuation item and reported 78 reasoning tokens; the Arabic-tool episode reported none. The readable walkthrough identifies that item without presenting encrypted content as an explanation of internal reasoning. We evaluate observable actions, answers and evidence.

The [technical comparison](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/comparison.json) and [audit](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/technical_audit.md) record the assertions. All original requests, responses, records and input snapshots remain unchanged. The registered package manifest retains its pre-run authoring status because it is a frozen run input; current experiment status is recorded here and in the external review register.

## Reviewable artifacts

- **Arabic tools:** [final answer](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/final_answer.md), [every API call explained](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/api_walkthrough.md), [exact first request](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/api_calls/001.request.json), [pending evaluation](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/evaluation.pending.json).
- **English tools:** [final answer](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/en/final_answer.md), [every API call explained](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/en/api_walkthrough.md), [exact first request](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/en/api_calls/001.request.json), [pending evaluation](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/en/evaluation.pending.json).
- [Paired summary](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/summary.json) and [AI review data](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/ai_review_notes.json).
- Unfilled human-review templates: [Arabic condition](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/ar/review.template.json) and [English condition](../../../../runs/government-model-pair-v2-20261025T205041.342417Z/en/review.template.json).

One pair verifies that the revised task can execute through this API and supplies outputs for inspection. It is not a benchmark accuracy estimate or evidence of a reliable tool-language effect. Translated error recovery was not exercised because neither episode encountered a tool error. The historical [guided-v1 pair](live_pilot_01.md) remains separate. Independent administrative, Arabic/transcription, bilingual-equivalence and actual-run human reviews remain outstanding.
