# Team and benchmark integration — 28 October 2026

The latest team branches are integrated on `integration/team-benchmark-alignment`:
Karnib's `full-agentic-loop-structure` at `65f65db` and Mayssa's
`government-domain` at `72daf7b`. Both original histories are ancestors of this
branch. Their remote branches were not changed. All pre-existing local work was
snapshotted before integration; 776 protected source/data/review files are
byte-identical, including every selected paired case and owner review note.

## Result

- The existing shared execution lifecycle now runs the current ten team scenarios
  and three government scenarios through its isolated native bridge. Native
  state, source tools, events, permissions and graders remain native. The old
  `team-reviewed` pack retains its historical pin and simulator overlay.
- The two fetched branches coexist in the [native Git subtree](../../../integrations/native_engine/README.md),
  avoiding conflicting root Python imports. Frozen runner packages, Colab
  notebooks and all 40 historical pilot attempts retain their original bytes.
  No historical model output was rescored as a new run.
- The active education/healthcare selection remains **150 underlying cases**:
  30 each for ES2, ET6 and HC1–HC3, with 150 English and 150 Arabic versions.
  All five [public sample pages](../../../packs/curated/families/INDEX.md) now
  travel with the repository. They contain actual complete paired requests and
  contexts. Source-hashed Arabic drafts also travel with the code; private EHR
  state, compiled clinical authoring files and owner notes stay local.
- [Fresh-checkout instructions](../../../docs/guides/cloning.md) distinguish the
  immediately runnable native packs from separately prepared paired clinical
  data. A clean clone actually ran all 13 current native controls, with zero
  infrastructure errors and all semantic reviews still pending.

## Fixes made during alignment

The government tasks disable interactive users. The bridge now uses their
upstream condition loader, preserving that declaration, translated tool errors
and actual update events. Enabling a hybrid caller is rejected. Authored source
controls provide actions only; their fixture ratings never become human grades.

The Lebanese source-capture guard now resolves the trusted root before comparing
paths. This fixes macOS `/var` → `/private/var` temporary-directory aliases while
retaining containment checks. This is the sole declared local executable change
inside the upstream native source tree; its [manifest](../../../integrations/native_engine/manifest.json)
records the version and reason.

Root construction validation now delegates the isolated native tree to its own
validator and checks declared generated-document links separately. Ordinary
missing source files, escaped paths and symlink escapes still fail. This keeps
code-only checkouts from treating intentionally local reports as missing source
evidence. No task, success criterion or grading threshold was weakened.

## Actual verification

| Verification | Executed result |
| --- | --- |
| Root framework suite | 343 tests passed |
| Merged native engine suite | 514 tests passed |
| Frozen Qwen / ALLaM / API-v2 package suites | 75 / 85 / 167 tests passed |
| Colab entrypoint suite | 6 tests passed |
| **Software total** | **1,190 tests passed** |
| Full offline plan | 662/662 controls completed; no receipt, runtime or grader errors |
| Active positive controls | All 300 language versions; 180 deterministic passes, 120 semantic reviews pending |
| Active negative controls | All 300 deliberately invalid versions rejected |
| Legacy and learner controls | 60 legacy/team plus 2 learner controls; no required failure, semantics pending |
| Separate clean-checkout native run | 10 current team + 3 government controls; no required failures or infrastructure errors; 13 semantic reviews pending |
| Pair/source integrity | 150 underlying cases, 300 versions, 447 frozen assets verified |
| Frozen pilot integrity | 40 prior attempts and 7,363 payload hashes verified; no regrading |

These **675 explicit control trials** are engineering checks, not additional
benchmark samples or evaluated-model results. Unit-test executions are not added
to that trial count. The [machine-readable summary](verification.json) records
commands' log hashes, native source revisions and control groups. Private logs
and receipts remain in `runs/github-alignment-20261028/`.

The initial bridge attempt failed to respect disabled users; the first native
suite found the macOS containment issue. Initial mock-provider tests also hit an
SSL/tokenizer bootstrap failure; after the normal tokenizer cache initialized,
the final full suite passed without disabling TLS checks. Those diagnostic
attempts remain separate from the final results above.

## Review and model results

**No new evaluated-model calls were made for this integration.** The earlier
[full Qwen3-4B run](../../pre_review/2026-10-26/FINDINGS.md) remains unchanged:
300 active versions, 20 deterministic passes, 176 observed failures and 104
semantic reviews pending. The fetched four-model pilot is a different ten-task
population with its original serving conditions and limitations.

All 150 Arabic pairs still require independent human equivalence review.
Education response semantics, clinical validity and simulator calibration remain
review work. Patient-facing appointment coverage is still unqualified. The
merged native backend has engineering parity evidence, not a new model run or
human approval. Full clinical execution from a new clone requires separately
acquired original source records; the repository does not redistribute that
private cache.

## Reproduce

From the repository root with the prepared local caches:

```sh
uv sync --locked
uv run python scripts/benchmark.py freeze
uv run python scripts/validate.py
uv run python -m unittest discover -s tests -v
uv run python scripts/build_curated.py verify
uv run python scripts/verify_system.py run --phase offline --output runs/my-offline-check
uv run python scripts/sarj.py run --config configs/run.team.current.json --output runs/my-current-team
uv run python scripts/sarj.py run --config configs/run.government.json --output runs/my-government
```

For native tests and frozen artifact checks, follow the [native integration guide](../../../integrations/native_engine/README.md).
The clean-checkout guide explains which source caches the full root suite needs;
no missing-data tests are silently suppressed.
