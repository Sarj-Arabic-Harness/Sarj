# Fanar on 100 Arabic agent workflows

All 100 agreed cases ran once on `QCRI/Fanar-2-27B-Instruct`. Native grading recorded **70 failed, 18 awaiting human review, 12 unscored and zero confirmed passes**. The eight replicas passed their Arabic tool-call probes. The case traces recorded 157 simulator calls and zero instances of a native tool call returned as ordinary model text.

| Domain | Cases | Failed | Awaiting review | Unscored |
|---|---:|---:|---:|---:|
| Education | 29 | 16 | 8 | 5 |
| Healthcare | 26 | 17 | 7 | 2 |
| Government | 29 | 24 | 0 | 5 |
| Commercial | 6 | 5 | 1 | 0 |
| Islamic | 10 | 8 | 2 | 0 |

[Read the run report](output/fanar-100-workflow-20261205/REPORT.md) · [Browse all 100 cases](cases.csv) · [Inspect per-case outcomes and receipt paths](output/fanar-100-workflow-20261205/results.json) · [Download the private evidence](https://github.com/Sarj-Arabic-Harness/Sarj/releases/tag/fanar-100-workflow-20261205)

## What was evaluated

The [condition manifest](output/fanar-100-workflow-20261205/condition.json) gives the attachment ID, native task ID, domain, simulator, task, tool and budget hashes for every case. It records the original JSONL and CSV attachment hashes. The temporary attachment files were unavailable at publication. Every executed native task snapshot is in its archived trial record. [Serving configuration](output/fanar-100-workflow-20261205/serving/deployments.json) · [Pinned independent harness source](https://github.com/Sarj-Arabic-Harness/Sarj-Harness/tree/b6a6d0df373365b1ae7620d1fda2e07f9678565e) · [Evaluated wheel](output/domain-workflow-fixes-20261205/sarj_agent_harness-0.5.0.dev3-py3-none-any.whl)

The 12 unscored cases include five provider HTTP errors and seven controller timeouts. The [analysis](output/fanar-100-workflow-20261205/analysis.json) also reports 11 invalid simulator outputs at call level. A case can have multiple calls. Engineering controls and the 70 earlier Fanar cases used for comparison are outside the 100-case denominator. Historical shared manifests include the model assignments from the preceding experiment. [HTTP diagnostics](output/fanar-100-workflow-20261205/http-checks) · [Earlier Fanar comparison rows](output/fanar-qwen-100-parallel-20261205/cluster-results/results.json)

## Verify and inspect the evidence

From this directory, use Python 3.11 or later and an account authorized for the private Sarj repository. The first archive is the original verified backup. It includes native records, grades, completion receipts, controller and simulator evidence, generated files, HTTP diagnostics, timing and eight serving logs. The smaller archive contains two earlier Fanar traces and their receipts used by the negative controls. Upstream data terms continue to apply to internal research use.

```sh
gh release download fanar-100-workflow-20261205 --repo Sarj-Arabic-Harness/Sarj --dir . -p '*.tar.gz'
python3 verify.py fanar-100-evidence.tar.gz
```

To inspect one case, copy its receipt path from the CSV. Extract the archive into an empty folder and open the neighboring `record.json`, `evaluation.json` and `harness-epoch-001.jsonl`. The verifier recomputes the native task, record and grading hashes, reconciles all 100 outcomes and validates the complete archive checksum. [Original verification receipt](output/fanar-100-workflow-20261205/backup/verification.json) · [Replay input hashes](control-replay-inputs.json)

## Rebuild inputs and rerun the offline controls

Use a fresh working copy of the study directory. Supply the path to a Sarj checkout containing base commit `b8205bd6bdfff27801f3b22549695177b91c3627` as `SARJ_REPO`. The builder reconstructs 22,195 pinned files from Git, the existing authorized Agent500 data release and the 12 execution-time source files in [benchmark-overlay](benchmark-overlay). It verifies each file against the run's [source manifest](output/fanar-qwen-100-parallel-20261205/bundle/source-checksums.json) before installing the reconstructed tree.

```sh
bench=output/fanar-qwen-100-parallel-20261205/bundle/benchmark
fan=output/fanar-100-workflow-20261205
gh release download sarj-agent500-data-v1 --repo Sarj-Arabic-Harness/Sarj -p sarj-agent500-ar-data-v1.tar.gz
python3 restore_inputs.py "$SARJ_REPO" sarj-agent500-ar-data-v1.tar.gz "$bench"
gh repo clone Sarj-Arabic-Harness/Sarj-Harness Sarj-Harness
git -C Sarj-Harness checkout --detach b6a6d0df373365b1ae7620d1fda2e07f9678565e
uv sync --project "$bench" --frozen --extra government --python 3.12
uv venv --python 3.12 "$fan/.venv"
uv pip install --python "$fan/.venv/bin/python" output/domain-workflow-fixes-20261205/*.whl
"$bench/.venv/bin/python" -m playwright install chromium
tar -xzf control-replay-inputs.tar.gz
"$bench/.venv/bin/python" "$fan/run.py" prepare
"$bench/.venv/bin/python" "$fan/native_controls.py"
```

The study preserves the [actual dispatcher](output/fanar-100-workflow-20261205/dispatch.py), [runner](output/fanar-100-workflow-20261205/run.py), [serving template and launchers](output/fanar-100-workflow-20261205/serving), [GPU utilization](output/fanar-100-workflow-20261205/utilization.csv), [regression receipt](output/fanar-100-workflow-20261205/regression.log) and [12 native controls](output/fanar-100-workflow-20261205/native-controls.json). Live dispatch requires separately provisioned endpoints, operator SSH configuration and simulator credentials. Recorded launch/release scripts are historical operator tools. The verification commands use no inference endpoints.
