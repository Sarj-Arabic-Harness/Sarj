# Sarj 200-task inventory — 1 November 2026

Read-only inventory of the 10 active pilot tasks plus 190 authored expansion tasks.
All 200 have owner content approval; expansion execution and integration are pending.
The report counts declared labels, not demonstrated abilities or model scores.

- `report.html`: figures, interpretation, complete source list and benchmark-design references.
- `sources.html`: complete searchable list of recorded external references and source-to-task links.
- `figures/`: PNG and SVG figures for reuse.
- `tasks.csv`: one row per base task, with labels, jurisdiction, tools and status.
- `statistics.json`: aggregate counts and metadata findings.
- `sources.csv`: deduplicated recorded URLs, roles, providers and linked tasks.
- `source_inventory.json`: detailed source records, limitations and recorded URL variants.
- `source_task_links.csv`: each recorded URL occurrence with task and evidence location.
- `input_manifest.json`: hashes of local inputs used for this inventory.

Regenerate with `MPLCONFIGDIR=/tmp/sarj-matplotlib python3 scripts/summarize_dataset.py`.
Requires matplotlib. No model, tool implementation, simulator or network calls.

URL deduplication decodes percent escapes and ignores trailing slashes. Language,
path case, query strings and versioned endpoints remain distinct; counts are URLs,
not verified unique documents. Terms/identity pages and the complaint destination
are separate from task-content references. The ten design benchmarks are a
separate methodological bibliography, not evidence that samples were copied.
Source availability and rules were not rechecked on the web for this inventory.
