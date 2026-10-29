# How the first government task runs

Task 1 (`GOV-GI-LB-001-ar`, version `3.0`) is an Arabic information request about
the electronic individual civil extract within Lebanon. Its [task
package](../../domains/government/scenarios/lb_civil_extract_inquiry/README.md)
defines the natural question, actual sources, full-document tools, private
reference criteria and evaluation. The model now finds evidence inside the full
retained text and chooses its own citation ranges. It receives no selected
answer passages or relevant-line map.

V3 is an executable development draft. Independent administrative, Arabic,
transcription and bilingual-interface review remain pending. The historical
[v1](live_pilot_01.md) and [v2](live_pilot_02.md) API pairs exercised earlier
interfaces. The [actual v3 pair](task1_v3_live_pilot_01.md) completed on 29 October
2026 with 10 requests, 9 tool calls and three automatic passes per condition.
Formal semantic/Quality review remains pending.

```mermaid
flowchart TD
    P["Task loader: fresh v3 episode"] --> A["Arabic question + short citation instruction + limits + selected tool definitions"]
    A --> M["Model API"]
    M -->|"Chosen function and arguments"| R["Runner: validate and dispatch"]
    R --> T["Tool registry: list_documents / search_documents / read_document"]
    T --> D["Four retained DGCS documents: complete text with page and line addresses"]
    D -->|"Metadata or requested text windows"| R
    R --> H["Current episode's actual conversation history"]
    H -->|"Tool observations and continued context"| M
    M -->|"Arabic answer with model-selected citations"| E["Saved requests, results, answer, trace, state and usage"]
    R --> E
    E --> C["Automatic: authentic observations, existing observed citation ranges, unchanged sources"]
    E --> J["Human: correctness, completeness, claim support and Arabic quality"]
    G["Private criteria, reference answer and original evidence"] --> J
    C --> S["Evaluator: success remains pending without semantic review"]
    J --> S
```

| Component | Decision, reason and implementation |
| --- | --- |
| Memory | Only the current episode's request, assistant outputs and tool observations. The adapter resends that history; each Trial starts fresh. The self-contained question needs no long-term or cross-task memory. Opaque encrypted provider continuation items may be carried, but are not graded as reasoning. |
| Database | `db.json` contains only the four document IDs. `full_sources.json` binds retained originals to complete text representations, page counts and provenance; `full_corpus.py` verifies them. There are no citizen records or selected answer passages in state. A database server is unnecessary for this fixed collection. |
| Tool registry | The condition loader selects English `tools.json` or Arabic `tools.ar.json`. Both offer exactly `list_documents()`, `search_documents(query, document_id?, offset?, limit?)` and `read_document(document_id, page?, start_line?, max_lines?)`. Function names and executable schemas stay fixed; documentation and ordinary error prose vary under condition `gov-complete-document-tools-v3`. See [matched conditions](tool_language_conditions.md). |
| Retrieval | `list_documents` returns metadata and page/line counts. Search matches the model's normalized query terms in mechanical eight-line windows, overlapping by four lines, across every document page. Results use stable document/page/line order and pagination, without private-answer ranking. A read opens any requested page/range, defaulting to 80 lines and allowing up to 120; search returns five windows by default and up to ten. The model can search, read directly, change queries and inspect surrounding text. |
| Sources | All four original DGCS captures remain frozen. The text layer includes complete HTML body extraction and every PDF page's readable text; original PDFs/HTML and PDF page images are retained for audit. Explicit coverage notes record unreadable illustration regions and other extraction limitations. Independent transcription review remains pending. Execution tests text retrieval and evidence use, not PDF vision/OCR or open-web discovery. |
| Citations | Every text line has an address. The model chooses any observed range and writes `[DOCUMENT_ID#pPAGE:LSTART-LEND]`; tools do not return a menu of approved claim citations. Search windows can supply evidence directly. Adjacent or overlapping observations can jointly cover a cited range. Private reference citations are examples, never a whitelist. |
| User simulation | None. The question requests general conditional explanations and supplies its domestic scope. No hidden applicant fact requires eliciting personal details. |
| Initial public input | The short Arabic instruction is supplied once in API `instructions`; a neutral Arabic developer message states limits, and the user message contains only the question. Native tool definitions document parameters, results and errors in the selected language. No document inventory, full source text, gold locations, reference answer or extra task context enters the initial payload. `policy.md` is a schema filename for that shared instruction, not an official government policy. |
| Limits | Sequential execution, 32 agent steps, 24 tool calls, 300 seconds, 6,000 characters per message and zero user turns. The read budget permits exploration of complete documents and is identical across conditions. No query, read order or number of sources is mandatory. |
| Grading | Private `reference.json`, `reference_answer.md` and review records stay outside the model interface. Automatic checks establish authentic observed text, valid previously observed citation ranges and source/state integrity. Human review determines whether the chosen text supports each claim and whether the answer is complete and correct. A real citation to an irrelevant line can pass the structural check while failing human support/completeness review. |
| Runtime | Reuse the repository's `runtime/runner.py` and `evaluation/evaluate.py`, with government package discovery and the optional Responses API adapter. Only Task 1 changes to full-document tools; the other three government tasks retain their existing bindings. |

A possible interaction is to list the collection, search using words from the
question, open a returned range with additional surrounding lines, inspect another
page and compose a cited answer. This is an illustration, not a required sequence
or an instruction sent to the model. Direct reading and search-only evidence are
also accepted when the observed text is sufficient. The model chooses both its
claims and the evidence used to justify them.

The exact payload for each call is saved in `api_calls/*.request.json`, and each
response is saved alongside it. `public_initial.json` is a runtime audit view,
not the serialized API request. History grows with actual model outputs and tool
observations; source text enters only through successful tool results. Unknown
tools are rejected by the runner. The model has no browser, shell or general
filesystem tool in this task, although it can still generate unsupported text
from learned knowledge. Source-support review checks that distinction.

## Trying a real model

A function-calling model can request actions, interpret their results and compose
an answer. The API does not execute our Python tools itself: the runner receives
the function request, executes the allowed operation and returns its result.
Offline mocks verify that loop; only a fresh live episode shows v3 model behavior.

See the [API guide](model_api.md) for credentials, exact commands and artifact
meanings. The adapter requires a model identifier, `--tool-language ar|en`, and
`--live`; it does not silently switch models or conditions. Access to
`gpt-6-astra` was confirmed by the historical pilots. Recheck current account
availability when running the new pair, retain both episodes, and grade each with
the matching v3 source/code revision. The older pilots must keep their original
snapshots and graders; they cannot establish performance for this revision.

The working branch remains `government-domain`, based on Mohamad's
`full-agentic-loop-structure`. Task content, translations, tools and checks stay
inside the government package. The API adapter selects Task 1's new interface
without changing other scenarios' tools.
