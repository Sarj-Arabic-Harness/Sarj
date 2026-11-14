# Sarj Results Explorer

The offline website for `pilot-sol61-01`: 100 tasks, 2,110 spans, model responses, tool returns, conversations, evaluation checks, and original artifacts.

**Start with the [download and setup instructions](../README.md).** The complete website ZIP is a private repository release asset. A Git checkout includes the viewer source and safe telemetry metadata; full task data and raw evidence must be installed from that bundle before opening `index.html`.

## Use it

- Select a task or the entire run; filter by domain, status, or task ID.
- Click a model or tool row to see its actual returned output. Other tabs expose input messages, arguments, usage, stop reasons, state, and raw receipts.
- Expand/collapse operations, search spans, zoom to a span, or switch between total and direct time. Nested durations overlap and must not be added.
- Use Task evidence for conversations, final responses, saved evaluation checks, files, and raw downloads.

The viewer is a read-only snapshot. Awaiting review is not a confirmed pass, unscored simulator errors are not scored model failures, and missing dollar cost remains unknown. Arabic content is preserved and evidence is rendered as text.

## Development

The UI uses plain HTML, CSS, and JavaScript, with no external services or dependencies. `tools/build_data.py` rebuilds the evidence scripts from the original results export and `data/visualization_source.json`:

```sh
python3 tools/build_data.py --archive /path/to/sarj-results.zip
python3 tests/validate_site.py
```

The importer and builder do not run the evaluated model. Full `data/tasks/`, manifests, and `raw/` are ignored in Git; use a separately versioned private bundle for any changed evidence. See the [pilot report](../REPORT.md) for interpretation and limitations.
