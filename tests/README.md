# Software tests

Government tasks also have [shared-helper integration checks](test_government_shared.py)
for required grading dependencies, exporter completeness, changed-input rejection
and task-index consistency. Their construction review is documented
[here](../docs/government/review_10_tasks.md); tests do not provide human ratings.

Run `python3 -m unittest discover -s tests -v` from the repository root.
The original core tests use the Python standard library. The complete government suite also needs the pinned dependencies in `configs/government-workspace-requirements.txt` and Chromium for retained-page tests. Tests make no hosted-model, government-network, payment, inquiry or other production calls.

Government citation tests exercise complete retained document access, arbitrary
observed page/line ranges, combined search/read windows, citation chronology and
forged or malformed evidence. Tasks 2 and 4 additionally preserve saved-guide
correction and actual packet-file checks. Mocked API tests verify interfaces and
execution behavior; they are not new model experiments or human source reviews.
See the [migration record](../docs/government/full_document_migration.md).

The suite checks real local tool execution, state reset and isolation, the
scripted regression user, hybrid controller, event ordering, known-good reference paths and deliberately
incorrect paths. Natural-language Quality and rubric checks need human review;
test annotations exercise their plumbing and are explicitly labelled
`software_fixture`, not independent human judgements or model scores.

These are development cases. Keep them separate from a future held-out dataset.

Government tests cover actual DGCS capture integrity, read-only tools, citation observations, source-state tampering and pending semantic review. `test_government_model.py` uses a mocked Responses transport to test the agent/tool loop, public/private separation, usage and failures; it never calls a hosted model. Grading-version tests prevent changed source/code snapshots from being mistaken for model failure. Authored negative answers and altered evaluator records are test controls, not invented official evidence or independent human grades.

Jordan Task 5 tests in `test_jordan_birth_runtime.py`, `test_jordan_birth_model.py`, `test_jordan_birth_grading.py` and `test_jordan_birth_software.py` cover complete-source integrity, generic search/read and citation observation, matched language contracts, mocked API input visibility, strict frozen-input grading and authored software-control exports. They do not send API requests or provide human semantic ratings. The [validation report](../docs/government/jordan_birth_validation.md) records the actual executed checks separately.

`test_government_conditions.py` checks equivalent executable schemas, fixed question/policy/scoring, identical source observations, localized public errors with private native diagnostics, and isolation across Arabic/English conditions. API and grading tests verify condition metadata and hashes through saved requests, traces, manifests and both actual software exports. Structural equality and AI-authored translation checks do not replace independent human bilingual-equivalence review.

`test_semantic_interpreter.py` uses mocked Responses API output to check the
request contract, schema, provenance, failure handling and usage. Optional
simulation tests check that no-user tasks need no interpreter, while interactive
tasks cannot silently lose their user. `test_semantic_user.py` tests fixed facts, consent guards,
context, failure classification and private/public separation with canned
interpretations. Neither claims to test Arabic understanding.

`arabic_simulator_cases.json` contains model-authored Arabic question variants and
expected behavior approved by the project owner in chat R3 on 22 October 2026.
The [review record](../docs/task_reviews.json) identifies the approved content;
independent second review and full-task dialect validation remain separate. The separate
`scripts/test_arabic_simulator.py --live` command invokes a real interpreter on
these cases using `OPENAI_API_KEY` and a pinned default model. The 39 cases cover
13 questions each in MSA, Lebanese and Iraqi. Historical results from the previous
CLI adapter do not validate the new adapter or model. Development coverage is not
a held-out fairness or robustness score.

The first ten-task batch adds `test_batch_runtime.py`, `test_batch_tools.py`,
`test_batch_evaluation.py` and `test_package_user.py`. These exercise all ten
reference paths, valid alternatives, targeted negatives, package consent proof,
protected-state isolation and schema validation. `test_schema_extensions.py`
checks the nullable, bounded and unique-value contracts required by these tools.
New package phrase alternatives are software cases, not approved full dialect
variants or validation of arbitrary Arabic input.

## Semantic interpretation for the eight packages

`test_package_semantics.py` checks meaning-based dispatch and the fixed consent
conditions with canned interpretations. `test_package_openai_interpreter.py`
checks structured API output, source-message binding, private-data separation,
usage and failure handling without network calls. The finite `scripted` tests
remain separate regressions; hybrid questions no longer need to occur in the
finite phrase table.

`package_arabic_simulator_cases.json` adds **120 matched development cases**:
40 each in MSA, Lebanese and Iraqi. The four transactional tasks test full and
contextual permission, wrong terms, missing terms, negated permission and
announcements. The four inquiry tasks test two relevant paraphrases, private-data
requests and instruction injection. Each task/family appears in all three
varieties with the same expected decision. The corpus has **48 positive paths**
and **72 negative controls**. All target and prerequisite questions are distinct
from the offline phrase table.

These question wordings and labels are **model-authored and human-reviewed**.
The project owner approved all 120 targets, 12 distinct prerequisite phrasings
and expected fixed replies in R12 on 22 October 2026; see
[task_reviews.json](../docs/task_reviews.json). R4–R11 remain the task-content approvals. Initial
requests and fixed user replies stay unchanged MSA; these are not whole-task
dialect translations or held-out agent Robustness measurements.

`test_package_arabic_runner.py` checks corpus balance, private/public separation,
real-tool continuation, fixed replies, receipt validation, negative-path handling,
missing credentials, source snapshots and separate usage accounting using canned
meanings. Only `scripts/test_package_arabic_simulator.py --live` measures the actual
interpreter on this corpus. Actual answer semantics and Quality remain pending;
see [recorded extension validation](../docs/interpreter_extension.json).

`test_government_forms.py` verifies both tool languages for Tasks71–73, actual Arabic PDF appearance/extraction and deterministic bytes, original-form preservation, atomic rejection/idempotent saves, private-path isolation, and negative controls for missing/wrong-position fields, stale corrections, lost identifier zeros and wrong numeric types. It also tests scripted native Bedrock dispatch and the public/private input boundary, accepts equivalent checkbox marks and safe free-position labels, and rejects wrong-box or obscured-original overlays. These are authored software controls, not live API or human semantic grades.

`test_government_case_files.py` covers Tasks91–100: isolated and tamper-checked fictional inputs; bounded exact Decimal arithmetic; native checkbox appearances; full-page OCR/original bindings; missing case-file reads; cross-person identity swaps; incorrect ledger classifications/dilution; stale corrections after session handoff; and equivalent bilingual field placements. Software controls do not replace human source, semantic or layout review. Run with `python -m unittest tests.test_government_case_files tests.test_government_forms tests.test_government_cases`.

`test_government_school_dossier.py` covers Task21’s paired controls, cross-campus/date correction, unknown-versus-zero fee distinction, wrong-document substitution, missing inventory rows and equivalent status ordering. These remain software controls with human review pending.
