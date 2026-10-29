# Task 1: matched Arabic and English tool interfaces

`GOV-GI-LB-001-ar`, task version `3.0`, supports two explicitly selected conditions of one development task under condition version `gov-complete-document-tools-v3`. They are not two independent benchmark items. Arabic (`tools-ar`) is the primary condition; English (`tools-en`) is the comparison. Both belong to the existing `LB-DGCS-ELECTRONIC-INDIVIDUAL-EXTRACT` leakage group and remain in `dev`. V3 replaces the selected-passage interface with full-document search and arbitrary page/line reads. The [first live v3 pair](task1_v3_live_pilot_01.md) is complete with three automatic checks passed per episode and human review pending; saved v1/v2 pilots remain historical.

## What changes and what stays fixed

| Component | Arabic condition | English condition |
| --- | --- | --- |
| Tool-purpose descriptions | Arabic | English |
| Argument, result and field explanations | Arabic | English |
| Ordinary tool error descriptions and returned error messages | Arabic | English |
| Function names, argument/result keys, error codes, schemas and limits | Identical stable identifiers/contracts | Identical stable identifiers/contracts |
| User question and required final answer | Arabic MSA | Same Arabic MSA |
| Official document text and form URL | Same complete retained text and actual URL | Same complete retained text and actual URL |
| Document/page/line addresses, provenance and extraction notes | Identical retained metadata, with existing Arabic/English values | Identical retained metadata, with existing Arabic/English values |
| Shared API instruction | Short Arabic source/citation instruction | Same Arabic instruction |
| Runtime execution limits | Neutral Arabic message | Same Arabic message |
| Initial source-text dump, relevant-line map or prescribed reading list | Absent | Absent |
| State, source order, tools, action budgets, reference answer and checks | Identical | Identical |

The experiment varies **tool documentation and ordinary tool-error prose together**. The instruction, question and source text are held fixed within v3, so their language cannot explain a difference between its two conditions. This is not an all-Arabic-prompt condition: identifiers, schema keys and some retained provenance values still use English. It is also not a dialect test or an experiment isolating the main description alone. The exact language scope is recorded in every condition's metadata.

The v3 API supplies the shared instruction once through `instructions`, a neutral Arabic developer message for execution limits, and the plain Arabic question as the user message. Native function definitions contain the selected catalog's purpose/parameter descriptions; result/error contracts and the read-only effect are appended under headings in that same tool language. The first request includes no document inventory, full source text, reference answer or relevant-line map. `public_initial.json` is a runtime audit view; saved `api_calls/*.request.json` files show the exact API inputs.

Both conditions expose `list_documents`, `search_documents` and `read_document`. The model chooses its queries, pages and line ranges; every retained text line is available under the same address in both conditions. Search uses the same normalized lexical matching, mechanical eight-line windows, four-line overlap, pagination and stable ordering. It has no answer-dependent ranking. Reads default to 80 lines and allow up to 120; search defaults to five windows and allows up to ten. Tool output text is identical for identical arguments, apart from ordinary localized errors. All HTML body text and every PDF page's readable text are included; extraction limitations and pending transcription review remain visible in both conditions.

The shared Arabic instruction explains `[DOCUMENT_ID#pPAGE:LSTART-LEND]`. The model selects the supporting range itself; no citation menu or gold evidence map is returned. Any valid range observed through search or reading is structurally citeable, including text absent from the private reference answer. Human review must still decide whether the chosen text supports the claim. Both conditions use the same limits: 32 agent steps, 24 tool calls, 300 seconds, 6,000 characters per message and zero user turns.

Keeping function names and schema keys stable avoids changing dispatch or parameter matching. Both catalogs explain the same fields and constraints. No locale is supplied by the model as a tool argument; the experiment runner selects it before the episode starts. Error codes and `commit_state` remain unchanged, while `INVALID_ARGUMENTS`, `UNKNOWN_TOOL` and `NOT_FOUND` explanations are localized before the result is logged or returned to the model. Detailed native diagnostics stay private. Source failures and other infrastructure exceptions remain unscored; they do not trigger invented evidence or translated substitutes.

Different natural-language lengths can produce different token usage. Preserve and report actual usage rather than padding descriptions to make lengths equal. A run with no tool errors tests the documentation condition but provides no behavioral evidence about translated error recovery.

## Implementation and traceability

