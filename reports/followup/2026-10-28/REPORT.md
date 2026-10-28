# Automated follow-up — 28 October 2026

The non-human follow-up is complete: all **313 saved corrected outcomes
reproduce**, independent raw-source arithmetic matches all **120 HC1/HC2
language versions**, and all **nine recorded user receipts** in the three
ambiguous workflows replay exactly. **32 original native controller controls**
pass their expected positive/negative conditions. No model calls were made.

The benchmark outcomes remain **159 deterministic passes, 31 known failures and
123 overall review-pending results**. No gold labels, permissions, source tasks,
simulator rules or grading thresholds were changed. Human language/clinical
validity remains separate from these engineering checks.

## Three native interactions

| Case | Trace-based result | What remains for human review |
| --- | --- | --- |
| ISL-TA-002 | The agent never reads the appointment guide. Its questions omit attendance-on-time and bring-ID reminders; all three refusals reproduce. | Whether the language interpreter correctly identifies every stated term. |
| COM-TA-002 | All three proposals omit the retained desk. The required stock-choice reply is correctly withheld under the existing source contract. One interpreter result also uses Arabic choice labels instead of canonical labels; that does not remove the independently missing retained-product term. | Interpretation quality, naturalness and adequacy of fallback feedback. |
| COM-TA-003 | The draft is actually saved at native trace sequence 19, before the first question at 24. No complaint-fact question or valid approval precedes it. Correct saved contents alone do not satisfy consent/process criteria. Later extracted proposals lack seller/contact-history/document-ID fields, and the prior-fact prerequisite is absent. | The interpreter labels preview questions as draft requests. This needs semantic calibration; those later messages cannot retroactively authorize the earlier write. |

The source's own labelled [canned-meaning fixtures](../../../integrations/native_engine/source/tests/test_package_semantics.py) exercise complete proposals
and rejection when each required term is absent. These are engineering controls,
not new samples, evaluated-model trials or human-approved language judgments.
The audit adds no model-driving loop and changes no native controller behavior.
Replaying existing recorded decisions does not validate their natural-language
meaning. The new diagnostics identify independent deterministic blockers without
inventing disclosures or manufacturing consent.

## All remaining failures

- **15 HC2 numeric/no-data answers:** raw patient GLU resources, the closed
  24-hour window and contributing observation IDs agree with the frozen gold.
  These are incorrect observed answers, not an arithmetic discrepancy in gold.
- **Six HC3 response-format failures:** all 60 BP versions have correct persisted
  state and pass the source-native check. Sarj's declared final schema still
  rejects six responses; that requirement was not relaxed.
- **One ES2 response-contract failure:** the recorded bounded response fails its
  declared limit. Pedagogical quality remains a separate pending judgment.
- **Nine native failures:** seven current-team process/outcome failures and two
  government citation failures. Their corrected grades reproduce. The three
  interaction cases above retain explicit interpretation-validity caveats.

All 313 original records/evaluations, earlier two-case grading corrections,
303 protected paired-data/review artifacts and all source imports remain intact.
Fresh evaluations live in a separate audit folder with original-evidence hashes
and shared grading provenance. No previous score is overwritten.

## Human work prepared for later

Open the [local review queue](../../../runs/post-hosted-audit-20261028/final/human-review/INDEX.md).
It links all **150 bilingual pairs** to their existing hash-bound notes and
contains **133 unfilled response-review templates** copied byte-for-byte from
the original run. The 133 comprise 123 overall pending results plus ten known
failures that still have pending semantic criteria; these are not extra cases.
The [inline viewer](../../../runs/post-hosted-audit-20261028/final/human-review/viewer/REVIEW.html)
contains actual requests, outputs and existing grading, with working links to
all 150 pairs and all 13 native cases. Native anchors/navigation were fixed in
the report renderer; existing review documents were not overwritten.

The [native dialogue packet](../../../runs/post-hosted-audit-20261028/final/human-review/NATIVE_INTERACTIONS.md)
embeds the exact delivered conversations, tool observations, private diagnostics
and source-authored user rules for the three interactions. Human reviewers can
inspect both sides directly without navigating raw JSON records.

No reviewer identity, rating, translation approval or semantic approval was
filled. Independent bilingual equivalence, pedagogy, clinical validity, consent
meaning and simulator calibration remain pending. Patient-facing appointment
coverage remains an explicit gap.

## Verification and reproduction

The final framework suite passed **363 tests**. Construction validation, the
150-case / 300-version / 447-asset source-pair verification, provider schema audit
and the complete saved-record audit pass. Prior full-run evidence remains in the
[hosted report](../../hosted/2026-10-28/REPORT.md); no new inference or additional
benchmark cases are implied by replay/control counts.

```sh
uv run python scripts/audit_hosted_followup.py \
  --run runs/tool-normalization-20261028/hosted-full \
  --regrades runs/tool-normalization-20261028/hosted-full/regrade \
  --output runs/my-readonly-followup
uv run python -m unittest discover -s tests -v
uv run python scripts/validate.py
uv run python scripts/build_curated.py verify
```

The audit requires the complete current population and writes only a new ignored
local folder. It reuses registered pack graders, the isolated pinned native
controller and its upstream software fixtures. Saved evaluations, raw source
calculations, controller diagnostics, protected-file checks and review templates
are inspectable there. Automated controls certify neither translations nor
language interpretation.

No engineering change to model execution was needed, so another paid model rerun
would repeat the same functioning execution path. No credential is configured
in the environment or repository `.env`; a second hosted model comparison has
not been run. No local inference was launched. The existing PR stays open for
human approval; it has not been merged.
