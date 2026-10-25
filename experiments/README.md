# Final model pilot

This folder retains the three exact runner packages used for the final 25 October
2026 comparison. Earlier staged probes and prototype adapters are excluded.

| Folder | Purpose |
| --- | --- |
| [colab/](colab/README.md) | Start a fresh Colab session, prepare the environment and run a final package. |
| [packages/](packages/README.md) | Frozen, readable runner sources, their offline tests and benchmark snapshots. |

Each package contains its own `MANIFEST.json` and `PROVENANCE.json`. The repeated
snapshots are intentional: they preserve the exact imports and hashes used in the
recorded experiment. Edit the main repository for future benchmark development;
create a new declared package version when rerunning changed behavior. Do not
silently modify a frozen package or mix its results with another version.

All four evaluated models chose their own actions on the same ten MSA tasks.
The local runners use vLLM JSON grammar; the API runner uses phase-aware Responses
JSON mode. Both execute the same frozen tools, user controllers and evaluator,
but their serving interfaces are different experimental conditions.

Read the [final evidence and limitations](../runs/pilot_2026_10_25/README.md).
These are development trials, one attempt per model/task, with assistant-led
audits. They do not establish independent human grading or dialect robustness.

Run `python3 scripts/check_final_artifacts.py` from the repository root to verify
the retained source manifests and result archive checksums without calling models.
