# Arabic benchmark: 100 cases per domain

[benchmark.current.json](../benchmark.current.json) selects **200 underlying Arabic agent cases**: **100 education and 100 healthcare**. This replaces the former 100-per-task selection. Every selected task, Arabic translation, state, permission policy, simulator and grader is unchanged. All 500 original cases and English source material remain preserved.

| Domain | Family | Workflow | Active cases |
| --- | --- | --- | ---: |
| Education | ES2 | Retrieve supplied student work, draft bounded feedback, obtain permission, publish and verify | 50 |
| Education | ET6 | Retrieve learner evidence, draft justified teaching actions, obtain permission, save and verify | 50 |
| **Education total** | | | **100** |
| Healthcare | HC1 | Verify patient and retrieve the latest recorded measurement | 34 |
| Healthcare | HC2 | Verify patient/window, retrieve records and calculate the specified mean | 33 |
| Healthcare | HC3 | Verify the supplied BP, obtain consent, save exactly once and verify | 33 |
| **Healthcare total** | | | **100** |

The extra HC1 case is the deterministic lexical tie-break when dividing 100 across three families. Family and domain macro-averaging remains unchanged; pending reviews prevent a headline score.

## How cases were selected

The candidate pool is the existing 500 Arabic workflows, not newly generated tasks. The selector:

1. Allocates exactly 100 underlying cases per domain, with largest-remainder equal family allocation and the existing profile proportions within each family.
2. Joins existing primary and split-group links, including shared MathDial/TeachArena problems and repeated clinical patients.
3. Maximizes distinct connected source groups under those quotas. Education reaches **100 groups**. Healthcare reaches **98 patient groups**, all 98 available in the original pool; two related cases are therefore unavoidable within 100 cases. These are not 100 independent patients.
4. Within equally diverse choices, prefers clinical cases based on released benchmark tasks over source-record adaptations. The active healthcare set has **71 released-task-based workflows and 29 explicitly labelled source-record adaptations**. All include the existing Sarj workflow wrappers; this does not claim unchanged source environments/evaluators.
5. Breaks remaining ties by a fixed SHA-256 ordering (`sarj-domain100-v1`). No model outputs, observed success rates, answer values or new human approvals determine membership.

Min-cost flow implements these ordered objectives deterministically. The [selection manifest](../benchmark/domain200/manifest.json) records every task ID, underlying ID, connected group, source-record category and original task hash, plus source-pool hash and exact quotas. [Case membership](../benchmark_intake/submissions/arabic-domain200/cases.json) and [catalog](../benchmark_intake/submissions/arabic-domain200/catalog.json) support the existing unified intake process.

This is public development data. Source material includes upstream synthetic content where already documented. Structural/source-group diversity is not statistical sufficiency, semantic approval, or evidence of realistic simulation. Human task, translation, simulator and semantic review stays pending.

## Run and inspect

```sh
uv sync --locked
uv run --locked python scripts/setup_agent500.py --github-release
uv run --locked python scripts/prepare_domain_benchmark.py --render
uv run --locked python scripts/sarj.py tasks
uv run --locked python scripts/sarj.py run --control positive --output runs/my-domain200-positive
uv run --locked python scripts/sarj.py run --control negative --output runs/my-domain200-negative
```

The historical setup filename refers to the preserved 500-case **data bundle**, not the active sample count. `--verify-controls` now follows the current registry and executes 200 positive plus 200 negative controls. `--preserved-500` explicitly selects its old intake instead. Credentials and model calls are unnecessary for engineering controls.

- [All 200 current Arabic cases, actual source text, policies, tools and grading](../runs/domain200-20261119/inspection/INDEX.html)
- [Selected-case manifest](../benchmark/domain200/manifest.json)
- [Current run configuration](../configs/benchmark/domain200/ar.json)
- [100-case domain configurations](../configs/benchmark/domain200/domains)
- [Family configurations](../configs/benchmark/domain200/families)
- [Unified intake](../benchmark_intake/submissions/arabic-domain200/intake.json)
- [Execution and preservation report](../reports/domain_selection/2026-11-19/REPORT.md)

`--family` and `--task` narrow the current cohort; they cannot silently expand to unselected source cases. For an explicit historical full-500 run use `--config configs/benchmark/agent500/ar.json` or its preserved controls. The old 500 registry is [archived unchanged](../configs/archive/agent500/benchmark.current.json). Its 300 unselected cases remain intact and runnable there. Extra TeachArena S2 material and native team/government configs are unchanged.

The current verification suite has **415 offline controls**: 200 positive, 200 negative and 15 preserved native compatibility controls. Its optional model phase selects 200 cases. No old 500-case model result is relabelled as a result on this subset. The independent `Sarj-Harness` project is neither imported nor modified by this population change.
