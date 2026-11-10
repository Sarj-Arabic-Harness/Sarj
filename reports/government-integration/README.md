# Government integration verification — 10 November 2026

The `integration/government-100` branch adds the completed government development
cohort to the collaborators' shared lifecycle and Inspect adapters. It is based
on main commit `abf770213e3aa2982c88f9fbc92e556ac6fabb02`. This report records the
engineering verification at revision `d90a9cd243e46365b20f94238821d3a0fcc0275c`.
The owner subsequently [confirmed completion of human review and authorized the PR](human-review.md).
Verification-time statuses below remain part of the original test evidence.

## Preserved inputs and declared interface changes

- Government upstream: `34a6f25985af66866f0b149e1a8eff55c12c41da`.
- Selected unchanged source tree: `9e02fb8d52cb53456455cf2b28215f3f27bd4755`;
  3,213 files, 220,657,690 bytes, with every file hash retained.
- The indexed subtree matches that Git tree exactly; the resource inventory is
  byte-identical to the upstream inventory. Original line endings are retained.
- 100 underlying cases; 200 tool-language condition versions. The Arabic request,
  task budgets, sources, source checks and native state semantics are preserved.
- Shared Arabic controller and native `arguments` wrapper are a declared new
  execution condition. Historical direct-provider model scores are not pooled.
- Session-isolation evidence has an explicit versioned transport extension;
  original replay/stage/file-recovery requirements remain. Other native task
  checker implementations are unchanged.
- No existing dependency version changed. Seven packages were added through the
  optional government dependency group and its transitive dependencies.

## Verification evidence

The focused government tests passed: exact source/condition population,
unregistered-task rejection, missing evidence, actual PDF artifact retention,
context tampering, unsupported reset adapters, both tool languages through the
real Inspect SDK/local HTTP interface, and native/JSON session handoffs. The
additional public-intake test confirms `unassigned` labels are preserved while
held-out claims are rejected. These eight new tests also passed in the broader
suite.

The local HTTP server returns authored actions. These tests are software
integration evidence, not performance measurements of a real local model.
There were no new hosted model calls. Human source, Arabic, semantic and visual
reviews remain pending.

Full government verification **passed all 400 expected control outcomes**:

| Tool documentation | Positive controls: no required automatic failure | Negative controls: named evidence failure |
| --- | ---: | ---: |
| Arabic | 100 / 100 | 100 / 100 |
| English | 100 / 100 | 100 / 100 |

The shared intake issued its successful local receipt after checking that source
and code bindings stayed unchanged. See [the machine-readable result](validation.json)
and [all 400 per-control outcomes and evidence hashes](controls.json). The latter
also identifies every retained artifact episode. Positive task success remains
subject to the recorded human-review requirements; the negatives are intentionally
unsuccessful tasks. These are 400 control expectations, not 400 model successes.

The broader main suite reached **396 tests: six failures, 22 errors and one
optional skip**. Four errors occurred in class setup and prevented additional
cases from running. Every one of the 28 failure/error identities reproduced on
an isolated, unchanged checkout of the main base commit using the same installed
dependencies. There were no integration-only failure identities in this run.
This is not a claim that the full main suite passed.

Retained evidence: [focused tests](focused-tests.log), [full main-suite log](main-suite.log),
[unchanged-main reproduction](baseline-reproduction.log),
[exact diagnostic comparison](baseline-comparison.json), and
[construction diagnostics](construction.log).

- 21 error entries concern absent prepared/private clinical, translation,
  curation or expansion artifacts (including the authorized Oxford source cache).
- Six failures and one error involve Inspect mock-token counting: the environment
  blocks the real `o200k_base.tiktoken` download from
  `https://openaipublic.blob.core.windows.net/encodings/o200k_base.tiktoken`.
- One optional test requires the `source-import` extra to rebuild the Parquet
  projection; that extra was not installed for this integration.
- Construction validation reports the same 18 diagnostics on both revisions:
  six existing missing directory READMEs and 12 existing broken archived links.
  No new construction diagnostic was introduced.

The first broader run was interrupted after identifying Inspect's attempt to
write to the read-only home directory. The final broader run and baseline
comparison used writable temporary `XDG_DATA_HOME` and `XDG_CACHE_HOME` paths.
That environment fix did not supply missing data or invent tokenizer bytes.

## Reproduce and review

See [the operating guide](../../docs/GOVERNMENT_BENCHMARK.md) for install, local
model, resource and artifact paths. The full control command is:

```sh
uv run --extra government python scripts/sarj.py benchmark verify \
  --intake benchmark_intake/submissions/government-100/intake.json \
  --output runs/my-government-verification
```

The main-suite command is `uv run --extra government python -m unittest discover
-s tests -v`. Restore collaborators' authorized private/prepared source caches
from [their setup guide](../../docs/guides/cloning.md), and prepare the real
tokenizer cache before expecting a fully offline green run. Do not substitute
generated clinical data or fake tokenizer contents.

Detailed new run receipts, author inspection and actual output artifacts stay
under ignored `runs/`, following main's convention. Their checksums and compact
per-control outcomes accompany this report. Neither the report nor the
engineering controls replace task or response review. The existing 500-case
default, old five government tasks and ten native team tasks remain unchanged.
