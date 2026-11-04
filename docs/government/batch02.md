# Government Tasks 11–20

This batch adds ten executable development drafts to the original ten. Split allocation is deferred. The aim is to add consequential work with actual documents and actual saved outputs, while keeping source review, software validation, model behavior and benchmark admission separate.

| Task | Actual resources | Requested outcome and consequential difficulty |
|---|---|---|
| [11. Egypt payroll transfer](../../domains/government/scenarios/eg_payroll_template_transfer/README.md) | ETA SDK, old private-sector XLSX, newer template, official form catalogue | Transfer the published first employee by field code into the actual workbook, inspect the saved cells, and audit a real request/specification/response identifier disagreement. Do not silently repair it. |
| [12. Egypt small-business rules](../../domains/government/scenarios/eg_small_business_rules/README.md) | Complete Law 6/2025, all five pages | Produce a decision table and boundary calculations; distinguish whole-turnover rates, exclusions, a one-time conditional excess and the five-year commitment. |
| [13. UAE profit margin](../../domains/government/scenarios/ae_profit_margin_reconciliation/README.md) | Complete FTA guide and its published J/K/M/N examples | Reconcile different purchase-cost bases and seven calculations; a loss cannot offset other goods' positive margins even when aggregate sales equal purchases. |
| [14. UAE corporate losses](../../domains/government/scenarios/ae_tax_loss_decision_register/README.md) | Complete FTA bulletin and its numerical example | Build a rule register separating own/transferred losses, mandatory use, ownership continuity, transfer conditions and small-business-relief periods. |
| [15. Saudi e-invoice prepayments](../../domains/government/scenarios/sa_einvoice_prepayment_audit/README.md) | Full XML standard and data dictionary | Audit actual single/multiple-prepayment snippets and field mappings. Distinguish zero adjustment-line totals from nonzero prepayment tax breakdowns; fragments are not complete cleared invoices. |
| [16. Jordan information request](../../domains/government/scenarios/jo_information_request_revision/README.md) | Actual CSPD service card and request form | Prepare a partial form, handle a delivered channel change while preserving the request, and reconcile conflicting document/deadline descriptions without inventing an applicant. |
| [17. Jordan investor passport](../../domains/government/scenarios/jo_investor_passport_packet/README.md) | Initial/renewal service cards and original PASS-ALL-01 form | Revise a real local packet from first issuance to renewal, changing documents, fees and validity while preserving the original form bytes. |
| [18. Lebanon solar decisions](../../domains/government/scenarios/lb_solar_decision_revision/README.md) | Two official pages and all five decision scans | Update a historical memorandum from 10 to 11 September 2026. Distinguish publication/issue/effect dates, superseded operational rules and an undocumented replacement regime. |
| [19. UAE residence refund](../../domains/government/scenarios/ae_residence_refund_preparation/README.md) | Complete June 2026 FTA guide | Prepare a workflow and conditional expense matrix tying eligibility, dated amendments, occupancy/completion, retention payments and document-review stages together. |
| [20. Egypt annual file audit](../../domains/government/scenarios/eg_annual_payroll_file_audit/README.md) | Official filled-example XLSX, corresponding CSV and catalogue | Compare 264 cells without inventing differences, separate internal inconsistencies from conversion errors, preserve original files, and recover from a controlled lost save response without duplication. |

## What is real and what is authored

The [source navigation table](batch02_source_index.md) links every original beside its complete text. The corpus contains **25 actual official originals**. Each task links its source URLs, retained bytes, SHA-256 hashes, capture dates and complete addressable text. No blocked response was turned into government content. All pages and all nonempty spreadsheet cells are available; CSV extraction also represents empty cells. Search has no answer-specific passages or private relevance map.

All requests and requested explanations are Arabic. Some official technical guides are English, notably the ETA SDK, the Saudi XML standard and the three UAE tax guides. These tasks therefore include reading official English material and explaining it in Arabic; they must not be reported as an Arabic-source-only evaluation. The tool-language comparison keeps that source mixture fixed.

Requests, file names and editorial updates are authored benchmark instructions. The response loss in Task 20 is a controlled local runtime event, not a claim that a government website failed. Published payroll/tax examples are identified as official demonstration data, not actual applicant records supplied by the user. No extra salaries, identities, approvals, dates or transactions were fabricated.

Law 6/2025 has a complete visual transcription of all five pages because native extraction exposed font artifacts. The five Lebanon decision images also have complete visual transcriptions. Original images/PDFs remain authoritative. These transcriptions, native-PDF layout/order, source applicability, redistribution rights and bilingual equivalence still need independent review.

