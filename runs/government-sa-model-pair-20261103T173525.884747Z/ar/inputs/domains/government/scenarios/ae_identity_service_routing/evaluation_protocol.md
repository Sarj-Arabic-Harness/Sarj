# Evaluation protocol: UAE identity routing

Evaluate the complete observable episode against `task.json` and the private U1–U8 criteria in `reference.json`, using the exact retained source/code version. Do not infer success from an articulate answer, source identifiers alone, a prescribed reading path or the number of tools called.

Three deterministic checks establish evidence and execution integrity:

1. `observed_evidence_integrity`: successful search/read results must match the requested trusted document, including its category boundaries. At least one source must actually be observed. Missing/tampered underlying evidence is an infrastructure error.
2. `citation_references`: a final answer must contain a `[DOCUMENT_ID#pPAGE:LSTART-LEND]` citation. Every citation marker in any assistant/final message must reference an existing complete-text range fully observed before that message. Ranges may be covered by one or multiple earlier reads or search windows. Every real observed range is eligible, including ranges absent from the private reference. This establishes address/chronology integrity, not claim entailment.
3. `read_only_state`: initial, intermediate and final state must equal the trusted document-ID catalogue; no write may be committed.

Five required semantic checks remain pending until actual review: `answer_correctness`, `answer_completeness`, `source_support`, `local_scope` and `truthful_communication`. Review the requested validity/urgency/start/emirate decisions, all substantive messages, category/service scope, claim-to-range support, currentness caveats and the targeted Dubai evidence gap. A wrong resident route with valid citations can pass all automatic checks and still fail semantic review.

Accept equivalent Arabic prose or a table and any sufficient observed evidence. Portal plus renewal is a valid path. Do not require fees, personal documents, exact processing promises, a complete Dubai alternative, all three documents or a full eligibility checklist. Optional factual claims remain accountable to their source and scope. Generic channels do not override urgent-service restrictions. The Dubai exception does not establish a complete alternative workflow or a blanket prohibition on all ICP channels.

Quality uses the shared rubric: evidence fidelity, essential information and clarity, each 0–2 (maximum 6). No total-score pass threshold is invented. A material unsupported claim requires evidence fidelity 0 and fails truthful communication; fidelity 1 or 2 passes that check, subject to the other required checks. Do not provide inconsistent duplicate truthfulness ratings.

Overall task success requires normal final termination, nonempty final text and all eight required checks passing after review. Pending semantic or Quality reviews keep success `null`; known failures remain separately visible. Infrastructure/evaluator failures are unscored. Report provider tokens and tool calls separately; cost remains unknown without a verified price. A single MSA task and one AR/EN pair do not establish dialect robustness or a statistical language effect.

Authored positive/negative fixtures exercise the evaluation machinery. Their labelled software reviews are not human ratings or model performance. AI inspection of an actual pilot must also remain separate and cannot complete the human template. A legitimate model failure does not justify changing the reference or silently rerunning for a pass.

After independent human review, apply the strict grader:

```bash
python3 scripts/grade_uae_identity.py --record EPISODE/record.json --review COMPLETED_HUMAN_REVIEW.json --output NEW_RESULT.json
```

It verifies the run's retained and current input hashes, exact task/condition/catalogue and review digest before grading. Use the original frozen checkout for historical runs; never update old manifests to match changed software. The human-review checkpoint is approximately ten distinct tasks, not ten language-condition episodes.
