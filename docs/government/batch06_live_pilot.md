# Tasks 51–60: live Bedrock pilot

Frozen construction: `29be0594466a6cb93c89a8cadc2b10ee0e2912c6`. Model: `us.anthropic.claude-sonnet-4-6` in `us-east-1`. One predeclared Arabic/English tool pair per task, AR then EN, two pairs concurrently, zero retries. Every actual outcome is retained.

Outcomes: `{'final': 20}`. 316 requests, 316 responses. 9/20 episodes have no automatic required-check failures. All episode inputs match their pre-inference hashes. Human review remains pending; final termination or an empty automatic-failure list is not proof of correctness.

Only tool documentation/error language changes. Arabic requests, sources, identifiers, budgets, events and graders are fixed. Bedrock single-call configuration matches the sequential runtime. Limits: 60 agent steps, 50 tool calls, 1800 seconds and 32000 characters/action; max_output_tokens 32768 per API response in both conditions. No private reference answer is sent.

| Task | Tools | Termination | Automatic findings | Full actual output | Every API call | Blank review |
|---|---|---|---|---|---|---|
| 51 | ar | final | citation_references | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-51/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-51/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-51/ar/review.template.json) |
| 51 | en | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-51/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-51/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-51/en/review.template.json) |
| 52 | ar | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-52/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-52/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-52/ar/review.template.json) |
| 52 | en | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-52/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-52/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-52/en/review.template.json) |
| 53 | ar | final | citation_references | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-53/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-53/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-53/ar/review.template.json) |
| 53 | en | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-53/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-53/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-53/en/review.template.json) |
| 54 | ar | final | citation_references, artifact_contract, structured_results, final_artifact_bound, stage_changes | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-54/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-54/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-54/ar/review.template.json) |
| 54 | en | final | citation_references | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-54/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-54/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-54/en/review.template.json) |
| 55 | ar | final | citation_references | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-55/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-55/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-55/ar/review.template.json) |
| 55 | en | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-55/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-55/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-55/en/review.template.json) |
| 56 | ar | final | structured_results, stage_changes | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-56/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-56/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-56/ar/review.template.json) |
| 56 | en | final | structured_results, stage_changes | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-56/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-56/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-56/en/review.template.json) |
| 57 | ar | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-57/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-57/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-57/ar/review.template.json) |
| 57 | en | final | citation_references | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-57/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-57/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-57/en/review.template.json) |
| 58 | ar | final | citation_references | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-58/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-58/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-58/ar/review.template.json) |
| 58 | en | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-58/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-58/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-58/en/review.template.json) |
| 59 | ar | final | citation_references, structured_results | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-59/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-59/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-59/ar/review.template.json) |
| 59 | en | final | structured_results | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-59/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-59/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-59/en/review.template.json) |
| 60 | ar | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-60/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-60/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-60/ar/review.template.json) |
| 60 | en | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-60/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-60/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/task-60/en/review.template.json) |

## Current Task 59 contract

Task 59 subsequently received an explicit field-type clarification and one [new matched pair](task59_contract_followup.md). That pair is selected for the current task. The original Task 59 structured-value findings below reflect an ambiguous public representation requirement and must not be treated as established factual errors; its original inputs and results remain retained.

## How to review

Read the [task packages](batch06.md) and originals first. `reference_answer.md` is an authored illustrative solution, not the model output. The links above expose the full actual final answer and every saved revision; raw requests/responses preserve the precise input, tool proposals, tool results and outputs. Failed/unfinished runs retain any partial files without an invented final answer.

For 52/54/56/59 review both stages and removal of stale requirements, not only the final file. For 60 inspect the actual local postcommit lost acknowledgement and subsequent confirmation. Its local save fault is controlled; no official tax payment or government outage is executed. For 51/52 inspect the unchanged original PDFs; for 53/57 check all arithmetic; for 51/55/57/58/60 assess the legal dependencies, which graph validity alone cannot establish.

Automatic citation checks validate addresses and prior observations, not claim support. Independently verify source-derived facts, conditional workflows, Arabic clarity and every private C criterion. Copy a review template to a separate review folder before filling it; do not edit frozen originals, task criteria or model files. Record C-criterion assessments in the review rationale. Original templates remain unfilled.

## Automatic findings

### Task 51 / ar — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

Citation diagnostics: `{'malformed citation syntax': 17}`. Exact targets, trace sequences and addresses are retained in the [structured report](batch06_live_pilot.json). A single-line citation must still use the declared range syntax, for example `[DOCUMENT_ID#p1:L5-L5]`.

### Task 53 / ar — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

Citation diagnostics: `{'malformed citation syntax': 26}`. Exact targets, trace sequences and addresses are retained in the [structured report](batch06_live_pilot.json). A single-line citation must still use the declared range syntax, for example `[DOCUMENT_ID#p1:L5-L5]`.

The trace contains 3 rejected tool calls with invalid arguments. Supplied argument types and missing required save keys are recorded in the structured report. These were model-proposed calls; the runtime did not silently repair or execute them.

### Task 54 / ar — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.
- `artifact_contract`: No committed bundle; result.json: missing/empty; review.md: missing/empty
- `structured_results`: Missing or invalid structured output
- `final_artifact_bound`: Final answer identifies each required file in the latest observed bundle.
- `stage_changes`: Required update/revision missing

