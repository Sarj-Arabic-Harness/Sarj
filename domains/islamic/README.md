# Islamic services

Use this domain for grounded guidance from explicitly scoped sources and authorized service workflows. Distinguish administrative service rules from a religious ruling; do not assume one authority or interpretation applies to every task.

| File | What it contains and why |
| --- | --- |
| [policy.md](policy.md) | Public rules for the fictional Noor preparation inquiry. |
| [tools.json](tools.json) | Public contracts for locating and reading a branch-specific guide. |
| [db.json](db.json) | Two fictional branch guides with different instructions and a protected booking. |
| [tasks.json](tasks.json) | One grounded inquiry, private branch disclosure and success checks. |
| `tools.py` **(planned)** | Handlers to filter guide metadata and read the requested guide without modifying records. |

## Included example: `ISL-GI-001-ar`

The user asks what to bring to a zakat consultation, but does not name the branch. The agent should ask, receive “northern branch,” retrieve that branch's guide, and answer in Arabic with its source. The service guide requires a booking reference and a written list of questions; it says not to send sensitive documents in chat.

The evaluator checks the correct requirements, actual support from `NOOR-NORTH-PREP-v1`, the clarification, and unchanged business records. A southern-branch answer or an unsupported religious conclusion fails. The source content is synthetic administrative material, not religious guidance.

This example is a **specification**, not an executable task. Implement the tools, simulator matching and checks before evaluation. Metadata lookup and document reading are the intended discoverable route; grading should accept any allowed route that obtains the same evidence after resolving scope.

## Extend this domain

- Grounded inquiry: named-source explanations, authority clarification, document comparison and scoped calculations where reviewed guidance permits them.
- Transactional action: appointment reservation, submitting a service question, or another explicitly authorized administrative change.
- Keep authority/school, source version and relevant date in `domain_context` when they matter; make essential scope accessible to the agent.
- Obtain independent Arabic and domain review before using real religious material. The draft does not claim to measure the ability to issue rulings.
