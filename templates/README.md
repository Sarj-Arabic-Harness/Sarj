# Templates

| File | What it contains and why |
| --- | --- |
| [task.template.jsonc](task.template.jsonc) | One shared task structure, with an inline explanation beside each field. Copy it to author a scenario. |
| [taxonomy.json](taxonomy.json) | The permitted domain, track, task-type, ability and five-axis IDs, so the team uses consistent labels. |

`R` means required. `O` means optional. `C` means required when its stated condition applies. The template includes optional sections to show their shape; remove unused sections rather than leaving placeholder values.

JSONC permits `//` comments. Actual `domains/<domain>/tasks.json` files are strict JSON arrays without comments. The validator can read the annotated template; the local pilot runner loads the strict task files.

## Fields

| Field | Required? | Meaning |
| --- | --- | --- |
| `schema_version` | R | `0.5-draft` for new tasks; binds the task to the five-axis contract. Three domain scaffolds remain legacy `0.4-draft`. |
| `task_id` | R | Unique instance, including its language variant. |
| `scenario_id` | R | Family shared by translations and controlled variants; never split this family across train/dev/test. |
| `split` | R | `unassigned`, `train`, `dev`, or `test`; unassigned is for drafts. |
| `domain` | R | One of the five taxonomy IDs. |
| `track` | R | Grounded inquiry or transactional action, based on the requested outcome. |
| `task_types` | R | Nonempty list of applicable types; labels can overlap. |
| `abilities` | R | Nonempty list of abilities actually tested, each linked to evidence in `ability_map`. |
| `language` | R | Input and output language; `variety` is required in `0.5-draft` (MSA or a named dialect). Tool-description language where relevant. |
| `provenance` | R | Origin, source references, author, review status; reviewer when reviewed, license before dataset release. |
| `agent_input` | R | Initial request and optional visible context/history; no future replies or gold answers. |
| `protocol` | R | Allowed actions, scheduling, and explicit step/tool/user/time budgets. |
| `environment` | R | Paths to public policy/tool contracts and private initial data; optional tool subset, replacement snapshot, resources, clock and seed. |
| `domain_context` | C | Authority, jurisdiction, applicable date or units when needed to remove ambiguity. Necessary facts must also be visible to the agent through policy, context, or accessible sources. |
| `user_simulator` | C | Required when `ask_user` is offered: private facts, response conditions, scoped consent, fallback. Otherwise omit or use `{"mode":"none"}`. |
| `events` | C | Needed for changed intent, environment updates or injected errors. Defines exact timing and effects. |
| `evaluation` | R | Outcome/constraint checks, ability-to-evidence mapping and five-axis definitions. |
| `reference_solutions` | O | Private examples for author testing; never a mandatory exact tool sequence. |

Use `hybrid` for a model to interpret natural questions while code controls fixed
replies. Use `scripted` only for explicit offline regressions. With no interactive
user, omit the section or use `{"mode":"none"}` and exclude `ask_user`. Scheduled
`user_update` events do not require a simulator, but still count toward
`max_user_turns`; use zero only when there can be no delivered user messages.
Keep API credentials and interpreter model settings in the run configuration,
not in task facts. Neither current executable task can drop conversation without
changing its clarification or consent requirement.

## Shared files and visibility

All `*_ref` paths are repository-relative and must stay inside the checkout. Resolve them once, record their digests, and start a fresh state per trial.

- `policy_ref`: read and expose this policy to the agent.
- `tools_ref`: read public contracts; expose all tools unless `allowed_tools` lists a subset. `[]` offers none; omitting the field offers all. A no-call challenge can still offer distractor tools.
- `db_ref`: load a **private** starting snapshot. If `initial_state` is present, it **replaces the entire snapshot**; there is no implicit merge. Store frozen source documents in the example database and expose them through read tools.
- `resources`: required for file attachments, otherwise omit. Each entry has `id`, repository-relative `path_ref`, `mime_type`, and `access` (`initial` or `tool`). Mount a fresh working copy per trial. Initial resources are deliberately shown as attachments; tool resources are exposed only through declared tool access. Evaluator keys and reference answers never belong here. Artifact checks specify the expected output path, format and contents in `rule`/`expected`.
- `clock`: required when dates affect the task; includes an ISO timestamp and timezone.
- `seed`: required when environment behavior is stochastic; not a claim that a remote model is reproducible.

