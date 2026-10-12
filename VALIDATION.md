# Validation of this delivered teaching kit

Checked on 11 October 2026 with Python 3.12.14, from the packaged project directory. No third-party libraries, network access, provider credentials or model calls were used.

## Results

| Check | Result | What it establishes |
|---|---|---|
| Authored reference executions | 10 of 10 pass | The supplied correct trajectories satisfy these fixtures and graders |
| Authored negative executions | 10 of 10 rejected | Each supplied wrong trajectory is detected |
| Runtime/evaluator unit tests | 22 of 22 pass | The tested schema, interaction, state and grading behavior is consistent |
| Independent targeted review | Five reported defects corrected and rechecked | Wrong preliminary disclosures, premature verification and contradictory final statuses fail; equivalent search/lookup alternatives pass |

Commands used:

```bash
python3 -X utf8 -m sarj_starter.run --all --negatives --trace-dir sample_traces
python3 -X utf8 -m unittest discover -s sarj_starter/tests -v
```

`sample_traces/` contains regenerated reference traces from this version. They include hidden expectations and grading diagnostics, so they belong in the author's workspace, never the evaluated agent's workspace.

## Behaviors checked

Tests cover strict argument validation; detached public observations; private-user disclosure; approval tied to concrete details; corrections; attempted unauthorized actions; timeout after a committed write; idempotent recovery with an agent-chosen key; reset isolation; protected state; source support for citations; final verification after the last mutation; bounded adapter execution; and rejection of unsupported completion claims.

The evaluator accepts the tested legitimate alternatives. This is not a proof that it accepts every valid plan, nor that all possible invalid plans are rejected. Every production task needs its own adversarial cases, alternative solutions and domain review.

## What these checks do not establish

- No evaluated LLM solved these tasks. Reference replay follows author-supplied calls.
- The domains and source facts are synthetic. No clinical, legal or theological correctness claim is made.
- Arabic requests and user turns have not undergone independent native-speaker review. English counterparts are not a fully translated, validated parallel benchmark.
- Tools and policy descriptions include English. The interaction and final-answer interfaces use structured fields, not evaluated free-form conversation.
- Search is a small deterministic matcher; there is no measured retrieval quality, dialect coverage or cross-session memory evaluation.
- The Python interface exposes an allowlisted view but is not an adversarial security sandbox. Production agents must not have filesystem access to private task data or graders.
- The kit is not a reproduction of any upstream benchmark's published results or official harness score.

`review_register.json` records pending release reviews. None of the ten examples is marked ready for benchmark publication.
