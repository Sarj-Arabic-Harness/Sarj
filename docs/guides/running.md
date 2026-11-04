# Running the current benchmark

Start with [the benchmark guide](../BENCHMARK.md). All commands run at the repo root;
[benchmark.current.json](../../benchmark.current.json) supplies the default Arabic
500-case selection in Arabic only. English is retained outside active evaluation; an explicit reference diagnostic can use `--config configs/benchmark/en.json`.

```sh
uv run python scripts/sarj.py tasks
uv run python scripts/sarj.py check --control positive
uv run python scripts/sarj.py run --control positive --output runs/my-controls
uv run python scripts/sarj.py run --control negative --output runs/my-negatives
```

For a hosted model, configure its provider credential outside files and pass
`--model "$SARJ_MODEL"`; set `SARJ_USER_MODEL` separately for the hybrid question interpreter. Native actions, controller language and the 4,000-token
limit come from the selected model config. Use `--family HC2`, `--task ID` or
`--trials N` for explicit filters/repetitions. A filtered run is not a full run.
For a monetary cap use [the bounded hosted runner](../HOSTED_BENCHMARK.md).

`--config PATH` selects another explicit pack configuration. Current native
profiles are `configs/native/team.json` and `configs/native/government.json`.
Fixtures and [archived configs](../../configs/archive/README.md) are separate
populations. No implicit local model starts. The original source/data contracts,
permissions and graders remain authoritative through every backend.

```sh
uv run python scripts/verify_system.py plan --phase offline
uv run python scripts/verify_system.py run --phase offline --output runs/my-verification
uv run python scripts/verify_system.py report --output runs/my-verification
```

The offline phase runs software tests and 2,077 controls, including 1,000 active Arabic positive/negative controls and 1,000 English source-reference controls. It performs no model inference.
The separate model phase has 564 trials including 500 selected Arabic benchmark versions and explicit regressions/calibration. It requires explicit model/user
provider settings. Keep all those populations separate in reporting.

Outputs include actual records, evaluations, review templates, measured usage,
configuration and provenance. Existing output directories are never overwritten.
Private traces and authoring documents must stay out of evaluated-model input.
See [fresh checkout requirements](cloning.md) before running without local caches.
