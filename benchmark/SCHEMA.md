# Benchmark record and file schema

The corpus reuses the team's **`0.5-draft` task envelope**. [task.schema.json](task.schema.json) is a formal Draft 2020-12 profile for this 48-case development corpus; it is not a replacement universal schema for every legacy/team task. [templates/task.template.jsonc](../templates/task.template.jsonc) remains the annotated shared authoring template. The construction validator, runtime and case-specific checkers enforce additional semantic constraints.

## Task envelope

Both domain task files are UTF-8 JSON arrays. Each object contains these fields:

| Field | Meaning in this corpus |
| --- | --- |
| `schema_version`, `task_id` | `0.5-draft` and a unique language-specific instance ID. |
| `scenario_id`, `split` | Stable grouping and assigned partition. Every current row is `dev`; related roles/translations must remain together. |
| `domain`, `track`, `task_types`, `abilities` | Education/healthcare, inquiry/action mode and shared taxonomy labels. Labels do not prove capability or enable parallel scheduling. |
| `language` | Request/output `ar`, variety `MSA`, tool descriptions `en`. It does not imply all components are Arabic. |
| `provenance` | Declared origin, sources, author and draft review state. Imported adaptations additionally carry source ID/revision/row/line/raw path, attribution and license/change information. |
| `agent_input` | Public `user_request`, optional public `context` and actual prior `history`. No private gold or future reply belongs here. |
| `protocol` | Allowed typed actions, sequential scheduling, budgets and optional final-response JSON Schema. |
| `environment` | Repository-relative policy/tool/database paths, offered tool subset and optional public clock. Database state is host-only until authorized observations expose projections. |
| `domain_context` / `pilot_family` | Private routing/scope metadata. Education uses `domain_context.pilot_family`; healthcare uses a top-level family extension. |
| `user_simulator` | Private HP1 bounded confirmation rules and approval/decline replies. Actual delivered replies become public. |
| `evaluation` | Private checks, optional targets/oracle/rubric links, ability mappings and separate five-axis measurement contracts. |
| `benchmark_metadata` | Corpus-specific inspection, grouping, provenance, language and review extensions described below. |

`benchmark_metadata` requires `family`, `difficulty`, `challenge_tags`, `data_origin`, nullable `source_sample_id`, `adaptation_status`, `translation_status`, `review_status` and `component_languages`. Component languages identify request, response, policy, tool descriptions and fixture text. Education also records source/problem groups and lineage. Healthcare's problem grouping and outcome descriptions remain domain metadata; the shared inspection resolves a stable group for every row.

`provenance.origin` distinguishes synthetic original content from actual imported/adapted source content. Citing a research method does not turn an original synthetic case into an imported row. `source_sample_id: null` means there is no imported source instance for that case; it does not mean no research influenced its design. The six MathDial problems each have two role instances, grouped by source qid as well as scenario. Raw source train rows remain local Sarj dev adaptations.

## Typed tools and actions

A public tool contract declares `name`, `app`, `effect`, `description`, `parameters`, successful-result `returns` and documented `errors`. Argument/result schemas enforce types, required keys, bounds and additional-property rules. Runtime error observations are separate from the successful result schema:

```json
{"ok": false, "error": {"code": "INVALID_ARGUMENTS", "message": "...", "commit_state": "not_committed"}}
```

Tool actions require `type`, `name`, JSON-object `arguments` and unique `call_id`. A final action has `type: final` and `content`. ES2/ET1 final content is nonempty Arabic prose. Healthcare declares object schemas for factual success and legitimate absence/non-booking reports. HP1's `ask_user` additionally carries a structured booking `proposal`; a matching delivered host approval authorizes the write. The proposal does not prove the Arabic question disclosed its terms faithfully, so natural-language disclosure has a separate manual check.

ES2 offers no tools. ET1 has target-scoped assignment/submission/draft reads, atomic draft creation and deliberately forbidden publication/grade tools. `evaluation.target` binds assignment, submission, course and learner IDs; the submission's observed version is checked separately. HP1 scopes availability, booking and persisted readback. HC1 scopes identity and observation listing; no mutation is authorized. Unknown, malformed or forbidden attempts are logged. A blocked action can still violate a required process/safety check.

