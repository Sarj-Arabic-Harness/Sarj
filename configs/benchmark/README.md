# Benchmark configurations

[benchmark.current.json](../../benchmark.current.json) selects `domain200/ar.json` and its matching controls/family/domain configs: 100 education and 100 healthcare Arabic agent cases. The original 500-case workflow configs remain under `agent500/`; original interaction/source-reference views stay explicit. Model execution uses a separate hybrid interpreter (`SARJ_USER_MODEL`); engineering controls use scripted interpretation.

The original `ar.json`, `en.json`, `controls/` and `families/` files preserve pre-interaction source tasks. Select those through explicit `--config` paths for source diagnostics. They are outside the active interactive cohort. See [the interactive guide](../../docs/INTERACTIVE_BENCHMARK.md).
