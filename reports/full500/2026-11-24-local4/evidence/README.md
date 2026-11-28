# Private review and diagnostic exports

These files cover the four local-model runs in the [trial CSV](../trials.csv). Join on `run_id`. The checkpoint, tool language and simulator details are in the [run note](../README.md). The handoff contains benchmark records and clinical source fixtures for internal team use.

| File | Population | Contents |
|---|---:|---|
| [pending-review.zip](pending-review.zip) | 396 pending trials | One UTF-8 JSON packet per trial, the original blank review form, rubric, case evidence and referenced files |
| [trial-diagnostics.jsonl.gz](trial-diagnostics.jsonl.gz) | 2,000 selected trials | One UTF-8 JSON object per line with check results, failure reasons, metrics and ordered behavioral evidence |
| [failed-final-368.zip](failed-final-368.zip) | 368 failed trials with a final answer | Full conversation, tool results, delivered answer, saved files and state evidence |
| [failed-other-1214.zip](failed-other-1214.zip) | 1,214 failed trials with an agent error or budget stop | Full conversation, tool results, recorded model output, saved files and state evidence |

## Review a pending trial

Open `index.json` inside the ZIP. Each row names a `packets/<run_id>.json` member and lists its pending check IDs. Start with the recorded `initial_public_request`, read `events` in order and compare the `final_response` with the requested work. The original Arabic, identifiers and tool results are preserved. Source documents and rubric text retain their recorded languages.

- Core education and healthcare trials store a tool call and its observation together. An `ask_user` event contains the question, reply and delivery flag. Native commercial, Islamic and government traces have separate tool-call and tool-result events, linked by `call_id`. The original `seq` numbers can have gaps where the runtime recorded a private snapshot. Host commit and scenario-event annotations are labeled separately from speech.
- `reviewer_material.pending_checks` contains the archived check result and its task definition where available. The original blank form carries the pack-specific instructions and any additional review rules. Quality criteria and evaluator reference answers are provided separately from the conversation.
- `saved_state_artifacts` includes the actual education drafts and published work, or the clinical writes recorded by the environment. `state_changes` describes the initial-to-final differences. For a referenced file, look up its original `source_path` in `files`, then read the named ZIP `member`. Identical files share one SHA-256-addressed member. The two pending government trials have five agent-saved files between them.
- Preserve the archived grade when recording a judge output. A separate result keyed by `run_id` can carry the judge model, rubric version and evidence citations for subsequent human validation. All 396 trials are pending in this handoff.

## Inspect a failed trial

Start with [368 trials with a delivered final answer](failed-final-368.zip). The [remaining 1,214 trials](failed-other-1214.zip) ended in an agent error (1,009) or a budget stop (205). The two archives cover all 1,582 failed rows in the trial CSV, each exactly once. The original 22 infrastructure exclusions remain unscored.

Both ZIPs use the same layout as the pending export. Open `index.json`, find the existing `run_id`, and read the named `packets/<run_id>.json`. Each ZIP contains its own referenced files. The existing diagnostics provide the check definitions and failure reasons for the same ID.

| Packet field | What to inspect |
|---|---|
| `initial_public_request`, `events` | Original request, policy and protocol, followed by the ordered conversation and full tool arguments and observations. Source sequence numbers are preserved for citations. Core trials store observations on the tool-call event. Native traces link separate call and result events by `call_id`. |
| `model_turns`, `final_response` | Model-call order, recorded visible output and attempted functions, including the original wire arguments where captured. An attempted function can be rejected before execution. Use the event trace for execution and delivery. `has_delivered_final_response` identifies the 368 delivered answers. The other packets preserve the source’s null or empty string. |
| `state_history`, `state_changes` | Changes at recorded snapshots and the net change from initial to final state. Each history entry has its source sequence or the final-state marker, its phase, the resulting state hash and JSON Pointer changes. Empty change lists represent identical consecutive states. |
| `check_state_evidence`, `saved_state_artifacts` | Check IDs and the state paths their evidence cites, with recorded state values for inspection. Nested selectors are backed by their top-level field. Absent fields are identified. Education drafts, published work and recorded clinical writes are included where applicable. |
| `files` | Original relative path, size, SHA-256 and ZIP member for each retained trial file. The final-answer archive contains 22 file instances, and the other archive contains 16. Identical bytes are stored once per ZIP. |

Nine packets list `export_omissions` because an otherwise exported text field contained explicitly marked internal reasoning. Each entry identifies the field and its original SHA-256. Checkpoint and state hashes refer to the original records. The exports preserve the recorded outcomes.

## Compare behavior across trials

- `checks` contains each recorded check ID, status, reason or explanation, and evidence where recorded. A check without a separately authored definition has `definition: null`. The 22 infrastructure outcomes have empty check maps. A pending check can coexist with a deterministic failure on the same trial.
- `failure_details` gives the termination error and failed check IDs. For rejected actions it includes available visible model output, attempted calls and the saved offline response-schema diagnostic where available. A rejected utterance was never delivered. Infrastructure trials include the recorded context-limit message or the matching timestamped server-side chat-template rejection.
- `metrics` preserves the runner’s reported tool calls, agent calls, user turns, tokens and elapsed seconds, including its usage-coverage fields. `agent_call_metrics` and `user_simulator.call_metrics` summarize the two sets of inference receipts independently. Each token or latency sum carries its reporting-call count. A null sum means no receipt reported that metric. A sum covering fewer than all calls is partial. Summed inference time and total trial wall time measure different things.
- For consent, corrections and recovery, follow `behavior_evidence.events` by sequence number. It records questions, replies, delivered updates, proposal or commit evidence, tool arguments, errors and subsequent actions where available. The diagnostics summarize tool observations with recorded status/error fields and a hash. Pending packets carry the full observations. Recorded ability mappings describe what the task targets. Use the recorded checks and observations to assess how the agent handled it.
- Raw provider envelopes, separate reasoning channels and private simulator prompts stay in the local archive. Four diagnostics have explicit reasoning markup omitted from text fields. Their `export_omissions` identify the affected paths and original field hashes. Archived grades and metrics are preserved.

From the downloaded files, this reads one pending packet and its matching diagnostic without extracting the archive.

```python
import gzip
import json
from zipfile import ZipFile

with ZipFile("pending-review.zip") as archive:
    row = json.loads(archive.read("index.json"))[0]
    packet = json.loads(archive.read(row["member"]))
    for ref in packet["files"]:
        contents = archive.read(ref["member"])

with gzip.open("trial-diagnostics.jsonl.gz", "rt", encoding="utf-8") as stream:
    diagnostic = next(item for item in map(json.loads, stream)
                      if item["run_id"] == packet["run_id"])
```

The diagnostics and pending packets were checked against all 2,000 selected checkpoints, 19,225 check results, 396 blank review forms and 236 distinct pending-packet assets. The failed packets were separately verified against all 1,582 selected failed checkpoints, their tool payloads, state transitions and 38 saved-file instances. Download checksums are SHA-256.

- `pending-review.zip` — `f6bc838077503ec4f5a19c16b7a8e0bad06b6409af82cdaaf66a67f133be0600`
- `trial-diagnostics.jsonl.gz` — `10f5218bb10e4b3b28d6c64766a7e95aead6a859c40c2243da1489dc0de90290`
- `failed-final-368.zip` — `f340fab9a7931445be1bfb6330d3ee70d4c655914604aa67070ce9f002294e45`
- `failed-other-1214.zip` — `00786ea400d259a3c558d978ded52749d17f0eb45e011c935c9bae89b71eaa3f`
