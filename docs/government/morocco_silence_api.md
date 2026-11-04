# Morocco Task 8 paired API protocol

`GOV-GI-MA-001-ar` compares the source-supported treatment of municipal building, habitation/conformity and full/summary birth-record-copy requests under retained Moroccan texts. It asks for a cited Arabic answer; there is no applicant, submitted case, actual expired deadline or official state. See the [task package](../../domains/government/scenarios/ma_municipal_silence_certification/README.md), [selection/design rationale](ma_municipal_silence_certification/selection_design.md) and [evaluation protocol](../../domains/government/scenarios/ma_municipal_silence_certification/evaluation_protocol.md).

## Prospective conditions and budgets

Run one fresh Arabic-tool condition followed by one fresh English-tool condition with `gpt-6-astra`, matching the model used in earlier government pilots. Reset conversation and immutable catalogue state for each episode. The Arabic question, minimal Arabic instruction, source text, identifiers, executable schemas, criteria and budgets remain identical. Only tool documentation and ordinary error prose vary. Source languages remain Arabic and French as actually published; do not silently replace the French portal page with a supposedly official Arabic translation.

The task allows 32 actions, 24 tool calls, 300 seconds, zero additional user turns and 12,000 characters per public message. This prospective bound permits a supported comparison of the distinct routes and form meanings without requiring verbosity. The corpus contains 17 PDF pages plus the retained explanatory HTML page; the budget permits targeted search or broad reading, and does not require reading every page.

API settings: **8,192 maximum output tokens per response**, **90-second HTTP deadline capped by remaining task time**, provider-default reasoning, sequential calls, `store=false`, and no automatic retries. API tokens and the character allowance are different constraints. The output-token headroom is declared before the first result; it does not promise that every output below that token cap fits the public-message character limit.

Freeze a clean committed checkout and exact input snapshots, hashes, orchestrator and both initial request previews before inference. Compare previews to establish equivalence except tool descriptions. Stop remaining conditions on changed inputs or infrastructure/evaluator failure, preserve every attempt, and diagnose it. A normal model failure does not cancel the other condition. No silent retry, model substitution or post-result source/rubric/budget change is permitted.

## Available capabilities and retained evidence

Exactly three functions are offered: `list_documents`, `search_documents` and `read_document`. They operate on the complete retained texts with neutral page/line locations. No browser, shell, calculator, citizen database, persistent-memory service, local packet writer or government submission/status API is exposed. Pretrained knowledge cannot be disabled; material claims must be supported by observed source evidence. Describing two authorities is not executing a cross-authority workflow.

Keep exact API requests/responses, tool calls/results, public messages, final or rejected provider output, provider usage, immutable source/code snapshots, input manifests, pending evaluations and blank record-bound review templates. Walkthroughs must expose the full actual model answer and every observable call. Opaque provider continuation data are not readable reasoning and should not be presented as such.

Use the configured `SARJ_OPENAI_API_KEY` binding without printing or saving its value. The paired orchestrator additionally enforces input freezing and abort rules. For an independently planned new run, the supported runner arguments are:

```bash
python3 -B scripts/run_government_model.py --live --task-id GOV-GI-MA-001-ar --model gpt-6-astra --tool-language ar --max-output-tokens 8192 --timeout 90 --output NEW_AR_DIRECTORY
python3 -B scripts/run_government_model.py --live --task-id GOV-GI-MA-001-ar --model gpt-6-astra --tool-language en --max-output-tokens 8192 --timeout 90 --output NEW_EN_DIRECTORY
```

## Post-run checks

Verify every frozen hash against retained inputs and the inference commit, exact first payloads, provider-to-trace/history correspondence, final exports, usage totals, strict grader replay, source integrity, citation observation chronology and blank template digests. Keep structural success distinct from semantic support. Task 8’s prospective parser recognizes only the three documented notation literals; they do not count as real evidence. Historical Task 7 failures remain unchanged.

Report actual outcomes, unknown dollar cost as null, one episode per condition and fixed order. Source/transcription review, Arabic clarity, tool equivalence, substantive answer/source support and Quality remain pending until actually supplied. AI inspection is a diagnostic, not a human rating. A successful model run is neither necessary nor sufficient for admitting the task into the benchmark core. Preserve and publish the complete new evidence before starting another task.
