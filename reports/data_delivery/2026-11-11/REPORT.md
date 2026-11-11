# Agent500 data delivery verified from GitHub

The private repository now delivers the required frozen data through the
[sarj-agent500-data-v1 release](https://github.com/Sarj-Arabic-Harness/Sarj/releases/tag/sarj-agent500-data-v1). A new, clean GitHub clone at
`cac0cfee2488d95a5d7e4be73cfc168ac0ef35b8` installed locked dependencies, downloaded the release using
existing `gh` authentication, restored all 752 missing data files, validated the
active intake, and actually executed all 1,000 engineering controls.
No owner data directories, historical arrays or virtual environment were copied.

| Family | Underlying Arabic cases | Positive protocol controls passed | No-tool negatives correctly rejected |
| --- | ---: | ---: | ---: |
| ES2 | 100 | 100 | 100 |
| ET6 | 100 | 100 | 100 |
| HC1 | 100 | 100 | 100 |
| HC2 | 100 | 100 | 100 |
| HC3 | 100 | 100 | 100 |
| Total | 500 | 500 | 500 |

All positives have zero failed checks; required semantic reviews remain pending.
All negatives fail their required process checks. HC1/HC2 deliberately supply a
correct private number without retrieval and still fail; the grader was not
weakened. These controls are not model-performance results. No model/API inference
was run and no human approval was created.

## One setup command

Requires `uv`, `gh` and an account authorized to read this private repository.
From the PR branch, or from main after merging:

```sh
uv run --locked python scripts/setup_agent500.py --github-release --verify-controls --output runs/my-agent500-setup
```

The local `--bundle` and authorized HTTPS `--url` alternatives remain available.
Re-importing identical data is idempotent. Different existing files are preserved
and rejected; extraction stages and checks every member before installing.
Checks reject traversal, symlinks, unexpected/duplicate/missing members and corrupt
files. The repository visibility guard refuses the private-data download if the
repository becomes public. Transport credentials are managed by gh and are not
stored in this project or in receipts.

## Bundle and source fidelity

- Archive: 24,528,118 bytes (24.5 MB), containing 524,904,100 uncompressed bytes.
- SHA-256: `1260cb5bcefd6bb0ca8bfb398975c828d20e361d810439047d1cbf4172fef6d9`.
- Includes the active task array, 300 clinical states, and the frozen clinical
  source observations/patients and complete source manifests. All 200 education
  states and five referenced policy/tool files are supplied by Git (205 hashed dependencies).
- A second export reproduced identical archive bytes. The original cases,
  English records, translations, native engine and earlier outputs remain intact.
- Public redistribution is not granted by this delivery. This owner-requested
  internal release is accessible to the private repository's authorized
  collaborators; artifact-specific source terms and human validity reviews remain
  separate. Original acquisition follows the
  [authors' documented Docker route](https://github.com/stanfordmlgroup/MedAgentBench#quick-start).

## Actual tests and issue found

The full prepared-workspace software suite passed **482 tests**. After the control
dependency fix, **63 targeted tests** passed. The genuinely fresh GitHub clone also
passed all **19 bundle/import tests**. These software populations overlap and are
not added together. The runtime bundle supports the current 500-case intake;
historical populations/full legacy test data still require their original caches.

An earlier local-clone preflight found 200 clinical negative controls crashing
because their engineering oracle looked up the old `packs/capabilities/ar/tasks.json`.
Current positive/negative commands now explicitly identify the active 500-case
array; the generator preserves that configuration. Historical controls retain
their old default. No source case, runtime permission or grader criterion changed.
The failed preflight remains saved and is not re-labelled as a passing run.

## Inspectable evidence

[RESULTS.json](RESULTS.json) records the exact tested commit, population, hashes,
release, tests and local evidence paths. The full source/response traces stay in
the ignored verification directory; they are not release assets. The normal
sample renderer was run in the GitHub clone and produced a viewer containing all 500 samples.
Use the data setup guide's inspection command to regenerate the same views.

The implemented changes concern data delivery and engineering controls. The
separate Arabic agent harness is still proposed; these checks do not implement it
or certify Arabic semantics. Existing local harness decision notes were preserved.
