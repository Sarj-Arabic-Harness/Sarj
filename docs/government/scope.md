# Scope and construction decisions

## Confirmed requirements

- Geography: Lebanon first.
- Service areas: municipal and civil-registration administrative services.
- First deliverable: a source-backed development inquiry and a source-backed preparation task, subject to evidence.
- Source constraint: use actual documents, websites, or forms. Never synthesize missing source material or procedural facts to work around a failure.
- Team integration base: `full-agentic-loop-structure`. Domain work is isolated on `government-domain` in the existing checkout.

## Decisions and reasons

| Decision | Reason | Implementation |
| --- | --- | --- |
| Separate development execution from independent admission. | A plausible service name is not evidence of its requirements; software registration does not imply source approval. | `coverage_matrix.json` tracks both slots. Actual DGCS captures now support registered development draft `GOV-GI-LB-001-ar`; admission remains pending independent review. The municipal slot has no package. |
| Start with a civil-registration inquiry and preparation of an unsubmitted municipal request. | This covers the shared inquiry and action/artifact tracks with a small reviewable batch. Two is an authoring batch size, not a representative sample of Lebanon. | Select exact services only after examining real authoritative material and, for preparation, an actual form or documented application structure. |
| Leave the municipality undecided. | Municipal procedures cannot be assumed to be uniform across Lebanon. | Record the named municipality, responsible office, applicant scope, and source applicability in the accepted packet. A candidate Beirut URL does not select Beirut. |
| Separate civil-registration and municipal authorities. | Neither office's responsibility can be inferred from the broad domain label. | Review which authority issues the document, receives the application, and supplies each rule. |
| Preserve actual source bytes and explicit evidence locators. | Another reviewer must be able to check the basis of the answer. | Record source identity, retrieval time, content hash, passage/page, and applicable version before authoring expected facts. Observe source reuse limitations. |
| Do not infer an effective date from a retrieval date. | Website availability and the legal or administrative effect of a rule are different facts. | Unknown dates stay unknown. Scope a task to an identified source snapshot if broader current applicability cannot be established. |
| Do not invent applicant records, identity documents, fees, deadlines, official API endpoints, or older document versions. | The user's source constraint applies to substantive task inputs as well as the answer key. | Use actual public forms and documents. Leave personal fields blank unless legitimate task inputs are supplied. An old-version distractor must itself have real evidence. |
| Keep source-based preparation narrower than submission. | An actual blank form can support document preparation without assuming an online filing system or authority to act for a citizen. | Use only source-established fields and instructions; unresolved personal fields remain visibly unfilled. No submission, booking, payment, or citizen-record modification is authorized by this construction task. |
| Permit authored prompts and evaluation rules only when traceable to actual evidence. | A benchmark still needs a request and scoring specification; these must not introduce unsupported administrative requirements. | Link every expected fact and condition to a source passage. Identify rubric decisions as benchmark design rather than official procedure. |
| Use `0.5-draft` for accepted new task packets. | This is the shared contract for all five evaluation axes. | Reuse the existing template and package layout. Do not relabel the old fictional `0.4-draft` example as Lebanese. |
| Keep MSA requests/answers and support matched Arabic/English tool documentation and error messages. | Changing only a declared tool-interface condition isolates that factor from administrative content, policy and scoring. | Arabic is primary and English the comparison. In revision 2, shared instructions and runtime limits are fixed Arabic and there is no added task context; original source content and schemas remain identical. Version/hash both catalogs and select explicitly per run. Later dialect variants remain separate and share the same scenario family. |
| Add conversation only when missing information is genuinely necessary. | A fully specified inquiry does not need an artificial user simulator. | A noninteractive packet omits `ask_user` and uses no simulator. Interactive variants require separately specified and validated interpretation. |
| Keep the first packets in development. | Authoring, reviewer feedback, and validation will influence these packets. | Task 1 is `dev` with draft review status. Related procedures, variants, and translations share a leakage group for later split design; this public pilot must not become an untouched test item. |
| Keep semantic/source review separate from software tests. | A passing replay cannot establish the administrative truth or linguistic correctness of its expected answer. | Record source review, task review, reviewer calibration, and executable validation separately. |

## Unresolved decisions

1. Independent review of the selected electronic individual-extract inquiry and captured source version is still required.
2. Which municipality and service provides an actual accessible form or documented preparation procedure?
3. Which sources establish authority and applicability, and what remains unstated or conflicting?
4. Who will independently review the administrative evidence and Arabic wording?
5. What actual task inputs can be used for a preparation task without inventing citizen data?
6. What source material may be retained and redistributed with the benchmark?

The [civil-extract brief](civil_extract_candidate.md) records specific statements from captured DGCS documents. Its [executable package](../../domains/government/scenarios/lb_civil_extract_inquiry/README.md) and [execution decisions](task1_execution.md) define the local source-reading condition, tools, answer criteria, citation checks and optional API pilot. No verified current tariff, processing guarantee, municipal procedure, legal effective date, or human reviewer identity is asserted. Capture timestamps are not legal source dates.

If the municipal preparation slot cannot be supported, leave it blocked and present the specific evidence gap. Do not silently replace it with an invented service or different task.

## Construction planning update

The user has deferred formal human scoring and requested a reuse-based construction plan before further task authoring. The [blueprint](benchmark_construction_plan.md) and [initial upstream inventory](reuse_inventory.json) now guide expansion. Existing two-slot planning is provisional; choose exact services and outcomes through a source-backed coverage matrix. Government evidence and applicant records must still be real. An authored question must be labelled as authored, not a collected citizen request.
