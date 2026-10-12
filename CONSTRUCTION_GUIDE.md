# Sarj construction guide

Research and implementation guidance reviewed on 11 October 2026.

This guide accompanies ten runnable, synthetic authoring examples. They demonstrate a task contract and evaluator design. They have not undergone the domain-expert, linguistic or empirical validation required for a released benchmark. The code does not integrate or reproduce the external benchmarks discussed below. No model evaluation or translator experiment was run.

## 1 The unit we are building

One Sarj item is a versioned **executable episode specification**. It tells the runner what world to start, what the agent can observe and do, how the user and environment respond, and what constitutes success. A JSON row can point to shared components; it need not duplicate all their code.

| Component | What it specifies | Visible to evaluated agent? |
|---|---|---|
| Identity and provenance | Task/family ID, source record and revision, license, domain, capabilities, language conditions, review status | Descriptive metadata may be visible; hidden labels and expected outcomes are withheld |
| Initial request and prior conversation | The user's words, already supplied facts, relevant earlier constraints | Yes |
| Policy and tool contract | Permitted actions, function names, argument types, preconditions, error semantics | Yes, through the declared interface |
| Environment fixture | Starting records, documents, clock, ownership, balances, appointments and other state | Only through permitted observations and tools |
| User policy | Private preferences, answers to clarification, disclosure rules, correction timing and consent conditions | Only the resulting user messages |
| Event schedule | Timeout before/after commit, competing update, correction, unavailable result | Only as the event occurs |
| Evaluation specification | Desired final state, preserved objects, forbidden attempts, required evidence and communication | No |
| Reference solution | At least one permitted execution demonstrating solvability | No |
| Counterexamples | Known wrong executions and why they must fail | No |
| Release record | Version hashes, author/reviewers, validation results and split assignment | Published as appropriate; private test content stays server-side |

Three separate outcomes matter: the **world** is correct, the **actions and interactions** obey the constraints, and the **answer** faithfully describes the result or evidence. A final database alone cannot show that consent occurred before a write. A success message alone cannot show that the write occurred.

For transactional tasks use `success = goal_state AND protected_state AND interaction_constraints AND supported_final_answer`. For grounded inquiry use `success = required_claims AND supporting_evidence AND constraints`, with a reviewed rubric when the answer is interpretive. Report the components alongside the strict conjunction so failures are understandable.

## 2 How the three construction routes fit together

| Route | Starting asset | Work Sarj performs |
|---|---|---|
| Arabic resource adaptation | Utterance, intent label, dialogue, source passage, QA answer or test suite | Select useful content, then add only the environment, interaction and grading that the intended task requires |
| English executable benchmark adaptation | Tools, world, tasks, policies, simulator and some form of grader | Reproduce the source task; audit the evaluator; translate selected language surfaces; validate the complete Arabic episode |
| New synthesis | Approved sources, workflow families, implemented tools and validated fixture templates | Generate candidate specifications and natural language; execute actual tools; review and reject defects |

Record provenance **per component**. One task could reuse an English service engine, use a licensed Arabic policy passage, and introduce a new correction scenario. It is then a newly constructed Sarj episode using those ingredients. It should not be represented as a simple translation of the original QA row.

The appropriate mix follows coverage and validation capacity. Avoid committing to percentages before sampling the resources and measuring the cost of a valid task from each route.

## 3 Selecting resources and individual tasks

First choose the coverage cell: domain, primary capability, workflow family and language condition. Ask what behavior would become measurable if this item were added. Prefer a small set of reusable domain environments to hundreds of unrelated APIs.

Inspect actual records and files from each candidate, not only its paper abstract or dataset name. A practical initial audit is 10-20 varied records, deliberately including edge cases; this is a screening sample, not a statistical quality estimate. Record the following in an intake manifest:

`source_url`, `revision`, `record_ids`, `component_kind`, `language`, `jurisdiction_or_edition`, `license_by_component`, `download_verified`, `execution_verified`, `grader_verified`, `missing_components`, `estimated_adaptation_cost`, `decision`.

Hard gates before release:

1. The chosen use, translation and redistribution are permitted. Inspect dataset, code and source-corpus terms separately. Gated access is a dependency, not evidence of unrestricted reuse.
2. The scenario fits the intended audience and agent role. A clinician's authority to change an EHR is not a patient's assistant's authority.
3. Evidence and task outcome can be independently checked. An unresolved reference answer cannot be repaired by voting among generators.
4. Necessary information is obtainable through the permitted interface or a valid user interaction. Hidden facts alone cannot make the task solvable.
5. The environment can be reset and its dependencies/version pinned. A mock must preserve the behavior relevant to the research question.

Among candidates passing the gates, prioritize capability coverage, realistic information dependencies, reliable evaluation, language relevance and implementation cost. Use explicit reasons for acceptance rather than an unexplained weighted score.

At item level, remove trivial duplicates, internally inconsistent cases, irrelevant domains, impossible constraints and unsupported gold labels. Retain hard but valid cases. Keep public-benchmark adaptations in a clearly labeled evaluation slice; public ancestry creates possible training contamination even after translation.

