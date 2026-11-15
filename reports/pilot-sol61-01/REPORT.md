# Sarj: Sol and Luna on 100 tasks each

**Updated 15 November 2026.** The current comparison uses the same 100 task IDs for both models, with 20 tasks in each of five domains. All tasks count in the score denominator. Sol achieves **83% strict / 89% adjusted functional success**; Luna achieves **70% / 76%**.

The [offline explorer](README.md) replaces the old single-model pilot view with both models, their current reviews, and the original execution evidence. [Compact machine-readable results](results.json) contain the 200 selected task summaries and scoring policy without raw receipts or clinical state. This report summarizes retained runs; publishing it makes no model requests.

## Scores and reporting policy

| Model | Tasks counted | Strict passes | Strict failures | Adjusted passes | Adjusted failures |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sol (`openai/gpt-6.1-sol`) | 100 | 83 | 17 | 89 | 11 |
| Luna (`openai/gpt-6-luna`) | 100 | 70 | 30 | 76 | 24 |

Strict success requires all required checks under the recorded trial's harness. Adjusted functional success follows the existing documented review decisions accepting equivalent evidence in specific cases; it does not erase strict protocol failures.

Under the requested policy, **six unresolved Luna cases count as model errors for scoring**. Sol's eight originally invalid or unresolved cases also count as failures, so both models use an all-100 denominator with no exclusions. The original cause, validity judgment, evaluator output, missing responses, and transport errors remain intact. A policy-counted failure is not new evidence that the model caused an API or simulator failure.

The current denominator differs from the earlier valid-trial-only reports: Sol was 83/92 strict and 89/92 adjusted; Luna after targeted repairs was 70/94 and 76/94. The numerators are unchanged. The current displayed scores are 83/100 and 89/100 for Sol, and 70/100 and 76/100 for Luna.

Reviews are AI adjudications. Independent human validation remains pending, and an uncertain check is not promoted to a pass.

## Results by domain

Each cell counts successes out of all 20 tasks in that domain, including policy-counted failures.

| Domain | Sol strict | Sol adjusted | Luna strict | Luna adjusted |
| --- | ---: | ---: | ---: | ---: |
| Education | 19/20 (95%) | 19/20 (95%) | 13/20 (65%) | 13/20 (65%) |
| Healthcare | 15/20 (75%) | 15/20 (75%) | 16/20 (80%) | 16/20 (80%) |
| Islamic | 17/20 (85%) | 18/20 (90%) | 18/20 (90%) | 19/20 (95%) |
| Commercial | 16/20 (80%) | 19/20 (95%) | 15/20 (75%) | 19/20 (95%) |
| Government | 16/20 (80%) | 18/20 (90%) | 8/20 (40%) | 9/20 (45%) |
| **All domains** | **83/100** | **89/100** | **70/100** | **76/100** |

Sol leads by 13 percentage points on both overall measures. The largest strict domain gap is government: 16 versus eight successes. These are descriptive differences in the selected saved trials, not estimates from a controlled uniform-harness repeated-run experiment.

## Selected evidence and comparability

| Model | Selected evidence | Originally invalid/unresolved cases now counted as failures |
| --- | --- | ---: |
| Sol | Completed first 52 trials plus the remaining 48 trials | 8: five runner-invalid and three task-invalid |
| Luna | 92 retained original trials plus eight targeted repaired reruns | 6: three prior mixed-cause runner-invalid cases and three interrupted reruns |

The two model views contain exactly the same 100 task IDs. Original source records, evaluations, artifacts, and completion hashes remain unchanged. The viewer's score overlay and AI review are stored separately from the automatic evaluator output.

Sol's first-52 and remaining-48 cohorts use different conversational runner versions. Luna's selected reruns use the repaired simulator and three additional ID-discovery tool contracts. The comparison therefore mixes recorded execution conditions. It must not be described as a fresh 100-task execution of both models under one identical runner version.

## Luna's eight targeted reruns

| Task | Reviewed result under the current all-100 policy | Evidence |
| --- | --- | --- |
| `ISL-TA-017-ar` | Strict and adjusted pass | Discovered the owned calendar, obtained scoped approval, and created the correct local reminder. |
| `ISL-TA-027-ar` | Strict and adjusted pass | Discovered the learner, obtained approval, and completed the requested atomic transfer. |
| `COM-TA-026-ar` | Strict failure; adjusted functional pass | Correct approved preference update, but omitted the required post-update read-back. The write response supplies equivalent outcome evidence only for the adjusted judgment. |
| `GOV-TA-AE-014-ar` | Strict and adjusted pass | Saved outputs reconcile the expense categories and nine addbacks while preserving the malformed salary token and conditional interpretation. |
| `SARJ-HC3-MAB-ADAPT-S2402518-586890-ar` | Strict and adjusted pass | Actual fact-sharing and approval receipts preceded one correct BP insertion. |
| `GOV-TA-EG-009-ar` | Counted failure | Agent call five timed out at the configured 180 seconds; no final answer or saved workbook. |
| `SARJ-HC3-MAB-ADAPT-S6426560-569211-ar` | Counted failure | Both simulator API attempts failed with proxy transport errors before a user reply or fact-sharing action returned. |
| `SARJ-HC3-MAB-ADAPT-S6330912-535144-ar` | Counted failure | The first agent request failed with a proxy error before any model response. |

