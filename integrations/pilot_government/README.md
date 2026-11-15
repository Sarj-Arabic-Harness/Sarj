# Selected government tasks

This plugin registers `sarj-pilot-government-ar`: the exact 20 government task IDs
selected for the 100-task Arabic pilot. It uses the current main government
implementation with Arabic tool descriptions and error messages. The source
revision is `34a6f25985af66866f0b149e1a8eff55c12c41da`.

`source_manifest.json` pins the selection and the main government source manifest.
There is no separate pilot copy of the government tools, source documents or
evaluator. `integrations/government_engine/source/` contains the byte-preserved
upstream import; `integrations/government_engine/manifest.json` verifies its
complete file inventory and SHA-256 hashes. The worker loads these files directly,
so cloning Git history is unnecessary and the same code works after export.

The selected IDs have not changed. Updated main clarifies `GOV-TA-MA-005-ar`:
`dates.json` must use an integer `cycle_year` and ISO date strings. The selection
records that revision and keeps the existing review statuses. Software migration
does not constitute human approval.

`bridge.py` filters the current backend to the selected tasks, checks dependencies,
and retains actual exported files. The native tool handlers, task events,
reference controls and evaluation checks are the same ones used by main.
Catalog environment references receive the retained source prefix for host
validation; the isolated worker keeps the original task definitions.

Government clarification uses the authored domain tool where offered, rather
than an external simulated-user model or generic `ask_user` action. Browser tasks
use local retained pages through Chromium; the original browser runtime blocks
network submissions. PDF and workbook tasks create real local files.

Each task receives a fresh state and an artifact episode under
`runs/government-artifacts/`. `retain_artifacts` copies the actual exported bytes
into the experiment's `artifacts/` directory and records their hashes. The original
`native_record.json` and hash-verified `shared_contexts.json` are copied into
`native_evidence/`, including episodes without generated user files. It never
re-executes tools. Native grading reads the original episode; restore the copied
evidence at the episode root and generated files in its `artifacts/` subdirectory
when restoring an episode for regrade.

The two selected handoff tasks preserve external files and start a fresh model
conversation. The shared lifecycle uses `model_context_epoch()` and
`reset_context()`, then retains actual model requests through
`retain_agent_evidence()`. Main's `government-shared-session-evidence-v1` checker
verifies history isolation, stage ordering and recovery from saved files. There
is no pilot-only replacement checker. Reference controls are labelled software
evidence; real-model checks require actual model inputs.

Install the pinned government dependencies and Playwright Chromium, or set
`SARJ_CHROMIUM_PATH`. Dependency validation happens before model inference.
`controls.run_controls(root, output, task_ids=None)` runs authored positive and
skipped-work negative controls with no paid calls and no human review claims.
