# Government benchmark construction: reuse, adaptation and real evidence

Status: proposed construction blueprint, expanded at the user’s request from a Lebanon pilot to a multi-country Arabic government benchmark. The initial reuse audit was performed on 25 October 2026. Formal human scoring is deferred while coverage and source selection are planned. The planning update imports no tasks, creates no official procedures, and makes no model calls.

The current eight-country sourcing policy, deliverable bands and implementation sequence are in the [100-task construction plan](expansion_plan.md). Its [research audit](expansion_research/README.md) adds form/outcome evaluator inspection and explicit Qatar/Kuwait access limitations. This document retains the reuse methodology and initial audit findings; its historical sourcing observations are not new source verification.

## Goal and scope

Construct an Arabic government agent benchmark across several countries, task types and capabilities. The user specifically requires carefully selected complex tasks, including multi-turn interaction, planning, retrieval and memory. Civil registration and municipal services remain the pilot areas; identity/document services, business administration, residency, benefits and revenue are additional service areas to investigate, not verified task content.

The intended construct is completing a scoped information or preparation request using available evidence, tools and genuinely necessary interaction. Actual jurisdiction-specific evidence is required in every country. A saved local artifact is not an assumed connection to government transaction systems.

Task 1 is an implemented development pilot. It validates source access, tool-language conditions, observable model execution and evaluation plumbing. One procedure and two language conditions do not define domain coverage. The earlier two-task authoring batch was a manageable pilot, not a sampling plan or final benchmark size.

The [coverage matrix](coverage_matrix.md), its [structured specification](coverage_matrix.json), and the [task-selection protocol](task_selection_protocol.md) now define the proposed country/family/capability design. The [current candidate audit](candidate_shortlist.md) now provides 13 source-backed candidate records across six countries. The [first design batch](construction_batch.md) selects five for detailed construction; source/complexity/rights/review gates remain open, and no new task is admitted. Source availability is an admission requirement, but the easiest website to retrieve must not silently determine coverage.

## Three routes for task construction

| Route | Selection rule | What we preserve or build | Reason |
| --- | --- | --- | --- |
| Reuse an existing task | Its actual resources, jurisdiction, objective, language or translatability, permissions and evaluation fit the agreed scope. | Preserve dataset/version/task ID, original evidence and evaluation semantics; verify resources and execution. Record any interface conversion. | Avoid unnecessary recreation while keeping the origin and measured capability clear. |
| Adapt an existing task | Its task pattern is useful but language, resources, jurisdiction or interaction differ. | Record the original ID and every substantive change. Use actual evidence from the selected jurisdiction for its facts and rebuild the answer and evaluator. | Reuse prior design without importing another country's requirements or a mismatched score. |
| Author a new task from real sources | A documented coverage gap remains after checking reusable candidates. | Build a request and expected outcome from actual official documents, forms, or available authentic public questions; map each expected fact to evidence. | Cover local services for which no suitable task is available. |

Framework reuse is a separate decision. Reusing a tool schema or evaluator design does not make our task an imported example. Likewise, translating a foreign-government question into Arabic preserves its foreign jurisdiction. Changing its country name to another jurisdiction does not establish applicability there.

Do not set a direct-reuse/adaptation/new-authoring percentage in advance. The proportions depend on what eligible material exists. Substantial jurisdiction-specific authoring may be necessary; that is a finding to establish for each country, not a shortcut to generating arbitrary examples.

## What may be authored, and what must be evidenced

| Component | Construction rule |
| --- | --- |
| Official documents, forms, procedures, fees, deadlines and applicability | Use actual inspected resources. Missing evidence stays missing. |
| Existing benchmark question or authentic public FAQ | Reuse only with recorded origin, scope and applicable permissions; do not describe an authored question as a real citizen request. |
| New question wording | May be benchmark-authored around documented facts. Disclose that origin, including AI assistance. In dataset terminology this wording may be called synthetic even when its evidence is real. |
| Reference answer and evaluation rubric | May be authored, but every expected government fact must map to evidence. Review before admission; no answer checklist in the agent prompt. |
| Tool wrappers and local execution | May be implemented for real document retrieval or an explicit local artifact operation. Do not portray a local simulation as an official government API. |
| Applicant data | Do not invent citizens, records or personal documents. Leave fields blank unless legitimate task inputs are available. |
| Negative grader fixtures | Label them as deliberately incorrect software-test inputs. They are not official evidence or extra benchmark tasks. |

