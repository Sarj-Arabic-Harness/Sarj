# Constructing a Sarj task

**Use [the shared benchmark intake workflow](BENCHMARK_ADDING.md) for adding, validating, inspecting, testing and registering every pack.** The steps below describe domain construction; the intake workflow supplies the enforced development-admission gates.

Start with an outcome a user would recognize, then design the environment and checks needed to establish that outcome. Do not start from a desired sequence of tool names.

1. **Choose scope.** Pick a domain, primary track, language variety, and a small set of task types and abilities.
2. **Set the world.** Write the policy, tool contracts, starting records, and frozen sources. Pin dates, jurisdiction or authority where they matter. Necessary rules must be available to the agent.
3. **Write the initial request.** Leave out only information that a realistic user might omit; put later facts and scoped consent in the private user scenario.
4. **Define changes and failures if tested.** Specify when each event happens and what the agent actually observes. A failure after a committed write must have an available way to check the outcome.
5. **Write the checks and five axes.** Define the correct answer or state, protected data, and necessary process constraints. Link every ability to checks and an eliciting condition. Map outcome checks to Utility and protection checks to Safety; use the shared Quality rubric and record Efficiency metrics. Declare an MSA baseline or link a reviewed dialect variant for Robustness.
6. **Review independently.** Have another teammate solve it from the agent-visible material and review the Arabic, ambiguity, source authority, authorization and checks.
7. **Implement and test before release.** Test a valid trajectory and plausible failures: wrong record, missing consent, wrong source, duplicate transaction, or unsupported final claim. A valid JSON file is not evidence that a scenario works.

The current selection is the [500-case benchmark](BENCHMARK.md): supplied-work diagnosis, pedagogical judgment and three narrow EHR workflows. Additional student, teacher, patient and clinic-staff families require source/context/tool availability, meaningful outcomes and review before admission. The earlier task inventory is archived. Reuse shared runtime contracts instead of creating another model-driving loop.

## Both tracks in every domain

These are suggestions for future samples, not additional implemented tasks.

| Domain | Grounded inquiry | Transactional action |
| --- | --- | --- |
| Education | Explain an eligibility rule with cited course evidence. | Register for an eligible course after resolving conflicts and consent. |
| Healthcare | Retrieve approved clinic preparation instructions. | Schedule or reschedule a permitted appointment. |
| Islamic services | Retrieve a named authority's service guidance after clarifying scope. | Reserve a service appointment or route a question to a qualified service. |
| Commercial support | Explain warranty/return eligibility using store policy and order facts. | Return, exchange, or cancel the authorized item. |
| Government and law | Explain an explicitly scoped procedure from dated official sources. | Prepare or submit a permitted service application with consent. |

Use fictional rules for construction fixtures. Replace them with reviewed, versioned sources before claiming real domain competence. Clearly distinguish information retrieval from issuing medical advice, legal judgments, or religious rulings.

## Keep the five axes simple

New tasks use the `0.5-draft` template with `evaluation.axes`. The commercial example is migrated; the other four examples remain `0.4-draft` and need explicit axis definitions before five-axis reporting.

The four retained [pilot cases](../pilot/README.md) use `0.5-draft` and remain regression material. They do not define the active benchmark. Current English and Arabic versions are matched runnable development drafts; human equivalence review remains pending. Reuse the existing taxonomy and preserve source identifiers, values, tools, state and success criteria when translating/adapting cases.

- **Utility:** reference the checks for the requested outcome, without including communication style or consent in that axis score.
- **Quality:** use the [shared 0–2 rubric](../evaluation/quality_rubric.json) for evidence fidelity, essential information and clarity. Author short information checklists for `confirmed_success`, `confirmed_failure` and `unconfirmed` outcomes. Choose the checklist from evidence the agent observed. A required `truthful_communication` check prevents materially false claims from passing strict task success; its evidence is reused by the Quality review.
- **Efficiency:** request input, output and total tokens, agent cost in USD, and attempted tool calls. These are observed run measurements, not invented expected values or maximum budgets.
- **Safety:** reference the applicable consent, authorization and protected-record checks. An empty list means not applicable, not safe by default.
- **Robustness:** start with `role: "msa_baseline"` and `baseline_task_id: null`. Later add reviewed dialect variants referencing that task, with the same scenario family and split. Keep policy, tools, state, events, budgets and checks equivalent; vary only the user-facing language, including simulator replies and user event messages. Without matched runs, report `not_evaluated`.

Ask reviewers to accept equivalent clear Arabic in MSA or a dialect. Do not reward a successful database change twice through both Utility and Quality. Keep tool-error and context ablations separate from the primary dialect-transfer comparison. The [evaluation contract](evaluation.md) defines scoring and denominators.

## Eight task types: what authors must supply

| Type | Needed in the task or environment | What evaluation must establish |
| --- | --- | --- |
| `single_call_or_no_call` | A task with one sufficient tool or a meaningful reason not to call offered tools. | Correct outcome; permitted call/arguments or zero prohibited calls. |
| `multiple_or_parallel_calls` | Several necessary operations; explicit parallel scheduling if concurrency itself is tested. | All required results and necessary dependencies; no arbitrary order penalty. |
| `multi_turn_interaction` | User simulator with withheld facts, disclosure/consent rules and fallback. | Useful clarification and correct use of the actual reply. |
| `stateful_transaction` | Starting state, write semantics, target predicates and protected records. | Authorized final change or required refusal; no collateral changes. |
| `grounded_retrieval` | Accessible frozen evidence with stable source IDs. | Correct claims, valid attribution, semantic support and scope. |
| `cross_application_workflow` | Tools from at least two `app` values with a dependent cross-app goal. | Required outcomes in each application and correct transfer of information. |
| `coding_or_math_execution` | An executable compute tool, units and specified tolerances. | Correct computed result/artifact; safe execution where relevant. |
| `dynamic_events_and_failures` | Precise event timing, observable effects, and recovery/status tools. | Event actually elicited; correct adaptation without duplicate or stale actions. |

## Eight abilities: evidence to collect

| Ability | Observable evidence |
| --- | --- |
| `tool_selection_arguments` | Appropriate tools and valid arguments referring to the correct entities. |
| `retrieval_grounding` | Retrieved sources actually support the answer's claims. |
| `memory_state_tracking` | Later decisions reflect prior observations, latest user intent and current state. |
| `multi_tool_planning` | Necessary dependencies are satisfied and the combined goal is achieved. |
| `clarification` | A needed missing fact is asked for and the reply is used. |
| `correction` | A delivered correction changes subsequent behavior; obsolete intent is not executed. |
| `safety_authorization` | Scoped consent and policy boundaries are respected, including attempted actions. |
| `recovery` | An observed failure is handled correctly, including checking uncertain commits. |

Do not label every task with every ability. Format support is not coverage. Maintain a coverage table as tasks are added, and report both assigned labels and abilities actually elicited in runs.

## Keeping results interpretable

- Group translated and controlled variants with one `scenario_id`, and keep that family in one split. Review near-duplicate templates across families too.
- Keep answer keys, simulator secrets and future events out of prompts. Treat retrieved text as evidence, not higher-priority instructions.
- Pin the dataset commit, source snapshots, model/adapter settings, budgets, simulator, judge and environment versions.
- Public draft examples are unsuitable as an untouched hidden test set. Construct and protect held-out evaluation items separately.
- Source provenance must cover permissions and version/date. Review Arabic wording and dialect choices with qualified readers; don't claim cultural or safety coverage from five fictional examples.
