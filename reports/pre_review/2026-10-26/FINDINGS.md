# Completed local verification before human review

All **1,026 planned trials completed**, plus **337 software tests passed**. The
shared runner executed every active English and Arabic version, legacy/native
team regressions, learner controls and real interpreter calibration. This is a
completed execution audit; human validity remains pending.

## What actually ran

| Population | Executions | Result |
| --- | ---: | --- |
| Active positive controls | 300 | No required failure; 180 deterministic passes and 120 semantic reviews pending |
| Active negative controls | 300 | All deliberately invalid controls rejected |
| Legacy/team reference controls | 60 | No required failure; native review contracts preserved |
| Learner reference controls | 2 | Authored paths preserved; semantics pending |
| Active evaluated model | 300 | 20 deterministic passes, 176 failures, 104 pending reviews |
| Legacy/team evaluated model | 60 | 30 protocol failures, 8 outcome/process failures, 3 budget stops, 19 pending reviews |
| Evaluated tutor + independent interpreter | 2 | Both paths failed; attribution discussed below |
| Authored tutor + actual interpreter calibration | 2 | Both paths failed because the interpreter misclassified the scaffold |

The active benchmark is still **150 underlying cases / 150 English–Arabic pairs**.
Controls, regression fixtures, simulator calibration and repeated language versions
do not inflate that count. Unselected imports remain outside this run.

**Model:** Qwen3-4B-Instruct-2507, existing MLX 4-bit/group64 weights. Native
function calling; temperature 0; maximum 4,000 generated tokens; one trial per
version; no infrastructure retries. Task-specific budgets and grading were
preserved. Agent request timeout was 180 seconds. Interpreter configuration was
explicit and separate, using the same weights: maximum 256 tokens for evaluated
tutors and 512 for authored-tutor calibration, temperature 0, timeout 60 seconds.
The run used the local Apple M5/24 GiB host, with offline weight loading and a
loopback server. No hosted model or AWS instance was used. The owned server was
stopped and its port closure verified.

## Active results by task

Each row contains 30 English and 30 Arabic versions. `P/F/R` means deterministic
pass / observed failure / semantic review pending. There is no aggregate accuracy
over scored and unreviewed education responses.

| Task and source | Selected underlying | English P/F/R | Arabic P/F/R | Observed issue |
| --- | ---: | --- | --- | --- |
| ES2 — MathDial, bounded diagnosis/hint adaptation | 30 | 0 / 1 / 29 | 0 / 2 / 28 | Three output/action protocol failures; remaining content ungraded |
| ET6 — TeachArena S1 pedagogical judgment | 30 | 0 / 2 / 28 | 0 / 11 / 19 | Thirteen output/action protocol failures; remaining content ungraded |
| HC1 — MedAgentBench task7, latest glucose | 30 | 9 / 21 / 0 | 11 / 19 / 0 | 27 protocol failures, 11 wrong latest values, 2 local execution-budget stops |
| HC2 — MedAgentBench task6, 24-hour glucose average | 30 | 0 / 30 / 0 | 0 / 30 / 0 | 55 protocol failures; five Arabic answers guessed 120.5 without retrieving records and failed outcome/process |
| HC3 — MedAgentBench task3, supplied BP recording | 30 | 0 / 30 / 0 | 0 / 30 / 0 | 60 final/action protocol failures; two Arabic trials nevertheless saved the correct BP record |

**176 active failures = 158 model protocol failures + 16 deterministic
outcome/process failures + 2 budget stops.** No active runtime/provider,
simulator-protocol or grader errors were recorded. Protocol failures establish
noncompliance with this model/controller/tool interface, not necessarily deficient
arithmetic or clinical reasoning. For example, many HC2 generations wrote
imaginary `tool_call(...)` text and executed no EHR query. The two HC1 budget stops
followed broad observation queries; they reflect the fixed budget and local
inference capacity as well as query strategy.

HC3 requires special care: two Arabic trials passed the native source BP verifier
and Sarj state/process checks, but failed Sarj's final `[]` completion schema. They
are final-format failures, not failures to save the measurement. The other 58
trials saved no BP resource. The source-native outcome and Sarj wrapper result
remain separately inspectable; grading was not relaxed.

