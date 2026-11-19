# 100 Arabic agent cases per domain

19 November 2026. Initial local implementation on `integration/team-benchmark-alignment`, base `d01729001705779bd9c18746598f5e0eb8177f18`. The verification below predates publication and alignment with the latest main. See [the subsequent PR integration checks](INTEGRATION.md) for that separate run. The independent harness project and Karnib's implementation are unchanged.

## Result

The default benchmark now selects **200 underlying cases: 100 education and 100 healthcare**. It previously selected 100 per task family, 500 total. All selected task bodies, Arabic translations, policies, states, simulator facts, permissions and graders are reused unchanged. The complete original 500-case workflow pool, English references, source data and past results remain intact; the other 300 cases are available through explicit preserved configurations.

| Domain | Family | Selected | Positive controls | Negative controls |
| --- | --- | ---: | ---: | ---: |
| Education | ES2: student work and bounded feedback | 50 | 50 | 50 |
| Education | ET6: teaching actions from learner evidence | 50 | 50 | 50 |
| **Education** | | **100** | **100** | **100** |
| Healthcare | HC1: latest measurement | 34 | 34 | 34 |
| Healthcare | HC2: time-window mean | 33 | 33 | 33 |
| Healthcare | HC3: record supplied BP | 33 | 33 | 33 |
| **Healthcare** | | **100** | **100** | **100** |
| **Total** | | **200** | **200** | **200** |

## Selection rationale

The reproducible selector uses largest remainders for equal family coverage within each domain, retaining existing normal/recovery/correction proportions within families. A min-cost-flow selection then maximizes connected source-group diversity, prefers released clinical benchmark tasks within equally diverse solutions, and uses a fixed SHA-256 order for remaining ties. It never reads model outcomes or ranks by observed success, generates filler, renames cases or fabricates human approvals.

It connects every existing primary/split-group anchor, including linked MathDial/TeachArena cases and repeated patients. The selected education cases span **100 connected groups**. The clinical selection spans **all 98 patient groups available in the pool**; 100 cases therefore include two related cases rather than 100 independent patients. These cases are distinct task identities, with grouping retained for future analyses/splits. This is not a claim of statistical sufficiency or complete semantic deduplication.

The clinical mix is **71 released-task-based workflows + 29 source-record adaptations**. All retain their existing Sarj interaction/process wrappers and source/evaluator limits. The education set is 50 unchanged MathDial-based workspaces and 50 TeachArena S1-based workspaces. Original upstream synthetic labels and pending human review remain unchanged. No source fidelity is inferred merely from passing engineering controls.

## Actual verification

- **493 software test methods passed**, 0 failures/errors, in 262.054 seconds on the final code. The final focused regression run also passed 35 methods; these overlap and are not additional benchmark samples.
- **200 positive controls** completed without required automatic failures; semantic checks remain pending. **200 negative controls** failed their named required checks as expected. Every selected case ran both ways through the existing runner, real tools and graders. There were no infrastructure/evaluator errors or unscored controls.
- **15 native compatibility controls** completed without automatic/infrastructure failures: 10 team and 5 government. Their semantic reviews remain pending. Original native contracts and source are unchanged.
- CLI default discovery lists 200 Arabic cases. Inventory reports 100 per domain. Family filtering selects the correct subset; explicit task overrides cannot silently expand the cohort. Hosted configuration/smoke selection is tested without making inference calls.
- The runtime data setup verifies the unchanged full 500-case bundle but validates/executes the active 200-case intake by default. Receipts distinguish the preserved source pool from the active sample count; `--preserved-500` opts into the old intake explicitly.
- Current CLI preflight now checks the actual intake's case/source/config hashes instead of an obsolete repository-wide legacy freeze. The historical freeze was not rewritten and no grader requirement was weakened.

Original source/data/native file hashes and the independent harness were compared against a pre-change preservation snapshot: **17,432 preserved files and 23 independent-harness files unchanged**. The prior full-500 registry was archived byte-for-byte. No hosted or local model inference ran. No historical model result was relabelled as performance on this new cohort. Human task/translation/simulator/semantic approvals remain pending.

## Reproduce and inspect

```sh
uv run --locked python scripts/prepare_domain_benchmark.py --render
uv run --locked python -m unittest discover -s tests -v
uv run --locked python scripts/setup_agent500.py --verify-controls --output runs/my-domain200-verification
uv run --locked python scripts/sarj.py tasks
uv run --locked python scripts/sarj.py check --control positive --family HC2
```

- [Actual Arabic requests, source/student text, tools, policies and grading for all 200](../../../runs/domain200-20261119/inspection/INDEX.html)
- [Selection and original task hashes](../../../benchmark/domain200/manifest.json)
- [Current run and control configs](../../../configs/benchmark/domain200)
- [Shared-intake verification receipt](../../../runs/domain200-20261119/intake-verification/receipt.json)
- [Native compatibility report](../../../runs/domain200-20261119/native-compatibility/REPORT.md)
- [Final software log](../../../runs/domain200-20261119/software-tests-final.log)
- [Machine-readable results and preservation evidence](RESULTS.json)
- [Unchanged former 500-case registry](../../../configs/archive/agent500/benchmark.current.json)

`configs/benchmark/agent500/ar.json` and its old controls still select all 500 preserved workflows. The active selection uses the same source-pack ID; `agent500` identifies that pool, not the current active count. Selection/preparation does not introduce a new execution loop or connect the independent harness to the benchmark.
