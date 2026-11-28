# Sarj results viewer

Explore the 500 shared Arabic service tasks and all seven model attempts for each task. Select a domain, choose a task from the list and switch between models to compare the same request. The conversation shows the recorded user, agent and tool events. The evaluation panels show tool activity, the strict grade, individual requirements and semantic judgments where available.

## Open the viewer on the Mac

Double-click `Open-Sarj.command` in this folder to start the viewer and open it in your browser. You can also run this command from the repository root:

```sh
python3 scripts/serve_results_viewer.py
```

Open <http://127.0.0.1:8765/>. The server reads the adjacent `sarj-main-500` checkout by default. Use `--packets /path/to/authorized/packets` to select another copy. For a matching original packet, the viewer can show the authored response checklist, available reference values and additional user-visible clinical dialogue. It verifies the packet digest before using that material and builds the response in memory.

## Use the released study only

```sh
python3 scripts/build_results_viewer_data.py
python3 scripts/verify_results_viewer.py
python3 -m http.server 8765 --bind 127.0.0.1 --directory results-viewer
```

The static viewer loads one task at a time. It retains the outcome and structural telemetry for clinical tasks and labels the content withheld from the release. A missing answer, an unavailable transcript and an infrastructure exclusion have different meanings. Semantic ratings retain their original judge or AI-assisted review attribution. Independent human validation is pending for this study.

The [study evaluation guide](../docs/SEVEN_MODEL_EVALUATION.md) documents the scoring stages. The [release inventory](../runs/offline-eval-combined-all-trials-20261126/README.md) describes each evidence source.
