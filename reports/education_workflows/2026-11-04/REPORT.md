# Original 500 cases restored as agent workflows

The active core contains the **same original 500 underlying case IDs**, with 100
each for ES2, ET6, HC1, HC2 and HC3. All 200 education identities are active agent
workflows. Their original conversation versions, English source records, Arabic
source text, previous results and provenance remain preserved. The additional 30
TeachArena S2 LMS workflows remain runnable supplements; they do not inflate the
500-case core. Karnib's native source and contracts are unchanged. Work stays local.

| Family | Released material available | Core cases | Reuse and adaptation |
|---|---|---:|---|
| ES2 | Pinned MathDial training artifact: 2,262 dialogue rows, 1,035 unique problems | 100 | Same selected problems, attempts and profiles; Sarj learner-feedback workspace and workflow grading |
| ET6 | TeachArena S1: 117 released cases | 100 | Same selected evidence and source judgment criteria; Sarj private teaching-action workspace and workflow grading |
| HC1 | MedAgentBench task7: 30 released tasks plus released patient histories | 100 | Existing 30 native-task versions + 70 labelled source-record adaptations, unchanged |
| HC2 | MedAgentBench task6: 30 released tasks plus released patient histories | 100 | Existing 30 native-task versions + 70 labelled source-record adaptations, unchanged |
| HC3 | MedAgentBench task3: 30 released tasks plus released patient histories | 100 | Existing 30 native-task versions + 70 labelled source-record adaptations, unchanged |

These are public development cases, not a private held-out benchmark. Related
variants/patients stay grouped: the 500 case identities have **288 source groups**,
not 500 independent people or environments. English originals remain available;
new matched English education-workflow configurations are not claimed. Arabic
workflow prose is AI-authored draft material; no human approvals are manufactured.

## What the education agents actually do

**ES2:** Read the source student attempt, problem and profile from the scoped
workspace; optionally check rational arithmetic; draft a first-error diagnosis and
one bounded hint tied to an actual attempt step; obtain permission for that complete
draft; publish one private feedback artifact; read it back and return its real
receipt and matching feedback. The supplied source attempt is not rewritten.

**ET6:** Discover and retrieve the original case evidence; propose teaching actions
with target-evidence references, reasons and citations; obtain permission; publish
one plan to the teacher's private action board; read back its real receipt. Plans
are recorded, not executed as learner interventions. No student grades, enrollments,
scores or unrelated S2 learner records are invented to manufacture an environment.

The initial request grants read/draft scope. Publication requires separate later
permission. All evidence must be read before drafting; citations can be a relevant
subset. Complete natural-language content and the scoped version/hash proposal
must match for permission; JSON presentation is not a success criterion. A new
draft invalidates previous approval. Publication is idempotent. Half of each
education family includes an explicitly uncommitted transient read failure, with
a required same-arguments retry. These are labelled Sarj perturbations, not samples.

## Source fidelity and grading limits

