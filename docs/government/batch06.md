# Government Tasks51–60

Ten executable development drafts across seven countries; 59 registered packages overall (1–20,22–60). Task21 source construction and Task30 Arabic API validation remain deferred by the user. No human approval or release admission is implied.

## Selected tasks

| Number | Task | Main work | Mechanisms |
|---|---|---|---|
| 51 | [Kuwait vehicle export route and fee model](../../domains/government/scenarios/kw_vehicle_export_fee_plan/README.md) | Quantity-dependent export fees and route plan | complete-source retrieval; dependency graph; original PDF copy |
| 52 | [Kuwait overseas renewal and linked-form mismatch](../../domains/government/scenarios/kw_vehicle_renewal_form_mismatch/README.md) | Overseas renewal and actual linked-form audit | complete-source retrieval; two committed scope stages; original PDF copy |
| 53 | [UAE tax-certificate fees, timing and guide precedence](../../domains/government/scenarios/ae_tax_certificate_fee_reconciliation/README.md) | Fee arithmetic, timelines and documented guide precedence | complete-source retrieval; checked CSV arithmetic |
| 54 | [UAE mosque construction-to-operation refund revision](../../domains/government/scenarios/ae_mosque_refund_scope_revision/README.md) | Construction versus operating-refund requirements | complete-source retrieval; two committed scope stages |
| 55 | [Qatar health complaint and professional-investigation routing](../../domains/government/scenarios/qa_health_complaint_routing/README.md) | Complaint authority, conditional evidence and disclosure boundaries | complete-source retrieval; dependency graph |
| 56 | [Qatar overseas-treatment companion and reimbursement boundaries](../../domains/government/scenarios/qa_overseas_companion_revision/README.md) | Companion-service revision and reimbursement boundary | complete-source retrieval; two committed scope stages |
| 57 | [Jordan lost versus damaged passport cost and approval model](../../domains/government/scenarios/jo_passport_replacement_cost_model/README.md) | Fee/guarantee model with conditional approval branches | complete-source retrieval; dependency graph; checked CSV arithmetic |
| 58 | [Lebanon foreign death registration and archival-copy routing](../../domains/government/scenarios/lb_foreign_death_record_routes/README.md) | Registration versus abroad/archival-copy routing | complete-source retrieval; dependency graph |
| 59 | [Saudi entity-to-VAT-group registration and verification boundaries](../../domains/government/scenarios/sa_vat_group_scope_revision/README.md) | Entity versus group registration, approval and verification | complete-source retrieval; two committed scope stages |
| 60 | [Egypt real-estate tax submission, payment and clearance plan](../../domains/government/scenarios/eg_property_portal_recovery_plan/README.md) | Submission, assessment, payment recovery and clearance gates | complete-source retrieval; dependency graph; actual local lost-acknowledgement recovery |

## Selection decisions and limits

The batch adds distinct vehicle, health-administration, tax-certificate, passport, archive and registration procedures. Tasks51/53/57 add numerical models;52/54/56/59 require consequential scope changes;51/55/57/58/60 require supported dependencies;60 exposes a controlled uncertain local save. These choices follow verified source content. No extra calls or text length is required to manufacture difficulty. See the [selection record](batch06_selection.json) for every task’s decisions and risks.

Kuwait export and renewal are related traffic procedures with different outcomes; treat them as one source/procedure cluster when splits are eventually designed. Tax, health and civil-registration tasks also require lineage review before admission. The whole corpus is development material; no split allocation is made.

There are no new completed-form tasks: the actual forms do not supply legitimate personal case facts. Copies/default-field audits count as preparation, not completed applications. Morocco sources tried here were insufficient or unavailable, so this batch adds no Moroccan task. Country/deliverable gaps stay visible in the [coverage plan](expansion_plan.md); quantity does not override evidence.

## Task components and execution

Each package defines an Arabic request and public output contract, minimal Arabic citation-format policy, source manifest, complete extracted documents, source locks, matched Arabic/English tool descriptions, local state/events, private reference criteria/example and exact structural/value checks. Generic tools list/search/read whole documents and inspect/save local workspace artifacts. The model chooses its evidence. No reference answer, private criteria or expected results are sent in API inputs.

Both language conditions keep the request, sources, identifiers, budgets, events and grading fixed. Conversation history provides within-episode context and the workspace records actual versions; persistent cross-session memory, live government portals and cross-agency execution are not claimed. Dependency graphs are planned artifacts, not executed administrative steps.

Runtime limits:60 agent steps,50 tool calls,1800 seconds,32000 characters per action. For this batch, frozen live settings were Bedrock `us.anthropic.claude-sonnet-4-6`, `us-east-1`,32768 output tokens per response,180-second timeout,5-minute prompt cache, one tool call per response and zero automatic retries. Arabic then English per task, at most two episodes concurrently. Every actual outcome is retained; these development observations are not a language-performance estimate.

## Evaluation and review

Automatic checks validate replay, actual saved bytes, required schemas, source-derived numbers, first/latest scope outputs, unchanged unknown inputs, original PDF copies, graph structure, observed citation addresses and local-save recovery. They do not establish legal completeness, citation entailment or correct administrative dependencies. Human review evaluates every private C criterion, content correctness, source support, boundaries, truthful communication and shared Quality0–2 ratings. Missing human reviews remain null/pending even when all software checks pass.

Open task README → task.json → source_manifest.json and originals → documents/complete_text.md → reference.json/reference_answer.md → evaluation_protocol.md. The reference is authored, not a model answer. After a live pilot, inspect its actual answer, all artifact revisions, native API calls and blank run-bound review template. Review both stages of52/54/56/59 and the local uncertain-save trace of60.

[Selected sources](batch06_source_index.md) · [Validation](batch06_validation.json) · [All tasks](tasks.md) · [Review guide](human_review_guide.md)

## Retained live trials

The [live pilot report](batch06_live_pilot.md) preserves all 20 attempts: `{'final': 20}`. 9/20 have no automatic required-check failures; semantic judgments remain pending. Task 59 additionally has one [matched pair after clarifying field types](task59_contract_followup.md), selected for its current package. Full actual answers, files, API calls and blank review forms are linked there.

## User-requested failed-condition reruns

[Ten requested reruns plus one transport follow-up](batch06_failed_reruns.md) repeat every currently failed condition with identical initial API inputs. 2/10 now have no automatic findings; original attempts and human-review status remain intact.
