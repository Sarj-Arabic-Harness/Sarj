# Running Sarj

Use the repository root and locked dependencies. Verification orchestrates the
existing experiment runner; it does not introduce another agent loop.

```sh
uv sync --locked
uv run python scripts/verify_system.py plan
uv run python scripts/verify_system.py run --phase offline --output runs/my-offline-verification
```

The plan covers 662 engineering/control trials and 364 model-bearing trials.
Model execution separates 300 active language versions, 60 legacy/team
regressions, two evaluated-tutor fixture trials and two interpreter-calibration
trials. Regression/calibration trials do not increase benchmark counts.

## Full model run

Configure provider/model IDs and credentials outside repository files:

```sh
uv run python scripts/verify_system.py run --phase model \
  --model "$SARJ_MODEL" --base-url "$SARJ_BASE_URL" \
  --user-model "$SARJ_USER_MODEL" --user-base-url "$SARJ_USER_BASE_URL" \
  --output runs/my-model-verification
```

For previously downloaded MLX weights, supply actual local paths:

```sh
uv run python scripts/verify_system.py run --local-mlx \
  --weights /absolute/path/to/model --mlx-python /absolute/path/to/mlx/python \
  --local-user-model --output runs/my-full-verification
```

`--local-user-model` explicitly selects those same weights for the independently
configured interpreter role. The temporary server binds to loopback, loads
offline and stops on completion/failure. This command downloads no model.

The existing 4,000-token agent limit and task budgets remain explicit. Inference
is sequential, with one trial per version and zero hidden infrastructure retries.
Every family has separate records, exact configs/hashes and grading evidence.

## One family or task

```sh
uv run python scripts/sarj.py tasks --config configs/tasks/hc2.ar.controls.json
uv run python scripts/sarj.py check --config configs/tasks/hc2.ar.controls.json
uv run python scripts/sarj.py run --config configs/tasks/hc2.ar.controls.json --output runs/my-hc2-ar-controls
```

Use `configs/tasks/hc2.ar.json` with `SARJ_MODEL` for model execution. CLI `--model`
overrides preserve the chosen language, native interface and budgets. `--task`
selects explicit diagnostics; a filtered run is not a full benchmark execution.

## Inspect progress

```sh
uv run python scripts/verify_system.py report --output runs/my-full-verification
```

Reports read actual receipts. Each trial has `record.json`, `evaluation.json` and
`review_template.json`. Raw records include private state and must never become
model input. Classifications separate model protocol/budget/check failures,
runtime/provider errors, simulator issues and pending semantics. Learner-path
mismatches require trace inspection before assigning blame.

Existing output folders are not overwritten. Preserve partial runs before
starting an explicitly identified continuation.

A fresh clone must first follow the [checkout/data preparation guide](cloning.md). Full paired and staging verification requires ignored source caches; runnable public sample pages are inspection artifacts, not clinical environments.

For the pinned low-cost API run over the paired and current native packs, use the [hosted benchmark guide](../HOSTED_BENCHMARK.md). It shares one spending guard across evaluated agents and hybrid interpreters.