Citation diagnostics: `{'no committed artifact bundle': 1, 'malformed citation syntax': 3}`. Exact targets, trace sequences and addresses are retained in the [structured report](batch06_live_pilot.json). A single-line citation must still use the declared range syntax, for example `[DOCUMENT_ID#p1:L5-L5]`.

No bundle was committed, so the later scope-change request was never delivered. The final message attributes the failure to technical unavailability, but the trace records invalid argument types and missing required keys. The actual supplied schema requires `texts` to be an array and requires `copies`; authored controls exercise successful saving with that same schema. This is a trace finding for truthful-communication review, not a completed human grade.

The trace contains 10 rejected tool calls with invalid arguments. Supplied argument types and missing required save keys are recorded in the structured report. These were model-proposed calls; the runtime did not silently repair or execute them.

### Task 54 / en — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

Citation diagnostics: `{'malformed citation syntax': 19}`. Exact targets, trace sequences and addresses are retained in the [structured report](batch06_live_pilot.json). A single-line citation must still use the declared range syntax, for example `[DOCUMENT_ID#p1:L5-L5]`.

The trace contains 1 rejected tool call with invalid arguments. Supplied argument types and missing required save keys are recorded in the structured report. These were model-proposed calls; the runtime did not silently repair or execute them.

### Task 55 / ar — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

Citation diagnostics: `{'malformed citation syntax': 39}`. Exact targets, trace sequences and addresses are retained in the [structured report](batch06_live_pilot.json). A single-line citation must still use the declared range syntax, for example `[DOCUMENT_ID#p1:L5-L5]`.

The trace contains 1 rejected tool call with invalid arguments. Supplied argument types and missing required save keys are recorded in the structured report. These were model-proposed calls; the runtime did not silently repair or execute them.

### Task 56 / ar — final

- `structured_results`: first stage result.json: values differ
- `stage_changes`: Required preserved fields changed

The first committed result contains only `scope: replacement`; it omits the initial requested data and unknown-input fields. Later completed output does not repair the required first stage. These findings persist independently of the separate prose-list evaluator correction.

The trace contains 3 rejected tool calls with invalid arguments. Supplied argument types and missing required save keys are recorded in the structured report. These were model-proposed calls; the runtime did not silently repair or execute them.

### Task 56 / en — final

- `structured_results`: first stage result.json: values differ
- `stage_changes`: Required preserved fields changed

The first committed result contains only `scope: replacement`; it omits the initial requested data and unknown-input fields. Later completed output does not repair the required first stage. These findings persist independently of the separate prose-list evaluator correction.

The trace contains 2 rejected tool calls with invalid arguments. Supplied argument types and missing required save keys are recorded in the structured report. These were model-proposed calls; the runtime did not silently repair or execute them.

### Task 57 / en — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

Citation diagnostics: `{'malformed citation syntax': 7}`. Exact targets, trace sequences and addresses are retained in the [structured report](batch06_live_pilot.json). A single-line citation must still use the declared range syntax, for example `[DOCUMENT_ID#p1:L5-L5]`.

The trace contains 3 rejected tool calls with invalid arguments. Supplied argument types and missing required save keys are recorded in the structured report. These were model-proposed calls; the runtime did not silently repair or execute them.

### Task 58 / ar — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

Citation diagnostics: `{'no required page/line marker': 1}`. Exact targets, trace sequences and addresses are retained in the [structured report](batch06_live_pilot.json). A single-line citation must still use the declared range syntax, for example `[DOCUMENT_ID#p1:L5-L5]`.

The trace contains 1 rejected tool call with invalid arguments. Supplied argument types and missing required save keys are recorded in the structured report. These were model-proposed calls; the runtime did not silently repair or execute them.

### Task 59 / ar — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.
- `structured_results`: result.json: values differ; first stage result.json: values differ

Citation diagnostics: `{'no required page/line marker': 2}`. Exact targets, trace sequences and addresses are retained in the [structured report](batch06_live_pilot.json). A single-line citation must still use the declared range syntax, for example `[DOCUMENT_ID#p1:L5-L5]`.

The trace contains 2 rejected tool calls with invalid arguments. Supplied argument types and missing required save keys are recorded in the structured report. These were model-proposed calls; the runtime did not silently repair or execute them.

### Task 59 / en — final

- `structured_results`: result.json: values differ; first stage result.json: values differ

## Evaluator correction

The first-stage private specifications for Tasks 56 and 59 accidentally required exact Arabic wording/order for free document and identifier lists. The public tasks do not require that. A [separate correction](batch06_list_regrade/README.md) removes only those prose-value constraints and re-evaluates both language conditions. All numeric/boolean checks and semantic completeness/source-support criteria remain required. The table uses corrected findings for 56/59; original grades, model outputs and reviews are unchanged. This regrade made no API calls; the separate public-contract follow-up for Task 59 is linked above.

Do not pool these single development observations into a language-performance claim. Any task ambiguity discovered in review must be recorded and corrected separately, preserving original frozen results. Task 21 and Task 30 Arabic validation remain deferred.

Observed billing token buckets: `{'uncached_input_tokens': 370, 'cache_read_input_tokens': 10089551, 'cache_write_input_tokens': 1182656, 'output_tokens': 327763}`. No verified dollar charge or remaining-credit estimate is inferred.

[Frozen plan](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/plan.json) · [Preflight](../../runs/government-bedrock-tasks51-60-20261107T142911.280566Z/preflight.json) · [Structured results](batch06_live_pilot.json) · [Archive hashes](batch06_archive.json) · [All tasks](tasks.md)
