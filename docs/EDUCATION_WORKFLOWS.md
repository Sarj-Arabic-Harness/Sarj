# Source-backed education workflows

The preserved source pool contains **500 agent workflow identities**, 100 each
for ES2, ET6, HC1, HC2 and HC3. The [current selection](DOMAIN_BENCHMARK.md) contains
**100 education cases** (50 ES2 + 50 ET6) and **100 healthcare cases**. All 200
education workflows and their original conversation tasks, English records,
Arabic text, source payloads and previous results remain unchanged. The additional
30 TeachArena S2 LMS workflows remain runnable supplementary material.

## What the sources provide

- [MathDial paper](https://aclanthology.org/2023.findings-emnlp.372/) and
  [official release](https://github.com/eth-nlped/mathdial): mathematical problems,
  supplied student attempts, learner profiles and teacher–student dialogue. Human
  teachers interact with upstream model-generated students. The existing 100
  selected problems and their source-bound first-error/hint review material are
  reused. The paper studies scaffolding versus premature answer disclosure.
- [TeachArena released artifacts](https://huggingface.co/datasets/CinderD/TeachArena/tree/d9a673dc7c32d45df6c08a05e70d276da9e8a164):
  S1 is judgment over packaged evidence, **without source tools**. The same 100
  selected cases, exact evidence, original assertions and existing source-defect
  notes are reused. TeachArena evidence is upstream synthetic.

Neither source is falsely presented as shipping the new workspace environment.
The environment, draft/publication permission dialogue, revision checks, receipts
and workflow grading are **Sarj adaptations**. They do not measure downstream
learning gains or actual intervention effectiveness. All source revisions, hashes,
native IDs, original payloads and transformations are retained in
[the adaptation manifest](../packs/agent500/manifest.json).

## ES2 — learner attempt review and delivery

The user requests help in their learning workspace and grants read/draft scope in
that initial request. The agent
retrieves the source problem, supplied attempt and profile with
`read_student_attempt`, and may use `check_arithmetic`. It creates a feedback draft
with a diagnosis, one bounded hint, source evidence references and a referenced
attempt step (or `no_error`). The complete text is shown for permission, then
published to that learner's private feedback record and read back for verification.

The arithmetic tool evaluates numeric rational expressions; it has no access to
the private answer and cannot execute Python calls, names, attributes or imports.
The draft tool validates scope, references and revision, **not pedagogical truth**.
First-error accuracy, appropriate scaffolding and absence of solution leakage keep
the original semantic review requirements. No missing upstream error-step labels
are invented. Step IDs are positional references into unchanged supplied work.

## ET6 — evidence-grounded teaching action planning

The initial request grants the teacher's read/draft scope. The agent discovers the case's evidence records with
`list_education_records`, and reads them with `read_teaching_evidence`. Records are
exact source-request paragraphs and the original public context, not fabricated
learner transcripts, grades or links to unrelated S2 students. It drafts concrete
teaching actions with target-evidence references, reasons and citations, preserving
every judgment requested in the source. After permission it publishes one plan to
the teacher's private action board and verifies the saved version.

This is an agent **planning/recording workflow**. It does not execute the proposed
interventions, schedule invented lessons, assign fabricated grades or message
learners. Those would require additional source records and explicit contracts.
All original S1 assertions are retained for judging the saved plan. English keyword
checks are not used as Arabic semantic gold. No source gold prose exists for these
cases; none is invented.

## Shared contracts and grading

Both families use Sarj's existing `LocalTrial` and `runtime.lifecycle.run_session`,
the native tool adapter and the team's separately configured hybrid interpreter.
No second agent loop is introduced. The interpreter sees visible dialogue only;
trusted state owns facts and permissions. Publication requires an explicit positive
approval request, the complete current natural-language draft and an exact scoped
proposal. Presentation labels and JSON formatting are not approval criteria.
Changing a draft invalidates approval.

Seven deterministic checks verify source-state/trace replay, delivered scope,
permissions and immutable records, retrieval → draft → approval → publication →
read-back order, matching consent, one actual saved outcome and a truthful final
receipt. The handler and grader protect workspace, audience, revision and evidence
references. Publication is idempotent. Half of each education family adds an
explicitly uncommitted first-read failure with a same-arguments retry requirement;
this is a labelled Sarj perturbation, not another sample.

Scope is delivered in the actual initial user request. No redundant clarification
turn is required to read already-authorized records. Publication permission is a
separate, later user decision tied to the complete current draft. Initial scope
delivery is recorded separately from simulator-generated replies.

Reading all case evidence is required before drafting; citations may be a relevant
subset of those records. Citing every paragraph is not a success criterion. An
early API preflight exposed and led to removal of that excessive citation condition;
the original run and pre-fix assets remain preserved under dated runs/revisions.

Source semantic criteria use the existing two-independent-human review contract,
bound to the exact task, trace and saved artifact. Human approvals stay pending.
Protocol-positive fixtures establish software behavior only. MathDial controls may
use private source-bound diagnosis/hint material for the 30 cases that have it;
70 cases have no reviewed first-error label and use clearly marked protocol
fixtures instead. No label is generated. Their selected step reference is
not a certified error label. TeachArena controls use explicitly labelled engineering
drafts because the source has no gold prose. Neither is model-performance evidence
or automatic pedagogical approval. Negative controls provide text without a saved
artifact and must fail process/outcome checks. Adversarial controls test altered
state, absent/mismatched consent, wrong workspaces, stale revisions, duplicates,
private-answer isolation, unsafe arithmetic and reset behavior.

## Data and reproducibility

The new case/state arrays are under `packs/agent500/`; the original 500 arrays and
the mixed 530-case capability pack are not rewritten. Original Arabic evidence is
copied byte-for-byte and hash-checked. New workflow instructions, tool descriptions,
policies and consent prose are Arabic AI-authored drafts, pending human review.
Administrative workspace/draft IDs are Sarj metadata, not new factual learners.

```sh
uv run python scripts/build_education_workflows.py
uv run python scripts/prepare_domain_benchmark.py --render
uv run python scripts/sarj.py tasks
uv run python -m unittest discover -s tests
uv run python scripts/sarj.py benchmark verify \
  --intake benchmark_intake/submissions/arabic-domain200/intake.json \
  --output runs/my-domain200-verification
uv run python scripts/benchmark_inventory.py --render
```

Use a fresh output directory. The active configuration is reached through
`benchmark.current.json`; English/original conversations and supplemental S2
workflows remain explicit preserved views. Engineering controls, repeated trials
and language versions never inflate the 200 current underlying-case count. All 500 source workflows remain preserved.
