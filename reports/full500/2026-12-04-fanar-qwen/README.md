# Sol, Sonnet, Qwen and Fanar on 250 matched Arabic tasks

Each model contributes its first recorded attempt on the same 250 tasks, 50 each in commercial support, education, government, healthcare and Islamic services. The December 4 Fanar–Qwen study defines the task list. Sol and Sonnet traces come from the matching cases in their corrected 500-task runs.

| Evaluated model | Trials | Passed | Failed | Pending review | Unscored |
|---|---:|---:|---:|---:|---:|
| OpenAI GPT-6.1 Sol | 250 | 0 | 34 | 216 | 0 |
| Anthropic Claude Sonnet 5.5 | 250 | 0 | 99 | 145 | 6 |
| Qwen/Qwen3.8-27B | 250 | 0 | 101 | 139 | 10 |
| QCRI/Fanar-2-27B-Instruct | 250 | 0 | 211 | 37 | 2 |

These are the grades saved with each trial. Across all four models, 537 trials await semantic review and 18 have no benchmark verdict. A normal final response records how the interaction ended. Confirming task success also requires passing every required check.

Fanar and Qwen ran on the team’s NVIDIA RTX PRO 6000 Blackwell Server Edition. Their standalone Sarj harness (0.4.0) exposed each tool’s public parameter schema directly. Sol and Sonnet ran through Amazon Bedrock with the corrected structured harness, which wrapped business-tool inputs in an `arguments` field and used an explicit `sarj_final` action. All four models used GPT-5.4 mini as the simulated user in four domains and authored interactions in government. Differences in outcomes can reflect both model and harness behavior.

## Inspect the results

- [Results by domain](RESULTS.md) include the earlier Fanar and Qwen comparisons.
- [Four-model trial CSV](outputs/four-model-trials.csv) lists all 1,000 attempts. Join the rows on pack, public task ID and trial index. Healthcare uses the same stable aliases as the earlier seven-model release. Each alias begins with `healthcare-`, followed by the first 20 hex digits of SHA-256 over the UTF-8 prefix `sarj-release-task-v1`, a null byte and the original task ID.
- [Four-model summary](outputs/four-model-summary.json) gives the aggregate counts. [Sol and Sonnet receipts](outputs/hosted-receipts.csv) identify the underlying records by checksum.
- The original GPU study retains its [500 selected attempts](outputs/selected-trials.csv), [aggregate counts](outputs/verified-summary.json), [comparison with the earlier run](outputs/paired-summary.json) and [archive inventory](archive/index.json).

For Sol and Sonnet, `tool_calls` counts benchmark tool calls recorded by the runner. `model_requests` counts evaluated-agent request attempts and excludes user-simulator requests. It includes one Sonnet request that ended before the provider returned a model ID. The GPU rows preserve the original study’s counters.

## Restore Sol and Sonnet evidence

The hosted archive contains the 500 selected Sol and Sonnet attempts, including their traces and evaluations. Authorized readers can verify the encrypted parts and restore the underlying files using the [hosted archive instructions](hosted-archive/README.md).

## Restore Fanar and Qwen evidence

The encrypted archive includes the original requests, tool calls and observations, trial and grader records, harness traces, benchmark checkout and fixtures, engineering controls, model-serving configuration, frozen harness wheel, and the two preceding study conditions. It includes 77,254 regular files from the GPU and 38 client or verification files. Files already in benchmark commit `343720447fe35034a2daa805e5faa6e8a4adced8` are recovered from Git. Additional contents are stored once by SHA-256. Clinical records and private simulator state are inside the encrypted archive. Authorized readers need the matching age identity from the study owner through a private channel.

From a checkout of this results branch with Python 3 and age on the path, run the following with a fresh destination directory.

```sh
study=reports/full500/2026-12-04-fanar-qwen
python3 "$study/restore.py" \
  --identity /path/to/authorized.agekey \
  --destination "$HOME/sarj-paired-study"
```

The restore verifies the encrypted parts, manifest, Git objects and archive members. It reuses identical files by hard link. Use a separate working copy when editing restored data. If a shallow clone lacks the base commit, fetch it with `git fetch origin 343720447fe35034a2daa805e5faa6e8a4adced8`.

| Restored path | Contents |
|---|---|
| `standalone-domain250-native-20261203/` | Final study. Per-attempt files sit under `outputs/fanar/` and `outputs/qwen/`. Government artifacts are in `benchmark/runs/government-artifacts/`. |
| `standalone-domain250-v040-20261203/` | Earlier run with tool guidance and the previous input wrapper. |
| `standalone-domain250-20261203/` | Earlier harness 0.3.0 comparison. |
| `sarj-local4-20261121/` | Shared execution helper and original benchmark commit object. |
| `client/` | Local files that were absent on the GPU or differed in content. These include local reports and checksum receipts. |
| `verification/` | Original GPU path and checksum inventory, software versions, GPU model and driver. |

The snapshot covers the study directories and shared run helper. It records the three external virtual-environment links as metadata. Model weights and the vLLM image are identified by revision and digest in the final study’s `serving.json`. Machine caches and PID files are omitted. The preceding conditions and engineering controls contribute zero rows to the final 500.

## Verify the four-model release

Run the following from the repository root to check the public files. With the corrected Sol and Sonnet run available, pass `--run-root /path/to/sol-sonnet-structured-final-500` to also check the source records.

```sh
python3 reports/full500/2026-12-04-fanar-qwen/build_four_model.py
```

The hosted counts use per-trial completion receipts. Both hosted manifests recorded Chrome `158.0.8127.89` before execution. A later check found `158.0.8127.108` installed. The exact browser version for each government trial is unknown.

## Verification of the original GPU study

A fresh local restore reproduced all 77,254 GPU file hashes, sizes and executable flags. All 6,672 files in the earlier final-results receipt also matched. Running the final study’s original `audit_results.py --final` against the restored checkpoints reproduced the original selected-trial CSV byte for byte and all aggregate grades. The published CSV retains all 500 run IDs and 250 matched tasks after healthcare aliasing.
