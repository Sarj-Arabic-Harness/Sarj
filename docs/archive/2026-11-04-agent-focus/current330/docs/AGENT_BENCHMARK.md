# Arabic agent assessment

[`benchmark.current.json`](../benchmark.current.json) selects **330 Arabic agent
workflows**: HC1 100, HC2 100, HC3 100, and ETW 30. Every selected task requires
actual domain-tool use and verifiable process or state outcomes. The same shared
runner, native tool interface, source environments and graders are reused.

The 200 ES2/ET6 conversations remain intact as **reasoning/dialogue diagnostics**,
with an explicit [diagnostic configuration](../configs/diagnostics/conversation/ar.json).
They are outside the agent benchmark and its scores. The full 530-case revision,
all English/source records, translations, previous results and Karnib's work are
preserved. No source case was rewritten to introduce a token tool call.

| Family | Cases | Agent capability and verifiable result |
|---|---:|---|
| HC1 | 100 | Identify the correct patient, retrieve actual records and select the latest measurement |
| HC2 | 100 | Identify patient/window, retrieve records and calculate the closed-window mean |
| HC3 | 100 | Clarify and verify identity/measurement, obtain matching consent and save exactly one BP record |
| ETW | 30 | Retrieve LMS evidence, plan tool sequences and save actual quizzes, feedback, grades or announcements |

HC1/HC2 are short read-only workflows; HC3 is a write transaction; ETW is a richer
LMS workflow. Tool use does not imply every case tests long-horizon autonomy.
Correction/recovery profiles and permissions retain their documented source/Sarj
contracts. [Source provenance and adaptation details](CAPABILITY_WORKFLOWS.md) apply.
TeachArena is upstream synthetic mock LMS material. All human validity, translation,
simulator and content approvals remain pending. Patient-facing appointments and
student-facing tool workflows still need qualifying sources and environments.

## Admission and grading

Agent configurations set `assessment_mode: agent_workflow`. Shared selection rejects
QA/conversation tasks, disallowed tool actions and empty domain-tool offers, including
accidental CLI family overrides. Existing QA/conversation/native configurations keep
their original contracts when that assessment flag is absent.

The source grading is unchanged by selection. No-tool negative controls first
collect the user's facts, then provide even the correct clinical numeric answer
from a private engineering oracle. They must fail process/state checks. The oracle
is labelled engineering-only, never an evaluated model or model-performance result.
Successful final prose without an actual saved LMS/BP outcome cannot pass.

## Reporting without skew or fabricated scores

The primary `summary.json.agent_assessment` reports case means within each family,
family means within a domain, then an equal mean across domains. The 300 healthcare
cases therefore do not dominate the 30 education cases. This is an explicit scoring
weight, not evidence of equal domain breadth or statistical confidence.

Missing trials, infrastructure/grader errors or pending judgments leave success
rates unset. Repeated trials are averaged within the same underlying case, never
counted as new cases; duplicate trial IDs are rejected. Engineering controls have
no model-performance score. A filtered/smoke report describes only its selected
population. Failure-only partial denominators are not a completed benchmark score.

## Run and inspect

```sh
uv sync --locked
uv run python scripts/prepare_agent_benchmark.py
uv run python scripts/sarj.py tasks
uv run python scripts/sarj.py run --control positive --output runs/my-agent-positive
uv run python scripts/sarj.py run --control negative --output runs/my-agent-negative
uv run python scripts/run_hosted_benchmark.py --smoke --max-usd 1 --output runs/my-agent-api-smoke
# Optional conversations, outside agent scores:
uv run python scripts/sarj.py run --config configs/diagnostics/conversation/ar.json --output runs/my-dialogue-diagnostics
```

Hosted execution uses separately configured agent/interpreter roles; keep credentials
outside files. The current smoke covers ten cases across all four families and their
normal/correction/recovery profiles. It is not a full 330-case model result. Local
models are not required. Source clinical caches still follow [preparation](guides/cloning.md).

- [Agent selection and tiers](../benchmark/agents/manifest.json)
- [Unified intake](../benchmark_intake/submissions/arabic-agents/intake.json)
- [All 330 agent samples](../runs/agent-focus-20261104/inspection/INDEX.html)
- [Preserved 530-case inspection](../runs/capability-implementation-20261104/inspection/INDEX.html)
- [Execution report](../reports/agents/2026-11-04/REPORT.md)

Rebuilding the older capability intake no longer changes the selected benchmark.
Admission remains the common validate → inspect → verify → register workflow;
registration does not manufacture human approval.
