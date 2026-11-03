# Task 6 — Saudi official VAT-example audit

`GOV-GI-SA-001-ar` is a development task on `government-domain`. The user asks for an Arabic numerical consistency audit of example 35 in ZATCA’s third-edition input-VAT guide. All figures come from the authority’s own 2021 municipality illustration in the guide dated May 2026. There is no real taxpayer record or fabricated financial input.

## What the model receives

The natural Arabic request in [task.json](task.json), the short Arabic citation instruction in [policy.md](policy.md), visible execution limits, and three neutral functions: `list_documents`, `search_documents`, `read_document`. The corpus contains the **entire retained 59-page guide**, including the published worked answers and inconsistencies. Search covers all pages; the model chooses what to inspect and cite using `[DOCUMENT_ID#pPAGE:LSTART-LEND]`. It need not read every page.

The [complete text](documents/complete_text.md), [corpus manifest](full_sources.json) and original PDF under `evidence/` preserve source provenance. This is a text-access task, not a visual PDF-reading experiment. Extraction limitations and pending human source/transcription review remain explicit.

## Why this task and these choices

- **Actual published illustration:** supplies authentic numerical inputs without inventing a municipality, taxpayer, transactions or missing rule. The author creates the audit request, not the official evidence.
- **Arithmetic consistency:** adds F05 numerical reasoning beyond document summarization. The private reference requires independent calculations and comparison with print; simply copying a printed answer is insufficient.
- **Complete guide:** makes discovery and evidence selection the model’s responsibility. Private answer spans never affect search ranking or available citations.
- **Three read-only tools:** sufficient for discovery and arithmetic that can be performed directly. A calculator is neither necessary nor offered. The taxonomy remains `grounded_retrieval`; this task does not claim tool-executed math, memory, dialogue, planning or a government transaction.
- **Matched Arabic/English tool conditions:** identifiers, schemas, task, source text, limits and rubric stay fixed; human-readable tool/error documentation varies. Output and user request remain Arabic.
- **Bounded conclusions:** a mathematical inconsistency is not proof of its cause or a legally corrected return. The answer distinguishes original and conditional recomputed values.
- **One canonical package:** task, runtime, sources and private evaluation live here; no separate evolving versioned task copies. Git commits and immutable experiment snapshots retain history.

## Reviewer material and evaluation

[reference.json](reference.json) defines V1–V8; [reference_answer.md](reference_answer.md) is an authored example, not a model answer. [source_map.json](source_map.json) maps those criteria to actual text. [source_notes.json](source_notes.json) records provenance and ambiguities. These private files are excluded from evaluated model inputs.

[evaluation_protocol.md](evaluation_protocol.md) separates authentic execution/citation checks from numerical correctness, citation entailment and Quality. Formal human review is pending. [API protocol](../../../../docs/government/saudi_vat_api.md) fixes the experiment before inference; [Task 5 checkpoint](../../../../docs/government/task5_length_checkpoint.md) preserves the previous length failures.

## Historical API results under the 6,000-character protocol

The [paired API outputs](../../../../docs/government/saudi_vat_live_pilot_03.md) are retained in full. Both answers exceeded that experiment's 6,000-character limit (Arabic tools: 6,303; English tools: 6,372) and were rejected. The report also preserves the earlier HTTP 429 attempt and transport interruption, and explains the separately declared 90-second request timeout within the original 300-second task budget. These are recorded results, not task admission or human approval.

## Current Task 6 message budget

On 3 November 2026 the user explicitly requested a larger Task 6 response limit and a fresh API test. The task now permits **12,000 characters per public assistant message, including the final answer**, in both tool-language conditions. This doubled allowance gives a numerical audit, tables and citations more room while retaining a bounded response; it is not a cutoff chosen just above the two observed outputs. The shared runtime still enforces it. Other tasks keep their existing limits.

The natural question, source corpus, tool contracts, content criteria and remaining task budgets are unchanged. The API pair retains 4,096 output tokens per response, a 90-second request timeout and the original 300-second total task limit. Earlier 6,000-character experiments remain failures under their own frozen protocol; their answers are not rescored or substituted into the new experiment. Git commits and experiment plans distinguish the protocols without adding a task-version name. Formal human review remains pending.

The [fresh API pair](../../../../docs/government/saudi_vat_live_pilot_04.md) produced accepted answers of **9,157 characters with Arabic tools and 9,187 with English tools**. All automatic checks passed. The report links full answers, every API exchange, frozen inputs and unfilled human review templates. [Focused validation](../../../../docs/government/saudi_vat_limit_validation.md) passed 26 tests and 52 authored control-condition cases. Formal correctness, evidence support and Quality review remain pending.
