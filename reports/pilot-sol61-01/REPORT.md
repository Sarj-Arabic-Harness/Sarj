# Sarj pilot run: `pilot-sol61-01`

The 12 November 2026 pilot executed 100 Arabic task attempts. The saved outcomes are **69 awaiting semantic review, 9 recorded failures, and 22 unscored simulator interruptions**. The headline score remains unavailable. Zero fully confirmed passes at this stage does **not** mean a 0% model success rate.

This branch preserves the results explorer and this report before remediation. It introduces no runner fixes, new model inference, human review decisions, or changes to the recorded outcomes.

**15 November follow-up:** the [case-by-case error review](error-review/README.md) documents all 31 failed or interrupted attempts and 23 nonterminal tool-error events. It distinguishes primary causes from downstream check failures and records the evidence needed to review each case. Stored outcomes remain unchanged.

## Run and evidence

| Item | Recorded value |
| --- | --- |
| Run | `pilot-sol61-01` |
| Experiment ID | `3d9baaff-e714-4a95-9fa4-ce64450b5072` |
| Run date | 2026-11-12 |
| Evaluated model | `openai/gpt-6.1-sol` |
| Interpreter / simulator model | `openai/gpt-5.4-mini-2026-03-17` |
| Sampling | Temperature 0; one trial per task |
| Agent output limit | 4,000 tokens per request |
| Automatic infrastructure retries | 0 |
| Cohort | 100 tasks; 20 per domain |
| Terminations | 72 final, 6 agent errors, 22 infrastructure errors |

The government adapter uses scripted interaction. Simulator model usage is recorded separately from evaluated-agent usage.

Open the [results explorer](website/index.html) locally to inspect nested spans, model requests and responses, tool arguments and returned values, conversations, evaluations, and generated files. The [build report](website/data/build-report.json) records evidence coverage and mapping limitations. GitHub displays the HTML source. The full evidence is delivered as a private repository release asset, following the existing clinical-data distribution convention; see [setup instructions](README.md).

## Recorded outcomes

| Domain | Attempts | Awaiting review | Recorded failure | Unscored |
| --- | ---: | ---: | ---: | ---: |
| Education | 20 | 20 | 0 | 0 |
| Healthcare | 20 | 20 | 0 | 0 |
| Islamic | 20 | 8 | 0 | 12 |
| Commercial | 20 | 8 | 2 | 10 |
| Government | 20 | 13 | 7 | 0 |
| **Total** | **100** | **69** | **9** | **22** |

Education and healthcare each completed all 20 tasks and passed all implemented deterministic checks: 150 education checks and 117 healthcare checks. Required semantic reviews remain pending. These automatic results do not certify response correctness, task validity, or final benchmark success. Healthcare prose Quality is not applicable to this pack's structured outputs.

## Findings requiring action

### 1. The curated user simulator interrupted 22 attempts

All 22 unscored attempts occurred in the 30-case curated Islamic/commercial adapter: 12 Islamic and 10 commercial. The evaluated agent produced an `ask_user` action, but the simulator interpreter returned data that failed validation. The interpreter re-raised the error before a canonical question/reply event could complete. All 22 final responses are absent.

| First failing validation | Attempts |
| --- | ---: |
| Fields do not match the selected intent | 11 |
| Intent evidence is not a literal substring of the question | 6 |
| Preview evidence is not a literal substring of the question | 5 |

These are infrastructure failures, not scored failures of the evaluated model. The implementation has no validation-repair loop. Authored reference controls and fake-transport tests do not establish reliability with live generated interpretations. Repairs should constrain intent-specific output and use bounded, recorded recovery while preserving evidence and consent checks.

### 2. Six government artifact calls were truncated

The final `save_bundle` call in each of the following tasks ended at exactly 4,000 output tokens:

`GOV-TA-AE-014-ar`, `GOV-TA-EG-003-ar`, `GOV-TA-EG-009-ar`, `GOV-TA-KW-001-ar`, `GOV-TA-QA-002-ar`, and `GOV-TA-SA-009-ar`.

Provider receipts explicitly report `status: incomplete` and `incomplete_details.reason: max_output_tokens`. Incomplete JSON then surfaces as the generic runner error `Invalid native function arguments`. Task step and wall-time limits had not been exhausted.

These remain recorded failures under the declared run configuration. Improve truncation diagnostics and test budget sufficiency under a separately versioned policy. A higher-cap rerun must not retroactively replace these results or be mixed silently into this cohort.

### 3. Three other recorded failures need distinct interpretation

| Task | Saved failure and interpretation |
| --- | --- |
| `COM-GI-028-ar` | The agent skipped the `get_currency` call required by the private `observe_units` check. The deeper review confirms that both the observed guide and public policy already supplied the currency exponent, and the arithmetic matches the task values. Review whether equivalent observed evidence should satisfy the intended contract. |
| `COM-TA-002-ar` | Cancellation followed a choice reply without the separate scoped approval receipt required by the contract. The combined choice/approval question creates dialogue ambiguity that merits human review. |
| `GOV-TA-LB-011-ar` | The PDF failed placement checks. Visual inspection found official-only fields blank and suspected overly tight or misplaced reference rectangles, including the district field. A genuine placement problem remains: the date is left of the printed date slots. |

