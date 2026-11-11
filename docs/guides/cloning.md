# Fresh checkout: one data import and verification command

The current benchmark has 500 underlying agent cases and 500 active Arabic versions. English is preserved separately for source/translation review and explicit reference diagnostics.
[benchmark.current.json](../../benchmark.current.json) points to it. The repository
retains code, source imports, selection/translation manifests and pack/config
contracts. Full compiled clinical tasks, EHR source caches and private inspection
files are deliberately ignored. Git alone does not provide the clinical payloads.
The runtime bundle closes the missing-file dependency chain without copying
historical run logs or requiring new translation/model calls.

## Runtime setup

Obtain `sarj-agent500-ar-data-v1.tar.gz` from a data custodian authorized to share
the clinical source material with you. The bundle is not publicly hosted by this
PR: the upstream authors' [documented Docker distribution](https://github.com/stanfordmlgroup/MedAgentBench#quick-start)
is a source acquisition route, not an established blanket redistribution grant.
Do not infer external EHR rights from the repository's code license.

After cloning the PR branch (or `main` after merging), run from the repository root:

```sh
uv run --locked python scripts/setup_agent500.py \
  --bundle /path/to/sarj-agent500-ar-data-v1.tar.gz \
  --verify-controls --output runs/my-agent500-setup
```

`uv` installs the locked Python dependencies. The setup command verifies the
archive and all member checksums, restores the missing data, validates the active
intake, and executes **500 positive + 500 negative engineering controls** using
the existing shared runner and graders. It writes `setup.json`, `receipt.json`,
full traces and an inspection viewer under the chosen output. Use a fresh output
directory. Human review remains pending; these controls are not model results.

The [data manifest](../../benchmark/agent500/data.manifest.json) records every
required file, its byte count and SHA-256, the 500-case population and the tracked
Git dependencies. The [archive checksum](../../benchmark/agent500/data.bundle.sha256)
binds the exact compressed bundle. It contains the task array, all 300 clinical
initial states, and the frozen source observation/patient caches and manifests.
The 200 education states, tools, policies and evaluators come from Git.

For import/validation without running the controls, omit `--verify-controls`.
To recheck an installed copy, omit `--bundle`. Identical imports are idempotent;
different existing data is rejected and preserved. Paths outside the allow-list,
symlinks, duplicate/missing members and corrupt files are rejected before install.
No historical receipt is reconstructed or silently re-certified.

An authorized HTTPS hosting location can be supplied with `--url` instead of
`--bundle`. URLs and responses are omitted from receipts/errors. This is a
supported download input, not a claim that a hosted clinical bundle exists.

After setup:

```sh
uv run --locked python scripts/sarj.py tasks
uv run --locked python scripts/inspect_arabic_benchmark.py
```

The full runtime import intentionally does not restore every historical compiled
population. Historical rebuilds and the full legacy software suite may require
their own original caches. The active 500-case intake is independently validated.

## Recreate the owner-supplied bundle

From the original prepared checkout, with source records already authorized:

```sh
uv run --locked python scripts/benchmark_bundle.py create \
  --output runs/my-data-export/sarj-agent500-ar-data-v1.tar.gz
uv run --locked python scripts/benchmark_bundle.py verify
```

Export is deterministic for identical input bytes. It records source hashes and
packages only missing runtime/source data, not credentials, owner review notes or
historical trial outputs. Export refuses to replace an existing archive. A changed
bundle must receive a reviewed manifest/checksum update; it is not interchangeable
with a different source-server snapshot.

## Rebuild source and historical versions (optional)

This older preparation route is for intentional source rebuilding, not the
runtime setup above. Reacquisition can change pagination/server metadata, so
compare it against the frozen manifests before replacing anything.

```sh
uv sync --locked
```

Restore the original baseline's authorized pinned source cache using the
[baseline preparation guide](../../curated/README.md), then follow the
[500-case source preparation guide](../../expansion/100/README.md). Existing
translation drafts are retained, so restoration does not require new translation
model calls. Do not overwrite owner notes or substitute generated EHRs when a
source cache is missing. Source-code licenses do not establish blanket clinical
data redistribution rights. Retained source/staging caches have their own guides.

After the required sources are available:

```sh
uv run python scripts/build_curated.py verify
uv run python scripts/build_expanded100.py verify
uv run python scripts/build_arabic_review.py
uv run python scripts/build_interactive500.py build
uv run python scripts/build_teaching_workflows.py build
uv run python scripts/build_capabilities.py
uv run python scripts/build_education_workflows.py
uv run python scripts/prepare_agent_benchmark.py
uv run python scripts/inspect_arabic_benchmark.py
# Optional preserved source/translation review:
uv run python scripts/inspect_final_translations.py
uv run python scripts/benchmark.py freeze
uv run python scripts/sarj.py check --control positive
uv run python scripts/verify_system.py run --phase offline --output runs/my-verification
```

If compiled files are absent, use the source guides' explicit build steps before
verification. A missing private file is a preparation blocker, not a model failure.
The native source is bundled under `integrations/native_engine/source/`; the older
reviewed bridge additionally needs its pinned Git object, as documented in its guide.

The legacy `benchmark.py freeze` records a fresh local software/corpus inventory;
it does not validate semantics or certify prior receipts under changed code. The
current data manifests and historical run fingerprints remain independent evidence.

The 30 LMS cases use the retained released source, pinned runtime and Arabic draft bundle; their rebuild makes no model calls. See [the current capability guide](../CAPABILITY_WORKFLOWS.md).
