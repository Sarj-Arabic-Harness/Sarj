# Government capability coverage

The repository contains **69 executable development task packages across eight countries** (Task 21 remains deferred). This page is generated from actual task contracts, tools, corpora, events and output checks. It replaces the stale 29-task inventory. All source, Arabic, semantic and complex-core admission reviews remain pending.

**The current set is not yet diverse enough for the intended broad Arabic-agent evaluation.** Retrieval, source reasoning and local artifact work are well represented; complete application filling, browser interaction, clarification and cross-session memory are implementation gaps. A long document or a large tool-call count is not evidence of necessary complexity.

Construction annotations cover 69 current contracts. Changed or unreviewed contracts: `[]`. Counts describe implemented demands, not how many models passed them.

## Implemented demands and limits

| Capability / observable demand | Task count | Meaning and boundary |
| --- | --- | --- |
| Information retrieval | 69 | Complete retained documents; support still needs semantic review. |
| Multiple source documents | 41 | Input breadth; does not by itself prove planning or complexity. |
| Captured website content | 51 | HTML content is read as retained text. No browser navigation is offered. |
| Scheduled multi-turn corrections | 20 | Authored scope changes after saves; earlier and later outputs matter. |
| Workflow graph output | 13 | Graph structure is checked; real administrative dependencies need semantic review. |
| Local recovery | 7 | One mechanism throughout: saved data with lost acknowledgement. |
| Within-episode updates/recovery | 27 | Conversation/workspace state; no fresh-session memory handoff. |
| Partial official workbook population | 1 | Task 11 writes actual published sample data, but does not complete a valid application. |
| Numerical output label | 13 | Mixed extraction, published-example audit and calculation; not 13 novel rule-application problems. |
| Complete official application draft | 0 | No sufficiently specified complete form-filling task in the reviewed contracts. |
| Applicant-dossier review | 0 | The eight O3 labels below do not establish applicant cases. |
| Browser navigation / browser form interaction | 0 | No executable browser tools or website state in current task interfaces. |
| Agent-initiated clarification with a supplied reply | 0 | All user simulators are none; scripted updates are a separate capability. |
| Cross-session memory / workspace handoff | 0 | No second-session protocol is implemented. |

The 13 graph tasks measure planning artifacts, not live cross-agency execution. Task 40 supplies an actual prior model answer for review; it is useful artifact correction, but not a citizen dossier. Template population, template auditing, complete applications and applicant-case review are reported separately.

## Country coverage

| Country | Registered tasks | Conditional target floor | Concentration ceiling |
| --- | --- | --- | --- |
| AE | 13 | 8 | 16 |
| EG | 8 | 8 | 16 |
| JO | 9 | 8 | 16 |
| KW | 7 | 8 | 16 |
| LB | 10 | 8 | 16 |
| MA | 5 | 8 | 16 |
| QA | 9 | 8 | 16 |
| SA | 8 | 8 | 16 |

Country breadth does not remove common-source, authority or workflow-template dependence. Morocco and Kuwait remain below the conditional floor. Selection still requires real sources and legitimate inputs; no national procedure should be inferred from another country.

## Source and procedure dependence

There are 63 declared lineage labels for 69 packages; labels are not verified independent procedure families. Existing labels group Tasks 29/40, 11/20, 51/52, 22/25, 8/30/39. Identical retained sources are also shared across different labels (Tasks 23/32). Different captures of one source may have different byte hashes, so hash overlap is only a lower-bound reuse diagnostic. See the per-task JSON inventory for exact groups. Semantic family review remains necessary; split allocation remains deferred.

## Output labels need interpretation

Registered labels are `{'O1': 15, 'O2': 0, 'O3': 8, 'O4': 33, 'O5': 13}`. In particular, O3 is currently labelled application/dossier review, but its eight records actually perform the following work. These labels must not be used to claim eight applicant-dossier tasks. Classification changes require an explicit audit; existing task definitions and frozen runs are preserved here.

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

## Requirements before the next batch

Use the [next-batch capability plan](next_capability_batch.md). It gives concrete resource gates, runtime work, outputs and evaluation for the missing capabilities. Do not fill another ten slots with source-summary bundles when those gates remain unmet. A reserved slot stays unfilled until its evidence and executable capability exist.

Complex-core selection requires a documented necessary dependency chain, consequential branches or revisions, an inspectable outcome and a failure control that distinguishes the targeted ability. Human reviewers must still judge substantive complexity and ambiguity. Source length, country count, metadata tags and model failure cannot substitute for that review.

## Reproduce and inspect

`python scripts/audit_government_capabilities.py --write` rebuilds this page and [the per-task evidence inventory](capability_audit.json). `--check` verifies that both remain current. The [construction annotations](capability_review_annotations.json) bind reviewed contracts by hash and explain the eight O3 cases; new/changed contracts require renewed review. No model call or human grade is made by this audit.

[Task catalog](tasks.md) · [100-task plan](expansion_plan.md) · [Selection rules](task_selection_protocol.md) · [Historical six-country research matrix](coverage_matrix.json)
