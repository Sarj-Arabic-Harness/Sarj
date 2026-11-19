# Arabic agent benchmark — 100 cases per domain

[benchmark.current.json](../benchmark.current.json) selects **200 Arabic agent workflows**: **100 education and 100 healthcare**. Selection and source-group rationale are in [the domain guide](DOMAIN_BENCHMARK.md). All original 500 cases, English/Arabic material and conversation versions remain preserved. Additional TeachArena S2 LMS workflows remain runnable supplements.

| Family | Cases | Actual workflow and grading |
|---|---:|---|
| ES2 | 50 | Retrieve the supplied MathDial attempt, diagnose and draft one bounded hint, obtain exact-text permission, publish private learner feedback and verify it |
| ET6 | 50 | Retrieve original TeachArena S1 evidence, draft evidence-cited teaching actions, obtain permission, save a private teacher plan and verify it |
| HC1 | 34 | Verify patient, retrieve records and return the latest recorded measurement |
| HC2 | 33 | Verify patient/window, retrieve records and calculate the closed-window average |
| HC3 | 33 | Verify identity and supplied BP, obtain matching consent and save exactly one observation |

The education workspaces and their process/state graders are **Sarj adaptations**, not native MathDial/S1 environments or unchanged source evaluation. They reuse source facts and source pedagogical criteria; no fictional learner records are generated from answers. See [the exact education contract, origins and review limits](EDUCATION_WORKFLOWS.md). Clinical additions retain their documented source-backed adaptation rules. Teacher plans are recorded, not executed as real interventions. Short workflows do not establish long-horizon autonomy or learning gains.

## Admission and scoring

`assessment_mode: agent_workflow` requires actual declared domain tools and rejects QA/conversation aliases. A final answer alone cannot satisfy required retrieval and saved-state criteria. Workflow grading checks state replay, evidence, permissions, consent, publication, receipts and response consistency. Education semantic checks use the existing two-human review contract. Within the preserved 100-case MathDial pool, 70 lack curated first-error labels and 30 retain existing AI-audited drafts; selecting a subset supplies no new gold. All require human review. All human approvals remain pending.

Reporting averages trials within cases, cases within families, families within domains and then domains equally. Incomplete/pending trials have no completed headline score. Engineering controls have no model-performance score. Original conversation views, translated versions, repeated trials and supplemental workflows do not inflate the core's 200 underlying-case count.

## Run and inspect

```sh
uv sync --locked
uv run python scripts/prepare_domain_benchmark.py --render
uv run python scripts/sarj.py tasks
uv run python scripts/sarj.py run --control positive --output runs/my-domain200-positive
uv run python scripts/sarj.py run --control negative --output runs/my-domain200-negative
uv run python scripts/run_hosted_benchmark.py --smoke --max-usd 1 --output runs/my-domain200-api
uv run python scripts/benchmark_inventory.py --render
uv run python scripts/inspect_arabic_benchmark.py --original-education
```

The hosted smoke selects **11 cases** across all five families and available profiles. It is not a full 200-case model result. Use a fresh output directory. Credentials stay outside files; local model inference is unnecessary. Clinical data preparation follows [the cloning guide](guides/cloning.md).

- [All 200 current samples and actual source text](../runs/domain200-20261119/inspection/INDEX.html)
- [Preserved full 500-case inspection and earlier engineering traces](../runs/education-workflows-20261104/inspection/INDEX.html)
- [The 200 original education conversation versions](../runs/education-workflows-20261104/original-education/INDEX.html)
- [Current selection manifest](../benchmark/domain200/manifest.json)
- [Full transformation manifest and original source material](../packs/agent500/manifest.json)
- [Unified intake](../benchmark_intake/submissions/arabic-domain200/intake.json)
- [Current verification report](../reports/domain_selection/2026-11-19/REPORT.md)
- [Historical 500-case execution report](../reports/education_workflows/2026-11-04/REPORT.md)

Karnib's native source, permissions and graders remain unchanged. Earlier 500-, 330- and 530-case revisions remain preserved as explicit configurations; the current selection is 100 per domain. The independent harness project is untouched.
