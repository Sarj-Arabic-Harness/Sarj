# Extension examples

These are engineering examples, not new benchmark samples or language-model baselines.

- `pack_plugin.py`: registers an ES2-only pack using the existing data and trusted implementations. Run with [the plugin configuration](../configs/run.plugin.json). Its cases are the same source groups, not additional independent items.
- `jsonl_controller.py`: a small public-view-only controller demonstrating the external-agent process protocol on the conversation fixtures. Run with [the command configuration](../configs/run.command.json). It does not call a model.

For a new domain, author task/policy/tool/state files, implement a trusted handler factory and checker, and register an `EvaluationPack` with explicit `bindings` and `checker`. The core loop requires no edit. See [the operational guide](../docs/READY_TO_USE.md).
