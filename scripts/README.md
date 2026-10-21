# Local validation

Run from the repository root:

```sh
python3 scripts/validate.py
```

`validate.py` uses Python's standard library. It checks JSON/JSONC syntax, required task fields, taxonomy labels, local file references, tool contracts, check/ability links, unique IDs, consistent family splits, and README presence. It also checks internal Markdown file links.

For `0.5-draft`, it checks all five axes, Utility/Safety check references, the shared 0-2 Quality rubric and outcome-specific information lists, Efficiency metric names, and MSA/dialect baseline links. It also validates axes in the annotated template without treating placeholder setup as executable. Legacy `0.4-draft` tasks remain supported; their missing axes do not imply measured five-axis results.

This is a construction check, **not** a complete JSON Schema implementation, semantic task review, tool executor, or evaluator. Passing it does not establish that a task is solvable or that an agent has passed it.

Add runtime/checker tests alongside implemented components when they exist. The [runtime contract](../runtime/README.md) and [evaluation plan](../evaluation/README.md) describe the meaningful tests needed before release.
