# Arabic government benchmark construction

This directory records construction of a multi-country Arabic government benchmark. Lebanon municipal/civil-registration tasks supplied the initial development pilot. The working branch is `government-domain`, based on `full-agentic-loop-structure` at `b85315bc57a95a4ced88361a273cccbf50b512c8`.

The user expanded the benchmark to several Arab countries, task types and capabilities, with carefully selected complex tasks. The proposed first audit slate is Lebanon, Jordan, Egypt, Saudi Arabia, UAE and Morocco; it is not verified task coverage. The user also requires actual source material: missing, inaccessible, conflicting, or incomplete evidence must never be replaced with invented government facts, documents, procedures, or records.

Current status: **Task 1 revision 2.0 completed an actual Arabic/English tool-interface API pair with `gpt-6-astra`; both episodes passed automatic checks; formal human review and scoring are deferred at the user’s request while benchmark sourcing and reuse are planned**. See [live pilot 02](live_pilot_02.md) for final answers, exact API walkthroughs, usage and AI review notes. Six original DGCS resources are retained; four support this development task. The expanded source audit retains 13 candidate records across six countries and five construction priorities. Egypt attestation (`GOV-TA-EG-001-ar`) is now an executable development draft; the other four remain design work. Its [Arabic/English API pilot](egypt_attestation_live_pilot_01.md) completed with `gpt-6-astra`: two saved drafts and six passing automatic checks per episode. Semantic/Quality review and independent admission remain pending. Zero tasks have independent release admission. The historical guided-v1 pair remains separate, and a municipal solar-decision candidate now has captured evidence, with task selection still outstanding. The [revision rationale](task1_revision_2.md) explains the minimal Arabic prompt.

| File | Purpose |
| --- | --- |
| [Construction blueprint](benchmark_construction_plan.md) | Reuse, adaptation, real-source authoring, coverage and split decisions before adding more tasks. |
| [Current candidate shortlist](candidate_shortlist.md), [structured candidates](candidate_shortlist.json), [round2 source/access register](source_audit_round2.json) | Thirteen candidate records across six countries, exact evidence, content/access failures and open gates. |
| [First construction-design batch](construction_batch.md), [structured decisions](construction_batch.json) | Five construction priorities, one implemented Egyptian draft, reserves and remaining gates; no complex-core admission. |
| [Egypt attestation task](egypt_attestation_task.md), [software validation](egypt_attestation_validation.md), [actual API pilot](egypt_attestation_live_pilot_01.md) | Actual local guide revisions, consequential correction, retained MFA evidence, paired API exchanges and pending semantic review. |
| [Arabic benchmark follow-up](upstream_arabic_examples.json) | Actual MAPS versions/fields, MASSIVE gold records and AISA row-access limits. |
| [Historical first source audit](candidate_shortlist_round1.md), [first source register](source_audit.json) | Preserved first-pass Lebanese findings and pre-publication access failures. |
| [Exact upstream examples](upstream_examples.json) | Eight pinned example records across five benchmarks; task/evaluator patterns, rights limits and no direct factual imports. |
| [Initial reuse inventory](reuse_inventory.json) | Eleven inspected candidates, primary links, limits and inclusion/exclusion reasoning; no direct imports approved. |
| [scope.md](scope.md) | Confirmed scope, construction decisions, and unanswered questions. |
| [Coverage matrix](coverage_matrix.md), [structured matrix](coverage_matrix.json) | Six proposed countries × six task archetypes, capability contracts and explicit source/implementation gaps. |
| [Task-selection protocol](task_selection_protocol.md) | Causal complexity gates, observable evidence for each ability, legitimate inputs and admission rules. |
| [Historical Lebanon pilot slots](lebanon_pilot_coverage.json) | Preserved pre-expansion planning; these two slots are not the full sampling frame. |
| [review_register.json](review_register.json) | Explicit review status; no source or task approval is claimed. |
| [release_protocol.md](release_protocol.md) | Conditions for admitting sources, constructing packets, and validating development tasks. |
| [Civil-extract candidate](civil_extract_candidate.md) | Proposed inquiry, exact evidence locations, published fee discrepancy, and review gaps. |
| [Task 1 package](../../domains/government/scenarios/lb_civil_extract_inquiry/README.md) | Executable request, two read-only tools, source passages, reference answer and evaluation contract. |
| [Execution diagram](task1_execution.md) | Model/tool loop, memory, source collection and private grading boundary. |
| [Model API pilot](model_api.md) | Optional real-model command, secure configuration and retained evidence. |
| [Tool-language conditions](tool_language_conditions.md) | Arabic and English documentation/error conditions, fixed inputs, review requirements and paired API commands. |
| [Task 1 validation](task1_validation.md) | Actual checks, counts, local evidence exports and remaining independent reviews. |
| [First live API pair](live_pilot_01.md) | Actual model behavior, measured usage, technical comparison and separate human-review templates. |
| [Source register](../../domains/government/sources/manifest.json) | Retrieved source records, unresolved candidates, and the empty list of independently admitted sources. |

The existing [fictional government example](../../domains/government/README.md) remains a format illustration. Its invented municipality, documents, fee, and processing time are excluded from the Lebanese source register and candidate tasks.

The matrix defines 36 research cells, not 36 selected tasks. After the network publication, actual sources were inspected across the other five countries. The pool has 13 candidate records and five construction priorities. Egypt now has an executable F02 correction/state draft and two completed API episodes, with no clarification or planning claimed. After this execution gate, UAE identity routing is the next specification; the remaining four priorities need exact evidence maps and public/private specifications. Additional Arabic benchmark records were inspected with version/language limits recorded. Targeted source work for reserves continues separately. Formal human scoring remains deferred; software execution does not establish model competence or content approval.

The first task concerns the electronic individual civil extract, using the actual DGCS page, leaflet, blank form and civil-office entry. Their statements must be described within their source scope: differing published stamp amounts and unknown effective dates prevent claiming a verified current tariff. The Ministry at `www.moim.gov.lb` now redirects to accessible `moim.gov.lb`; two actual solar decisions and five original scan pages were captured. That supports a research comparison candidate, not a verified current application packet. The published official-domain access was verified by substantive source retrievals across the five additional countries and Hugging Face. Three newly discovered linked hosts—`procedures.idarati.ma`, `portal.gafi.gov.eg`, `us.aws.cdn.hf.co`—are in a further saved additive draft awaiting user save/publication.

Task 1’s package and original run snapshots remain intact. Egypt adds a registry entry, an opt-in `require_commit` event guard and API-runner support. Historical Task 1 input verification must use original commit `3e8b113` and its retained snapshots; current shared code must not substitute for the frozen historical version. The Egypt API pilot separately freezes commit `2a27200`.

The branch was renamed from `government-benchmark-lebanon` to `government-domain` at the user’s request. Generated API and software-run artifacts remain under ignored `runs/`; tracked reports preserve the measured summaries, while detailed local run links require the original workspace artifacts.
