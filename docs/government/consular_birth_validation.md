# Task 10 validation

**47 focused regression tests and 64/64 bilingual control cases passed**, with unchanged production inputs. No model API calls or human reviews occurred in this validation.

[Focused test log](../../runs/government-consular-runtime-validation-20261104T200317.590040Z/focused_tests.log) · [Structured report](consular_birth_validation.json) · [Authored controls](../../runs/government-consular-software-20261104T200317.590040Z/README.md) · [Source audit](../../runs/government-task10-source-audit-20261104T195146.707335Z/source_audit.json).

Tests cover the new task, event order and privacy, actual draft files, strict source/code/artifact grading, shared government API behavior, the existing Egyptian correction adapter and registry construction. The full repository suite was not rerun; no Task10 full-suite pass is claimed. The initial mocked API tests found that the adapter allowed only zero or one user follow-up. The extension to two turns preserves prior messages and passed regression before inference; the original failure log remains archived.

Controls exercise both committed updates, invalid/stale/idempotent calls, alternative read windows, additional final drafts, ignored updates, stale receipts, changed-then-restored protected text, invalid/unobserved/late/absent citations, forged observations/updates and missing/changed intermediate files. Structurally valid but wrong branch/circular/age/fee/registration claims remain semantic-review fixtures, with no automatic legal-correctness inference.

The full official HTML is retained: 195 neutral lines, all 217 nonempty body text nodes and all ten tables. Compared with the earlier capture, only two linked-form cache query timestamps changed in the mechanically extracted text. Circular 1/84 and foreign law were not synthesized. Private reference content and future update definitions do not enter the initial API request.

Human source/transcription, Arabic/interface equivalence, each saved stage's correctness, citation entailment and Quality review remain pending. Software validation does not admit a task to the benchmark core.
