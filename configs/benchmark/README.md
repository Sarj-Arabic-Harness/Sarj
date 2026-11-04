# Benchmark configurations

[benchmark.current.json](../../benchmark.current.json) selects `interactive/ar.json` and the matching `interactive/controls/` and `interactive/families/` files: 500 Arabic interactive cases, 100 per family. Model execution uses a separate hybrid interpreter (`SARJ_USER_MODEL`); engineering controls use explicit scripted interpretation.

The original `ar.json`, `en.json`, `controls/` and `families/` files preserve pre-interaction source tasks. Select those through explicit `--config` paths for source diagnostics. They are outside the active interactive cohort. See [the interactive guide](../../docs/INTERACTIVE_BENCHMARK.md).
