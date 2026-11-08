# Government resources, fictional cases and execution environment

The task catalog is the entry point for reviewers. Each task links the actual request, complete sources, tool contracts, private expected outcome, evaluation protocol and selected API evidence. The [machine-readable resource inventory](completion_resources.json) maps every current task to its original files and fictional inputs. It is an integrity/inventory audit, not human verification of the rules.

## Where everything is saved

| Material | Repository location | What it means |
|---|---|---|
| Current task registration | `domains/government/scenarios/manifest.json` | One entry per task. Arabic/English tool conditions do not create extra tasks. |
| Request, limits and evaluation contract | `domains/government/scenarios/<task>/task.json` | Contains public and private fields. The model receives the public projection, never this entire file. |
| Initial state | `<task>/db.json` | Local starting state, reset for each episode. It is not a connection to a government database. |
| Official URLs and capture provenance | `<task>/source_manifest.json`, `source_notes.json`, and original metadata in `full_sources.json`; older packages also use source registers | Source URL, retained path, capture information and extraction limitations. A capture date is not a rule's effective date. |
| Official original bytes | `<task>/evidence/`, `domains/government/resources/batch*/`, `domains/government/sources/evidence/`, or another explicitly referenced retained path | Actual HTML, PDF, workbook, image or other published source. Some tasks intentionally reuse originals instead of copying them again. Follow the manifest, not a guessed filename. |
| Complete readable source representation | `<task>/full_sources.json` and `documents/` | Complete captured document text with mechanical page/line addresses. Extraction/OCR limitations are recorded. The model chooses the passage and the claim it supports. |
| Original/derived integrity | `<task>/source_lock.json`, source hashes and trusted corpus bindings | Detect changed bytes or replaced text. Hash matching establishes consistency, not legal correctness or permission to redistribute. |
| Fictional facts | `<task>/case_fixture.json`; for file-based cases, `<task>/case_files.json` and `case_files/` | Explicitly labelled authored test inputs, permitted by the project owner. Separate from official evidence. |
| Tool contracts | `<task>/tools.json`, `tools.ar.json`, `conditions.json`, or shared workspace tool catalogs | English/Arabic descriptions and error wording. Names, argument schemas, source content, case facts and grading are fixed across the two conditions. |
| Expected outcome and grading | `reference.json`, `reference_answer.md`, `reference_bundle.json`, `expected_results.json`, `checks.py`, `evaluation_protocol.md` | Private author/reviewer material. A reference answer is not an API answer and is not sent to the evaluated model. |
| Actual model output | `runs/<experiment>/.../final_answer.md`, `answer_and_artifacts.md`, and `artifacts/` | What the model actually said and saved, including incomplete or wrong artifacts. |
| Exact API exchanges | The same episode's `api_calls/`, `attempts.json`, `api_walkthrough.md`, `record.json` | Each native request/response, dispatched tool call, observation, event, error and termination. No secret values are needed for review. |
| Frozen experiment inputs | The episode's `inputs/` and `manifest.json` | Task, sources, code, tools and private evaluation files used in that experiment. Their inclusion in the archive does not mean they were all sent to the model. Check the native request to see the exact input. |
| Human review | The episode's `review.template.json`, evaluation file, and [review guide](human_review_guide.md) | Blank until a reviewer supplies judgments. An automatic pass never fills these in. |

The old domain-level `domains/government/tasks.json`, `db.json`, `tools.json` and `policy.md` are inherited, unregistered format examples. They are not among the 100 tasks and supply no government facts to them; current execution uses the scenario manifest.

The [package layout](package_layout.md) explains implementation boundaries. `runs/` belongs to the whole repository; government experiments are named and explicitly retained. Repeated input snapshots are provenance for different experiments, not additional current tasks or dead code.

## What is fictional, and what is authentic

Government rules, official forms and retained source content are authentic captures. We do not write a replacement government PDF when a site fails. Requests, output formats, controlled corrections and the benchmark's local execution environment are authored. Published worked examples remain published examples, rather than invented applicant records.

In tasks with fictional applicants, companies, ledgers or inventories, the supplied facts are labelled as fictional. Examples include a fictional taxpayer ledger, invented contact details for an unsigned form draft, and a received draft deliberately containing an error for the model to repair. These are evaluation inputs, not genuine identity documents or government approvals. Task 21's inventory even names PDFs that are **not supplied**: those names are claims in the fictional inventory, and the task explicitly says so.

