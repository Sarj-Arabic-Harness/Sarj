# Local validation

The implemented framework command is `uv run python scripts/sarj.py`. It provides `packs`, `tasks`, `check`, `run` and `grade`; see [the operating guide](../docs/READY_TO_USE.md) for ready configurations, model/provider setup, external controllers and registered packs. The older commands below remain available for corpus authoring and regression replay.

Run from the repository root:

```sh
python3 scripts/validate.py
```

`validate.py` uses Python's standard library. It checks JSON/JSONC syntax, required task fields, taxonomy labels, local file references, tool contracts, check/ability links, unique IDs, consistent family splits, and README presence. It also checks internal Markdown file links.

For `0.5-draft`, it checks all five axes, Utility/Safety check references, the shared 0-2 Quality rubric and outcome-specific information lists, Efficiency metric names, and MSA/dialect baseline links. It also validates axes in the annotated template without treating placeholder setup as executable. Legacy `0.4-draft` tasks remain supported; their missing axes do not imply measured five-axis results.

This is a construction check, **not** a complete JSON Schema implementation, semantic task review, tool executor, or evaluator. Passing it does not establish that a task is solvable or that an agent has passed it.

`validate.py` also discovers the four pilot tasks and their cross-file/axis contracts. `pilot.py` supplies `list`, `replay`, `interactive`, `grade`, `review-template`, `translation-export` and `translation-check`. `translation_pack.py` exports editable text units while freezing source contracts. See the [pilot guide](../pilot/README.md) for exact commands and limitations. Runtime/checker tests run with `uv run python -m unittest discover -s tests -v`.

`benchmark.py` selects the separate [48-case corpus](../benchmark/README.md). It adds `validate`, `inspect` and explicit `freeze` commands to the same replay/review interface, plus family selection for replays. `benchmark_data.py` checks its formal profile, source grouping, complete references, runtime setup and file inventory. `import_benchmark_sources.py` verifies or reimports pinned MathDial records; the education/healthcare build scripts deterministically recreate fixtures and tasks from their source definitions. Source evidence Markdown retains upstream relative links and is not treated as local project documentation.

The benchmark translation export also includes authorized teacher assignment/work prose, without exporting protected classmates, grades or gold answers. Counterpart requests and simulator replies are draft seeds; untranslated fields stay blank. Two distinct reviewer identifiers are a structural requirement, not proof of human independence or semantic accuracy.

`healthcare_contract_probe.py` is a public-view-only construction adapter for the current authored request forms. `stress_benchmark.py` exercises it in seeded equivalent worlds and checks negative controls. These do not call a model, measure general Arabic ability or create extra independent benchmark cases. See the [audit](../benchmark/AUDIT.md) for the exact transformations and interpretation.
