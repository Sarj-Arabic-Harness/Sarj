# Sarj Results Explorer — Sol and Luna

An offline viewer for the latest reviewed 100 tasks from each model, with model comparison, nested OpenTelemetry timelines, prompts, model responses, tool results, user interactions, final outputs, and review evidence.

## Open locally

Extract the complete ZIP, then open `sarj-results-local/index.html` in a desktop browser. Keep `app.js`, `styles.css`, `data/`, and `raw/` beside it. No installation, API key, account, model requests, or internet connection is required. Share the complete ZIP with teammates to give them the same snapshot. The full evidence package expands to approximately 2 GB; task details load on demand.

If your browser blocks local scripts, run `python3 -m http.server 8000 --bind 127.0.0.1` from this folder and open `http://127.0.0.1:8000`. Stop that server with Ctrl+C when finished.

## Current results

| Model | Strict success | Adjusted functional success | Strict failures |
|---|---:|---:|---:|
| Sol (`openai/gpt-6.1-sol`) | 83/100 | 89/100 | 17 |
| Luna (`openai/gpt-6-luna`) | 70/100 | 76/100 | 30 |

All 100 tasks count for each model. Under the requested reporting policy, the six unresolved Luna tasks count as model errors for scoring. The same denominator rule applies to Sol's eight originally invalid or unresolved tasks. Original runner, simulator, task, and transport causes remain visible in the evidence. Changing a score does not change those observed causes or fabricate model output.

Strict success requires every required check. Adjusted functional success uses the existing documented review decisions accepting equivalent evidence in specific cases; strict protocol failures remain visible. Both scores include unresolved cases as failures.

Sol combines its completed first 52 and remaining 48 trials. Luna combines 92 retained original trials and eight targeted repaired reruns. These are saved results from different runner versions, not newly executed uniform 100-task experiments. Reviews are AI adjudications; independent human validation remains pending.

## Explore and compare

- The comparison cards and domain table show both models. Select **Sol** or **Luna** to inspect that model's 100 attempts.
- Switching models preserves the selected task when available, so you can compare the same task's responses and traces. Browser links include the model and task.
- Filter by domain, strict outcome, or cases counted as failures by policy. Search IDs and recorded reasons.
- Click a waterfall operation to inspect actual request messages, tool definitions, model output, tool arguments and returned values, simulator interactions, and retained receipts.
- Use **Task evidence** for the conversation, final response, reviewed checks, unchanged original evaluator output, artifacts, and raw files.
- Expand/collapse spans, search operations, zoom, or switch between total and direct duration. Direct duration subtracts overlapping child intervals; nested spans must not be added together.

The overview places selected task durations end-to-end for readability. It is not a continuous wall-clock session. Each individual task retains its actual OpenTelemetry timing, trace IDs, and span IDs. Root colors reflect the current scoring policy; original span status remains available separately.

Reported agent and simulator usage are separate. Interrupted calls can have unknown usage; dollar cost is unavailable. Recorded responses are displayed as text, including content resembling HTML. Generated artifacts are downloaded, not executed by the viewer.

## Evidence and rebuilding

`data/scoring-review.json` retains the normalized review, source evidence locations, hashes, and reporting policy. `data/build-report.json` records join coverage, and `data/raw-sha256.json` records retained file hashes. Raw selected attempts are separated under `raw/sol/` and `raw/luna/`; source-session headers and telemetry retain their original cohort context. Only the selected 100 attempts per model appear in the viewer. The prior viewer dataset is not part of the current package.

The source is plain HTML, CSS, and JavaScript. Rebuild from the original local evidence paths using `python3 tools/build_comparison_data.py --scoring data/scoring-review.json --output . --staging /absolute/path/to/a/new/staging-folder`. A new staging directory is required; the builder preserves displaced data rather than deleting it. `tools/build_data.py` supplies the original evidence-joining helpers and is not the two-model entry point.

Run `python3 tests/validate_comparison.py` for data integrity checks. See `tests/README.md` for app interaction checks and browser verification limits.

This is a read-only snapshot. Review edits are not synchronized between teammates, and opening the website never launches a benchmark run.
