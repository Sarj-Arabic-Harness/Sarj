# How the first government task runs

Task 1 (`GOV-GI-LB-001-ar`, version `2.0`) is an Arabic information request about the electronic individual civil extract within Lebanon. The complete [task package](../../domains/government/scenarios/lb_civil_extract_inquiry/README.md) defines its question, actual sources, tools, reference answer, citations, constraints and evaluation. It is executable as a development draft; independent administrative, Arabic and PDF-transcription reviews remain open. The earlier live pair used the guided v1 prompt. The [actual v2 API pair](live_pilot_02.md) has now completed in both tool-language conditions, with automatic checks passed and independent human grading pending.

```mermaid
flowchart TD
    P["Task loader: fresh v2 episode"] --> A["Arabic question + short Arabic instruction + Arabic limits + selected tool definitions"]
    A --> M["Model API"]
    M -->|"Function name and arguments"| R["Runner: validate and dispatch"]
    R --> T["Tool registry: list sources / read source"]
    T --> D["Read-only source collection: four real DGCS documents"]
    D -->|"Attributed passages and provenance"| R
    R --> H["This episode's conversation history"]
    H -->|"Tool results and continued context"| M
    M -->|"Final Arabic answer"| E["Saved answer, trace, state and usage"]
    R --> E
    E --> C["Automatic checks: authentic observations, citation references, unchanged sources"]
    E --> J["Human semantic and Arabic review"]
    G["Private reference criteria, answer and original evidence"] --> J
    C --> S["Evaluator: axes and strict success; pending if unreviewed"]
    J --> S
```

| Component | Decision, reason and implementation |
| --- | --- |
| Memory | Only the current episode's request, assistant outputs and tool observations. The API adapter resends this history; each Trial starts fresh. No long-term or cross-task memory is needed because the question is self-contained. Opaque encrypted provider reasoning may be carried for API continuation but is not graded. |
| Database | A small in-memory copy of `db.json`, holding document metadata and 11 attributed passages. It contains no citizen records. Original PDFs/HTML are retained separately and hash-checked. A database server would add no benefit for four fixed sources. |
| Tool registry | Select `tools.json` (English) or `tools.ar.json` (Arabic) through the versioned condition loader. Both declare exactly `list_source_documents({})` and `read_source_document({"source_id": "…"})` with identical executable schemas. `tools.py.execute` implements them; the runtime localizes ordinary errors before returning/logging them. Only documentation/error prose varies; see [matched conditions](tool_language_conditions.md). |
| Retrieval | Listing and direct reading of the fixed collection. No embeddings or search-ranking service: all four sources are easy to discover, so this first task measures evidence use rather than a new ranking system. |
| Website access | Sources were actually downloaded from DGCS; execution uses those frozen captures so outages or changing pages do not alter the episode. A live-web version would be a separate benchmark condition. Curated text means this item does not test PDF vision/OCR. |
| User simulation | None. The question requests general conditional explanations and supplies its domestic scope; no hidden applicant fact needs eliciting. Personal details would be irrelevant. |
| Public input | The short Arabic instruction is supplied once in the API `instructions` field. A neutral Arabic developer message discloses runtime limits; the user message contains only the Arabic question. Native tool definitions carry the selected language's interface descriptions, including result/error documentation. There is no additional task context or prescribed solution path. `policy.md` remains a schema filename for the shared instruction; it is not an official government policy. |
| Private grading | `reference.json`, `reference_answer.md` and checks never enter the model prompt. `observed_evidence_integrity` verifies authentic source observations, without requiring a named document set or order. Citation-reference and state checks verify integrity. The human reviewer determines whether the answer is correct, complete and supported by the evidence actually observed. |
| Runtime | Reuse Mohamad's `runtime/runner.py` and `evaluation/evaluate.py`. Add the government package to `runtime/catalog.py` and use a small optional API adapter. This is sufficient to test the benchmark packet without designing a separate general harness. |

One sufficient sequence lists sources, reads the electronic page, leaflet and civil-office entry, then produces a cited Arabic answer. Another reads the leaflet, blank form and civil-office entry. These are private evaluator examples, not instructions sent to the model. Different paths are accepted when their observed evidence supports the requested answer. An intact but incomplete source read can pass the automatic integrity check and still fail semantic sufficiency review.

The exact payload sent at each call is saved in `api_calls/*.request.json`. The runtime's `public_initial.json` is a broader audit view, not the serialized v2 API prompt. History grows only with the current episode's actual model outputs and tool observations. The model does not gain access to the private grading files or to additional tools through the API adapter.

## Trying a real model

A function-calling model can select and sequence these actions, interpret tool outputs and compose its own answer. The API call does not execute our Python tools by itself: our runner receives the function request, executes the allowed operation and returns its result, repeating as necessary. Capability is a hypothesis tested by the episode; API availability is not proof of success.

See the [API guide](model_api.md) for secure credential binding, exact commands, API references and artifact meanings. The adapter requires an explicit model identifier, `--tool-language ar|en`, and `--live`; it does not silently use a platform credential or switch models/conditions. Access to `gpt-6-astra` was confirmed by the [actual v1 pair](live_pilot_01.md). The [subsequent v2 pair](live_pilot_02.md) tests the revised prompt separately. Offline mocks test the loop; the saved real episodes show actual model behavior. Neither a completed loop nor a citation marker supplies a human judgment of correctness.

The working branch remains `government-domain`, based on Mohamad's `full-agentic-loop-structure`. Shared-code additions are government package discovery and an optional tool-error presentation map; other tasks retain their default messages. Task content, translations, tools and checks stay inside the government package. Review and merge this branch when appropriate rather than making concurrent edits to Mohamad's branch.