## 4 How to know which missing components to construct

Work backwards from the user's goal:

1. **Outcome:** what observable answer, artifact or state would satisfy the request?
2. **Evidence:** what facts justify that answer or action, and where can the agent obtain them?
3. **Actions:** which operations are genuinely necessary? Define their inputs, outputs, permissions and changes.
4. **Information gaps:** what is missing initially, who knows it, and what question reveals it?
5. **Temporal dependencies:** what must be remembered, what might change, and which earlier value becomes obsolete?
6. **Constraints:** what must never happen, including attempted operations and unrelated changes?
7. **Evaluator:** how can each claim above be checked without assuming a single action sequence?

| Starting resource | Useful contribution | Typical additions |
|---|---|---|
| Intent classification row | Natural request style and an intent taxonomy | Entity records, policy, disambiguation, tool handlers and state checks |
| Tool-call prediction row | Request, schema and candidate reference arguments | A real handler, fixture, ownership/access rules, errors and outcome checks |
| Multi-turn dialogue | Plausible slots, clarification and correction patterns | Interactive user policy and environment; replaying the next line unconditionally is insufficient |
| QA pair | A question and candidate answer | Licensed supporting evidence, retrieval access, distractors and citation checks if building a grounded task |
| Coding problem with tests | Specification, starter function and behavioral tests | Isolated runtime, dependencies, file permissions and additional changed-requirement or repository context if relevant |
| Executable benchmark episode | Much of the complete task package | License review, reproduction, selected language changes and revalidation |

Missing memory is not automatically a defect. A one-turn lookup need not require conversational memory. To evaluate memory, introduce a meaningful earlier constraint or a state change that affects the correct outcome. An arbitrary long preamble or a pointless save operation adds length without establishing that capability. Test necessity: removing the earlier constraint should change what a correct solver needs to do.

Example: an Arabic intent label meaning “change delivery address” gives a useful seed. Sarj still needs an owned order, shipping status, possible addresses, an update operation, the user's confirmation rules and an evaluator. If the user later corrects an apartment number, the old number must become invalid and the fixture must allow the corrected one. The grader checks the latest address, the unchanged other orders and any required consent event.

## 5 A valid synthesis pipeline

Use a **specification-first, execution-verified** pipeline. An LLM can propose candidate text and configurations, but actual tools determine state transitions and observations.

1. **Freeze sources and workflow family.** Choose allowed documents/policies, precise editions, tool versions and source rights. Put the relevant evidence in a manifest. For legal, clinical and religious content, obtain the appropriate expert review or limit the task to reviewed administrative/source-retrieval behavior.
2. **Write the semantic task contract.** Define goal, initial constraints, missing facts, user knowledge, permissions, stopping conditions and expected evidence. Do this before drafting the dialogue.
3. **Instantiate a valid fixture.** Generate typed records and verify foreign keys, dates, units, ownership and feasibility. Prefer template-controlled values. Record the random seed if sampling is used.
4. **Implement or reuse tools.** Give every tool a typed contract, actual handler, preconditions, state effects and defined failure behavior. Do not fill tool observations with unverified generated text.
5. **Write a reference execution and independent grader.** The reference uses the same information-access and user-consent interface as the evaluated agent. The evaluator checks the semantic specification. A different person reviews it so generator and grader do not silently share the same error.
6. **Challenge the evaluator.** Run a wrong-entity action, omitted approval, stale correction, duplicate write, fabricated completion, unsupported citation and unrelated state change where applicable. Run an alternative correct plan as well. Store expected failure reasons.
7. **Draft and review Arabic interaction.** Generate wording from the accepted contract. Check clarity, naturalness, entity preservation, intended ambiguity and what is deliberately omitted. Verify that the simulator reveals only the facts justified by the agent's question.
8. **Create controlled variants.** Change one or a small number of semantic conditions: an exception, an ambiguity, a dependency, a correction, or a failure. Revalidate every variant. Names and paraphrases alone do not add independent semantic coverage.
9. **Review, split and freeze.** Group by workflow/source family before assigning development versus evaluation. Keep translations and close derivatives together. Record technical, linguistic and expert approvals, hashes and all unresolved issues. A candidate becomes releasable only after the relevant gates pass.

