# Jordan birth-document runtime validation

Task 5 (`GOV-GI-JO-001-ar`) is implemented and passes software validation. The original design question, Arabic instruction, budgets, J1–J8 criteria and **241 source lines** are unchanged. Independent human review and model semantic scores remain pending.

| Check | Actual result |
| --- | --- |
| Repository construction/link validation | Passed, zero errors |
| Full regression suite | 625 tests passed, zero failures/errors |
| Final focused API/grader/software tests | 21 passed;17 overlap with the full suite and4 are additional: **629 distinct tests** overall |
| Jordan authored controls | **27 per language,54 total**, all passed with unchanged inputs |
| Strict software-snapshot verification | Both runs passed,198 inputs each |
| Existing ten-task replay | **77 cases passed**, unchanged inputs |
| Complete source rebuild | 2documents,2pages,241lines; preserved originals and transcriptions |
| Task1 compatibility | Both original initial API requests and all18 recorded tool observations reproduced exactly |

[Machine-readable results](jordan_birth_validation.json) · [Full test log](../../runs/government-jo-runtime-validation-20261029T213200.295124Z/full_unittest.log) · [Final focused log](../../runs/government-jo-runtime-validation-20261029T213200.295124Z/focused_unittest.log) · [Task1 behavior comparison](../../runs/government-jo-runtime-validation-20261029T213200.295124Z/task1_public_behavior_parity.json).

The [Arabic software run](../../runs/jordan-birth-software-ar-20261029T212939.316587Z/summary.json) and [English software run](../../runs/jordan-birth-software-en-20261029T212953.492364Z/summary.json) retain full inputs, actual authored tool traces, fixture labels and pending evaluations. All19 design cases are covered, plus eight additional structural controls per language. Tests exercise alternative observed ranges, search-only evidence, combined windows, citations made too early, forged/omitted observations, wrong claims with valid addresses, immutable state, localized errors and source-corruption failure.

**Semantic fixture labels test score aggregation, not automatic Arabic understanding.** A false claim with a valid observed citation can pass structural checks and still require semantic judgment. No fixture is a human review or a model answer. Four additional unit tests were added after full-suite discovery; they and the final stricter human-grader checks were run in the21-test focused suite.

An [earlier existing-task replay](../../runs/batch-software-20261029T212746.453858Z/summary.json) passed all77 case assertions but correctly invalidated its input-stability check because the Jordan grader and its tests were edited concurrently. It is preserved separately. The final [unchanged-input replay](../../runs/batch-software-20261029T212939.220452Z/summary.json) supplies the completed regression evidence. Temporary agent development controls under `/tmp` were exploratory and are not presented as frozen runs.

The shared implementation lives in `runtime/document_tools.py` and `evaluation/document_inquiry.py`; Task1 and Task5 supply separate source and language bindings. Jordan originals, text, full-page render and integrity loader are inside its runtime package, so the tested model does not depend on research folders or archived experiments. Hash-pinned generic extraction preserves the full text. No Task1 question, source, tool contract or budget changed.

The [API protocol](jordan_birth_api.md) fixes the subsequent live pair settings. The [runtime package](../../domains/government/scenarios/jo_birth_document_scope/README.md) defines execution and grading. Independent administrative/source/transcription, Arabic/tool equivalence and formal episode review remain pending. Software validity alone is not benchmark admission or semantic task success.

The subsequent [actual API pair](jordan_birth_live_pilot_01.md) used frozen commit `73ae65934dceaa354a59199630e122063c0095d1`. Both provider outputs exceeded the fixed character limit and were rejected; this does not alter the preceding software results. An isolated201-file API snapshot also loaded and executed the Jordan tools without research-folder or archived-run dependencies.
