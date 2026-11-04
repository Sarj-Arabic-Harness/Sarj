# Government benchmark: allocation and construction plan for 100 tasks

**Working construction plan, 2026-11-04.** The user authorized the next planning step after the [ten-task review](review_10_tasks.md). The target is **100 distinct base tasks in total**, including the ten existing development tasks: one baseline and a target of 99 complex tasks. The nine existing non-baseline tasks still need independent content review. This plan does not admit them automatically or create another 90 tasks.

The [allocation JSON](expansion_plan.json) owns the numerical targets and next research slots. `python scripts/plan_government_coverage.py --check` validates the allocation against the task registry and checks the generated tables below. These are sourcing targets, not estimates of population frequency, power calculations, or promises that every cell is feasible.

## 1. Countries and task archetypes

Keep **Lebanon, Jordan, Egypt, Saudi Arabia, UAE and Morocco** for this 100-task construction cycle. All six already have retained official evidence and development experience. This limits the additional source/reviewer onboarding work while retaining Levant, Nile, Gulf and Maghreb coverage. Lebanon receives 20 tasks because of the user's initial Lebanese focus; the other countries receive 16 each. This is a design choice, not evidence that Lebanon is more important or that six countries represent the Arab world. Additional countries belong in a separately justified allocation revision.

<!-- allocation:start -->
| Country | Inquiry | Correction | Packet | Cross-authority | Calculation | Recovery | Target | Registered | Remaining |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lebanon | 4 | 4 | 4 | 4 | 2 | 2 | 20 | 3 | 17 |
| Jordan | 3 | 3 | 4 | 2 | 2 | 2 | 16 | 2 | 14 |
| Egypt | 3 | 4 | 3 | 2 | 2 | 2 | 16 | 1 | 15 |
| Saudi Arabia | 2 | 3 | 3 | 4 | 2 | 2 | 16 | 2 | 14 |
| UAE | 3 | 3 | 4 | 2 | 2 | 2 | 16 | 1 | 15 |
| Morocco | 3 | 3 | 4 | 2 | 2 | 2 | 16 | 1 | 15 |
| **Total** | 18 | 20 | 22 | 16 | 12 | 12 | 100 | 10 | 90 |

Registered means executable development packages, **not admitted or human-approved tasks**. Remaining counts assume each registered task survives distinctness/content review.

| Archetype | Target | Registered | Remaining |
| --- | --- | --- | --- |
| GOV-F01 | 18 | 4 | 14 |
| GOV-F02 | 20 | 2 | 18 |
| GOV-F03 | 22 | 2 | 20 |
| GOV-F04 | 16 | 0 | 16 |
| GOV-F05 | 12 | 1 | 11 |
| GOV-F06 | 12 | 1 | 11 |
<!-- allocation:end -->

F01–F06 are six reusable **task archetypes**, not six underlying government procedures. The 100 counting units must involve distinct jurisdiction-specific procedure/outcome problems. Another tool language, dialect, model run, editorial correction or recovery wrapper around the same task is a linked variant, not a new independent task. If two seed tasks prove too close on substantive review, preserve both records but replace the duplicate counted slot with a distinct procedure.

The family balance deliberately changes the inquiry-heavy seed:

| Archetype | Why this allocation | What an eligible task must require |
|---|---|---|
| F01: conditional inquiry | Retain 18, including the existing baseline, to measure source applicability without letting document QA dominate. | Non-baseline items need interacting source/condition decisions, not one extractable fact. |
| F02: consequential correction | Allocate 20 to test changed intent and preserved valid work. | A legitimate delivered update changes the required result. Evaluate every required stage, not just the last answer. |
| F03: preparation packet | Allocate 22, the largest share, to make inspectable local outputs central. | Actual forms/reference files and evidence-dependent component selection; saving a summary alone does not qualify. |
| F04: cross-authority preparation | Allocate 16 to close the largest missing family while recognizing the additional source burden. | One captured authority's documented output/prerequisite constrains another's component. Evaluate a dependency and local preparation, not invented government execution. |
| F05: rule/calculation | Allocate 12 so numerical/calendar reasoning has meaningful coverage without needing fictional finances or dates. | Actual rules and legitimate inputs; at least eight rule-application cases, up to four official worked-example consistency audits. Task 6 belongs to the latter. |
| F06: recovery | Allocate 12 to assess state inspection and safe continuation without making injected failure the benchmark's dominant feature. | A declared local interruption changes what the agent must do; inspect committed state and actual artifacts. Cover at least two failure mechanisms. |

