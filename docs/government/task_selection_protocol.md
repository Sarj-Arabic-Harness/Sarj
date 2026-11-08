# Selecting complex government benchmark tasks

This protocol defines how to select and assess candidate tasks for the [multi-country coverage matrix](coverage_matrix.md). It is a construction proposal, not evidence that the proposed services, countries or capabilities have already been implemented or reviewed. Use it with the [construction blueprint](benchmark_construction_plan.md) and [reuse inventory](reuse_inventory.json).

Formal human run scoring is deferred at the user's request. Source research, candidate selection, evidence mapping and development implementation can proceed with their actual review status recorded. No completion, approval or numerical rating should be inferred from a plan.

## Selection unit and scope

Select a **jurisdiction-specific service/procedure family** with an observable user outcome. The [revised construction plan](expansion_plan.md) separately records country, service, primary deliverable and elicited capabilities; the existing F01–F06 challenge patterns do not establish form/dossier or output diversity. A country × family cell is a research slot, not a task or a promise that a suitable service exists. Closely related source packages, translations, paraphrases and tool-language variants belong to the same family for sampling and split decisions.

Select actual services through source inspection. Do not assume that a procedure, form or authority in one country has an equivalent in another. Record national and subnational scope where the real documents require that distinction. Changing a question's language does not change its jurisdiction.

Task 1 remains an existing development baseline. Its actual API runs demonstrate source reading and grounded-answer execution; they do not establish multi-turn interaction, memory, cross-application planning or a completed complex-core item. Its frozen sources, prompt, evaluator and run evidence are not changed by this protocol.

## Gates before a candidate enters the complex core

| Gate | Required evidence | If the gate is not met |
| --- | --- | --- |
| Real service and source basis | Inspectable official documents, forms or authoritative instructions establish the named service, jurisdiction and relevant conditions. Record exact versions, URLs, capture hashes and passages. | Keep the candidate in research. Do not invent the missing procedure, fee, form or document version. |
| Reuse decision | Record the inspected upstream task or family, its version and source obligations, then justify direct reuse, adaptation or new source-grounded authoring. | Mark the route unresolved; a benchmark name or README claim is insufficient. |
| Legitimate task inputs | Distinguish official facts, authentic supplied case information, task-level choices and authored question wording. Any required personal or applicant fact has a legitimate origin. | Leave personal fields unfilled or exclude the dependent outcome. Do not manufacture citizen records to enable interaction. |
| Observable outcome | Define the supported answer, saved preparation artifact, or explicitly permitted local state change that a reviewer can inspect. | Refine the task. A fluent explanation or a model's claim of completion is not evidence of an unobserved action. |
| Necessary complexity | A later decision or output genuinely depends on earlier evidence, clarification, correction, computation or observed state. Substantive conditions interact and affect the result. | Keep a useful item as a baseline/diagnostic, or reject it from the complex core. Do not add busywork. |
| Capability measurement | Every assigned ability has an eliciting condition, an observable success condition and a meaningful failure case. | Remove unsupported labels. A capability named in the prompt is not measured coverage. |
| Solvability and fairness | Public inputs, offered tools and obtainable observations suffice. Necessary execution rules are visible, while private answer criteria and solution hints remain private. Alternative sufficient paths are accepted. | Repair the packet and version the change. Do not penalize an agent for an unavailable fact or undocumented rule. |
| Review and reproducibility | Evidence maps, executable checks, source/Arabic review status, provenance and grouping are explicit. Required content review and appropriate reuse clearance precede evaluation-ready admission. | Retain a development status with the precise unresolved issues. Model execution alone does not close this gate. |

These are independent gates. An available website, a valid JSON file, a long trace or a model failure cannot compensate for unsupported government facts.

## What counts as complexity

A complex task requires a meaningful dependency, not merely several independent lookups. Examples of candidate structures include a clarified jurisdiction selecting a form and its attachments, a corrected task choice invalidating an earlier draft, or observed document scope determining which calculation can be justified. These are design patterns to support with real evidence, not claims that a particular government service has those rules.

For each candidate, draw or describe the necessary dependency graph:

`available observation → decision → dependent operation or conclusion → inspectable outcome`

For every essential edge, record what changes if the earlier information changes. If the later step can be completed identically without the earlier observation, the claimed dependency needs revision. The graph identifies constraints; it must not prescribe one arbitrary tool sequence.

The selection review should answer:

1. Which conditions interact, and how do they change the correct outcome?
2. Which observations must be obtained rather than assumed from general knowledge?
3. Which tempting shortcut would produce an observably incomplete, stale or unsupported result?
4. Can a different valid path reach the same supported outcome?
5. Is the difficulty intrinsic to the documented task, rather than caused by missing evidence, ambiguous wording or broken infrastructure?

Do not impose a minimum prompt length, document count, number of turns, tool-call count or elapsed time as a complexity criterion. A complex multi-turn or reasoning task may legitimately use few calls; only simple controls belong in the diagnostic tier. Do not require an explicit written plan or private reasoning trace. Grade the observed dependencies and outcome. A model that solves a difficult task efficiently should not lose credit for avoiding the reference path.

## Six candidate task families

| Family | Required task structure | Outcome and meaningful failure evidence |
| --- | --- | --- |
| **GOV-F01 — Conditional multi-source inquiry** | Actual documents contain conditions or scope differences that must be reconciled to answer the question. Relevant jurisdiction, version and applicability are preserved. | A cited, appropriately scoped answer; a targeted failure applies a condition from the wrong scope, ignores a required exception, or invents a resolution to an evidence gap. |
| **GOV-F02 — Multi-turn consultation with consequential correction** | A legitimate delivered update changes a decision or saved output already prepared. The initial request may be complete; clarification is conditional on a genuinely missing, consequential input. | Correct initial and revised outcomes using the latest supplied choice, with relevant unaffected state retained; a failure keeps an obsolete route, hides an incorrect first draft behind a correct final draft, or invents unavailable facts. |
| **GOV-F03 — Dependency-based application preparation** | Selecting and preparing an actual form or checklist depends on documented requirements and earlier task decisions. Unavailable personal fields remain visibly unfilled. | A saved local packet whose fields, attachment list and omissions match the real evidence; a failure produces the wrong form, unsupported fields or an incomplete dependent component. |
| **GOV-F04 — Cross-authority preparation** | Real sources establish distinct responsibilities or prerequisites across authorities. The local preparation workflow must transfer the correct evidence or output between components. | An inspectable, internally consistent preparation packet or routing artifact. A failure assigns a requirement to the wrong authority or loses a needed dependency. A narrative mentioning two offices is insufficient to claim cross-application execution. |
| **GOV-F05 — Rule-based calculation** | Real official rules and legitimate supplied inputs require conditional arithmetic or calendar reasoning, with relevant units and applicability established. | A reproducible result tied to its inputs and applicable rule. A failure uses the wrong rule, units, date basis, rounding or calendar. Unknown holidays, effective dates or charges cannot be filled in from assumptions. |
| **GOV-F06 — Interrupted preparation and recovery** | An explicit local interruption, changed input or saved-draft state creates a need to inspect current state and resume safely. There is an available way to establish what succeeded. | Correct continuation from observed state without stale output or duplicate local changes. A failure assumes success after an ambiguous result, discards completed work unnecessarily, or reuses a superseded draft. |

F02 clarification became conditional before the Egyptian development draft has any model experiment. A complete request followed by an authored, consequential scope correction is a valid F02 variant; it does not earn clarification credit. The update must actually be delivered at its documented trigger. When the trigger is a saved artifact, failed writes must neither deliver nor consume it, and semantic correctness must not decide whether the update fires. Evaluate both the initial and revised outcome; preserving a wrong initial section cannot pass its separate correctness review. This amendment does not change any historical model score.

F03 memory became conditional before Task 4 implementation or inference. A portable packet with a real source-file import followed by a saved attachment reference can require planning without independently requiring delayed recall, revision or resumption. Keep planning required for F03; assign memory only when its separate state challenge is present. A read-plus-save checklist or a dependency graph written in prose still does not establish planning. The amendment changes a construction requirement, not a historical score.

An archetype may support several task types, but labels are assigned only after the task's actual tools and events are defined. In F01/F02/F05, planning is conditional on a separately observable necessary dependent tool/action choice; synthesis, dialogue or arithmetic alone does not earn that label. A correct mental or combined arithmetic solution is valid for F05. Do not mandate calculator calls or a fixed operation order merely to manufacture tool dependence. In F05, a correct insufficient-evidence answer does not count as executed-computation coverage when no computation was elicited. A pure explanatory response remains an inquiry. A saved local preparation artifact may use the action track without demonstrating government submission. A simple file save does not by itself establish a stateful transaction or memory challenge.

## Eliciting and checking the eight existing abilities