Task 1's Arabic request and rubric were authored; its DGCS documents were actually captured. It is a newly authored task grounded in real evidence, not a collected citizen conversation or an imported upstream task. This distinction must be explicit for future items too.

## Initial reuse audit

The [machine-readable inventory](reuse_inventory.json) records 11 candidates, inspection limits, primary links and reuse decisions from the initial Lebanon-focused audit. These historical findings are not a completed inventory for the expanded country slate. This is a bounded first scan, not an exhaustive literature review or endorsement of every candidate's quality. The existing [ten-benchmark walkthrough](../benchmark_basis.md) supplies earlier design analysis.

| Candidate | What was inspected | Proposed use and limit |
| --- | --- | --- |
| [POLIS-Bench](https://github.com/llllamp/POLIS-Bench/tree/a958b7abb53d7cb3dfb2903177f64955a6601fbf) | README, license and 42 complete policy-QA records from a partial test-file download. Chinese/English source text, question and reference. README states original documents/prompts remain private. | Policy-reading task structure; no executable tool trajectory in the sampled format. Other jurisdictions and unresolved source/data rights prevent direct local import. |
| [ZusWaveBench](https://github.com/kwikiel/ZusWaveBench/tree/aad2dc0c0083ee14ee376d4ec1571b0b056609f2) | All 48 released static Polish administrative cases, source index and README. Families include competent-authority identification, document interpretation, deadlines and letter rewriting. | Useful coverage ideas. Polish rules do not transfer to Lebanon; 23 rows have empty source lists and a reuse license was not verified. A source-list count alone also does not validate the remaining rows. |
| [IndicGovBench](https://github.com/Swapnil2095/IndicGovBench/tree/1ce28e3b36d0e583ba8244fc21131d396baab8be) | README, license and repository tree. The README proposes multilingual Indian public-service QA, but the inspected root contains only README, LICENSE and .gitignore. | Planning ideas, not a released task corpus available for import. |
| [tau-bench / tau2](https://github.com/sierra-research/tau2-bench), [ToolSandbox](https://github.com/apple-aiml-research/ToolSandbox), [Toolathlon](https://github.com/hkust-nlp/Toolathlon) | Fresh primary READMEs, license files where retrieved, plus earlier repository analysis of task/evaluator implementations. | Reuse task/environment separation, appropriate state checks, valid alternative paths, reproducible preparation and artifact evaluation. No local government dataset established by this inspection. |
| [BFCL](https://github.com/ShishirPatil/gorilla/tree/6ea57973c7a6097fd7c5915698c54c17c5b1b6c8/berkeley-function-call-leaderboard) | Pinned README/checker/license and a partial multi-turn task sample. Inspected examples use authored filesystem/report/log states. | Function and argument diagnostics; these sample documents are not official administrative evidence. Call accuracy is not full task success. |
| [AISA-ArabicFC](https://huggingface.co/datasets/TuwaiqAcademy/AISA-ArabicFC), [MAPS](https://huggingface.co/datasets/Fujitsu-FRE/MAPS), [MASSIVE-Agents](https://huggingface.co/datasets/AmazonScience/massive-agents) | Earlier repository walkthrough only; fresh Hugging Face retrieval was blocked. Exact candidate rows and relevant data permissions remain to be inspected. | Arabic/tool-language diagnostics and aligned-variant methodology; no verified local-government subset. MAPS family adaptations must retain upstream provenance. |

One inspected public-service dataset illustrates why reuse is not automatic: the [Zimbabwe expansion script](https://github.com/TerrorCoder/zimbabwe-public-service-dataset/blob/f4964ad1f539a59573c38c72d5cc8815f7ea74e5/scripts/expand_to_20000.py) generates 10,000 records with a fixed $50 fee, generated form IDs and mechanically varied processing times, while labelling provenance `web_extraction`. Those generated records are excluded as factual evidence under the user's constraint. A government homepage link and successful JSON validation do not establish the generated facts.

No directly reusable Lebanese Arabic government-agent task subset was verified in that initial scan; the new country scope requires an additional eligibility assessment rather than treating this result as a finding about every Arab country. This does not establish that none exists. GitHub web/raw access worked; GitHub API, Hugging Face and several search/paper endpoints were blocked. Unavailable resources are recorded as uninspected, not filled in from guesses. Software-license evidence is kept separate from rights to dataset records and original policy documents.

The [Arabic follow-up audit](upstream_arabic_examples.json) supersedes the initial access limit for MAPS and part of MASSIVE after the user published network changes. Actual AISA rows and MASSIVE paired inputs still require the observed CDN destination. These new findings do not retroactively change the initial inspection record.

## Coverage and sampling before expansion

Build the candidate pool from real official service catalogues, forms and eligible upstream task inventories. Record excluded services and missing sources as well as included ones, so website accessibility does not silently define the benchmark's scope.

For every candidate service/procedure family, record:

- Named jurisdiction, authority, actual service and source version.
- Existing benchmark/task match, proposed reuse route and why direct reuse is or is not possible.
- Observable user outcome: supported answer, or saved local preparation artifact.
- Evidence-supported challenge: requirements, conditional procedure, authority selection, cross-document reconciliation, missing information or artifact completeness.
- Expected facts and their exact passages; legitimate task inputs and unresolved gaps.
- Source availability, rights status, review effort and feasibility of executable evaluation.
- Scenario-family grouping, language variants and intended development/evaluation split.

Prefer candidates that add a distinct procedure or genuinely elicited capability. Do not create many paraphrases of the same DGCS procedure and count them as independent coverage. Do not assign every taxonomy ability to every task. A missing deadline in a real source can test uncertainty; an invented missing deadline cannot be presented as documentary evidence.

The proposed first country audit slate is **Lebanon, Jordan, Egypt, Saudi Arabia, the United Arab Emirates and Morocco**. This is a manageable design proposal spanning several jurisdictions and Arabic-language contexts, not a claim to represent all Arab countries. Actual procedural evidence has now been captured across all six proposed countries; source completeness varies by candidate. The initial development design slate covered five countries; the current ten-task set includes Morocco. See the task catalog for implemented scope and the expansion plan for future targets. Country selection and reviewer capacity must be revisited when the candidate evidence is known.

The matrix organizes six complex archetypes:

| Family | Required causal challenge | Intended observable outcome |
| --- | --- | --- |
| `GOV-F01` Conditional multi-source inquiry | Applicable conditions and document scopes change the supported answer. | A grounded answer that reconciles the relevant evidence without inventing missing rules. |
| `GOV-F02` Multi-turn consultation with consequential correction | A legitimate delivered update changes an earlier decision or saved output. Clarification is conditional on a genuinely missing consequential input. | Correct initial and revised outcomes, latest supplied information applied, and relevant unaffected state retained. |
| `GOV-F03` Dependency-based application preparation | Choosing forms or attachments depends on earlier evidence and decisions. | A saved, unsubmitted packet satisfying documented requirements and dependencies. |
| `GOV-F04` Cross-authority preparation | Distinct authorities provide necessary components with an evidenced dependency between them. | Correct transfer of information into local preparation artifacts without claiming government filing. |
| `GOV-F05` Rule-based calculation | A real applicable rule and legitimate inputs determine a calculation or calendar result. | Correct rule selection, units, computation and evidence-bounded explanation. |
| `GOV-F06` Interrupted preparation and recovery | A local failure or restored draft requires checking state and preserving completed work. | Recovery without duplicate, stale or lost artifact changes; injected local faults are labelled. |

These are archetypes to source, not six invented government procedures or automatic task assignments to each country. An unfilled cell remains a visible gap. An actual source may support an inquiry but no legitimate state-changing transaction; do not invent a citizen database to fill the gap.

A complex core task must contain a causal dependency: a later decision or output genuinely depends on an earlier observation, clarification, correction or state change. For each claimed capability, identify the event that elicits it and the check that would detect its absence. Prompt length, document count, an instruction to “plan,” or a large number of tool calls do not establish complexity. Accept alternative sufficient paths.

Memory initially means correct reuse of earlier observations and the current episode/workspace state. Do not create a memory score merely from a long context, ban valid rereading to manufacture difficulty, or claim cross-session persistent memory without a separate protocol. Multi-turn tasks need legitimate relevant inputs; dialogue must not be padded with unnecessary questions. Task 1 remains a baseline development pilot and does not automatically qualify as a complex core task.

Task 2's prior `transactional_action` label remains provisional. A saved, unsubmitted form/checklist can be a local artifact action with checks on the actual output. A prose explanation remains an inquiry. Neither demonstrates government submission. Select the outcome after inspecting a real municipal form and its instructions.

Set the construction batch size after measuring the eligible family pool and review capacity. Coverage targets are design constraints, not statistical sample-size guarantees. Set the eventual evaluation size after defining the desired comparisons and uncertainty reporting. Report proposed, sourced, implemented, reviewed and measured coverage separately. Country comparisons require overlapping task families and comparable conditions; a single easy family in one country and a hard family in another cannot isolate a country effect.

## Language, provenance and split rules

Treat **country, user-language variety, tool-documentation language and source language as separate dimensions**. Keep MSA question/answer as the initial common baseline. Vary Arabic versus English tool documentation in a separate controlled comparison. Later locally reviewed user-dialect variants should preserve jurisdiction, task facts, tool language, environment and scoring. A country is not a single dialect, and changing dialect must not change the procedure.

Preserve authentic source languages and record them; a French or English official document does not become an official Arabic document through benchmark translation. Record any translation separately and control or stratify source-language differences when comparing conditions. Neither translations nor tool-language conditions create independent service families.

Every task needs separate origin fields for the request, evidence, reference answer and tool implementation. The proposed provenance record includes upstream dataset/version/task ID where applicable, adaptation notes, official source identifiers and hashes, jurisdiction, rights status, review status and scenario-family identity. These are design requirements; this planning step does not change the frozen Task 1 schema.

Group overlapping procedures, paraphrases, translations and answer-revealing source bundles before assigning splits. Preserve upstream split/lineage information. Task 1 and closely derived variants stay development material because they have been publicly inspected and iterated. Public-source availability also means pretraining exposure cannot simply be ruled out; disclose the limits of contamination checking.

## Implementation sequence and deliverables

| Step | Concrete deliverable | Why it comes here |
| --- | --- | --- |
| 1. Audit reusable material | Initial inventory exists; next inspect promising actual rows and remaining accessible primary sources. Record include/adapt/exclude reasons. | Benchmark titles and README claims alone cannot justify import. |
| 2. Populate the defined coverage matrix | Audit actual services across the six proposed countries and six archetypes; attach source and reuse evidence to candidate cells. The design matrix exists, but most content is not yet sourced. | Select examples by intended coverage and evidence, with unresolved cells remaining explicit. |
| 3. Choose a pilot batch | For every selected jurisdiction-specific family, specify reuse route, upstream references, real local sources, necessary capability events and exact observable outcome. | Makes the construction work concrete and reviewable before authoring many prompts. |
| 4. Author candidate packets | Use the existing Sarj package format and minimal task-specific prompt. Add only needed tools, inputs, private reference criteria and checks. | Reuses the working execution model and avoids importing irrelevant simulator complexity. |
| 5. Review and validate | Source/Arabic/task review, positive and targeted negative evaluator fixtures, then appropriately frozen API pilots. Formal run scoring is deferred for now, not treated as already passed. | Separates constructing solvable tasks from claiming benchmark validity or model performance. |
| 6. Expand and freeze evaluation families | Resolve coverage gaps, group variants, fix evaluation protocol and protect the final evaluation set. | A small working pilot is not a complete dataset. |

Continue on `government-domain`. Research, inventory and proposed coverage live in `docs/government/`; new accepted task packets will live in `domains/government/scenarios/`. Existing Task 1 source/code snapshots and runs stay unchanged. Reuse the current runner while the task requirements are being established; a larger harness is not required for these construction decisions.

The original shortlist and ten-task development batch now exist. The next concrete deliverable is source/reuse auditing of the research slots in the [100-task plan](expansion_plan.md), followed by evidence-qualified selection. Every selected core task must pass the complexity and source gates. There is no commitment to synthesize all examples, directly import an unverified corpus, force every country/family cell to exist, or select a particular municipality before inspecting its evidence.
