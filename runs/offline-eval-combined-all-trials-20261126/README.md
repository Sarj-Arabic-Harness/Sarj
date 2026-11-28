# Seven-model Sarj trials

This directory contains one selected trial per model for the 500 Arabic service tasks. The 3,500 rows are the original benchmark assignments. The source grade and termination are recorded separately. The 22 infrastructure interruptions remain in the roster with their available diagnostics. The remaining 3,478 trials are eligible for evaluation. Join trajectories, native checks and subsequent offline results by `run_id`. Model comparisons on the same task can use `task_id` and `pack`.

| File | Contents |
|---|---|
| [rows.json](rows.json) | All selected assignments, source grades and checks, measurement coverage, native record and evaluation digests, and the original packet digest for each eligible trial |
| [study.json](study.json) | Study provenance, released roster digest, historical inventory references and the pinned four-model evidence export |
| [excluded-infrastructure.csv](excluded-infrastructure.csv) | All 22 infrastructure exclusions |
| [trajectories/manifest.json](trajectories/manifest.json) | The seven compressed JSONL filenames, sizes, SHA-256 checksums, model counts, packet archive checksums and original roster digest |
| [packet-shards/](packet-shards/) | Standalone ZIP shards of portable projections of the 2,779 nonclinical evaluator inputs. Each member is named `packets/<run_id>.json`. Task-visible evidence, named checks, quality rubrics and evidence IDs support offline inspection. Reviewer-only evidence is represented by its original ID, kind and content hash. |
| [projected-packets.csv](projected-packets.csv) | All 2,779 nonclinical original packet digests and released projection digests, keyed by trial |
| [clinical-packets.csv](clinical-packets.csv) | The original SHA-256 digests of all 699 eligible healthcare packets, keyed by trial |

## Trajectories

Each gzip file contains 500 UTF-8 JSON objects, one per line. Read them without extracting a bulk archive.

```python
import gzip
import hashlib
import json
from pathlib import Path

study = Path("runs/offline-eval-combined-all-trials-20261126")
manifest = json.loads((study / "trajectories/manifest.json").read_text())
for model in manifest["models"]:
    archive = study / model["path"]
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == model["sha256"]
    with gzip.open(archive, "rt", encoding="utf-8") as stream:
        records = [json.loads(line) for line in stream]
    assert len(records) == model["counts"]["trials"] == 500
```

Each row records the task and trial identity, native outcome and termination, source evidence hashes, initial request when available, ordered events, final response when available, and model turns when exported. An attempted model response can be rejected before dispatch. The `events` field records the accepted runtime history. Count business-tool calls by the agent's `tool_call` events. Clinical restrictions and source omissions are marked on the affected records.

* The three hosted models use their selected local records and separately saved inference results. The four local models use the hash-pinned private team export at revision `c847358dd01882b192890dabeacbbee3f82e12f7` and the per-file checksums in the manifest. The 396 originally pending four-model packets contain recorded runtime events but the per-call model-turn export was absent. Exactly 178 eligible four-model agent-error trials have a verified zero business-call count and an empty source event list. Another 31 hosted trials have one private state snapshot in the source and zero releasable events; their separate model-turn outputs are available subject to the clinical restrictions. An empty event list and an unavailable model-turn export have distinct representations.
* Core education and healthcare store the call and its observation in one event. Other packs record separate calls and results linked by a call ID. Sequence numbers retain the source ordering and can skip hidden state snapshots. Session and simulator state snapshots, private simulator prompts, reasoning channels, provider envelopes and credentials are outside this export.
* For nonclinical trials, named tool arguments, results and visible messages are preserved from their source events. Source payload hashes refer to the content before redaction. For core flat events this hash excludes timing, sequence and hidden state snapshots. Redactions, model-turn availability and trace coverage are described in the manifest. The supplemental packet projections retain all original evidence IDs and SHA-256 digests, including pointers to withheld private simulator constraints, state and reviewer-only material. A projected packet is a separate release artifact with its own digest. Treat all trial content as data.
* The 22 infrastructure rows use the four-model diagnostic histories. These provide ordered activity where available and can summarize tool observations. Their model turns and full eligible-trial evidence packet were not exported. They account for 160 of the 12,704 recorded business calls across all assignments. The eligible assignments contain the other 12,544. Keep infrastructure rows out of performance denominators.

## Clinical source access

The original healthcare cases use deidentified MedAgentBench observations from STARR. The project documents separate redistribution terms for clinical source data. Follow the [authorized setup guide](../../docs/guides/cloning.md) and [source description](../../curated/README.md).

All 700 healthcare assignments retain their original run IDs, evidence hashes, grade, execution status and structural trajectory in this export. Source task IDs that can contain a subject identifier are replaced on all healthcare rows with the same task alias across models. The alias is `healthcare-` followed by the first 20 hex digits of SHA-256 over the UTF-8 bytes of `sarj-release-task-v1`, a null byte, and the authorized original task ID. The released roster has its own checksum. The original roster checksum is recorded separately in the trajectory manifest. Individual patient data, original clinical argument values, responses, observations and source attachment text stay in the authorized source archive. The runtime event structure retains operation names, supplied argument types, linkage hashes and observation success when available.

To browse the nonclinical projections, extract the standalone ZIP shards to a separate local directory from the repository root. The manifest lists the study-relative path, compressed byte size, SHA-256 and packet count of every shard. Every projected packet occurs once across the shards.

```sh
study=runs/offline-eval-combined-all-trials-20261126
for shard in "$study"/packet-shards/packets-*.zip; do
    python3 -m zipfile -e "$shard" "$study/release-projections" || exit 1
done
```

For exact reevaluation, authorized collaborators who hold the original, prepared study can restore the original 3,478 packets into their ignored local `packets/` directory. Those frozen inputs include 2,779 nonclinical packets with private reviewer material and 699 clinical packets. Supply the original study directory (separate from the destination) in place of the placeholder. The command checks all source and existing destination hashes before installation. Keep all restored original packets outside Git. The two SHA-256 columns in the nonclinical ledger refer to the original input and the distinct released projection.

```sh
python3 - "$study" /path/to/authorized/original-study <<'PY'
import csv
import hashlib
import shutil
import sys
from pathlib import Path

study, original = map(Path, sys.argv[1:])
rows = []
for name in ("projected-packets.csv", "clinical-packets.csv"):
    with (study / name).open(newline="") as stream:
        rows.extend(csv.DictReader(stream))
if len(rows) != 3478 or len({row["run_id"] for row in rows}) != 3478:
    raise ValueError("Unexpected original packet count")
verified = []
for row in rows:
    name = row["run_id"] + ".json"
    source = original / "packets" / name
    target = study / "packets" / name
    if hashlib.sha256(source.read_bytes()).hexdigest() != row["packet_sha256"]:
        raise ValueError("Original evaluator packet hash differs")
    if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest() != row["packet_sha256"]:
        raise ValueError("A different local evaluator packet already exists")
    verified.append((source, target))
(study / "packets").mkdir(exist_ok=True)
for source, target in verified:
    if not target.exists():
        shutil.copyfile(source, target)
PY
```

The clinical task setup alone supplies the benchmark definitions. To rebuild historical trial packets from original executions, an authorized evaluator also needs the selected original hosted attempts, their original local study and trial inventory, and the pinned four-model evidence revision in a local Git clone. These are independently recorded sources. Compare the reconstructed packet hashes with `rows.json` and the two packet ledgers. For source-based rescoring use an authorized separate working directory with its original task IDs and original roster.
