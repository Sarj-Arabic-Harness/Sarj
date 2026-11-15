# Portable 100-task pilot

The pilot keeps the selected 20 Arabic tasks from each domain. One shared
experiment runner and lifecycle handle model requests, tool observations, user
replies, recording, and evaluation. Domain adapters preserve their original
tools, state, consent rules, limits, and graders.

The runner can run on a laptop, a CPU notebook, or a server. A GPU machine only
needs to host the open model's inference endpoint. OpenAI models use the same
runner through the API adapter. Colab is a test host, not a runtime dependency.

The latest local verification is recorded in
[PORTABLE_VALIDATION.md](PORTABLE_VALIDATION.md).

## What is included

| Selected cases | Adapter | Preparation |
| --- | --- | --- |
| 10 original Islamic/commercial | `pilot_native` | Pinned source files included |
| 30 curated Islamic/commercial | `pilot_curation` | Pinned task packages included |
| 20 government | `pilot_government` | Source files included; document/browser dependencies required |
| 20 education + 20 healthcare | `pilot_data` | Verified release bundle; prepare the selected subset once |

The fixed list of 100 task IDs is in `configs/pilot100/selection.json`. It records task
IDs, source revisions and hashes, domain, type, ability coverage, and existing
review status. Selecting a task does not change its content-review status.
The government adapter follows updated main's engine and session handling.
Its source revision is recorded separately; one selected task, GOV-TA-MA-005-ar,
now explicitly states the integer/date formats required for its artifact.

## Install and check locally

Use Python 3.11 or newer. With `uv` installed:

```sh
uv sync --frozen --extra pilot-files
.venv/bin/python scripts/prepare_offline_deps.py
.venv/bin/python -m playwright install chromium
.venv/bin/python scripts/pilot.py list
.venv/bin/python scripts/pilot.py doctor
.venv/bin/python scripts/test_portable.py
```

On a fresh Linux host, Playwright may also need system libraries; use its
`install --with-deps chromium` command when permitted. An existing compatible
Chromium binary can be selected with `SARJ_CHROMIUM_PATH`.

`list` works without private data. `doctor` performs offline checks and prints
every blocker. It does not contact a model. A blocked full pilot stays blocked;
the CLI never silently omits unavailable tasks.

For the 40 education/healthcare cases, follow
[PILOT_SOURCE_DATA.md](PILOT_SOURCE_DATA.md). Install the matching release bundle and prepare the subset:

```sh
.venv/bin/python scripts/setup_agent500.py --bundle /path/to/sarj-agent500-ar-data-v1.tar.gz
.venv/bin/python scripts/prepare_pilot_data.py --prepare
.venv/bin/python scripts/pilot.py doctor
```

## Run software controls first

```sh
# Verify all selected source-backed controls as well as runner unit tests:
.venv/bin/python scripts/test_portable.py --full-pilot

# All 100 through the shared runner, including OpenTelemetry:
.venv/bin/python scripts/pilot.py control --output runs/pilot-controls-100
.venv/bin/python scripts/audit_pilot_run.py runs/pilot-controls-100 --output runs/pilot-controls-100-audit.json
```

Controls use authored actions and scripted users. Education/healthcare use the
existing positive engineering control. These runs check software integration,
not model performance or semantic approval. Existing human-review requirements
remain pending. The offline audit checks all 100 saved attempts, evaluation
consistency, retained files and telemetry correlation; it rejects missing or
altered evidence. It does not turn pending human checks into passes.

## Connect a model

Set credentials in the runner's environment, never in JSON or a saved notebook.
`SARJ_USER_MODEL` is an explicit Inspect provider/model identifier for the
lightweight interpreter. The simulator retains its fixed facts and consent
rules; model interpretation does not invent user facts or approvals.

For OpenAI:

```sh
# Set OPENAI_API_KEY securely in your environment.
export SARJ_MODEL='openai/your-model-id'
export SARJ_USER_MODEL='openai/your-interpreter-model-id'
.venv/bin/python scripts/pilot.py run --config configs/pilot100/openai.json --output runs/pilot-openai-01
```

For an existing vLLM server:

```sh
export SARJ_MODEL='vllm/your-served-model-name'
export SARJ_BASE_URL='http://127.0.0.1:8000/v1'
# Set VLLM_API_KEY if the server requires authentication.
export SARJ_USER_MODEL='openai/your-interpreter-model-id'
# Set OPENAI_API_KEY separately for an OpenAI interpreter.
.venv/bin/python scripts/pilot.py run --config configs/pilot100/vllm.json --output runs/pilot-vllm-01
```

The vLLM provider uses its own endpoint and `VLLM_API_KEY`; it does not reuse the
OpenAI credential. A remote server needs a reachable endpoint. Both supplied
configs use native function calling, so the vLLM server must support the chosen
model's tool-call format and parser. The runner does not start or optimize the
model server. Use a context window adequate for complete task histories; the
runner does not silently shorten histories or relax authored task limits.

For an explicit first-task check, add `--task TASK_ID`. Domain filtering uses
`--domain islamic` (or another selected domain). Filters are recorded in the
resolved configuration. The default model run targets all 100 selected tasks.

## Records and interruption

The output contains `experiment.json`, task/trial/attempt folders, `record.json`,
`evaluation.json`, review forms, `progress.json`, `summary.json`, and a flat CSV.
Model receipts preserve Inspect SDK inputs/outputs and provider call records
with headers removed; they are not a capture of exact HTTP bytes. Interpreter
calls are recorded separately. The task record preserves tool effects,
delivered user replies, and termination.
Private state and grader references stay out of model inputs.

