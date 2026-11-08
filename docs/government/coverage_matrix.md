# Government capability coverage

The repository contains **100 executable development task packages across eight countries**. Unregistered reservations: `[]`. This page is generated from actual task contracts, tools, corpora, events and output checks. All source, Arabic, semantic and complex-core admission reviews remain pending.

**The current set still has substantial coverage gaps.** Retained-browser navigation, finite clarification, fresh-session handoff and local form drafts have executable profiles. Tasks71–73 and81–100 use explicitly fictional case data; real applicant dossiers and live submissions remain absent. A long document or a large tool-call count is not evidence of necessary complexity.

Construction annotations cover 100 current contracts. Changed or unreviewed contracts: `[]`. Counts describe implemented demands, not how many models passed them.

## Implemented demands and limits

| Capability / observable demand | Task count | Meaning and boundary |
| --- | --- | --- |
| Information retrieval | 100 | Complete retained documents; support still needs semantic review. |
| Multiple source documents | 60 | Input breadth; does not by itself prove planning or complexity. |
| Captured website content | 71 | Original HTML is retained. Only the separate browser profiles execute DOM navigation. |
| Scheduled multi-turn corrections | 47 | Authored scope changes after saves; earlier and later outputs matter. |
| Workflow graph output | 16 | Graph structure is checked; real administrative dependencies need semantic review. |
| Injected acknowledgement-loss recovery | 8 | Committed data with a lost acknowledgement. Task79 additionally supplies a stale handoff pointer guarded by actual revision conflicts; see its task contract. |
| Within-episode updates/recovery | 55 | Conversation/workspace state; the separately counted handoff profiles additionally reset conversation history. |
| Partial official workbook population | 1 | Task 11 writes actual published sample data, but does not complete a valid application. |
| Numerical output label | 18 | Mixed extraction, published-example audit and calculation; not a count of unseen numerical problems. |
| Complete applicant PDF draft | 12 | Authentic forms filled from explicitly fictional cases, with corrections and saved-field inspection. Government-only fields/signatures remain blank; no acceptance or identity validation is claimed. |
| Supplied case files | 11 | Tasks91–100 read actual retained fictional JSON/CSV/PDF inputs before saving. These are not authenticated applicant dossiers. |
| Repair supplied fictional PDFs | 2 | Tasks91/92 compare defective received drafts against separate case facts, repair fields and apply later corrections. |
| Whole-page OCR coordinates | 4 | Tasks92/93/94/100 expose every OCR word and its page position, including unrelated fields; no private answer-field map is returned. |
| Decimal calculator | 3 | Tasks97–99 provide bounded arithmetic; the agent chooses formulas, windows, categories and exclusions. |
| Complete supplied ledger in an official workbook | 1 | Task73 populates both complete fictional accountant records in the 2026 template. This tests transfer, types, correction and original-file preservation, not statutory tax computation or an authority response. |
| Explicit fictional case inputs | 24 | Authorized by the task owner on 2026-11-08; separated from authentic government sources. These are not real applicant dossiers. |
| Real applicant-dossier review | 0 | The O3 labels below include official demonstrations and template/prior-answer audits; they do not establish actual applicant dossiers. |
| Retained-page browser navigation | 6 | Actual Chromium DOM actions and original downloads; static replay disables scripts and live backends. |
| Browser form interaction | 3 | Tasks83/84/95 edit actual native DOM fields/options from retained official pages and export local drafts. Scripts, upload, login, backend validation and submission remain unavailable. |
| Agent-initiated clarification with a supplied reply | 10 | A tool question triggers a finite authored preference or missing fictional case fact. No LLM user simulator or purported real applicant reply is generated. |
| Cross-session memory / workspace handoff | 5 | Second native API conversation excludes the first history; actual latest files persist and must be recovered. |

The 16 graph tasks measure planning artifacts, not live cross-agency execution. Task 40 supplies an actual prior model answer for review; it is useful artifact correction, but not a citizen dossier. Template population, template auditing, complete applications and applicant-case review are reported separately.

## Country coverage

| Country | Registered tasks | Conditional target floor | Concentration ceiling |
| --- | --- | --- | --- |
| AE | 16 | 8 | 16 |
| EG | 13 | 8 | 16 |
| JO | 14 | 8 | 16 |
| KW | 11 | 8 | 16 |
| LB | 12 | 8 | 16 |
| MA | 8 | 8 | 16 |
| QA | 15 | 8 | 16 |
| SA | 11 | 8 | 16 |

