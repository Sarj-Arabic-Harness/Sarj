# Government pilots through Amazon Bedrock

The optional Bedrock Converse adapter uses the existing government task runtime,
retained documents, bilingual tool contracts, artifact storage and evaluators.
Bedrock generates tool requests; only the local registered tools execute them.
It does not create a Bedrock Agent, enable web search or send government filings.
Model outputs and automatic checks remain subject to independent human review.

Working account/model combination: **Claude Sonnet 4.6**, invoked through
`us.anthropic.claude-sonnet-4-6` in `us-east-1`. See the
[Task 22 completion pilot](task22_completion.md) for actual native API
exchanges, artifacts and evaluation caveats. The earlier
[Sonnet 5.5 access rejection](bedrock_setup.md) remains preserved separately.

[Tasks 23–30 results and unresolved Task 30 AR infrastructure](bedrock_tasks23_30_live_pilot.md) preserve all native exchanges, retries selected for infrastructure only, actual files and blank reviews.

**7 November access update:** the user renewed the expired credential. A fresh compatibility request to Sonnet 4.6 returned HTTP 200 and one tool proposal. The [earlier recovery report](batch04_protocol_recovery.md) preserves the expired-token rejection. The [six new task trials](batch04_single_call_reruns.md) use the provider constraint below; the earlier model outcomes remain unchanged.

## Configuration and verified model selection

Configure `SARJ_BEDROCK_API_KEY` securely, `SARJ_AWS_REGION=us-east-1`, and
`SARJ_BEDROCK_MODEL_ID=us.anthropic.claude-sonnet-4-6`. Never put the
key in commands, the repository, request logs or chat. The transport uses a
Bearer header over verified HTTPS, the inherited proxy, no redirects and no
automatic retries. It does not read credentials unless live execution is selected.

On 6 November 2026, AWS rejected Sonnet 5.5 as unavailable for this account.
After the user authorized testing alternatives, metadata discovery identified
Sonnet 4.6 and its US inference profile. One capped connection request returned
normally (23 input and 7 output tokens). Candidate testing stopped at that first
working model; Sonnet 5 and 4.5 were not invoked. The runner does not silently
prepend a prefix, change models, resolve a different profile after failure or
fall back to OpenAI. Model selection is recorded before each cohort.

The initial pilot overrode the old Sonnet 5.5 environment default explicitly.
The published environment now selects `us.anthropic.claude-sonnet-4-6`; this value
was verified before the Task 22 completion pilot. The explicit `--model` below
also records the intended profile independently of environment defaults.
The profile routes inference within its AWS-defined region set; the API
destination remains in `us-east-1`.

Required runtime host: `bedrock-runtime.us-east-1.amazonaws.com`. Read-only model
and profile discovery uses `bedrock.us-east-1.amazonaws.com`. AWS documentation
and pricing use `docs.aws.amazon.com` and `aws.amazon.com`.

## Commands

Offline adapter and OpenAI regression checks (no hosted calls):

```sh
cd /workspace/Sarj
python3 -m unittest tests.test_government_bedrock tests.test_government_model tests.test_government_walkthrough -v
```

Only for an explicitly authorized live pilot with applicable AWS credit/billing
coverage, run two fresh episodes with the same provider, profile and settings:

```sh
python3 scripts/run_government_model.py --live --provider bedrock \
  --model us.anthropic.claude-sonnet-4-6 --region us-east-1 \
  --task-id GOV-TA-KW-001-ar --tool-language ar \
  --timeout 180 --max-output-tokens 16384 --prompt-cache 5m
python3 scripts/run_government_model.py --live --provider bedrock \
  --model us.anthropic.claude-sonnet-4-6 --region us-east-1 \
  --task-id GOV-TA-KW-001-ar --tool-language en \
  --timeout 180 --max-output-tokens 16384 --prompt-cache 5m
```

Use the linked pilot report for the exact retained results, rather than treating
these example commands as execution evidence. Do not combine one Bedrock condition
with an earlier OpenAI condition as a matched pair. A matched pilot for Tasks 22–30
requires 18 Bedrock episodes using the same model/settings. Different providers
may use different tokenizers, reasoning defaults, filtering and tool-use behavior.

