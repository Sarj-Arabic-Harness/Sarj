# Run configuration

[run.example.json](run.example.json) shows the proposed settings for selecting tasks and identifying a run. It is a configuration example; there is no runner command yet.

| Field | Why it is needed |
| --- | --- |
| `schema_version` | Identifies the run-configuration draft. |
| `dataset_revision` | Exact repository commit to resolve tasks, sources and contracts. Replace the placeholder before running. |
| `domains`, `tracks`, `split` | Defines the evaluation population. `unassigned` is for fixture development only. |
| `trials_per_task` | Number of independent, reset trials; report all trials, not the best. |
| `agent` | Model/adapter versions and generation settings, with public prompt identity. |
| `seed` | Harness seed; record actual stochastic settings and limits to reproducibility. |
| `budgets` | Uses task-declared limits. Any override must be explicit and reported. |
| `infrastructure_retries` | Additional attempts for infrastructure errors only; never retry an agent failure to improve a score. |
| `output_dir` | Location for records and metrics; generated contents are ignored by Git. |

Keep credentials outside configuration and Git. When simulator or automated judge models are introduced, record their exact versions, prompts, settings and validated grading policy too.

The configuration is `0.5-draft`. Record actual agent usage and its cost basis in run outputs, not budget estimates in tasks. Keep simulator/judge/tool charges separate. Fix model settings and trial counts across matched MSA/dialect tasks; report per-domain, per-dialect results only for completed pairs. The commercial example is currently an MSA baseline without dialect counterparts, so Robustness remains unmeasured. Legacy `0.4-draft` tasks need explicit axis annotations before five-axis reporting.
