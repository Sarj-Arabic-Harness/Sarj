# Scope and construction decisions

## Confirmed requirements

- Geography: multiple Arab countries. Lebanon was the initial pilot, not the boundary of the government benchmark.
- Coverage: several task types and genuinely elicited capabilities, explicitly including multi-turn interaction, planning, retrieval and memory. Core tasks must be carefully selected and complex.
- Pilot service areas: municipal and civil-registration administration. Broader government-service areas may be audited where actual evidence supports them.
- Construction strategy: reuse eligible tasks, adapt justified patterns, and author evidence-grounded tasks for documented gaps. The original two-slot pilot is not the final sampling frame.
- Source constraint: use actual documents, websites, or forms. Never synthesize missing source material or procedural facts to work around a failure.
- Team integration base: `full-agentic-loop-structure`. Domain work is isolated on `government-domain` in the existing checkout.

## Proposed initial country audit slate

The proposed slate is **Lebanon, Jordan, Egypt, Saudi Arabia, the United Arab Emirates and Morocco**. It spans several jurisdictions and language contexts while keeping the first source audit manageable. These are planning candidates, not confirmed coverage of all Arab countries. Task 1 remains the sole executable development task. The completed source follow-up now has candidate evidence in all six countries and five detailed-design priorities; source applicability, review capacity and task admission remain separate checks. No procedure, rule or service availability is inferred from a country’s inclusion.

The [coverage matrix](coverage_matrix.md) and [structured matrix](coverage_matrix.json) define six task archetypes and separate planned coverage from sourced, implemented, reviewed and measured tasks. The [selection protocol](task_selection_protocol.md) defines the capability and complexity evidence needed before admitting a core task.

## Decisions and reasons

| Decision | Reason | Implementation |
| --- | --- | --- |
| Separate development execution from independent admission. | A plausible service name is not evidence of its requirements; software registration does not imply source approval. | `coverage_matrix.json` separates the multi-country design from actual evidence status. DGCS captures support registered development draft `GOV-GI-LB-001-ar`; formal review is deferred. No additional country or service is claimed implemented. |
| Keep the original civil-registration inquiry and municipal preparation slots as pilot history. | They established a manageable starting point, but do not sample multiple countries or complex capabilities. | Preserve Task 1 as a baseline development pilot; select subsequent tasks through the expanded matrix and source/complexity gates. |
| Select municipal candidates by actual authority and source scope. | Municipal procedures cannot be assumed uniform within a country or across countries. | Greater Amman demolition is the first municipal expansion reserve; Saudi restoration and Moroccan certification evidence have separate limits. Record the exact authority and scope; no municipal task is admitted yet. |
| Separate civil-registration and municipal authorities. | Neither office's responsibility can be inferred from the broad domain label. | Review which authority issues the document, receives the application, and supplies each rule. |
| Preserve actual source bytes and explicit evidence locators. | Another reviewer must be able to check the basis of the answer. | Record source identity, retrieval time, content hash, passage/page, and applicable version before authoring expected facts. Observe source reuse limitations. |
| Do not infer an effective date from a retrieval date. | Website availability and the legal or administrative effect of a rule are different facts. | Unknown dates stay unknown. Scope a task to an identified source snapshot if broader current applicability cannot be established. |
| Do not invent applicant records, identity documents, fees, deadlines, official API endpoints, or older document versions. | The user's source constraint applies to substantive task inputs as well as the answer key. | Use actual public forms and documents. Leave personal fields blank unless legitimate task inputs are supplied. An old-version distractor must itself have real evidence. |
| Keep source-based preparation narrower than submission. | An actual blank form can support document preparation without assuming an online filing system or authority to act for a citizen. | Use only source-established fields and instructions; unresolved personal fields remain visibly unfilled. No submission, booking, payment, or citizen-record modification is authorized by this construction task. |
| Use official worked illustrations only with their origin explicit. | A real published numerical example supplies source-authored illustration values, not an authentic taxpayer/citizen record. | Preserve the original document, all inputs and printed answers, including errors. Benchmark-authored requests may audit its arithmetic; no altered figures or supposed real applicant are introduced. |
| Permit authored prompts and evaluation rules only when traceable to actual evidence. | A benchmark still needs a request and scoring specification; these must not introduce unsupported administrative requirements. | Link every expected fact and condition to a source passage. Identify rubric decisions as benchmark design rather than official procedure. |
| Use `0.5-draft` for accepted new task packets. | This is the shared contract for all five evaluation axes. | Reuse the existing template and package layout. Do not relabel the old fictional `0.4-draft` example as evidence for any real jurisdiction. |
| Keep MSA requests/answers and support matched Arabic/English tool documentation and error messages. | Changing only a declared tool-interface condition isolates that factor from administrative content, policy and scoring. | Arabic is primary and English the comparison. In revision 2, shared instructions and runtime limits are fixed Arabic and there is no added task context; original source content and schemas remain identical. Version/hash both catalogs and select explicitly per run. Later dialect variants remain separate and share the same scenario family. |
| Add conversation only when a legitimate missing fact or correction affects the outcome. | Multi-turn coverage requires useful interaction; message count alone does not measure clarification. | Specify the relevant supplied inputs, response rules, causal branch and check. Never invent applicant records or add irrelevant questions to increase difficulty. |
| Require causal complexity for core tasks. | Long prompts, many tools or many documents can still permit a simple lookup. | Identify the later decision that depends on an earlier observation, clarification, calculation or state change. Apply the [selection protocol](task_selection_protocol.md) and accept alternative sufficient paths. |
| Define memory through observable reuse of information and state. | Context length is not evidence of memory capability. | Check use of earlier observations, latest corrections and current local artifact state. Do not prohibit rereading to manufacture difficulty. Cross-session persistent memory requires a separate explicit protocol. |
| Keep country, dialect, tool language and source language distinct. | Changing them together prevents interpreting differences and can change legal applicability. | Start with shared MSA input/output; run dialect and tool-language comparisons separately. Preserve actual source languages and label translations. Do not infer one dialect per country. |
| Use task-family overlap when comparing countries. | Country differences are confounded if one country has only simple inquiries and another has complex workflows. | Report coverage gaps, task families and condition strata; do not claim country-level performance from an unmatched or single-family sample. |
| Keep the first packets in development. | Authoring, reviewer feedback, and validation will influence these packets. | Task 1 is `dev` with draft review status. Related procedures, variants, and translations share a leakage group for later split design; this public pilot must not become an untouched test item. |
| Keep semantic/source review separate from software tests. | A passing replay cannot establish the administrative truth or linguistic correctness of its expected answer. | Record source review, task review, reviewer calibration, and executable validation separately. |

