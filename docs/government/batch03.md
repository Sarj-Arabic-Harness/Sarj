# Government Tasks 22–30

**Completion update (2026-11-08):** Task21 is now registered as a source-scoped multi-campus inventory audit, and Task30 Arabic returned a final API answer. See [the completion report](completion_live_pilot.md). Historical failures and source-access findings below remain unchanged.

Nine new executable development drafts, across seven countries. **Task 21 remains reserved and deferred at the user’s request.** The repository contains **29 registered tasks**, numbered 1–20 and 22–30. There is no completed Task 21 hidden in that count.

## Selection and outcomes

| Task | Country | Requested outcome and difficulty |
|---|---|---|
| [22. Kuwait residence-transfer direction revision](../../domains/government/scenarios/kw_residence_transfer_revision/README.md) | KW | Reverse the transfer direction after saving, changing evidence and signatory requirements while preserving unknown applicant data and original form. |
| [23. Qatar commercial-license construction-to-final plan](../../domains/government/scenarios/qa_commercial_license_staging/README.md) | QA | Reconcile construction/final/renewal stages, conditional documents, exceptions and operation boundaries across the full 56-page manual. |
| [24. Qatar pension-period purchase decision register](../../domains/government/scenarios/qa_pension_purchase_rules/README.md) | QA | Separate two benefits routes, salary bases, eligibility operators, deadline anchors, fees versus contributions, and a sourced unit conversion. |
| [25. Kuwait family-residence form and widget audit](../../domains/government/scenarios/kw_family_form_audit/README.md) | KW | Audit every actual PDF widget instance and default; preserve duplicated names, distinguish writable fields from authority, and compare issue/renewal requirements. |
| [26. Jordan foreign-marriage registration route revision](../../domains/government/scenarios/jo_marriage_registration_revision/README.md) | JO | Revise foreign Christian-marriage preparation to the Islamic-centre route without changing blank personal/form data. |
| [27. Saudi occupancy-certificate dependency plan and save recovery](../../domains/government/scenarios/sa_occupancy_dependency_plan/README.md) | SA | Construct a valid dependency graph with source-correct actors/precedence and resolve a real local lost-save response. |
| [28. Lebanon foreign-marriage registration classification revision](../../domains/government/scenarios/lb_foreign_marriage_revision/README.md) | LB | Change the husband classification, revising conditional documents and matching routes while distinguishing registration from copy requests. |
| [29. UAE residence-category eligibility and threshold reconciliation](../../domains/government/scenarios/ae_residence_category_rules/README.md) | AE | Reconcile three HTML category panels, OR/AND rules, income units and different 60-day clocks without mixing categories. |
| [30. Morocco administrative-receipt template digitization audit](../../domains/government/scenarios/ma_receipt_digitization/README.md) | MA | Digitize the actual receipt template and printed X examples while separating those examples from an unissued blank draft and preserving footnote conditions. |

## Why this batch

The prior batch concentrated on tax administration. This batch adds commercial premises, pensions, residency, marriage registration, occupancy certification and an administrative receipt form. Selection follows actual usable evidence and consequential distinctions, not a forced country quota or document length. Qatar and Kuwait now have executable drafts independent of the blocked school-premises candidate.

The source boundary is explicit in each request/package: these are document-based preparation, comparison and audit tasks. We have no authentic personal dossiers, so this batch does **not** claim O2 completed applications or live filing. It adds O3 audit outputs (25,30), O4 preparation (22,23,26,27,28), and O5 parameter/comparison outputs (24,29). Some are moderate procedural tasks; high difficulty and discrimination remain hypotheses to calibrate, not admissions earned by long documents.

Task22 and Task25 share Kuwait’s common residence PDF and authority lineage. Task30 reuses Task8’s full Moroccan circular/transcription for a different outcome. Preserve those relationships when grouping or splitting later. Nine instances do not imply nine independent source families. Split allocation remains deferred.

Three authored, consequential changes are delivered only after the first committed bundle (22,26,28). Task27 has an actual controlled local postcommit response loss. Full episode history and source rereads remain available: this tests within-episode state/recovery, not persistent memory. Administrative dependency planning is reviewed in Task27; it is not cross-agency tool execution. Open-ended clarification, long-term memory, dialect robustness and authenticated government workflows remain coverage gaps.

## Evidence and citation method

The [Tasks 23–30 Bedrock pilot](bedrock_tasks23_30_live_pilot.md) now retains 10 final responses, five protocol failures and one still-blocked Arabic condition (Task 30). All 16 conditions were attempted; this does not constitute human approval or full API completion for Task 30.

Task 22 now has a [completed construction check and fresh paired Bedrock pilot](task22_completion.md), with both normal finals and all model failures retained. Independent review remains pending.

An earlier [Bedrock Sonnet 4.6 pilot of Task 22](bedrock_task22_live_pilot_01.md)
checks the provider integration in both tool-language conditions. It is a
separate model cohort; its findings do not replace the earlier OpenAI runs or
constitute a completed semantic review.

Use the [source index](batch03_source_index.md) and [capture/selection record](batch03_sources.json). All originals are real official documents or responses with hashes. Blocked pages, thin error responses and damaged new Moroccan table extractions were excluded as task evidence. The Saudi task’s linked manual remains unavailable; the task is limited to the complete card. Qatar’s licensing manual has two entire-page transcriptions checked against original pixels, and still needs independent Arabic review.

Every source page/body is exposed through generic list/search/read tools. The Kuwait inventory is extracted from every actual widget; repeated field names are retained. UAE category associations come from all select values and matching HTML classes, including categories outside the question. No answer-selected evidence list is given to the evaluated model. It chooses both its claims and supporting page/line ranges.

## Runtime and evaluation

Each package has the natural Arabic request, minimal citation instruction, complete source corpus, source lock, reference bundle, private criteria, exact-check specification, evaluation protocol and thin shared-runtime bindings. The shared workspace creates real immutable files and verifies receipts/bytes; no tools read the private reference. AR/EN conditions change documentation and ordinary error language only.

Automatic checks cover reproducible observations, source/artifact integrity, seen citation addresses, file contracts, specified source-derived numbers/widget instances/printed examples, delivered revisions, confirmed final paths, and graph validity where applicable. They do not establish legal correctness, evidence entailment or full task success. Semantic criteria and Quality ratings require review of the actual first/final outputs. Private expected results deliberately avoid imposing unspecified JSON subfield naming on equivalent valid answers.

## Validation and pilot status

Construction/source integrity and matched-interface audits passed. All 18 paired authored controls passed. The full repository suite passed 806 tests; the subsequent archive-verifier extension passed three focused tests. The [live pilot](batch03_live_pilot.md) produced two normal finals with no deterministic failures; sixteen conditions were blocked by exhausted provider credit. Live validation is therefore partial. See the [validation record](batch03_validation.json) and [checksum archive](batch03_archive.json). **No human review, benchmark admission or semantic success is claimed.**

The declared batch limits are 120 agent steps, 110 tool calls, 2400 seconds and 32,000 characters per agent action/message, identical between AR/EN conditions. The larger action allowance accommodates the full 87-widget CSV without imposing a hidden truncation. Provider output-token and timeout settings are recorded separately in pilot evidence. No existing task budget is silently changed.

```bash
python -m unittest tests.test_government_workspace -v
python scripts/audit_government_tasks.py --check-index
python scripts/validate.py
```

**User sequencing update:** Task30 Arabic API validation is explicitly deferred alongside Task21. Continue construction in [Tasks31–40](batch04.md); all Task30 sources, implementation and attempts are preserved.
