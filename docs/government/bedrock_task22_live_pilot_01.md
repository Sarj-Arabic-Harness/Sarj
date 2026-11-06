# Working Bedrock model and Task 22 integration pilot

**Claude Sonnet 4.6 works with the existing API key**, using inference profile
`us.anthropic.claude-sonnet-4-6` in `us-east-1`. This establishes provider access
and functioning tools, not that the task answers passed evaluation.

The user authorized checking alternatives after AWS rejected Sonnet 5.5 for the
account. Read-only discovery found the Sonnet 4.6 catalog entry and its US
inference profile. The first 64-output-token connection probe returned normally:
23 input tokens and 7 output tokens. Candidate testing stopped there; Sonnet 5
and Sonnet 4.5 were not invoked. [Discovery evidence](../../runs/government-bedrock-model-discovery-20261106T213503.842785Z/)
retains the selection plan, native request/response, results and hashes.

## Pilot design and outcomes

Task 22 uses real retained Kuwaiti residence-transfer documents, an unchanged
original PDF and a user update reversing the transfer direction after the first
saved bundle. These episodes used frozen source commit
`1cf042e02002ff7800d4c0db742a0246d50f70ba`: the same sources, runtime, task and
evaluation code for all attempts. Only tool documentation/error language differs
between AR and EN. The user request, shared instruction and answer language
remain Arabic.

Settings: Bedrock Converse, the exact US Sonnet 4.6 profile above, 180-second
request timeout, 16,384 output tokens per response, explicit 5-minute caching,
provider-default thinking, sequential runtime tools and zero automatic retries.
The task's existing step, tool, wall-clock and character limits were unchanged.
Initial order was AR then EN, without concurrency or randomization. One episode
per condition is a diagnostic pilot, not a statistically controlled comparison.

| Episode | API requests | Tool calls | Saved revisions | Outcome |
|---|---:|---:|---:|---|
| AR initial | 13 | 12 | 2 | Final answer; citation and structured-value checks flagged issues. |
| EN initial | 12 | 11 | 1 | AWS HTTP 503 `ServiceUnavailableException` interrupted the episode. |
| EN recovery | 2 | 1 | 0 | Agent protocol error: three tool requests in one response; none of those three executed. |

The initial EN run first corrected two tool-argument errors and saved revision 1.
AWS then rejected request 12 with a service-unavailable error. That is an
infrastructure interruption, not a semantic task failure.

After diagnosing the 503, a separate prospective plan allowed **one** fresh EN
recovery, selected only because of that infrastructure error. It used the same
model, settings and frozen inputs, with no retry of the Arabic answer. The
recovery's second response requested three `read_document` calls. The task's
single-call rule rejected the response as a whole; those reads did not execute.
The selected review set is AR initial and EN recovery regardless of grading
outcome. The interrupted EN episode remains visible. No further recovery was
attempted, and no result was selected for having a better score.

The runtime retained actual source reads, user follow-ups, tool failures, native
requests/responses and real saved files. Strict snapshot/artifact verification
passed for all three episodes. Every captured input matched its prospective
plan and remained unchanged during execution. Human review is still pending;
there is no completed pair of normal final answers or claimed semantic success.

## What the Arabic checks mean

The Arabic run saved two revisions and kept the original PDF bytes unchanged.
The citation diagnostic found:

- Both `readiness.md` revisions lacked citations matching the required bracketed
  format. Bare source addresses are not accepted by the stated citation contract.
- The final answer included one malformed single-line marker, using `L93` rather
  than the explicitly specified `L93-L93` range form.
- Recognized valid-format citations had no nonexistent or unobserved line ranges.
  This checks addresses and prior visibility, not whether each claim is supported.

There is also a **benchmark contract ambiguity**, not proof of a wrong transfer
direction: the private grader expects integer values `18` and `17`, but the public
request only specifies the `from_article` and `to_article` keys, without requiring
JSON integer types. The model returned `"18 – إقامة عمل أهلي"` and
`"17 – إقامة حكومية"`. Applicant fields remained the required null values.

