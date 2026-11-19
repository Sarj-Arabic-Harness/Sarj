# Runtime, benchmark and integration tests

`test_system_verification.py` checks full selection coverage, separate populations, receipt reporting, owned-server cleanup and preservation of native/Arabic settings through CLI overrides. Full pre-review execution runs software tests before controls/model trials.


`test_coverage_curation.py` covers the expanded selection, Unicode JSONL records,
resource/criterion preservation, privacy, source annotation grading, negative
weights, context exclusions and deterministic coverage selection.
`test_coverage_restore.py` checks cached reconstruction, bounded source ranges and
credential removal on cross-host redirects. Their authored responses are protocol
fixtures, rather than model or human-review results.

Run `uv run python -m unittest discover -s tests -v` from the repository root.
These tests validate environment transitions, protocol boundaries and graders with
authored actions. They are not model-performance evaluations or independent human reviews. Framework tests also exercise Inspect's mock provider, local loopback HTTP fixtures for hosted/local SDK transports, SDK retry/error handling, bounded simulator implementations, external controllers, pack registration and parity with the pinned team engine. No hosted inference or real clinic is contacted.

`test_source_expansion.py` checks pinned imports, exclusion of existing MathDial
qids, readiness filtering, original rubric/history preservation, private input
boundaries, translation/source locks, tampering and pending semantic scores.
Its optional Parquet reconstruction check runs when the `source-import` extra is
installed; normal source-bank verification needs no Arrow dependency.

`test_government_integration.py` runs with the `government` extra and system
Chromium. It checks pinned sources, condition parity, missing actual PDF evidence,
session isolation and the real Inspect SDK against an authored loopback HTTP
fixture. It makes no hosted model calls and is not a local-model performance test.
The government intake separately executes all 400 positive/negative condition
controls; see [the guide](../docs/GOVERNMENT_BENCHMARK.md).
