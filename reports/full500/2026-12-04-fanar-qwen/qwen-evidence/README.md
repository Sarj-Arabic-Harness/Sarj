# Qwen3.8 evidence for the December 4 study

This encrypted download restores the original `standalone-domain250-native-20261203/outputs/qwen/` folder. It contains all 3,239 files, covering 250 selected Qwen3.8-27B trials across five domains. The archive also restores the 138 files in the 50 government artifact directories referenced by those trials. The original run IDs and paths are preserved. Each evidence file was matched to its SHA-256 in the GPU inventory.

| After extraction | Contents |
|---|---|
| `standalone-domain250-native-20261203/outputs/qwen/` | Agent and user turns, tool calls and results, provider receipts, grades, checkpoints and phase reports |
| `standalone-domain250-native-20261203/benchmark/runs/government-artifacts/` | Government episode records and saved artifacts for the selected Qwen trials |
| `QWEN-SHA256SUMS` | Original file hashes for all 3,377 evidence files |

## Restore

Use the **GPU study age identity** on a machine that has access to it. From this directory in the private repository, set `identity` to its path and run the following in Bash or Zsh. The commands create a fresh private directory and print the evidence path when verification succeeds. They require `age`, `tar` and `shasum`.

```sh
(
  set -e
  set -o pipefail
  umask 077
  identity=/path/to/gpu-study.identity
  shasum -a 256 -c SHA256SUMS
  dest=$(mktemp -d "${TMPDIR:-/tmp}/sarj-qwen.XXXXXXXX")
  cat qwen-evidence.tar.gz.age.part-* | age --decrypt --identity "$identity" | tar -xz -C "$dest"
  (cd "$dest" && shasum -a 256 -c QWEN-SHA256SUMS > /dev/null)
  printf '%s\n' "$dest/standalone-domain250-native-20261203/outputs/qwen"
)
```

The full GPU study and its model-serving configuration are available in the [parent study](../README.md). The [selected trial CSV](../outputs/selected-trials.csv) uses the same run IDs as the restored evidence.
