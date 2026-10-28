# Trying the first task with a model API

The shared runner also supports Egyptian Task2 via `--task-id GOV-TA-EG-001-ar`; see its separate [API protocol](egypt_attestation_api.md). The instructions below describe the Lebanese default task.

`scripts/run_government_model.py` is a small optional model adapter for
`GOV-GI-LB-001-ar`, task version `2.0`. The task is an information request over four retained original
DGCS resources. The agent chooses its own actions; the driver executes the local
tools and returns their actual observations. This is a development pilot, not a
completed benchmark release or a human-scored model result.

The [first live paired pilot](live_pilot_01.md) completed with `gpt-6-astra`
under the earlier guided v1 prompt. Both episodes produced final answers and
passed that version's deterministic checks; semantic/Quality grading remains
pending. Those immutable records do not test the revised v2 task. A subsequent
[actual v2 pair](live_pilot_02.md) has now completed: both episodes produced
answers and passed automatic checks, with independent human grading pending.

The CLI requires an explicit `--tool-language ar` or `--tool-language en`.
These [matched conditions](tool_language_conditions.md) vary tool descriptions,
argument/result explanations and ordinary error messages together. The natural
Arabic question, short Arabic shared instruction, neutral Arabic execution limits,
source content, answer requirement and scoring stay identical across conditions.
The condition version is `gov-tool-interface-v2-minimal-ar`.

## What the model does and what the driver does

The initial API request has four model-visible components:

1. `instructions`: the short shared Arabic text from `policy.md`, supplied once
   per request. It asks for an Arabic, source-supported answer, passage citations
   and an explanation of evidence gaps. The filename is a legacy schema binding,
   not an official government policy or a solution plan.
2. An initial `developer` message: neutral Arabic execution limits, including
   sequential tool calls, action/tool/time/character budgets and no user replies.
3. A `user` message containing only the natural Arabic question. There is no
   additional task context, prescribed reading list or answer checklist.
4. Native function definitions for `list_source_documents` and
   `read_source_document`, using the selected documentation language. Their
   descriptions include result schemas, ordinary errors and the read-only effect
   because the native function schema has no dedicated result/error fields.

`public_initial.json` saves the runtime's public audit view; it is not serialized
into the API prompt. The authoritative sent payload is
`api_calls/001.request.json`, followed by the corresponding numbered requests.
The shared instruction is not duplicated in the conversation history.

The model can select these functions and then answer in Arabic. There is no search ranking, live
government connection, browser, shell, file access, applicant record or simulated
user in this task. Listing the fixed collection avoids introducing an uncalibrated
retrieval-ranking component.

For each function call, the driver passes the requested name and arguments to
`Trial.step`. Trial validates and executes the allowed local operation. The driver
sends the result as `function_call_output` with the matching API `call_id`, and
continues until a final answer or a declared limit/error. Unknown tools and invalid
arguments produce ordinary recorded tool errors; the model may respond to them.
The driver never runs arbitrary model code, supplies an answer key, silently retries
an error, or substitutes a different model.

The source documents are initially available through tools. Private task checks,
reference answers, private review records and complete initial database are
not sent as the prompt. All retained evidence must remain outside an evaluated
agent's filesystem or tool access. The public projection is an application
interface, not an operating-system sandbox.

## Validate locally first

From `/workspace/Sarj`:

```sh
python3 scripts/validate.py
python3 -m unittest tests.test_government_model -v
python3 scripts/run_government_software.py
```

These commands make no hosted-model calls. The model-runner tests use explicitly
labelled fake API responses while executing actual source tools. Software fixtures
validate the construction and grader; they do not establish model performance or
complete the task's independent administrative, Arabic and transcription reviews.

## Explicitly requested live run

Choose an exact model identifier available to your API account. On 25 October
2026, model discovery and the retained live v1 pair confirmed access to
`gpt-6-astra` in this environment. Other advertised models have not been tested
here; the generic name `gpt-6` is not used as an assumed API identifier.
The adapter requires `--model` and `--tool-language`; it does not switch models
or language conditions after an error.

Provide the credential securely through environment settings. The default binding
name is `SARJ_OPENAI_API_KEY`; this avoids the cloud settings tool's reserved
`OPENAI_` prefix. Do not paste a credential into chat, commands, tracked files or
run metadata. The HTTPS destination is `api.openai.com`. Its network access and
credential binding must be usable before a live call; this change does not add
them automatically.

Only when a billable run has explicitly been requested:

```sh
python3 scripts/run_government_model.py --live --model gpt-6-astra --tool-language ar
python3 scripts/run_government_model.py --live --model gpt-6-astra --tool-language en
```

For a local installation already using the conventional variable, explicitly
select its name without passing its value:

```sh
python3 scripts/run_government_model.py --live --model gpt-6-astra --tool-language ar --api-key-env OPENAI_API_KEY
```

