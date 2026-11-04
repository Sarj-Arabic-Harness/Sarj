# Extension examples

`coverage_probe.py` exercises each selected response schema using public inputs
only. It provides deliberate nonanswers; native label/span failures are expected
grading controls. Use [the curated probe](../configs/archive/source-staging/run.coverage.probe.json).
The earlier source controller remains available through
[the reserve probe](../configs/archive/source-staging/run.source_qa.reserve.probe.json).

These are engineering examples, not new benchmark samples or language-model baselines.

- `pack_plugin.py`: registers an ES2-only pack using the existing data and trusted implementations. Run with [the plugin configuration](../configs/archive/framework/run.plugin.json). Its cases are the same source groups, not additional independent items.
- `jsonl_controller.py`: a small public-view-only controller demonstrating the external-agent process protocol on the conversation fixtures. Run with [the command configuration](../configs/archive/framework/run.command.json). It does not call a model.
- `source_qa_probe.py`: sends an execution-only response for the original 332-case English QA reserve. Run with [the reserve probe configuration](../configs/archive/source-staging/run.source_qa.reserve.probe.json). It provides no source answer or model-performance result; semantic checks stay pending human review.

For a new domain, author task/policy/tool/state files, implement a trusted handler factory and checker, and register an `EvaluationPack` with explicit `bindings` and `checker`. The core loop requires no edit. See [the operational guide](../docs/BENCHMARK.md).
