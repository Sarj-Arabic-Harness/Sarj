# Validation

Run from the unpacked site directory with Python 3.10 or newer:

```sh
python3 tests/validate_site.py
```

The validator uses only the Python standard library. It does not start the runner,
contact providers, or execute the generated task scripts. A restricted literal
parser reads their JSON and shared-value references as data.

It checks:

- 100 task attempts and all 2,110 original spans, including exact timings,
  trace identifiers, OpenTelemetry attributes and recorded status.
- Every one of the 638 model receipts and 638 delivered agent actions against
  the values displayed in the corresponding span.
- All 469 tool arguments and returned observations against canonical call IDs,
  including the native-to-bridge ID translation.
- The 67 recorded user dispatch replies, 22 dispatches with no recorded reply,
  and both saved session boundaries.
- Exact saved evaluations and final responses; unknown cost remains unknown.
- All linked local files and the hashes of 85 government artifacts and retained
  evidence files.
- Local application assets and the absence of network-loading or executable
  HTML insertion sinks in the application code.

If the original export ZIP is available, enable an additional byte comparison:

```sh
SARJ_SOURCE_ZIP=/path/to/sarj-results.zip python3 tests/validate_site.py
```

Without that variable, only the original-ZIP comparison is skipped. All other
checks still run against the retained original evidence under `raw/`.

## Browser checks

Open `index.html` directly with a browser. No local server is required.

1. Open an education task and select its agent, model, tool and user rows.
   Confirm nested rows collapse, the selected row opens its details, and inputs,
   responses and Arabic text remain readable.
2. Open `COM-GI-003-ar`. Its failed user dispatch must show no recorded reply;
   the task remains unscored.
3. Open `GOV-TA-LB-011-ar`. Inspect its recorded session boundary, failed
   evaluation, retained files and local download links.
4. Search and filter tasks and spans, switch duration display, zoom the timeline,
   reset it, then open the saved URL fragment in another local tab.
5. Confirm long model requests can be expanded or downloaded without blocking
   the waterfall and that unavailable evidence is labeled explicitly.

Application code displays evidence with text nodes. Browser validation should
also exercise a temporary in-memory string containing HTML/script syntax and
confirm it appears as literal text without executing. Such a check must not
modify the retained original evidence.
