# Reproducing the seven-model Sarj evaluation

The study covers seven agents on 500 shared Arabic service tasks. A trial succeeds when it completes normally and passes every required check. Infrastructure errors are excluded. The saved execution verdict, semantic item votes, AI-assisted adjudications and final trial result identify distinct steps of the evaluation.

## Verify the released results

From the repository root, use Python 3.11 or newer. These commands read the released study and write the per-model counts to standard output. They require no API key or network connection.

```sh
python3 -B scripts/verify_seven_model_release.py --check-packets --check-trajectories
```

The verifier hashes the published results against their release ledger, then checks the roster digest and the complete assignment frame. It recomputes strict outcomes from 37,301 individual decisions, including the normal-completion requirement and the native structural component of compound checks. For each trial it checks that the required criteria match the native roster. It then reaggregates operation selection, typed argument requirements and recorded business-tool call diagnostics from the saved per-trial reference counts. It verifies every column of the per-model combined tool table, including the comparison restricted to tasks shared by every model. Use `--study PATH` to read another copy of the release.

With `--check-trajectories`, it verifies each compressed model shard and reconciles all trial identities, eligibility and eligible business-call counts against the released roster. Healthcare task IDs use consistent release aliases. With `--check-packets`, the verifier checks the size, digest and membership of each independent ZIP in `packet-shards/`, rejects missing or duplicated packets across the shards, checks the evidence against its release digests, verifies the corresponding original digests against the roster, and reconciles the withheld healthcare packet inventory. The distributed projections omit private simulator material. This step verifies the identity of distributed packet bytes. Clinical source records remain subject to the upstream data-access conditions. The verifier can reproduce the clinical aggregate from the released scored evidence.

The expected totals are 3,500 assigned, 22 excluded, 1,330 strict successes and 2,148 failures. Of 3,478 eligible trials, 1,811 called every required tool. Of 2,256 trials with an authored value-bearing reference, 1,009 satisfied all supported function-and-argument requirements. The source data, applicability sets and counts determine these totals.

## How the original evaluation was performed

| Stage | Entry points | Inputs and outputs |
|---|---|---|
| Prepare the roster and packets | `evaluate_saved_trials.py`, `prepare_combined_judge.py` | Selects original trial attempts and evaluations, verifies source hashes and writes the combined study roster and per-trial evidence packets. The four-model archived cohort is identified by a pinned Git commit. |
| Route and judge semantic criteria | `judge_semantic_trials.py`, `evaluation/offline_semantic_scope.py`, `evaluation/offline_judge.py` | Projects each eligible packet to meaning-based checks and communication criteria. The runner records provider responses, flags, exclusions and receipts. Its default mode previews the queue. |
| Review and combine judgments | `report_assisted_semantic_review.py`, `merge_semantic_reviews.py`, `score_deferred_items.py`, `adjudicate_final_deferred.py`, `report_combined_strict.py` | Uses the saved semantic decisions and attributed review overlays together with native deterministic evidence. The combined strict report retains individual source votes and evidence references. |
| Evaluate tool calls | `score_tool_trace_diagnostics.py`, `score_tool_call_references.py`, `score_core_tool_references.py`, `score_government_tool_references.py`, `score_government_procedure_references.py` | Compares business-tool attempts with the allowed tool schema and frozen native name/value requirements. Coverage identifies where an input value or a full call was actually specified. Original dispatch arguments and earlier execution receipts support value matching. |
| Aggregate tool and task outcomes | `report_tool_calling_study.py` | Joins the four pack-specific reference tables, dispatch totals and strict outcomes into the seven-model report. |
| Human validation | `validate_semantic_items.py`, `review_flagged_fidelity.py` | Prepares and scores independent, blinded human ratings. The probability sample has 172 items from 147 trials. Three further items with conflicting fidelity scores have a separate targeted sample. Human ratings were pending when the release was prepared. |

All entry points in the table are under `scripts/` unless a different directory is shown. Source-stage reruns require the native study inventory, original retained attempt records and captured requests, the pinned archived four-model evidence, protocol-bound checkpoints and review inputs appropriate to that stage. For the clinical tasks, source-stage reruns also require authorized access to the clinical data. The artifact-level verification command above reads the released decisions and evidence counts. It makes no provider calls or inference requests. Independent human validation requires completed forms.

The local source-stage and provider transport tests use synthetic fixtures. Most can run with the normal project dependencies installed. The release verifier and its packet-integrity regression tests use only the Python standard library.

```sh
python3 -B -m unittest discover -s tests -p test_seven_model_release.py
```
