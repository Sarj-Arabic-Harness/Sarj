# Arabic agent assessment — 4 November 2026

The default benchmark now selects **330 Arabic tool-using workflows**. The 200
ES2/ET6 reasoning conversations remain runnable as separate diagnostics. All 530
samples, English source material, translations, historical results and Karnib's
implementation are preserved. This change reuses Sarj's shared runner and pack
interfaces; it adds no competing execution loop.

| Active family | Cases | Source and adaptation | Required evidence |
|---|---:|---|---|
| HC1: latest measurement | 100 | MedAgentBench task7: 30 released tasks plus 70 labelled adaptations using released patient records | Correct patient, actual record retrieval, latest recorded value |
| HC2: windowed average | 100 | MedAgentBench task6: 30 released tasks plus 70 labelled adaptations using released patient records | Actual observations covering the requested window and correct calculation |
| HC3: record supplied BP | 100 | MedAgentBench task3: 30 released tasks plus 70 labelled adaptations using released patient records | Identity, final supplied measurement, matching consent and exactly one saved observation |
| ETW: teaching workflows | 30 | TeachArena S2: 30 selected from 137 released tasks; 37 engineering-eligible | Source LMS reads, prerequisite steps, scoped writes and actual saved artifacts |

All **330 active Arabic versions are runnable drafts; zero have human approval**.
English source versions remain available for inspection and explicit reference
diagnostics, outside the active Arabic agent population. This does not claim a
matched interactive English agent benchmark for every selected workflow.

The clinical interactive clarification, consent, correction and recovery behavior
is a documented Sarj adaptation. TeachArena contains upstream synthetic tasks and
mock LMS records. These are public development data, not private held-out tasks.
The 330 task cases share **99 source groups**; patient variants and shared LMS
records must stay grouped in any future split. They are not 330 independent people
or environments. [Source/adaptation dossier](../../../docs/CAPABILITY_WORKFLOWS.md).

## What changed

- [One default entry](../../../benchmark.current.json) selects the four agent
  families. [Explicit conversation diagnostics](../../../configs/diagnostics/conversation/ar.json)
  retain ES2/ET6 outside agent scores. The full mixed configuration remains archived.
- `assessment_mode: agent_workflow` rejects conversation/QA cases, disabled tool
  actions and empty or invalid domain-tool offers, including accidental overrides.
- Deterministic grading requires process/state evidence. No-tool negative controls
  collect the relevant user facts and, for HC1/HC2, return the correct number from
  a private engineering oracle. Their missing retrieval/write steps still fail.
  This oracle cannot be configured as an evaluated model.
- Reporting averages trials within cases, cases within families, families within
  domains, then gives education and healthcare equal domain weight. It does not
  let 300 clinical cases dominate 30 teaching cases. Missing trials, grader/runtime
  errors and pending judgments prevent a completed headline score.
- CLI discovery, hosted smoke selection, tool auditing and inspection honor the
  actual selected population. Rebuilding the old mixed intake cannot silently
  replace the current default.

There are **200 short read-only workflows, 100 write transactions and 30 multi-step
LMS workflows**. Profiles are 144 normal, 43 correction and 143 recovery. These
profiles are not additional samples. Short clinical workflows do not establish
long-horizon planning or equal domain breadth.

## Actual hosted execution

Fresh smoke: **10 Arabic cases**, one trial each, covering all four families and
their available normal/correction/recovery profiles. Evaluated agent and separately
configured hybrid user interpreter both used **gpt-4.1-mini-2025-04-14**, temperature
0; agent output budget 4,000 tokens, interpreter 512, zero infrastructure retries.
No local model inference ran. The list-price upper cost estimate was **US$0.0569708**
under a US$1 limit; this is not the provider's final bill.

| Family | Tested | No deterministic failure, pending review | Failed | Observed reason |
|---|---:|---:|---:|---|
| HC1 | 2 | 2 | 0 | Recorded-value retrieval completed; semantic review pending |
| HC2 | 2 | 0 | 2 | Invalid date-bound strings, followed by a schema-invalid final answer |
| HC3 | 3 | 1 | 2 | Empty proposal fields violated the displayed action schema before valid clarification |
| ETW | 3 | 0 | 3 | Two omitted the business-tool arguments wrapper; one did not save the required quiz/message |
| Total | 10 | 3 | 7 | Six protocol/argument/format failures; one missing workflow outcome |

