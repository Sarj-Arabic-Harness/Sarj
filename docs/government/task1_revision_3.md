# Task 1 revision 3: model-selected evidence from complete documents

The prior implementation exposed 11 manually selected passages from four official documents. The model still had to answer correctly, but much of the evidence discovery had already been done by the benchmark author. Revision **3.0** removes that shortcut for the same task `GOV-GI-LB-001-ar` and unchanged Arabic question.

## Corpus and tools

The same four actual DGCS captures are retained. Both HTML bodies are extracted generically, including all service sections, navigation, links and all 27 civil-office tables. All four leaflet pages and the one-page blank form have complete readable-text transcriptions and retained page renders. The resulting text has **557 lines across seven pages**. No new official facts or applicant records were generated. PDF transcriptions need independent human comparison with the originals; unreadable visual regions and uncaptured external media are explicit limits.

The tools are `list_documents()`, `search_documents(query, document_id?, offset?, limit?)`, and `read_document(document_id, page, start_line, max_lines)`. Search runs over every line in fixed eight-line windows, with stride four, transparent Arabic normalization, deterministic ordering and pagination. It requires all normalized query terms in a window. This is a simple reproducible search baseline, not semantic or gold-ranked retrieval. Reads open arbitrary page/line ranges; the model may skip search and read directly.

Stable page/line addresses cover the entire textual representation, including irrelevant material. They provide a way to point to text; they do not mark the correct evidence. A model chooses a span such as `[DGCS-LEAFLET-20261025#p2:L3-L8]` after inspecting text. The private reference gives examples, but neither search nor citation validation uses them as a whitelist. Search-hit text itself can support a citation; requiring an extra read would measure an unnecessary tool sequence.

## Prompt, execution and evaluation

The initial API request contains the original Arabic question, a short Arabic instruction defining evidence citation syntax, neutral Arabic execution limits and the selected tool documentation. It contains no full corpus, reference answer, answer criteria or proposed reading order. Sources arrive only through model-requested tool observations. Tools have no live web, shell or external database access. The API loop retains conversation history for the current episode; there is no cross-task memory.

The new navigation budget is **32 actions, 24 tools, 300 seconds**, with unchanged 6,000-character messages and no simulated-user turns. Ten maximum-sized reads cover the complete corpus. The increase supports genuine exploration and was chosen before any v3 API episode. It is not tuned to a model outcome. Existing global transport limits still apply; pathological repeated large observations can exhaust them.

Automatic checks verify authentic tool observations and immutable sources, and verify every visible citation at the time it is emitted against previously observed ranges. Any valid observed span is admissible; adjacent/overlapping observations can jointly cover one span. An authentic citation to irrelevant text can pass structural checks while failing human semantic review. A1–A8 substantive answer requirements, citation entailment, inquiry boundaries and Quality still require human judgment.

## Version and evidence boundary

The existing `government-domain` branch holds the revised package. All archived v1/v2 inputs, API responses, reference files and scores remain byte-for-byte unchanged. The other three tasks retain their current tool contracts. The task count remains four and admitted-task count remains zero.

This revision changes retrieval workload, tools, representation, citation checks and budget. Old v2 API outcomes do not test v3, and v2/v3 differences cannot isolate tool-language effects. At the initial software-validation checkpoint there were no live v3 calls. The subsequent [frozen Arabic/English API pair](task1_v3_live_pilot_01.md) completed on 29 October 2026, with all three automatic checks passed in each episode. Independent source and semantic review remain pending. The review of the current four tasks remains the checkpoint before constructing Task 5.

See the [package](../../domains/government/scenarios/lb_civil_extract_inquiry/README.md), [evaluation protocol](../../domains/government/scenarios/lb_civil_extract_inquiry/evaluation_protocol.md), and [review guide](human_review_guide.md).