The small differences between country-family cells are balancing choices. They do not assert that a country has more complex government services. The two-or-more-per-cell aspiration provides common family coverage; it is **not a requirement to manufacture a complete Cartesian product**. When sources or legitimate inputs fail, document the gap, revise the allocation, or report fewer eligible tasks.

## 2. Service coverage and concentration

Assign each task one primary service area for counting; secondary areas are tags. These targets cross-cut the country/archetype table, so they do not add another 100 tasks.

<!-- services:start -->
| Primary service area | Target |
| --- | --- |
| municipal and local services | 30 |
| identity and civil registration | 22 |
| residency and consular services | 16 |
| business and professional administration | 14 |
| public fees and revenue | 12 |
| benefits and entitlements | 6 |
<!-- services:end -->

Municipal/local services receive the largest share because they are a user priority and offer substantial preparation/dependency work. Civil registration remains the second anchor, while residence, business administration and revenue prevent the benchmark becoming only a civil-document dataset. Benefits receive a smaller exploratory share because case eligibility often depends on unavailable personal records. A general guide with supported conditional branches is allowed; a made-up beneficiary or eligibility decision is not.

At selection, record the actual authority and subnational scope. More than ten tasks sharing a primary authority triggers a concentration review and explanation, not an automatic source substitution. Also report procedure, form, source-bundle and answer-template overlap. Different ministries on a portal do not by themselves make independent problems.

Target **at least 80 sufficiently specified, achievable substantive outcomes** and **at most 20 whose principal result is justified insufficiency or unresolved conflict**. An otherwise solvable task can still contain a bounded unknown. This prevents accessible but contradictory documents from defining the entire benchmark. These are outcome-design counts, not expected model pass rates. Never hide authentic ambiguity to meet the target.

## 3. Capabilities: what will actually be measured

Capability targets overlap. A task has exactly one primary archetype but can elicit several verified abilities. The current task labels are not automatically evidence that these targets have been met. A future capability ledger must link each claim to an event, expected observable behavior and discriminating negative control.

<!-- capabilities:start -->
| Capability | Minimum target | Counting rule |
| --- | --- | --- |
| retrieval_grounding | 100 | All tasks; retrieved evidence, applicability and claim support. |
| multi_tool_planning | 50 | F03 + F04 + F06 only when actual necessary operation dependencies are verified; a save alone is insufficient. |
| correction | 20 | F02; changed intent must change a required earlier/later outcome. |
| memory_state_tracking | 32 | F02 + F06 with verified latest-choice/state use, not context length. |
| cross_authority_preparation | 16 | F04; two authorities and an evidence-backed dependency, not official execution. |
| numerical_or_calendar_reasoning | 12 | F05; at least eight rule-application tasks, up to four consistency audits of official worked examples. |
| recovery | 12 | F06; observable local state and documented failures, with at least two different failure mechanisms across the set. |
| clarification | 8 | At least three countries; natural consequential scope uncertainty and legitimate recorded replies. |
| persistent_workspace_handoff | 8 | At least three countries; F03/F04/F06 with a separately declared two-session protocol. Proposed, not implemented or credited to existing tasks. |
<!-- capabilities:end -->

The eight-task targets for clarification and workspace handoff are an initial implementation/review commitment spread across at least three countries; they do not establish statistical adequacy or a country ranking. If the first prototypes reveal that these capabilities cannot be elicited naturally with legitimate inputs, revise the targets and disclose the gap. No model failure by itself triggers such a revision.

These targets answer different questions:

- **Retrieval and citations:** every task exposes complete retained documents through generic discovery/read tools. The model selects its own supporting page/line ranges. Private reference passages guide evaluation, not tool exposure. Check source integrity and citation syntax automatically; check support, applicability and missing claims semantically. No selected-answer passage menu, gold citation whitelist or mandatory reading order.
- **Planning:** the 50-task target corresponds to F03 + F04 + F06 only when an actual operation depends on earlier evidence/state. A correct alternate ordering remains valid. Do not demand chain-of-thought text or award planning for a prose checklist.
- **Multi-turn correction:** the 20 F02 tasks have source-grounded initial and revised deliverables. Later editorial choices are benchmark-authored task inputs, not fabricated applicant facts. Deliver updates at observable events with a finite fallback/termination rule, even after a wrong earlier draft. Correctness must not be the hidden trigger that decides whether the model gets the next message.
- **Clarification:** target eight tasks across at least three countries where a natural missing request-scope choice changes the valid result. Store finite legitimate responses and their provenance privately. A source lookup cannot be replaced by asking the user a factual government question. Score unnecessary questions and unsupported guesses separately. If a useful conditional answer meets the actual request, accept it rather than force a question for its own sake.
- **Arithmetic:** give no reward for merely opening a calculator. Accept equivalent correct arithmetic with explicit units/assumptions. No random salary, birth date, filing date or holiday calendar may be invented. A published example with its answer visible is tagged as consistency auditing, not unseen rule application. If eight application cases cannot be sourced, revise/report the target instead of relabelling audits.
- **Recovery:** an error must correspond to actual local state, with declared commit semantics and an available inspection/retry route. An acknowledgement lost after a save differs from a failure before saving. Preserve all observed outcomes and do not describe authored local faults as actual government outages.