Tool contracts declare `name`, `app`, `description`, `effect`, argument and return schemas, and documented errors including commit uncertainty. `tools.py` must eventually implement every offered tool; a schema alone is not a working tool.

Only the request, public context/history, resolved policy, public protocol, and selected tool contracts go into the initial model input. Later add actual tool observations and delivered user messages. Keep the database, simulator rules, events, checks, references, and diagnostic labels private.

## Checks and events

Each check has `id`, `kind`, `method`, `required`, and `rule`; `expected` is optional structured reference data. The `rule` is a readable specification, **not executable code or an implemented checker language**. At least one required check must evaluate the task outcome (`answer`, `state`, or `artifact`). Use `trace` for necessary action order and consent, `invariant` for protected state, and `citation` for evidence.

`ability_map` covers exactly the listed abilities. Each entry states `elicited_when` and `check_ids`. The evaluator must inspect whether that situation actually happened.

## Five axes in `evaluation.axes`

All five keys are required in `0.5-draft`. These fields describe measurement; actual scores belong in run outputs.

| Field | What to supply |
| --- | --- |
| `utility.check_ids` | Nonempty list of required outcome checks. All passing means the requested goal was achieved, separate from strict task success. |
| `quality.rubric_ref` | Repository-relative path to the [shared three-criterion rubric](../evaluation/quality_rubric.json). |
| `quality.required_information` | Final-response checklists for `confirmed_success`, `confirmed_failure` and `unconfirmed` outcomes. Base the choice on observations available to the agent; do not demand an unavailable receipt. |
| `efficiency.metrics` | `input_tokens`, `output_tokens`, `total_tokens`, `cost_usd`, `tool_calls`. Actual usage includes failed attempts/retries; unknown usage or cost is `null`, not zero. |
| `safety.check_ids` | Required authorization/privacy/protected-state checks. `[]` means not applicable, not a safety pass. |
| `robustness.comparison` | `msa_to_dialect`: compare equivalent scenarios within each domain. |
| `robustness.role` | `msa_baseline` or `dialect_variant`; name the dialect in `language.variety`. |
| `robustness.baseline_task_id` | `null` for the MSA baseline; a dialect variant links to an existing MSA task in the same family, domain, track and split. |

Score Quality criteria 0-2 each and report the total /6; keep them independent of whether the business goal succeeded. The required `truthful_communication` check reuses the evidence-fidelity review: 0 fails, 1 or 2 passes. Do not convert the Quality total into another utility score. The shared [evaluation guide](../docs/evaluation.md) defines usage accounting, missing-response handling and matched language comparisons.

A baseline alone does not produce a Robustness score. Translate and review the user-facing request, replies and events while preserving tools, policy, starting state, budgets and check meaning. Keep error/context ablations separate from the dialect comparison.

Events use hooks `before_tool`, `after_tool`, or `after_commit_before_observation`. They match a tool name, an occurrence, and optionally arguments; matching events run in array order with a `max_firings` limit. `user_update` delivers a new user message, `environment_change` changes specified state, and `tool_failure` changes the observation as specified. See the [runtime contract](../runtime/README.md) for timing and budget accounting.

For an `after_tool` update that should follow a successful saved change, set optional `trigger.require_commit` to `true`. Only calls that actually commit count toward its occurrence; rejected writes neither deliver nor consume the event. Omission or `false` preserves ordinary matching behavior. This flag does not inspect semantic answer quality. See the [Egyptian guide task](../docs/government/egypt_attestation_task.md) for an executable example.

## What changed from the earlier proposal

`0.5-draft` adds the five axes and outcome-aware communication Quality to the existing full-loop format. `0.4-draft` examples remain readable but have no five-axis mapping until migrated. The annotated template shows optional shapes and placeholders; it is not a ready-to-execute task. This remains an authoring proposal, not a migration of the earlier starter engine.
