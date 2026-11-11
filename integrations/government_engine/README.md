# Pinned government execution backend

See [the operating guide](../../docs/GOVERNMENT_BENCHMARK.md) for local model
commands, resources, evaluation and review. This package registers
`government-100-tools-ar` and `government-100-tools-en` with the existing pack API.

`source/` contains 3,213 unchanged files from government commit
`34a6f25985af66866f0b149e1a8eff55c12c41da`. The selected execution tree is
`9e02fb8d52cb53456455cf2b28215f3f27bd4755`. Every retained blob is listed in
[manifest.json](manifest.json). The selected directories include the native
registry's dependencies; no imported module is loaded into the main interpreter.
The nested source tree is committed, so its Git tree is reachable in a fresh
clone. ZIP exports without Git objects are not the supported installation path.

[import_government_engine.py](../../scripts/import_government_engine.py) performs
the exact selection from an explicit commit. It refuses to overwrite a prior
import. The few selected `docs/` and `runs/` files are real task inputs;
historical pilot archives otherwise stay in the original branch. The
[resource index](resources.json) is an exact copy of its upstream completion
inventory. Do not edit pinned source files to fix this bridge.

| File | Responsibility |
| --- | --- |
| `bridge.py` | Pack registration, public projection, session context boundaries, reference controls and grading adapter |
| `worker.py` | Isolated native imports, task-specific tools, actual artifact export and native evaluation |
| `session_checks.py` | Explicit shared-transport adaptation for session-isolation evidence only |
| `manifest.json` | Exact source selection, upstream revision, Git object and file hashes |
| `resources.json` | Upstream task/resource/fictional-case inventory |

`GovernmentSession` reuses `TeamSession`, and `EvaluationPack.run` uses the common
`runtime.lifecycle.run_session`. `Worker` accepts an explicit trusted worker
path/arguments and artifact directory while preserving its previous defaults.
The source is materialized into the existing ignored `runs/team-engine-cache/`
store and hash-checked. Grading selects the exact registered task and tool
condition and reads the actual exported episode. No action or file is replayed
to reconstruct missing grading evidence.

The original native session-isolation checker understands only its historical
Responses/Converse request files. New shared-runner records instead declare
`government-shared-session-evidence-v1` and the extension file's SHA-256. The
extension checks two actual session-start views and, for Inspect agents, the
normalized messages and tool schemas sent at those boundaries. A second session
must contain only fixed instructions and the declared new user request. It also
retains the original replay/stage and saved-file-read requirements. Authored
controls are explicitly tagged; they do not pretend to be model requests.

No source checker file is edited. The worker installs this one named extension
only for new records declaring its exact revision. Other native checks remain
unchanged. Old source-branch receipts are not reinterpreted. Tampered or missing
context evidence fails the isolation check. This is local audit integrity, not a
cryptographic proof against an operator rewriting the entire trusted runner.

The host's JSON adapter is stateless per request; the native-function adapter
clears history, pending function results and seen conversation at a trusted
handoff. Call totals and deadlines persist. Both adapters retain their actual
normalized Inspect input in the inference-call audit. Unsupported stateful
command adapters fail at the handoff rather than retaining hidden conversation.

[The intake dossier](../../benchmark_intake/submissions/government-100/intake.json)
and [configurations](../../configs/native/government100/README.md) keep this pack
explicitly opt-in. `build_government_intake.py` derives their source/case mapping
from the pinned inventory and refuses to replace differing authored files.
