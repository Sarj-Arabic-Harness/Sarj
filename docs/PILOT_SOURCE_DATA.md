# Selected education and healthcare source data

The portable pilot selects 20 education and 20 healthcare tasks from the pinned
agent500 workflow pack. Their catalog entries and the 20 education initial states are
in the repository. The generated task array and clinical snapshots are local
source assets; they are restored from the verified release bundle, never replaced with invented records.

The importer reads data only. It does not run a teammate's scripts, download a
dataset, start Docker, call a model, translate tasks, or mark content reviewed.

## Restore the release bundle

The updated repository declares release `sarj-agent500-data-v1`, asset
`sarj-agent500-ar-data-v1.tar.gz` (24,528,118 bytes). Expected SHA256:
`1260cb5bcefd6bb0ca8bfb398975c828d20e361d810439047d1cbf4172fef6d9`.

```sh
python scripts/setup_agent500.py --bundle /path/to/sarj-agent500-ar-data-v1.tar.gz
python scripts/prepare_pilot_data.py --prepare
python scripts/pilot.py doctor
```

The official installer checks the archive and its declared files against
`benchmark/agent500/data.manifest.json`. The pilot importer then checks its
exact 40 selected task objects and dependency closure. No model calls are made.
The original full task array and catalog hashes match the earlier selection.
A prepared portable export already includes these selected dependencies; on
that host only the preparation/check command is needed.

## Check what is missing

From the repository root:

```sh
python scripts/prepare_pilot_data.py
```

This reads `configs/pilot100/selection.json`, verifies the pinned catalog, and
prints every required missing path. Exit code 2 means data is missing or changed;
it is not an agent failure. Before bundle restoration, a clean checkout needs 42 local files:

- `packs/agent500/ar/tasks.json`: the original complete generated array, expected
  SHA256 `179e1ec755698009a8f51851f97cceb929de91a92110ab9ab21da5823a1ddcd0`.
- 20 selected clinical fixture files: 11 under
  `runs/curated-fhir/fixtures/` and 9 under
  `runs/expansion-100-20261031/compiled/fixtures/`.
- 20 selected observation snapshots: 11 under
  `runs/curated-fhir/observations/` and 9 under
  `runs/expansion-100-20261031/sources-qualified/observations/`.
- `runs/expansion-100-20261031/sources-qualified/manifest.json`, whose committed
  hash authenticates the nine adapted cases' source observations.

The check prints exact filenames, task IDs, and available expected hashes. The
nine snapshot hashes are read from the verified source-cache manifest when it
becomes available. Standalone patient caches, unselected state files, historical
model runs, and the whole generation pipeline are not required for this pilot.

## Import a teammate's matching cache

The source folder must preserve the original repository-relative paths. Inspect
it first, then prepare the local subset:

```sh
python scripts/prepare_pilot_data.py --source-root /path/to/teammate-checkout
python scripts/prepare_pilot_data.py --source-root /path/to/teammate-checkout --prepare
```

All required bytes and hashes are checked before any import. Different existing
files are rejected, not overwritten. Only selected dependencies are copied; no
source code or credentials are imported. The complete source task array is kept
so its pinned whole-file hash remains independently verifiable.

Preparation creates these ignored local files:

```text
runs/pilot100-data/
  tasks.ar.json    # Exact 40 selected source objects; no rewritten task facts
  manifest.json    # Subset registration using the original CorePack contract
  receipt.json     # Selection, source-array, task-object and dependency hashes
```

Plugin `integrations.pilot_data.pack:register` exposes pack
`sarj-pilot-agent40-ar`. It reuses the original education/healthcare tools, user
simulators and evaluation checks. Canonical task identities are retained. The
subset manifest avoids requiring the other 460 cases' external data. Human
review status stays pending wherever the original source requires it.

## Transfer the required data once

After a matching source folder is available, create a data-only cache folder:

```sh
python scripts/prepare_pilot_data.py --source-root /path/to/teammate-checkout --export /path/to/pilot-cache
```

Copy that folder to the chosen runner machine and use it as `--source-root`.
This works locally, in a CPU notebook, or on another host. It includes the full
frozen task array for hash verification and only selected external clinical
snapshots. It does not include credentials, source code, or model-run logs.

Importer tests verify data handling. The full-pilot control tests additionally
execute the actual selected 40 cases. Neither changes their human-review status
nor measures a model. See the saved validation report for the checked run.