The driver does not read credentials without `--live`, does not load `.env` files,
and does not fall back to a different platform credential. Default per-call timeout
is 45 seconds, bounded further by the remaining task wall budget. The task's action
and tool budgets are enforced separately. `--max-output-tokens` defaults to 4096
per response and includes visible and reasoning tokens. Optional
`--reasoning-effort` is passed exactly as requested; unsupported settings are
preserved as provider failures rather than silently changed. Standard-library
HTTPS uses normal proxy routing and TLS verification; redirects and automatic
retries are disabled by the repository transport.

`store=false` is always sent. The driver maintains the full public API conversation,
including returned function calls/results and opaque encrypted reasoning items
needed for continuation, and resends instructions every time. Opaque continuation
state is not a benchmark answer or a human-readable chain of thought. We grade
observable actions, source support, communication and state, not private reasoning.

## Evidence and review

Each attempt creates a new ignored `runs/government-model-<timestamp>/` directory:

| Artifact | Meaning |
| --- | --- |
| `settings.json` | Requested model, task and adapter versions, prompt presentation, selected language condition/hashes, limits, credential-variable name only and live/mock classification. |
| `api_calls/` | Exact public requests and selected successful provider-response fields, including opaque continuation data. |
| `attempts.json` | Every API attempt, measured usage and sanitized status/error; raw provider errors and authorization headers are excluded. |
| `record.json` | Private Trial evidence, honestly labelled model/model-mock metadata and measured usage. |
| `public_initial.json`, `public_view.json` | Initial and final runtime public audit views; not the exact serialized API prompt. Use `api_calls/*.request.json` for the actual inputs. |
| `evaluation.pending.json` | Selected condition, deterministic findings and pending semantic/Quality judgments. Infrastructure failures remain unscored. |
| `review.template.json` | Unfilled human review form bound to the exact completed record digest. Null entries are not scores. |
| `manifest.json`, `inputs/` | Hashes and exact task/runtime/evaluator snapshots, including original source PDFs/HTML. |
| `summary.json` | Termination, usage coverage, source stability and unresolved evaluation status. |

The record, manifest and summary also include the exact condition ID/version and
language hashes. A fresh run uses only its selected catalog, and successful source
observations are identical across conditions. The grader rejects conflicting or
missing model-run condition labels before scoring.

A completed API episode is not automatically a successful task. The automatic
`observed_evidence_integrity` check requires authentic observed source content;
it does not require a particular document list or reading order. Citation-reference
and unchanged-state checks establish integrity, not meaning or completeness.
An independent
human must review the Arabic answer against the captured passages and fill actual
ratings, reasons and trace evidence in a copy of the review template. Use
`python3 scripts/grade_government.py --help` for grading the saved record with that
review. Do not use reference-fixture labels as the model's human review.

After copying the template to `review.completed.json` and recording actual human
judgments, grade from the matching code/source revision:

```sh
python3 scripts/grade_government.py --record runs/government-model-RUN/record.json --review runs/government-model-RUN/review.completed.json --output runs/government-model-RUN/evaluation.reviewed.json
```

Replace `government-model-RUN` with the actual exported directory. The grader
checks the adjacent manifest, retained input hashes and current source/code
version before judging the record. A version mismatch is an evidence error,
not a model failure; restore the original version instead of replacing its hashes.

Input/output/total token counts are summed from actual provider usage. Missing
usage remains unknown, with observed subtotals retained separately. Cost stays
`null` until the chosen model's applicable pricing is independently verified.
Simulator usage is absent because this task needs no simulator. Source files that
change during a run invalidate the episode's version-consistency check; the failed
attempt is preserved rather than overwritten or silently retried.

The [first paired trial](live_pilot_01.md) records actual v1 API responses and
usage. Preserve it unchanged and grade it only against its saved v1 inputs.
A fresh v2 episode needs a new export directory and the v2 criteria. Comparing
v1 and v2 results would change the prompt and grading as well as any language
condition; it would not isolate a tool-language effect. A completed episode,
a successful task score and completed independent human review remain separate claims.

## API references inspected

- [Official SDK model identifiers](https://github.com/openai/openai-python/blob/main/src/openai/types/shared/chat_model.py)
- [Responses parameters, state, tools and budgets](https://github.com/openai/openai-python/blob/main/src/openai/types/responses/response_create_params.py)
- [Official multi-step function-calling example](https://github.com/openai/openai-cookbook/blob/main/examples/reasoning_function_calls.ipynb)
- [Provider token-usage fields](https://github.com/openai/openai-python/blob/main/src/openai/types/responses/response_usage.py)

The sources above were retrieved from official OpenAI GitHub repositories. Direct
developer documentation was unavailable in the research environment; advertised
identifiers do not prove access for any particular account.

Selected completed government episodes are preserved in the [review archive](review_archive.md). Newly generated runs remain ignored until explicitly archived; review requires keeping the original payloads, snapshots and hashes.
