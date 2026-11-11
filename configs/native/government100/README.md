# 100-task government model configurations

Both configs use the existing Inspect native-function adapter, Arabic controller,
scripted government updates, one trial, no infrastructure retries, 8,192 output
tokens and a 180-second request timeout. Task budgets remain authoritative.

- `tools-ar.json`: Arabic request and Arabic tool documentation.
- `tools-en.json`: the same Arabic request and English tool documentation.

Set `SARJ_MODEL` or override `--model`. For a local model provide `--base-url` for
an existing compatible server. See [the guide](../../../docs/GOVERNMENT_BENCHMARK.md)
for exact commands, Chromium installation and task/output locations.

Authored positive/negative configs are in
[the intake dossier](../../../benchmark_intake/submissions/government-100/README.md).
Those controls do not call an LLM and do not establish human validity.