```sh
.venv/bin/python scripts/pilot.py run --config configs/pilot100/openai.json --output runs/pilot-openai-01 --resume
```

Resume verifies the configuration, source files, task data, and completed
attempt hashes. It skips retained attempts and continues untouched tasks. An
interrupted attempt remains unscored; it is not silently replayed because a
tool might already have changed state. Changed code or settings require a new
output folder. There are no automatic infrastructure retries in these configs.

## OpenTelemetry for the pilot

The three pilot configs enable local OpenTelemetry recording. No monitoring
account or separate server is required. Each executed task attempt has its own
trace, with child operations for agent decisions, tool execution, user
interaction, and evaluation. Operations that a task never performs do not
appear. Engineering controls remain labelled as controls; their decisions are
not counted as model inference.

A fresh telemetry folder is created for each invocation, including resume:

```text
<run-output>/telemetry/<invocation-id>/
  spans.jsonl    Finished operations, identifiers, timing, and safe metadata
  metrics.json   Aggregate SDK counters and measurements
  status.json    Recording/export status and sanitized diagnostics
```

Trace IDs connect the telemetry to the original attempt and delivery records.
Use the existing `record.json`, `evaluation.json`, inference receipts, and saved
artifacts to audit what actually happened. Telemetry does not grade answers or
replace those records. Missing token or cost measurements stay unknown.

By default, traces contain no prompts, user replies, tool arguments/results,
private state, hidden checks, credentials, or raw exception text. They contain
identifiers, model/tool names, timings, counts, and status. Timings around domain
operations measure the runner's observed duration, which may include a worker
process; they are not separate traces from inside the model server or worker.
Telemetry export failures are reported separately and must not change a task's
actions or evaluation.

Span files are flushed as operations finish; aggregate metrics are saved when
the invocation closes. Model-call, token and cost counters describe the evaluated
agent. The user-interaction span measures the whole simulator dispatch; separate
interpreter usage remains in the original run record. A normal tool-dispatch span
means the runner returned from the call, not that the domain accepted its action:
check the saved tool result for domain errors or refusals.

For an optional trace dashboard, run a compatible OpenTelemetry collector and
add its **full OTLP/HTTP traces endpoint** to a copied pilot config:

```json
"telemetry": {
  "enabled": true,
  "service_name": "sarj-runner",
  "otlp_endpoint": "http://127.0.0.1:4318/v1/traces"
}
```

Local files are still retained. Metrics remain local in this first integration.
The collector must be reachable from the runner; `127.0.0.1` refers to the
runner's own machine, including when it is in Colab. This option does not start
a collector or deploy a dashboard. Do not put credentials in endpoint URLs or
configs. To disable telemetry, set `"enabled": false` in a copied config before
starting a new run; resume requires the original configuration.

## Transfer once, then use the same commands

```sh
.venv/bin/python scripts/export_pilot.py --output /path/to/sarj-portable-pilot.zip
```

The export contains the current local working files, pinned native source
dependencies, and verified selected source data when present. It excludes Git
history, environments, credentials, old run archives, and model outputs. A
manifest records file hashes and any missing-data blocker. A complete prepared export includes the selected source data, so a second
bundle upload is unnecessary on the execution host. An export made without
those assets reports that blocker and cannot run all 100 tasks.

Upload/extract the archive once, or copy the folder through your usual file
transfer. Then install dependencies once and use the CLI throughout the
session. `notebooks/pilot100.ipynb` is a thin example of these same commands; no
separate notebook runner or per-stage patch ZIPs are needed.

### Complete notebook workflow

Use the supplied notebook with `sarj-portable-pilot-complete.zip`. Upload that
ZIP once into `/content` in Colab and select **Run all**. Keep `RUN_MODELS=False`
for the first run. The notebook verifies every file, extracts into a directory
named using the archive hash, installs the frozen environment and Chromium,
verifies data readiness, runs the full software suite, and executes/audits all
100 reference controls. It will not reuse an older differently packaged project.

Every command streams its output and saves a log under `runs/notebook/logs/`.
The export includes the byte-verified public `o200k_base` vocabulary needed by
Inspect's token-counting fallback, including its mock provider. Setup copies it
into the dedicated environment cache and verifies that loading it needs no
network. The standalone software-test and run commands prepare that same cache.
Readiness, software or control errors stop the notebook. Successful checks are
reused only for identical exported source files and unchanged saved check evidence.
The full-suite report includes test tracebacks, not only test names.

After offline validation, set `PROVIDER`, `MODEL`, `USER_MODEL`, and (for vLLM)
`BASE_URL` in the first cell. Set `RUN_MODELS=True` and Run all again. Credentials
come from the environment, Colab Secrets, or a private input prompt. The pilot
configs retain native tool calling and the original task limits. External model
availability, credentials, context capacity and endpoint compatibility still
need a live provider; software controls are not model scores.

`RUN_LABEL` selects the model run directory. With `RESUME_MODELS=True`, rerunning
the notebook continues untouched tasks and preserves existing attempts. Use a
new label for changed model/configuration or a new experiment. A nonzero model-run
exit stays visible but does not prevent the results cell from archiving partial
evidence. The final cell summarizes results and downloads one ZIP with the
selected run, telemetry and notebook diagnostics. It excludes source caches and
does not use the reference-only audit to grade model answers. Run that final cell
before disconnecting, including after an interruption.

The notebook helper is `scripts/notebook_support.py`. It handles logging,
validation checkpoints and result packaging only; all task execution continues
through `scripts/pilot.py` and the shared lifecycle. Offline controls and tests
are safe to run without model credentials. The delivered export's separate
validation receipt records the archive checksum and checks actually performed.

No commit, push, deployment, or paid model run is part of these setup steps.
