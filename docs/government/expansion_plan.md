# Government benchmark construction and evaluation plan

**Decision: build a source-qualified, varied 100-task benchmark, then use controlled evaluations to design the Arabic harness.** This is the construction method and selection policy. It does not claim that 100 eligible tasks, applicant records or completed human reviews already exist. The 79 registered packages remain development material, including Task 1 as a baseline; the target is one baseline plus 99 complex tasks, subject to review.

This revision replaces the fixed six-country/archetype quotas from [the earlier allocation](https://github.com/Sarj-Arabic-Harness/Sarj/blob/c3f14ea/docs/government/expansion_plan.md). Their specificity exceeded the source evidence. It builds on the [initial ten-task research audit](expansion_research/README.md), [Tasks 11–20](batch02.md), existing reuse work, and pinned WorkArena, WebArena and tau2 evaluator code. **The 5 November [Qatar/Kuwait retry](qa_kw_source_audit/README.md) retrieved actual procedure cards and PDFs after the environment update. Candidate qualification and review remain pending; some endpoints still return errors.**

The [structured plan](expansion_plan.json) owns numerical goals, research priorities and phases. Run `python scripts/plan_government_coverage.py --check` to validate it and the generated tables. Targets organize research; they never override evidence, solvability or review gates.

## Current capability audit and revised next batch

The [current capability audit](coverage_matrix.md) covers 79 registered packages. Batch08 implements two complete applicant PDF drafts and one supplied-ledger workbook, two retained-page browser tasks, two finite agent-initiated clarification protocols and two cross-session handoffs. These are executable demands, not human admission decisions. No real applicant-dossier task or complete browser-form interaction is established; registered O3 labels include published demonstrations and template/prior-artifact reviews.

The [next-batch gates](next_capability_batch.md) retain the prospective selection rationale; [Batch08](batch08.md) records the implemented outcomes and limitations. Tasks71–73 became possible after the owner's explicit authorization of separately labelled fictional applicant/ledger inputs, while every government form, instruction and rule remains authentic. The task and source-family diversity gates still apply.

## 1. What we are trying to measure

Measure whether an agent completes a legitimate Arabic government-service information or preparation request using authentic resources, appropriate tools and necessary interaction. Measure **correct outcomes and the observable capabilities needed to achieve them**. Fluent Arabic, many calls, a long answer, or a saved summary alone are insufficient.

The initial ten-task audit exposed an output imbalance: seven tasks produced advice/guides, two produced reference packets, and one audited arithmetic. None filled an application or checked a supplied applicant dossier. The second batch adds actual structured-document work, artifact review and preparation; current totals appear below. Corrections/recovery remain genuine demands in some tasks, but do not change the output type. The revised selection unit has four independent axes:

**Jurisdiction × actual service/procedure × primary deliverable × elicited capabilities.**

Also record authority, original source language, interface/modality, input provenance, difficulty mechanism, procedure/source lineage and review status. These are not interchangeable: Arabic does not mean one jurisdiction; a government PDF is not a personal case; a form with an Arabic heading does not establish Arabic interaction difficulty.

Count distinct procedure/outcome problems. Paraphrases, dialect/tool-language conditions, repeated model runs, corrections or a memory/recovery wrapper around the same problem remain linked variants. If review shows two seeds duplicate a procedure/outcome, preserve their evidence but replace the duplicate counted slot. Existing GOV-F01–F06 metadata stays intact for compatibility; it no longer stands in for deliverable diversity.

## 2. Countries: include Qatar and Kuwait without inventing coverage

The sourcing slate is **Lebanon, Jordan, Egypt, Saudi Arabia, UAE, Morocco, Qatar and Kuwait**. Qatar/Kuwait extend the audit to distinct jurisdictions the user identified as relevant; no procedure is transferred from another Gulf country by analogy. Existing six-country resources make useful starting material, not a reason to exclude the other two or give Lebanon a fixed bonus.

<!-- countries:start -->
| Country | Registered packages | Conditional floor | Concentration ceiling | Source status |
| --- | --- | --- | --- | --- |
| Lebanon | 10 | 8 | 16 | Retained sources; new selection and human review pending |
| Jordan | 11 | 8 | 16 | Retained sources; new selection and human review pending |
| Egypt | 9 | 8 | 16 | Retained sources; new selection and human review pending |
| Saudi Arabia | 9 | 8 | 16 | Retained sources; new selection and human review pending |
| UAE | 16 | 8 | 16 | Retained sources; new selection and human review pending |
| Morocco | 5 | 8 | 16 | Retained sources; new selection and human review pending |
| Qatar | 11 | 8 | 16 | Retained sources; new selection and human review pending |
| Kuwait | 8 | 8 | 16 | Retained sources; new selection and human review pending |
<!-- countries:end -->

Use a **conditional floor of eight qualified tasks per country**, then select the remaining 36 by evidence quality and uncovered needs, with a **concentration ceiling of 16 per country**. Eight is a practical coverage floor, not a power calculation; the ceiling prevents one easy-to-source jurisdiction from dominating. Seek at least three deliverable types and three distinct authority/procedure clusters per country. Neither rule forces every country/service/deliverable combination to exist.

The 64 + 36 rule is a selection policy, not a final country allocation. If a country lacks eligible resources, case inputs or reviewers, show the shortfall and revise the declared scope before release; do not silently move slots or write filler. Four of the eight countries are Gulf jurisdictions. Report regional concentration and the actual task mix; this set is not statistically representative of the Arab world and does not support simple country rankings.

## 3. Deliverables: what the agent must actually produce

Assign one primary deliverable per task. The preferred counts sum to 100; bands allow evidence-qualified selection without forcing unsuitable tasks into a slot. Other axes can overlap and do not increase the base-task count.

<!-- outputs:start -->
| Primary deliverable | Preferred count | Selection band | Registered |
| --- | --- | --- | --- |
| O1: Supported advice or guide | 18 | 15–20 | 17 |
| O2: Completed official-form draft | 18 | 15–20 | 3 |
| O3: Application or dossier review/correction | 18 | 15–20 | 10 |
| O4: Preparation bundle or dependency artifact | 32 | 25–35 | 35 |
| O5: Reproducible calculation or numerical audit | 14 | 10–15 | 14 |
| **Total preferred / registered** | 100 | Bands are selection goals | 79 |
<!-- outputs:end -->

Advice remains useful but is capped so the benchmark cannot again become mostly guide writing. Forms and dossier review receive explicit space because they add document extraction, conditional field handling and verification. Preparation bundles receive the largest share because they can combine real forms, attachments and dependencies without official submission. Numerical work remains a separate, substantial stratum; distinguish rule application from source-answer-visible auditing and seek at least eight legitimate rule-application cases.

A saved guide remains O1. A set of blank forms remains O4, not O2. Reviewing the government's instructions remains O1/O5, not O3 applicant-dossier review. Reopening a form from the same seed procedure is useful for a prototype or variant, but is not automatically another independent base task.

Civil registration and municipal services remain initial priorities. Also source business/professional administration, residence/consular procedures, revenue/fees and benefits. Require evidence before assigning a service label; do not assume every country offers equivalent forms or workflows. Review primary-authority/source concentration alongside country totals. Preserve sufficiently specified substantive outcomes in at least 80 tasks; cap tasks whose principal answer is unresolved insufficiency/conflict at 20. Authentic bounded unknowns may occur in otherwise solvable tasks.

## 4. Form filling and dossier review: the data and execution contract

These are explicit benchmark activities, but **a blank official form plus instructions does not supply the applicant facts needed to complete it**. Tasks71–73 now implement complete local drafts using original forms and fully specified, explicitly fictional inputs authorized by the owner; they do not establish official acceptance or human-verified legal correctness. The retained Jordan birth form, Lebanese identity forms and newly retrieved Kuwaiti residency form make this concrete: they include personal data, signatures and official-use sections. The second batch retained an actual Egyptian payroll workbook, but its missing/invalid case inputs prevent claiming a fully completed payroll application; Task 11 explicitly evaluates partial transfer and gap identification.

For each candidate distinguish four origins:

| Input | Acceptable origin | Treatment |
|---|---|---|
| Procedure, rule, fee, form and document requirements | Actual official publication with retained bytes, version/scope and readable content | Preserve original meaning/language; review extraction and effective-date claims. |
| Applicant/company/case facts | Legitimately supplied records, permitted public non-sensitive records, official published examples; for Tasks71–73, explicitly authorized and labelled fictional fixtures | Record provenance and suitability. Keep fictional fixtures separate from official sources and real-person claims. The agent may not invent missing inputs or approvals. |
| Request wording and choices | Authored natural Arabic instructions and legitimate task-level scope/output choices | Label as authored, not an official source or claim about an actual person's status. |
| Local drafts, notes and failures | Actual generated workspace artifacts and declared local runtime behavior | Record who/what created them and actual state. Never portray them as government records or outages. |

Redaction removes facts; it does not license replacing them with fictional values. If a necessary field was removed or never supplied, it is not a supported fillable field. Partial preparation can be valid when explicitly requested, but cannot fill the completed-form quota. Public worked examples can support a task, but disclose answer visibility and reject trivial copying as complex-core evidence. A real case must be available reproducibly to the evaluator and authorized agent, not only to the author.

For O2, define completion over **all applicant-completable fields required for the documented scope**, with authentic rules for inapplicable, missing and protected fields. Leave signatures, stamps and official-use fields untouched unless the task has a legitimate supported operation; do not forge declarations. The output is a saved draft, never a claimed government filing. Inspect both structured field values and the rendered file: Arabic directionality, encoding, readable text, dates, checkboxes, field boundaries and preserved identifiers matter.

For O3, inspect a legitimate actual dossier or a real prior task artifact with explicit origin; provide necessary rules and source documents. Evaluate correct findings, missed issues, false accusations, justified corrections and preserved valid content. A planted error used in a software negative control remains a labelled control, not evidence of a real government's or applicant's mistake.

Use actual PDF/office forms first. Generic tools may inspect, fill and save supported fields; they must not choose the correct category, fill answers from private references, or silently repair the agent's decisions. Optional browser-form tasks require a reproducible official sandbox or faithful, reviewed local representation of documented fields/behavior, explicitly labelled local. A screenshot/manual alone is not an executable portal. Browser and document variants are separate interface conditions; do not confound them with Arabic-versus-English tool descriptions. Live logins, payments and government submissions are outside this release scope.

## 5. Complexity and capabilities must have failure-sensitive checks

Each complex-core task needs interacting consequential decisions and an observable dependency: a later choice or output relies on earlier evidence, legitimate input, computation or state. Reject complexity created only by extra text, unrelated lookups or required tool counts. Accept efficient sufficient solutions and alternative correct orderings. Do not require chain-of-thought disclosure.

<!-- capabilities:start -->
| Capability | Minimum task goal | Minimum country goal | Required evidence |
| --- | --- | --- | --- |
| retrieval_grounding | 100 | 8 | All tasks; authentic observed evidence and semantic support, not valid markers alone. |
| multi_tool_planning | 40 | 4 | Necessary dependencies between actual operations and observations; a long guide or save alone does not count. |
| correction | 20 | 4 | Legitimate changes affect required outputs; evaluate all required stages and preserved valid work. |
| memory_state_tracking | 30 | 4 | Earlier evidence/latest choices/local versions materially affect later work. |
| clarification | 8 | 3 | Natural consequential missing input and legitimate finite replies; conditional answers accepted when sufficient. |
| cross_authority_preparation | 12 | 3 | Captured evidence of an actual inter-authority prerequisite and inspectable local dependency outcome. |
| recovery | 10 | 3 | Declared failure plus inspectable real local state; at least two failure mechanisms. |
| persistent_workspace_handoff | 8 | 3 | Explicit two-session external-memory protocol; implementation/control evidence required before credit. |
<!-- capabilities:end -->

These are overlapping design goals, not present coverage or statistical guarantees. The old target of 50 planning tasks was derived from family counts; the revised planning floor requires demonstrated operation dependencies. Correction and memory are not automatically awarded to every saved document. New capability labels must map to actual registered ability checks; a planning tag alone never alters a task's score.

For each capability, privately record the eliciting event, required observable result, allowable alternatives and a negative control that should fail. Examples: wrong-scope evidence; syntactically valid citation supporting the wrong claim; a required field left blank; a protected field changed; an old instruction retained after a delivered correction; an uncertain local save blindly repeated. Do not expose these answer criteria in the public request or tool descriptions.

**Multi-turn:** later updates carry legitimate task choices, not generated personal facts. Trigger them at documented observable events independently of semantic correctness, with a finite fallback/termination rule. Evaluate all required stages. Clarification must resolve a realistic consequential ambiguity that sources cannot resolve; accept a conditional answer when it satisfies the actual request. Fixed reviewed replies are preferable to an unconstrained simulator inventing facts.

**Memory:** within-episode state tracking and two-session external workspace continuity are different measurements. In the proposed eight-task handoff subset, session A creates actual artifacts/notes and legitimate choices; a public reset boundary closes the conversation; session B receives the continuation request, preserved declared workspace and generic tools. Sources remain rereadable. Evaluate preserved valid decisions, latest scope and actual state, and test stale-state/cross-task leakage. No author-written gold answer is planted as memory. Successful output without observed use of persisted state does not prove memory use. This is not a claim about intrinsic long-term model memory.

**Recovery:** label local faults and their real commit semantics. A failed write and a committed write with a lost acknowledgement are different cases. Offer a truthful inspection/retry route and verify final state. Do not invent a government database or outage to make a task agentic.

## 6. Official resources and benchmark reuse

Use official service catalogs to discover procedures, but require the actual relevant resources before selection. Capture original bytes/hashes, authority, jurisdiction, national/local scope, source language, capture time, stated version/effective dates, complete readable content, required forms/attachments and extraction uncertainty. Capture time does not establish legal effect. Versioned/historical tasks are legitimate when explicitly scoped; current-service claims require currentness review.

Give the model generic discovery/read access to complete retained documents, with a broader authentic authority/service corpus where appropriate. Do not expose only gold passages, task-specific answer indexes or a handpicked citation menu. A private evidence map supports evaluation; the model chooses evidence. Authentic irrelevant documents can increase retrieval demands only with a recorded selection rule and fixed corpus/budget. Never invent distractor regulations or silently remove contradictory text.

The [research audit](expansion_research/README.md) establishes these reuse decisions:

- **WorkArena:** reuse the distinction between form operations, composed tasks and checking actual persisted fields/protected state. Do not import generated identities, ServiceNow records, oracle scripts or gold per-step feedback as government content.
- **WebArena:** reuse outcome/page-state verification and independent interface conditions. A final answer or navigation URL alone does not prove work completion; fuzzy text matching alone is inadequate administrative grading.
- **tau2 / earlier ToolSandbox work:** reuse explicit task/environment boundaries, legitimate interaction, state criteria and alternative paths. Require complete evaluators; the inspected tau2 missing-criteria default is not an acceptable government admission rule.
- **Arabic tool benchmarks and earlier administrative datasets:** reuse inspected alignment/provenance/evaluation ideas. Actual task import still requires record-level jurisdiction, resource, license and evaluation checks. Prior audits do not establish a directly importable Qatar/Kuwait complex-government corpus.

For every candidate record direct reuse, adaptation or new source-grounded authoring, with pinned upstream IDs/version and an explicit reason. An upstream code license does not cover every document or case. No predetermined percentage of reused tasks is defensible before an eligible inventory is inspected.

## 7. Evaluation quality comes before model scoring

A task package contains a natural Arabic request, public protocol, complete resources, legitimate case/input provenance, tool contracts, private reference/evidence map, valid alternatives, deterministic checks, semantic rubric and review statuses. References are sufficient examples rather than one mandatory wording or citation list. Full sources may support additional valid conclusions; reviewers must accept them when correctly scoped.

| Evaluation layer | Required check |
|---|---|
| Environment and trace integrity | Correct task/condition snapshot, isolated/reset state, delivered turns, available tools and recorded limits; incomplete/corrupt runs are distinguishable. |
| Actual outcome | Inspect the saved form, attachment contents, structured values, local versions or numerical result. Never rely on the model saying it succeeded. |
| Administrative correctness | Correct source scope, requirements, dependencies, field values, omissions, interpretation and uncertainty; every material assertion supported. |
| Evidence/citations | Mechanical locator checks plus semantic support/applicability/completeness. Preserve model-selected ranges and allow valid alternatives. |
| Arabic quality | Accurate administrative terminology, clear Arabic, appropriate numbers/dates and readable rendered forms. Normalize only where meaning is preserved; never erase identifier differences. |
| Capability-specific result | Check the actual correction, clarification, dependency, persisted state or recovery behavior; labels and call counts are not proof. |

Strict success requires all task-critical criteria. Also report criterion-level completion and the existing Quality rubric so a minor formatting issue and a wrong administrative route remain distinguishable. Never soften a critical error through a weighted average, and never turn a pending human judgment into zero or pass. Safety, robustness and efficiency need defined evidence/conditions; ordinary success does not prove them.

Before admission, run a complete valid reference path, valid alternate paths where applicable, and targeted invalid controls that fail for the right reason. Check omissions and prohibited edits, not just expected fields. Keep evaluator/oracle functions and private grade feedback inaccessible to the agent. Public form-validation messages may report actual documented constraints, but cannot reveal private expected answers. Set budgets from document volume and a feasible complete reference outcome before freezing; do not increase them until a model happens to pass. Resolve the known Task5 budget-feasibility issue prospectively without erasing historical runs.

Use independent source/domain review and Arabic/task/equivalence review for every admitted item; the author cannot substitute their own LLM review for independent human approval. Double-grade an initial calibration set covering every deliverable and all major failure categories. Resolve material disagreements before admission and report criterion agreement/disagreements. Source review and grading a particular model answer remain separate. LLM assistance is explicitly labelled and calibrated against human judgments, never silently converted into them.

Formal human grading may remain deferred during development, as requested earlier, but the released benchmark must distinguish executable drafts from admitted tasks and scored runs. Review capacity across eight countries is a real dependency, not an assumed fact.

## 8. Splits, Arabic conditions and credible comparisons

Split allocation is **deferred at the user's request**. The immediate objective is task quality, complexity, capability diversity and coverage. Tasks 11–20 are unassigned; existing seed metadata is retained without imposing a new allocation. Source/procedure lineage remains recorded so correlated tasks are not mistaken for independent evidence.

Before using the eventual collection to compare optimized harnesses, freeze its tasks, rubrics and budgets and define that comparison protocol. Public sources may already be in model training data; additional API attempts are observations of the same task, not new independent tasks.

MSA requests/answers are the common baseline. Arabic/English tool-documentation conditions keep names, schemas, task inputs, source texts, interface behavior, budgets and grading fixed. Record actual source languages separately. Add locally reviewed dialect variants only as matched conditions after meaning equivalence is checked. A country is not a dialect. Do not simultaneously change dialect, tool language, source translation and interface and attribute the result to Arabic capability.

Retain exact API requests/responses, tool results, artifacts, cost, tokens, latency, limit stops and model/configuration identifiers. Tool boundaries are enforced by the runtime: only declared operations/resources are available, with no extra browser/shell/builtin tool silently enabled. File tools must be confined to declared public resources and the task workspace; the repository's private references, grading code and other runs must not be readable through a generic path argument. A model's prior knowledge cannot be switched off; require evidence-supported task outputs rather than claim it has no other knowledge. Memory and broader-document variants get declared reset/corpus conditions.

Use task-paired comparisons with common inputs and repetitions decided before comparison; report model stochasticity rather than selecting the best attempt. Respect dependent lineage groups when estimating uncertainty. Model failures remain data unless a separately evidenced task/environment defect invalidates the run; preserve both the original and any corrected experiment.

## 9. How evaluation will guide the Arabic harness

The benchmark package, executor and evaluator are necessary to measure anything; they are not the optimized harness we are trying to discover. Start with the existing minimal tool-call loop and neutral execution instructions. Keep prompt, corpus and evaluation frozen during a comparison.

```mermaid
flowchart LR
    A[Qualified task and real resources] --> B[Minimal executor and baseline models]
    B --> C[Reviewed outcomes and failure categories]
    C --> D[Harness hypotheses on development tasks]
    D --> E[Paired ablations and cost comparison]
    E --> F[Select configuration on validation]
    F --> G[One locked evaluation on reserved tasks]
```

Diagnose errors before adding components. Retrieval failures may motivate search/reranking; wrong document fields may motivate extraction/rendering support; missed prerequisites may motivate dependency tracking; stale updates may motivate workspace memory; uncertain commits may motivate explicit recovery handling. Do not assume every failure needs a planner, vector database or larger prompt. Source defects, missing inputs and unfair budgets require benchmark fixes, not a harness that guesses the intended answer.

Annotate observed failures as evidence selection, wrong jurisdiction/scope, field mapping, omission, dependency, stale state, unsupported assertion, Arabic rendering, execution limit, or source/runtime/evaluator defect. Multiple labels are allowed. These are diagnostic hypotheses: the trace alone does not prove a causal explanation.

Test one justified change at a time against the same baseline tasks and sources, with fixed model/settings and declared resource budgets. Report improvement alongside token/cost/latency and failure regressions; use a cost-matched comparison where feasible. A harness may use generic tools and model-created memory, never private references, gold citations, task-ID-specific solutions or facts learned from held-out answers. Baseline/ablation conditions are additional runs on the same tasks, not extra benchmark items.

After development, select configuration on validation and evaluate the locked system on the reserved groups. Report strict success, criterion failures, language condition, deliverable/capability coverage, missing human grades and confidence limits. This makes the harness a response to observed Arabic-agent weaknesses instead of a design baked into the task prompts.

## 10. Construction sequence, repository and next research wave

Continue on **`government-domain`**. Preserve the 39 task packages and archived runs during source research. Research/selection stays under `docs/government/`; each new qualified procedure gets one package under `domains/government/scenarios/`. Reuse `domains/government/shared/`, existing runners and snapshot grading. Add reusable form/workspace/clarification support only when a selected task requires it; do not copy ten new runtimes or merge a colleague's incompatible branch. Team integration is a later schema-mapping step.

Future intake records need country, service area, primary deliverable, procedure/source lineage, input provenance and capability-contract references alongside the existing registry fields. Extend validation/public projection explicitly; no private field should reach model input. Regenerate the task catalog after registration. Preserve source snapshots, authored controls, every model attempt and blank/completed review provenance. Registration, executable status, human admission and model success remain separate.

<!-- stages:start -->
| Stage | Work | Exit evidence |
| --- | --- | --- |
| A | Qualify sources, cases and reviewers | Evidence-backed selection records for next wave, country access status, real form/dossier input feasibility, exclusions and review capacity. No model calls required. |
| B | Prove missing output/capability interfaces | Actual form and review prototypes plus clarification/workspace contracts pass source fidelity, solvability, isolation and negative controls. No official submission. |
| C | Construct and review the next10 | Ten distinct qualified packages; original ten review backlog visible. New tasks can remain development with explicitly pending reviews; no automatic admission. |
| D | Scale in20-task waves with10-task review cohorts | Source/case/capability viability checkpoint after each cohort; stop filling unsupported cells and revise targets visibly. |
| E | Freeze benchmark and baseline protocol | Release-qualified resources, private evaluators, splits, Arabic equivalence, budgets and review agreement; baseline models run only under declared conditions. |
| F | Develop harness from diagnosed failures | Controlled paired improvements on development, configuration selection on validation, then one locked evaluation pass; report costs and uncertainty. |
<!-- stages:end -->

The following **earlier sourcing priorities remain a reserve**. [Tasks 11–20](batch02.md) now record the executed selection, actual sources and blocked-country substitutions; this table is not their task list:

<!-- slots:start -->
| Research slot | Country / output | Resources needed | Selection gate |
| --- | --- | --- | --- |
| R01 | QA / O2 | Actual form, directions and legitimate fillable case inputs | Qualify an actual official form and legitimate case inputs; accessible service cards alone do not establish a completed-form task. |
| R02 | KW / O3 | Official checklist and legitimate dossier/review inputs | Actual procedure cards and a common form are retained; obtain legitimate dossier inputs, verify currentness and review scope. |
| R03 | QA / O4 | Two documented authority responsibilities with a real prerequisite | Task 21 deferred by user on 2026-11-06. School-premises Education sources remain unresolved; the independent Commerce licensing task in batch03 does not close that candidate. |
| R04 | KW / O2 | A second distinct official-form procedure with legitimate inputs | A generic residency form is retained; find a distinct procedure and legitimate inputs, verify currentness, and distinguish it from R02. |
| R05 | EG / O2 | Actual official structured workbook/form and legitimate data | Actual workbook retained in Batch 2; missing/invalid official sample inputs prevent a completed application. No generated salaries. |
| R06 | MA / O3 | Distinct service with a real document-review outcome | Locate legitimate documents and rules; do not repackage Task8 or manufacture a citizen case. |
| R07 | JO / O4 | A distinct local preparation procedure with observable dependencies | Find original resources and a meaningful artifact dependency; prototype declared recovery where natural. |
| R08 | LB / O3 | Distinct application/document verification procedure | Source actual review inputs; DGCS blank forms alone are not an applicant dossier. |
| R09 | AE / O4 | Newborn cross-authority preparation reserve | Retained ICP/portal sources are insufficient for missing upstream health/foreign-affairs procedures. |
| R10 | SA / O5 | Distinct actual rule and legitimate numerical/calendar inputs | Prefer rule application; distinguish published-answer auditing and do not create a synthetic taxpayer. |
<!-- slots:end -->

Inspect at least two candidate procedures per slot where practical and record exclusions; difficulty, accessibility or a familiar ministry name alone cannot decide selection. Prioritize Qatar/Kuwait candidate qualification and the form/dossier **input feasibility gate** before committing to bulk authoring. In parallel, the retained Egyptian structured-form lead and actual Lebanon/Jordan forms can inform interface prototypes without counting another task from the same source family.

The [second batch](batch02.md) reached 20 drafts; [Tasks 22–30](batch03.md) brought the registry to 29, and [Tasks 31–40](batch04.md) bring it to 39. Task 21 remains reserved and deferred; Task 30 Arabic API validation is also deferred. The latest ten have source packages, executable evaluation, authored controls and retained API attempts. Independent human review remains pending. Future batches must continue to pass the source/case feasibility and interface gates. Choose future evaluation groups before tuning, not as the last twenty leftover tasks. Stop an unsupported slot and preserve its blocker. If 100 authentic, distinct, solvable, reviewable tasks cannot be sourced under these rules, release/report the smaller qualified set and the gaps rather than inflate the count.

**Current focus: Tasks 31–40.** The user explicitly deferred Task 30 Arabic API validation alongside Task 21 and requested this batch. Task 21 remains unregistered. The [new batch](batch04.md) uses usable official sources across eight countries and retains an actual prior model bundle for document audit. The [pilot report](batch04_live_pilot.md) preserves all outcomes and the separate Task 32 checker correction. None of this resolves the deferred school-premises questions. The [Task 21 access evidence](qa_school_qualification/post_publication_access.md) remains available for later work.
