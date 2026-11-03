# Lebanese identity-replacement API protocol

The active runtime now uses complete-document `list_documents`, `search_documents`, and `read_document` tools alongside the existing file tools. Citations are `[DOCUMENT_ID#pPAGE:LSTART-LEND]`; all cited lines must have been observed before the saved checklist or public claim. Historical live-pilot links below preserve the original selected-passage contract. The [new complete-document paired pilot](lb_identity_live_pilot_02.md) completed both episodes normally with all deterministic checks passed. Its exact inputs, answers, local deliverables and unfilled reviews are preserved at frozen commit `783d40f`. Semantic/Quality and source/interface review remain pending. The first selected-passage pilot remains historical evidence.

`GOV-TA-LB-002-ar` (internal revision 2.0) uses the shared Responses API runner and the [local preparation package](../../domains/government/scenarios/lb_identity_replacement/README.md). The [original design](lb_identity_replacement/README.md) remains a preimplementation record. This remains a development task with human review pending, not formal benchmark admission.

## Frozen paired conditions

Run Arabic tools first, then English tools, once each with a fresh conversation and isolated empty file workspace. Use `gpt-6-astra`, as in the previous government pilots. Freeze all task/source/runtime/evaluator inputs and settings before either inference. The selected settings are 8,192 maximum output tokens per response, a 60-second HTTP timeout capped by the remaining task time, no explicit reasoning-effort override, no automatic retry, `store=false` and sequential function calls. The task retains its specified 180-second wall budget, 20 actions, 12 tool calls and no user turns.

The higher response allowance accommodates an Arabic checklist inside a `save_packet` argument, whose declared limit is 12,000 characters; ordinary messages remain limited to 6,000 characters. The per-request timeout accommodates that longer tool call without extending the total task budget. These are pre-inference choices, not changes made to obtain a passing answer. A truncated output, timeout, model failure or unexpected tool choice is preserved and reported. Fix demonstrated software defects separately; never silently replace the original attempt.

Only tool descriptions, parameter/result descriptions and ordinary error prose vary. Request, Arabic citation instruction, runtime limits, identifiers, schemas, complete source text/files and evaluator remain fixed. The public request contains no expected form identifier, reference answer or hint about the source discrepancy. The runner offers exactly six local functions: list/search/read documents, import a source file, save a packet and read the packet. No browser, shell, hosted code tool, persistent memory service or government submission API is offered. Pretrained model knowledge remains possible; the evaluation checks observable support against the actual sources read.

## Actual files and review evidence

The package's trusted handler factory creates a separate file workspace for each trial. Import copies unchanged official PDF bytes. Save writes immutable checklist/manifest revisions referencing existing artifact IDs. A successful write is not proof of semantic correctness: a wrong but structurally valid form can be imported and saved.

Before evaluation, the runner exports the actual workspace files into the episode's `artifacts/` directory. The run record binds their relative paths, byte counts and SHA-256 hashes. Grading verifies the actual retained tree, replays state transitions in a fresh isolated workspace, and checks receipts against saved content. It never creates a missing claimed attachment afterward from the source catalogue. No machine-specific absolute workspace path is used as a grading authority.

Retain exact API requests/responses, initial public inputs, all observed calls/results, final answer, actual packet files, source/code snapshots, pending evaluation and unfilled human template for each condition. The walkthrough links these artifacts. Five automatic checks address integrity and execution; six semantic checks and the shared Quality rubric remain pending for the approximately ten-task human-review batch. Automated passing checks do not establish that a procedural claim is correct or a selected form is appropriate.

## Execution and verification

The user authorized this runtime and API experiment. Use the configured `SARJ_OPENAI_API_KEY` environment binding without printing, passing or saving its value.

```bash
python3 scripts/run_government_model.py --live --task-id GOV-TA-LB-002-ar --model gpt-6-astra --tool-language ar --max-output-tokens 8192 --timeout 60 --output NEW_AR_EPISODE_DIRECTORY
python3 scripts/run_government_model.py --live --task-id GOV-TA-LB-002-ar --model gpt-6-astra --tool-language en --max-output-tokens 8192 --timeout 60 --output NEW_EN_EPISODE_DIRECTORY
```

The pair plan records the frozen commit, ordered conditions and input hashes. Existing output directories are rejected. After both episodes, compare the exact initial provider requests, verify unchanged input hashes, inspect all substantive communications and saved packet content against observed evidence, and label that inspection as AI analysis rather than human scoring. Archive and push all new evidence before further construction.

Later human grading must run from the exact frozen checkout and bind the original record, artifact tree, input manifest and completed review. Historical Task 1, Egypt and UAE episodes continue to use their own original commits/snapshots; current shared runtime changes do not rewrite them.
