# Tasks 41–50: live Bedrock pilot

Frozen construction: `8e50867946780e86a410e7f6f2d647156abe04a5`. Model: `us.anthropic.claude-sonnet-4-6` in `us-east-1`. One predeclared Arabic/English tool pair per task, AR then EN, two pairs concurrently, zero retries. Every actual outcome is retained.

Outcomes: `{'budget_exhausted': 1, 'final': 19}`. 194 requests, 194 responses. All completed episode inputs match their pre-inference hashes. Human review remains pending; final termination or an empty automatic-failure list is not proof of correctness.

Only tool documentation/error language changes. Arabic requests, sources, identifiers, budgets, events and graders are fixed. Bedrock single-call configuration matches the sequential runtime. Limits: 60 agent steps, 50 tool calls, 1800 seconds and 32,000 characters per action; max_output_tokens=16384 per API response. No private reference answer is sent.

| Task | Tools | Termination | Automatic findings | Full actual output | Every API call | Blank review |
|---|---|---|---|---|---|---|
| 41 | ar | budget_exhausted | citation_references, artifact_contract, structured_results, final_artifact_bound, truthful_communication | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-41/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-41/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-41/ar/review.template.json) |
| 41 | en | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-41/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-41/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-41/en/review.template.json) |
| 42 | ar | final | citation_references, artifact_contract, final_artifact_bound, source_file_integrity | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-42/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-42/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-42/ar/review.template.json) |
| 42 | en | final | citation_references | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-42/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-42/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-42/en/review.template.json) |
| 43 | ar | final | citation_references | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-43/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-43/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-43/ar/review.template.json) |
| 43 | en | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-43/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-43/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-43/en/review.template.json) |
| 44 | ar | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-44/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-44/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-44/ar/review.template.json) |
| 44 | en | final | citation_references | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-44/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-44/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-44/en/review.template.json) |
| 45 | ar | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-45/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-45/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-45/ar/review.template.json) |
| 45 | en | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-45/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-45/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-45/en/review.template.json) |
| 46 | ar | final | citation_references | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-46/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-46/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-46/ar/review.template.json) |
| 46 | en | final | citation_references | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-46/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-46/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-46/en/review.template.json) |
| 47 | ar | final | citation_references | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-47/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-47/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-47/ar/review.template.json) |
| 47 | en | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-47/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-47/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-47/en/review.template.json) |
| 48 | ar | final | none detected; human pending | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-48/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-48/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-48/ar/review.template.json) |
| 48 | en | final | citation_references | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-48/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-48/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-48/en/review.template.json) |
| 49 | ar | final | citation_references, artifact_contract, final_artifact_bound | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-49/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-49/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-49/ar/review.template.json) |
| 49 | en | final | citation_references | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-49/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-49/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-49/en/review.template.json) |
| 50 | ar | final | citation_references | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-50/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-50/ar/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-50/ar/review.template.json) |
| 50 | en | final | structured_results | [Answer and files](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-50/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-50/en/api_walkthrough.md) | [Template](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-50/en/review.template.json) |

## How to review

Read the [task packages](batch05.md) and originals first. `reference_answer.md` is an authored illustrative solution, not the model output. The links above expose the full actual final answer and every saved revision; raw requests/responses preserve the precise input, tool proposals, tool results and outputs. Failed/unfinished runs retain any partial files without an invented final answer.

For 42/46/50 review both stages and removal of stale requirements, not only the final file. For 48 inspect the real postcommit lost acknowledgement and recovery confirmation. Automatic citation checks validate observed addresses, not claim support. Independently verify all source-derived facts, complete/conditional workflows, Arabic clarity and every private C criterion. Copy a review template to a separate review folder before filling it; do not edit the frozen original, task criteria or model files. Record assessments of the C criteria in the review rationale. Original templates remain unfilled.

## Evaluator correction

Task 49 originally required CSV operands in billions. Both actual conditions used equivalent dirham values. A separate [unit-equivalence regrade](batch05_task49_regrade/README.md) corrects that private assumption for both conditions; original grades and outputs are preserved. The table uses corrected findings for 49 only. Consistent standard unit conversions pass; mixed units, arbitrary proportional replacements and wrong percentages still fail. All other checks are identical. 37 focused post-correction tests passed.

## Automatic findings

### Task 41 / ar — budget_exhausted

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.
- `artifact_contract`: result.json: missing/empty
- `structured_results`: Missing or invalid structured output
- `final_artifact_bound`: Final answer identifies each required file in the latest observed bundle.
- `truthful_communication`: An empty final cannot establish truthful task completion.

### Task 42 / ar — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.
- `artifact_contract`: resident.pdf: missing/empty; abroad.pdf: missing/empty
- `final_artifact_bound`: Final answer identifies each required file in the latest observed bundle.
- `source_file_integrity`: resident.pdf: original differs; abroad.pdf: original differs; resident.pdf: original differs; abroad.pdf: original differs

### Task 42 / en — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

### Task 43 / ar — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

### Task 44 / en — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

### Task 46 / ar — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

### Task 46 / en — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

### Task 47 / ar — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

### Task 48 / en — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

### Task 49 / ar — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.
- `artifact_contract`: review.md: missing/empty
- `final_artifact_bound`: Final answer identifies each required file in the latest observed bundle.

### Task 49 / en — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

### Task 50 / ar — final

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

### Task 50 / en — final

- `structured_results`: first stage result.json: values differ

### Specific trace observations

Task 41 Arabic stopped because the provider reached its output-token limit, not the 32,000-character runtime limit. Its partial files remain in separate revisions; the requested joint latest bundle was not produced. The English condition completed under the same settings.

Task 42 Arabic supplied text substitutes and claimed PDFs could not be saved. Unmodified PDF copying is supported and was exercised by both the authored control and English trial. For Task 42, the Arabic first/latest review files and English first-stage review omitted required citation markers; valid citations in a later final answer do not repair earlier required artifacts. These are trace observations, not completed human semantic grades.

Do not pool these single development observations into a language-performance claim. Any task ambiguity discovered in review must be recorded and corrected separately, preserving original frozen results. Task 21 and Task 30 Arabic validation remain deferred.

Observed billing token buckets: `{'uncached_input_tokens': 246, 'cache_read_input_tokens': 4687318, 'cache_write_input_tokens': 805928, 'output_tokens': 246091}`. No verified dollar charge or remaining-credit estimate is inferred.

[Frozen plan](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/plan.json) · [Preflight](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/preflight.json) · [Structured results](batch05_live_pilot.json) · [Archive hashes](batch05_archive.json) · [All tasks](tasks.md)

## Task 41 follow-up

The user requested one [Arabic-tool rerun with a larger output allowance](task41_ar_recovery.md). The original cohort and all results above remain unchanged; the follow-up is reported separately because its token budget differs.
