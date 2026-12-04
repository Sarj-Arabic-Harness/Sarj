# Fanar and Qwen results

Both models completed the same 250 Arabic case IDs. Each domain contributes 50. Checkpoint and model-request fingerprints were verified for all selected attempts.

| Model | Domain | Passed | Failed | Pending review | Unscored |
|---|---|---:|---:|---:|---:|
| fanar | Overall | 0 | 211 | 37 | 2 |
| fanar | commercial | 0 | 40 | 10 | 0 |
| fanar | education | 0 | 50 | 0 | 0 |
| fanar | government | 0 | 48 | 0 | 2 |
| fanar | healthcare | 0 | 33 | 17 | 0 |
| fanar | islamic | 0 | 40 | 10 | 0 |
| qwen | Overall | 0 | 101 | 139 | 10 |
| qwen | commercial | 0 | 17 | 32 | 1 |
| qwen | education | 0 | 20 | 30 | 0 |
| qwen | government | 0 | 38 | 3 | 9 |
| qwen | healthcare | 0 | 5 | 45 | 0 |
| qwen | islamic | 0 | 21 | 29 | 0 |

## What changed on matched cases

- fanar has 250 common trials with the previous 0.3.0 run. Cases executing at least one tool went from 2 to 237. Cases reaching a final response went from 3 to 173.
- qwen has 31 common trials with the previous 0.3.0 run. Cases executing at least one tool went from 13 to 31. Cases reaching a final response went from 0 to 4.

The Fanar comparison includes changes to its serving template, tool instructions and input format. The Qwen baseline covers only its checkpointed cases. Semantic reviews remain pending where indicated.

[Selected trials](outputs/selected-trials.csv) · [Counts](outputs/verified-summary.json) · [Matched comparison](outputs/paired-summary.json)