The last three rows are infrastructure interruptions in the retained evidence. Their scoring treatment does not manufacture a model response or establish a model-caused error. Optional-`mmHg` equivalence passed offline regression tests; the completed live HC3 rerun used the exact unitless source value, so it did not exercise that equivalence branch.

Three earlier mixed-cause Luna cases were not rerun and now count as failures too:

- `SARJ-ET6-TA-EI-DIF-01-ar`: Luna put a proposal in question text instead of the structured proposal field; subsequent simulator decision validation exhausted its retries.
- `SARJ-HC1-MAB-ADAPT-S1754095-305963-ar`: the simulator withheld the patient ID; Luna subsequently returned a schema-invalid prose response.
- `SARJ-HC2-MAB-task6_4-ar`: the simulator withheld the patient ID and measurement window; Luna subsequently returned an unsupported `[-1]` result.

These six cases can be isolated through the viewer's policy-failure filter. Their original causes and partial traces remain available.

## Recorded resources and telemetry

These totals describe the selected 100 attempts in each model view. They include reported values from failed attempts where available, and exclude superseded attempts from the displayed comparison.

| Measurement | Sol | Luna |
| --- | ---: | ---: |
| Evaluated-agent calls | 727 | 752 |
| Reported evaluated-agent tokens | 7,016,745 | 8,354,552 |
| Simulator calls | 156 | 162 |
| Reported simulator tokens | 233,637 | 249,696 |
| Combined reported tokens | 7,250,382 | 8,604,248 |
| Business-tool calls | 521 | 547 |
| Reported user turns | 122 | 122 |
| Selected task traces | 100 | 100 |
| Selected spans | 2,381 | 2,454 |
| Sum of displayed task-span durations | 65.63 min | 84.46 min |
| Recorded dollar cost | Unavailable | Unavailable |

Unreported token usage is unknown, not zero. The selected-100 totals are not the total expenditure of every earlier or superseded run. Requested generation settings and actual provider receipts remain available in each model-call detail.

The overview arranges selected task durations end-to-end. It does not represent one continuous recorded session. Individual task spans retain their original timestamps, IDs, parent relationships, and durations. Direct duration subtracts overlapping child intervals; nested spans must not be summed as elapsed time. Root colors reflect the reviewed scoring policy, while original OpenTelemetry status remains visible separately.

## Integrity and application validation

The current viewer validation passed:

- Exactly 100 selected tasks per model, matching task IDs and 20 tasks per domain.
- All 200 record/evaluation pairs checked against retained completion hashes and review identity.
- All 4,835 spans, 1,479 model receipt joins, 1,068 tool-result joins, 217 artifact hashes, and 5,486 raw files verified.
- All 14 policy overrides checked for failure scoring with their original recorded causes preserved.
- Ten app logic groups checked comparison scores, same-task model switching, cache isolation, filters, stale-load races, URL restoration, waterfall controls, local downloads, and inert text rendering.
- The complete ZIP passed CRC verification and a scan against the configured API credential without exposing the credential.

See [the evidence check report](website/tests/comparison-validation.json), [app logic check report](website/tests/comparison-ui-validation.json), and [test instructions](website/tests/README.md). App logic was exercised through an offline DOM test double using the actual application and task scripts. Browser layout, mobile rendering, and real browser event propagation were not visually tested for this update.

The full website archive contains 5,704 files and expands to approximately 2 GB. It is pinned by [bundle metadata](bundle.json) and [the checksum](bundle.sha256):

```text
24ba522d326e1d17351a128ec90e91b3113f0258a92effc8c62b44797ff52754  Sarj_Results_Explorer_Local.zip
```

## Current publication and historical material

[Setup and download instructions](README.md) point to the existing private release tag, whose website asset is the current two-model bundle. Git tracks safe viewer source and report metadata; full model receipts and clinical state stay in the private release asset and ignored local evidence, following the [existing distribution convention](../../docs/guides/cloning.md).

The [12 November audit](Sarj_Run_Audit.html) and [historical error review](error-review/README.md) remain available as historical documents about the original `pilot-sol61-01` single-model run. Their 69 pending, nine failed, and 22 unscored counts do not describe this current comparison. Earlier evidence remains preserved rather than being silently relabeled as new execution.
