# Arabic editorial revision · AI review, human review pending

All 500 selected cases are covered. The active Arabic pack is selected through
[the current registry](../../benchmark.current.json); English and original Arabic
source arrays/caches remain unchanged. No human reviewer or approval is invented.

| Artifact | Contents |
|---|---|
| [Current inspection](../../runs/translation-final-500-20261102/INDEX.html) | Complete current English–Arabic sample text, policies, tools, revised grading prose inline |
| [Before/after inspection](../../runs/translation-review-20261101/REVIEW.html) | Every previous/current Arabic field, source English, per-case method evidence, reasons, raw AI caveats and specific AI adjudications |
| [CHANGELOG.json](CHANGELOG.json) | Exact source/before/after text, hashes, membership, methods, corrections and receipt references |
| [translation_origins.json](translation_origins.json) | Previous method evidence per case and field; unknown models stay unknown |
| [manifest.json](manifest.json) | Active task/asset hashes and revision attribution |
| [units.before.json](units.before.json) | Deduplicated original English and previous Arabic with all field memberships |
| [ai-review.json](ai-review.json) | Accepted AI proposals and separately logged Codex AI edits, with historical proposal notes |
| [fidelity-audit.json](fidelity-audit.json) | Automated AI objections plus explicit Codex AI adjudications, including false objections to intentional source errors |
| [Report](../../reports/translation/2026-11-01/REPORT.md) | Scope, changes, prior methods, actual verification and remaining human work |

Raw API receipts, rejected/superseded proposals, exact original snapshots,
engineering runs and 500 new blank human forms are in the ignored
`runs/translation-review-20261101/`. Original 504 owner-note files stay untouched.
New blank forms are rebound only after preserving their old empty versions;
forms containing human notes are never overwritten.

Hosted preparation used pinned `gpt-4.1-mini-2025-04-14`; Codex corrections and
adjudications are labelled separately. Codex’s exact model ID was not
recorded and is not guessed. No local model server ran. AI preparation is not
model-performance measurement or independent human semantic approval.

The checker preserves numerical values and source errors, tool/schema/permission
contracts and executable Python tokens. Specific Arabic ordinal/dual/display
normalizations and translated code comments have exact-text equivalence notes;
these are AI findings, not human sign-off. Historical AI proposal uncertainties
remain visible even when they describe masking limitations or source-task
interpretation rather than a real missing input.

Original Arabic annotations inside private gold evidence remain historical;
active Arabic grading prose is shown separately as revised checks. Archived and
unselected imports are outside this review. Human pair and domain-validity
reviews remain pending for all 500 cases.

```sh
uv run python scripts/build_arabic_review.py verify
uv run python scripts/benchmark_inventory.py --render
```

Rendering materializes the versioned revision without changing original data.
Hosted drafting/audit scripts are preparation utilities and need an authorized
external credential and the existing bounded ledger.

## 2 November source-fidelity follow-up

[Dated correction records](../corrections/README.md) retain exact before/after
text for the follow-up. Original English, prior Arabic and prior reports remain
preserved. [The follow-up report](../../reports/translation/2026-11-02/REPORT.md)
distinguishes complete structural checks, targeted source comparisons and the
incomplete secondary hosted audit; it does not claim a perfect semantic review.
Current grading prose is now directly paired in the inspection; original private
Arabic gold annotations are clearly labelled historical.

Historical drafting/repair/finalizer scripts are locked once versioned corrections
exist. Materialize the current accepted AI edits with `build_arabic_review.py`;
replaying earlier bulk editing rules must not silently undo a later correction.
Blank human forms now bind hashes of the actual EN/AR policies and tool text as
well as task JSON. Older empty forms are archived, and human notes are protected.

## Current final inspection and coverage

[Final English–Arabic text](../../runs/translation-final-500-20261102/INDEX.html) shows all 500 current pairs without superseded drafts. Rebuild it with `uv run python scripts/benchmark_inventory.py --render`. [semantic-coverage.json](semantic-coverage.json) retains the full 500-case AI semantic comparison and exact current text hashes. The [full source comparison](../corrections/2026-11-02-full-500-semantic.json) corrected 299 distinct units affecting 444 cases; 56 cases needed no edits in that pass. The [3 November follow-up](../corrections/2026-11-03-followup.json) corrected four wording/agreement issues and verified all pairs mechanically; it was a targeted semantic pass, not a second independent full reading. Human approval remains pending.

The revised quality rubric is a versioned translation asset. The original baseline rubric remains unchanged so historical 150-case checks stay reproducible. All current Arabic tasks explicitly reference the revised asset.
