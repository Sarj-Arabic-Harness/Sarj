# Government batch08 — reserved Tasks71–80

Ten executable development packages are implemented. Tasks71–73 use authentic official forms and separately labelled fictional cases, explicitly authorized by the user on 2026-11-08. Their [qualification record](batch08_research/forms71_73_qualification.md) records this clarification and the full development boundary. Government documents, rules, signatures, responses and transactions are not synthesized.

| Slot | Implemented work | Source/capability boundary |
|---|---|---|
|[71](../../domains/government/scenarios/kw_vehicle_cancellation_form/README.md)|Fill and correct Kuwait’s original vehicle-cancellation PDF|Explicitly fictional owner/vehicle/insurance; 41 native fields, Arabic rendering and saved-file verification; official-only sections stay blank.|
|[72](../../domains/government/scenarios/jo_family_replacement_form/README.md)|Fill and correct Jordan’s original family-book replacement PDF|Explicitly fictional registered family, including a foreign spouse’s personal number; original flat form and caller-selected placements.|
|[73](../../domains/government/scenarios/eg_payroll_complete_workbook/README.md)|Populate and correct two complete supplied accountant records in ETA’s 2026 workbook|Explicitly fictional ledger data; correct column codes, types, conditional blanks and scoped correction. No statutory tax calculation or fabricated authority response.|
|[74](../../domains/government/scenarios/ae_published_expense_case_review/README.md)|Audit an actual FTA expense case, reconcile expense classifications/totals and flag its malformed salary figure|Official demonstration statements and solution; not a real taxpayer dossier. The observed typo is original, not injected.|
|[75](../../domains/government/scenarios/ae_restructuring_case_review/README.md)|Review actual restructuring examples, then switch cases and flag ambiguous actor/deduction wording|Preserve original tables and distinguish a reasoned proposed reading from an unavailable official erratum.|
|[76](../../domains/government/scenarios/jo_death_browser_packet/README.md)|Navigate CSPD's retained homepage to its death service and original form, then reconcile evidence and timing branches|Real Chromium navigation/download; static captured pages, no live service or filled applicant form.|
|[77](../../domains/government/scenarios/sa_security_browser_packet/README.md)|Navigate ZATCA developer/technical/security pages and download the actual security standard|Derive a dependency-aware QR/hash/identity review packet; no invented invoice, secret or cryptographic test result.|
|[78](../../domains/government/scenarios/qa_higher_education_handoff/README.md)|Clarify licensing scope, revise creation to cancellation, then recover the latest scope in a fresh conversation|Finite editorial preferences, actual saved files, no institution facts or completed administrative actions.|
|[79](../../domains/government/scenarios/qa_title_replacement_handoff/README.md)|Clarify title replacement/map choice, revise lost to damaged, and recover the latest scope despite a stale handoff pointer|Actual old/new revisions; stale writes are rejected without mutation. No forced bad call if the agent checks state first.|
|[80](../../domains/government/scenarios/ae_interest_carryforward_calculation/README.md)|Recompute a published two-year interest limitation/carryforward case and recover a lost save acknowledgement|Published solution remains visible. Check reconstruction and state consistency, not unseen arithmetic reasoning.|

## Choices and evaluation

Continue on `government-domain`. Each scenario owns its Arabic request, original-source manifest, complete derived corpus, hash binding, private criteria, reference example, artifact contract and evaluation protocol. Generic operations live in the shared workspace modules; browser/handoff profiles expose only their relevant task-local paired tool catalogs. English/Arabic descriptions and error prose vary; names, schemas, sources, Arabic request, budgets and grader do not.

Whole sources remain available. The browser profile requires visiting/downloading a source before its complete page/line text is readable. The model chooses its evidence ranges. No answer-selected citation index is introduced.

The new browser uses actual Chromium over original retained HTML and byte-verified original downloads. Scripts, external assets, form submission and unretained URLs are disabled. This supports static DOM navigation and discovery, not arbitrary JavaScript websites or authenticated services. Engine and Playwright versions are recorded. Regrading browser traces needs a compatible recorded engine; changed DOM observations are not silently accepted.

The handoff driver starts a new native API conversation after `finish_session`. Fixed public instructions/tools remain; earlier messages, tool results and reasoning do not. The second request supplies only its new instructions. Workspace files and retained sources persist externally. Exact native requests, boundary metadata and later workspace reads are checked. Reading the old conversation from a hidden memory tool is impossible because no such tool exists.

```mermaid
flowchart LR
  A[Arabic request] --> B[Finite scope clarification]
  B --> C[Retrieve evidence and save revision 1]
  C --> D[Delivered correction and revision 2]
  D --> E[End first conversation]
  E --> F[Fresh conversation: new request only]
  D --> W[Actual local files]
  W --> G[Recover latest scope and evidence]
  F --> G
  G --> H[Save downstream plan]
  H --> I[Replay, artifact checks and human review]
```

Task80 reuses the tested committed-save/lost-acknowledgement fault. Task79 supplies an actually existing outdated revision pointer; the workspace's existing compare-and-swap rule rejects a stale save. This is local artifact/concurrency recovery, not a government outage. Tests cover both detecting a stale write and recovering before attempting one.

The ten packages span six countries. The original seven supply published-case audits, browser navigation, clarification, two actual handoffs and numerical reconstruction. Tasks71–73 add two complete applicant PDF drafts and a complete supplied-ledger workbook, each with a correction and actual saved-file inspection. These are distinct scopes: a filled local file is not an accepted government transaction, and ledger transfer is not tax computation. Their dependency chains and source overlap remain subject to independent complexity/admission review.

Tasks74 and80 share the same full guide and lineage group. Task75 uses another guide from the same authority. Task77 shares the e-invoicing authority/topic with Task15. These are dependence warnings, not proof of independent families. The UAE now reaches the conditional16-task concentration ceiling; subsequent sourcing should broaden other countries/capabilities. Morocco remains below the country floor; Kuwait now has eight registered drafts.

Software checks distinguish infrastructure completion, trace/artifact integrity, citation-address validity and exact numeric fields. Human reviewers still judge every substantive criterion, claim support, Arabic, temporal scope, rights and benchmark admission. A clean API run does not establish success; `task_success` stays null until review. The [pilot report](batch08_live_pilot.md) links exact answers, actual files, frozen inputs and blank digest-bound review forms.

The separate [Tasks71–73 pilot](forms71_73_live_pilot.md) retains exact API inputs, answers, artifacts and blank review forms. The earlier seven-task report and its frozen records remain unchanged.
