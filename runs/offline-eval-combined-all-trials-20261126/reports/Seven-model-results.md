# Seven-model Sarj evaluation

Of 3,500 assigned trials, 3,478 were eligible, 1,330 passed every required check and completed normally, and 2,148 failed. The remaining 22 ended with infrastructure errors.

2,880 eligible trials included semantic criteria. Each semantic score identifies its source as GPT-5.4 mini or AI-assisted review. The remaining 598 were graded using deferred criteria. Original grades and judge records are kept with their provenance.

| Model | Strict task success | All required tool names called | All tool-and-value requirements matched | Recorded calls with valid arguments | Trials with zero recorded calls |
|---|---:|---:|---:|---:|---:|
| GPT-6.1 Sol | 433/500 (86.6%) | 477/500 (95.4%) | 324/325 (99.7%) | 2,700/2,708 (99.7%) | 0 |
| Qwen4 Max | 284/500 (56.8%) | 343/500 (68.6%) | 209/325 (64.3%) | 2,191/2,204 (99.4%) | 54 |
| Claude Sonnet 5.5 | 240/500 (48.0%) | 319/500 (63.8%) | 230/325 (70.8%) | 2,192/2,192 (100.0%) | 3 |
| Qwen3.8-27B | 220/494 (44.5%) | 275/494 (55.7%) | 123/319 (38.6%) | 1,873/1,879 (99.7%) | 34 |
| Jais-3-32B | 73/487 (15.0%) | 158/487 (32.4%) | 48/314 (15.3%) | 1,246/1,273 (97.9%) | 118 |
| Fanar-2-27B-Instruct | 74/499 (14.8%) | 202/499 (40.5%) | 72/324 (22.2%) | 1,758/1,838 (95.6%) | 122 |
| K2-Horizon-7B | 6/498 (1.2%) | 37/498 (7.4%) | 3/324 (0.9%) | 423/450 (94.0%) | 321 |
| All models | 1,330/3,478 (38.2%) | 1,811/3,478 (52.1%) | 1,009/2,256 (44.7%) | 12,383/12,544 (98.7%) | 652 |

## Reading the tool scores

The first two tool columns count trials. A trial passes the name check when its trace contains every supported operation required by its task. Where the rubric permits a choice, any permitted function can meet that requirement. A trial passes the value check when it contains a call matching the tool and the specified argument constraints for every group with a positive, value-bearing reference. A name-only requirement contributes to the name column. A missing required call is a miss. Extra calls do not automatically make a trial fail these two checks. Unspecified arguments and steps have no gold label in these columns.

Sarj stores function names and arguments as structured data. They can be matched directly. For example, when an education task requires a verification read, the returned artifact identifier tells us which object the later read should retrieve. Passing a different identifier of the same type can satisfy the function schema and still miss that reference.

BFCL compares parsed function names and permitted argument values in its single-turn AST evaluation. For multi-turn tasks it also checks state and required execution paths. The scores here use Sarj’s own task references and saved trajectories. [BFCL paper](https://proceedings.mlr.press/v267/patil25a.html) · [BFCL multi-turn evaluation](https://gorilla.cs.berkeley.edu/blogs/13_bfcl_v3_multi_turn.html)

In education and healthcare, the tool and argument values matched for 1,440/2,330 (61.8%) required operations with a complete argument reference. The corresponding rate for operations with partially specified arguments was 976/1,868 (52.2%). [Education and healthcare reference counts](tool-calling/core-reference/by-model.csv) · [Commercial and Islamic matching rules](tool-calling/gold-reference/method.md) · [Government workspace rules](tool-calling/government-reference/method.json) · [Government procedure rules](tool-calling/government-procedures-reference/summary.json)

| Domain | Eligible trials | With required-name references | With required-value references |
|---|---:|---:|---:|
| Commercial | 699 | 699 | 133 |
| Education | 700 | 700 | 700 |
| Government | 681 | 681 | 647 |
| Healthcare | 699 | 699 | 699 |
| Islamic | 699 | 699 | 77 |

The traces contain 12,544 recorded business-tool attempts. 161 had schema-invalid arguments. 1,300 returned an error and 11,244 returned normally. Error returns include budget refusals before the tool handler ran. The 652 trials with zero recorded calls contribute to trial-level metrics whenever their rubric requires an operation. Adapter rejections before a business-tool attempt are tracked separately. 178 records had empty event lists and a native counter confirming zero business-tool attempts. The local cohort has per-turn tool declarations. The second cohort uses the catalogue matched to the same benchmark task and checked against its execution revision.

[Per-model counts](tool-calling/by-model-combined.csv) · [Dispatch and terminal diagnostics](tool-calling/trace-diagnostics/by-model.csv) · [Task outcomes and common-task comparison](combined-strict/per-model.csv) · [Strict grading rules](combined-strict/README.md)

For comparisons on identical task sets, the per-model CSV files also give matched-set counts. Their shared-set columns use only tasks with coverage for all seven models on that metric.

## Human validation

The blinded sample contains 172 semantic judgments from 147 trials across the seven models. It includes original GPT-5.4 mini judgments and AI-assisted reviews. Two Arabic-speaking reviewers can score the packets independently. The analyst can then measure agreement and route disagreements for adjudication. Human agreement requires completed reviewer forms.

[Human validation status and sample design](semantic-human-validation/README.md)

Three additional evidence-fidelity ratings received conflicting scores in earlier reviews. They have separate blinded packets and contribute no weight to the validation sample. [Targeted review instructions](targeted-fidelity-validation/README.md)
