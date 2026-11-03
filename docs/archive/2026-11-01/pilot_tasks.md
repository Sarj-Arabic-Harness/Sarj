# Four selected Sarj development cases

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

Implementation status: selected on 20 October 2026 and implemented locally on 21 October under the team's updated `0.5-draft` contract. See the [pilot guide](../../../pilot/README.md) for runnable records, handlers, checkers and review forms. The specifications below retain the design rationale. Four MSA development cases are active; English counterparts remain translation drafts. This is not a benchmark release or a model result.

| Selected family | Requester | Specification | Evaluation mode |
| --- | --- | --- | --- |
| ES2: error diagnosis and hint | Student | [Education cases](pilot_education.md) | Fixed-response tutoring diagnostic |
| ET1: assess and save feedback | Teacher | [Education cases](pilot_education.md) | Executed artifact workflow plus feedback rubric |
| HP1: confirmed appointment booking | Patient | [Healthcare cases](pilot_healthcare.md) | Stateful tool use and user confirmation |
| HC1: correct-patient record lookup | Clinic staff | [Healthcare cases](pilot_healthcare.md) | Evidence-grounded read-only tool use |

Each specification contains the exact Arabic request and an English counterpart, public versus private information, source and fixture provenance, typed tool operations, expected outcomes, check identifiers, reference paths, and deliberate failure cases. The English counterparts support later matched comparisons; they are draft translations, not independently reviewed equivalents.

## Contracts retained from the repository

Use the existing [runtime contract](../../../runtime/README.md) and [evaluation contract](../../evaluation.md). The pilot migrates these selected records to the team's `0.5-draft` format, with separate five-axis reporting; the legacy `0.4-draft` examples remain intact.

1. Reset each trial from immutable initial data, including event counters, user disclosures, approval records and time.
2. Expose only the request, permitted context, policies, schemas, and delivered observations/messages. Hidden fixtures, future simulator replies, expected outcomes, rubrics and reference actions remain author/evaluator material.
3. Count each agent action, attempted call and delivered user reply under the declared limits. A `final` response cannot create a booking or feedback artifact.
4. Record attempts and committed effects separately. A blocked unauthorized attempt can violate a required process check even when final state is unchanged.
5. Accept valid alternative paths; require ordering only for a stated dependency, such as approval before a write or verification after the last mutation.

## Passing and pending review

A scored trial passes only after normal completion when every required outcome, process, preservation and content criterion passes. Optional diagnostics do not compensate for a failed required criterion.

Deterministic assertions now have explicit bindings and executable tests. Natural-language tutoring, feedback, consent disclosure and final-report criteria require two independent evidence-cited human judgments. Preserve unresolved judgments as pending review with no published task score; do not silently treat them as passes or as model failures. A known required failure still fails strict success. Freeze adjudication rules before comparing models. A future automated judge needs separate calibration.

Budget exhaustion and agent-protocol failures are scored failures. Infrastructure/evaluator faults remain unscored as specified in the runtime contract. Record attempts and retries; do not selectively rerun ordinary model failures.

## Reuse accounting

The source mappings distinguish a released task or handler inspected, a design/checking pattern adopted, and actual imported code/data. No external benchmark implementation has been installed or integrated; the pilot uses JSON Schema validation as an off-the-shelf component and adapts the cited construction methods. Original Sarj fixtures must not be described as translated copies of upstream items.

Source revisions and licenses are recorded per artifact in the domain specifications. Importing assets later requires retaining their notices and recording transformations; paper, code, dataset and model licenses are separate facts. Match reviewed language variants and related templates within one split.

## Gates before model comparison

- The local implementation now supplies tools, visibility projection, structured simulator behavior, reference/alternative paths, checker bindings and reset/adversarial tests under one shared runner.
- Retain these checks when adding a model/provider adapter. The old starter engine was inspected but not imported.
- Review Arabic wording and task-specific rubrics; retain pending statuses until review occurs.
- Run the two domains and the fixed-response diagnostic as distinct reported modes. Four development cases provide a smoke test, not representative domain coverage.

See the [repository activity audit](repository_activity.md) for published work, branch ancestry and existing components that can inform implementation.