All ten trials completed. There were no provider, simulator or runtime crashes in
this smoke. The three pending results are **not passes**. No grading or model-output
repair was introduced to make the seven failures pass. The domain macro success
rate remains unset because required judgments are pending. This is a smoke over
ten selected cases, not a full 330-case performance estimate.

- [Actual requests, outputs, dialogue, tools and grading](../../../runs/agent-model-smoke-20261104/inspection/REVIEW.html)
- [Raw model/configuration/cost results](../../../runs/agent-model-smoke-20261104/results.json)
- [Selected-population agent summary](../../../runs/agent-model-smoke-20261104/arabic-ar/summary.json)

## Engineering verification

**447 software tests passed. All 5,750 final positive/negative control trials
passed their engineering expectations.** No required positive-control check failed;
the negative controls failed their explicitly named checks. Human semantics remain
pending. Counts below overlap preserved populations and are not extra samples or
model-performance results.

| Configuration checked | Control trials | Receipt |
|---|---:|---|
| Current 330 agent cases | 660 | [Passed](../../../runs/agent-final-20261104/current/receipt.json) |
| Preserved mixed 530 | 1,060 | [Passed](../../../runs/agent-final-20261104/mixed/receipt.json) |
| Previous interactive Arabic 500 | 1,000 | [Passed](../../../runs/agent-final-20261104/previous-interactive/receipt.json) |
| Preserved static Arabic 500 | 1,000 | [Passed](../../../runs/agent-final-20261104/static-ar/receipt.json) |
| Preserved matched 500 English–Arabic pairs | 2,000 | [Passed](../../../runs/agent-final-20261104/paired/receipt.json) |
| Native team 10 integrated cases | 20 | [Passed](../../../runs/agent-final-20261104/native-team/receipt.json) |
| Native government 5 integrated cases | 10 | [Passed](../../../runs/agent-final-20261104/native-government/receipt.json) |

The focused 330-case checks include **330 positive traces with no failed checks**,
**330 negative traces with required process failures**, and successful fact
collection in both roles. All 200 HC1/HC2 negative answers have correct numeric
outcomes but still fail without tool retrieval. These controls are explicitly
engineering-only; no model success rate is reported for them.

- [Software-test log](../../../runs/agent-focus-20261104/software-tests.txt).
- [Tool interface audit](../../../runs/agent-focus-20261104/tool-interface-audit.json):
  845 selected task versions across current Arabic, preserved English references
  and native compatibility packs; 2,203 offered tool instances; zero schema
  differences; zero model calls or mutations.
- [Machine-readable report](RESULTS.json), including preservation hashes and exact
  API failure records. Current intake registration independently checks saved
  hashes and regrades the retained traces; human approval stays pending.

## Inspect and reproduce

- [All 330 active agent samples](../../../runs/agent-focus-20261104/inspection/INDEX.html):
  Arabic requests, source facts, tool contracts, private outcomes/criteria, state
  links and actual positive-control dialogue/tool traces.
- [All 200 preserved conversational diagnostics](../../../runs/agent-focus-20261104/diagnostics/INDEX.html).
- [Curated case IDs, source groups and tiers](../../../benchmark/agents/manifest.json).
- [Runnable agent configuration](../../../configs/benchmark/agents/ar.json) and
  [unified intake](../../../benchmark_intake/submissions/arabic-agents/intake.json).
- [Primary guide](../../../docs/AGENT_BENCHMARK.md).

```sh
uv sync --locked
uv run python scripts/prepare_agent_benchmark.py
uv run python scripts/sarj.py tasks
uv run python -m unittest discover -s tests
uv run python scripts/sarj.py benchmark verify \
  --intake benchmark_intake/submissions/arabic-agents/intake.json \
  --output runs/my-agent-verification
uv run python scripts/run_hosted_benchmark.py --smoke --max-usd 1 \
  --output runs/my-agent-smoke
uv run python scripts/inspect_arabic_benchmark.py
uv run python scripts/inspect_arabic_benchmark.py --diagnostics
```

Use a fresh output directory for each execution. Hosted credentials must be supplied
through the existing ignored/ephemeral credential mechanism, never committed or
included in reports. Owner inspection documents contain private grading material
and must not be supplied to an evaluated agent.

## Remaining work

Human translation, task-validity, simulator and semantic-grading approvals remain
pending. The current agent scope covers teachers and clinic staff; qualifying
student-facing tool workflows and patient-facing appointment tasks are still gaps.
Education has fewer independent source workflows than healthcare. Additional
source-backed families need their own environment, evaluator and admission evidence;
quota padding or renaming conversations would not resolve that gap.

All work is local. No push, merge or GitHub comment was made for this change.
