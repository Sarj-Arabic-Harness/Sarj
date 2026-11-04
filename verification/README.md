# System verification

[benchmark.current.json](../benchmark.current.json) selects
[benchmark.suite.json](benchmark.suite.json), the current default of
`scripts/verify_system.py`.

- Offline: 2,077 engineering trials: 2,000 selected benchmark controls, 60 legacy
  regressions, two learner fixtures and 15 current native controls.
- Model phase: 1,064 versions: 1,000 benchmark versions, 60 legacy regressions,
  two evaluated-tutor fixtures and two interpreter calibrations. A model run
  requires explicit provider settings; it is not run by the offline phase.

All execution delegates to `runtime.experiments.run_experiment` and the shared
lifecycle. Reporting separates populations and preserves pending reviews.
[archive/](archive/README.md) retains the former 150-case suite unchanged.
