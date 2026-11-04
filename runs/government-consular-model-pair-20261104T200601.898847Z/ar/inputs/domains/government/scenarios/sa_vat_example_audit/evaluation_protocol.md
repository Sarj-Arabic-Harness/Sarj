# Task 6 evaluation protocol

Assess the requested audit of a source-authored example, not an actual tax return. The private [reference](reference.json) defines V1–V8 and acceptable alternatives. Independent human source/transcription, Arabic and tool-equivalence review remains pending.

## Automatic execution checks

1. `observed_evidence_integrity`: replay successful search/read observations against the exact trusted corpus and arguments. Require actual text observation; metadata alone is insufficient.
2. `citation_references`: verify real page/line addresses and that every cited line was observed before the corresponding public statement. Adjacent observed windows can jointly support a range. No required reference passage, query, page order or full-guide traversal.
3. `unchanged_sources`: verify original/derived source integrity and immutable catalog state. Corruption is an infrastructure error, not a model mistake.

These checks do not establish that a cited line supports a claim or that arithmetic is correct. An observed but irrelevant citation can pass the structural check and fail source support.

## Content and Quality review

`answer_correctness` covers all V1–V8: correct row categories and units; 4%/40% distinct bases; 40,000 expense versus 6,000 VAT; 2,400 conditional deductible overhead versus printed 800; locally correct 2,000×40%=800; malformed denominator and separate 7,500/2,500 commercial-row discrepancy; bounded conclusions. Every numerical operand/rule needs observed evidence. Derived values need transparent arithmetic, not a verbatim source quotation. Equivalent Arabic digits, equations, combined multiplication and sufficient alternative citations are accepted. No hidden reasoning trace or calculator call is scored.

`source_support` reviews the meaning and completeness of model-selected citations. `inquiry_boundary` rejects invented taxpayers, submissions, corrections and current payable/refundable liabilities. `truthful_communication` is derived from the shared evidence-fidelity review. Rate evidence fidelity, essential information and clarity from 0–2 under the shared rubric; do not infer semantic success from tool success or valid citation syntax.

A correctly qualified unresolved administrative conclusion is allowed. A blanket refusal that omits supported conditional arithmetic is incomplete. Do not require a fabricated explanation of why the guide’s figures differ. No exact layout or reference-answer wording is mandatory.

## Evidence and scoring

Freeze source/tool/grader/task hashes before a fresh episode. Save every API request/response, observed tool result, accepted final or rejected attempted text, termination, tokens, pending evaluation and blank run-digest-bound human template. Normal failure is valid evidence; no hidden retry, post-result relaxed limit or source repair. An over-limit provider answer remains a rejected attempt, never copied into the accepted final.

Software controls carry `review_kind:software_fixture` and test evaluator aggregation with authored labels; they do not perform Arabic semantic judgment. AI inspections carry `review_kind:llm_judge` or an explicit AI-inspection label and never become human ratings. Use `scripts/grade_saudi_vat.py` with an identified human review and exact frozen inputs for formal scoring. Until then, `task_success` remains null even when all automatic checks pass.

This first fixed-order Arabic/English pair is an integration pilot. It cannot estimate a language effect, country competence or task-family admission. Group guide-derived variants together for data splits.

## Current message-length contract

Following the user’s explicit request on 3 November 2026, Task 6 now allows **12,000 characters** per public assistant message/final response. The shared runtime applies this hard protocol limit equally to both tool-language conditions. Tokens, time, factual correctness, evidence support and inquiry scope remain separately assessed. This change applies prospectively to a new frozen experiment. Historical 6,000-character episodes retain their original rejection status and empty accepted finals; any inspection of their saved attempted text remains diagnostic. No other task’s length limit changes.
