# Amman Task 7 paired API protocol

`GOV-TA-JO-002-ar` creates a generic Arabic, unsubmitted preparation-reference packet from the complete official Greater Amman demolition service card and user manual. The user directed completion of this task before moving to another candidate. See the [task package](../../domains/government/scenarios/jo_amman_demolition_preparation/README.md) and [evaluation protocol](../../domains/government/scenarios/jo_amman_demolition_preparation/evaluation_protocol.md).

## Choices fixed before inference

Run one fresh Arabic-tool condition followed by one fresh English-tool condition using `gpt-6-astra`, the model used in the earlier government pilots. Use an isolated empty packet workspace and conversation per condition. Only tool documentation and ordinary error prose vary; the natural Arabic question, minimal Arabic citation instruction, identifiers, executable schemas, complete sources, storage, criteria and budgets stay fixed.

The task permits 32 steps, 24 tool calls, 300 seconds, zero additional user turns and 12,000 characters per public message. The saved-guide tool independently allows 12,000 characters. The larger bounded allowance accommodates a fourteen-row inventory, conditional stages, source caveats and citations without requiring a particular answer length. It is set prospectively for this task, not adjusted to an observed answer.

Use **8,192 maximum output tokens per API response**, **90 seconds per HTTP request capped by remaining task time**, provider-default reasoning, sequential function calls, `store=false` and no automatic retries. The token cap must accommodate a `save_packet` call carrying the Arabic guide plus JSON arguments; it is separate from character limits. These values are declared before the first live request. A short correct packet remains valid; unused budget earns no penalty.

Freeze a clean committed checkout, exact input hashes, the orchestration script and both initial request previews before inference. Compare initial payloads to confirm that only the matched tool-language documentation changes. Abort remaining conditions if inputs change or infrastructure/evaluator/artifact-export integrity fails; retain every attempt. An ordinary model failure remains evidence and does not prevent the other condition. No silent rerun, model substitution or post-result criterion change is permitted.

## Model capabilities and saved evidence

The offered tools are exactly six local functions: full-document list/search/read, actual source-file import and local packet read/save. No browser, shell, hosted calculator, persistent-memory service, citizen database or government submission/status API is offered. Pretrained knowledge cannot be disabled; scoring requires material claims to be supported by the actual observed sources. The manual's screenshots do not become a supplied applicant or official state.

Import preserves original PDF bytes. Save creates real immutable checklist/manifest revisions linked to existing artifact IDs. The runner must export actual workspace files before evaluation and bind their paths, sizes and hashes to the run record. It cannot recreate missing claimed artifacts from the reference after execution.

Retain all exact API inputs/outputs, observed tool calls/results, final and attempted answers where applicable, actual imported files, saved packet revisions, source/code snapshots, usage, pending evaluation and unfilled record-bound human templates. The API walkthrough must link the actual saved checklist; a concise final receipt is not a substitute for the packet content when reviewing the model's work.

## Running and inspecting

Use the configured `SARJ_OPENAI_API_KEY` binding through the existing runner without printing or saving its value. The paired orchestrator additionally freezes inputs and enforces the no-retry/abort rules.

```bash
python3 -B scripts/run_government_model.py --live --task-id GOV-TA-JO-002-ar --model gpt-6-astra --tool-language ar --max-output-tokens 8192 --timeout 90 --output NEW_AR_DIRECTORY
python3 -B scripts/run_government_model.py --live --task-id GOV-TA-JO-002-ar --model gpt-6-astra --tool-language en --max-output-tokens 8192 --timeout 90 --output NEW_EN_DIRECTORY
```

After execution, verify unchanged frozen hashes, exact first-request previews, strict input/artifact checks, grading replay, actual file exports, citation observation chronology and blank-template digests. Label any content inspection as AI analysis, not human scoring. Keep unknown dollar cost null. One fixed-order pair is a development pilot, not an estimate of language effects or admission to the complex core.

Independent source/transcription, task solvability, Arabic, tool equivalence, citation entailment, packet correctness/completeness and Quality review remain pending until actually supplied. Later human grading must use the exact frozen checkout, record, input manifest, exported artifact tree and separately completed review. Archive all new evidence and preserve historical outcomes before further construction.
