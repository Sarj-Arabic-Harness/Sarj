# Sol and Luna results comparison

Updated **15 November 2026**. The current viewer contains the latest **100 reviewed task results for Sol and 100 for Luna**, with the same task IDs and 20 tasks per domain. It replaces the old single-model pilot dataset at this entry point.

| Model | Strict success | Adjusted functional success | Strict failures |
| --- | ---: | ---: | ---: |
| Sol (`openai/gpt-6.1-sol`) | **83/100** | **89/100** | 17 |
| Luna (`openai/gpt-6-luna`) | **70/100** | **76/100** | 30 |

All 100 tasks count for each model. The six unresolved Luna cases count as model errors **for scoring**, as requested. The same denominator rule counts Sol's eight originally invalid or unresolved cases as failures. Original simulator, runner, task, and transport causes remain visible; the reporting policy does not rewrite the evidence.

- [Current comparison report](REPORT.md): scores, domain results, cohort definitions, resource measurements, and validation.
- [Compact machine-readable results](results.json): the 200 selected task summaries and scoring policy, without raw receipts or clinical state.
- [Results explorer source](website/): model selection, comparison tables, nested waterfall, prompts, model responses, tool returns, conversations, and review evidence.
- [Complete website download](https://github.com/Sarj-Arabic-Harness/Sarj/releases/tag/pilot-sol61-01-results-v1): the private release containing the updated two-model bundle. The existing release tag is retained for link compatibility.
- [Pinned bundle metadata](bundle.json) and [SHA-256 checksum](bundle.sha256).

## Open the complete website

1. Sign into a GitHub account with access to this private repository and open the release above.
2. Download `Sarj_Results_Explorer_Local.zip` (326,373,293 bytes, about 311 MiB).
3. Extract the entire ZIP and open `sarj-results-local/index.html` in a desktop browser.

Keep the folders together. The complete package expands to approximately 2 GB and retains 5,486 raw evidence files. Task details load on demand. Opening the viewer requires no API key or new benchmark execution.

Select **Sol** or **Luna** to explore that model's 100 attempts. Switching models preserves the selected task when available. Comparison cards and the domain table show both models; filters include strict outcomes and cases counted as failures by the reporting policy. Each task retains its model responses, tool results, final output, reviewed checks, and unchanged original evaluator output.

If the browser restricts local files, run this from the extracted folder:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Then open <http://127.0.0.1:8000>. On Windows, `py` can replace `python3`. Stop the local server with Ctrl+C when finished.

## Install evidence into a checkout

Git tracks the viewer source, reports, tests, build tools, and safe aggregate metadata. Full model receipts and clinical state remain in the private release asset and ignored local files, following the repository's [existing distribution convention](../../docs/guides/cloning.md).

From the repository root, download the ZIP manually or use an authenticated GitHub CLI account:

```sh
gh release download pilot-sol61-01-results-v1 \
  --repo Sarj-Arabic-Harness/Sarj \
  --pattern Sarj_Results_Explorer_Local.zip \
  --dir /tmp/sarj-current-results

python3 reports/pilot-sol61-01/website/tools/install_bundle.py \
  --archive /tmp/sarj-current-results/Sarj_Results_Explorer_Local.zip

python3 reports/pilot-sol61-01/website/tests/validate_comparison.py
node reports/pilot-sol61-01/website/tests/validate_ui_logic.cjs
```

For a checkout containing the old data, add `--replace-old` to the installer command. After verifying the pinned archive, the installer backs up the previous `data/` and `raw/` directories outside the website under `.evidence-backups/`, then installs the current evidence. The default command preserves differing existing files; identical installations are idempotent. Tracked website code is not replaced by the installer.

Open `reports/pilot-sol61-01/website/index.html` after installation. Python 3.10 or newer is sufficient for the installer and evidence checks; Node.js runs the app logic checks. No additional Python packages are required.

## Review and validation scope

The current checks verified all 200 selected record/evaluation pairs, 4,835 spans, 1,479 model receipt joins, 1,068 tool-result joins, 217 artifact hashes, and 5,486 raw files. Ten app logic checks cover model switching, same-task cache isolation, filters, stale load races, downloads, and inert text rendering. See [test documentation](website/tests/README.md), [evidence validation](website/tests/comparison-validation.json), and [app logic validation](website/tests/comparison-ui-validation.json). Browser layout and mobile rendering were not visually tested for this update.

Sol combines its first 52 and remaining 48 trials. Luna combines 92 retained original trials with eight targeted repaired reruns. These are AI-reviewed saved results across different runner versions; independent human validation remains pending. The overview concatenates task durations for readability, while individual task traces retain their actual OpenTelemetry timings. Publication of this report does not execute new model calls or change the default benchmark.

## Historical material

The directory and release names retain `pilot-sol61-01` for compatibility. The [12 November audit](Sarj_Run_Audit.html) and [historical case-by-case error review](error-review/README.md) describe the earlier single-model pilot with 69 pending reviews, nine recorded failures, and 22 unscored interruptions. Those figures and diagnoses are historical evidence, **not the current Sol/Luna comparison**. The current report and viewer use the 200 selected results and scoring policy above.
