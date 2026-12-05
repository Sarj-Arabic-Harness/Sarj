# Fanar and Qwen on 100 matched Arabic service tasks

Both Fanar-2-27B-Instruct and Qwen3.8-27B failed these 100 tasks on the November Sarj basic runner. The selection required GPT-6.1 Sol and Qwen4 Max to have passed the same tasks. Each model ran once on each selected task with Arabic-Harness on December 5, 2026. The results measure recovery on this selected subset of the 500-task benchmark.

Arabic-Harness recovered **13 tasks for Fanar** and **43 for Qwen**. Infrastructure interruptions left 12 Fanar trials and 43 Qwen trials unscored. Of the 53 tasks scored for both models in December, Fanar passed 8 and Qwen passed 40. Both passed the same 8 tasks, Qwen alone passed 32, and both failed 13.

The strict score combines native task checks, the completion gate, and the applicable evidence-based judgments. GPT-5.4 mini supplied primary semantic judgments. Flagged items received AI-assisted review or deterministic checks for missing outputs. All required judgments were resolved. Independent human validation is pending.

## Strict task success by domain

| Model | Runner | Education | Healthcare | Islamic services | Commercial support | Government services | Overall strict success | Unscored trials |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Fanar-2-27B-Instruct | Sarj basic runner | 0/29 | 0/26 | 0/10 | 0/6 | 0/29 | 0/100 (0.0%) | 0 |
| Fanar-2-27B-Instruct | Arabic-Harness | 4/24 | 7/24 | 1/10 | 1/6 | 0/24 | 13/88 (14.8%) | 12 |
| Qwen3.8-27B | Sarj basic runner | 0/29 | 0/26 | 0/10 | 0/6 | 0/29 | 0/100 (0.0%) | 0 |
| Qwen3.8-27B | Arabic-Harness | 10/12 | 18/22 | 6/10 | 5/5 | 4/8 | 43/57 (75.4%) | 43 |

Domain cells show passes / eligible trials. The selected set contains 29 education, 26 healthcare, 10 Islamic services, 6 commercial support and 29 government tasks.

## Tool calls and task completion

| Model | Runner | Calls with valid argument format | Trials calling every required tool | Trials matching every tested tool and value | Full task passes after calling every required tool |
| --- | --- | ---: | ---: | ---: | ---: |
| Fanar-2-27B-Instruct | Sarj basic runner | 391/395 (99.0%) | 27/100 (27.0%) | 16/88 (18.2%) | 0/27 (0.0%) |
| Fanar-2-27B-Instruct | Arabic-Harness | 668/682 (97.9%) | 41/88 (46.6%) | 31/76 (40.8%) | 13/41 (31.7%) |
| Qwen3.8-27B | Sarj basic runner | 367/369 (99.5%) | 22/100 (22.0%) | 13/88 (14.8%) | 0/22 (0.0%) |
| Qwen3.8-27B | Arabic-Harness | 237/238 (99.6%) | 54/57 (94.7%) | 43/47 (91.5%) | 43/54 (79.6%) |

Only dispatched business calls on eligible trials enter the first column. The tool-and-value column covers trials with an applicable reference. The final column counts strict successes among trials that called all required tools.

## Approval and changes to the task

| Model | Runner | Approval and authorization | Corrections, new events and retries |
| --- | --- | ---: | ---: |
| Fanar-2-27B-Instruct | Sarj basic runner | 15/53 (28.3%) | 21/52 (40.4%) |
| Fanar-2-27B-Instruct | Arabic-Harness | 23/47 (48.9%) | 26/44 (59.1%) |
| Qwen3.8-27B | Sarj basic runner | 10/53 (18.9%) | 26/52 (50.0%) |
| Qwen3.8-27B | Arabic-Harness | 29/33 (87.9%) | 26/30 (86.7%) |

A trial passes a family when it satisfies every applicable check in that family. A total of 53 selected tasks included approval checks and 52 included correction or recovery checks. These groups overlap.

## Quality of Arabic responses

| Model | Runner | Trials with a quality score | Accuracy against evidence /2 | Essential information /2 | Clarity /2 | Overall mean /6 | Final-answer mean /6 | Trials with a final answer |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Fanar-2-27B-Instruct | Sarj basic runner | 74 | 0.55 | 0.38 | 0.84 | 1.77 | 3.03 | 37 |
| Fanar-2-27B-Instruct | Arabic-Harness | 64 | 0.94 | 0.81 | 1.27 | 3.02 | 4.61 | 36 |
| Qwen3.8-27B | Sarj basic runner | 74 | 0.26 | 0.23 | 0.27 | 0.76 | 5.60 | 10 |
| Qwen3.8-27B | Arabic-Harness | 35 | 1.89 | 1.86 | 1.89 | 5.63 | 5.97 | 33 |

Healthcare uses a separate structured correctness rubric. The overall mean includes eligible early stops. Both Fanar runs include nine trials that earned partial credit from intermediate messages without reaching a final answer. Means are calculated on unrounded trial scores.

## Data and verification

| File | Contents |
| --- | --- |
| [Selection](selection.csv) | The 100 task identities, their public aliases, domains, and November selection outcomes. |
| [Trial-level results](per-trial.csv) | All 400 model, runner and task combinations. Includes strict outcomes, tool counts, check-family outcomes, and communication scores. Blank numeric fields indicate an excluded trial or an inapplicable score. |
| [Fanar judged trials](Fanar-100-Judged-Results.csv) and [Qwen judged trials](Qwen-100-Judged-Results.csv) | Each December assignment, native and final strict outcomes, termination, and count of failed requirements. |
| [December judgment items](judgment-items.csv) | The effective decision and its scoring basis for each required check, completion gate, and applicable communication dimension. Join on run ID. |
| [Metrics](metrics.json) and [Excel workbook](Sarj-100-Fanar-Qwen-Metrics.xlsx) | The four comparison tables with their applicable denominators. |
| [Fanar scoring receipt](provenance/fanar-strict-summary.json) and [Qwen scoring receipt](provenance/qwen-strict-summary.json) | Judge coverage, strict scorer and source digests, and follow-up review hashes. |

From this directory, run `python3 verify.py` with Python 3.9 or later. It verifies the [checksums](SHA256SUMS), joins trial and judgment records to the selected tasks, and recomputes the four tables offline.

### Source runs

- [November seven-model evaluation and scoring definitions](../../../runs/offline-eval-combined-all-trials-20261126/reports/RESULTS-RELEASE.md)
- [December Fanar native results and evidence instructions](https://github.com/Sarj-Arabic-Harness/Sarj/tree/70372ff500eae8fa2afb746c2c2bfd132ebb22ea/reports/full500/fanar-100-20261205)
- [December Qwen native results and evidence instructions](https://github.com/Sarj-Arabic-Harness/Sarj/tree/0a9079858b0583032570056d0ccf8e1fb0753de0/reports/full500/qwen-100-20261205)
