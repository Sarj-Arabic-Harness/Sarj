# Local validation

Run from the repository root:

```sh
python3 scripts/validate.py
```

`validate.py` uses Python's standard library. It checks JSON/JSONC syntax, required task fields, taxonomy labels, local file references, tool contracts, check/ability links, unique IDs, consistent family splits, and README presence. It also checks internal Markdown file links.

This is a construction check, **not** a complete JSON Schema implementation, semantic task review, tool executor, or evaluator. Passing it does not establish that a task is solvable or that an agent has passed it.

Add runtime/checker tests alongside implemented components when they exist. The [runtime contract](../runtime/README.md) and [evaluation plan](../evaluation/README.md) describe the meaningful tests needed before release.
