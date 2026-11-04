# UAE identity task: first actual API pair

> Historical experiment: this report and its frozen runs use the earlier selected-passage interface. Task 3 now uses complete documents and page/line citations; see the [current runtime](../../domains/government/scenarios/ae_identity_service_routing/README.md). No scores or archived bytes below were rewritten.

Task 3, `GOV-GI-AE-001-ar` v1.0, is implemented and has completed an actual Arabic/English tool-interface pilot with `gpt-6-astra`. Both episodes ended normally and passed all three automatic integrity checks. Separate AI-assisted inspection found no apparent material error. **Formal semantic/Quality scores, independent human review and benchmark admission remain pending.**

The task asks for an Arabic comparison of identity renewal versus lost/damaged replacement for non-GCC residents, including validity, urgent service, starting channels and the Abu Dhabi/Dubai residence-linkage distinction. It uses three actual official HTML captures, with 20 structurally verified passages and eight applicant-category bindings. No source text, applicant record or official action was fabricated. The authored request, local tools and deliberately wrong software fixtures have separate provenance.

## Frozen experiment

Inputs were committed at `8ab69b48320e4e87e7ee0c947077303695f0c196` before inference. The pair was prepared on 26 October 2026 at 18:13 UTC / 20:13 Beirut. All **110 captured input files** match the pre-inference hashes, both episode snapshots and the checkout at audit time. The first actual requests equal their frozen previews and differ only in tool documentation.

The initial model input contains the natural Arabic request, minimal Arabic evidence/citation instruction, neutral Arabic execution limits and two local read-only function interfaces. Private references and scoring criteria are excluded. AR/EN changes tool documentation and ordinary errors; source text, identifiers, schemas, Arabic request and evaluation stay fixed. There is no hosted browser, shell, government API, applicant database or persistent memory. The catalogue is immutable, and each episode starts a fresh conversation.

Both requested and returned model identifiers are `gpt-6-astra`. Settings: 4096 maximum output tokens per response, 45-second call timeout bounded by remaining task time, no explicit reasoning-effort override, sequential calls, `store=false`, no automatic retries or model substitution. The task allows 20 actions, 12 tool calls, zero user follow-ups, 180 seconds and 6000 characters per message.

| Actual observation | Arabic tools | English tools |
| --- | ---: | ---: |
| API calls | 5 | 5 |
| Tool calls | 4 | 4 |
| Input tokens | 16,557 | 15,627 |
| Output tokens | 1,709 | 1,650 |
| Total tokens | 18,266 | 17,277 |
| Automatic checks passed | 3/3 | 3/3 |
| Tool/provider errors | 0 | 0 |
| Formal task success | Pending | Pending |

Total provider-reported usage is **35,543 tokens**. Cost is unreported because a price was not verified. One pair does not establish a language effect or general benchmark accuracy. No ordinary tool error occurred in the live episodes, so their localization was exercised only by software tests.

Both models independently chose `list_source_documents`, followed by the portal, replacement and renewal documents, then a final Arabic answer. That reading sequence is not required: the preserved related replacement card makes portal plus renewal a valid alternative, tested offline. Full tool observations, including category labels, entered subsequent requests unchanged. State stayed unchanged throughout; all citations refer to evidence already observed.

## What inspection found

Both answers distinguish renewal from replacement, preserve original replacement validity, restrict urgent service to replacement for this resident group, and identify the direct-centre urgent start. They apply Abu Dhabi's unified renewal/residence form and preserve Dubai's exception without inventing an alternative workflow. They distinguish Citizen/GCC conditions from Resident conditions and identify source-currentness limits.

Optional claims were also inspected against the actual passages, including seven-day loss reporting, the advertised 24-hour urgent service, passport/photo requirements, age-15 biometrics and medical/approval conditions. They have supporting retained text. This is an AI inspection finding, not human correctness certification or completed Quality ratings. The review templates remain unfilled, and no criteria, source or task input changed after inference. One Arabic wording point is reserved for human review: its statement about missing fee amounts should distinguish service fees from the late fines that the portal does list. Neither answer uses those fines as a service-fee total.

## Validation and retained evidence

Construction checks and the 511-test full suite passed. After two final check-hardening tests were added, all 42 focused checks/grading/mocked-API tests passed. The final frozen software pilot passed all **15 specified controls in both languages (30 cases)**: three positive, eleven negative and one infrastructure control per language. Authored semantic labels test score aggregation; they do not validate a semantic judge or count as model performance.

- [Arabic exact API walkthrough](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/api_walkthrough.md) and [final answer](../../runs/government-ae-model-pair-20261026T181336.750466Z/ar/final_answer.md).
- [English exact API walkthrough](../../runs/government-ae-model-pair-20261026T181336.750466Z/en/api_walkthrough.md) and [final answer](../../runs/government-ae-model-pair-20261026T181336.750466Z/en/final_answer.md).
- [Pre-inference plan](../../runs/government-ae-model-pair-20261026T181336.750466Z/plan.json), [technical comparison](../../runs/government-ae-model-pair-20261026T181336.750466Z/comparison.json), [audit script](../../runs/government-ae-model-pair-20261026T181336.750466Z/audit_pair.py), and [AI inspection](../../runs/government-ae-model-pair-20261026T181336.750466Z/ai_review.md).
- [Final offline control results](../../runs/uae-identity-software-20261026T181337.172930Z/summary.json) and [tracked structured report](uae_identity_live_pilot_01.json).

Full run logs and snapshots are now preserved at their original `runs/` paths in the [Git-tracked review archive](review_archive.md), together with this summary and its structured report. Use the original frozen commit for later grading if captured inputs change. Never replace historical manifest hashes to fit newer code. See the [API protocol](uae_identity_api.md) and [evaluation protocol](../../domains/government/scenarios/ae_identity_service_routing/evaluation_protocol.md).

There are now three distinct executable government tasks: Lebanon civil extract, Egyptian attestation with correction, and UAE identity routing. Human review remains batched at approximately ten distinct tasks. Next is detailed specification of the selected Lebanese identity-replacement preparation candidate, starting with its real sources and unresolved scope before implementation.
