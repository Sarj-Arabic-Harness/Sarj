# Current benchmark and branch alignment · 3 November 2026

[PR #1](https://github.com/Sarj-Arabic-Harness/Sarj/pull/1) now combines the local 500-case benchmark/reorganization/translation work with the current team and government source histories. [RESULTS.json](RESULTS.json) records actual verification and exact revisions. No new model inference was performed.

## Population and source revisions

- **500 underlying English–Arabic pairs**, 100 each for ES2, ET6, HC1, HC2 and HC3. Counts, original English, imported source material and prior owner notes are preserved. Arabic is an AI-reviewed development revision; human equivalence and domain-validity reviews remain pending.
- Karnib: `full-agentic-loop-structure@d8997cd90bca1c77a3d2b01bac2761931adaac70`. Its 200-task inventory is retained: ten tasks active in the native runner and 190 content-reviewed candidates still awaiting integration/software validation. These candidates are not added to the 500 paired count.
- Government: `government-domain@de521341891edd2d1faa650d5244783e20d7394c`. Five active workflows retain complete-document tools, citation checks, actual file artifacts where required, and exact historical API episodes. Arabic requests with translated tool conditions are not additional matched EN/AR request pairs.
- The integration commits preserve both upstream histories; team branches and `main` are unchanged. Full native source and historical evidence remain versioned. A deterministic execution tree excludes historical `runs/`, candidate `curation/` and frozen `experiments/` from worker caches, preserving every remaining source blob. It is reconstructed and checked from the full Git tree in a fresh checkout.

## Corrections and integration

The initial full software run exposed a baseline regression: revised Arabic rubric text had overwritten a hash-protected baseline asset. The original rubric is restored; all 500 current Arabic tasks explicitly reference a separate versioned translation asset. Human forms bind task, policy, tool and quality-rubric hashes. Original notes are preserved, and empty obsolete forms are archived.

The native bridge now uses the source complete-document controls and registers the Lebanese identity and Jordan workflows. Lebanese identity sessions export actual files once to ignored `runs/native-artifacts/`; grading checks those retained files through the source artifact context. Missing files are never reconstructed during grading. Preserve that episode directory alongside its trace for later grading. Native production/extractor/grader bytes match the upstream version; a macOS test-only fix resolves temporary fixture roots without changing the hash-pinned generic extractor.

The tool audit follows the current registry instead of the old 150-case baseline. It checked **1,015 versions and 1,453 offered tool instances**, using Inspect's actual provider serializer, with **zero schema differences**. Tool names, JSON keys, permission rules and native grading semantics are preserved.

The maintained entry point is [benchmark.current.json](../../../benchmark.current.json). [The final paired inspection](../../../runs/translation-final-500-20261102/INDEX.html) shows only current English and Arabic, including grading prose; previous drafts remain separately preserved. The renderer is now versioned as [inspect_final_translations.py](../../../scripts/inspect_final_translations.py), and `benchmark_inventory.py --render` updates the same inspection. A fresh prepared checkout can restore missing editorial snapshots only when original source arrays match their pinned hashes. [Semantic coverage](../../../translations/review-20261101/semantic-coverage.json) preserves the full AI comparison and targeted follow-up; this alignment does not claim a new full semantic reread.

## Actual verification

| Check | Result |
| --- | --- |
| Root software suite | 389 passed |
| Native software suite | 643 passed |
| Focused translation/native follow-up | 21 passed (overlaps the suites; not extra samples) |
| Current paired controls | 2,000/2,000 completed with expected outcomes |
| Legacy/learner/native controls | 77/77 completed with expected outcomes |
| All offline groups | 2,077 trials; zero infrastructure attempts or receipt errors |
| Clinical positive controls | 600 deterministic passes across both languages |
| Negative paired controls | All 1,000 rejected as intended |
| Education positive controls | 400 protocol-valid cases; semantic grades remain pending |
| Remaining controls | 77 retain pending semantic grades |
| Source/data checks | 569 source/assets verified; 1,000 public projections/resets, 2,400 denied nonmutating probes, 200 write/reset probes |
| Final inspection | All 500 pairs; 9,540 displayed fields exactly match saved text |
| Government archive | 13,087 files, 49 directories, 52 original input manifests and 20 model-record/review-template digests verified |
| Frozen four-model pilot | Original 40 attempts and 7,363 payload hashes verified unchanged |

Engineering controls establish harness behavior, not model ability. The software tests include mocked/local transport fixtures; no evaluated local model was launched. The full offline population was executed via the existing `verify_system.execute()` and `run_experiment` path after the root software suite was run separately; that avoided a redundant software dispatch. Raw execution receipts/logs are under ignored `runs/alignment-20261103/`.

## Reproduce

After authorized source preparation from [the cloning guide](../../../docs/guides/cloning.md):

```sh
uv run python scripts/build_expanded100.py verify
uv run python scripts/audit_expanded100.py
uv run python scripts/build_arabic_review.py verify
uv run python scripts/benchmark_inventory.py --render
uv run python scripts/audit_tool_interfaces.py
uv run python -m unittest discover -s tests -v
uv run python scripts/verify_system.py run --phase offline --output runs/my-aligned-verification
```

Native checks run from `integrations/native_engine/source/`:

```sh
../../../.venv/bin/python -m unittest discover -s tests -v
../../../.venv/bin/python scripts/check_final_artifacts.py
../../../.venv/bin/python scripts/verify_government_review_archive.py
```

## Remaining review and execution limits

All 500 pair-equivalence approvals and semantic/domain judgments remain pending. The 190 native expansion candidates are preserved outside active execution. Historical model results retain their original inputs and are not scores for today's corrected Arabic; a full model run over the current 1,000 paired versions has not been performed. Patient-facing appointments remain an explicit coverage gap. Private clinical caches, compiled authoring data, owner notes, retained artifact episodes and local detailed results stay outside the PR. No human approval or fresh model score is inferred from these checks.
