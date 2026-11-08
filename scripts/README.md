# Local validation and pilot

For government task content and evaluation, start with the
[task catalog](../docs/government/tasks.md). Run
`python scripts/audit_government_tasks.py --check-index` to verify all ten source
packages, matched interfaces and generated navigation without model calls.

Validate the government expansion allocation with
`python scripts/plan_government_coverage.py --check`; use `--write` after an intentional
allocation/registry edit to refresh its generated tables. This checks construction
targets, deliverable bands, hash-bound seed classifications and navigation, not
government facts or model performance.

Run these from the repository root; only Python's standard library is needed.

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
python3 scripts/run_batch_software.py
```

| Command | What it establishes |
| --- | --- |
| `validate.py` | Authored JSON/JSONC, required fields, taxonomy, references, tool contracts, check/ability links, five-axis structure and folder READMEs are consistent. |
| `unittest` | Actual tools, reset/isolation, user simulation, event timing, evaluator behavior and negative cases behave as asserted. |
| [run_batch_software.py](run_batch_software.py) | All ten scenarios: 61 executed scripts and 16 explicit evaluator mutations. Verifies expected check results and saves evidence under `runs/batch-software-<timestamp>/`. |
| [run_software_pilot.py](run_software_pilot.py) | Retained original two-task regression exporter, with 11 authored conversations. |
| [run_government_software.py](run_government_software.py) | Eighteen authored Task 1 cases per Arabic/English tool condition (36 controls by default); actual DGCS captures, no model calls or human ratings. |
| [run_attestation_software.py](run_attestation_software.py) | Twelve authored Egyptian guide/correction cases per Arabic/English tool condition (24 checks); actual retained MFA source and local saved drafts, no model calls or human ratings. |
| [run_government_model.py](run_government_model.py) | Bounded agent API loop for all ten registered government tasks; defaults to Lebanese Task 1. Select Jordan Task 5 with `--task-id GOV-GI-JO-001-ar` Saudi Task 6 with `--task-id GOV-GI-SA-001-ar`, Amman Task 7 with `--task-id GOV-TA-JO-002-ar`, Morocco Task 8 with `--task-id GOV-GI-MA-001-ar`, Saudi recovery Task9 with `--task-id GOV-TA-SA-002-ar`, or Lebanese consular Task10 with `--task-id GOV-TA-LB-003-ar`. Requires explicit `--live --model MODEL_ID --tool-language ar` (or `en`). See the [Jordan API protocol](../docs/government/jordan_birth_api.md) and other task-specific protocols. |
| [export_government_walkthrough.py](export_government_walkthrough.py) | Render exact retained API inputs/outputs and delivered updates without rerunning inference. |
| [grade_attestation.py](grade_attestation.py) | Apply an actual completed human review to Egyptian Task2 using its exact source/code/condition snapshot. |
| [run_jordan_birth_software.py](run_jordan_birth_software.py) | Authored Arabic/English full-document inquiry controls, frozen source/code inputs and pending actual semantic review; no model calls. |
| [grade_jordan_birth.py](grade_jordan_birth.py) | Apply an identified human review to Jordan Task 5 only after exact input/condition/record integrity verification; rejects fixture or LLM labels as human reviews. |
| [run_saudi_vat_software.py](run_saudi_vat_software.py) | Authored Arabic/English Task 6 document and numerical-audit controls; no model calls or human ratings. |
| [grade_saudi_vat.py](grade_saudi_vat.py) | Bind a separately supplied human review to the exact Saudi Task 6 inputs, condition and record. |
| [run_amman_preparation_software.py](run_amman_preparation_software.py) | Twenty-five authored Task 7 control cases per tool language (50 condition cases); actual sources and saved files, no model calls or human scores. |
| [grade_amman_preparation.py](grade_amman_preparation.py) | Apply a separately completed human review only after exact frozen input, condition, record and actual exported packet verification. |
| [run_morocco_silence_software.py](run_morocco_silence_software.py) | Authored bilingual Task 8 controls for source-scoped municipal inquiry, real citation integrity and strict grading; no model calls or human scores. |
| [grade_morocco_silence.py](grade_morocco_silence.py) | Apply a separately completed human review only after exact frozen task/source/code, condition and record verification. |
| [run_restoration_recovery_software.py](run_restoration_recovery_software.py) | Fifty bilingual Task9 control cases with real local artifacts; no model calls or human ratings. |
| [grade_restoration_recovery.py](grade_restoration_recovery.py) | Exact frozen-input and actual-file verification before applying a separately completed human review. |
| [run_consular_birth_software.py](run_consular_birth_software.py) | 64 bilingual authored Task10 controls for two scope updates, actual drafts and all-stage evaluation; no model/human ratings. |
| [grade_consular_birth.py](grade_consular_birth.py) | Verify exact frozen inputs and every actual draft before applying a separately completed human review. |
| [grade_government.py](grade_government.py) | Apply a completed, digest-bound human review to saved task-1 evidence using the matching source/code version. |

The pilot saves a report, summary, exact source/input snapshots, and per-case public input, private run record, fixture annotations and grading results. It exits unsuccessfully if expected pass/fail checks differ or an unreviewed run receives a task score. Existing outputs are never overwritten.

The original ten scenarios are local development fixtures. The government packages separately use retained official sources and, for Egypt, an actual local guide store. The offline commands above make no model, network, payment or inquiry calls. Quality/semantic annotations are known software-test labels, not human validation. Without those labels the generated results stay `pending_review`.

Construction validation is not a full JSON Schema implementation or evidence of semantic task quality. Independent review and checked interpreter behavior remain necessary before broad model-comparison claims. See [runtime](../runtime/README.md), [evaluation](../evaluation/README.md) and [run records](../runs/README.md).

All ten government tasks now offer complete-document listing, search and arbitrary page/line reading. The [Tasks 2–4 migration](../docs/government/full_document_migration.md) preserves Egypt's saved-guide correction and Lebanon's actual PDF/packet operations. Their earlier API runs retain the old passage-based tools in frozen snapshots; use the matching historical grader when reviewing them. No migrated-interface model result is implied by those runs.

## Live Arabic interpreter checks

```sh
# Original two tasks: 39 question cases
python3 scripts/test_arabic_simulator.py --live