Country breadth does not remove common-source, authority or workflow-template dependence. Countries below the conditional floor: none. Selection still requires authentic government sources and legitimate, explicitly identified case inputs; no national procedure should be inferred from another country.

## Source and procedure dependence

There are 90 declared lineage labels for 100 packages; labels are not verified independent procedure families. Existing labels group Tasks 74/80, 29/40, 11/20/73, 51/52, 22/25/91, 28/96, 8/30/39. Identical retained sources are also shared across different labels (Tasks 23/32). Different captures of one source may have different byte hashes, so hash overlap is only a lower-bound reuse diagnostic. See the per-task JSON inventory for exact groups. Semantic family review remains necessary; split allocation remains deferred.

## Output labels need interpretation

Registered labels are `{'O1': 17, 'O2': 15, 'O3': 11, 'O4': 39, 'O5': 18}`. O3 records perform the work listed below. Tasks74/75 use actual official demonstration cases, including source inconsistencies, and preserve their published solutions. These are distinct from applicant dossiers. Existing task definitions and frozen runs are preserved here.

| Task | Observed work | Why it does not fill the application/dossier gap |
| --- | --- | --- |
| [11](../../domains/government/scenarios/eg_payroll_template_transfer/README.md) | partial official workbook population | Populates one official example row in a real workbook; missing fields and upload-readiness problems remain. This is not a completed taxpayer application. |
| [15](../../domains/government/scenarios/sa_einvoice_prepayment_audit/README.md) | published invoice example audit | Audits published invoice examples and their amounts; no applicant dossier or newly constructed complete invoice. |
| [20](../../domains/government/scenarios/eg_annual_payroll_file_audit/README.md) | published template cross format audit | Compares official populated demonstration XLSX/CSV files and internal numbers; not an applicant case. |
| [25](../../domains/government/scenarios/kw_family_form_audit/README.md) | blank form widget inventory | Inventories actual PDF widgets and rules; expressly does not fill the form and supplies no person. |
| [30](../../domains/government/scenarios/ma_receipt_digitization/README.md) | blank form digitization | Digitizes a blank receipt and separates printed examples; all applicant fields remain null. |
| [40](../../domains/government/scenarios/ae_residence_artifact_audit/README.md) | actual prior model artifact review | Reviews an actual prior model bundle; it is genuine artifact review, not an authentic applicant dossier. |
| [41](../../domains/government/scenarios/kw_driving_bilingual_rule_audit/README.md) | bilingual rule audit | Compares Arabic/English licence rules without an applicant. |
| [47](../../domains/government/scenarios/sa_land_case_management_audit/README.md) | procedure scope audit | Audits official objection/extension cards without a case file or authenticated portal interaction. |
| [74](../../domains/government/scenarios/ae_published_expense_case_review/README.md) | published official case consistency review | Actual FTA demonstration statements/tables and existing source inconsistencies, with published solutions visible. No real applicant dossier or authoritative erratum is supplied. |
| [75](../../domains/government/scenarios/ae_restructuring_case_review/README.md) | published official case consistency review | Actual FTA demonstration statements/tables and existing source inconsistencies, with published solutions visible. No real applicant dossier or authoritative erratum is supplied. |
| [90](../../domains/government/scenarios/ma_degree_case_screening/README.md) | explicit fictional degree case preliminary screening | Six explicitly fictional descriptions, not authenticated degree/residence dossiers. A complete official communiqué supports preliminary conditions; full gazette decisions and individual recognition remain unavailable. |

## Requirements before the next batch

Use the [next-batch capability plan](next_capability_batch.md). It gives concrete resource gates, runtime work, outputs and evaluation for the missing capabilities. Do not fill another ten slots with source-summary bundles when those gates remain unmet. A reserved slot stays unfilled until its evidence and executable capability exist.

Complex-core selection requires a documented necessary dependency chain, consequential branches or revisions, an inspectable outcome and a failure control that distinguishes the targeted ability. Human reviewers must still judge substantive complexity and ambiguity. Source length, country count, metadata tags and model failure cannot substitute for that review.

## Reproduce and inspect

`python scripts/audit_government_capabilities.py --write` rebuilds this page and [the per-task evidence inventory](capability_audit.json). `--check` verifies that both remain current. The [construction annotations](capability_review_annotations.json) bind reviewed contracts by hash and explain the O3 cases; new/changed contracts require renewed review. No model call or human grade is made by this audit.

[Task catalog](tasks.md) · [100-task plan](expansion_plan.md) · [Selection rules](task_selection_protocol.md) · [Historical six-country research matrix](coverage_matrix.json)
