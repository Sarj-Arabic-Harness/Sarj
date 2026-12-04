# Fanar and Qwen on 250 paired Arabic cases

Both models completed 50 cases in each of five domains on the team’s NVIDIA RTX PRO 6000 Blackwell Server Edition. Education and healthcare account for 100 cases. Commercial, government and Islamic services account for the other 150. Each model ran the same cases once.

| Evaluated model | Trials | Passed | Failed | Pending review | Unscored |
|---|---:|---:|---:|---:|---:|
| QCRI/Fanar-2-27B-Instruct | 250 | 0 | 211 | 37 | 2 |
| Qwen/Qwen3.8-27B | 250 | 0 | 101 | 139 | 10 |

The standalone Sarj harness used version 0.4.0 and passed each tool’s public parameter schema directly to the model. GPT-5.4 mini (2026-03-17) supplied the user role in four domains. Government used its authored interactions. Pending outcomes await semantic review. An unscored trial has no benchmark verdict.

## Inspect the results

- [Qwen evidence download and restore instructions](qwen-evidence/README.md) cover the 250 selected Qwen trials and their referenced government artifacts. The teammate and the study owner can each decrypt this download with their own identity.
- [Domain results and matched comparisons](RESULTS.md) include the unequal baseline coverage for the two models.
- [Trial CSV](outputs/selected-trials.csv) lists the 500 selected attempts with run ID, termination, native grade, tool calls and model request count. The healthcare task IDs use the same stable aliases as the earlier seven-model export. Each alias is the first 20 hex digits of SHA-256 over the UTF-8 prefix `sarj-release-task-v1`, a null byte and the original ID, prefixed with `healthcare-`.
- [Machine-readable results](outputs/verified-summary.json) and [paired comparison](outputs/paired-summary.json) retain the original aggregate values.
- [Archive inventory](archive/index.json) gives per-directory file counts, the base commit, and the byte size and SHA-256 of every encrypted part.

## Restore the full evidence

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

## Verification

A fresh local restore reproduced all 77,254 GPU file hashes, sizes and executable flags. All 6,672 files in the earlier final-results receipt also matched. Running the final study’s original `audit_results.py --final` against the restored checkpoints reproduced the original selected-trial CSV byte for byte and all aggregate grades. The published CSV retains all 500 run IDs and 250 matched tasks after healthcare aliasing.
