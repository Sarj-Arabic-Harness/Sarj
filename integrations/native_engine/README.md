# Integrated native team and government backend

`source/` is a Git subtree combining the fetched `government-domain` and
`full-agentic-loop-structure` heads. [manifest.json](manifest.json) pins both
upstream commits, the resulting source tree and the execution source selection. Native
module names remain isolated from the root framework. Upstream histories and
branches are preserved; frozen experiment packages and saved evidence retain
exact bytes. Documentation conflicts were combined explicitly.

The existing `TeamSession` bridge runs both current packs through the common
`runtime.lifecycle` loop. State, event delivery, permissions and graders execute
in an isolated worker loading that source tree. This reuses the native engine;
it does not translate native tasks into the curated EHR format. Government
controls reuse the upstream authored traces. They never submit their fixture
ratings as human judgments. Government tasks declare no interactive simulator;
the bridge uses the upstream English-tool condition and its error translations.
Their Arabic requests are not matched English-request counterparts.

```sh
uv run python scripts/sarj.py run --config configs/native/team.json --output runs/my-current-team
uv run python scripts/sarj.py run --config configs/native/government.json --output runs/my-government
```

These are ten team and five government development scenarios, separate from
500 active Arabic education/healthcare cases (English is preserved separately as a source reference). Do not combine `team-current` with the
older `team-reviewed` as independent samples. The latter remains pinned to its
original revision so historical runs and overlay contracts remain reproducible.
The merged engine is explicitly versioned; old pilot outputs are not regraded
under its newer sources or declared platform fix.

Run native tooling from its source directory to preserve import isolation:

```sh
cd integrations/native_engine/source
../../../.venv/bin/python -m unittest discover -s tests -v
../../../.venv/bin/python scripts/check_final_artifacts.py
```

The [four-model pilot](source/experiments/README.md), [Colab entrypoints](source/experiments/colab/README.md),
[government construction](source/docs/government/README.md) and retained source
captures remain inspectable there. Frozen packages have their own tests and
versioned execution conditions. Their old assistant-led audits are not human
approvals. No new evaluated-model run was made for this integration. Upstream government API evidence is preserved under its exact original input snapshots.

Future updates should use `git subtree merge --prefix=integrations/native_engine/source <fetched-ref>`
on an integration branch, resolve conflicts, update the pinned tree manifest,
and rerun native plus bridge parity checks. Do not edit frozen package snapshots.

## Latest source alignment (3 November 2026)

The pinned source includes Karnib’s 200-task inventory (10 active, 190 reviewed candidates awaiting integration) and five government workflows. Candidate counts are separate from the 500 paired cases. Historical government episodes and all frozen packages remain byte-identical. A deterministic execution tree excludes `runs/`, `curation/` and `experiments/` to avoid copying historical archives into every worker; every retained execution file has its original merged blob hash. The full source tree and upstream commits remain pinned in the manifest.

The Lebanese identity workflow exports actual files once into ignored `runs/native-artifacts/`. Native grading binds that retained episode through the source artifact context; missing or altered files are never reconstructed for grading.
