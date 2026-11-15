# Sarj conversational pilot52: validation report

The packaged runner passed **375 software tests and all 52 authored reference controls** from a freshly extracted ZIP. No live Sol or user-model API calls were made: no API key was configured. A matching five-task live smoke is mandatory before the full evaluated run.

## Selected cohort

| Domain | Tasks |
| --- | ---: |
| Islamic | 12 |
| Commercial | 10 |
| Government | 10 |
| Education | 10 |
| Healthcare | 10 |
| Total | 52 |

All 22 prior simulator interruptions and all 7 government failures are included. COM-GI-028-ar and COM-TA-002-ar remain optional legacy diagnostics outside this cohort.

## What changed

- One shared Arabic conversational-user prompt, plus private user-owned task facts and constraints. Natural replies reach the tested model as user messages. Evaluator answers and complete private state stay out of simulator requests.
- Education/healthcare use explicit fact-sharing and proposal-bound approval tools. Missing, late, stale, withdrawn or undelivered permissions cannot become successful consent.
- Canned-reply-dependent grading is versioned. Actual language requiring interpretation stays pending review; mechanically certain failures stay failures.
- Incomplete/cancelled provider responses cannot execute actions. Bounded simulator retries retain evidence. OpenAI capability probing is disabled to prevent unrecorded calls.
- Agent output cap is 16,000 tokens per request. Conversational-user waiting time is excluded from the agent budget and logged separately. The original run and scripted/hybrid controls are preserved.

## Evidence

| Check | Result |
| --- | --- |
| Complete portable suite, including old controls and new modules | 375 passed, 0 failures, 0 errors |
| Selected 52 reference controls | All reach final; 0 infrastructure errors |
| Control evaluation audit | 351 automatic checks verified; 168 human checks pending |
| Saved artifact audit | 62 verified |
| New conversational path | 22 curation + 20 education/healthcare mock controls complete |
| Previously interrupted questions | All 22 exercise the new generator |
| Native agent plus conversational user integration | All 20 core tasks complete |
| Real Inspect SDK against local HTTP fixtures | 6 tests pass; no remote inference |
| Notebook extraction and post-test hash verification | All 5,374 files match |
| Live Sol / live simulated-user validation | Not performed; API key unavailable |

The first live notebook execution runs 5 smoke tasks and then 52 separate evaluation tasks, 57 evaluated-model attempts total plus simulator requests. The smoke audit verifies execution, genuine user delivery, model receipts, configuration and trace integrity. It reports scored task failures without converting them into passes.

Use `pilot52.ipynb` with `sarj-conversational-pilot52.zip`. First leave `RUN_MODELS=False`; after setup, configure `OPENAI_API_KEY` through Colab Secrets or the private prompt and enable `RUN_MODELS=True`. Defaults: `openai/gpt-6.1-sol` as agent and `openai/gpt-5.4-mini-2026-03-17` as user. Both are editable. Download the results ZIP before disconnecting.

This failure-enriched development cohort is not an unbiased benchmark score. Live language fidelity, task semantics and required human reviews are still unvalidated.

Source commit: `092be8fd121278c7d734d9056f324033c9f92f50`. Archive SHA256: `1c62ac00adca4fc432613886e5d0baa2f6d6434c35f30ec8de38ddccdb234a76`. Archive size: 177,569,646 bytes. Machine-readable evidence is in `validation.json`, `software-tests.json` and `controls52-audit.json`.
