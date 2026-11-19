# Government: 100 tasks in the shared runner

This opt-in development pack brings the government branch's **100 underlying
Arabic tasks** into the existing Sarj lifecycle and Inspect model adapters. It
has two conditions: Arabic tool documentation (`tools-ar`) and English tool
documentation (`tools-en`). Requests and expected answers stay Arabic. Conditions,
trials and older versions are not additional independent tasks.

The existing 500-case education/healthcare default and ten native team workflows
retain their own selections. The older five-task `government-development` pack
overlaps this cohort and remains available for historical reproduction. Do not
add five to 100. The project owner has confirmed completion of human review;
see the [dated confirmation](../reports/government-integration/human-review.md).
Frozen intake and run records retain their recorded verification-time statuses;
per-run scoring uses the corresponding individual review forms.
Tasks 1–10 retain `split: dev`; 11–100 retain `split: unassigned`. This integration
does not allocate a train/test split or claim held-out evaluation.

## Install and select

Use a Git clone of this integration revision, with Python 3.11 or later:

```sh
uv sync --locked --extra government
uv run --extra government python scripts/sarj.py tasks --config configs/native/government100/tools-ar.json
uv run --extra government python scripts/sarj.py benchmark validate --intake benchmark_intake/submissions/government-100/intake.json
```

Browser tasks require Chromium. On Debian/Ubuntu install the system `chromium`
package; the default executable is `/usr/bin/chromium`. If already installed
elsewhere, set `SARJ_CHROMIUM_PATH` to its absolute executable path. The extra
installs the pinned Python PDF, workbook, HTML and Playwright dependencies.
No government website credentials or clinical source caches are needed for this
pack. Installation/model download may require internet; retained task execution
does not fetch government sites.

## Evaluate a local model

First run your chosen model in a tool-capable inference server that supports
OpenAI-compatible chat completions (for example, vLLM). Configure that server's
model-specific chat template and tool-call parser according to its own docs.
Sarj connects to an existing server; it does not download weights or start one.
Use the **exact model identifier served by your server**:

```sh
uv run --extra government python scripts/sarj.py run \
  --config configs/native/government100/tools-ar.json \
  --model vllm/YOUR_SERVED_MODEL_ID \
  --base-url http://127.0.0.1:8000/v1 \
  --task GOV-GI-LB-001-ar \
  --output runs/my-government-tools-ar
```

Use `VLLM_API_KEY` in the process environment if the server requires a key.
For the other condition change the config to `tools-en.json` and choose a fresh
output directory. Omit `--task` to select all 100; start with one before spending
compute on the full cohort. Models without native function support can use a
copy of this config with `agent.action_interface: json`; record that as a
different interface condition, and use the same interface for both languages.

The supplied configs set an 8,192 output-token provider limit, temperature zero,
180-second request timeout, one trial and no infrastructure retry. Task-specific
action, character and wall-clock limits remain unchanged. Ensure the model's
context capacity can accommodate the task and its accumulated observations.
Choose and record any provider-limit changes before comparing models. The two
tool-language configs otherwise match, including the Arabic controller prompt.

The shared controller prompt and native-function `arguments` wrapper differ
from the government branch's earlier direct Responses/Bedrock pilot adapters.
These are a declared new execution condition. Keep historical pilot results
separate; identical task data alone does not make two adapter experiments equal.

## What happens to internet access, tools and memory?

```mermaid
flowchart TD
    M[Local model server or hosted model API] <--> A[Existing Inspect adapter]
    A <--> L[Shared Sarj lifecycle]
    L <--> W[Isolated government worker]
    W <--> S[Retained official documents and local browser pages]
    W <--> F[Per-trial workspace, drafts and PDF files]
    W --> E[Actual traces and exported files]
    E --> G[Native task checks and pending human review]
```

The model receives public request/policy, offered tool schemas and actual delivered
observations. Its tool call is a request to Sarj; Sarj dispatches only the task's
registered tool. Sources and filenames are not an invitation to fetch arbitrary
URLs. No private reference answer, rubric or future scripted reply is sent as
model input. A model can still rely on learned knowledge; the evidence checks
require observed task sources, and human review assesses unsupported claims.
This interface does not give the model an unregistered browser or shell.

Document tools read retained full-source corpora. The model selects the document
and evidence range; citations are checked against what it actually observed.
Browser tasks use real Chromium with local request interception: registered URLs
return hash-checked retained bytes, and unregistered resources and submissions
are blocked. Selected form tasks also retain their required CSS. This evaluates
navigation and draft preparation on captured material, not a live ministry login,
payment or application submission. Website outages cannot alter an ordinary run.