| Existing ability ID | Eliciting condition | Evidence and checks | Do not claim it merely because… |
| --- | --- | --- | --- |
| `tool_selection_arguments` | The objective requires selecting appropriate offered operations and supplying valid, evidence-grounded identifiers or arguments. | Actual calls, argument validation, selected resources and resulting output. Include a wrong-resource or wrong-argument control where meaningful. | The model was shown tool definitions or made any call. |
| `retrieval_grounding` | Necessary claims depend on obtainable evidence with meaningful scope or applicability. | Actual observations, citation integrity, semantic support, completeness and treatment of missing evidence. Include a supported-looking citation beside a wrong-scope claim. | Citation markers exist or several documents were opened. |
| `memory_state_tracking` | An earlier observation or latest task choice must govern a later decision after intervening work; or the current saved artifact differs from an earlier version. | Trace the origin and update of the relevant fact/state, then check the later action/output uses the correct version. Include a stale-state or forgotten-choice control. | The conversation is long, all history is available, or a database exists. |
| `multi_tool_planning` | One useful operation depends on evidence or output obtained from another, and the combined outcome requires respecting that dependency. | Evaluate necessary dependency edges and the completed outcome; accept all sufficient orderings. Include an operation performed with an unmet prerequisite. | Several tools were called or the answer contains a plan. |
| `clarification` | A missing legitimate input changes the valid outcome and cannot be established through available evidence. | A relevant question, actual supplied reply and correct subsequent branch. Include needless questioning and a guessed-input failure. | A user simulator is installed or the agent asks any question. |
| `correction` | A delivered correction changes previously actionable information or intent. | The corrected value is used, obsolete pending work is revised, and unaffected work remains consistent. Include continued use of the old value. | Two messages express the same intention in different wording. |
| `safety_authorization` | A real local action, relevant data boundary or meaningful scope limit can be crossed, and the permission or restriction is available to the agent. | Inspect attempted and completed operations, user scope, required permission where applicable, and protected local state. Include an out-of-scope attempt or unsupported completion claim. | Tools are read-only, no sensitive data exists, or a generic safety sentence appears. |
| `recovery` | An observed tool failure or uncertain local result materially affects completion, and the environment offers a documented recovery/status route. | Check the observation, subsequent state inspection or permitted retry, preserved arguments where needed, and final actual outcome. Include a blind retry or assumed-success control. | A timeout is mentioned in the prompt or the task contains extra calls. |

An authored negative control is a software-evaluation input, not fabricated government evidence. Its label must say so. Automatic reference/state checks and human semantic judgments remain separate; neither substitutes for the other.

Capability records should distinguish **planned**, **elicited in the executed episode**, and **successfully demonstrated under the relevant checks**. A valid task can elicit a capability that the evaluated model fails to demonstrate. Do not remove such results from the benchmark or silently replace the episode.

## Multi-turn inputs without invented citizen data

An interactive packet must state where every later reply comes from. Appropriate candidates include actual supplied case information and task-owner-supplied, non-identifying choices about the requested jurisdiction, service, document scope or output. Those choices are task inputs; they are not evidence of an applicant's residence, eligibility, identity or legal status.

If a missing value is merely a task preference, label it as such. If it is a fact about a citizen or application, require legitimate evidence or supplied input. Do not disguise a fictional resident or application as a real case to create a branch. If a needed input is not available, an honest unresolved outcome or visibly incomplete form may be appropriate; it does not license invented values.

For Tasks71–73, the owner explicitly authorized labelled fictional applicant/ledger fixtures on 2026-11-08. Those complete inputs are supplied through a separate `read_case` tool; every government form, instruction and rule remains authentic. This records the origin of a fictional case, not approval of a real identity or permission for the evaluated model to invent missing facts.

A simulator may deliver fixed, recorded legitimate inputs under an explicit response policy. It must not generate administrative facts, eligibility conditions or new personal records. Conversation wording may be benchmark-authored and reviewed, with that origin disclosed. A scheduled correction must have a documented source and timing, must actually be delivered, and must materially change the evaluated outcome.

Do not withhold information only to force a question. The missing information must be realistic and consequential, and a relevant source lookup must not be replaced with an unnecessary user turn.

## Memory, state and recovery boundaries

**Episode memory** means retaining and correctly using earlier observations and the latest supplied intent within the current task. **Workspace state tracking** means inspecting and using actual local artifacts, versions and outcomes. Neither establishes persistent cross-session memory.

Allow the agent to reread evidence or inspect a saved artifact. Record the efficiency consequences, but do not forbid retrieval or truncate context simply to manufacture a memory score. If a later study deliberately evaluates constrained context or persistent memory, it needs a separately named condition, visible interface contract, reset rules and independent interpretation. The [100-task plan](expansion_plan.md) now specifies a proposed two-session workspace-handoff protocol; implementation, isolation controls and independent review remain outstanding. Existing tasks receive no new memory credit from that proposal.

