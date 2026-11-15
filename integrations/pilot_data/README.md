# Pilot source-data adapter

- `prepare.py` checks pinned task/catalog hashes, identifies missing source
  assets, and imports or exports selected data without running source code.
- `pack.py` registers the exact 40-task education/healthcare subset with the
  original `CorePack` tools, simulators, and evaluators.
- `__init__.py` exposes the data inspection and preparation functions.

The task definitions and initial states remain unchanged. Generated subset
files and clinical caches stay in ignored local paths. Missing data prevents
execution; software fixtures never substitute for benchmark records.

See [the source-data guide](../../docs/PILOT_SOURCE_DATA.md) for commands and
the teammate cache requirements.