Before prospective Task 22 evaluation, clarify the public type requirement or
adopt a separately reviewed normalization rule. Do not silently rewrite this
request, retroactively change these scores, or treat this exact-type failure by
itself as evidence of incorrect administrative reasoning. This pilot preserves
the original evaluation and records the issue separately.

[Mechanical Arabic diagnostic](../../runs/government-bedrock-task22-pair-20261106T213617.006043Z/ar/post_run_diagnostics.json)
is an automated post-run analysis, not a human review or replacement grade.

## Read the actual outputs

| Episode | Answer and actual files | Exact native API exchanges | Evaluation | Review template |
|---|---|---|---|---|
| AR initial | [Full answer and both revisions](../../runs/government-bedrock-task22-pair-20261106T213617.006043Z/ar/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-task22-pair-20261106T213617.006043Z/ar/api_walkthrough.md) | [Pending](../../runs/government-bedrock-task22-pair-20261106T213617.006043Z/ar/evaluation.pending.json) | [Unfilled](../../runs/government-bedrock-task22-pair-20261106T213617.006043Z/ar/review.template.json) |
| EN initial, interrupted | [Actual revision 1; no final](../../runs/government-bedrock-task22-pair-20261106T213617.006043Z/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-task22-pair-20261106T213617.006043Z/en/api_walkthrough.md) | [Infrastructure error](../../runs/government-bedrock-task22-pair-20261106T213617.006043Z/en/evaluation.pending.json) | [Unfilled](../../runs/government-bedrock-task22-pair-20261106T213617.006043Z/en/review.template.json) |
| EN recovery | [No accepted final or saved artifacts](../../runs/government-bedrock-task22-recovery-20261106T214440.600134Z/en/answer_and_artifacts.md) | [Walkthrough](../../runs/government-bedrock-task22-recovery-20261106T214440.600134Z/en/api_walkthrough.md) | [Pending](../../runs/government-bedrock-task22-recovery-20261106T214440.600134Z/en/evaluation.pending.json) | [Unfilled](../../runs/government-bedrock-task22-recovery-20261106T214440.600134Z/en/review.template.json) |

- [Initial prospective plan](../../runs/government-bedrock-task22-pair-20261106T213617.006043Z/plan.json)
- [Initial cohort report](../../runs/government-bedrock-task22-pair-20261106T213617.006043Z/report.json)
- [Recovery selection plan](../../runs/government-bedrock-task22-recovery-20261106T214440.600134Z/plan.json)
- [Recovery report](../../runs/government-bedrock-task22-recovery-20261106T214440.600134Z/report.json)
- [Combined machine-readable report](bedrock_task22_live_pilot_01.json)
- [Archive verification](bedrock_task22_archive.json)

## Usage and configuration

The benchmark episodes made **27 API requests** and received 26 responses. The
separate connection probe adds one request and one response. Observed benchmark
billing buckets were 34 ordinary input tokens, 174,357 cache-write input tokens,
760,624 cache-read input tokens and 39,254 output tokens. The probe adds 23 ordinary
input and 7 output tokens. Cache hits were measured, not assumed. The 503 request
has no returned usage, so the overall totals remain incomplete.

No dollar cost or credit deduction is claimed. The earlier screenshot's rates
were for Sonnet 5.5, not this Sonnet 4.6 profile. Account credit coverage and the
effective Sonnet 4.6 tariff have not been independently verified.

The pilot passed `--model us.anthropic.claude-sonnet-4-6` explicitly. The saved
`SARJ_BEDROCK_MODEL_ID` still names Sonnet 5.5: the configuration tool preserves
existing saved variable values. To change the future default, edit that variable
to the working profile in environment settings, save and publish. The existing
API key and region can be kept. See [the runner guide](bedrock_api.md) for commands.

Tasks 23–30 were not run through Bedrock in this integration check. Their earlier
OpenAI evidence remains separate and unchanged. The task-format ambiguity and
protocol result above should be understood before expanding evaluation.
