# Constructing a Sarj task

Start with an outcome a user would recognize, then design the environment and checks needed to establish that outcome. Do not start from a desired sequence of tool names.

1. **Choose scope.** Pick a domain, primary track, language variety, and a small set of task types and abilities.
2. **Set the world.** Write the policy, tool contracts, starting records, and frozen sources. Pin dates, jurisdiction or authority where they matter. Necessary rules must be available to the agent.
3. **Write the initial request.** Leave out only information that a realistic user might omit; put later facts and scoped consent in the private user scenario.
4. **Define changes and failures if tested.** Specify when each event happens and what the agent actually observes. A failure after a committed write must have an available way to check the outcome.
5. **Write the success checks.** Define the correct answer or state, protected data, and necessary process constraints. Link every ability to checks and an eliciting condition.
6. **Review independently.** Have another teammate solve it from the agent-visible material and review the Arabic, ambiguity, source authority, authorization and checks.
7. **Implement and test before release.** Test a valid trajectory and plausible failures: wrong record, missing consent, wrong source, duplicate transaction, or unsupported final claim. A valid JSON file is not evidence that a scenario works.

The user owns Islamic services and commercial customer support. Assign the remaining three domains to the other two teammates as a two-domain and one-domain allocation. Use one shared template and cross-review rather than separate domain-specific formats.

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
