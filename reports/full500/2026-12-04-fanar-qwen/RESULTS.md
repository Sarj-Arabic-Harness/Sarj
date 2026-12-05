# December 4 results on 250 matched Arabic tasks

Each model has one selected first attempt per task. All four models have identical task coverage. The counts below use the grades saved at execution time. A final response records normal termination and can occur in a failed or pending trial.

| Model | Trials | Final response | Passed | Failed | Pending review | Unscored |
|---|---:|---:|---:|---:|---:|---:|
| GPT-6.1 Sol | 250 | 250 | 0 | 34 | 216 | 0 |
| Claude Sonnet 5.5 | 250 | 218 | 0 | 99 | 145 | 6 |
| Qwen3.8-27B | 250 | 179 | 0 | 101 | 139 | 10 |
| Fanar-2-27B-Instruct | 250 | 173 | 0 | 211 | 37 | 2 |
| **Total** | **1,000** | **820** | **0** | **445** | **537** | **18** |

## Grades by domain

Each cell gives **failed / pending review / unscored** out of 50 trials. No trial has a confirmed passing grade in these records.

| Domain | Sol | Sonnet | Qwen | Fanar |
|---|---:|---:|---:|---:|
| Commercial support | 9 / 41 / 0 | 22 / 28 / 0 | 17 / 32 / 1 | 40 / 10 / 0 |
| Education | 0 / 50 / 0 | 3 / 42 / 5 | 20 / 30 / 0 | 50 / 0 / 0 |
| Government | 11 / 39 / 0 | 24 / 25 / 1 | 38 / 3 / 9 | 48 / 0 / 2 |
| Healthcare | 0 / 50 / 0 | 22 / 28 / 0 | 5 / 45 / 0 | 33 / 17 / 0 |
| Islamic services | 14 / 36 / 0 | 28 / 22 / 0 | 21 / 29 / 0 | 40 / 10 / 0 |

Sol and Sonnet used the structured harness on Bedrock. Qwen and Fanar used the native tool schemas on the study GPU. The task IDs are matched, but the execution conditions differ. [Run conditions and evidence](README.md)

## Fanar and Qwen compared with their earlier GPU runs

- fanar has 250 common trials with the previous 0.3.0 run. Cases executing at least one tool went from 2 to 237. Cases reaching a final response went from 3 to 173.
- qwen has 31 common trials with the previous 0.3.0 run. Cases executing at least one tool went from 13 to 31. Cases reaching a final response went from 0 to 4.

The Fanar comparison includes changes to its serving template, tool instructions and input format. The Qwen baseline covers only its checkpointed cases. Semantic reviews remain pending where indicated.

[All four models’ selected trials](outputs/four-model-trials.csv) · [Four-model counts](outputs/four-model-summary.json) · [Original GPU comparison](outputs/paired-summary.json)
