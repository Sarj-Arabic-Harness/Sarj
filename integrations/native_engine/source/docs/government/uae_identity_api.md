# UAE identity task: development API pilot

The shared runner supports Task 3 (`GOV-GI-AE-001-ar`, internal revision `2.0`). The [saved specification](uae_identity_routing/README.md) preserves the earlier design checkpoint. The current package preserves its natural request and substantive criteria while replacing selected passages with complete-document retrieval and page/line citations. The [executable package](../../domains/government/scenarios/ae_identity_service_routing/README.md) implements that design.

Freeze the implementation commit, exact input hashes and first-request previews before inference. Run one Arabic then one English tool condition using `gpt-6-astra`, 4096 maximum output tokens per response, a 45-second call timeout bounded by remaining task time, and no explicit reasoning-effort override. Each episode starts a fresh conversation and the same immutable three-document catalogue. Limits are 20 actions, 12 tool calls, zero user follow-ups, 180 seconds and 6000 characters per assistant message. This is an integration pilot, not a statistical language comparison.

Only tool documentation and ordinary errors change language. The Arabic request, short Arabic evidence instruction, Arabic neutral execution limits, identifiers, schemas, original source text and evaluator remain fixed. The three local complete-document functions are the only offered capabilities. No hosted search, shell, code execution or government API is enabled. Pretrained knowledge still exists; support is assessed through observable claims and observed evidence.

```bash
python3 scripts/run_government_model.py --live --task-id GOV-GI-AE-001-ar --model gpt-6-astra --tool-language ar --output NEW_AR_DIRECTORY
python3 scripts/run_government_model.py --live --task-id GOV-GI-AE-001-ar --model gpt-6-astra --tool-language en --output NEW_EN_DIRECTORY
```

Live calls use the authorized `SARJ_OPENAI_API_KEY` environment binding without displaying its value. The transport uses `store=false`, sequential tool calls and opaque encrypted continuation; no automatic retries or model substitution. Preserve every attempt. A legitimate model failure remains valid pilot evidence; fix and separately version only demonstrated task/software defects.

Each episode retains numbered exact requests, selected successful response fields, sanitized failure records, provider usage, runtime observations/state, a pending evaluation, an unfilled human review template and exact source/code snapshots with hashes. The model never receives private reference answers, extraction notes or scoring criteria. Export the readable observable-call trace with:

```bash
python3 scripts/export_government_walkthrough.py --run-dir EPISODE_DIRECTORY
```

Encrypted continuation remains opaque; the walkthrough explains observable inputs, tool choices/results and output, not hidden reasoning. Audit first-request equality to the frozen preview, history ordering, actual tool outputs, input hashes, unchanged state and the three automatic checks. Inspect final answers against U1–U8 separately as AI-assisted notes, without filling human ratings. Formal source/Arabic/equivalence and semantic/Quality review remains deferred to the approximately ten-task batch.

The [evaluation protocol](../../domains/government/scenarios/ae_identity_service_routing/evaluation_protocol.md) defines success and the strict human grading command. Historical runs must be graded from their frozen checkout; changing the shared registry/runner for later tasks does not authorize rewriting recorded hashes.

The [first actual paired pilot](uae_identity_live_pilot_01.md) completed under the historical selected-passage contract. Those archived results are unchanged and do not validate the migrated complete-document runtime. The [new complete-document paired pilot](uae_identity_live_pilot_02.md) completed both episodes normally with all deterministic checks passed. Its exact inputs, answers, local deliverables and unfilled reviews are preserved at frozen commit `783d40f`. Semantic/Quality and source/interface review remain pending. The first selected-passage pilot remains historical evidence. Human review remains pending.
