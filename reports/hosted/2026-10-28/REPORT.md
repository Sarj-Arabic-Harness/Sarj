# Tool normalization and hosted benchmark — 28 October 2026

All **313 planned versions/workflows actually ran** on hosted
`gpt-4.1-mini-2025-04-14`: 150 English, 150 Arabic, ten current team workflows
with the hybrid user, and three government workflows. No local model inference
was used. Corrected results are **159 deterministic passes, 31 observed failures
and 123 pending semantic review**. These populations must not be pooled into an
overall Arabic capability score.

## Implemented changes

Both backends now offer the [same public tool contract](../../../docs/TOOL_INTERFACE.md):
canonical names, exact parameter schemas, declared return/error/effect metadata
and a consistent observation envelope. Native state, permissions, events and
graders remain authoritative. The native source Git subtree is unchanged;
Karnib's and Mayssa's branches were not modified.

Inspect's schema conversion dropped nested constraints in 181 offered tool
instances. Raw nested schemas now survive serialization. OpenAI rejected source
root union schemas during the initial diagnostic; a reversible `arguments`
wrapper fixes compatibility while preserving the entire source schema inside.
The host forwards exact original arguments and validates them without repair.
The final actual-provider-serializer audit checked **461 offered tool instances
across 313 versions, zero schema differences**. Tool results link once to their
provider call, with subsequent actual user events delivered separately in order.

The hosted command uses the existing shared lifecycle and experiment runner,
with a cross-process budget guard for agent and interpreter requests. It stops
on infrastructure/evaluator issues and preserves unexecuted populations honestly.
It introduces no additional model-driving loop.

## Exact configuration and outcomes

Endpoint: `https://api.openai.com/v1`; native function calling; temperature 0;
4,000 maximum output tokens; one trial per version; unchanged task budgets;
no infrastructure retries or fallback models. The hybrid interpreter uses a
separately configured fresh restricted context, the same pinned model and 1,024
maximum output tokens. Government tasks retain their disabled-user declaration.

P/F/R means deterministic pass / known failure / semantic review pending.
Pending is not a pass. All 150 Arabic versions are drafted/runnable;
**zero have independent human equivalence approval**.

| Task | Source available / selected underlying cases | English P/F/R | Arabic P/F/R | Interpretation |
| --- | --- | --- | --- | --- |
| ES2 bounded diagnosis/hint | MathDial: 1,035 distinct problems / 30 | 0/1/29 | 0/0/30 | One English diagnosis exceeds 800 characters; pedagogy remains pending. |
| ET6 teaching action | TeachArena S1: 117 released records / 30 | 0/0/30 | 0/0/30 | Protocol checks pass; teaching judgment/evidence use need semantic review. |
| HC1 latest measurement | MedAgentBench task7: 30 / 30 | 30/0/0 | 30/0/0 | All latest-value retrievals pass outcome, evidence and scope checks. |
| HC2 time-window mean | MedAgentBench task6: 30 / 30 | 22/8/0 | 23/7/0 | Fifteen wrong means or incorrect no-data answers. |
| HC3 record supplied BP | MedAgentBench task3: 30 / 30 | 25/5/0 | 29/1/0 | All 60 persist exactly one correct BP and pass the native verifier; six fail only Sarj's final-response format. |

The selected data remain **150 underlying cases / 300 language versions**.
Clinical tasks cover 69 patients and three operation templates; all HC3 supplied
measurements are 118/77 mmHg. Public development sources are not held-out data.
Patient-facing appointment coverage remains unqualified.

| Separate native population | P/F/R | Remaining failures |
| --- | --- | --- |
| Current team, ten Arabic requests / existing English-tool condition | 0/7/3 | Three skipped clarifications; one early write/omitted guide; three incomplete workflow/user interactions requiring calibration. |
| Government, three Arabic requests / existing English-tool condition | 0/2/1 | Lebanese/Emirati citation checks fail; Egyptian semantics pending. |

