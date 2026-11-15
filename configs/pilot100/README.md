# Portable pilot configurations

- `selection.json`: the frozen 100 Arabic task IDs and source evidence.
- `reference.json`: offline authored engineering controls, with scripted users.
- `openai.json`: API agent and an explicit hybrid interpreter.
- `vllm.json`: the same pilot connected to an existing model server and an
  explicit hybrid interpreter.

All configs declare the four trusted source adapters, one trial per task and
zero infrastructure retries. Model identifiers and the vLLM endpoint come from
environment variables. Credentials never belong in these files. The portable
CLI applies explicit task/domain filters and records the resolved selection.

OpenTelemetry is enabled in all three pilot configs. It saves a local trace for
each executed task attempt, with timing, usage, and outcome metadata. Original
benchmark records remain the source for evaluation. Nothing is sent to an
external monitoring service unless an `otlp_endpoint` is explicitly configured.
Set `telemetry.enabled` to `false` in a copied config to run without tracing.

See [the portable guide](../../docs/PORTABLE_PILOT.md).