## Protocol and evidence

`runtime/government_bedrock.py` translates only API representation: shared Arabic
policy and execution limits go in Converse `system`, and the actual request and
observations go in `messages`. Native `toolSpec` names, descriptions and input
schemas come from the same condition contracts as the OpenAI adapter. Tool
results use native `toolResult` JSON. Runtime-delivered user follow-ups occur
after the corresponding tool result, never in the initial request.

The native Converse interface has no OpenAI `store`, `parallel_tool_calls` or
`reasoning.effort` parameters. Those flags are not sent. For explicit Claude
model IDs and US/EU/APAC/global Claude profile IDs, adapter v2 requests
`additionalModelRequestFields.tool_choice.disable_parallel_tool_use=true`, while
leaving `toolConfig.toolChoice.auto` in place. This allows a final answer or at most
one tool proposal. Do not repeat `tool_choice.type` in the additional fields:
AWS rejects it as conflicting with `toolConfig.toolChoice.auto`. The corrected
combination was accepted by Sonnet 4.6 on 7 November 2026. Other providers and
unresolved ARN targets receive no Claude-specific parameter; they retain the
runtime guard. Settings record the requested constraint and adapter version.

The runtime still rejects multiple calls without partial execution if a provider
returns them despite the constraint. This changes provider request configuration
only: no source-derived instructions, tool definitions, task limits or grading
are changed. Historical adapter-v1 results keep their original requests and
evaluations. OpenAI reasoning-effort flags are
rejected for Bedrock; thinking uses the provider default. Provider reasoning
continuation blocks and signatures are retained unchanged in native history;
they are not graded as answers or treated as public task evidence.

`api_calls/NNN.request.json` is the exact submitted JSON body. `settings.json`
records the HTTP endpoint including the requested profile. Successful native
response fields are retained in `NNN.response.json`; headers and raw error bodies
are excluded. Fixed allowlisted AWS error codes and HTTP status are retained in
`attempts.json`. `NNN.normalized.json` is explicitly an internal dispatcher
representation, not the native API response. A truncated response is retained
but not accepted as a final answer or automatically continued.

Converse does not return a served model ID; `record.model.returned` is empty,
and the requested profile remains identified separately. All source/runtime
inputs, review templates and actual artifacts use the existing snapshot rules.
Generate a native walkthrough with:

```sh
python3 scripts/export_government_walkthrough.py --run-dir /path/to/episode
```

## Caching and accounting

Caching is explicit and defaults to off. `--prompt-cache 5m` adds cache checkpoints
after tools, after system instructions and at the last two user/tool-result
messages (at most four checkpoints). No source text, tool result, model output or
instruction is shortened or summarized. Caching is a recorded model-run setting,
not a change to the benchmark task. Cache hits depend on provider support,
minimum prefix length, routing and expiration; they are never assumed.

AWS documents that Converse `inputTokens` excludes both cache reads and writes.
Normalized input tokens therefore equal `inputTokens + cacheReadInputTokens +
cacheWriteInputTokens`; normalized total adds `outputTokens`. Raw provider usage,
including its original `totalTokens` and TTL-specific cache details, remains in
the native response. Summaries retain the separate observed billing buckets.
Missing/invalid usage makes aggregate coverage unknown, with observed subtotals
still retained. `cost_usd` remains null: token accounting does not prove the
effective tariff, credit eligibility or the invoice amount.

The user's pricing screenshot listed Sonnet 5.5 rates of $2/M ordinary input,
$10/M output, $2.50/M 5-minute cache writes, $4/M 1-hour cache writes and $0.10/M
cache reads. These Sonnet 5.5 prices must not be reused as Sonnet 4.6 prices.
They are a supplied planning reference, not proof of account, region/profile
pricing or available promotional credit. AWS budgets notify;
they do not guarantee that inference stops at credit exhaustion.

Official protocol references checked during integration:

- [Converse API](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html)
- [API key authentication](https://docs.aws.amazon.com/bedrock/latest/userguide/api-keys-use.html)
- [Prompt caching and input-token accounting](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html)