## Unresolved decisions

1. Which actual service families in each proposed country have sufficiently complete official evidence and feasible independent review?
2. Which upstream tasks can be reused directly, which require jurisdiction-specific adaptation, and which coverage gaps justify new authored tasks?
3. Which candidates genuinely require the proposed capabilities and pass the complex-core selection gates?
4. What legitimate non-identifying inputs support branching conversations or corrections, and what actual preparation inputs can be used without inventing citizen data?
5. Which sources establish responsible authority, applicability, computation rules and exceptions; what remains absent or conflicting?
6. Which task-family and language strata have enough reviewed coverage to support the intended comparisons and final sample-size decision?
7. What source material may be retained and redistributed, and which qualified reviewers can assess each jurisdiction and language variety?

Formal human scoring for the Task 1 API pilot is deferred at the user’s request. This does not supply a completed score or block coverage planning.
The [civil-extract brief](civil_extract_candidate.md) records specific statements from captured DGCS documents. Its [executable package](../../domains/government/scenarios/lb_civil_extract_inquiry/README.md) and [execution decisions](task1_execution.md) define the local source-reading condition, tools, answer criteria, citation checks and optional API pilot. No verified current tariff, processing guarantee, municipal procedure, legal effective date, or human reviewer identity is asserted. Capture timestamps are not legal source dates.

If the municipal preparation slot cannot be supported, leave it blocked and present the specific evidence gap. Do not silently replace it with an invented service or different task.

## Construction planning update

The user has broadened the benchmark from a Lebanon pilot to several countries, task types and capabilities, with complex task selection as an explicit requirement. The [blueprint](benchmark_construction_plan.md), [coverage matrix](coverage_matrix.md), [selection protocol](task_selection_protocol.md) and [initial upstream inventory](reuse_inventory.json) guide expansion. The [current shortlist](candidate_shortlist.md) records 13 candidate entries across six countries. The [first design batch](construction_batch.md) selects five for detailed specification; no new runtime task or review approval follows from selection. Government evidence and applicant records must still be real. An authored question must be labelled as authored, not a collected citizen request. No source or frozen Task 1 run is changed by this planning update.
