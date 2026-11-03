# Run configurations

The current benchmark is selected by [benchmark.current.json](../benchmark.current.json).
Use [the benchmark guide](../docs/BENCHMARK.md) and `scripts/sarj.py`.

| Directory | Purpose |
| --- | --- |
| [benchmark/](benchmark/README.md) | Current 500-case matched Arabic/English benchmark |
| [native/](native/README.md) | Current ten team and three government scenarios |
| [fixtures/](fixtures/README.md) | Learner engineering fixtures and interpreter calibration |
| [archive/](archive/README.md) | Prior baselines, staging and regressions; excluded from active counts |

[run.schema.json](run.schema.json) remains the shared `sarj-run-v1` contract.
All data references and controller commands are repository-root relative.
Credentials belong in the provider environment, never configurations.

Old paths resolve via `runtime.paths.read_config` and the explicit
[alias map](archive/aliases.json). The archive manifest records original and relocated
hashes. Config payloads retain their exact bytes; no historical population is changed.
