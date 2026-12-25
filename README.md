<p align="center">
  <img src="https://avatars.githubusercontent.com/u/339485135?s=200&amp;v=4" width="100" height="100" alt="Sarj horse logo">
</p>

# Sarj | Arabic agent benchmark

Sarj evaluates whether an AI agent can complete a service request in Arabic when the user corrects a detail, withdraws permission, or asks to approve a change. Its 500 scenarios span education, healthcare, Islamic services, commercial support, and government services, with 100 tasks per domain.

[Dataset on Hugging Face](https://huggingface.co/datasets/Sarj-Arabic-Harness/Sarj) · [Arabic-Harness repository](https://github.com/Sarj-Arabic-Harness/Sarj-Harness) · [Run the benchmark](#run-and-reproduce) · [Research rubric evidence](#research-rubric-evidence)

## Research question

**How reliably can Arabic AI agents handle a service request end to end when the user's instructions change?** For teams choosing an agent or runner, Sarj distinguishes a correctly formatted tool call from a completed, authorized outcome.

In the shirt-order example, a customer corrects their choice to blue, size L, and asks to see the revised quote before approving it. The agent gets the right quote and updates the right item, but acts before the customer approves. The saved conversation, tool calls, and order history let a reviewer locate the missed approval. [Inspect the example trial](results-viewer/data/tasks/commercial-099.json)

## How scoring works

One trial is one model attempting one task. Strict success requires a final answer and a pass on every required check. The grader checks the recorded actions and resulting state. For requirements involving meaning, the judge cites evidence from the trial. Four domains also score Arabic communication on accuracy against evidence, essential information, and clarity, each from 0 to 2. Healthcare uses a separate rubric for structured answers. Flagged judgments received AI-assisted review. Independent human validation was pending at presentation time. [Arabic communication rubric](evaluation/quality_rubric.json) · [Task-specific grading example](integrations/native_engine/source/curation/batch_20/commercial/eg_corrected_variant_atomic_stock/checks.py)

## Results

**For the professor.** Open the [Sarj Trial Explorer](https://sarj-trial-explorer.mohamad-karnib22.chatgpt.site) to compare the seven models on individual tasks and inspect their conversations, tool calls, and grading evidence.

### Sarj basic runner · 500 tasks

Each cell shows strict passes / eligible trials. Seven models attempted 3,500 trials. The study excluded 22 trials after infrastructure interruptions.

| Model | Education | Healthcare | Islamic services | Commercial support | Government services | Overall |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GPT-6.1 Sol | 98/100 | 100/100 | 75/100 | 78/100 | 82/100 | **433/500 (86.6%)** |
| Qwen4 Max | 40/100 | 82/100 | 65/100 | 63/100 | 34/100 | **284/500 (56.8%)** |
| Claude Sonnet 5.5 | 79/100 | 45/100 | 36/100 | 34/100 | 46/100 | **240/500 (48.0%)** |
| Qwen3.8-27B | 16/100 | 63/100 | 67/100 | 72/100 | 2/94 | **220/494 (44.5%)** |
| Jais-3-32B | 5/100 | 25/100 | 20/99 | 23/99 | 0/89 | **73/487 (15.0%)** |
| Fanar-2-27B-Instruct | 4/100 | 12/99 | 29/100 | 29/100 | 0/100 | **74/499 (14.8%)** |
| K2-Horizon-7B | 0/100 | 0/100 | 3/100 | 3/100 | 0/98 | **6/498 (1.2%)** |
| **All models** | **242/700** | **327/699** | **295/699** | **302/699** | **164/681** | **1,330/3,478 (38.2%)** |

- **User instructions.** Agents met every applicable approval or authorization requirement in 821/1,631 trials (50.3%), and every applicable correction or recovery requirement in 794/1,349 (58.9%).
- **Failures.** Of 2,148 failed trials, 1,463 (68.1%) ended before a final answer. In the other 685 (31.9%), the agent delivered a final answer but missed a requirement.
- **Arabic responses.** Communication averaged 3.36/6 across 2,779 scored trials and 5.59/6 across the 1,621 that delivered a final answer.

#### Tool calling and task completion

Argument validity is measured per recorded call. The final column counts trials that completed the full task after calling every required tool.

| Model | Recorded calls with valid argument format | Trials calling every required tool | Full task passes among trials calling every required tool |
| --- | ---: | ---: | ---: |
| GPT-6.1 Sol | 99.7% | 477/500 (95.4%) | 433/477 (90.8%) |
| Qwen4 Max | 99.4% | 343/500 (68.6%) | 284/343 (82.8%) |
| Claude Sonnet 5.5 | 100.0% | 319/500 (63.8%) | 240/319 (75.2%) |
| Qwen3.8-27B | 99.7% | 275/494 (55.7%) | 220/275 (80.0%) |
| Jais-3-32B | 97.9% | 158/487 (32.4%) | 73/158 (46.2%) |
| Fanar-2-27B-Instruct | 95.6% | 202/499 (40.5%) | 74/202 (36.6%) |
| K2-Horizon-7B | 94.0% | 37/498 (7.4%) | 6/37 (16.2%) |
| **All models** | **98.7%** | **1,811/3,478 (52.1%)** | **1,330/1,811 (73.4%)** |

### Arabic-Harness · 500 tasks

On the same 500 tasks per model, the assisted Arabic harness passed **202 more trials** than the Sarj basic runner across three models. Qwen4-Max gained 118 passes and Sonnet gained 87. Sol passed three fewer tasks.

| Model | Arabic-Harness | Sarj basic runner | Difference |
| --- | ---: | ---: | ---: |
| GPT-6.1 Sol | **430/500 (86.0%)** | 433/500 (86.6%) | −0.6 pp |
| Claude Sonnet 5.5 | **327/500 (65.4%)** | 240/500 (48.0%) | +17.4 pp |
| Qwen4-Max | **402/500 (80.4%)** | 284/500 (56.8%) | +23.6 pp |
| **Overall** | **1,159/1,500 (77.3%)** | **957/1,500 (63.8%)** | **+13.5 pp** |

Sol initially passed 427/500 (85.4%). GPT-5.4 mini rejudged six of the 15 tasks that Sol failed with Arabic-Harness and passed with the basic runner. Three became passes for Arabic-Harness. The basic runner scores are unchanged. Sol and Sonnet used different providers across runs, so the comparison cannot isolate the effect of the harness.

[Study details and all six decisions](reports/full500/2026-12-25-arabic-harness/README.md) · [Paired trial outcomes](reports/full500/2026-12-25-arabic-harness/paired-trials.csv)

### Arabic-Harness · 100 previously failed tasks

Fanar and Qwen each retried the same 100 tasks that both had failed on the Sarj basic runner. Arabic-Harness recovered **13 tasks for Fanar** and **43 for Qwen**. Infrastructure interruptions left 12 Fanar and 43 Qwen trials unscored, so each rate below shows its own denominator. This comparison measures recovery on the selected tasks.

| Metric | Fanar · Sarj basic runner | Fanar · Arabic-Harness | Qwen · Sarj basic runner | Qwen · Arabic-Harness |
| --- | ---: | ---: | ---: | ---: |
| Strict task success | 0/100 | **13/88** | 0/100 | **43/57** |
| Recorded calls with valid argument format | 391/395 (99.0%) | 668/682 (97.9%) | 367/369 (99.5%) | 237/238 (99.6%) |
| Trials calling every required tool | 27/100 (27.0%) | 41/88 (46.6%) | 22/100 (22.0%) | 54/57 (94.7%) |
| Full passes among trials calling every required tool | 0/27 (0.0%) | 13/41 (31.7%) | 0/22 (0.0%) | 43/54 (79.6%) |
| All approval and authorization checks passed | 15/53 | 23/47 | 10/53 | 29/33 |
| All correction, event or retry checks passed | 21/52 | 26/44 | 26/52 | 26/30 |

## Run and reproduce

To run new trials, follow the [500-task setup guide](configs/benchmark/full500/README.md). It covers the authorized data bundle, model endpoints, browser setup, and a five-domain smoke test. To check the published comparisons offline, run these commands from the repository root with Python 3.11 or later.

```sh
python3 -B scripts/verify_seven_model_release.py
python3 -B reports/full500/2026-12-05-matched-100/verify.py
python3 -B reports/full500/2026-12-25-arabic-harness/verify.py
```

## Research rubric evidence

The EECE 503P/798S research rubric assesses the project. The task graders above assess individual agent trials.

| # | Course criterion | Where to inspect the evidence |
| ---: | --- | --- |
| 1 | Question and audience | The [research question](#research-question) identifies the service decision under study. The [commercial task policy](integrations/native_engine/source/curation/batch_20/commercial/eg_corrected_variant_atomic_stock/policy.md) shows why the user's latest instruction matters. |
| 2 | Outcome and measurement | The [scoring protocol](docs/SEVEN_MODEL_EVALUATION.md) defines the trial, success gate, and review procedure. The [Arabic rubric](evaluation/quality_rubric.json) gives the anchors for each communication score. |
| 3 | Agentic mechanism | The [trial lifecycle](runtime/lifecycle.py) shows where the agent chooses an action, the simulator supplies a reply, and the runtime executes a tool. |
| 4 | Baselines and controls | The [basic-runner configuration](configs/benchmark/full500/ar.json) defines the five-domain study. The [matched-task selection](reports/full500/2026-12-05-matched-100/selection.csv) records which tasks both runners attempted. |
| 5 | Empirical result | The [results tables](#results) compare the runners on all 500 tasks for three models and on 100 previously failed tasks for two other models. |
| 6 | Data and experimental state | An [example scenario package](integrations/native_engine/source/curation/batch_20/commercial/eg_corrected_variant_atomic_stock/README.md) identifies its source notes, initial database, user events, and checks on the resulting order. |
| 7 | Trajectory evidence | The [shirt-order traces](results-viewer/data/tasks/commercial-099.json) align each model's messages, tool calls, and verdict for the same request. |
| 8 | Operating constraint and cost | The [run conditions](configs/benchmark/full500/README.md#run-conditions-and-results) specify execution limits. The [hosted budget guard](runtime/hosted_budget.py) reserves a spending allowance before dispatch. |
| 9 | Robustness of the finding | The [500-task verifier](reports/full500/2026-12-25-arabic-harness/verify.py) checks every pair against the published basic runner outcomes. The [100-task verifier](reports/full500/2026-12-05-matched-100/verify.py) checks task identities and exclusions in the recovery study. |
| 10 | Failure and threat analysis | The [correction and recovery tests](tests/test_capability_workflows.py) check that a corrected value needs consent and that a simulated tool failure leaves the recorded state unchanged. |
| 11 | Rival explanations | The [tool-call analysis](scripts/report_tool_calling_study.py) distinguishes calling every required tool from completing the task. The two-runner comparison changes several conditions together, so it cannot isolate one harness component. |
| 12 | Research engineering | The [scoring tests](tests/test_offline_reporting.py) and [release-integrity tests](tests/test_seven_model_release.py) check the grading logic, evidence coverage, and handling of missing or altered inputs. |
| 13 | Reproducibility and paper | The [reproduction guide](docs/SEVEN_MODEL_EVALUATION.md) maps the study inputs, judge decisions, review steps, and verification commands to the reported comparison. |
