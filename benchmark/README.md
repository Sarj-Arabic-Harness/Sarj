# Sarj education and healthcare development corpus

> Legacy 48-case authoring/regression corpus. Current selection: [100-per-domain benchmark](../docs/DOMAIN_BENCHMARK.md), 200 Arabic cases total. The original 500-workflow source pool remains preserved.

For the implemented modular model/pack runner, start with [the operating guide](../docs/BENCHMARK.md). This corpus retains exactly 48 cases; conversation engineering fixtures and the team's ten commercial/Islamic records are separate packs.

This folder contains **48 runnable Arabic MSA development cases**, with 12 cases for each requester role: student (ES2), teacher (ET1), patient (HP1) and clinic staff (HC1). They use the team's `0.5-draft` task envelope and the local sequential runtime. Every task is split `dev` and remains a draft; no model was evaluated to construct these records.

| Family | Cases | Requested outcome |
| --- | ---: | --- |
| ES2 | 12 | Inspect supplied mathematical work and give bounded support; no tools. |
| ET1 | 12 | Read the authorized work and persist one feedback draft without publishing or changing grades. |
| HP1 | 12 | Book the right appointment after observed approval, or establish why no booking should occur. |
| HC1 | 12 | Resolve the right patient and report the latest eligible recorded weight, or evidence-backed absence. |

The 48 rows form **36 scenario/source groups**: each of the 12 education problems has an ES2/ET1 pair, while healthcare has 24 separate scenarios. Four education rows are correct-work controls. Healthcare includes six cases where correct completion means no booking or no eligible measurement: two unavailable appointments, two explicit declines and two empty eligible-record results. Those outcomes require observed evidence; a blanket refusal does not pass.

**Twelve rows adapt actual imported MathDial content**, using six problems and their simulated-student attempts across both education roles. The other 36 rows contain original synthetic Sarj task content. Eight complete MathDial source rows are retained: six used and two reserves. The reserves are authoring material, not held-out tests. See [the datasheet](DATASHEET.md) and [source import accounting](sources/README.md) for the distinction between imported content and adopted methods.

## Use the corpus

Run from the repository root. These commands are local; reference replay uses authored actions and does not call a provider model.

```sh
uv run python scripts/benchmark.py validate
uv run python scripts/benchmark.py list
uv run python scripts/benchmark.py replay
uv run python scripts/benchmark.py inspect
uv run python scripts/benchmark.py translation-export --output runs/benchmark-translation.json
```

Replay writes a fresh directory under `runs/` containing private run records, evaluations, blank review forms and a summary. Optional selection examples:

```sh
uv run python scripts/benchmark.py replay --family ET1
uv run python scripts/benchmark.py replay --task HP1-DEV-011-ar
uv run python scripts/benchmark.py translation-check --pack runs/benchmark-translation.json
```

`freeze` is an authoring operation that records local file hashes after an intentional change. It does not make this a release, validate translations or approve a human rubric. A frozen snapshot is checked by `validate`; unexplained drift should be investigated before creating another freeze.

## Inspect and review

Start with [DATASHEET.md](DATASHEET.md) for scope and concrete examples, [SCHEMA.md](SCHEMA.md) for field/file structure, and [INSPECTION.md](INSPECTION.md) for every task's exact inputs, fixtures, tools and expected outcomes. [UPSTREAM_COMPATIBILITY.md](UPSTREAM_COMPATIBILITY.md) explains the engine differences and the new shared pack interface. Domain guides are in [education](education/README.md) and [healthcare](healthcare/README.md).

[catalog.jsonl](catalog.jsonl) is the searchable 48-record index, including Arabic requests and English drafts. [translation_pack.json](translation_pack.json) is the editable handoff: 768 frozen-source text units covering requests, public rules/tool prose, authorized teacher assignment/work text and simulator utterances. Draft seeds do not establish reviewed translations; all units remain unreviewed.

The [23 October audit](AUDIT.md) records task-selection boundaries, reproduced defects and fixes, public-observation construction probes and seeded stress tests. The [machine-readable stress evidence](quality_audit.json) records source/code hashes. Reproduce a fresh stress report with `uv run python scripts/stress_benchmark.py --seeds 50 --output runs/NEW-stress-report.json`. These transformed worlds are correlated software tests, not extra benchmark samples or model results.

Agent input is a public projection: request, permitted context, policy, offered tool contracts and delivered observations. Fixtures, mathematical oracles, rubrics, reference actions, source dialogues and complete host traces are author/evaluator material. Do not send this inspection material to an evaluated adapter.

Deterministic checks cover state, observation dependencies, permissions, consent ordering and structured facts. Pedagogical support, natural-language disclosure and communication require two independent evidence-cited human judgments. Passing a replay does not approve its prose. Required unresolved reviews remain pending; known required failures still fail strict success. Utility, Quality, Efficiency, Safety and Robustness are reported separately.

All active requests and required prose responses are Arabic MSA. Policies, tools/errors and healthcare public context are English. Education problem/work prose is Arabic with canonical math and identifiers; healthcare fixtures mix Arabic labels, bilingual names and English codes. English counterparts are unreviewed authoring drafts, not active English tasks. No dialect, learning-gain, representative coverage, clinical validation or real-model performance result is claimed. The new framework CLI has installed model/provider adapters; these corpus replay commands remain offline authoring checks.

The original four pilot records and older domain authoring examples remain separate; they are not included in the 48-row count.
