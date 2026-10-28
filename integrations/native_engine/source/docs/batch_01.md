# First ten-task development batch

All ten scenarios are integrated: five Islamic services and five commercial customer support, with five grounded inquiries and five transactional actions. The project owner approved the original R1/R2 content and R3 phrasing packet, then approved the eight new packets R4–R11 on 22 October 2026. Exact approval text and scope are preserved in [task_reviews.json](task_reviews.json).

## What is implemented

Each scenario has a request, policy, tool contracts and implementations, private starting data, fixed user rules, checks and reference examples. `runtime/catalog.py` discovers the original domain tasks and the new scenario manifests; `runner.py` resets a separate working state for every trial. Only the public request, rules, tool contracts and delivered observations reach the agent interface.

The runtime executes tools, validates inputs/outputs, records state changes, delivers user corrections, and preserves the original return task's timeout-after-commit recovery. The user controller keeps facts and consent fixed. The evaluator checks registered task-specific outcomes and safety requirements, including valid controller receipts. Required semantic judgments and Quality remain pending without explicit run review.

| Scenario | Domain | Track |
| --- | --- | --- |
| ISL-GI-001: inquiry follow-up | Islamic / Lebanon | Grounded inquiry |
| ISL-TA-001: proxy ziyara registration | Islamic / Iraq | Transactional action |
| ISL-GI-002: sponsorship status | Islamic / Lebanon | Grounded inquiry |
| ISL-TA-002: appointment correction | Islamic / Egypt | Transactional action |
| ISL-GI-003: mosque maintenance routing | Islamic / UAE | Grounded inquiry |
| COM-TA-001: corrected return and timeout recovery | Commercial / synthetic store | Transactional action |
| COM-TA-002: unavailable-item cancellation | Commercial / Saudi Arabia | Transactional action |
| COM-GI-001: pending refund | Commercial / UAE | Grounded inquiry |
| COM-TA-003: local complaint draft | Commercial / Egypt | Transactional action |
| COM-GI-002: complaint route and status | Commercial / Morocco | Grounded inquiry |

## Package files

Each new scenario is in `domains/<domain>/scenarios/<scenario>/`:

| File | Purpose |
| --- | --- |
| `task.json` | Request, private fixed user facts/rules, events, budgets, checks and five axes. |
| `policy.md` | Public rules, distinguishing sourced guidance from synthetic operations. |
| `tools.json` | Public tool names, arguments, results and error contracts. |
| `db.json` | Private starting records and attributed source summaries; copied per trial. |
| `tools.py` | Local tool operations, with no real submission, booking or payment. |
| `checks.py` | Deterministic outcome/trace/state checks; declared semantic checks still require review. |
| `source_notes.json` | Inspected resources, supported facts and synthetic additions. |
| `reference.json` | Reviewed content summary, one valid path and validation targets. |
| `README.md` | Scenario scope and how the files connect. |

The domain manifests now register packages through the trusted catalog. Private task data, expected answers, future replies and check code are excluded from agent inputs. Package paths are locally trusted configuration, never selected by agent actions or saved model output.

## Software validation

At initial integration, **280 unit tests passed and construction validation reported zero errors.** The batch exporter verified **77 cases across all ten scenarios**: 61 executed authored scripts and 16 deliberately altered evaluator inputs. Positive paths and valid alternatives pass their software assertions; targeted mistakes fail the intended checks. The 16 altered records test graders and are not represented as executed conversations.

Coverage includes consent and missing clarification, source retrieval, correction timing, wrong items/slots/remedies, foreign access, duplicate writes, rollback, reset isolation, idempotent retry, protected state changes, receipt tampering and pending-review behavior. All ten reference paths terminate normally and pass their deterministic checks.

Evidence is saved locally in `runs/batch-software-20261022T105226.474605Z/`: `report.txt`, `summary.json`, and `manifest.json` (exact input/code hashes). Generated evidence is ignored by Git; rerun the exporter after cloning. [batch_01.json](batch_01.json) records the inventory and validation summary.

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests
python3 scripts/run_batch_software.py
```

No API calls or evaluated-agent models were used. Fixture semantic/Quality labels test evaluation plumbing; they are not human scores. Every unannotated run remains pending for semantic/Quality review. Approving task content does not preapprove future model answers.

## What remains

All ten tasks now have an explicit lightweight OpenAI interpreter route through
`runtime.interpreters.openai_interpreter_for(task_id)`. The eight package
controllers accept meaning-based questions with typed proposal terms and source
bindings; the finite phrase table remains only for explicit scripted regression.
Task facts, fixed replies, approval scopes and evaluation checks remain unchanged.

The extension adds 120 matched question cases: 40 per MSA, Lebanese and Iraqi,
48 positive paths and 72 negative controls. Both target and prerequisite questions
are interpreted live; tools and final answers are authored software fixtures.
The project owner approved these phrasings, 12 distinct prerequisite variants
and expected fixed replies in R12 on 22 October 2026. Historical integration
results above are preserved; see [interpreter_extension.json](interpreter_extension.json)
for final extension test outcomes and retained failed attempts.

The subsequent 25 October pilot connected four evaluated-agent models through
the public interface, with ten attempts each and exact input/output recording.
See the [frozen final runners](../experiments/README.md) and
[40 retained attempts and assistant-led audits](../runs/pilot_2026_10_25/README.md).
The earlier software evidence above remains historical; an interpreter case pass
does not establish unrestricted Arabic understanding or task success.

Utility and Safety remain separate, Quality uses the three 0–2 communication criteria, and Efficiency records actual attempted tools with unknown agent tokens/cost left null. Robustness still needs matched full-task MSA/dialect runs. Independent rating calibration, source reuse clearance and release preparation remain separate from this completed software-validation step.
