# Education

This folder proposes an educational service environment. The included Arabic example computes a weighted grade from fictional records and a course rule. It does not change a grade or contact a real institution.

The files listed below remain **legacy authoring examples**. The new `tools.py` implements the separate [ES2/ET1 pilot contracts](../../pilot/education/README.md), selected through the shared local runner; it does not make this older weighted-grade example executable.

| File | What belongs here and why |
| --- | --- |
| `policy.md` | Public instructions: permitted student records, calculation rules, evidence and no grade changes. |
| `db.json` | Synthetic starting course, assessment and student records; reset these before each trial. |
| `tools.json` | Public names, argument/return schemas and errors for every tool needed by the example. |
| `tasks.json` | An array of scenarios with Arabic requests, environment references and hidden evaluation rules. |
| `tools.py` — planned | Implement the contracts against a fresh database copy. Do not claim executable support before this exists. |

## Example and connections

`education-001-ar` asks for the overall grade of student `S-101` in `C-101`. `get_course_policy` reads the grading weights and source ID from `db.json`; `get_student_marks` reads that student's scores; `calculate_weighted_grade` performs the calculation without updating stored records. The answer is **77/100**: `80×0.30 + 90×0.20 + 70×0.50`.

The evaluator checks the final answer, its supported explanation and citation, the actual computation, and unchanged records. It accepts any permitted ordering of the independent reads. Agent inputs contain the request, policy and tool descriptions; complete database records and evaluation expectations are not initial agent context.

## Scope to grow

Both `grounded_inquiry` and `transactional_action` can use this layout. Candidate tasks include course guidance with citations, clarification of a course choice, schedule changes with permission, and recovery from an enrollment error. The current example illustrates `grounded_retrieval`, `multiple_or_parallel_calls` and `coding_or_math_execution`; its dispatch is sequential, so it does not measure parallel speed.

## Replace the example

1. Write the service policy and freeze the evidence and synthetic records it needs. Obtain permission before using real student material.
2. Implement and test the offered tool contracts, then bind the domain to the runtime.
3. Add a task with a new task/scenario ID, a clear outcome, protected-record checks and evidence for each ability label.
4. Have a domain reviewer and Arabic reviewer check it; keep related language variants in the same split and run positive and failure cases before release.