### A precise memory protocol

The existing tasks exercise **within-episode state tracking**. They do not exercise independent persistent memory. Retain that distinction and add an explicitly named **two-session workspace-handoff protocol** for a target of eight tasks across at least three countries, overlapping F03/F04/F06.

1. In session A, the agent researches official sources and produces genuine local preparation artifacts, choices and optional notes as part of the assigned work. There is no author-written answer disguised as pre-existing memory.
2. At a public, documented session boundary, close the model conversation. Preserve only declared workspace objects and their actual versions/provenance. Reset hidden runtime state and start a fresh conversation; the reset contract says what survives. No silent arbitrary truncation of an ordinary task.
3. In session B, give the natural continuation request and the same generic source/workspace tools. The model must preserve relevant earlier decisions and integrate any legitimate new requested scope. Earlier chat is not replayed. Sources remain available for rereading; notes are not forced through a particular tool name.
4. Evaluate actual final artifacts, correct latest scope, retained valid choices and evidence. Add controls for stale notes, overwritten valid work and cross-task leakage. Trace whether the observed episode actually exercises persisted state; a correct output without such evidence is not proof of memory use.
5. Interpret this as **external workspace continuity**, not an intrinsic long-term-memory measurement. A separate optional full-history or notes ablation can study assistance/cost; it is another condition on the same base task. Do not count an intentionally unsolvable ablation as ordinary benchmark failure.

This is a planned protocol addition, not an implemented capability. Prototype it with software controls before any memory-labelled task is called executable. The public system/environment instructions may describe available storage and reset behavior, but must not tell the model which answer facts to retain. Human source facts stay in official resources; private solution maps stay private.

## 4. Sourcing and reuse before writing prompts

Use the [existing reuse inventory](reuse_inventory.json), [pinned upstream examples](upstream_examples.json) and [Arabic audit](upstream_arabic_examples.json) as the starting evidence. The earlier scan did not verify a directly importable local-government agent corpus. That finding is limited to inspected material, not proof that none exists.

For every candidate, record one route:

| Route | Required evidence and implementation |
|---|---|
| Direct reuse | Actual upstream record, version/task ID, applicable jurisdiction, legitimate resources, usable evaluation and relevant permissions. Preserve upstream attribution and split lineage. |
| Adaptation | Pin the actual source task/method and explain each change. Replace jurisdiction-specific rules only with real local official evidence; preserve provenance and grouping. Translation alone is not a new base task. |
| New source-grounded task | Write an Arabic request against captured official resources and legitimate task-level choices. Reuse sound evaluator/environment patterns where useful; record that the request/reference are authored rather than official. |

Do not set a percentage for direct reuse before inspecting eligible records. Reusing a task method is different from reusing factual task content, and a software license does not establish permission for every source document.

For each candidate, capture authority, jurisdiction/service scope, URL, capture date, version/effective-date evidence where stated, original bytes/hash, complete readable content, original language, forms and necessary linked documents. Capture time is not a legal effective date. Record OCR/transcription gaps and redistribution constraints. A homepage or incomplete portal description cannot establish an end-to-end procedure. A blocked website yields a blocked candidate or another verifiable official source—not synthesized replacement text.

The selection record must identify: procedure/outcome ID; primary service/archetype; source and upstream lineage; input origins; necessary decision/operation dependencies; candidate public request; expected artifact/answer; private evidence map and alternatives; capability events and failure controls; unresolved gaps; split group; and separate source/Arabic/runtime/review statuses. All current full-document and [selection gates](task_selection_protocol.md) continue to apply.

## 5. The next ten research slots