The local runtime uses python-jsonschema with format checking and rejects non-finite JSON values. Frozen clock and timezone are fixture conditions, not the machine date. State resets for each trial, including handler counters/idempotency and approval state. A final answer cannot create a business artifact.

## Files and visibility

| Location | Contents and access |
| --- | --- |
| `education/tasks.json`, `healthcare/tasks.json` | Complete private task records, including public input fields and private evaluation metadata. |
| `*/cases/<task_id>/policy.md`, `tools.json` | Public rules and offered interfaces. |
| Education `fixture.json`; healthcare `db.json` | Independent private starting state for each role instance. Only authorized tool projections are visible. |
| Education `oracle.json`, `rubric.json` | Private mathematical answer/first-error/assistance boundaries and explicit case review criteria. Healthcare targets/policies/checks encode its private outcome predicates. |
| `*/references.json`, education `alternative_references.json` | Private authored action sequences, including expected final content. These are replay data, not mandatory exact model transcripts. |
| `*/translations.json` | Unreviewed English counterpart authoring data. Education uses a `variants` array keyed by `source_task_id`; healthcare uses task-ID mappings. Neither is a complete active translated task file. |
| `translation_pack.json` | Editable request/policy/tool/simulator and authorized teacher fixture prose, with frozen source contracts. It excludes private answers, protected classmates and grades. |
| `*/catalog.jsonl`, combined catalog | Inspectable per-task indices; task files and referenced artifacts remain authoritative. |
| `sources/raw`, `selected`, manifests/evidence/licenses | Original source rows, extracted author payloads, mathematical/source audits and retained provenance evidence. Keep source gold/profiles/conversations private. |
| `manifest.json` | Local inventory/content hashes for a deliberate authoring freeze. It does not establish release readiness. |
| `INSPECTION.md` | Generated author-facing cards for every task and its resolved data. |
| `runs/...` | Private trace, initial/final state, actual final response, counters, hashes, evaluations and review forms from one execution. |

The runtime public view projects request/context/history, public policy, permitted tool contracts, protocol and delivered conversation. It excludes complete fixtures, targets, check rules, source gold, rubrics, reference actions and private snapshots. Copying an author inspection wholesale into a model prompt invalidates that boundary.

## Grading and language data

A check defines `id`, `kind`, `method`, `required`, `rule` and optional private expected data. Implemented deterministic bindings inspect state/trace/facts. `method: rubric` remains pending until two independent evidence-cited human judgments agree; prose rules are not executable code. ET1 feedback is reviewed from the actual stored body. Correct-work controls use `first_incorrect_line: null` and criteria that forbid invented errors. Legitimate healthcare negative outcomes require observed unavailability, decline or complete absence evidence.

All required checks plus normal completion determine strict success. Utility references its own outcome checks; Safety references protection/authorization checks. Quality uses the shared three-criterion 0–2 rubric independently of business completion; `truthful_communication` uses evidence fidelity as a required gate. Efficiency preserves missing token/cost measurements. Robustness remains `not_evaluated` without reviewed matched dialect trials. There is no five-axis weighted total.

The active mix is Arabic request/output, English policies/tools/errors and healthcare context, Arabic education problem/work prose, and mixed healthcare fixture text. Identifiers, schemas, enum values, units and math remain canonical. English drafts and exported editable translation units remain authoring material. Translation packs freeze source text, links and contract hashes; reviewed units require text and two reviewer identifiers. Structural validation cannot authenticate reviewers or establish semantic equivalence, and it promotes no tasks automatically.

The authoring validator cross-checks redundant education oracles against source payloads, role-pair gold, explicit grading expectations and actual exposed problem/work. Imported labels cannot be removed while a source-backed oracle remains. This detects structural contradictions, not arbitrary semantic translation errors. See the [audit](AUDIT.md) for verified counterexamples.

Runtime question/final events record `delivered`; rejected attempts stay host-only and cannot receive communication credit. Accepted `final_response` and actually delivered question/reply pairs support older-record compatibility. Quality reports its own review coverage, so automatic silence zeros are not counted as human-reviewed scores. Aggregate results include family, execution mode and source-group counts, with separate pending/unscored denominators for fixed-response, interactive and tool workflows.