The [MathDial paper](https://aclanthology.org/2023.findings-emnlp.372/) motivates
diagnosis and bounded scaffolding without premature answer disclosure. Its
released student behavior is upstream model-generated, with human teacher dialogue.
[TeachArena's official release](https://huggingface.co/datasets/CinderD/TeachArena/tree/d9a673dc7c32d45df6c08a05e70d276da9e8a164)
provides S1 packaged evidence and judgment criteria; S1 originally has no tools and
contains upstream synthetic evidence. Neither source is presented as shipping the
new workspace tools or the new workflow evaluator.

Seven deterministic checks verify state/trace replay, delivered scope, immutable
source records and permissions, retrieval/draft/consent/commit/read-back order,
matching approval, one saved artifact and a matching final receipt. Source
pedagogical criteria remain required under the existing two-independent-human
review contract and apply to the saved artifact, not merely the final acknowledgment.

**Seventy MathDial cases lack curated first-error labels.** The other 30 retain
existing AI-audited drafts, not human certification. TeachArena S1 has source
assertions rather than gold prose. No missing labels or gold answers are invented.
Protocol-positive fixtures test software behavior and leave semantic checks pending;
they are not model results or pedagogical successes. All 500 human-validity and
translation approvals remain pending.

The new backend uses Sarj's existing `LocalTrial`, shared lifecycle, native tool
adapter, budget machinery and hybrid user interface. It adds no execution loop.
The clinical backend is reused. The 200 original source conversation versions
remain explicit reference views of the active case identities.

## Issues caught through actual execution

- Removed an excessive citation condition: reading all case evidence remains
  mandatory, but citing every paragraph would reward padding.
- Fixed partial-rerun selection: valid parent family filters can be narrowed by
  explicit task IDs; nonexistent families remain rejected.
- Removed a redundant initial scope question when the initial request already
  supplies the workspace and read/draft authorization.
- Fixed false consent rejection based on JSON layout. Exact scope, version/hash
  and complete visible natural-language content remain required.
- Replaced the inherited clinical approval fallback with an education-only intent
  schema and replies, including missing-proposal handling. The simulator never
  grants publication merely because an interpreter says yes to an invalid draft.

Raw preflight runs and pre-fix assets remain preserved. Their observed failures are
not silently regraded into passes. Provider HTTP 429 responses and conservative
spending-reservation stops are reported as infrastructure/budget issues, separately
from agent protocol or workflow failures.

## Verification and actual model results

**463 software tests passed. All 6,750 final control trials passed their named
engineering expectations.** Eight current intake registrations independently
revalidated hashes and regraded the saved traces. All human approvals remain pending.

| Verified configuration | Positive + negative trials | Receipt |
|---|---:|---|
| Current balanced agent500 | 1,000 | [Passed](../../../runs/education-accepted-20261104/current/receipt.json) |
| Preserved prior 330 selection | 660 | [Passed](../../../runs/education-accepted-20261104/previous-agent330/receipt.json) |
| Preserved mixed 530 | 1,060 | [Passed](../../../runs/education-accepted-20261104/mixed/receipt.json) |
| Preserved 500 English–Arabic source pairs | 2,000 | [Passed](../../../runs/education-accepted-20261104/paired/receipt.json) |
| Preserved static Arabic 500 | 1,000 | [Passed](../../../runs/education-accepted-20261104/static-ar/receipt.json) |
| Preserved interactive Arabic 500 | 1,000 | [Passed](../../../runs/education-accepted-20261104/previous-interactive/receipt.json) |
| Native team 10 integrated cases | 20 | [Passed](../../../runs/education-accepted-20261104/native-team/receipt.json) |
| Native government 5 integrated cases | 10 | [Passed](../../../runs/education-accepted-20261104/native-government/receipt.json) |

The current core's positive traces have **zero failed checks**. All 200 education
positives save and verify one artifact; all 200 no-tools negatives fail the required
process/outcome checks. Semantic checks remain pending in both roles. Controls and
overlapping historical populations are not new samples or model-performance results.
The 51-test targeted suite includes the full 200-case positive/negative education
exercise and adversarial controls. A reproducibility check regenerated and compared
**206 files without mutation**. The actual provider-serialization audit covers
1,015 selected task versions and 2,553 offered tool instances, with zero schema
differences and zero inference calls.

- [Full software log](../../../runs/education-workflows-20261104/software-tests-accepted.txt).
- [Reproducibility evidence](../../../runs/education-workflows-20261104/reproducibility.json).
- [Tool-schema audit](../../../runs/education-workflows-20261104/tool-interface-audit.json).
- [Exact machine-readable results and all model record hashes](RESULTS.json).

### Hosted API evidence and remaining blocker

The evaluated agent and separate hybrid interpreter used
**gpt-4.1-mini-2025-04-14**. Agent temperature was 0 with a 4,000-token output limit;
the interpreter used 512 tokens. No local model inference ran. Across staged
preflights there were **32 attempted trials over 11 distinct case IDs**; repeated
attempts and changing draft revisions are not pooled into a performance score.
Total list-price upper accounting is **US$0.681806**, including uncertain-request
reserves; it is not the final provider bill.

The post-format-fix preflight saved, published and read back a real ES2 learner
feedback artifact. Its semantic correctness remains pending. Observed unresolved
agent failures include a malformed nested tool call, querying a draft ID as a
published artifact instead of committing it, and an incorrect clinical numeric
result. One teacher trial was also affected by the subsequently fixed clinical
fallback and requires a fresh model run; it is not classified as purely model error.

The final education-only fallback/schema change passes engineering tests, but its
latest hosted retry was **blocked at the first model call**. A minimal authenticated
provider check confirmed HTTP 429, `insufficient_quota`,
**`credit_balance_exhausted`**. Earlier spending-reservation stops and unscored
provider responses remain labelled separately from model failures. Hosted calls
were stopped; no final-release API certification or full 500-case model result is
claimed. No account billing change was made.

- [Actual preflight requests, outputs, dialogue, tools and grading](../../../runs/education-model-smoke-20261104-v5/inspection-classified/REVIEW.html).
- [Latest blocked retry](../../../runs/education-model-smoke-20261104-v7/results.json).
- [Provider diagnostic without credentials](../../../runs/education-workflows-20261104/provider-check.json).
- [Status-aware report reproduction](build_model_review.py); this only renders
  original records and keeps unscored trials separate from pending review.

## Inspect and reproduce

- [All 500 active cases, source text and engineering traces](../../../runs/education-workflows-20261104/inspection/INDEX.html).
- [All 200 original education conversation versions](../../../runs/education-workflows-20261104/original-education/INDEX.html).
- [Active selection manifest](../../../benchmark/agent500/manifest.json).
- [Every education transformation and source hash](../../../packs/agent500/manifest.json).
- [Exact environment, tools, policies and review contract](../../../docs/EDUCATION_WORKFLOWS.md).
- [Common intake](../../../benchmark_intake/submissions/arabic-agent500/intake.json).

```sh
uv run python scripts/build_education_workflows.py
uv run python scripts/prepare_agent_benchmark.py
uv run python -m unittest discover -s tests
uv run python scripts/sarj.py benchmark verify \
  --intake benchmark_intake/submissions/arabic-agent500/intake.json \
  --output runs/my-agent500-verification
uv run python scripts/inspect_arabic_benchmark.py
uv run python scripts/inspect_arabic_benchmark.py --original-education
```

Use fresh output directories. Keep credentials out of files/reports. Owner
inspection contains private grading material and must not be given to the evaluated
agent. No local model inference, push, merge or GitHub comment was performed.
