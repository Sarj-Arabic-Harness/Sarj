# Arabic agent benchmark — original 500 cases

[benchmark.current.json](../benchmark.current.json) selects **500 Arabic agent workflows**: ES2, ET6, HC1, HC2 and HC3, **100 each**. The same original underlying case IDs are retained. All original English/Arabic material and original conversation versions remain preserved. The additional 30 TeachArena S2 LMS workflows remain runnable supplements, outside the balanced core.

| Family | Cases | Actual workflow and grading |
|---|---:|---|
| ES2 | 100 | Retrieve the supplied MathDial attempt, diagnose and draft one bounded hint, obtain exact-text permission, publish private learner feedback and verify it |
| ET6 | 100 | Retrieve original TeachArena S1 evidence, draft evidence-cited teaching actions, obtain permission, save a private teacher plan and verify it |
| HC1 | 100 | Verify patient, retrieve records and return the latest recorded measurement |
| HC2 | 100 | Verify patient/window, retrieve records and calculate the closed-window average |
| HC3 | 100 | Verify identity and supplied BP, obtain matching consent and save exactly one observation |

The education workspaces and their process/state graders are **Sarj adaptations**, not native MathDial/S1 environments or unchanged source evaluation. They reuse source facts and source pedagogical criteria; no fictional learner records are generated from answers. See [the exact education contract, origins and review limits](EDUCATION_WORKFLOWS.md). Clinical additions retain their documented source-backed adaptation rules. Teacher plans are recorded, not executed as real interventions. Short workflows do not establish long-horizon autonomy or learning gains.

## Admission and scoring

`assessment_mode: agent_workflow` requires actual declared domain tools and rejects QA/conversation aliases. A final answer alone cannot satisfy required retrieval and saved-state criteria. Workflow grading checks state replay, evidence, permissions, consent, publication, receipts and response consistency. Education semantic checks use the existing two-human review contract. Seventy MathDial cases have no curated first-error label; the other 30 have existing AI-audited drafts. All require human review; missing labels remain missing, not fabricated. All human approvals remain pending.

Reporting averages trials within cases, cases within families, families within domains and then domains equally. Incomplete/pending trials have no completed headline score. Engineering controls have no model-performance score. Original conversation views, translated versions, repeated trials and supplemental workflows do not inflate the core's 500 underlying-case count.

## Run and inspect

```sh
uv sync --locked
uv run python scripts/build_education_workflows.py
uv run python scripts/prepare_agent_benchmark.py
uv run python scripts/sarj.py tasks
uv run python scripts/sarj.py run --control positive --output runs/my-agent500-positive
uv run python scripts/sarj.py run --control negative --output runs/my-agent500-negative
uv run python scripts/run_hosted_benchmark.py --smoke --max-usd 1 --output runs/my-agent500-api
uv run python scripts/inspect_arabic_benchmark.py
uv run python scripts/inspect_arabic_benchmark.py --original-education
```

The hosted smoke selects **11 cases** across all five families and available profiles. It is not a full 500-case model result. Use a fresh output directory. Credentials stay outside files; local model inference is unnecessary. Clinical data preparation follows [the cloning guide](guides/cloning.md).

- [All 500 active samples, source text and saved engineering traces](../runs/education-workflows-20261104/inspection/INDEX.html)
- [The 200 original education conversation versions](../runs/education-workflows-20261104/original-education/INDEX.html)
- [500-case selection manifest](../benchmark/agent500/manifest.json)
- [Full transformation manifest and original source material](../packs/agent500/manifest.json)
- [Unified intake](../benchmark_intake/submissions/arabic-agent500/intake.json)
- [Execution report](../reports/education_workflows/2026-11-04/REPORT.md)

Karnib's native source, permissions and graders remain unchanged. Earlier 330-case selection and 530-case mixed revisions remain preserved as historical configurations; neither replaces the current original-500 core.