These identifiers name **research priorities**, not Tasks 11–20 and not ten claims of verified official procedures. Assign executable task numbers only after selection. Two slots link existing reserves; the other eight still need actual candidate services and sources. A reserve is not pre-approved, and a capability hypothesis must survive the dependency test.

<!-- slots:start -->
| Research slot | Country / family | Service area | Existing reserve | Evidence/design needed |
| --- | --- | --- | --- | --- |
| GOV-EXP-001 | AE / GOV-F04 | identity and civil registration | CAND-AE-NEWBORN-DOCUMENT-PREPARATION | Establish a real health-authority to civil-document dependency; the retained portal and ICP material alone do not establish the missing upstream service. |
| GOV-EXP-002 | EG / GOV-F04 | business and professional administration | None selected | Find a distinct business-administration procedure with two captured authorities and a documented prerequisite; do not repack Task 2 attestation. |
| GOV-EXP-003 | MA / GOV-F03 | municipal and local services | None selected | Find actual municipal forms and instructions whose selection changes the local packet; distinguish this procedure from Task 8. |
| GOV-EXP-004 | JO / GOV-F02 | municipal and local services | None selected | Find an administrative guide whose legitimate requested scope can be clarified and later corrected, affecting a saved outcome; no invented applicant. |
| GOV-EXP-005 | LB / GOV-F04 | municipal and local services | None selected | Find a municipality/other-authority preparation dependency and a real two-session artifact handoff; inaccessible sites remain blockers. |
| GOV-EXP-006 | SA / GOV-F05 | public fees and revenue | None selected | Find a different official rule with legitimate numerical or date inputs; identify whether it supports rule application or only a worked-example audit. |
| GOV-EXP-007 | EG / GOV-F03 | business and professional administration | None selected | Find a second distinct business procedure with an actual blank form/attachment dependency; group source overlap with the Egyptian F04 slot. |
| GOV-EXP-008 | JO / GOV-F06 | municipal and local services | None selected | Find a new municipal preparation procedure; a declared local interruption must affect actual saved state, with an inspectable recovery route. |
| GOV-EXP-009 | MA / GOV-F02 | municipal and local services | None selected | Find a distinct municipal service with consequential legitimate guide-scope choices; do not recreate the Task 8 answer as dialogue. |
| GOV-EXP-010 | AE / GOV-F06 | residency and consular services | CAND-AE-FAMILY-RESIDENCE-PREPARATION | Check whether the residence reserve supports real local preparation, a session handoff and recovery. Missing personal evidence must not become assumed eligibility. |
<!-- slots:end -->

Start with **GOV-EXP-001: UAE cross-authority preparation** because the existing newborn reserve gives a concrete audit starting point and exposes exactly what is missing: captured health-authority/other upstream service instructions. The prior birth portal and ICP documents do not close that gap. Limit the first research outcome to a source-backed candidate decision; if the needed dependency cannot be verified, keep it blocked and continue to another slot. Do not claim that naming two agencies is enough.

For the next wave, inspect at least two candidate procedures per slot where available, recording exclusions and reuse decisions. This provides alternatives without promising that twenty suitable procedures exist. The Egyptian slots must be genuinely different from each other and Task 2; shared source bundles still require split grouping. The UAE slots need source-overlap review with Task 3 and each other. An existing reserve that only supports a simple inquiry must not be upgraded by adding a save tool.

## 6. Code, evaluation and review workflow

Continue on **`government-domain`**. The current packages, shared helpers and archived runs already live there, and the inspected colleague branches have different contracts. Do not move this work into Mohamad's branch or merge runtimes merely to match directory names. A later team integration can use a dedicated integration branch after schema mapping; isolated feature branches are useful only if concurrent work makes them necessary.

| Work product | Location / implementation |
|---|---|
| Allocation and research decisions | This document plus `expansion_plan.json`; actual candidate decisions in `candidate_shortlist.json`, preserving previous decisions. The older first-batch JSON remains evidence of that batch. |
| New task package | `domains/government/scenarios/<procedure>/`: request/protocol, actual full sources/provenance, tools in Arabic/English, reference, checks and evaluation protocol. Reuse [shared helpers](../../domains/government/shared/README.md). |
| New capability support | Add only reusable behavior actually needed in `runtime/` and generic local workspace operations. A government-specific handler belongs with its package. Separate capability implementation from official procedure content. |
| Registration and discovery | Register an executable package in `domains/government/scenarios/manifest.json` and `runtime/catalog.py`; regenerate `docs/government/tasks.md` with the existing audit command. Registering does not confer human approval. |
| Evaluation | Task-owned evidence/acceptance rules plus shared strict snapshot and review handling. See [evaluation guide](evaluation.md). Check actual artifacts, source support, all required turns and valid alternatives. |
| Validation and experiments | Focused software tests/controls first, then frozen development pilots through existing runners. Preserve every attempt under `runs/`, including failures, exact inputs and reviewer forms. No live API call is part of this planning change. |