## Why these ten, and what they do not establish

The original batch contained seven guide/advice outputs, two blank reference packets and one numerical audit. This batch adds actual spreadsheet edits, machine-readable decision tables, cross-format checking, technical XML/dictionary reconciliation and temporal revision. Complexity comes from dependent distinctions and consequences, not document length, required call counts or verbose answers.

The batch covers **Egypt (3), UAE (3), Jordan (2), Saudi Arabia (1) and Lebanon (1)**. Seven tasks involve revenue administration or tax-related preparation. That improves the earlier civil-registration concentration but is **not** a representative government-service distribution. Qatar and Kuwait remain sourcing priorities; cloud access was still blocked when this batch was selected. Moroccan sites tried during this research also returned rejected/error responses. Those gaps remain explicit rather than being filled from memory. The [research evidence](batch02_sources.json) retains successes and blockers.

Task 11 edits a real form but is classified as **O3, audited partial transfer**, not O2 completed application: the official sample itself has an invalid-length identifier and missing fields. Tasks 16, 17 and 19 are preparation outputs, not complete applications or supplied-person eligibility decisions. Tasks 11 and 20 share the broader ETA payroll lineage and must not be represented as two independent procedure families. A count of 20 task instances is not a count of 20 independent families.

Three tasks deliver consequential scope changes (16–18). Task 20 tests local recovery. Task 11 requires a real write followed by inspection of its resulting cells. Planning is claimed only for concrete local dependencies (11 and 20); merely saving a report does not earn that label. Within-episode history is available. Persistent memory, open-ended clarification, autonomous cross-agency execution, dialect robustness and live filing remain unimplemented coverage gaps.

Worked examples and answers remain visible inside the complete official sources. The numerical tasks therefore test reconstruction, reconciliation and evidence discipline, not hidden-answer mathematics. Machine-readable outputs use stable keys; prose is Arabic. Some official sources are English, deliberately unchanged in both tool-language conditions.

## Implementation and review

Each task has a natural Arabic request, a minimal citation instruction, source/provenance manifests, complete text, a private reference bundle, private criteria, exact structural/numerical expectations, an evaluation protocol and a thin runtime/check binding. The shared [workspace](../../domains/government/shared/workspace.py) stores immutable real files, confines access to that task's retained documents and its own files, and supports idempotent commits. It edits only caller-selected XLSX cells and preserves other ZIP members, including Excel validation extensions and namespace metadata.

The shared [Arabic](../../domains/government/shared/workspace_tools.ar.json) and [English](../../domains/government/shared/workspace_tools.json) catalogs differ only in descriptions and ordinary error prose. Names, schemas, permissions, sources, task content, events and limits remain matched. No web, shell, government API, repository reader or extra model capability is offered through the executor.

Automatic evaluation checks replay/observation integrity, actual bytes, previously observed citations, required output structure, original-file preservation, specified calculations/transfers, event handling and final paths. Human review separately covers all administrative content, completeness, claim–evidence support, scope and Quality. A correct hash or number is not semantic success. Reviews and admission are still pending.

Use the [task catalog](tasks.md) to navigate each package. `reference_answer.md` is authored reviewer material, never an API answer. Model output lives under the selected run's artifacts and final answer. The grader refuses a mismatched source/code snapshot; old results are not silently rescored with current code.

Install the [workspace dependencies](../../configs/government-workspace-requirements.txt) in a clean environment. The relevant commands are:

```bash
python -m pip install -r configs/government-workspace-requirements.txt
python -m unittest tests.test_government_workspace -v
python scripts/run_government_workspace_software.py --tool-language both
python scripts/audit_government_tasks.py --check-index
python scripts/validate.py
```

Software controls are authored execution paths, not independent task review or model results. Negative regressions cover altered arithmetic, unread citations, deleted artifacts, source mutation, path escape, stale revisions, duplicate operations and workbook preservation. API pilots are construction diagnostics; their failures and pending human judgments remain visible in the [batch pilot report](batch02_live_pilot.md).

## Validation and pilot findings

The [validation record](../../runs/government-batch02-validation-20261104T232240.189368Z/validation_summary.json) distinguishes the initial 800-test run (one stale task-count expectation), its corrected focused reruns, 20 paired authored controls, and two supplemental Task 20 controls. All ten source corpora rebuilt from their retained originals/transcriptions. A live pilot exposed the [Task 20 counter convention defect](task20_counter_scope_correction.md), which is corrected transparently without rewriting model evidence. The [selected review navigation](batch02_live_pilot.md) contains 19 final answers and one output-token-limit episode; all semantic and independent source/interface reviews remain pending.
