# Task 1: first live complete-document pilot

On **29 October 2026**, two actual OpenAI Responses API episodes used requested and returned model **gpt-6-astra** for Task 1 (`GOV-GI-LB-001-ar`). Arabic-tool and English-tool episodes both finished normally. Each made **10 API requests and 9 tool calls**, with all **three automatic checks passed**. Formal semantic/Quality judgments remain pending; `task_success` is `null`, not a pass.

| Condition | Requests / tool calls | Input tokens | Output tokens | Unique observed lines | Result |
| --- | --- | --- | --- | --- | --- |
| Arabic tools | 10 / 9 | 100,663 | 1,652 | 244 of 557 | Normal final; 3 automatic passes; human review pending |
| English tools | 10 / 9 | 93,559 | 1,535 | 243 of 557 | Normal final; 3 automatic passes; human review pending |

Both questions and final answers are Arabic. Only tool documentation and ordinary error prose vary. Provider-reported total usage is **197,409 tokens** across both episodes; input usage includes repeated conversation history. Dollar cost is unknown because pricing was not verified. There were no retries, model substitutions or criteria/source changes after inference. This fixed-order single pair cannot estimate a language effect.

## Exact evidence

**Read the complete model answers:** [Arabic-tool run](task1_ar_answer.md) · [English-tool run](task1_en_answer.md). Both answers are in Arabic and copied verbatim from the retained final API response and matching run record. These are actual model outputs, not the private reference answer.

| Condition | Actual API walkthrough | Model answer | Trace / automatic results | Blank human review |
| --- | --- | --- | --- | --- |
| Arabic | [Every call](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/api_walkthrough.md) | [Final answer](task1_ar_answer.md) | [Record](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/record.json) · [Results](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/evaluation.pending.json) | [Template](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/review.template.json) |
| English | [Every call](../../runs/government-model-pair-v3-20261029T144959.661484Z/en/api_walkthrough.md) | [Final answer](task1_en_answer.md) | [Record](../../runs/government-model-pair-v3-20261029T144959.661484Z/en/record.json) · [Results](../../runs/government-model-pair-v3-20261029T144959.661484Z/en/evaluation.pending.json) | [Template](../../runs/government-model-pair-v3-20261029T144959.661484Z/en/review.template.json) |

The archived run records retain their original `3.0` label as provenance. The active task is simply Task 1; this report does not rewrite those frozen records.

The [pre-inference plan](../../runs/government-model-pair-v3-20261029T144959.661484Z/plan.json) freezes commit `2b243866c704af203f5a7a814f97fb2753626528`, 168 input files, AR-then-EN order, one episode each, 45-second per-request timeout, 4,096 maximum output tokens per response, default reasoning effort, no retries, `store=false` and sequential function calls. Task limits are 32 actions, 24 tools, 300 seconds, 6,000 message characters and zero user turns. All 168 snapshot hashes match the committed inputs and stayed unchanged. The [technical audit](../../runs/government-model-pair-v3-20261029T144959.661484Z/technical_audit.json) records exact paths, checks, usage and chosen calls. The [Arabic frozen package](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/) contains both tool definitions and the private reference; those private files were archived for review, not sent to the model.

## What happened in the ten calls

Both episodes independently chose the same function sequence, with a one-line difference in the civil-office read. This sequence is observed behavior, not a prescribed script.

| API response | Model chose | Local runner supplied on the next request |
| --- | --- | --- |
| 1 | `list_documents()` | Neutral metadata for four documents, including page/line counts |
| 2 | Read the electronic service page | All 60 lines of its retained HTML body |
| 3–5 | Read leaflet pages 1, 2 and 3 | Complete readable page text: 25, 16 and 18 lines |
| 6 | Read the blank request form | All 37 lines, including fields and signatures |
| 7 | Search the civil-office document for `إفرادي`, limit 10 | Ten mechanical eight-line windows, including mentions outside the target service |
| 8 | Read the civil-office page from line 96 | AR chose 29 lines (96–124); EN chose 28 (96–123), including relevant procedure/table and neighboring material |
| 9 | Read leaflet page 4 | All four readable lines |
| 10 | Write final Arabic answer | No additional tool call; the model supplied the answer and citation spans |

For example, search results included windows89–96 and93–100 near the individual-extract heading, but also161–168,165–172,237–244,241–248,301–308,305–312,317–324 and321–328. The model chose to open around line96, then cited the fee table at `[DGCS-CIVIL-OFFICE-20261025#p1:L96-L109]`. The search did not label these as correct evidence. The reader returned a larger window than the model’s final citation. All397 civil-office lines were accessible; neither episode read all of them.

## How the revised loop works

```mermaid
flowchart LR
    Q["Arabic question + short citation instruction + limits + tool contracts"] --> M["Model API"]
    M -->|"Chooses tool and arguments"| R["Local runner validates and executes"]
    R --> D["Four frozen documents: complete readable text"]
    D -->|"Requested text + neutral page/line addresses"| H["Current episode history"]
    H --> M
    M -->|"Writes answer + chooses citations"| A["Retained final and full trace"]
    A --> C["Automatic integrity / observation checks"]
    A --> J["Human correctness / citation support / Quality"]
```

The first request contains no source inventory/text, reference answer, gold evidence map or required query sequence. The model obtains source content by calling the three tools. `search_documents` searches every line with the same lexical/window rule; `read_document` opens any requested page/range. Page/line addresses cover the complete representation, not selected answer passages. Any actually observed valid range is eligible as a citation, including locations absent from the private reference. Search hits themselves can support claims if sufficient.

The runner executes tools; the API model requests them. Only `list_documents`, `search_documents` and `read_document` can execute. There is no live web, shell, applicant database, vector database or cross-task memory. The local corpus is file-backed, while the conversation history carries previously seen evidence into subsequent API calls. Fresh histories separate the two conditions. Opaque provider continuation is preserved but not treated as readable reasoning.

Tool restrictions cannot remove pretrained knowledge. The model can still make an unsupported claim; automatic checks only prove authentic observations, unchanged sources, and that citation addresses existed and had been seen when emitted. Human review checks whether the cited wording actually entails each claim and whether the answer is complete. The task does not test live-web discovery or PDF vision; human-checked transcription and uncaptured/unreadable media limitations remain relevant.

## AI inspection, not human scores

Both answers appear to cover the private A1–A8 requirements: first/later routes, documents, prior-electronic prerequisite, changed-record exception, actual form URL, conflicting printed fees with unknown current applicability, and unsupported processing-time certainty avoided. Both distinguish the general civil-office page from electronic instructions.

Both calculate **4,000 LBP** from the leaflet’s listed stamps and **500,000 LBP plus an unspecified mukhtar stamp** from the general table. These are separately attributed within-document arithmetic, explicitly not certified current fees. Reviewers should judge that framing rather than automatically reject all totals. Also review the additional advice to confirm stamp values with the office and the source-bounded claim that no separate amendment-document list is specified. These observations are AI inspection, not completed rubric ratings.

All three automatic checks passed: `observed_evidence_integrity`, `citation_references`, `unchanged_sources`. Correctness, source support, inquiry boundaries, derived truthful communication and shared Quality remain pending. Independent source/transcription and Arabic/English equivalence reviews remain open. Review this pair using its frozen inputs; earlier experimental results remain separate. The current review checkpoint is the four constructed tasks before Task5.
