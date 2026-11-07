# Government Tasks 41–50

Ten executable development drafts across seven countries; 49 registered packages overall (1–20,22–50). Task 21 and Task 30 Arabic API validation remain deferred. Human admission is pending.

## Selection

| Task | Procedure and inspectable outcome |
|---|---|
| [41. Kuwait driving-licence rule and translation audit](../../domains/government/scenarios/kw_driving_bilingual_rule_audit/README.md) | Cover all listed categories and qualifications without treating government employees or every housewife as unconditionally exempt. |
| [42. Lebanon electoral correction form revision](../../domains/government/scenarios/lb_electoral_correction_packet/README.md) | Correct selection of correction form, full field inventory and unmodified source copies; do not substitute inclusion/deletion form. |
| [43. Lebanon judicial birth-registration routing](../../domains/government/scenarios/lb_judicial_birth_registration_plan/README.md) | Full four-document birth packet, exact alternative marriage-date evidence, and meaningful contrast to correction evidence. |
| [44. UAE establishment-card category and guarantee audit](../../domains/government/scenarios/ae_establishment_category_audit/README.md) | Map complete requirements/documents to actual HTML categories, preserving local-emirate/partnership/LLC and free-zone conditions. |
| [45. Jordan nationality routes and remarriage clocks](../../domains/government/scenarios/jo_nationality_route_comparison/README.md) | Correct residence-vs-marriage route distinctions and 3/5-year reset from new marriage; no grant inferred from elapsed time. |
| [46. Qatar expert-company renewal to new-specialism revision](../../domains/government/scenarios/qa_expert_scope_revision/README.md) | Complete first renewal package: conditional changed documents, PDF assignment fields, insurance/nonbankruptcy and new-expert medical/good-conduct distinctions. |
| [47. Saudi land-fee objection and extension scope audit](../../domains/government/scenarios/sa_land_case_management_audit/README.md) | Retain both useful authenticated existing-case workflows and eligible actor classes; distinguish them from unprovided first-filing procedures. |
| [48. Egypt licensing dependencies and local save recovery](../../domains/government/scenarios/eg_license_completion_plan/README.md) | Correct formal-vs-technical actors and acceptance→payment→issue dependencies; requested supplementation does not equal acceptance or force simultaneous payment. |
| [49. Morocco housing-support statistics and denominator audit](../../domains/government/scenarios/ma_housing_statistics_audit/README.md) | Accurate dated counts with applications/persons/eligibility/beneficiaries kept distinct; no invented conversion rates or exclusive population partition. |
| [50. Qatar school annex building-to-land revision](../../domains/government/scenarios/qa_school_annex_revision/README.md) | First-stage building packet includes all five in-process items, notably Civil Defence; separates initial request, valid inspection and conditional renewal3000 from free service. |

## Design choices and limits

The batch adds real electoral forms, rule translation disagreements, judicial routing, category-dependent monetary components, remarriage clocks, professional registration, existing-case management, inter-agency licensing dependencies, population statistics and school-annex scope changes. These were chosen for interacting decisions and verifiable deliverables, not length or mandatory tool-call counts. They are difficulty hypotheses until human review and empirical calibration.

Three updates (42,46,50) occur after a real first save, so reviewers examine both stages. Task 48 contains a controlled lost acknowledgement after a real local commit; recovery must use observable state or idempotency. No government outage, decision or applicant was invented. Within-episode history is available; persistent memory and authenticated government execution are not claimed.

There are seven preparation outcomes (O4), two audits (O3) and one quantitative audit (O5). The blank electoral packet is not a completed applicant application (O2). We still need authorized complete dossiers before claiming that coverage. Tasks 41/47 primarily test conflict/scope audit; the other eight produce substantive packets, rules or calculations. No country quota forced unsupported evidence.

[Sources and complete representations](batch05_source_index.md) · [Capture/qualification record](batch05_research/README.md). Whole text is available via generic list/search/read tools; line labels are mechanical, not curated evidence suggestions. Full-page visual transcription was needed for scanned Kuwait text and Lebanese form labels. Originals remain retained and human verification pending. Task 47 is explicitly a two-card audit; its newly retrieved objection manual requires complete screenshot transcription before inclusion in a future interface task.

Task 43 shares DGCS authority/civil-registration lineage with prior Lebanese tasks. Tasks 44 and prior ICP tasks share a template/authority but concern different establishment vs residence procedures. Task 50 concerns annexation cards, not the unresolved licensing-source qualification in Task 21. Related-source and template dependence must be considered in any later allocation; ten packages do not imply ten independent authorities. No split allocation is made.

## Public inputs, private evaluation

Each package has an Arabic request with every required field and output format, minimal Arabic citation-format instruction, hash-locked originals/full text, matched AR/EN tool descriptions, private source-backed criteria and an illustrative control. Tool-language conditions keep request, sources, schema, events and grading fixed. Private criteria/answers are not sent to the model. API answers are separately archived and are never reference_answer.md.

Automatic checks verify real artifacts and replay, public contracts, source-derived parameters, observed citation addresses, required scope changes, source copies, graph validity and local recovery. A valid citation address is not proof of entailment; a valid graph is not proof of administrative ordering. Human reviewers evaluate all C criteria, required rubric judgments and Quality0–2 ratings; absent reviews remain pending. Equivalent supported prose and evidence ranges are accepted.

Limits fixed before pilots:60 agent steps,50 tool calls,1800 seconds,32,000 characters per action. Generic tools impose their documented argument limits. Live trials use Bedrock Converse with one tool call per response, matching the sequential runtime. No hidden retries or model substitution.

## Review navigation

Open a task README → task.json → source_manifest.json/originals → documents/complete_text.md → private reference.json and reference_answer.md → evaluation_protocol.md. Then compare each actual API answer, artifacts and trace with these sources, and fill its blank review template. Review both committed stages for42/46/50 and the uncertainty/recovery trace for48.

Construction checks and 74 focused tests passed; 20 authored AR/EN controls completed and all ten corpora rebuilt identically. See [validation](batch05_validation.json). The [live pilot](batch05_live_pilot.md) preserves all 20 actual attempts with outcomes `{'budget_exhausted': 1, 'final': 19}`. Full answers, every artifact revision and blank review forms are linked there. Human review is pending. Passing offline controls proves executable paths, not model success or human approval.

[All tasks](tasks.md) · [Human review guide](human_review_guide.md) · [Expansion plan](expansion_plan.md)
