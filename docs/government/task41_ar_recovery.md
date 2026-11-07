# Task 41: Arabic-tool follow-up

The user requested one rerun of the original Task 41 Arabic trial, which stopped at the provider output-token cap. This new attempt ended with `final`. Automatic findings: citation_references. Human review remains pending; no benchmark success or semantic approval is claimed.

Model: `us.anthropic.claude-sonnet-4-6` through Bedrock in `us-east-1`. Frozen commit: `a315786fe37921e537ffecbdeaf708d3b3c54f1d`. Exactly one new Arabic-tool attempt, zero automatic retries; the English condition was not rerun.

The provider output allowance increased from 16,384 to 32,768 tokens per response. The initial native API request differs only at `inferenceConfig.maxTokens`. Task prompt, Arabic tool definitions, complete official sources and task package are byte-identical to the original. Runtime limits remain 60 agent steps, 50 tool calls, 1,800 seconds and 32,000 characters per action; provider timeout remains 180 seconds and prompt cache 5 minutes. The task does not receive its private reference answer.

The new frozen code includes the already documented Task 49 CSV unit-equivalence correction and updated report links in the task registry. Those are the only changed input-snapshot files; the optional CSV correction does not apply to Task 41. Inputs were frozen before inference and verified unchanged afterward.

**This is a higher-budget follow-up.** Preserve the [original matched cohort](batch05_live_pilot.md) and its results; do not substitute this trial into that cohort or treat it as an Arabic–English performance comparison.

The largest response actually used 7,530 output tokens, below the original 16,384 cap. Therefore this new trajectory does not prove that raising the cap caused completion; it did not need the extra allowance. Both attempts remain available.

| Evidence | Link |
|---|---|
| Full actual answer and every saved artifact revision | [Answer and files](../../runs/government-bedrock-task41-ar-recovery-20261107T134457.259082Z/task-41/ar/answer_and_artifacts.md) |
| Actual final message | [Final answer](../../runs/government-bedrock-task41-ar-recovery-20261107T134457.259082Z/task-41/ar/final_answer.md) |
| Every API input, output and tool step | [Walkthrough](../../runs/government-bedrock-task41-ar-recovery-20261107T134457.259082Z/task-41/ar/api_walkthrough.md) |
| Automatic checks | [Evaluation](../../runs/government-bedrock-task41-ar-recovery-20261107T134457.259082Z/task-41/ar/evaluation.pending.json) |
| Blank, run-bound human review | [Review template](../../runs/government-bedrock-task41-ar-recovery-20261107T134457.259082Z/task-41/ar/review.template.json) |
| Prospective settings and input hashes | [Plan](../../runs/government-bedrock-task41-ar-recovery-20261107T134457.259082Z/plan.json) |
| Original stopped Arabic trial | [Original output](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-41/ar/answer_and_artifacts.md) |
| Original English trial, at 16,384 tokens | [English output](../../runs/government-bedrock-tasks41-50-20261107T110906.261717Z/task-41/en/answer_and_artifacts.md) |

Observed: 10 requests, 10 responses, 9 tool calls, 2 saved revisions. All episode inputs match the prospective hashes. Token buckets: `{'uncached_input_tokens': 12, 'cache_read_input_tokens': 228876, 'cache_write_input_tokens': 61778, 'output_tokens': 23880}`. Dollar cost is not estimated without verified pricing.

## Evaluation and review

- `citation_references`: Addresses must exist and have been observed before use. Entailment is separately reviewed.

The saved review contains unbracketed source addresses rather than required bracketed markers. Four final-answer citations use L11 or L35 without the required explicit line-range endpoint. This is a format finding, not an entailment judgment.

The model recovered from two rejected `save_bundle` calls whose `texts` argument was a string instead of an array. A small test save produced revision 1; a subsequent valid save produced both requested files in revision 2. Native errors and all revisions are retained.

Review source fidelity, bilingual-rule differences, completeness, appropriate uncertainty and Arabic clarity against the full retained documents. Copy the blank template to a separate review file before filling it; keep the frozen template and model files intact. Task 21 and Task 30 Arabic validation remain deferred.

[Structured report](task41_ar_recovery.json) · [Archive hashes](task41_ar_recovery_archive.json) · [All tasks](tasks.md)