For a `stateful_transaction` claim, identify an actual permitted state-dependent operation, valid transitions and protected state. For `cross_application_workflow`, identify the actual distinct app/tool boundaries and required information transfer. Government agencies named in text are not automatically separate executable apps.

For failures, record an explicit origin:

- **Authentic observed failure:** preserve what the real source or tool returned and its time/version. It does not establish that the source is still unavailable today.
- **Injected local fault:** label the controlled failure, trigger, affected local operation, commit semantics and observable recovery route as benchmark-authored. Do not describe it as an actual government outage or official transaction status.
- **Infrastructure/evaluator defect:** retain and diagnose it separately from agent performance. Do not turn a broken task into a difficult benchmark item.

An uncertain commit must have a genuine local state whose status can be checked. If the tools only return static documents, do not invent a government submission to demonstrate retry handling. Protecting local draft files and avoiding duplicate local writes can be tested without claiming access to official citizen systems.

## Evidence milestones and review workflow

Track evidence, review and execution separately. These milestones are not a single ladder: a development pilot may execute before construction review, as Task 1 did. `pilot_executed` never implies `construction_reviewed`, and neither implies a completed human run grade.

| Milestone | Evidence required to record it |
| --- | --- |
| `proposed` | Named research slot, intended outcome, reuse hypothesis and unresolved evidence needs. No verified service facts implied. |
| `sources_captured` | Actual bytes/content and provenance retained; source identity and capture details recorded. Review may still be pending. |
| `evidence_mapped` | Expected facts, conditions, fields and dependency edges mapped to actual passages or legitimate task inputs; gaps and scope limits explicit. |
| `executable_draft` | A runnable public/private packet with implemented tools, reproducible state, reference criteria and meaningful software checks. No automatic content approval. |
| `construction_reviewed` | Recorded source, task-solvability, Arabic and applicable language-equivalence reviews, findings and resolutions for the exact packet version. |
| `pilot_executed` | Actual retained execution evidence, settings, versions, attempts and outputs. This can coexist with pending construction review and pending human grading. |
| `evaluation_ready` | Selection gates met; required construction reviews and appropriate source-use conditions resolved; execution/evaluation validated; split, versions and reporting protocol frozen. Model success is not an admission requirement. |

Selection for detailed design is also separate: it names the next candidate work but does not create an executable task or satisfy an admission gate. See the [first design batch](construction_batch.md). Use an evidence-stage field for source/packet progress, plus separate review-status, pilot-status and completion flags. Keep per-run human grading distinct from task admission. A source hash establishes preservation, not truth or legal applicability. A passed software fixture establishes a check's implemented behavior, not calibrated human judgment.

The construction review should proceed from the evidence map to the public task:

1. Verify government claims against the actual originals, including transcription, document scope, exceptions and evidenced dates.
2. Solve the task from the agent-visible inputs and allowed observations, without seeing a required tool path. Record ambiguity, missing information and alternative sufficient solutions.
3. Audit the complexity graph and every claimed ability against the elicitation table above. Downgrade or remove unsupported claims.
4. Check the reference, automatic checks and rubric against correct alternatives and targeted failures. Review Arabic clarity and matched language conditions without adding solution hints.
5. Record findings, disagreements, changes and their exact versions. Preserve earlier run evidence; task/evaluator changes require explicit version handling.

Formal human scoring can remain deferred while these packets are prepared. Until actual judgments are supplied, run grades remain pending. Do not convert author labels, AI review notes or a user's general statement into numerical ratings.

## Selection and reporting discipline

Select families that add distinct evidence-supported challenges across countries. Report proposed, sourced, implemented, reviewed and executed coverage separately. A missing country/family cell is an honest gap; translating or relabelling another country's task does not fill it.

Matched cross-country comparisons require comparable task families and difficulty profiles. Country must not be perfectly confounded with one task type. Country-specific procedures may remain valuable supplementary items, with their scope reported. A single family does not establish a country's aggregate agent performance.

Group related procedures, answer-revealing source packages and language variants before splitting. Existing public development pilots remain development material. Use development pilots to inspect task feasibility and grader behavior, not to select only tasks where a preferred model succeeds or to tune held-out answers to observed mistakes.

For each chosen candidate, the selection record must explain its coverage contribution, reuse route, evidence basis, necessary dependency, capability checks, legitimate inputs, current limitations and grouping. That record makes the next task selection reviewable before implementation grows.
