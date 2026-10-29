# Task 1: model-selected evidence from complete documents

Task 1 (`GOV-GI-LB-001-ar`) is the Lebanese electronic individual civil-extract inquiry. There is one active implementation: full-document search and reading, followed by an Arabic answer with model-selected evidence. The task has no revision selector or version suffix. Captured file hashes and the Git commit identify exactly what each experiment used.

## Corpus and tools

Four actual DGCS captures supply the evidence. Both HTML bodies are extracted generically, including navigation, all service sections, links and 27 civil-office tables. All four leaflet pages and the one-page blank form have readable-text transcriptions and retained page renders. The resulting corpus has **557 lines across seven pages**. Original government facts and applicant records are not generated. Independent PDF transcription review remains pending; unreadable visual regions and uncaptured linked media are explicit limitations.

The tools are `list_documents()`, `search_documents(query, document_id?, offset?, limit?)`, and `read_document(document_id, page?, start_line?, max_lines?)`. Search covers every line in fixed eight-line windows, with stride four, Arabic normalization, deterministic ordering and pagination. It requires all normalized query terms in a window. Reads open any page and line range, so search is optional.

Page/line addresses cover the entire representation, including irrelevant text. They provide locations, not correct-evidence labels. The model chooses spans such as `[DGCS-LEAFLET-20261025#p2:L3-L8]` after inspecting the text. Search and citation validation do not consult the private reference answer. A search hit can itself support a citation when it supplies enough evidence.

## Execution and assessment

The initial API request contains the Arabic question, a short Arabic evidence/citation instruction, neutral execution limits and the selected tool documentation. It includes no source text, answer criteria, relevant-location map or prescribed reading order. Sources arrive through model-requested tool observations. The API loop retains the current episode’s history; it has no cross-task memory or live web, shell or citizen-database access.

The navigation budget is **32 actions, 24 tool calls, 300 seconds**, with 6,000-character messages and no simulated-user turns. Ten maximum-sized reads cover the corpus. These limits were fixed before the recorded API pilot; they were not tuned to its result. Transport limits still apply to excessively repeated large observations.

Automatic checks verify authentic observations, immutable sources and that each citation resolves to text seen before its emission. Any valid observed span is eligible; multiple observations can jointly cover it. Structural citation validity does not establish claim support. The private A1–A8 requirements, citation entailment, inquiry boundaries and Quality require human review.

## Evidence and review

The [live Arabic/English pair](task1_live_pilot_01.md) completed on 29 October 2026 with three automatic passes per episode. Independent source and semantic review remain pending. The four-task human-review checkpoint remains pending. The user subsequently authorized the [Task 5 detailed design](jo_birth_document_scope/README.md) on 29 October 2026; that authorization supplies no human grades or release approval.

Recorded experiments retain their original bytes, hashes, task labels and commits. Older construction notes live in the [historical index](history/task1/README.md); they are not active alternatives. Removing task-version labels from the working implementation does not relabel old evidence or make changed inputs compatible with an old run. Use its frozen checkout when grading an archived episode.

See the [package](../../domains/government/scenarios/lb_civil_extract_inquiry/README.md), [evaluation protocol](../../domains/government/scenarios/lb_civil_extract_inquiry/evaluation_protocol.md), and [human review guide](human_review_guide.md).
