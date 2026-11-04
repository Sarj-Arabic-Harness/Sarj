# Archived configurations

Current work starts with [benchmark.current.json](../../benchmark.current.json).
The archive retains prior configuration payloads byte-for-byte:

- `baseline150/`: original 30-per-family baseline, folds and family/suite views.
- `team-reviewed/`: the older pinned team integration and diagnostic reruns.
- `framework/`: legacy regressions and framework examples.
- `source-staging/`: imported English source QA/staging populations.

[manifest.json](manifest.json) records old/new locations and hashes.
[aliases.json](aliases.json) lets the CLI resolve old paths to these exact files.
Aliases never upgrade old commands to the 500-case population. Historical reports
and source catalogs keep their original scope. Explicit archive configs remain
runnable through `scripts/sarj.py --config` on the relevant subcommand.
