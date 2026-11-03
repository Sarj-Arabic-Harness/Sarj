# Source-fidelity follow-up · 2 November 2026

The follow-up corrected **219 distinct passages affecting 344 cases**, measured
against the preserved snapshot taken after the initial ES2 request correction.
The benchmark remains 500 underlying English–Arabic pairs, 100 per family.
These are **AI editorial corrections; human review remains pending**.

Corrections include mistranslated teaching actions, recursion, instructional
support withdrawal, allele frequency, measurement records, mathematical wording,
option labels, quantity grammar and borrowing terminology. Criteria were checked
against their English acceptance/rejection conditions. Two editing-rule bugs were
also fixed: repeated ordinal suffixes and a money-language replacement that had
corrupted algebraic “we obtain.” The source-absent schema-reference instruction
is removed and guarded against recurrence.

English originals, source payloads, mathematical/student errors, identifiers,
values, tool/state contracts and gold data were preserved. Changes are versioned
in [correction records](../../../translations/corrections/README.md). Original
and revised wording remain inspectable; historical editing scripts refuse replay
over the recorded revision. Human forms bind both task and policy/tool hashes.

## Inspect the actual samples

- [All 500 paired cases with current requests and grading prose](../../../runs/translation-review-20261101/INSPECTION.html)
- [Before/after translation history](../../../runs/translation-review-20261101/REVIEW.html)
- [Machine-readable delivery results](../../../runs/translation-fidelity-20261102/DELIVERY.json)
- [Exact current-task control coverage](../../../runs/translation-fidelity-20261102/current-coverage.json)
- [Preserved follow-up input snapshot](../../../runs/translation-fidelity-20261102/before-manifest.json)

## Actual verification

All 1,486 distinct translation units received structural/integrity checks;
41 bilingual clinical template groups were compared with their English source.
Source comparisons of pedagogical and scientific criteria informed the recorded
corrections. Automated checks do not establish semantic validity.

There were **1,020 Arabic engineering-control executions**, including reruns
after final wording edits. All 500 current Arabic versions have a matching
positive and negative control receipt: clinical positives pass 300 deterministic
checks, education positives retain 200 pending semantic decisions, and all 500
negative controls are rejected. These are controls, not model-performance scores.

The root software suite passed **387 tests**; the final focused editorial suite
passed **13 tests**. Environment checks passed 1,000 public-view checks, 1,000
fresh resets, 2,400 forbidden-action probes and 200 write/reset probes. Preservation
checks found no changes to 2,522 original data/native files, 504 owner-note files
or 14 separately tracked original translation/source files.

Reproduce the final integrity checks from the repository root:

```sh
uv run python scripts/sarj.py check --control positive
uv run python scripts/validate.py
uv run python scripts/build_arabic_review.py verify
uv run python -m unittest discover -s tests
```

Detailed control commands, configurations and receipts are retained under
`runs/translation-fidelity-20261102/`; current-coverage.json binds receipts to the
exact current tasks and resources. No new evaluated-model performance run was
performed in this follow-up.

## Remaining limits

A fresh independent hosted translation audit using
`gpt-4.1-mini-2025-04-14` stopped after HTTP 400. Only **78 of 1,486 units** have
recoverable receipts from that audit. The initial dispatcher had already queued
additional requests; subsequent hardening bounds dispatch and records future
error details, but was not rechecked with paid calls. The original detailed 400
response was not retained, so its precise cause is unproven. Model proposals
were not accepted blindly; unverifiable and incorrect suggestions were rejected.

Five newly settled calls have an estimated usage cost of $0.0250908. Another
87 uncertain calls retain $1.8402872 in conservative reservations. The shared
$5 ledger stands at $4.9896184 charged/reserved; reservations are not a provider
bill. No additional paid run or budget increase was made after the failed run.
See [accounting](../../../runs/translation-fidelity-20261102/budget-accounting.json)
and [finding dispositions](../../../runs/translation-fidelity-20261102/finding-dispositions.json).

One released English source case, `SARJ-ET6-TA-EI-D28`, writes
`(1.25/2*pi)^2` but gives a result corresponding to `(1.25/(2*pi))^2`.
Source/domain adjudication is pending; English and gold remain unchanged.
See [source open items](../../../runs/translation-fidelity-20261102/source-open-items.json).

There are **zero human approvals**. The full independent audit and human pair
review remain incomplete. All work stays local; nothing was pushed.
