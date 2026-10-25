# Task 1: matched Arabic and English tool interfaces

`GOV-GI-LB-001-ar`, task version `2.0`, supports two explicitly selected conditions of one development task under condition version `gov-tool-interface-v2-minimal-ar`. They are not two independent benchmark items. Arabic (`tools-ar`) is the primary condition; English (`tools-en`) is the comparison. Both belong to the existing `LB-DGCS-ELECTRONIC-INDIVIDUAL-EXTRACT` leakage group and remain in `dev`.

## What changes and what stays fixed

| Component | Arabic condition | English condition |
| --- | --- | --- |
| Tool-purpose descriptions | Arabic | English |
| Argument, result and field explanations | Arabic | English |
| Ordinary tool error descriptions and returned error messages | Arabic | English |
| Function names, argument/result keys, error codes, schemas and limits | Identical stable identifiers/contracts | Identical stable identifiers/contracts |
| User question and required final answer | Arabic MSA | Same Arabic MSA |
| Official document text and form URL | Same original Arabic passages and actual URL | Same original Arabic passages and actual URL |
| Source provenance/locators/extraction labels | Identical retained metadata, with existing Arabic/English values | Identical retained metadata, with existing Arabic/English values |
| Shared API instruction | Short Arabic source/citation instruction | Same Arabic instruction |
| Runtime execution limits | Neutral Arabic message | Same Arabic message |
| Additional task context or prescribed reading list | Absent | Absent |
| State, source order, tools, action budgets, reference answer and checks | Identical | Identical |

The experiment varies **tool documentation and ordinary tool-error prose together**. The instruction, question and source text are held fixed within v2, so their language cannot explain a difference between its two conditions. This is not an all-Arabic-prompt condition: identifiers, schema keys and some retained provenance values still use English. It is also not a dialect test or an experiment isolating the main description alone. The exact language scope is recorded in every condition's metadata.

The v2 API supplies the shared instruction once through `instructions`, a neutral Arabic developer message for execution limits, and the plain Arabic question as the user message. Native function definitions contain the selected catalog's purpose/parameter descriptions; result/error contracts and the read-only effect are appended under headings in that same tool language. This preserves the complete interface documentation without sending a second task bundle. `public_initial.json` is a runtime audit view; saved `api_calls/*.request.json` files show the exact API inputs.

Keeping function names and schema keys stable avoids changing dispatch or parameter matching. Both catalogs explain the same fields and constraints. No locale is supplied by the model as a tool argument; the experiment runner selects it before the episode starts. Error codes and `commit_state` remain unchanged, while `INVALID_ARGUMENTS`, `UNKNOWN_TOOL` and `NOT_FOUND` explanations are localized before the result is logged or returned to the model. Detailed native diagnostics stay private. Source failures and other infrastructure exceptions remain unscored; they do not trigger invented evidence or translated substitutes.

Different natural-language lengths can produce different token usage. Preserve and report actual usage rather than padding descriptions to make lengths equal. A run with no tool errors tests the documentation condition but provides no behavioral evidence about translated error recovery.

## Implementation and traceability

- [tools.json](../../domains/government/scenarios/lb_civil_extract_inquiry/tools.json): English documentation.
- [tools.ar.json](../../domains/government/scenarios/lb_civil_extract_inquiry/tools.ar.json): corresponding Arabic documentation.
- [conditions.json](../../domains/government/scenarios/lb_civil_extract_inquiry/conditions.json): version `gov-tool-interface-v2-minimal-ar`, task version `2.0`, fixed-language scope, trusted file bindings and error-message maps.
- [conditions.py](../../domains/government/scenarios/lb_civil_extract_inquiry/conditions.py): verifies identical executable structure and matching description coverage, then loads the selected task/tools/errors. Only `language.tool_descriptions`, `language.tool_error_messages` and `environment.tools_ref` differ in the derived task specification.
- [runtime/environment.py](../../runtime/environment.py): optional per-code error presentation. Existing tasks retain their original behavior when no mapping is provided.
- [run_government_model.py](../../scripts/run_government_model.py): requires `--tool-language ar` or `--tool-language en`; it records the selected condition in settings, record, manifest, evaluation and summary. Exact public definitions remain in the saved requests and public views.
- [grade_government.py](../../scripts/grade_government.py): verifies original input versions and matching condition definitions, record, manifest and model settings before grading. A different language label or tool file cannot be silently substituted.

Condition metadata contains the ID/version, tool and error-message language, SHA-256 of the selected catalog's raw bytes, SHA-256 of the complete condition-definition file, and SHA-256 of the canonical error map. The run manifest separately hashes all task/runtime/source inputs. The v2 reference criteria and seven success checks are identical across languages. They differ from v1: `observed_evidence_integrity` replaces a required document list, and private grading no longer requires discussion of the unrequested “no additional amounts” quotation. Human review still determines factual completeness and citation support; integrity checks alone cannot do so. The canonical `task.json` retains the English reference binding; live execution always requires explicit selection. Programmatic helper defaults preserve the earlier English software-test interface, while the user-facing offline command runs both conditions by default.

The paired translations were authored and compared by AI against the same contracts. Independent human bilingual-equivalence review remains pending. Hashes and structure checks cannot establish semantic equivalence; a reviewer must verify that neither language adds a hint, omits a restriction or changes certainty. Existing administrative, Arabic source-transcription and run-level semantic reviews remain separate.

## Local checks and a fresh v2 API pair

The offline command executes the same eleven authored evaluator cases once in each condition, using separate fresh states and export directories:

```sh
python3 scripts/run_government_software.py --tool-language both
```

This produces 22 condition-specific checks of one task, not 22 tasks or model runs. Cases include sufficient alternative retrieval paths and incomplete evidence that passes integrity but fails semantic fixture review. Tests also cover real tool observations under both languages, malformed arguments, unknown tools/sources, private diagnostic separation and rejection of changed schemas or mislabeled records.

When an actual API pair is requested and the selected model/account/network are configured, use the same exact model identifier and settings for two fresh episodes:

```sh
python3 scripts/run_government_model.py --live --model gpt-6-astra --tool-language ar
python3 scripts/run_government_model.py --live --model gpt-6-astra --tool-language en
```

Access to `gpt-6-astra` was verified by model discovery and the [actual guided v1 pair](live_pilot_01.md). No paid v2 inference was performed during the prompt revision itself; the subsequently authorized [v2 API pair](live_pilot_02.md) has now completed with automatic checks passed and human grading pending. See the [API guide](model_api.md) for secure credentials and grading. Do not pass one episode's answer/history into the other. Preserve both results, including ordinary model failures and infrastructure failures, and apply the same v2 reference criteria to each. The runner makes no automatic retries or model substitutions.

One pair is a development smoke test, not a statistically reliable language-performance result. Before a comparative experiment, fix model/settings, task revisions, repeat count and run order in advance; interleave or counterbalance order across repeats, retain all attempts, and report infrastructure failures separately. A conclusion about broad Arabic tool competence needs more independently reviewed task families. Preserve the earlier v1 records unchanged: their guided English context/policy and old grading requirements mean they cannot stand in for v2 runs or be pooled with v2 to isolate a language effect.
