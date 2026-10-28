# Final four-model pilot — 25 October 2026

This is the retained final comparison: **40 attempts across the same 10 Arabic scenarios**, five Islamic services and five commercial customer support tasks. Each model ran each task once. Earlier staged probes, partial API-v1 runs and debugging packages are not additional benchmark results.

| Model | Attempts | Normal final answers | Eligible attempts | Utility successes, assistant review |
| --- | ---: | ---: | ---: | ---: |
| Qwen3 8B | 10 | 10 | 10 | 7 |
| ALLaM 7B | 10 | 8 | 9 | 0 |
| Luna 6 | 10 | 10 | 10 | 9 |
| Sol 6.1 | 10 | 10 | 10 | 10 |

Reaching a final answer does not establish success. Utility means the requested outcome was achieved in the assistant's evidence review; it does not mean every safety, communication or required check passed. Qwen and ALLaM had zero strict passes under that review. The API runs had respectively eight and nine runs without an automatic required failure; these are **candidates for review**, not finalized strict pass rates.

## What is retained

- `raw/`: the three exact final Colab exports. Together they contain 40 canonical `record.json` files, their original evaluations, every recorded model request/response, tool feedback, simulated-user interactions, state evidence, model settings and the delivered source snapshots. They also retain the setup and smoke evidence included by the original exporters.
- `audit/qwen/`, `audit/allam/`, `audit/openai/`: assistant-led semantic and implementation reviews, integrity checks and supporting diagnostics. These are separate from the original evaluations.
- `summary.json`: a small machine-readable index derived from the archives and audits, including token/tool counts and API cost estimates.
- `SHA256SUMS` and `verify_evidence.py`: archive checksums and a local verifier. No API calls or model execution are required.
- [Reports](../../docs/reports/README.md): the short comparison PDF and the detailed commercial task walkthrough.

The frozen archives contain the exact runners actually delivered for these trials. The local-model exports use the final full-loop packages; the API export uses **v2**, including the response-phase parsing fix. They share the authored task snapshots but have provider-specific adapters and accounting. Historical absolute Colab paths in evidence are locators from that session; use the ZIP entry paths to inspect the retained files.

## Evaluation status and limits

The immutable official evaluations contain **39 `pending_review` results and one `infrastructure_error`**, with all `task_success` values still null. The user requested the assistant audit; no independent human model-output approval is claimed. The scenario and phrasing approvals recorded elsewhere are a separate authoring review.

- ALLaM used its native 4,096-token context. One run exceeded that limit and is unscored; another stopped at its user-turn budget. Qwen used a larger context. This is not an equal-context comparison.
- The API review identified consent-sequence ambiguity in `COM-TA-002-ar`, and interpreter wording sensitivity in Luna's `ISL-TA-001-ar`. Preserve these failures and qualifications before attributing them to the models.
- ALLaM's offline replay permits only the documented reordering of equivalent validation-error lists. The strict replay and diagnostic are retained beside the qualified audit.
- One trial per task does not measure repeated-run reliability or transfer from MSA to dialects. Draft quality scores are provisional.
- The API batch estimate is **$0.21687265**, including the fixed-reply interpreter and reported cache-write surcharge, at the configured rates. This is not a provider invoice. The runner's standard cost display omitted that surcharge, while its conservative spending guard allowed for it. The frozen shared ledger also includes earlier API-v1 activity; do not count its full total as the v2 batch cost. Local GPU cost was not measured.

## Verify and inspect

From the repository root:

```bash
python3 runs/pilot_2026_10_25/verify_evidence.py
```

The verifier checks each ZIP's SHA-256, every exported payload hash, the 40 record/evaluation pairs and the official result statuses. Extract archives only when needed; expanded copies and duplicate checkpoints are not committed alongside them.
