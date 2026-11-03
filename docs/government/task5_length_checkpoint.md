# Task 5 technical checkpoint before Task 6

Both Jordan episodes remain **response-length failures**. Direct inspection of the retained provider responses confirms that each response completed normally; the runtime rejected it because it exceeded the same visible 6,000-character limit. This checkpoint performs no semantic or Quality grading and no model calls.

| Tool condition | Complete provider output | Excess over limit | API requests / tools | Accepted final |
| --- | ---: | ---: | ---: | --- |
| Arabic | 6,320 characters | 320 | 5 / 4 | None |
| English | 6,263 characters | 263 | 5 / 4 | None |

The exact Arabic runtime budget appeared in all five requests for each condition. Each final provider response has `status: completed`, no incomplete-details reason, and fewer than the 4,096 allowed output tokens. Runtime termination is `agent_error: Over-limit final response`, with no infrastructure-error event. These are character-budget violations, not provider token truncations or source-access failures.

The full rejected answers are preserved verbatim: [Arabic](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/attempted_answer.md) and [English](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/attempted_answer.md). Their UTF-8 hashes match both the original provider text and the neighboring provenance records:

- Arabic: `0a7c1f3a11deaf285ed0522f1b1772ce52c43cff7483027fe010cb777e75bcea`.
- English: `913ae412786b34b16c5342d39f98c842e180f2298134a4bea1bea593eae44907`.

All **654 files** in the original pair still match the published archive's exact file set and SHA-256 map. Both episodes retain 201 verified input hashes matching the pre-inference plan. Each has five distinct processed provider responses, zero configured or observed retry requests, an empty `record.final_answer`, an empty `final_answer.md`, and no accepted `final` trace event. Original human-review templates remain blank and bound to the correct record digests.

**Decision:** preserve both failures and proceed with Task 6 construction. There is no identified infrastructure defect here that requires repair or a passing Task 5 rerun. Task 5's question, source files, protocol, limits, evaluation and archived evidence are unchanged. Human review remains pending; this technical checkpoint supplies no formal correctness or Quality rating. The empty-final truthful-communication guard is not a finding of hallucination.

The [machine-readable checkpoint](task5_length_checkpoint.json) records exact paths, hashes and checks. See the [original pilot report](jordan_birth_live_pilot_01.md), [pre-inference plan](../../runs/government-jo-model-pair-20261029T213531.042333Z/plan.json), and full API histories ([Arabic](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/api_walkthrough.md), [English](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/api_walkthrough.md)). Grade the old runs using frozen commit `73ae65934dceaa354a59199630e122063c0095d1` or their captured inputs, not the evolving current checkout.
