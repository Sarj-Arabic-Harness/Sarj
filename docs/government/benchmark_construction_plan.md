# Government benchmark construction: reuse, adaptation and real evidence

Status: proposed construction blueprint, informed by an initial source audit on 25 October 2026. The user has deferred formal human scoring and asked to plan benchmark construction before adding more examples. No upstream tasks were imported, no new government task was created, and no model calls were made for this audit.

## Goal and scope

Construct a Lebanon-first Arabic agent benchmark covering the agreed civil-registration and municipal services. The intended construct is completing a scoped information or preparation request using available evidence and tools. It is not general legal knowledge, static function-call prediction, or an assumed connection to government transaction systems.

Task 1 is an implemented development pilot. It validates source access, tool-language conditions, observable model execution and evaluation plumbing. One procedure and two language conditions do not define domain coverage. The earlier two-task authoring batch was a manageable pilot, not a sampling plan or final benchmark size.

The next milestone is a coverage and sourcing blueprint supported by inspected examples. Selecting the next municipal service follows that blueprint; it is not automatically whichever webpage is easiest to reach.

## Three routes for task construction

| Route | Selection rule | What we preserve or build | Reason |
| --- | --- | --- | --- |
| Reuse an existing task | Its actual resources, jurisdiction, objective, language or translatability, permissions and evaluation fit the agreed scope. | Preserve dataset/version/task ID, original evidence and evaluation semantics; verify resources and execution. Record any interface conversion. | Avoid unnecessary recreation while keeping the origin and measured capability clear. |
| Adapt an existing task | Its task pattern is useful but language, resources, jurisdiction or interaction differ. | Record the original ID and every substantive change. Use actual Lebanese evidence for local facts and rebuild the answer and evaluator. | Reuse prior design without importing another country's requirements or a mismatched score. |
| Author a new task from real sources | A documented coverage gap remains after checking reusable candidates. | Build a request and expected outcome from actual official documents, forms, or available authentic public questions; map each expected fact to evidence. | Cover local services for which no suitable task is available. |

Framework reuse is a separate decision. Reusing a tool schema or evaluator design does not make our task an imported example. Likewise, translating a foreign-government question into Arabic preserves its foreign jurisdiction. Changing its country name to Lebanon does not establish local applicability.

Do not set a direct-reuse/adaptation/new-authoring percentage in advance. The proportions depend on what eligible material exists. Under the Lebanon-first constraint, substantial local authoring may be necessary; that is a finding to establish, not a shortcut to generating arbitrary examples.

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

The [machine-readable inventory](reuse_inventory.json) records 11 candidates, inspection limits, primary links and reuse decisions. This is a bounded first scan, not an exhaustive literature review or endorsement of every candidate's quality. The existing [ten-benchmark walkthrough](../benchmark_basis.md) supplies earlier design analysis.

