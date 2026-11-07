# Government Tasks 31–40

Ten executable development drafts across eight countries. **Task 21 source resolution and Task 30 Arabic-tool API validation are deferred at the user's request.** Task 30's definition and English pilot remain intact. There are 39 registered packages: 1–20 and 22–40; no Task 21 is counted.

## Selection and consequential work

| Task | Country | Outcome and reason for selection |
|---|---|---|
| [31. Property prerequisites](../../domains/government/scenarios/qa_property_dependency_review/README.md) | Qatar | Diagnose the unsupported assumption that plan issuance always precedes first registration: the former requests a title deed. Preserve conditional heirs/agency documents, fees and unresolved prerequisites. |
| [32. Company closure revision](../../domains/government/scenarios/qa_company_closure_revision/README.md) | Qatar | Prepare full-company liquidation/deletion, then change to branch-only deletion. Remove stale requirements while preserving unknown inputs and legal-form distinctions. |
| [33. Student residence lifecycle](../../domains/government/scenarios/kw_student_residence_stages/README.md) | Kuwait | Link entry to first residence and renewal, preserving authority/signature differences and document-validity clocks without importing first-issue requirements into renewal. |
| [34. Nationality fee reconciliation](../../domains/government/scenarios/lb_nationality_fee_reconciliation/README.md) | Lebanon | Calculate four source-derived application/approval combinations and retain conflicting or potentially obsolete amounts without presenting a current bill. |
| [35. Infrastructure permit revision](../../domains/government/scenarios/sa_roadwork_scope_revision/README.md) | Saudi Arabia | Change roads to sidewalks; preserve team/approval/payment dependencies and conditional traffic planning while removing unsupported road-specific consequences. |
| [36. Replacement-card revision](../../domains/government/scenarios/jo_children_card_revision/README.md) | Jordan | Change damaged to lost identification card. Add the originating-office/police dependency and distinguish fees, stamp and conditional undertaking liability. |
| [37. Incorporation and name reservation](../../domains/government/scenarios/eg_incorporation_dependency_plan/README.md) | Egypt | Reconcile name-certificate timing, two electronic signatures and completion dependencies; recover a real controlled local lost-save acknowledgement. |
| [38. Visit-visa fee comparison](../../domains/government/scenarios/ae_visit_fee_reconciliation/README.md) | UAE | Calculate six billing combinations, separate guarantees from expenses, and distinguish kinship thresholds, entry validity and permitted stay. |
| [39. Administrative appeal workflow](../../domains/government/scenarios/ma_administrative_appeal_clocks/README.md) | Morocco | Model historical appeal/escalation branches with different 30/15/10-day anchors, without manufacturing dates or current legal operation. |
| [40. Actual prior-artifact audit](../../domains/government/scenarios/ae_residence_artifact_audit/README.md) | UAE | Audit the complete real Task 29 English-tool bundle: correct its ratio/citation defects, preserve correct values and distinguish prior model claims from official evidence. |

Country coverage follows usable evidence, not quotas. These are authored requests grounded in actual documents; no applicant identities, salaries, dates, approvals or government outages were invented. Task 40 uses real prior model files, not planted errors or an applicant dossier. Task 34's combinations and Task 38's billing months are requested calculations, not fictional people.

Seven primary preparation outcomes (O4), two numerical audits (O5) and one actual artifact audit (O3) add procedural variety. This does **not** fill the O2 completed-application gap: there are still no authorized complete applicant dossiers. Complexity comes from interacting conditions and inspectable outcomes, not required call counts. Difficulty/discrimination remain hypotheses until reviewed and empirically calibrated; 30–60 lines can contain meaningful decisions, and a 56-page document alone proves no difficulty.

## Source choices and limits

[Source index](batch04_source_index.md) links every retained original and complete representation. [Capture/qualification record](batch04_sources.json) distinguishes selected resources from discovery, rejection, maintenance and failed responses. HTTP 200 was not treated as proof of content: Morocco's consular rejection, old GAFI soft404, UAE tax maintenance, and a PDF-looking GAFI URL returning homepage HTML are excluded. The linked GAFI golden-license guide was blocked; no golden-license task was improvised. Saudi linked manuals are not retained procedure evidence, so Task 35 is explicitly card-scoped.

Task 32 reuses Task 23's whole MOCI guide, with entire-page visual transcriptions 39,44,45 to repair reading order; old captures/tasks are unchanged. Task 39 reuses all 14 pages of Task 8/30's historical circular and keeps its known unreadable-emblem limitation. Task 40 retains the whole prior three-file output with byte hashes and the whole ICP source; its prior model data is explicitly non-authoritative. These tasks share lineage groups with their predecessors and are not independent source families. No train/test allocation is assigned.

Every model sees generic list/search/read access to complete retained documents and chooses its own evidence. Source line labels are mechanical. Private references and controls never enter API inputs. New UTF-8 extraction supports whole real artifacts; the CSV evaluator supports public compound row keys such as mode+months, without imposing a hidden identifier.

## Public contracts, execution and evaluation

Each package includes the Arabic request, minimum Arabic citation-format instruction, complete resources, provenance/hash locks, matched AR/EN tools, private criteria/reference bundle, evaluator and review protocol. AR/EN change only tool documentation/error language; identifiers, data, events, budgets and grading are identical. Required JSON keys/types and joint latest-bundle delivery are stated publicly. No context paragraph gives the source-derived solution.

Three scope changes (32, 35, 36) arrive after the first real committed bundle. Check both stages, not just the latest answer. Task 37's controlled postcommit response loss has observable state and an idempotent recovery path. Full conversation history remains available; these test within-episode tracking, not persistent memory. Dependency graphs are plans, not claims of cross-agency execution or completed official actions.

Automatic checks verify actual files/replay, parseable contracts, specified source-derived values, observed citation addresses, graph validity, delivered changes and confirmed final file paths. Source entailment, correct actors/conditions, completeness, Arabic quality and legal scope require human review. A correct graph topology or valid citation cannot substitute for that review. Independent source, rights and bilingual admission reviews are separate and pending.

Declared limits, fixed before pilots: 60 agent steps, 50 tool calls, 1800 seconds and 32000 characters per action/message, identical in both languages. The authored feasible paths use 4–11 calls; these controls prove execution paths only. Baseline API settings and actual failures will be retained separately; no automatic retry-until-pass.

## Status and review navigation

**Follow-up:** after credential renewal and the provider tool-call repair, the [six fresh trials for Tasks 31, 33 and 37](batch04_single_call_reruns.md) are retained separately. The original cohort and [expired-token diagnostics](batch04_protocol_recovery.md) remain unchanged.

Construction, source/interface checks and 20 paired authored controls passed. The [live pilot](batch04_live_pilot.md) preserves 14 normal finals and six protocol stops across 20 actual attempts. Full-suite validation is recorded in [batch04_validation.json](batch04_validation.json). The [Task 32 grading correction](batch04_task32_regrade/README.md) preserves the original results. Human approval and full semantic success remain pending. See [construction status](batch04_construction.json). Review each linked README → task.json/public request → source originals/full text → private criteria/reference → evaluation protocol. Actual model outputs belong in the pilot archive, not in reference_answer.md.

[All tasks](tasks.md) · [Human review guide](human_review_guide.md) · [Expansion methodology](expansion_plan.md)
