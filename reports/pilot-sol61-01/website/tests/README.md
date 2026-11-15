# Validation

Run from the unpacked site directory with Python 3.10 or newer:

```sh
python3 tests/validate_comparison.py
node tests/validate_ui_logic.cjs
```

These checks are offline. They do not run the benchmark, call a provider, or use an API key.

The Python validator reads generated task scripts as restricted data literals. It verifies:

- Exactly 100 Sol and 100 Luna tasks, identical task IDs, and 20 tasks per domain.
- Strict scores of 83/100 and 70/100; adjusted functional scores of 89/100 and 76/100.
- Eight Sol and six Luna unresolved trials counted as failures by policy, with original causes preserved.
- Unique model/task cache keys and data paths.
- Every saved record/evaluation completion hash, final response, and original evaluation.
- Actual OpenTelemetry span IDs, parentage, timing, attributes, and status in each selected trace.
- All model request/result/delivery joins, tool arguments and returned values, saved artifact hashes, and retained raw-file hashes.
- Local asset links and absence of external network loading or executable HTML insertion in the application.

The Node validator executes the actual application code with a small DOM test double and the real local data scripts. It checks model selection, same-task model switching, cache separation, filters, stale-load races, URL fragments, scoring explanations, missing responses, waterfall controls, downloads, and inert text rendering.

This is **not a browser visual or layout test**. It does not establish rendering quality, mobile widths, real browser event propagation, or browser-specific restrictions on local files. The current session did not expose the supported browser-control tool.

Reports are saved to `comparison-validation.json` and `comparison-ui-validation.json` in this folder.

For the repository checkout's bundle installer, run this from the repository root:

```sh
python3 reports/pilot-sol61-01/website/tests/test_install_bundle.py
```

All 13 installer regression tests passed. They use small synthetic archives to check fresh and repeated installation, explicit `--replace-old` upgrades, preservation of old evidence and application source, rejection of tampered archives and unsafe paths or symlinks, and rollback after extraction or publication failures. They need no downloaded private evidence or network access. The full pinned release ZIP was also imported into the checkout and passed the comparison and app logic checks above.

`validate_site.py` retains helper parsers and the historical single-run validation suite. Use the comparison validator for the current two-model snapshot; the historical suite's fixed counts describe the earlier run.