| Candidate | What was inspected | Proposed use and limit |
| --- | --- | --- |
| [POLIS-Bench](https://github.com/llllamp/POLIS-Bench/tree/a958b7abb53d7cb3dfb2903177f64955a6601fbf) | README, license and 42 complete policy-QA records from a partial test-file download. Chinese/English source text, question and reference. README states original documents/prompts remain private. | Policy-reading task structure; no executable tool trajectory in the sampled format. Other jurisdictions and unresolved source/data rights prevent direct local import. |
| [ZusWaveBench](https://github.com/kwikiel/ZusWaveBench/tree/aad2dc0c0083ee14ee376d4ec1571b0b056609f2) | All 48 released static Polish administrative cases, source index and README. Families include competent-authority identification, document interpretation, deadlines and letter rewriting. | Useful coverage ideas. Polish rules do not transfer to Lebanon; 23 rows have empty source lists and a reuse license was not verified. A source-list count alone also does not validate the remaining rows. |
| [IndicGovBench](https://github.com/Swapnil2095/IndicGovBench/tree/1ce28e3b36d0e583ba8244fc21131d396baab8be) | README, license and repository tree. The README proposes multilingual Indian public-service QA, but the inspected root contains only README, LICENSE and .gitignore. | Planning ideas, not a released task corpus available for import. |
| [tau-bench / tau2](https://github.com/sierra-research/tau2-bench), [ToolSandbox](https://github.com/apple-aiml-research/ToolSandbox), [Toolathlon](https://github.com/hkust-nlp/Toolathlon) | Fresh primary READMEs, license files where retrieved, plus earlier repository analysis of task/evaluator implementations. | Reuse task/environment separation, appropriate state checks, valid alternative paths, reproducible preparation and artifact evaluation. No local government dataset established by this inspection. |
| [BFCL](https://github.com/ShishirPatil/gorilla/tree/6ea57973c7a6097fd7c5915698c54c17c5b1b6c8/berkeley-function-call-leaderboard) | Pinned README/checker/license and a partial multi-turn task sample. Inspected examples use authored filesystem/report/log states. | Function and argument diagnostics; these sample documents are not official administrative evidence. Call accuracy is not full task success. |
| [AISA-ArabicFC](https://huggingface.co/datasets/TuwaiqAcademy/AISA-ArabicFC), [MAPS](https://huggingface.co/datasets/Fujitsu-FRE/MAPS), [MASSIVE-Agents](https://huggingface.co/datasets/AmazonScience/massive-agents) | Earlier repository walkthrough only; fresh Hugging Face retrieval was blocked. Exact candidate rows and relevant data permissions remain to be inspected. | Arabic/tool-language diagnostics and aligned-variant methodology; no verified local-government subset. MAPS family adaptations must retain upstream provenance. |

One inspected public-service dataset illustrates why reuse is not automatic: the [Zimbabwe expansion script](https://github.com/TerrorCoder/zimbabwe-public-service-dataset/blob/f4964ad1f539a59573c38c72d5cc8815f7ea74e5/scripts/expand_to_20000.py) generates 10,000 records with a fixed $50 fee, generated form IDs and mechanically varied processing times, while labelling provenance `web_extraction`. Those generated records are excluded as factual evidence under the user's constraint. A government homepage link and successful JSON validation do not establish the generated facts.

No directly reusable Lebanese Arabic government-agent task subset was verified in this scan. This does not establish that none exists. GitHub web/raw access worked; GitHub API, Hugging Face and several search/paper endpoints were blocked. Unavailable resources are recorded as uninspected, not filled in from guesses. Software-license evidence is kept separate from rights to dataset records and original policy documents.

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

The initial scope has two service areas and two possible outcomes; it does not require a complete cross-product. For example, source availability may support a civil-registration inquiry but no legitimate state-changing transaction. Report that gap rather than fabricating a citizen database.

Task 2's prior `transactional_action` label remains provisional. A saved, unsubmitted form/checklist can be a local artifact action with checks on the actual output. A prose explanation remains an inquiry. Neither demonstrates government submission. Select the outcome after inspecting a real municipal form and its instructions.

Set a pilot batch size after measuring the eligible family pool and review capacity. Set the eventual evaluation size after defining the desired comparisons and uncertainty reporting; the initial two tasks cannot estimate domain-wide accuracy.

## Language, provenance and split rules

Keep MSA question/answer as the initial baseline. Vary Arabic versus English tool documentation in a separate controlled comparison. Later user-dialect variants should preserve task facts, tool language, environment and scoring. Neither translations nor tool-language conditions create independent service families.

Every task needs separate origin fields for the request, evidence, reference answer and tool implementation. The proposed provenance record includes upstream dataset/version/task ID where applicable, adaptation notes, official source identifiers and hashes, jurisdiction, rights status, review status and scenario-family identity. These are design requirements; this planning step does not change the frozen Task 1 schema.

Group overlapping procedures, paraphrases, translations and answer-revealing source bundles before assigning splits. Preserve upstream split/lineage information. Task 1 and closely derived variants stay development material because they have been publicly inspected and iterated. Public-source availability also means pretraining exposure cannot simply be ruled out; disclose the limits of contamination checking.

## Implementation sequence and deliverables

| Step | Concrete deliverable | Why it comes here |
| --- | --- | --- |
| 1. Audit reusable material | Initial inventory exists; next inspect promising actual rows and remaining accessible primary sources. Record include/adapt/exclude reasons. | Benchmark titles and README claims alone cannot justify import. |
| 2. Build the service coverage matrix | Enumerate real Lebanese civil-registration and municipal service families against the outcome/challenge columns above. | Select examples by intended coverage and evidence, not an improvised sequence. |
| 3. Choose a pilot batch | For every selected family, specify reuse route, upstream references, real local sources and exact observable outcome. | Makes the construction work concrete and reviewable before authoring many prompts. |
| 4. Author candidate packets | Use the existing Sarj package format and minimal task-specific prompt. Add only needed tools, inputs, private reference criteria and checks. | Reuses the working execution model and avoids importing irrelevant simulator complexity. |
| 5. Review and validate | Source/Arabic/task review, positive and targeted negative evaluator fixtures, then appropriately frozen API pilots. Formal run scoring is deferred for now, not treated as already passed. | Separates constructing solvable tasks from claiming benchmark validity or model performance. |
| 6. Expand and freeze evaluation families | Resolve coverage gaps, group variants, fix evaluation protocol and protect the final evaluation set. | A small working pilot is not a complete dataset. |

Continue on `government-domain`. Research, inventory and proposed coverage live in `docs/government/`; new accepted task packets will live in `domains/government/scenarios/`. Existing Task 1 source/code snapshots and runs stay unchanged. Reuse the current runner while the task requirements are being established; a larger harness is not required for these construction decisions.

The next concrete deliverable is a candidate-family coverage matrix joined to this reuse inventory, followed by a justified batch selection. There is no commitment to synthesize all examples, to directly import an unverified corpus, or to select a particular municipality yet.