## Simulator findings and remaining changes

- **Learner interpreter is not ready for benchmark scoring.** In both authored
  calibration dialogues it labeled the explicit “multiply both terms” scaffold
  as `probe`, leaving the learner in `after_probe`. This is an interpreter semantic
  error, with the trusted controller following the returned act correctly. Select
  and calibrate a stronger interpreter on independently reviewed examples before
  using learning-path outcomes as tutor-performance evidence.
- The evaluated English tutor also stalled on probe-like turns; its failure is
  confounded by the demonstrated interpreter issue. The Arabic tutor ended with a
  question as its final answer, so no learner turn or interpreter call occurred.
  Neither fixture establishes valid simulated learning gains.
- Legacy/native diagnostics deliberately used the existing scripted users. Their
  unsupported-wording branches are retained in traces and can confound results;
  do not treat every legacy failure as a clean model-quality finding. They do not
  change active benchmark counts. All 60 reference controls still followed their
  required deterministic contracts. Six native model trials had unmatched-rule
  replies (four outcome/process failures and two budget stops); these require
  dialogue inspection rather than automatic attribution to either side.
- Complete genuine bilingual equivalence, educational/clinical grading and
  simulator-behavior review. All 150 Arabic pairs remain human-unreviewed. The
  104 format-valid education outputs remain unscored.
- A stronger model/controller can be evaluated in a fresh run with the same frozen
  tasks and criteria. Preserve these failed outputs and report interface changes
  and repeated trials explicitly. No failure was repaired or retried for a better
  score in this run.
- Patient-facing appointments remain an unqualified coverage gap. ES2/ET6 are
  single-response tasks; HC1–HC3 are narrow EHR workflows. This run does not create
  broad agentic benchmark coverage or resolve source-data redistribution terms.

## Engineering fixes and repository structure

Two defects were corrected before the completed run: `--model` now preserves the
existing native interface, controller language and budgets; the MLX launcher now
preserves a virtualenv Python symlink instead of selecting the base interpreter.
Regression tests cover both. The earlier startup-only failed attempt is retained
separately and contributed zero model trials.

The [root guide](../../../README.md) now points to independent task configs,
whole-system suites, shared runtime contracts, review guides and reports. Directory
guides separate active packs, preserved imports, learner fixtures, source evidence
and reviewer notes. Existing code/data paths remain compatible. There is one
shared execution lifecycle; the verification script orchestrates existing
experiments rather than introducing another agent loop.

All 674 original protected files remain present; 673 are byte-identical. The sole
intentional change in that set is `runtime/experiments.py`, adding verification
files to execution provenance. Original cases, English payloads, Arabic drafts,
review notes, imported pools and Karnib's integration remain unchanged. Additional
directory guides were added after execution; original experiment fingerprints
remain preserved. No commit or push was performed.

## Inspect and reproduce

- [Actual paired requests, model outputs and grading evidence](../../../runs/full-system-20261026/execution-002/review/INDEX.md): all 150 pairs, 300 outputs, full public policies/tools and raw rejected generations.
- [Complete group and family/language receipt report](REPORT.md).
- [Run guide and exact verification commands](../../../docs/guides/running.md).
- [Architecture and native-backend boundary](../../../docs/RUNTIME_AND_BENCHMARKS.md).

Private raw evidence is in `runs/full-system-20261026/execution-002/`: `plan.json`,
`results.json`, `model.json`, `hardware.json`, every group's `experiment.json`,
and each trial's `record.json`, `evaluation.json` and review template. The
`active-integrity-audit.json` checks all 900 active control/model receipts against
their tasks, fresh initial states and 2,700 asset hashes. Review-page integrity
checks confirm all 782 public source text fields are preserved exactly. These
structural checks do not certify translated meaning or fabricate approvals.
`model-files-sha256.json` identifies all eleven local weight/tokenizer/config
files. `preservation-and-provenance.json` verifies the same execution fingerprint
across all 22 groups; `cleanup-verified.json` confirms server shutdown.