- [tools.json](../../domains/government/scenarios/lb_civil_extract_inquiry/tools.json): English documentation.
- [tools.ar.json](../../domains/government/scenarios/lb_civil_extract_inquiry/tools.ar.json): corresponding Arabic documentation.
- [conditions.json](../../domains/government/scenarios/lb_civil_extract_inquiry/conditions.json): version `gov-complete-document-tools-v3`, task version `3.0`, fixed-language scope, trusted file bindings and error-message maps.
- [conditions.py](../../domains/government/scenarios/lb_civil_extract_inquiry/conditions.py): verifies identical executable structure and matching description coverage, then loads the selected task/tools/errors. Only `language.tool_descriptions`, `language.tool_error_messages` and `environment.tools_ref` differ in the derived task specification.
- [runtime/environment.py](../../runtime/environment.py): optional per-code error presentation. Existing tasks retain their original behavior when no mapping is provided.
- [run_government_model.py](../../scripts/run_government_model.py): requires `--tool-language ar` or `--tool-language en`; it records the selected condition in settings, record, manifest, evaluation and summary. Exact public definitions remain in the saved requests and public views.
- [grade_government.py](../../scripts/grade_government.py): verifies original input versions and matching condition definitions, record, manifest and model settings before grading. A different language label or tool file cannot be silently substituted.

Condition metadata contains the ID/version, tool and error-message language, SHA-256 of the selected catalog's raw bytes, SHA-256 of the complete condition-definition file, and SHA-256 of the canonical error map. The run manifest separately hashes all task/runtime/source inputs, including originals and full text derivations. The v3 reference criteria and seven success checks are identical across languages. `observed_evidence_integrity` verifies actual query/read output, while `citation_references` verifies existing line ranges observed before each cited public message. Combined observation windows are accepted; no particular query, document set, read order or private-reference span is required. Human review determines factual completeness and citation support. The canonical `task.json` retains the English reference binding; live execution always requires explicit selection. Programmatic helper defaults preserve the English software-test interface, while the user-facing offline command runs both conditions by default.

The paired translations were authored and compared by AI against the same contracts. Independent human bilingual-equivalence review remains pending. Hashes and structure checks cannot establish semantic equivalence; a reviewer must verify that neither language adds a hint, omits a restriction or changes certainty. Existing administrative, Arabic source-transcription and run-level semantic reviews remain separate.

## Local checks and a fresh v3 API pair

The offline command executes the same authored evaluator cases once in each condition, using separate fresh states and export directories:

```sh
python3 scripts/run_government_software.py --tool-language both
```

These are condition-specific software checks of one task, not new benchmark tasks or model runs. Cases include alternative retrieval paths, search-only evidence, ranges covered by multiple windows, navigation text outside the reference answer, unobserved or forged locations, and wrong claims with valid citation addresses. A structurally valid citation can pass integrity while failing semantic fixture review. Tests also cover actual tool observations under both languages, malformed arguments, unknown tools/documents, private diagnostic separation and rejection of changed schemas or mislabeled records. Authored fixture labels are never a human score of a model answer.

When an actual API pair is requested and the selected model/account/network are configured, use the same exact model identifier and settings for two fresh episodes:

```sh
python3 scripts/run_government_model.py --live --model gpt-6-astra --tool-language ar
python3 scripts/run_government_model.py --live --model gpt-6-astra --tool-language en
```

Access to `gpt-6-astra` was verified by model discovery and the historical [v1](live_pilot_01.md) and [v2](live_pilot_02.md) pilots. The [v3 pilot](task1_v3_live_pilot_01.md) also completed in both conditions. See the [API guide](model_api.md) for credentials, current account requirements and grading. Run each new condition from a fresh state and empty history. Preserve both results, including ordinary model failures and infrastructure failures, and apply the same v3 reference criteria to each. The runner makes no automatic retries or model substitutions.

One pair is a development smoke test, not a statistically reliable language-performance result. Before a comparative experiment, fix model/settings, task revisions, repeat count and run order in advance; interleave or counterbalance order across repeats, retain all attempts, and report infrastructure failures separately. A conclusion about broad Arabic tool competence needs more independently reviewed task families. Preserve v1/v2 records unchanged and grade them with their original checkout and snapshots. Earlier prompts, selected-passage tools, citation contracts and budgets cannot stand in for v3 or be pooled with it to isolate a language effect.
