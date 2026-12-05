# Fanar on the 100 agreed Arabic cases

All 100 attachment cases produced a verified native trial receipt and a Fanar reply. 0 received a confirmed pass, 18 cleared automatic grading and await human review, 70 failed grading, and 12 were unscored.

| Domain | Cases | Confirmed pass | Await review | Failed | Unscored |
|---|---:|---:|---:|---:|---:|
| Education | 29 | 0 | 8 | 16 | 5 |
| Healthcare | 26 | 0 | 7 | 17 | 2 |
| Government | 29 | 0 | 0 | 24 | 5 |
| Commercial | 6 | 0 | 1 | 5 | 0 |
| Islamic | 10 | 0 | 2 | 8 | 0 |

## What changed

All eight replicas passed a live Arabic control requiring a native nested question, the external user’s denial, a correlated tool receipt, and a free-text reply. During the 100 model trials the harness recorded 0 native-call-as-text errors. The conversational user received 157 inference calls across 52 cases. Government used its scripted user. Fanar was the only evaluated model.

The same 70 case IDs appeared in the interrupted Fanar run. Automatic clearances (confirmed passes plus cases awaiting review) went from 4 to 11. Pre/post results combine the serving fix, public workflow instructions and concurrent scheduling. They cannot isolate the effect of an individual change.

The government traces contain 164 noncommitting save conflicts and 158 consecutive identical retries, compared with 184 and 178 respectively on the same 29 earlier cases. Fanar satisfied the guide check in 2 of six commercial cases and 2 of ten Islamic services cases. A blood-pressure write was committed in 0 of 13 applicable trials. The clinical grader also checks consent, patient identity and measurement details.

## Execution

Eight A100 80 GB GPUs served eight independent BF16 replicas of QCRI/Fanar-2-27B-Instruct at revision `074005040e9c3511b1c43b4298bef09908285534`. vLLM 0.30.0 used the Hermes parser, the pinned Arabic chat template and the xgrammar tool envelope. The job requested temperature 0.001. The server reported an effective lower bound of 0.01. Output allowance was 4,096 tokens and context length was 65,536 tokens. The conversational user was `gpt-5.4-mini-2026-03-17`.

The 100 model trials took 25.9 minutes. From the eight-GPU EC2 launch to the last receipt took 37.4 minutes. Average sampled GPU utilization across scored execution was 42.8%. The highest one-minute average across all eight GPUs was 62.6%. The first ten completed in 68.4 s with 48.8% utilization. Worker concurrency increased from two to three isolated trials per GPU to absorb simulator and tool waits. The run used each original task once, with its original permissions, budgets and grading.

The preceding single-GPU rental was terminated. The eight-GPU cluster was retained for the subsequent Qwen run, after the Fanar archive was verified. Estimated eight-GPU compute for the Fanar phase, from launch to archive verification, was USD 13.68 at the observed Spot rate of USD 21.6511/hour. This excludes the short single-GPU rental, storage and simulator charges.

## Remaining grading limits

Of the unscored trials, 5 stopped at a provider HTTP error and 7 timed out while waiting for the controller. Rejected HTTP 400 payloads were tested separately against the same server. The saved provider diagnostics give the exact context-limit messages. Native task wall-budget stops and provider failures retain their recorded status. Semantic reviews are pending.

The installed harness passed 81 tests and 12 additional native engineering controls passed. The [study manifest](condition.json), [eight live probes](live-protocol.json), [10-trial checkpoint](first-10.json), [case results and receipt paths](results.json), [comparison](analysis.json), [HTTP diagnostics](http-checks), [sampled utilization](utilization.csv) and [Fanar archive verification](backup/verification.json) are available locally.
