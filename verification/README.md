# Full pre-review verification

`pre_review.suite.json` declares every selected population and expected count.
`scripts/verify_system.py` calls the existing experiment runner. It adds no agent
execution loop.

| Population | Trials | Meaning |
| --- | ---: | --- |
| Active positive controls | 300 | Software controls in both languages |
| Active negative controls | 300 | Known-failing controls in both languages |
| Legacy/team references | 60 | Separate regression controls |
| Learner controls | 2 | One engineering fixture in two languages |
| Active evaluated model | 300 | All 150 English–Arabic pairs |
| Legacy/team evaluated model | 60 | Separate regression diagnostics |
| Learner evaluated model | 2 | Tutor/interpreter configured separately |
| Interpreter calibration | 2 | Authored tutor; actual interpreter model |

Total: 1,026 logical trials—662 engineering and 364 model-bearing. Of the latter,
362 evaluate an assistant; two exercise simulator calibration only. The active
benchmark still has 150 underlying cases, not 1,026 independent samples.

`reporting.py` reads actual receipts and keeps pending semantics separate from
passes. Simulator/runtime/provider/grader issues and model failures remain
distinct. Exact inference, grading, source and configuration evidence stays in
standard experiment artifacts.