# Eight additional tasks: 120 matched question cases
python3 scripts/test_package_arabic_simulator.py --live
```

For the ignored local key file, add `--env-file .env`. This loads only
`OPENAI_API_KEY` without executing the file; an existing environment value wins.

Configure `OPENAI_API_KEY` in the process environment first; never put it in
Git or task files. This command makes one direct OpenAI Responses request per
question and incurs API usage. It defaults to `gpt-5.4-mini-2026-03-17`, with no
tools and strict structured output. No coding-agent session is launched.

It tests MSA, Lebanese and Iraqi dialogue against unchanged facts and consent
rules, including contextual approval and wrong/missing terms. Add `--model NAME`
to select another available model, `--case ID` to select cases, or `--workers 1`
for serial requests. Missing credentials stop the live run before case execution.

Results preserve every attempted case, infrastructure errors, expected/actual
behavior, interpreter usage and private receipts. Positive cases continue through
local task tools and deterministic checks. The agent actions are authored and
Quality reviews remain pending; these are not agent performance scores. See
[the simulator guide](../docs/user_simulator.md).

The package command uses `runtime/package_openai_interpreter.py`. Its 120 cases
are balanced at 40 per variety: 48 positive cases complete the actual local tools
and deterministic evaluation, while 72 negative controls test rejected questions
or incomplete/wrong consent. Earlier prerequisite questions also use the live
interpreter; expected labels and private facts are never sent to it.

Use repeated `--task TASK-ID` or `--case CASE-ID` arguments to select a package
subset; the two filters intersect. `--workers` accepts 1, 2 or 3. For example:

```sh
python3 scripts/test_package_arabic_simulator.py --live --env-file .env --task ISL-TA-001-ar --workers 1
```

The package exporter saves exact code/corpus snapshots and checks that the inputs
were unchanged during execution. It exits unsuccessfully for a mismatched case,
false consent, infrastructure error, incomplete positive path, or changed inputs.
A failed attempt is preserved; a later rerun creates a separate directory. The
project owner approved the new wording and expected replies in [R12](../docs/task_reviews.json),
including all 120 targets and 12 distinct prerequisite variants. Consult
[interpreter_extension.json](../docs/interpreter_extension.json) for recorded
validation outcomes, rather than treating the available command as a passed test.

The [Saudi Task 6 API protocol](../docs/government/saudi_vat_api.md) records each experiment separately. The user authorized a Task6-only message-limit increase; the assistant selected 12,000 characters, validated with [26 focused tests and 52 control-condition cases](../docs/government/saudi_vat_limit_validation.md). The [current pair](../docs/government/saudi_vat_live_pilot_04.md) completed normally, with accepted answers and all three automatic checks passed. HTTP timeout remains 90 seconds, total task budget 300 seconds and maximum output tokens 4,096. Historical 6,000-character experiments keep their original limits, records and graders; never rescore them using current inputs. The earlier 667-test suite is prior runtime evidence, not a newly repeated suite for this limit change.

The [Amman Task 7 API protocol](../docs/government/amman_preparation_api.md) fixes 8,192 output tokens, a 90-second request timeout, 300 task seconds and 12,000-character public-message/saved-guide limits before inference. [Validation](../docs/government/amman_preparation_validation.md) and the [actual paired pilot](../docs/government/amman_preparation_live_pilot_01.md) preserve software and live evidence separately. Review the actual saved checklists and PDF artifacts, not just the concise final receipts; formal human scoring remains pending.

The [Morocco Task 8 API protocol](../docs/government/morocco_silence_api.md) fixes 8,192 output tokens, 90 seconds per request, 300 task seconds and a 12,000-character public-message limit before inference. [Validation](../docs/government/morocco_silence_validation.md) and the [actual paired pilot](../docs/government/morocco_silence_live_pilot_01.md) preserve full answers, complete sources and blank human templates. Use the exact frozen checkout for later grading; all earlier task rules and outcomes remain unchanged.

Task9 [API protocol](../docs/government/restoration_recovery_api.md) and [live report](../docs/government/restoration_recovery_live_pilot_01.md) retain the complete saved guides, receipts and blank reviews. The controlled response loss affects only local save acknowledgement; no actual government API is called.

Task10 [API protocol](../docs/government/consular_birth_api.md) and [live report](../docs/government/consular_birth_live_pilot_01.md) preserve all guide revisions and both delivered user updates. The API adapter retains prior zero/one-turn disclosure and supports two scheduled follow-ups; no government API is added.

For Tasks 11–20 and 22–30: `run_government_workspace_software.py` executes authored controls without an API; `grade_government_workspace.py` consumes a completed human review against frozen inputs; `build_government_corpus.py` rebuilds complete retained text offline. See the [Tasks11–20 guide](../docs/government/batch02.md) and [Tasks22–30 guide](../docs/government/batch03.md).

Verify the separate Tasks22–30 evidence archive with `python scripts/verify_government_review_archive.py --manifest docs/government/batch03_archive.json --git-index`. Omitting `--manifest` verifies the unchanged historical archive. Batch counts separate API trial records from episodes that actually received model responses.

`audit_government_handoff.py --output NEW_FILE.json` verifies the100 current government task slots, original source bytes, explicitly fictional case files and conservative shared-source groups. It makes no API calls and supplies no human approval. See the [completion audit](../docs/government/completion_audit.md).
