# Egyptian task: development API pilot

The shared `scripts/run_government_model.py` supports `GOV-TA-EG-001-ar` using the existing bounded Responses API transport. The active contract uses the same complete-document retrieval and arbitrary observed page/line citations as Tasks 1 and 5. The original request, saved-guide correction and budgets remain unchanged. The historical pilot linked below used selected passages and does not validate the migrated contract. The original default task remains the Lebanese inquiry.

This pilot checks actual execution before constructing the next task. A valid model failure is evidence to inspect. Change the task or software only for a demonstrated defect; retain the original attempt and do not silently rerun until a model passes. Formal human source/Arabic/interface review and run scores remain pending until completed independently.

## Frozen pair

Use `gpt-6-astra`, 4096 maximum output tokens per API response, 45-second per-call timeout further bounded by the task's remaining wall time, and no explicit reasoning-effort override, matching Task1's inference settings. Each language condition starts with a fresh empty guide store and its own conversation. The task permits 24 agent actions, 12 tool calls, one delivered user follow-up and 180 seconds. Source/evaluator bytes and other inference settings are identical. One Arabic/English pair is an integration pilot, not a statistical language-effect estimate.

Only tool documentation and ordinary errors change language. Arabic user wording, the short Arabic evidence instruction, source text, tool identifiers/schemas and task scoring do not. Initial neutral Arabic execution limits disclose a maximum of one user follow-up without revealing its text or trigger. The actual correction enters the API history only after the runtime delivers it, immediately after the successful save's function result. Failed saves do not deliver or consume it. A wrong but successfully saved draft does receive it.

Only the five local registered document/guide functions are offered. No hosted browsing/code tools, shell or external government API is enabled. The runner never supplies the reference, private rubric, future event definition or applicant database. A model still has pretrained knowledge; grounding checks assess its observable claims rather than claiming to remove that knowledge.

## Commands

Live runs require explicit authorization and the configured `SARJ_OPENAI_API_KEY` binding. Do not print or put its value in commands, artifacts or Git.

```bash
python3 scripts/run_government_model.py --live --task-id GOV-TA-EG-001-ar --model gpt-6-astra --tool-language ar
python3 scripts/run_government_model.py --live --task-id GOV-TA-EG-001-ar --model gpt-6-astra --tool-language en
```

Optional `--output NEW_DIRECTORY` keeps each condition under a common pair directory; existing directories are never overwritten. Automatic retries, silent model substitution and automatic semantic grading are disabled. `store=false`, sequential tool calls and opaque encrypted continuation are preserved from the original transport. Only observable messages/actions are reviewed; encrypted continuation is not a readable reasoning trace.

Local checks make no API calls:

```bash
python3 -m unittest tests.test_attestation_model tests.test_government_model tests.test_attestation_grading tests.test_government_walkthrough
python3 scripts/validate.py
```

## Inspecting and grading an episode

Each episode retains exact numbered API requests and successful response fields, sanitized attempt failures, provider-reported token usage, public audit views, private runtime trace, immutable saved guide revisions exported as Markdown, a pending evaluation, an unfilled human review template, and exact source/code snapshots plus hashes. API function requests are distinct from the runtime observations sent into the following API call. The receipt and user follow-up keep their actual order.

```bash
python3 scripts/export_government_walkthrough.py --run-dir EPISODE_DIRECTORY
```

The exporter creates `api_walkthrough.md` from retained logs. It shows the initial instructions/tools once and every newly added history item, provider output, usage and failure. It links the full raw payloads, rejects inconsistent/missing evidence, and neither reconstructs missing tool results nor includes private answer criteria. Encrypted continuation remains in raw JSON and is omitted from the readable report.

An AI-assisted inspection may identify apparent factual omissions, source misinterpretations or execution defects, but must remain separately labelled and must not fill the human review template. Both drafts must be read. Valid source identifiers alone cannot establish semantic support; the final corrected draft cannot erase a wrong initial draft. Without human semantic/Quality review, overall success stays pending even if automatic checks expose a failure.

Once an actual human has completed the review:

```bash
python3 scripts/grade_attestation.py --record EPISODE_DIRECTORY/record.json --review COMPLETED_HUMAN_REVIEW.json --output NEW_RESULT.json
```

The grader verifies retained/current input hashes, exact task/event/condition, empty initial store and review digest before scoring. It rejects fixture/AI annotations as human ratings, incomplete ratings, stale versions and overwritten outputs. A completed review finding task failure is a valid evaluation result, not a CLI/infrastructure error. Use the original frozen checkout for historical runs; never edit their manifests to match later code.

The [first actual paired pilot](egypt_attestation_live_pilot_01.md) completed both episodes with six automatic checks passing in each; semantic/Quality grading remains pending. See the [task explanation](egypt_attestation_task.md) and [evaluation protocol](../../domains/government/scenarios/eg_document_attestation/evaluation_protocol.md).

The [new complete-document paired pilot](egypt_attestation_live_pilot_02.md) completed both episodes normally with all deterministic checks passed. Its exact inputs, answers, local deliverables and unfilled reviews are preserved at frozen commit `783d40f`. Semantic/Quality and source/interface review remain pending. The first selected-passage pilot remains historical evidence.
