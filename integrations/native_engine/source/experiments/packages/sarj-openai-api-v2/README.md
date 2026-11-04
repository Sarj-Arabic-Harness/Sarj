# Sarj: phase-aware OpenAI API pilot v2

Run the same ten original Sarj tasks once with `gpt-6-luna` and once with
`gpt-6.1-sol`. This is a CPU-only Colab package: no model downloads, vLLM server
or GPU are required. Service tools operate on local simulated databases.

## Upgrade in the existing Colab notebook

Upload `sarj-openai-api-v2.zip` using the supplied upgrade cell. It exports the
v1 evidence, extracts this release into a fresh directory, reuses the existing
Python environment and **the same shared cost ledger**, and runs offline tests.
It then parses the saved failed response again without executing any action,
calling an API, changing v1 records or assigning a score.

The new workflow is `SARJ_API_WORKFLOW_V2`; the original
`SARJ_API_WORKFLOW` remains available. After the offline upgrade is checked, use
the separate v2 smoke cell to check real API access. Run all ten tasks for each
model again under this declared v2 interface condition; do not mix v1 and v2
results into one score. The new batch gets a fresh output directory and still
shares the original $5 guard. No previous request is silently resumed or retried.

No GPU, GitHub clone or model download is needed. The API key is read privately
from Colab Secrets for later paid cells and is not stored in results. Download
all results before disconnecting; keep v1's stopped run as adapter-limited
historical evidence.

## What changed and why

The v1 parser required exactly one assistant message per API response. The real
Luna response contained a `commentary` message proposing a guide lookup, followed
by a `final_answer` message asking for the user's name. This is a valid phased
API response, but ambiguous to the undeclared v1 JSON-action mapping. V1 stopped
before executing either action, correctly leaving the run unscored.

V2 adds an explicit public interface instruction: only a unique `final_answer`
message contains the executable Sarj action. Commentary remains recorded and is
replayed in the next request with its original phase; it is not dispatched to
tools, delivered to the simulated user, or counted as an action, observation,
consent or evidence. Thus a guide lookup written in commentary creates no guide
result and receives no evaluation credit. Selection depends only on the native
phase, never on which action looks useful. The API's `final_answer` phase can
contain an `ask_user` or `tool_call` Sarj action; it does not itself finish a task.

A single message with absent/null phase is an explicit compatibility case.
Multiple final phases, missing final phases among several messages, mixed
unphased/phased output, unknown phases and commentary after the final phase
remain rejected. Multiple text chunks inside a message concatenate exactly,
without inserting text or repairing JSON. Opaque encrypted reasoning remains
in the raw provider record and is not replayed, as in v1.

This changes the declared model interface, not task rules or answers. The old
response replay is a parser diagnostic only: it cannot establish what the model
will do with v2's new interface instruction, or retroactively approve a v1 task.
Native function calling remains a possible separate future adapter; this release
continues the existing JSON action interface.

## What is held fixed

The ten scenarios, public requests, policy text, tool contracts/implementations,
starting state, fixed user facts, consent rules, events, task limits and evaluator
are copied from the previous combined-run snapshot. `PROVENANCE.json` records
each baseline source hash. `MANIFEST.json` hashes this complete package.

The interpreter remains `gpt-5.4-mini-2026-03-17`. It maps an agent question to a
meaning; the fixed simulator chooses the allowed reply. It cannot freely invent
user facts or consent. Its original prompts and models are unchanged. The API
transport adds `service_tier: default` when absent, saving both the original and
actual body plus a one-field change record.

All ten tasks are run in their original MSA condition. This run does not measure
dialect robustness or statistical reliability across repeated trials.

## Declared API condition

Both agents use the Responses API, `reasoning.effort: low`, Standard processing,
`store: false`, and an 8,192-token output limit **including reasoning tokens**.
Unsupported sampling parameters are omitted. Original task wall/step/tool/user
limits remain unchanged; measured simulator latency is excluded from agent wall
time as in the original runtime.

The original public four-action interface is preserved:
`tool_call`, `ask_user`, `assistant_message`, `final`. Responses JSON mode
produces JSON text; the runner independently validates the action. This is not
native OpenAI function calling. Unlike the previous vLLM grammar, JSON mode
does not enforce the four-action schema during decoding. Results must be labelled
with this interface condition when comparing providers.

Every request includes the complete public action history plus preserved, phase-labelled provider commentary. Private state, fixed future
replies and evaluation answers are not placed in the agent prompt. Opaque prior
reasoning items are not replayed. There is no automatic retry, JSON repair,
argument replacement, history truncation, or hidden consent gate. A well-formed
call with invalid arguments receives the original runtime's ordinary error.

Model IDs are checked exactly against the returned ID. If an account cannot
access one of these models, or the provider returns a different identifier, the
smoke check stops for inspection; no substitute is silently selected.

## Budget and records

All agent requests, interpreter requests and smoke checks share a persistent
**$5 local budget guard**. It reserves a conservative input allowance and the
maximum output cost before each request. Afterward, authoritative API usage
settles the allowance. An unknown response, uncertain usage, unexpected model,
or unaffordable next request halts further calls. Reservations survive process
restarts. Do not delete the ledger to continue a partially charged run.

