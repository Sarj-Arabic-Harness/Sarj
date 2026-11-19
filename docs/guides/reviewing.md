# Human review

The [active sample inspection](../../runs/domain200-20261119/inspection/INDEX.html) contains all 200 selected Arabic cases, with actual source/student text, policies/tools, private simulator facts and grading criteria/outcomes. The [full 500-case inspection and earlier engineering dialogues](../../runs/education-workflows-20261104/inspection/INDEX.html) remain preserved. No text or human approval is changed by subsampling. Interaction-wrapper/simulator review is pending; earlier source-pair review does not approve the workflow. The [preserved bilingual review view](../../runs/translation-final-500-20261102/INDEX.html) remains available; English is outside active evaluation. Structural checks and successful execution approve no meaning.

- The original 150 forms remain in `curated/reviews/`, untouched.
- The 350 added forms are in `runs/expansion-100-20261031/inspection/reviews/`.
- Excluded draft notes remain separately preserved under `reviews-excluded/`.
- Executed responses use each run's `record.json`, `evaluation.json` and
  `review_template.json`; response grading is separate from pair equivalence.

Record terminology, mathematical/clinical meaning, factual values, instructions,
permission boundaries and equivalent success criteria. Do not manufacture reviewer
identities or approvals. Original notes remain authoritative; inspect before editing.
[Earlier 330-selection model evidence](../../reports/agents/2026-11-04/REPORT.md) covers ten distinct Arabic cases in ten API trials. [Historical education-workflow execution](../../reports/education_workflows/2026-11-04/REPORT.md) reports the full 500-case revision separately. Neither becomes a model result on the current 200-case selection. Earlier smoke/model outputs remain preserved. New LMS draft translations, source content and simulator semantics require human validation.

Use `scripts/sarj.py grade --record PATH --reviews PATH --output NEW_PATH`.
For English records pass `--config configs/benchmark/en.json`; for other backends
select their exact config. Grading loads no evaluated agent. Follow the generated
review contract: curated/local semantic criteria require independent human reviews;
native packs retain their source contracts. Cite actual trace indices and preserve
previous grades. Never replay an uncertain committed write to reconstruct evidence.

Simulator facts/transitions and interpreter behavior require separate validation.
The [reports](../../reports/README.md) distinguish measured model failures,
engineering issues and pending human decisions. Public development tasks are not
a private held-out benchmark, and fixtures establish no learning gains.

## Arabic revision of 1 November 2026

[Exact before/after text](../../runs/translation-review-20261101/REVIEW.html) records
English source, previous Arabic, prior recorded method, AI corrections, receipt
references, uncertainties and specific AI adjudications. All fixes are AI editorial
work; zero completed human reviews are claimed. The automated auditor's original
objections remain visible even when Codex rejects them as corrections to intentionally
wrong student work.

The original 500 owner forms above stay untouched. Revised text has **new blank
hash-bound forms** in `runs/translation-review-20261101/human-review/`; these are
for human pair review, not semantic scoring of model responses. Historical Arabic
annotations inside preserved private gold evidence are not revised active prompts
or new approvals. The active Arabic grading prose is shown separately.

## 2 November: ES2 request correction

The [dated correction](../../translations/corrections/2026-11-02-es2-request.json)
replaces the awkward programming-object wording with «بنية بيانات» and removes
the schema-reference clause introduced by the previous AI edit. All 100 ES2
Arabic requests are updated. Previous wording stays in the history; schema keys,
English, state and grading contracts are unchanged. Human review stays pending.

The [2 November follow-up](../../reports/translation/2026-11-02/REPORT.md) records
additional corrections and a secondary-audit limitation. Current human forms also
bind policy/tool content hashes; current grading prose is paired directly in the
inspection, while original private gold annotations stay labelled historical.

The [200 original education conversation versions](../../runs/education-workflows-20261104/original-education/INDEX.html) are preserved for comparison; 100 of those underlying identities are selected as current workflows. Model benchmark scores require complete reviewed outcomes; known failures and pending cases are reported separately.
