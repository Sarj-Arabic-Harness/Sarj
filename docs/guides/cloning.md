# Fresh checkout: one data import and verification command

The current benchmark has 200 underlying agent cases and 200 active Arabic versions: 100 education and 100 healthcare. The complete original 500-case pool and English source/reference material are preserved.
[benchmark.current.json](../../benchmark.current.json) points to it. The repository
retains code, source imports, selection/translation manifests and pack/config
contracts. Full compiled clinical tasks, EHR source caches and private inspection
files are deliberately ignored. Git alone does not provide the clinical payloads.
The runtime bundle closes the missing-file dependency chain without copying
historical run logs or requiring new translation/model calls.

See the [executed fresh-GitHub-clone verification](../../reports/data_delivery/2026-11-11/REPORT.md)
for the tested commit, exact population, checksums and results.

## Runtime setup

The exact `sarj-agent500-ar-data-v1.tar.gz` is distributed through the private
repository's `sarj-agent500-data-v1` release. Existing authorized collaborators
can download it with `gh` authentication; no data token or API key is written
into the project. The installer checks that the repository is still private.
Install `uv` and the GitHub CLI (`gh`) and authenticate your own authorized account.

After cloning the PR branch (or `main` after merging), run from the repository root:

```sh
uv run --locked python scripts/setup_agent500.py \
  --github-release \
  --verify-controls --output runs/my-domain200-setup
```

`uv` installs the locked Python dependencies. The setup command verifies the
archive and all member checksums, restores the missing data, validates the active
intake, and executes **200 positive + 200 negative engineering controls** using
the existing shared runner and graders. It writes `setup.json`, `receipt.json`,
full traces and an inspection viewer under the chosen output. Use a fresh output
directory. Human review remains pending; these controls are not model results.

The [data manifest](../../benchmark/agent500/data.manifest.json) records every
required file, its byte count and SHA-256, the preserved 500-case source pool and the tracked
Git dependencies. The [archive checksum](../../benchmark/agent500/data.bundle.sha256)
binds the exact compressed bundle. It contains the task array, all 300 clinical
initial states, and the frozen source observation/patient caches and manifests.
The 200 education states, tools, policies and evaluators come from Git. The setup script's historical `agent500` filename describes this preserved bundle; current membership is selected separately by [the 200-case manifest](../../benchmark/domain200/manifest.json). Add `--preserved-500` to explicitly verify the old full intake rather than the default current cohort.

For import/validation without running the controls, omit `--verify-controls`.
To recheck an installed copy, omit `--github-release`. Identical imports are idempotent;
different existing data is rejected and preserved. Paths outside the allow-list,
symlinks, duplicate/missing members and corrupt files are rejected before install.
No historical receipt is reconstructed or silently re-certified.

Offline copies obtained from an authorized data custodian can use
`--bundle /path/to/sarj-agent500-ar-data-v1.tar.gz` instead of `--github-release`.
An authorized HTTPS hosting location can alternatively use `--url`. URLs and
responses are omitted from receipts/errors; no alternate HTTPS host is claimed.

The owner requested this internal team delivery. The release is private and does
not establish a public EHR redistribution license. The upstream authors'
[Docker distribution](https://github.com/stanfordmlgroup/MedAgentBench#quick-start)
remains the source acquisition route. Repository code terms and external patient
data terms remain distinct. Preserve restricted access when moving data elsewhere;
this setup does not alter the source's terms or pending clinical validity reviews.

After setup:

```sh
uv run --locked python scripts/sarj.py tasks
uv run --locked python scripts/benchmark_inventory.py --render
```

The full runtime import intentionally does not restore every historical compiled
population. Historical rebuilds and the full legacy software suite may require
their own original caches. The active 200-case intake is independently validated.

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
uv run python scripts/prepare_domain_benchmark.py --render
uv run python scripts/benchmark_inventory.py --render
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
