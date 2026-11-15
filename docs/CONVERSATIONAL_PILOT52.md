# Conversational Sarj follow-up: 52 tasks

This is a separate experiment version of the 12 November pilot. It changes the
user simulation to a shared conversational model with task-specific private user
scenarios, delivers natural replies as actual user messages, and applies a
uniform 16,000-token agent output cap. The previous 100-task run stays the baseline.

The design follows the conversational pattern studied in tau-bench, tau2-bench
and ToolSandbox: shared behavioral instructions, a private task-specific user
scenario, visible dialogue history, and natural user utterances. The simulator
does not receive full task state, reference answers or hidden evaluator checks.
Education and healthcare additionally use explicit user-side fact-sharing and
approval tools. Their receipts bind a decision to the current proposal; natural
text alone cannot grant an action permission.

## Cohort

| Domain | Tasks | Selection |
| --- | ---: | --- |
| Islamic | 12 | All 12 prior simulator interruptions |
| Commercial | 10 | All 10 prior simulator interruptions |
| Government | 10 | Six output-cap failures, one PDF-placement failure, and three varied cases |
| Education | 10 | Five ES2 and five ET6; five normal and five recovery profiles |
| Healthcare | 10 | Four HC1, three HC2, three HC3; five recovery, four normal, one correction |
| Total | 52 | All 22 simulator interruptions retained |

The [selection file](../configs/pilot52/selection.json) contains every ID, original
source metadata, and the reason for inclusion. Keeping all 22 interruptions needs
12 Islamic slots. The two other commercial failures (`COM-GI-028-ar` and
`COM-TA-002-ar`) do not fit the ten commercial slots; they are optional legacy
diagnostics outside this approved cohort.

Government's source-controlled stages/events remain intact. The interactive
Islamic/commercial, education, and healthcare tasks use the new conversational
path. A generated user reply does not itself prove valid consent or semantic
success; source effects and required review remain part of the evaluation.

## Run in Colab

Open `notebooks/pilot52.ipynb`, upload `sarj-conversational-pilot52.zip`, and Run all.
The default `RUN_MODELS=False` installs the frozen dependencies, verifies source
data, runs the baseline and new software tests, and runs/audits 52 authored
controls. This stage needs no model API key.

Then set `RUN_MODELS=True`. The defaults are `openai/gpt-6.1-sol` for the evaluated
agent and `openai/gpt-5.4-mini-2026-03-17` for the simulated user. Credentials are
read from the environment, Colab Secrets, or private input; notebook outputs do
not print them. Five separate live smoke tasks run before the full 52. The first
complete enabled run therefore makes 57 evaluated-model task attempts, plus user
simulator calls. Completed smoke attempts are reused only with matching settings
and unchanged source/evidence. The smoke set is:

- `ISL-GI-004-ar`
- `COM-GI-003-ar`
- `GOV-TA-QA-002-ar`
- `SARJ-ES2-MD-5000012-ar`
- `SARJ-HC1-MAB-task7_1-ar`

The smoke gate requires complete retained records and model receipts, no
infrastructure/unscored attempts, correct trace joins, completed provider receipts, and exact generated replies delivered
as top-level user messages in the four interactive domains. A task can fail its benchmark
checks while its execution check passes; the report lists such failures and
never converts them to semantic passes. A missing conversational exchange makes
the smoke check inconclusive and blocks the full run.

## Run locally

Use Python 3.11 or newer. The same commands run on a CPU laptop, notebook, or
server; a GPU is needed only by a separately hosted local inference model.

```sh
uv sync --frozen --extra pilot-files
.venv/bin/python scripts/prepare_offline_deps.py
.venv/bin/python -m playwright install chromium
.venv/bin/python scripts/pilot52.py list
.venv/bin/python scripts/pilot52.py doctor
.venv/bin/python scripts/test_portable.py --full-pilot

.venv/bin/python scripts/pilot52.py control --output runs/controls52
.venv/bin/python scripts/pilot52.py audit runs/controls52 --kind control --output runs/controls52-audit.json
```

After configuring `OPENAI_API_KEY` securely in the environment:

```sh
.venv/bin/python scripts/pilot52.py smoke --output runs/smoke52
.venv/bin/python scripts/pilot52.py audit runs/smoke52 --kind smoke --output runs/smoke52-audit.json
.venv/bin/python scripts/pilot52.py run --output runs/sol52 --smoke-run runs/smoke52
```

`SARJ_MODEL` and `SARJ_USER_MODEL` override the explicit defaults. An alternative
config can be passed with `--config`. For a compatible vLLM server, use
`configs/pilot52/vllm.json`, set `SARJ_MODEL=vllm/<served-name>` and
`SARJ_BASE_URL`, and use `VLLM_API_KEY` separately from the OpenAI user-simulator
credential. No server is launched by the runner.

Explicit `--task` or `--domain` filters are recorded in the resolved config.
`--resume` continues untouched tasks and preserves failed/interrupted attempts.
Changed source/settings or a deliberate repeat require a new output directory.
Both the CLI and notebook require a matching five-task live smoke before `run`,
including runs filtered to a task or domain. Mock responses cannot satisfy this gate.

The optional legacy diagnostics use the old CLI and must name both tasks:

```sh
.venv/bin/python scripts/pilot.py run \
  --config configs/pilot52/legacy-diagnostics.json \
  --task COM-GI-028-ar --task COM-TA-002-ar \
  --output runs/optional-legacy-diagnostics
```

## Budgets, scoring, and evidence

All 52 evaluated-agent tasks use a 16,000-token output limit per request. This
deliberately differs from the previous 4,000-token policy; do not attribute every
improvement solely to the user simulator. Task step and wall-time limit values
remain authored limits. In this version the agent budget excludes waiting for
the conversational user, consistently across interactive domains. Records retain
real elapsed time, simulator time and the budget clock separately. Legacy control
timing stays unchanged. Simulator generation has a 2,048-token cap, a 60-second
request timeout, at most two attempts per generation, and at most four user-tool
rounds per reply. A retry does not replay committed business tools.

The pinned OpenAI transport explicitly disables automatic reasoning-summary
capability probing, preventing an extra unrecorded setup request. Provider
incomplete responses cannot execute partial actions or grant approvals.

This is a failure-enriched development cohort selected using earlier outcomes.
Compare the same task IDs and retain simulator/model/configuration versions,
rather than comparing its aggregate directly with the earlier 100-task pilot.
Pending human review remains pending. The implementation's validation report
must distinguish mocked/offline checks from any live API calls actually made.

Each run retains requests/responses, tool observations, actual user replies,
evaluation records, artifacts, completion hashes, and OpenTelemetry spans. The
notebook's last cell packages both smoke evidence and the selected model run in
one results ZIP. Run that cell after an interruption too. It excludes credentials
and source caches; saved task records may still contain private task data.
