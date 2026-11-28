# Strict trial success

The release includes the effective evidence-linked decision for every required check and execution gate. Full regrading from clinical source evidence requires the controlled source records and original judge checkpoints. See [the publication notes](../RESULTS-RELEASE.md).

One trial passes when every applicable required check passes and the execution completed normally with an accepted final response. Any failed check or execution gate establishes failure. Otherwise, an outstanding abstention leaves the trial unresolved. Each percentage uses one trial per model and task. Infrastructure exclusions contribute only to the assigned count. The common-task percentage uses only tasks with eligible trials for all seven models.

The semantic component comes from the saved GPT‑5.4 mini judgments plus separately attributed AI-assisted reviews. The deferred component uses the recorded deterministic results and subsequent evidence-linked reviews in chronological order. Two scoped checks, commercial retry identity and government clarification, require both the native structural test and a semantic judgment. Communication quality ratings contribute only through a required rule that explicitly uses them. The effective required check follows its own adjudication where an earlier quality score differs.

| File | Contents |
|---|---|
| per-model.csv | Counts and rates for each model, with a pooled row |
| per-trial.csv | One assignment per row with the native grade, execution gate, effective check counts, strict outcome and common-task eligibility |
| check-evidence.csv | One eligible required check or execution gate per row, with effective decision, baseline decision, source and evidence references |
| summary.json | Counts, input hashes, protocol and number of quality disagreements |

Packet-local identifiers in `evidence_ids` refer to the original blinded packet for the trial. Pointers to the native diagnostics refer to the saved local evaluation or the peer's retained export. The baseline columns describe decisions before the last round of deferred-item review. The `source` and `method` fields identify the source of each effective check. The overlay files and the original grades are independent records. Human validation is pending.