Each trial starts with its own state and workspace. Scripted corrections and
finite case-clarification tools preserve the authored task rules; there is no
second paid user-interpreter model for government tasks. In tasks with an explicit
session handoff, Sarj clears the model conversation and supplies only the new
request plus the fixed public contract. Saved workspace files persist, and the
model must read them to recover information. Budgets and audit logs continue
across the handoff. External command agents without reset support fail closed.

## Where the materials and results live

Paths below are relative to the repository root.

| Material | Location / meaning |
| --- | --- |
| Source revision and every imported file hash | `integrations/government_engine/manifest.json` |
| Task numbers, originals, URLs, hashes and fictional-case inventory | `integrations/government_engine/resources.json` |
| Task packages | `integrations/government_engine/source/domains/government/scenarios/` |
| Request, limits, environment references and checks | Each package's `task.json` |
| Original PDFs, pages, workbooks and images | The `original.path` entries in the resource index, relative to `integrations/government_engine/source/` |
| Extraction and provenance | Each package's `full_sources.json`, `source_notes.json` and, where present, source manifest/lock |
| Tool definitions and handlers | Package condition files and the pinned shared government implementation |
| Fictional applicant inputs | Explicitly labelled `case_fixture.json` / `case_files.json` and declared files where present |
| Gold artifacts and evaluation guidance | Package `reference_answer.md`, `reference_bundle.json` where present, and `evaluation_protocol.md` |
| Shared runner results | Your `--output` directory: task `record.json`, `evaluation.json`, review templates and run summaries |
| Actual workspace artifacts | `runs/government-artifacts/<artifact_episode>/artifacts/` |
| Handoff proof | Same episode's `shared_contexts.json`, containing actual normalized Inspect inputs at session boundaries |

The [resource index](../integrations/government_engine/resources.json) inventories
192 original paths (190 distinct SHA-256 values), including 57 PDFs and 122 HTML
files. Twenty-four tasks use declared fictional applicant/case facts. Those facts
are not official government materials. Task 59 additionally uses three actual
prior model-output files as a draft to audit, with their original provenance.
See the [source dossier](../benchmark_intake/submissions/government-100/source_terms.md).

Cloud-network allowlists and API keys live in environment configuration, not in
the benchmark. The meaningful task source URLs and captured bytes **are** saved
in Git. No cloud allowlist is needed to serve the retained documents locally.
Keep provider secrets outside Git.

The retained [native environment example](../integrations/government_engine/source/configs/government-environment.example.json)
also documents the acquisition host list, dependencies and historical native
pilot variable names, with no secret values. It is documentation, not an applied
cloud configuration. Shared Inspect runs use their chosen provider's credential
settings; the old native pilot variable names do not automatically configure it.

For historical compatibility, the shared record's `team_record` field holds the
complete native **government** trace. `agent.inference_calls` contains normalized
Inspect request messages/tool definitions, returned text/tool calls, timing and
reported usage. These are not claimed to be raw provider HTTP packets. The source
native record and actual artifact files are retained together; graders never
regenerate missing outputs. Preserve both your output directory and the referenced
`runs/government-artifacts/<artifact_episode>` directories for later review or
regrading. On another checkout restore them under the same relative paths.

New `runs/` outputs follow the main branch's ignored-results convention. The
original government pilots remain at the immutable
[government source revision](https://github.com/Sarj-Arabic-Harness/Sarj/tree/34a6f25985af66866f0b149e1a8eff55c12c41da/runs).
No historical result is upgraded into a new integrated-model result.

## Validate, inspect and review

```sh
uv run --extra government python -m unittest discover -s tests -p 'test_government_integration.py' -v
uv run --extra government python scripts/sarj.py benchmark verify \
  --intake benchmark_intake/submissions/government-100/intake.json \
  --output runs/my-government-verification
```

Verification runs 100 positive and 100 negative authored controls for **each**
tool condition: 400 engineering trials, no evaluated-model calls. Positives must
pass all required automatic checks while semantics can stay pending. Negatives
must fail their named evidence-integrity check. The receipt binds the selected
sources, code, task definitions, traces and grades. It is not a model score or
human approval. The generated author inspection contains private grading
information; do not supply it to an evaluated model.

The focused tests also exercise the actual Inspect SDK against a loopback HTTP
server that returns authored actions. This checks request serialization,
function dispatch, usage accounting and conversation reset; it does not evaluate
real local model weights. The declared session-check extension is explained in
the [implementation guide](../integrations/government_engine/README.md).

Review source fidelity/applicability, task validity, tool-language equivalence,
citation support, response correctness and artifact appearance using the native
review templates and package protocols. Do not fill human-review fields from a
passing control. The owner's completed project review is recorded in the
[human-review confirmation](../reports/government-integration/human-review.md).
An opt-in catalog registration can follow the normal
[intake workflow](BENCHMARK_ADDING.md); direct configs above require no catalog
registration. Neither route changes the active 500-case default.
