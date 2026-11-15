# Pilot run report and results explorer

This snapshot preserves the **12 November 2026** `pilot-sol61-01` run before any runner fixes. It contains 100 task attempts and 2,110 spans: **69 awaiting review, 9 recorded failures, and 22 unscored simulator interruptions**. There is no final benchmark score yet.

- [Pilot-run report](REPORT.md): outcomes, confirmed issues, suspected grader defects, resource measurements, and proposed next steps.
- [Case-by-case error review](error-review/README.md): all 31 failed or interrupted attempts and 23 nonterminal tool-error events, with causes, evidence, uncertainty, and recommended verification.
- [Results explorer source](website/): dark nested waterfall with model requests/responses, tool inputs/returns, conversations, evaluation checks, and original artifacts.
- [Complete website download](https://github.com/Sarj-Arabic-Harness/Sarj/releases/tag/pilot-sol61-01-results-v1): the private repository release containing the full offline site and retained evidence.
- [Bundle metadata](bundle.json) and [SHA-256 checksum](bundle.sha256).

## Open the complete website

1. Sign into a GitHub account with access to this private repository and open the release above.
2. Download `Sarj_Results_Explorer_Local.zip` (about 103 MiB).
3. Extract the entire ZIP, then open `sarj-results-local/index.html` in a desktop browser.

The site works offline and needs no API key, model server, or new benchmark execution. Keep its folders together. The extracted bundle is about 864 MB and includes all 2,407 original files from the selected run.

If the browser restricts local files, run this from the extracted `sarj-results-local` folder:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Then open <http://127.0.0.1:8000>. On Windows, `py` can be used instead of `python3`. The server stays on your own computer; stop it with Ctrl+C.

## Work with the checked-out website source

From the repository root, use the GitHub CLI with your existing authorized account:

```sh
gh release download pilot-sol61-01-results-v1 \
  --repo Sarj-Arabic-Harness/Sarj \
  --pattern Sarj_Results_Explorer_Local.zip \
  --dir /tmp/sarj-pilot-results

python3 reports/pilot-sol61-01/website/tools/install_bundle.py \
  --archive /tmp/sarj-pilot-results/Sarj_Results_Explorer_Local.zip

python3 reports/pilot-sol61-01/website/tests/validate_site.py
```

You can also download the ZIP manually and pass its local path to the installer. Python 3.10 or newer is sufficient; no Python packages are required. The installer verifies the pinned size and SHA-256, installs only `data/` and `raw/`, and preserves differently modified local files. Then open `reports/pilot-sol61-01/website/index.html`.

Git tracks the viewer source, report, tests, build tools, and safe timing metadata. Full model receipts and clinical state remain in the private release asset and ignored local files, matching the repository's [existing distribution convention](../../docs/guides/cloning.md). Access remains restricted to authorized repository collaborators.

## Validation and scope

The explorer's eight validation suites check all task/span joins, model receipts, tool results, recorded replies, evaluation values, artifact hashes, and retained source files. The original export ZIP is needed only for the optional extra ZIP-to-file comparison. Browser verification of the original bundle covered model/tool outputs, Arabic text, large traces, error cases, filtering, expansion, and timeline controls; details are in [the browser validation record](website/tests/browser-validation.json).

This branch adds evidence and reporting only. The runner, task definitions, stored evaluations, and default benchmark are not changed. Human semantic reviews and the remediation work listed in the report remain pending. The original executed runner snapshot is identified by archive and provenance hashes in the report; it is not claimed to equal this branch's source tree.