The PDF grader treats overlay ink outside the union of narrow allowed rectangles as non-applicant-area contact; that message is not proof that an official-only field was edited. Audit the geometry and regrade the retained artifact with new grading provenance. The stored failure remains unchanged pending adjudication.

### 4. Semantic evaluation is unfinished

No human semantic reviews are completed in this audit. In addition to the 69 pending outcomes, the curated adapter explicitly rejects supplied reviews because semantic review ingestion is not implemented. This is a scoring-workflow gap affecting that 30-task pack.

Implement review ingestion and provenance, then resolve required judgments. Education and healthcare require two independent human reviews under the existing contract. LLM-assisted assessments must remain labeled provisional. Aggregate Utility and Safety diagnostics cover selected subsets and must not be presented as full-cohort scores.

## Resources and telemetry

| Measurement | Evaluated agent | Interpreter / simulator |
| --- | ---: | ---: |
| Model calls | 638 | 90 |
| Input tokens | 6,160,577 | 174,335 |
| Output tokens | 146,970 | 9,735 |
| Total tokens | 6,307,547 | 184,070 |
| Usage coverage | 638 / 638 calls | 90 / 90 calls |
| Recorded dollar cost | Unavailable | Unavailable |

The run contains 469 tool calls, 83 reported user turns, and 89 user-dispatch spans. These are different event definitions and are not expected to have equal counts. Session elapsed time was 65.44 minutes; the sum of recorded backend execution times was 61.25 minutes.

| Span duration | Median | p95 |
| --- | ---: | ---: |
| Task | 23.04 s | 113.47 s |
| Model request | 2.91 s | 22.83 s |
| Tool | 4.57 ms | 238.30 ms |
| User dispatch | 1.74 s | 4.91 s |

These measurements include all attempts, including interrupted and failed ones. Task spans include evaluation and retention overhead. Parent and child durations overlap and must not be added together. Model spans measure client-observed request duration; time to first token, GPU usage, energy, and model-server internal measurements are absent. Unrecorded cost is unknown, not zero.

OpenTelemetry retained 100 traces and 2,110 unique spans in one closed invocation, with no reported export errors or join inconsistencies. There are 638 each of `request.json`, `result.json`, and `delivery.json`. Detailed content in the explorer comes from joining these receipts and task records; telemetry content capture itself was disabled.

Task-root and agent span status codes remain `UNSET`, including failed attempts. Use saved termination and evaluation fields to determine outcomes. The archive contains 22 user `ERROR` spans and six model `ERROR` spans. Simulator calls without exact dispatch identifiers remain at task scope rather than receiving invented span mappings.

## Integrity and reproducibility

- All 100 saved record/evaluation pairs match their completion hashes; the source ZIP passes CRC verification.
- All 4,767 provenance-listed source files matched the inspected local runner snapshot.
- Checks verified 45 generated artifacts and 40 native evidence files without missing files or hash mismatches.
- The explorer retains all 2,407 original files from the selected run, with per-file hashes. The input archive has 2,424 entries including notebook diagnostics.
- The notebook records 275 passing software tests and 100 successful reference controls. Those controls are separate from the evaluated-model attempts and are not benchmark scores.

| Artifact | SHA-256 |
| --- | --- |
| Original results export | `740a07fcf8bda2583f8ff973691a572d7382439155ca7638995d19e68fa42e14` |
| Portable runner archive | `5b889c045d9d3a8963d7339222a9d9226b46fac8ce2f19d164b27e9f0f0e77fb` |

The runner archive and per-file provenance identify the executed source. The pilot was prepared from a worktree containing uncommitted implementation changes; this report does not claim that GitHub `main` or this report branch exactly reproduces that source snapshot. Hash checks establish internal consistency, not protection against coordinated rewriting.

## Next steps — proposed, not implemented here

1. Preserve the original run and configuration as the baseline.
2. Turn the 22 retained simulator failures into offline regression cases; constrain output and implement bounded recovery. Follow with a small live calibration run, then a versioned run of the complete 30-case curated cohort.
3. Implement curated review ingestion, calibrate reviewers, and resolve semantic checks and disputed interpretations.
4. Preserve provider truncation reasons and establish a consistent output-budget policy. Evaluate that policy on a complete government cohort for comparative reporting.
5. Calibrate PDF regions using valid and invalid controls, then regrade saved evidence with separate evaluator provenance.
6. Improve execution-status telemetry and report outcomes, applicable evaluation axes, resources, coverage, and uncertainty separately.

Evaluator-only changes can reuse completed records and artifacts. Interrupted episodes require new execution. One trial per task cannot establish repeated-run reliability, and dialect robustness was not evaluated.
