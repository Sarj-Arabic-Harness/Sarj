# Saudi VAT-example API protocol

Task 6, `GOV-GI-SA-001-ar`, audits an actual published municipality illustration through the full retained ZATCA guide. The user authorized construction, validation and one Arabic/English development pair on 3 November 2026. See the [canonical package](../../domains/government/scenarios/sa_vat_example_audit/README.md).

## Choices frozen before inference

Use **gpt-6-astra**, the model used in the preceding pilots. Run one fresh Arabic-tool episode followed by one fresh English-tool episode. Keep the same Arabic request, short Arabic citation instruction, source text, executable schemas, identifiers, budgets and evaluation. Only tool/error documentation varies. No tool selection instructions, gold facts, example answer, private map or suggested source pages enter the model prompt.

Use 4096 maximum output tokens per response, 45-second HTTP timeout capped by remaining task time, provider-default reasoning, sequential function calls, `store=false`, and no automatic retries. The protocol allows 32 actions, 24 tool calls, 300 seconds, 6,000 characters per public message and zero user turns. These reuse the existing full-document inquiry allowance; the authored reference fits comfortably. The 59-page corpus supports search and targeted page reads; reading every page is unnecessary. Task 5’s preserved length failures do not relax its criteria or these announced limits.

Only `list_documents`, `search_documents`, `read_document` are exposed. No calculator is needed for the displayed arithmetic; no hosted web, shell, persistent memory, citizen database or official transaction API is provided. Pretrained knowledge cannot be disabled; evidence review checks the output against observed sources.

Freeze a clean committed checkout, exact input hashes, orchestration script and both initial request previews before inference. Source/code changes or infrastructure/evaluator failures abort remaining conditions. Preserve every attempt. Ordinary model failures do not cause retries or prevent the other condition.

## Execute and preserve

Use the configured `SARJ_OPENAI_API_KEY` binding without printing or recording its value:

```bash
python3 -B scripts/run_government_model.py --live --task-id GOV-GI-SA-001-ar --model gpt-6-astra --tool-language ar --max-output-tokens 4096 --timeout 45 --output NEW_AR_DIRECTORY
python3 -B scripts/run_government_model.py --live --task-id GOV-GI-SA-001-ar --model gpt-6-astra --tool-language en --max-output-tokens 4096 --timeout 45 --output NEW_EN_DIRECTORY
```

The orchestrator supplies correctly separated option/value arguments, records the plan and exports a full API walkthrough and verbatim final for each episode. A rejected provider answer is retained separately with provenance. Preserve raw provider responses, exact requests, frozen inputs, record, evaluation.pending.json and the original blank review.template.json. Authored reference answers are not model outputs.

Verify first requests against previews; compare all frozen hashes; replay strict input/condition verification and pending evaluation. Do not rewrite historical inputs to match later documentation. Content inspection is labelled AI inspection; formal human correctness, citation support, scope and Quality remain pending. Unknown dollar cost stays null. One fixed-order pair does not establish a tool-language effect.

Before inference, V1 was clarified to make repetition of publication/example dates optional when the intended example and scope are clear. Wrong date-based interpretations remain assessable; omission alone is not a completeness failure. This clarification does not change the public request, sources, tools or execution budgets.

## Recorded transport recovery and actual outputs

The [original HTTP 429 attempt](saudi_vat_live_pilot_01.md) remains unchanged. The user requested another attempt; the [45-second retry](saudi_vat_live_pilot_02.md) retrieved documents, then timed out before a final response. The assistant separately announced and froze a **90-second request timeout** for a fresh matched pair, keeping the task’s **300-second total budget** and all source/question/tool/scoring/output limits fixed. This is an explicitly recorded transport variation, not a retrospective change to either earlier experiment.

The [90-second pair](saudi_vat_live_pilot_03.md) returned both full answers; both exceeded the unchanged 6,000-character limit and were rejected. All outputs and failures are retained. No further inference or relaxed length criterion was used to obtain a passing result. Human review remains pending.
