# Portable pilot validation history

## Export correction — 12 November 2026

The earlier Colab full-suite run completed 234 tests with 233 passing and one
error: plugin discovery referenced a historical Git snapshot absent from a
portable ZIP. The discovery test now exercises the actual portable native plugin
with empty credentials and explicitly rejects access to Git snapshots or model
transport initialization. It retains the discovery assertion rather than skipping
the failing test.

Fresh network-isolated Linux testing also exposed a dependency hidden by the
old machine's cache: Inspect's mock provider loads the `o200k_base` vocabulary
when it estimates token usage. The complete export bundles the public,
hash-verified vocabulary and prepares a dedicated local cache. It keeps the
real mock provider and token counting, rather than substituting responses or
inventing usage. Installation and tests verify that cache loading needs no
network.

Running the complete notebook in a fresh process exposed a second dependency
on process history: government reference controls launched their browser before
the session selected the installed Chromium executable. Three browser tasks
therefore failed despite the earlier unit suite passing. Browser discovery now
runs before both reference preparation and session startup; a clean-process
regression checks that no earlier test or caller environment is needed.

The complete notebook also validates extraction hashes, streams/saves command
output, stops on failed offline checks, gates inference, and includes runnable
resume/result-download paths. Its new regression tests cover these behaviors.
Validation of the delivered ZIP is recorded separately beside that immutable
archive, including its checksum, test counts, all-100 control audit, resume and
host details. The older results below describe the earlier checkout and are not
a claim that its original ZIP passed the full suite in Colab.

## Earlier local verification — 11 November 2026

The local portable runner is based on main commit
`87cee73e2830064bf7778781aaa1e60d37b3941c`, with uncommitted local changes.
The previous portable workspace is preserved separately. No commits, pushes or
paid model calls were made for this implementation.

## Scope and result

| Domain | Selected Arabic tasks | Completed reference controls |
| --- | ---: | ---: |
| Islamic services | 20 | 20 |
| Commercial customer support | 20 | 20 |
| Education | 20 | 20 |
| Healthcare | 20 | 20 |
| Government and law | 20 | 20 |
| **Total** | **100** | **100** |

- **234 software tests passed**, with no failures, errors or skips. A further
  targeted rerun of the 22 source-data tests passed after the reference-control
  preflight adjustment.
- All 100 selected cases executed through the shared lifecycle with their
  domain tools, simulators, state and evaluators. There were zero infrastructure
  errors and **639 passed automatic checks, zero failed automatic checks**.
- Native function-call tests exercised all 100 cases using authored SDK
  responses, including delivery of observations, user replies and session
  resets. No language model generated these responses.
- Deliberately incomplete/no-tool controls were rejected for all 100 cases.
  The healthcare/education negative controls include private-answer controls:
  supplying a reference answer alone does not satisfy required execution checks.
- Resume preserved all 100 attempts and created **zero additional task traces**.
  Retained artifacts and context evidence were checked by hash.

## OpenTelemetry

The complete control run recorded **100 task traces** containing 1,654 spans:
726 agent decisions, 516 tool dispatches, 110 user interactions, 100 final
response actions, 100 evaluations, 100 task roots and 2 session resets.
Trace/record correlation and metric counters passed the offline audit.
There were **zero exporter errors**. No prompt text, private records, tool
arguments/results, user replies or credentials were exported in telemetry.
The original task records remain the detailed evidence.

Local collector tests also exercised successful OTLP export, collector failures
and partial rejection. The actual pilot used local files only; no external
monitoring service received this run. Reference controls are labelled as
software controls, not model inference, and unknown token/cost values stay unknown.

## Portability

A separate export was extracted without Git metadata. Its 5,345 exported files
matched the file manifest, and `doctor` reported all 100 tasks ready. Six extra
controls covered every domain, including a government session handoff and the
clarified date artifact. All six finalized: 41 automatic checks passed, zero
failed, 19 retained artifact hashes verified, and 6 correlated OpenTelemetry
traces recorded without exporter errors. The exported source bytes were unchanged
after execution. This checks transfer and execution on this host; Linux/Colab
execution with a real model remains the next test.

## Source and migration

The restored release bundle is `sarj-agent500-ar-data-v1.tar.gz`, 24,528,118 bytes,
SHA256 `1260cb5bcefd6bb0ca8bfb398975c828d20e361d810439047d1cbf4172fef6d9`.
The official installer verified 752 bundled files and 205 repository dependencies.
The pilot prepared the same 40 selected education/healthcare task objects and
verified their 69-file source dependency closure. No clinical records were invented.

The 20 government IDs are unchanged and now use the updated main implementation
at source revision `34a6f25985af66866f0b149e1a8eff55c12c41da`.
`GOV-TA-MA-005-ar` now explicitly specifies integer/date output formats.
Actual generated files and session-context evidence are retained with each run.
The earlier duplicate government engine is removed from the new pilot wrapper.

## Interpretation and evidence

These results establish software integration, not model performance or human
approval. All 100 run evaluations remain `pending_review`, with 331 human checks
still pending. No benchmark pass rate is claimed. The next step is a real-model
pilot through the same CLI, locally or in Colab connected to a model server.

Local evidence (excluded from portable source exports):

- `runs/validation-20261111/full-software-tests.json`
- `runs/validation-20261111/doctor.json`
- `runs/validation-20261111/control-audit.json`
- `runs/validation-20261111/resume-audit.json`
- `runs/validation-20261111/portability.json`
- `runs/pilot100-controls-20261111/`: task records, evaluations, retained artifacts,
  provenance, review templates and OpenTelemetry exports.

Reproduce with the commands in [PORTABLE_PILOT.md](PORTABLE_PILOT.md).
