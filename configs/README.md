# Run configuration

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

Task budgets remain authoritative; this version provides no hidden limit overrides. The experiment records exact resolved configuration, Git revision, working-file hashes and pinned dependencies. Keep credentials in the provider's environment. Usage/cost is reported only when measured, with coverage; simulator charges remain separate. No automatic prose judge or dialect robustness score is supplied. Future matched language experiments must fix the non-language conditions and complete independent review.

[Team hybrid](run.team.hybrid.json) uses the team's original controlled interpreter with separate `SARJ_MODEL` and `SARJ_USER_MODEL` values. [The frozen 21-case rerun](run.failed21.hybrid.json) selects the failures from the October 25 live run; hybrid configuration applies to the team pack, while the education/healthcare controllers retain their existing contracts. `user_simulator.request_timeout` and `max_output_tokens` bound the team interpreter; no hidden model fallback is used. See [team bridge details](../integrations/team_engine/README.md).

[The two simulator-confounded cases](run.failed2.hybrid.json) select `COM-TA-001-ar` and `ISL-TA-001-ar`. Current hybrid runs include the versioned local simulator extension recorded in provenance. Its interpretation stages and unchanged consent gates are described in the [bridge guide](../integrations/team_engine/README.md).
