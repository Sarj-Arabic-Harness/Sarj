# Task 1 software validation

Validated on **29 October 2026** after the code and naming cleanup. Task 1 (`GOV-GI-LB-001-ar`) has one active complete-document implementation and no task-revision selector. Arabic/English conditions use stable interface identity `gov-complete-document-tools`, with exact input hashes for reproducibility.

| Check | Result |
| --- | --- |
| Full regression suite | **590 tests passed**, zero failures/errors. |
| Construction/link validation | Passed, zero errors. |
| Frozen software replay | **18 authored controls per language; all 36 passed**, with stable inputs and strict manifest verification. |
| Model-visible initial requests | Both Arabic/English requests are exactly equal to the retained live pilot’s first requests. |
| Recorded tool behavior | Replayed all 9 tool calls from each real episode locally: **18 of 18 observations unchanged**. No new inference. |
| Complete corpus | Rebuild remains reproducible: four documents, seven pages, 557 lines, 27 HTML tables and 5 PDF pages. |
| Other task bindings | Egypt, UAE and Lebanese identity-replacement regression tests pass; their tool sets and version metadata remain intact. |
| Historical evidence | All 6,846 previously archived file hashes remain unchanged. |

Final frozen replay evidence: [Arabic summary](../../runs/government-software-ar-20261029T185658.501655Z/summary.json), [English summary](../../runs/government-software-en-20261029T185732.014868Z/summary.json), and [structured validation](task1_validation.json). Each replay retains exact source/runtime inputs and all 18 case records, fixture labels and pending-review evaluations. These are authored software controls, not model performance or human grades. The earlier [complete-document validation](history/task1/complete_document_validation.md) is preserved separately.

Removed code/data comprises unused condition-function imports, unused tool constants, unused replay evidence accumulation, unused reference-reading lists, a redundant corpus deep copy and the obsolete unlabelled grading fallback. New Task 1 exports omit `task_version`; the shared adapter still records its technical component identity. Source/code hash verification remains strict.

The cleanup preserves the user question, shared instruction, sources, tool contracts, budgets and scoring criteria. It removes active version labels and moves superseded notes into [history](history/task1/README.md). Recorded API/source snapshots retain their original labels and paths because those bytes describe what was actually executed. Grade the [live pilot](task1_live_pilot_01.md) from its frozen commit `2b243866c704af203f5a7a814f97fb2753626528`, not from changed working files.

No live API calls or human reviews were made during cleanup. Independent source/transcription, Arabic/tool equivalence and semantic/Quality review remain pending. Use the [review guide](human_review_guide.md) for the current four-task checkpoint.
