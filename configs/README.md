# Run configuration

Current entry points: [full suites](suites/README.md), family/language configs under `tasks/`, and [running instructions](../docs/guides/running.md). Older configs below remain compatible; legacy and staging are separate from the active paired benchmark.


The active focused bilingual development draft is documented in [curated/README.md](../curated/README.md), with explicit `run.active.en` and `run.active.ar` configurations. The earlier packs below remain separate source/staging or legacy regression collections.

[run.schema.json](run.schema.json) defines the implemented `sarj-run-v1` format, separate from the task authoring schema. Use [the operating guide](../docs/READY_TO_USE.md) and `uv run python scripts/sarj.py run --config PATH`.

| Field | Why it is needed |
| --- | --- |
| `schema_version` | Must be `sarj-run-v1`. |
| `packs`, optional `families`/`task_ids` | Defines the exact selected population. Unknown filters fail instead of silently disappearing. |
| `plugins` | Explicit trusted registration functions. Task data cannot select code imports. |
| `trials_per_task` | Number of independent, reset trials; report all trials, not the best. |
| `agent` | `reference`, `inspect` or `command`; model/base URL/generation or controller argv as appropriate. |
| `agent.generation.seed` | Optional provider-supported seed; no universal determinism claim. |
| `user_simulator` | Scripted by default; bounded model-based dialogue requires a separate explicit model. HP1 permissions stay scripted. |
| `infrastructure_retries` | Additional attempts for infrastructure errors only; never retry an agent failure to improve a score. |
| CLI `--output` | Fresh location for records and metrics; defaults to ignored `runs/`. |

Working configurations: [offline local packs](run.offline.json), [all packs including the team bridge](run.all.json), [model experiments](run.model.json), [team only](run.team.json), [external controller](run.command.json), and [custom pack plugin](run.plugin.json). [run.example.json](run.example.json) is a working model configuration, equivalent to `run.model.json`; set `SARJ_MODEL` before use.

[Curated English QA](run.source_qa.json) selects 1,345 self-contained source cases,
using `SARJ_MODEL`. [Its engineering probe](run.source_qa.probe.json) exercises
all selected cases without hosted inference. Source rubrics remain private and human grading
stays pending. Neither configuration translates cases or executes the staged LMS,
FHIR, learner-simulation or voice workflows. See the [coverage correction report](../docs/coverage_correction_report.md).

[run.coverage.json](run.coverage.json) and [its probe](run.coverage.probe.json) are
equivalent explicit names. [The reserve model configuration](run.source_qa.reserve.json)
and [reserve probe](run.source_qa.reserve.probe.json) retain the original 332-case
QA population. Curated task text is local, so restore/build sources before using
that optional pack in another checkout. Native label/span failures from probe
nonanswers are grading controls, rather than model-performance results.

Task budgets remain authoritative; this version provides no hidden limit overrides. The experiment records exact resolved configuration, Git revision, working-file hashes and pinned dependencies. Keep credentials in the provider's environment. Usage/cost is reported only when measured, with coverage; simulator charges remain separate. No automatic prose judge or dialect robustness score is supplied. Future matched language experiments must fix the non-language conditions and complete independent review.

[Team hybrid](run.team.hybrid.json) uses the team's original controlled interpreter with separate `SARJ_MODEL` and `SARJ_USER_MODEL` values. [The frozen 21-case rerun](run.failed21.hybrid.json) selects the failures from the October 25 live run; hybrid configuration applies to the team pack, while the education/healthcare controllers retain their existing contracts. `user_simulator.request_timeout` and `max_output_tokens` bound the team interpreter; no hidden model fallback is used. See [team bridge details](../integrations/team_engine/README.md).

[The two simulator-confounded cases](run.failed2.hybrid.json) select `COM-TA-001-ar` and `ISL-TA-001-ar`. Current hybrid runs include the versioned local simulator extension recorded in provenance. Its interpretation stages and unchanged consent gates are described in the [bridge guide](../integrations/team_engine/README.md).

Curated native-function runs: `run.active.{en,ar}.native.json`. Grouped public development subsets: `run.active.{en,ar}.fold-{0..4}.json`, 30 versions per language per fold. Set the same model and options for both languages. `agent.action_interface` defaults to `json`; `native` explicitly requires provider function calling. See `curated/FIXES.md` and `curated/PAIR_REVIEW.md`.

Latest native integration: `run.team.current.json` executes the ten current team controls; `run.government.json` executes the three government controls. Both use the existing shared session bridge and remain separate from active paired counts.
