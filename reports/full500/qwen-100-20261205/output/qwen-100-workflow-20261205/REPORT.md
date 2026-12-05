# Fanar and Qwen on 100 matched Arabic cases

Each model ran once on each of the 100 agreed cases. There are 200 model trials and 100 underlying cases. The native benchmark graded both sets. The Fanar archive and all 100 matched case IDs were verified again before shutdown.

| Domain | Model | Cases | Confirmed pass | Await review | Failed | Unscored |
|---|---|---:|---:|---:|---:|---:|
| Education | Fanar | 29 | 0 | 8 | 16 | 5 |
| Education | Qwen | 29 | 0 | 12 | 0 | 17 |
| Healthcare | Fanar | 26 | 0 | 7 | 17 | 2 |
| Healthcare | Qwen | 26 | 0 | 18 | 4 | 4 |
| Government | Fanar | 29 | 0 | 0 | 24 | 5 |
| Government | Qwen | 29 | 0 | 4 | 4 | 21 |
| Commercial | Fanar | 6 | 0 | 1 | 5 | 0 |
| Commercial | Qwen | 6 | 0 | 5 | 0 | 1 |
| Islamic | Fanar | 10 | 0 | 2 | 8 | 0 |
| Islamic | Qwen | 10 | 0 | 6 | 4 | 0 |

| Measure | Fanar | Qwen |
|---|---:|---:|
| Confirmed passes | 0 | 0 |
| Pending human review | 18 | 45 |
| Graded failures | 70 | 12 |
| Unscored | 12 | 43 |
| Trials with a model reply | 100 | 100 |
| Simulator inference calls | 157 | 141 |
| Trial execution, minutes | 25.9 | 58.9 |
| Mean sampled GPU utilization, % | 42.8 | 40.5 |

Both models cleared automatic grading on 11 cases, only Qwen on 34, and only Fanar on 7. Outcomes that require human review remain pending.

Qwen used Qwen/Qwen3.8-27B at revision `37561816e66b5b9153b1b64c10968c18c1e6f4a0`, BF16, a 65,536-token context window, and the qwen3_coder tool parser. Its historical output cap was 8,192 tokens, versus 4,096 for Fanar. Both used the same task definitions, per-domain workflow guidance, user configuration, native tools and graders. Both requested temperature 0.001. Government used a scripted user and the other domains used the hosted conversational user.

Qwen took 64.3 minutes from model switch to the final receipt, including startup and live controls. Fanar took 37.4 minutes from cluster launch to its last receipt. AWS confirmed the eight-GPU Spot instance was terminated. Estimated compute from cluster launch through the shutdown request was USD 37.03 at USD 21.6511/hour. This excludes the earlier single-GPU rental, disk and simulator charges.

The Qwen timing audit attributed the unscored cases as follows — 25 public task deadline while awaiting controller, 18 provider request timeout. The [per-case timing audit](qwen-unscored.json) includes the final inference span and task budget.

The [Qwen case results](results.json), [Fanar report](../../../fanar-100-20261205/output/fanar-100-workflow-20261205/REPORT.md), [verified Fanar backup](../../../fanar-100-20261205/output/fanar-100-workflow-20261205/backup/verification.json), [matched manifest](condition.json), [Qwen GPU telemetry](utilization.csv) and [AWS release verification](release-verified.json) are available in this study. [Evidence download and verification instructions](../../README.md)

## Outcomes on the same case

Both models received an automatic grading decision on 53 of the 100 matched cases. A timeout leaves the case unscored. Human review is still required for any case that cleared the automatic checks.

| Fanar outcome | Qwen passed | Qwen awaiting review | Qwen failed | Qwen unscored |
|---|---:|---:|---:|---:|
| Passed | 0 | 0 | 0 | 0 |
| Awaiting review | 0 | 11 | 0 | 7 |
| Failed | 0 | 31 | 11 | 28 |
| Unscored | 0 | 3 | 1 | 8 |