A populated official form uses the retained blank original plus the supplied case facts. The model saves a local draft; signatures, stamps, government-only fields and unsupported declarations must remain unfilled as the task requires. PDF placement, field values and original preservation have automatic checks, but visual readability and substantive correctness still need review. A browser-form task edits an isolated replay of retained HTML; it does not send an application to the real portal.

## Where environment URLs and API keys live

The live network allowlist and secret values live in **Codex cloud environment settings**, outside Git. The runtime exposes a policy snapshot at `/etc/codex/network-policy.json`; this machine-specific file is not the benchmark's source catalog. Allowed hostnames grant connection permission only. They do not download a PDF, prove a site is reachable, make a source current, or give the evaluated model a web tool.

The new [environment example](../../configs/government-environment.example.json) records the observed custom host list, variable names, example nonsecret values and dependencies. It contains no API keys and is documentation, not an automatically applied cloud configuration. A collaborator must configure their own environment. Source hostnames are needed for acquisition/refresh; normal frozen-source task execution reads retained files locally. Hosted pilots additionally require the chosen model-provider endpoint and credentials.

- `SARJ_BEDROCK_API_KEY`: secret, needed only for hosted Bedrock inference.
- `SARJ_AWS_REGION` and `SARJ_BEDROCK_MODEL_ID`: provider settings; experiments pin and record them explicitly.
- `SARJ_OPENAI_API_KEY`: optional secret for OpenAI inference.
- `SARJ_CHROMIUM_PATH`: optional local browser executable override.

The native team simulator has its own separately documented credentials/settings. Government's current tasks do not use a model-driven user simulator: authored updates and finite clarification replies are local task mechanics. Do not conflate those settings with the evaluated-model key.

[government-workspace-requirements.txt](../../configs/government-workspace-requirements.txt) pins Python dependencies. Chromium is needed for retained browser execution; Poppler and sometimes Tesseract are needed when rebuilding source text/layout. Installed packages and binaries are part of an environment, not Git-tracked task data. Current retained sources do not require recapturing or OCR on every run.

## What happens during a task

```mermaid
flowchart LR
    P[Public Arabic request and tool contract] --> M[Evaluated model API]
    M --> C[Validated tool call]
    C --> R[Isolated local task runtime]
    R --> S[Retained official documents]
    R --> F[Labelled fictional case inputs]
    R --> W[Local draft files and state]
    R --> O[Actual observation]
    O --> M
    M --> A[Final answer and saved artifacts]
    A --> E[Automatic replay and file checks]
    E --> H[Human source and semantic review]
```

Only registered tools can execute. Declaring a source does not prove the model used it: the trace and citation-observation checks establish what it actually read. Its pretrained knowledge cannot be erased; source-support review must reject unsupported claims. Tool access is bounded by the runtime, while semantic grounding is assessed from the result and evidence.

Memory is task-dependent. Most episodes retain conversation history and local state. Five current tasks explicitly test a fresh-session handoff: the next session must recover information from retained local files. This is not a claim of long-term personal memory or a live cross-agency database. The future main-branch adapter must preserve that reset behavior.

## What the different tests establish

| Check | Execution | What it can establish | What it cannot establish |
|---|---|---|---|
| Construction validation | Schemas, registrations, links, check definitions | Packages are structurally connected and internally valid | Government procedure correctness |
| Resource/condition audit | Rehash originals and verify full corpora, matched interfaces and case provenance | The declared files exist and match; AR/EN conditions have the same executable contract | Human Arabic equivalence, source rights or current applicability |
| Unit/regression tests | Real local handlers with controlled inputs, including deliberately wrong cases | Isolation, allowed tools, corrections, reset, citations, actual file exports, replay, graders and failure behavior | A model's ability to solve a task |
| Authored positive/negative controls | Known control actions through the real runtime; sometimes mocked native API responses | At least one executable solution path, and rejection of named mistakes | Independent answer validation or hosted-model scores |
| Live API pilot | Actual provider responses and model-chosen tools | Whether that model completes the episode and what it produces under recorded budgets | Task validity merely because the model passes or fails |
| Human review | Original sources, case facts, every required output stage, evidence and rubric | Meaning, completeness, source entailment, Arabic clarity, visual form quality and applicability | Automatically supplied by the above checks |

The final [completion audit](completion_audit.md) reports the checks actually run and their results. Historical reports preserve failures, corrections and reruns. A model's ordinary failure is not retried until it passes; infrastructure recoveries are bounded and recorded. Automated citation validity checks an observed address, not whether that passage entails the claim.