The ledger is `/content/sarj-openai-api/cost-ledger.json`, outside individual
upload sessions. It survives rerunning Cell 1 within the same Colab runtime;
deleting/disconnecting the runtime can erase it. This guard covers this runner,
not other applications or account-wide spending. It is a conservative pricing
estimate, not a provider billing guarantee. Pricing changes require review.

Verified Standard token rates on 2026-10-25, USD per million:

| Model | Input | Cached input | Output, including reasoning |
|---|---:|---:|---:|
| gpt-6-luna | 0.10 | 0.01 | 0.50 |
| gpt-6.1-sol | 2.00 | 0.10 | 10.00 |
| gpt-5.4-mini-2026-03-17 | 0.75 | 0.075 | 4.50 |

The guard additionally allows for the highest documented GPT-6 cache-write
multiplier and limits its conservative input bound to 200,000 tokens, below the
long-context price threshold. A byte-based reservation is deliberately larger
than the expected token count; it is not reported as actual token usage.
Unknown cache/reasoning details remain null. Reasoning tokens are already part
of output tokens and are never charged twice.

Each task folder contains:

| File/folder | Purpose |
|---|---|
| `setup.json`, `public_case.json` | Exact model condition, task limits, source hashes and public input |
| `steps/step-NNN/request.json` | Exact API request body, without authorization headers |
| `steps/step-NNN/response.raw.json` | Exact native Responses body, saved before parsing |
| `steps/step-NNN/action.json` | Parsed selected action, unchanged |
| `steps/step-NNN/assistant.messages.json`, `phase_selection.json` | All returned assistant text and phases; exact selection and nonexecuted commentary diagnostics |
| `steps/step-NNN/feedback.*.json` | Tool observation, delivered user reply or labelled controller signal |
| `steps/step-NNN/delivery_evidence.json` | Evidence that a public input was included in a recorded request |
| `private/interpreter/` | Separate interpreter requests, responses, decisions and usage |
| `private/state_*.json`, `trace.json` | Starting/final state, commits, events and original runtime trace |
| `record.json`, `summary.json` | Canonical run and termination, tokens, time and evaluation eligibility |
| `evaluation.json` | Original deterministic checks; semantic checks remain pending |
| `costs.json` | Separate agent/interpreter estimates and conservative accounted costs |

API bodies include only the reasoning material the provider actually returns;
the runner does not expose hidden internal reasoning. Delivery evidence proves
which text was sent and accepted in a completed exchange, not that a model
understood it. `model_calls` counts recorded request attempts, including requests
whose server outcome is uncertain; `adapter_request_attempts` also includes
requests blocked before transport. Provider usage is the authoritative token
measurement; no local tokenizer equality claim is made.

## Evaluation and known limits

The original evaluator checks resulting state, required evidence, consent,
constraints and communication. A final answer alone is not a pass. Mechanical
checks run automatically; semantic judgments remain pending for the subsequent
audit. Software-test fixture approvals never become human approvals of model
runs. Quality and some safety/utility checks require that audit. Efficiency is
recorded per run; robustness needs matched dialect or perturbation runs later.

Model mistakes with valid delivery evidence remain visible and the next task
continues. Incomplete API/recording evidence, accounting uncertainty, or evaluator
failure stops the batch and leaves remaining tasks unattempted. Partial results
are exported. No overall success rate is assigned while required reviews remain
pending.

This package preserves the previous pilot's known review limitations: some
fixed user facts are exposed only once, some repeated/unsupported questions
receive generic fixed fallbacks, validation-error field ordering can vary, and
some evaluation labels require manual inspection of the full conversation.
These are not silently repaired for one model. Attribute failures using the raw
trace and delivered observations before claiming they are solely model errors.

## Files and verification

`api_protocol.py` builds and validates phased Responses exchanges; `api_transport.py`
records one request; `api_budget.py` guards shared spending; `api_loop.py`
connects responses to the frozen `Trial`; `run_api.py` performs preflight,
smoke and the sequential batch; `colab_workflow.py` manages upgrade, upload and export; `audit_saved_response.py` checks old evidence offline.
`snapshot/` holds the unchanged benchmark implementation. `api_tests/` uses
synthetic serving/interpreter responses with live HTTP blocked. These tests
cover all ten main and alternative reference paths; they establish software
behavior, not actual model performance or API account access.

```bash
python -m unittest discover -s api_tests -q
python run_api.py preflight --output-root /tmp/sarj-openai-preflight
```

Official references:
[Luna](https://developers.openai.com/api/docs/models/gpt-6-luna),
[Sol](https://developers.openai.com/api/docs/models/gpt-6.1-sol),
[interpreter](https://developers.openai.com/api/docs/models/gpt-5.4-mini),
[pricing](https://developers.openai.com/api/docs/pricing),
[JSON mode](https://developers.openai.com/api/docs/guides/structured-outputs),
[reasoning and assistant phase preservation](https://developers.openai.com/api/docs/guides/reasoning#phase-parameter).
