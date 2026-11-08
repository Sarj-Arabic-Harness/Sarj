# Government task package layout

Use one package under `domains/government/scenarios/<service>/` for each distinct
task. Register it once in `scenarios/manifest.json`. Keep IDs and source/split
groups stable; Arabic/English tool conditions and repeated model runs do not
increase the task count.

| Component | File | Visibility and responsibility |
|---|---|---|
| Request, protocol, private events and checks | `task.json` | The runtime exposes `agent_input` and public protocol only. Do not send the entire file to an evaluated model. |
| Shared minimal evidence instruction | `policy.md` | Public Arabic citation/output contract, not the reference solution. |
| Tool interface | Task-local catalogs or shared `workspace_tools.json` / `workspace_tools.ar.json`, plus local `conditions.json` | Public names/arguments/results/errors; equivalent documentation languages. |
| Tool implementation and condition binding | `tools.py`, `conditions.py` | Execute only the documented local operations. Shared validation avoids copied infrastructure. |
| Initial local state | `db.json` | Document catalog or empty preparation store. Explicitly labelled fictional cases, when used, live in separate case fixtures/files; no invented government records. |
| Official resources | `evidence/`, shared `resources/`, or retained source-register paths | Original bytes and capture provenance. Missing resources are recorded as missing. |
| Complete addressable text | `full_sources.json`, `documents/`, `full_corpus.py` | All retained pages/lines; source-specific integrity verification and extraction limitations. |
| Provenance | `source_notes.json`, optional `source_map.json` / `source_manifest.json` | Reviewer-only scope, original paths, hashes, uncertainties and evidence mapping. |
| Fictional case inputs | `case_fixture.json`, optional `case_files.json` / `case_files/` | Explicitly authorized test facts, separate from authentic government sources; never presented as genuine applicant documents. |
| Expected outcome | `reference.json`, `reference_answer.md`, and (workspace tasks) `reference_bundle.json` / `expected_results.json` | Private acceptance criteria and an example; allow other supported wording/ranges. |
| Evaluation | `checks.py`, `evaluation_protocol.md` | Deterministic guards and the exact semantic review boundary. |
| Authored controls | `evaluation_cases.json` / fixtures and a software runner | Deliberately correct/incorrect software examples, never extra benchmark tasks or human scores. |
| Local artifact storage, when needed | `workspace.py` or task tool code | Actual immutable files/state with reset, integrity and valid alternative paths. |
| Task explanation | `README.md` | Outcome, sources, capabilities, limitations and review links. |

Common execution lives in [runtime/](../../runtime/README.md), common outcome and
Quality evaluation in [evaluation/](../../evaluation/README.md), and government
interface/grading helpers in [shared/](../../domains/government/shared/README.md).
Task-specific strict graders and software runners are linked from the
[catalog](tasks.md); retaining short per-task entry points keeps existing commands
and task-specific source/artifact checks explicit.

`docs/government/` explains construction and review. It is not a second active
task implementation. Earlier design specifications are historical proposals;
any still-used authored test fixtures are identified by their software runner.

`runs/` stores experiments for the whole repository. Government entries are
explicitly archived, with raw requests/responses, actual outputs, blank reviews,
input snapshots and checksums. Apparent duplicate snapshots are required evidence
for those experiments, not interchangeable current task definitions. Never grade
an old output by silently substituting a newer task, source or evaluator.

After updating manifest navigation or task checks, regenerate the catalog with
`python scripts/audit_government_tasks.py --write-index`. Check it with
`--check-index`; run construction and relevant regression tests before publishing.

Tasks 11–20 share one real document workspace and one grader/control runner. Their run snapshots retain the selected task’s complete dependency closure; unrelated task originals are omitted prospectively. Prior archives are unchanged. [Batch 2 details](batch02.md).
