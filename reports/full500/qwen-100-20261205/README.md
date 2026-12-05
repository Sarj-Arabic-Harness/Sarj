# Qwen on 100 Arabic agent workflows

Qwen3.8-27B ran once on each of the 100 cases from the December 5 matched Fanar and Qwen study. **45 cleared automatic checks and await human review, 12 failed grading, and 43 were unscored.** The Qwen timing audit identified 25 task deadlines and 18 ten-minute request timeouts. [Run report](output/qwen-100-workflow-20261205/REPORT.md) · [Per-case timing audit](output/qwen-100-workflow-20261205/qwen-unscored.json)

| Domain | Cases | Awaiting review | Failed | Unscored |
|---|---:|---:|---:|---:|
| Education | 29 | 12 | 0 | 17 |
| Healthcare | 26 | 18 | 4 | 4 |
| Government | 29 | 4 | 4 | 21 |
| Commercial | 6 | 5 | 0 | 1 |
| Islamic | 10 | 6 | 4 | 0 |

[Browse all 100 cases](cases.csv) · [Native outcomes and receipt paths](output/qwen-100-workflow-20261205/results.json) · [Matched Fanar comparison](output/qwen-100-workflow-20261205/comparison.json) · [Fanar study](../fanar-100-20261205/README.md)

## Download and verify the evidence

The private release contains every Qwen trial directory with native records, grades, completion receipts, simulator and controller traces, generated artifacts, and telemetry. It also contains the serving logs and the individual file checksums. The archive does not include workstation connection settings or cloud identity metadata. Dataset terms continue to apply to this internal research bundle.

From this directory, use Python 3.11 or later and a GitHub account with access to the repository.

```sh
gh release download qwen-100-workflow-20261205 --repo Sarj-Arabic-Harness/Sarj --dir . -p 'qwen-100-evidence.tar.gz'
shasum -a 256 -c SHA256SUMS
python3 verify.py qwen-100-evidence.tar.gz
```

The verifier matches all 100 case IDs and native task snapshots to the frozen manifest, recomputes the record and grade hashes, checks that Qwen produced replies, and verifies every archive member. Extract into a new private directory to inspect an individual trial. The last columns in [cases.csv](cases.csv) locate its receipt and give its record hash. [Download the evidence](https://github.com/Sarj-Arabic-Harness/Sarj/releases/tag/qwen-100-workflow-20261205) · [Archive verification receipt](output/qwen-100-workflow-20261205/backup/verification.json)

## Configuration

The pinned model was `Qwen/Qwen3.8-27B` at revision `37561816e66b5b9153b1b64c10968c18c1e6f4a0`. Eight A100 replicas used BF16, a 65,536-token context window and the `qwen3_coder` parser. The run used the same 100 task definitions, public workflow guidance, simulator settings and native graders as the paired Fanar study. Qwen's output allowance was 8,192 tokens, compared with 4,096 for Fanar. [Case and input manifest](output/qwen-100-workflow-20261205/condition.json) · [Serving configuration](output/qwen-100-workflow-20261205/serving/deployments.json) · [Shared benchmark inputs and harness wheel](../fanar-100-20261205/README.md)

The recorded launchers preserve the execution setup. A live rerun requires provisioned model endpoints and simulator access. Archive verification runs offline. [Runner](output/qwen-100-workflow-20261205/run.py) · [Arabic native dispatch controls](output/qwen-100-workflow-20261205/live-protocol.json) · [GPU telemetry](output/qwen-100-workflow-20261205/utilization.csv) · [Cloud release receipt](output/qwen-100-workflow-20261205/release-verified.json)
