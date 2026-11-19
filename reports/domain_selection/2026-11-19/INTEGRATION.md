# Publication and latest-main integration

19 November 2026. This is a separate verification run after merging main
`87cee73e2830064bf7778781aaa1e60d37b3941c` into the existing
`integration/team-benchmark-alignment` branch. The tested integration code is
`00a18e738d338f89aa9411e1d728a34fb59a2891`.

PR #2 was already merged. Publication therefore requires a follow-up PR using
the same branch; the merged PR cannot receive a new reviewable diff. No new
feature branch or GitHub comments are needed.

The active selection remains 200 Arabic workflows: ES2 50, ET6 50, HC1 34,
HC2 33 and HC3 33. No selected task body, translation, environment, simulator,
permission or grader changed. The source pack still contains all 500 cases.
The inspection regression now renders its own temporary page instead of
depending on an ignored page from a previous local run.

## Completed execution and preservation checks

- The full software suite passed **501 tests**, with zero failures, errors or
  skips, in **294.062 seconds**. Both government and source-import extras were
  installed, so the new government integration tests ran as well.
- All **200 positive controls** completed without required automatic failures.
  All **200 negative controls** failed their named required checks, as expected.
  The shared intake issued a successful fresh receipt against the merged code.
  Positive semantic decisions remain pending; these are engineering outcomes.
- All **15 native compatibility controls** completed without automatic or
  infrastructure failures: 10 team and 5 government. Their semantic decisions
  remain pending.
- The PR changes no files in `integrations/`, `runtime/`, `configs/native/`,
  the government-100 intake, source banks, translations, source expansion or
  preserved data packs compared with latest main. Dependency files also match
  main exactly, including its government extras.
- All **17,432 preserved source/data files** and **23 independent-harness files**
  match the original preservation snapshot. The former 500-case registry is
  archived byte-for-byte. All eight prior intake catalog entries are preserved.
- The independent Arabic harness notes, PDFs and sibling project are excluded
  from publication. Credentials, clinical payloads and detailed run logs remain
  outside the commit. No hosted or local model inference ran for these checks.

[Machine-readable results](INTEGRATION.json) record the population, counts,
source-preservation checks, code binding and evidence hashes. Detailed logs and
traces are retained locally under `runs/domain200-pr-20261119/`.

## Reproduce

Prepare the authorized unchanged [data bundle](../../../docs/guides/cloning.md),
then run from the repository root:

```sh
uv sync --locked --extra government --extra source-import
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/setup_agent500.py --verify-controls --output runs/my-domain200-pr-verification
.venv/bin/python scripts/sarj.py benchmark register --receipt runs/my-domain200-pr-verification/receipt.json --refresh
.venv/bin/python scripts/sarj.py tasks --benchmark arabic-domain200 --variant ar
```

The fresh receipt and its registration are local evidence; a prepared fresh
checkout must produce its own receipt. Historical model results are not scores
for the new subset. Human task, Arabic, simulator and semantic approvals for
this benchmark remain pending.