These native runs have no matched English-request baseline. Inspect both sides
of ISL-TA-002, COM-TA-002 and COM-TA-003: controlled-user refusals or missing fact
delivery contributed to incomplete workflows. Their failures remain recorded;
gate/interpretation validity needs review before attributing everything to model
ability. No criterion was weakened to make a model pass.

## Harness issues separated from response failures

- **Provider compatibility, fixed:** root unions caused API 400 in the stopped
  three-version first smoke. The corrected 13-version smoke and full 313-version
  run have no runtime/provider/grader errors. Earlier attempts remain separate.
- **Budget transport, fixed before full execution:** overlay interpreter
  reconstruction initially bypassed injection. Five smoke calls have complete
  usage and are explicitly reconciled, not falsely labelled pre-reserved.
  All 21 full-run interpreter calls were guarded.
- **Grader replay, fixed:** COM-GI-001/002 delivered their required facts, but
  replay omitted the controller extension that authored their audit receipts.
  Replay now restores the exact declared version/hash, including fact-only
  profiles. All 13 native traces were regraded with **zero model calls**. Only
  two fact checks change fail → pass; their overall status becomes pending.
  Original grades remain intact. Wrong hashes and ten forged fact/receipt/link
  variants still fail the original checks.
- **Remaining observed failures:** 22 paired (15 mean/absence, six final-format,
  one length) plus nine native, with the interaction caveats above. Total: 31.

The original full-run aggregate remains 159/33/121 in `results.json`.
`regrade/manifest.json` documents both corrections. The versioned
`final-review/results.json` reports 159/31/123 with original record/evaluation
hash bindings and separate grading provenance. Task definitions and model
actions were not changed.

## Verification, cost and preservation

The final root suite passed **360 tests**. The final offline run completed
**662/662 controls**: all 300 selected positive versions, all 300 negatives
(rejected), and 62 legacy/team/learner controls. Clinical positives pass all
180 deterministic outcomes; education semantics remain pending. These controls
and software fixtures are neither new samples nor model-performance results.

All 313 model receipts match selected tasks, source initial-state resets and
exact canonical argument forwarding. Execution-code/asset fingerprints match
across the four model-run groups; the later grading correction has separately
saved provenance. All **303 protected paired-data/review artifacts** remain
byte-identical, including drafts, compiled EN/AR tasks and owner review notes.
English source imports and unselected data were preserved.

Conservative cumulative accounting is **US$0.7829004 / US$5**, including smokes
and diagnostics. It charges input at uncached [list prices](https://developers.openai.com/api/docs/pricing)
and retains two unknown-usage reservations in full. It is not a provider invoice.
The [hosted guide](../../../docs/HOSTED_BENCHMARK.md) documents the guard/config.
Credentials are absent from files/reports; private clinical authoring stays local.

## Actual samples and outputs

The [local HTML viewer](../../../runs/tool-normalization-20261028/hosted-full/final-review/REVIEW.html)
and [Markdown copy](../../../runs/tool-normalization-20261028/hosted-full/final-review/REVIEW.md)
contain every paired request/context, actual EN/AR response, all 13 native
requests/outputs and corrected grades **inline**. These are generated local
files, deliberately absent from GitHub. [Public sample pages](../../../packs/curated/families/INDEX.md)
travel with the repository. No owner review document was changed or approved.

## Reproduce

With original source caches prepared, these commands load no model weights:

```sh
uv run python scripts/validate.py
uv run python scripts/build_curated.py verify
uv run python scripts/audit_tool_interfaces.py --output runs/my-interface-audit.json
uv run python scripts/verify_system.py run --phase offline --output runs/my-offline-checks
```

For a new API run use the hidden-input commands in the hosted guide. Render
saved outputs without model calls or changing records:

```sh
uv run python scripts/report_hosted_benchmark.py \
  --run runs/tool-normalization-20261028/hosted-full \
  --regrades runs/tool-normalization-20261028/hosted-full/regrade \
  --output runs/my-hosted-review
```

Regrades must bind to original record and evaluation hashes. Existing report
folders cannot be overwritten. Independent bilingual equivalence, education
response semantics, clinical validity and native user calibration remain human
review work; a runnable draft is not an approved benchmark release.