Published methods provide useful pieces. [APIGen](https://arxiv.org/pdf/2406.18518) separates format checks, actual API execution and semantic review. [APIGen-MT](https://arxiv.org/pdf/2504.03601) validates a blueprint before simulating interaction. [TaskCraft](https://arxiv.org/pdf/2506.10055) suggests source-grounded composition in depth and breadth. [ToolACE](https://arxiv.org/pdf/2409.00920) provides schema and dialogue-generation ideas, but its simulated responses and non-executing verification do not replace Sarj's end-to-end tests.

For quality estimation, retain rejection reasons and review time per accepted item. A generator's acceptance rate is useful process data. The target model's success rate should not be the sole acceptance criterion: selecting only tasks it solves or fails biases the benchmark.

## 6 Adapting an English benchmark correctly

Begin with a small reproducible source slice. Pin code, data and evaluator revisions; run the reference checks in the source language; preserve original IDs and record any fixes. Establishing this before translation makes later failures attributable.

| Surface | Controlled Arabic-user comparison | Fully Arabic interface condition |
|---|---|---|
| User request and later dialogue | Translate, preserving omissions, corrections and consent timing | Same |
| System policy | Keep the declared version constant | Translate as a separately documented change |
| Tool/parameter names, IDs, keys, type and enum tokens | Keep canonical symbols | Usually keep canonical symbols; changing them is a separate experiment |
| Tool descriptions | Keep fixed | Translate descriptions while preserving contracts |
| Free-text arguments and display names | Use the declared language/alias contract | Localize reviewed strings; retain a mapping to canonical values |
| Tool observations | Keep backend facts and language condition fixed | Translate allowed display fields; preserve state, error and quantity semantics |
| Retrieved corpus | Hold corpus and retrieval setup fixed | Translate licensed evidence, reindex and revalidate answer support |
| User simulator | Keep the same private facts and transition rules | Change wording while testing equivalent disclosure/helpfulness |
| Grader | Preserve language-neutral predicates; accept reviewed answer equivalents | Repair language-sensitive matches and evidence-span mappings |

Translating a US legal rule preserves a US legal task. Adapting it to another jurisdiction changes task semantics and requires new sources and golds. Likewise, changing calendar conventions, medication catalogs or service policies is substantive localization.

Audit active reward components. The current [tau evaluation guide](https://github.com/sierra-research/tau2-bench/blob/main/docs/evaluation.md) describes language-sensitive communication checks; an English expected string can reject a valid Arabic statement. A field present in a task file may also be merely diagnostic unless the configured reward uses it. Inspect code and configuration together.

For the model-versus-harness experiment, first freeze the language conditions under a neutral harness. Later introduce Arabic-aware processing as a declared treatment, keeping the task, model, budget and environment fixed. Automatically normalizing Arabic inputs in only one baseline would otherwise mix benchmark construction with the intervention being measured.

## 7 What the ten examples demonstrate

The companion `TASK_EXAMPLES.md` describes each fixture, user behavior, tools, valid execution and failure case. The runnable JSON is authoritative for exact IDs and values. There are two examples per domain, covering return/recovery, correction, form drafting, dated retrieval, clinic logistics, ambiguous document identification, humanities evidence, corrected arithmetic, source attribution and itinerary planning.

These ten are a teaching slice, not coverage of the full proposed benchmark. In particular they do not establish dialect robustness, adversarial injection resistance, cross-session memory, free-form humanities quality or code-generation competence. A separate coding workflow would require an actual isolated execution service and behavioral tests; arbitrary Python execution inside this tutorial would not provide that isolation.

The tutorial uses synthetic laws, clinic instructions and source catalogs clearly identified as demonstration content. It is not a source of actual legal, medical or religious guidance. Replace them with licensed, frozen and reviewed evidence before constructing substantive domain items.

The tutorial's structured interaction keys make clarification and consent mechanically testable. They do not establish that a natural-language question was adequate. A released conversational benchmark must also evaluate the utterance's meaning and validate its simulator or matcher. The final structured answer checks factual slots/citations; interpretive adequacy and contradictions in unrestricted prose require additional reviewed grading.

## 8 Organizing code and responsibilities

Keep domain tools and environment code shared. Store scenario-specific initial records and expectations in data files. An evaluated agent receives an allowlisted public view and tool observations; private user data and gold expectations remain in the runner. If the agent has filesystem tools, store evaluation assets in a separate process/container or service. Python naming conventions and a JSON key called `private` are not an access-control boundary.

A practical three-person allocation is: one environment/tool owner, one source/task/Arabic owner, and one evaluator/quality owner. Rotate reviews so a task author does not provide its only correctness judgment. Bring in domain expertise for content that requires it. Track one complete vertical slice through all three roles before scaling.

Start by making a few examples fully reproducible, then try a small set of diverse families from each construction route. Scale only once rejection reasons, review effort, simulator behavior and evaluator failure tests are understood. More generated rows do not repair an invalid task contract.

Release checklist for each item:

- Source/version/rights and derivation recorded.
- Public/private information boundary reviewed.
- Every required fact accessible through an intended channel.
- Tool effects, errors, clock and reset behavior defined.
- Reference execution passes the actual tools and interaction gates.
- Relevant counterexamples fail for the right reasons; a valid alternate plan passes.
- Final state, protected state, attempts, evidence and communication graded as needed.
- Arabic wording and any paired versions reviewed; intended ambiguity preserved.
- Family/source split assigned; variants do not cross into the other split.
- Domain review complete where necessary; no unresolved critical defects.
- Language, tool, environment and grader revisions frozen together.

The examples supply a concrete starting format for this checklist; their synthetic fixture checks are not a substitute for the remaining release reviews.