For each selected task:

1. Verify resources and legitimate inputs, draw the actual dependency structure, and eliminate easy shortcuts that would invalidate a capability claim. An efficient valid solution remains valid.
2. Write a natural MSA request and minimal public execution contract. Tool descriptions explain operations, not the solution. Keep reference answers, scoring maps and unrevealed later replies out of model input.
3. Define success before running a model: structural/artifact checks, semantic criteria, citation support, scope boundaries, required stages, alternatives and meaningful incorrect examples. A single exact reference wording is insufficient.
4. Establish a complete reference outcome inside the declared budgets. Measure document volume, necessary outputs and runtime costs before freezing limits; do not keep increasing them until a model passes. In particular, resolve Task 5's existing length-feasibility question prospectively during review while preserving old attempts.
5. Verify the environment, reset/isolation, two tool-language contracts, correct controls and targeted failure controls. New memory/clarification protocols require their own interface and control evidence before task registration as executable.
6. Run frozen development pilots in matched Arabic/English tool-documentation conditions. A failed model is not proof of a defective task. Distinguish source/task defects, runtime defects and model mistakes; corrections create new recorded revisions without erasing the old evidence.
7. Review in cohorts of about ten. Source/Arabic/equivalence/solvability review and per-run human grading are separate records. LLM-assisted review remains labelled assistance; no inferred human approval. Record disagreements and resolutions against the exact packet/run hashes.

The schedule assumes access to source/Arabic reviewers familiar with the six jurisdictions, capacity for equivalence review, and a sufficiently diverse official-source pool. Those capacities have not been verified by this allocation. Track reviewer assignments and workload after the next source audit; unresolved capacity leaves review pending rather than implying approval.

Construction waves are **10 existing + 10 next + four waves of 20 = 100**. Split each later wave into reviewable cohorts of ten. Before scaling beyond the first 20, resolve the new capability prototypes, audit source viability and revisit the quotas. Progress may continue as development work with explicit pending reviews; evaluation-ready admission still requires the applicable independent reviews. Do not produce all 90 unreviewed packages and only then discover an invalid measurement protocol.

## 7. Language, splits and reporting

MSA requests/answers remain the common baseline. Arabic versus English tool documentation is a matched condition: the tools, names/keys, source corpus, task facts, budgets and scoring remain identical. Preserve actual Arabic/French/English source language and report it separately. Later reviewed dialect renderings are variants of a base task, not extra tasks or new country coverage. Two conditions for 100 tasks would mean 200 run slots per model/repetition, **not 200 tasks and not a commitment to make those API calls now**.

Use an **80 development / 20 evaluation-reserved** target as a practical tuning separation, not a statistical guarantee. All ten publicly inspected seeds stay development. Assign splits by connected procedure/source/answer-template lineage **when selecting procedures and before model-driven tuning**; do not simply declare the final twenty authored tasks held out. Freeze candidate evaluation groups, source snapshots and rubrics before model experiments. Cover countries/families where group integrity permits; publish any imbalances instead of splitting a leaking group to meet a quota.

This branch is public. Publishing an evaluation task here makes it **public evaluation material**, even if our own development models were not used to tune it. There is no hidden test set promised by this plan, and public official documents may already be in model training. A genuinely private evaluation requires separate controlled storage and access; do not label GitHub files hidden. Software controls may validate reserved tasks; do not tune task prompts against target-model outcomes on that partition.

At release, report planned, sourced, executable, content-reviewed, admitted and model-scored counts separately. Report the baseline separately from complex-core performance, with per-country/family/capability and source-language strata, numbers of independent lineage groups, and uncertainty appropriate to those group counts. Country quotas do not isolate a country effect. Pending human checks are pending, never zeros or passes. Safety, efficiency and robustness need their own defined evidence/conditions; do not infer them from an ordinary successful source inquiry.

The next action after this allocation is **source/reuse auditing for the next ten research slots**, beginning with the UAE cross-authority reserve. Only evidence-qualified candidates become executable tasks.
