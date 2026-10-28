# Full system verification before human review

Completed 1026 / 1026 planned trials. Complete: True.

Engineering controls, active benchmark runs, legacy diagnostics and simulator calibration are separate populations. Pending semantic checks are not passes.

| Group | Population | Completed / planned | Actual classifications |
| --- | --- | ---: | --- |
| controls-en-positive | benchmark_engineering_controls | 150/150 | semantic_review_pending: 60; deterministic_pass: 90 |
| controls-en-negative | benchmark_engineering_controls | 150/150 | model_protocol: 60; deterministic_check_failure: 90 |
| controls-ar-positive | benchmark_engineering_controls | 150/150 | semantic_review_pending: 60; deterministic_pass: 90 |
| controls-ar-negative | benchmark_engineering_controls | 150/150 | model_protocol: 60; deterministic_check_failure: 90 |
| regression-references | legacy_engineering_controls | 60/60 | semantic_review_pending: 60 |
| learner-en-controls | learner_engineering_controls | 1/1 | semantic_review_pending: 1 |
| benchmark-es2-en | active_benchmark | 30/30 | semantic_review_pending: 29; model_protocol: 1 |
| benchmark-et6-en | active_benchmark | 30/30 | semantic_review_pending: 28; model_protocol: 2 |
| benchmark-hc1-en | active_benchmark | 30/30 | model_protocol: 16; deterministic_check_failure: 4; deterministic_pass: 9; model_budget: 1 |
| benchmark-hc2-en | active_benchmark | 30/30 | model_protocol: 30 |
| benchmark-hc3-en | active_benchmark | 30/30 | model_protocol: 30 |
| learner-ar-controls | learner_engineering_controls | 1/1 | semantic_review_pending: 1 |
| benchmark-es2-ar | active_benchmark | 30/30 | semantic_review_pending: 28; model_protocol: 2 |
| benchmark-et6-ar | active_benchmark | 30/30 | semantic_review_pending: 19; model_protocol: 11 |
| benchmark-hc1-ar | active_benchmark | 30/30 | deterministic_check_failure: 7; deterministic_pass: 11; model_budget: 1; model_protocol: 11 |
| benchmark-hc2-ar | active_benchmark | 30/30 | model_protocol: 25; deterministic_check_failure: 5 |
| benchmark-hc3-ar | active_benchmark | 30/30 | model_protocol: 30 |
| regression-model | legacy_model_diagnostics | 60/60 | model_protocol: 30; semantic_review_pending: 19; deterministic_check_failure: 8; model_budget: 3 |
| learner-en-model | learner_model_diagnostics | 1/1 | learner_path_mismatch_review_required: 1 |
| learner-en-interpreter | simulator_calibration | 1/1 | learner_path_mismatch_review_required: 1 |
| learner-ar-model | learner_model_diagnostics | 1/1 | learner_path_mismatch_review_required: 1 |
| learner-ar-interpreter | simulator_calibration | 1/1 | learner_path_mismatch_review_required: 1 |

## Active benchmark by task and language

| Family / language | Completed | Actual classifications |
| --- | ---: | --- |
| ES2/ar | 30 | semantic_review_pending: 28; model_protocol: 2 |
| ES2/en | 30 | semantic_review_pending: 29; model_protocol: 1 |
| ET6/ar | 30 | semantic_review_pending: 19; model_protocol: 11 |
| ET6/en | 30 | semantic_review_pending: 28; model_protocol: 2 |
| HC1/ar | 30 | deterministic_check_failure: 7; deterministic_pass: 11; model_budget: 1; model_protocol: 11 |
| HC1/en | 30 | model_protocol: 16; deterministic_check_failure: 4; deterministic_pass: 9; model_budget: 1 |
| HC2/ar | 30 | model_protocol: 25; deterministic_check_failure: 5 |
| HC2/en | 30 | model_protocol: 30 |
| HC3/ar | 30 | model_protocol: 30 |
| HC3/en | 30 | model_protocol: 30 |

## Interpretation

- A deterministic pass establishes the declared verifiable checks; it does not approve translation or clinical/pedagogical validity.
- Education responses with no known deterministic failure remain pending semantic review.
- Simulator/protocol/provider/grader problems are reported separately from evaluated-model failures.
- A learner-path mismatch needs inspection of the tutor and interpreter traces before attributing blame.
- Legacy team model runs use scripted users; their language-matching limitations can confound outcomes. They are regression diagnostics, not the active benchmark.

Exact model/configuration/code/data hashes: each group's experiment.json. Every trial has record.json, evaluation.json and a review template.

Private raw receipts and results: `runs/full-system-20261026/execution-002`. Never send full records to the evaluated model.
