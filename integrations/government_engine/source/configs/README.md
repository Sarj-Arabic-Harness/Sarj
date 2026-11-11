# Run configuration

[run.example.json](run.example.json) shows proposed settings for future independent model runs. Its model identifiers and revision are placeholders, and the local software-pilot command does not consume this configuration.

Run the prepared Islamic and commercial development cases with `python3 scripts/run_software_pilot.py`. That command uses no LLM and writes local traces and evaluation-test results under `runs/software-pilot-<timestamp>/`. It does not establish model performance or human approval.

| Field | Why it is needed |
| --- | --- |
| `schema_version` | Identifies the run-configuration draft. |
| `dataset_revision` | Exact repository commit to resolve tasks, sources and contracts. Replace the placeholder before running. |
| `domains`, `tracks`, `split` | Defines the evaluation population. The two executable fixtures use `dev`; `unassigned` identifies unfinished specifications. |
| `trials_per_task` | Number of independent, reset trials; report all trials, not the best. |
| `agent` | Model/adapter versions and generation settings, with public prompt identity. |
| `seed` | Harness seed; record actual stochastic settings and limits to reproducibility. |
| `budgets` | Uses task-declared limits. Any override must be explicit and reported. |
| `infrastructure_retries` | Additional attempts for infrastructure errors only; never retry an agent failure to improve a score. |
| `output_dir` | Location for records and metrics; generated contents are ignored by Git. |

Keep credentials outside configuration and Git. The live user interpreter reads `OPENAI_API_KEY` from the process environment and defaults to `gpt-5.4-mini-2026-03-17`. Select another model with `--model` in the Arabic test runner. Record the requested/returned model identity, prompt/schema versions, settings, usage and review status in each run; keep automated judges separate.

User simulation is selected per task: omitted/`none` without `ask_user`, `scripted` for explicit offline regressions, or `hybrid` for natural questions. Scheduled user events alone need no interpreter. The two current tasks stay `hybrid` because clarification and consent are part of their evaluation. The run example remains a proposed agent-run configuration, not the live interpreter's configuration loader.

The configuration is `0.5-draft`. Record actual agent usage and its cost basis in run outputs, not budget estimates in tasks. Keep simulator/judge/tool charges separate. Fix model settings and trial counts across matched MSA/dialect tasks; report per-domain, per-dialect results only for completed pairs. Both executable examples are MSA baselines without dialect counterparts, so Robustness remains unmeasured. Their hybrid user interpreter and Quality/semantic checks still need independent human review before model comparison. Education and healthcare retain their separate construction status; consult each domain before five-axis reporting. Government has its own executable profiles and pending semantic/Quality review, documented in its task catalog.

[government-workspace-requirements.txt](government-workspace-requirements.txt) pins the government workspace, source-extraction and Playwright dependencies. Install it with `python -m pip install -r configs/government-workspace-requirements.txt`. PDF corpus rebuilds also require system `pdftotext`; browser replay requires system Chromium at `/usr/bin/chromium` or the executable specified by `SARJ_CHROMIUM_PATH`. Each browser pilot records the actual Chromium/Playwright versions. See the [current government task catalog](../docs/government/tasks.md) and [interactive runtime](../domains/government/shared/README.md) for implemented profiles and review status.

[government-environment.example.json](government-environment.example.json) documents custom source/provider hosts, variable names and system requirements. It contains no credentials and does not apply cloud settings. See the [government resource/environment guide](../docs/government/resources_and_environment.md) for the distinction between retained source URLs, local execution and externally configured credentials.
