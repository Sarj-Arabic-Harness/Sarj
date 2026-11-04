# Repository organization — 1 November 2026

The current entry is **[benchmark.current.json](../../../benchmark.current.json)**,
with [one operating guide](../../../docs/BENCHMARK.md). The CLI defaults to the
500-case Arabic selection; `--language en` selects its matched baseline. There
are still 500 underlying cases, 100 per family, and 1,000 language versions.

## What changed

- `configs/benchmark/`: current language, control and family configurations.
- `configs/native/`: current team/government profiles, separate from benchmark counts.
- `configs/fixtures/`: controlled-learner engineering and calibration profiles.
- `configs/archive/`: 61 older configuration payloads, original hashes and explicit
  compatibility aliases. All 85 relocated configuration payloads retain exact bytes.
- `docs/BENCHMARK.md`, maintained guides and architecture now describe the current
  500-case selection. Superseded documents are under `docs/archive/2026-11-01/`;
  their source snapshots, original/archive hashes and link/banner transformations
  are recorded. Old findings and model outcomes are retained.
- `verification/benchmark.suite.json` is the default current plan. The older
  1,026-trial suite remains byte-identical under `verification/archive/`.

`runtime.paths` resolves old CLI configuration paths to their exact relocated
payloads; a 150-case command never silently becomes a 500-case run. Discovery,
model/control selection, inventory and bounded hosted defaults use the current
registry. There is no new agent execution loop. Generic model execution keeps
credentials external; `grade` instantiates no evaluated agent.

Source/sample storage paths intentionally remain stable. The frozen source
catalogs retain historical config references; the CLI alias resolver and current
inventory project those into the canonical layout. Imports/staging, old baseline
cases and native fixtures are not counted as additional active cases.

## Actual verification

| Check | Result |
| --- | --- |
| Final root/framework suite | 374 tests passed |
| Native engine's own suite | 514 tests passed |
| Current full offline plan | 2,075 / 2,075 trials; all control expectations satisfied |
| Default CLI positive HC2 | 100 Arabic versions passed |
| Old-path alias positive HC2 | Original 30 English versions passed |
| Config compatibility | All 85 relocated payloads match original hashes |
| Construction / Markdown links | Passed, zero errors |
| Source/data integrity | Original 150-case and current 500-case manifests verified |
| Private/public and reset audit | 1,000 views, 1,000 resets, 2,400 denied probes and 200 write/reset checks passed |
| Inspection | All 1,000 request texts still inline; owner notes unchanged |
| Credential-pattern scan | Zero matches in 9,163 inspected text files |

The 2,075 planned trials separate 2,000 benchmark controls, 60 legacy regressions,
two learner fixtures and 13 current native controls. Clinical positives passed
600 deterministic outcomes. All 1,000 negative controls were rejected. The 400
education positives and 75 other reference/fixture trials remain pending semantic
review. Expected negative failures and pending criteria are not model failures or
manufactured success scores. The additional 130 CLI diagnostics are controls,
not extra samples. This organization run made no new hosted or local model
inference calls; transport tests use engineering fixtures.

Karnib's 765 native-source files and their membership are unchanged. The frozen
artifact checker also verified the original source packages and 40 historical
attempts with 7,363 payload hashes. Their existing grades/errors were preserved;
those checks do not constitute new model runs.

All **2,522 protected sample/source/review/native files** still match their initial
hashes. Every original English import, baseline case, current case and owner
review form is preserved. Archive original-byte backups and the initial dirty-tree
snapshot are retained locally. No push, merge or branch reset was performed.

## Use it

```sh
uv run python scripts/sarj.py tasks
uv run python scripts/sarj.py check --control positive
uv run python scripts/sarj.py run --control positive --output runs/my-controls-ar
uv run python scripts/sarj.py run --language en --model "$SARJ_MODEL" --output runs/my-model-en
uv run python scripts/verify_system.py run --phase offline --output runs/my-verification
```

[Full verification receipts](../../../runs/repo-organization-20261101/full-verification/results.json),
[final software log](../../../runs/repo-organization-20261101/software-tests-final.log),
[native test log](../../../runs/repo-organization-20261101/native-tests.log),
[preservation audit](../../../runs/repo-organization-20261101/preservation-result.json)
and [aggregate organization results](results.json) contain the evidence.
Human bilingual, pedagogical, clinical and simulator validity reviews remain
pending. A runnable development draft is not a human-validated benchmark.
