# 100-per-family expansion — 31 October 2026

**500 underlying cases / 500 English–Arabic pairs / 1,000 language versions.**
Each family retains 30 original cases and adds 70. The cohort is a runnable public
development draft. Arabic equivalence and domain validity have zero human approvals.
Work remains local; Karnib's native source, the original 150 cases, English imports
and existing owner notes are preserved. All 607 protected original files match.

## Population and source fidelity

| Family | Source available | Selected | English runnable | Arabic drafted / runnable / reviewed | Added material |
| --- | --- | ---: | ---: | ---: | --- |
| ES2 | 2,262 MathDial dialogues / 1,035 qids; 882 eligible additional qids | 100 | 100 | 100 / 100 / 0 | 70 distinct released problems, checked against original GSM8K arithmetic |
| ET6 | 117 TeachArena S1 records; 81 eligible additions beyond the baseline | 100 | 100 | 100 / 100 / 0 | 70 released packaged-evidence judgment records |
| HC1 | 30 native task7 cases; 13,598 eligible historical anchor candidates | 100 | 100 | 100 / 100 / 0 | 70 real-record cutoff adaptations |
| HC2 | 30 native task6 cases; 12,169 eligible historical anchor candidates | 100 | 100 | 100 / 100 / 0 | 70 real-record 24-hour averaging adaptations |
| HC3 | 30 native task3 cases; 480 eligible held-out BP anchor candidates | 100 | 100 | 100 / 100 / 0 | 70 real-source BP reconstruction adaptations |

Clinical anchors can overlap and are not independent patients or additional
released benchmark tasks. The clinical families contain 92, 86 and 98 patient
groups respectively, with 98 shared across the cohort. Split components keep
related patients/problems together. MathDial has 100 distinct question texts;
no teacher pair exceeds the declared 0.88 five-token shingle threshold. These
checks do not certify semantic independence. No new synthetic scenarios,
paraphrases or patient renamings fill the quotas.

The original clinical tasks retain their native source verifiers plus Sarj's
stricter state/process checks. The 210 additions use actual source observations,
Sarj deterministic graders and the existing scoped FHIR snapshot bridge;
unchanged native leaderboard equivalence is not claimed. New HC1 states have
competing readings. Every new HC2 window has at least two different values at
two different times. HC3 uses 69 distinct supplied BP values across its 70
additions, withholds the original measurement, preserves missing units and
projects it into the advertised final-POST contract. No EHR is invented from an
answer key. Patient-facing appointment coverage remains a gap.

MathDial uses Sarj's bounded-hint wrapper, not the original interactive metric;
new first-error gold labels are not invented. TeachArena retains source semantic
assertions, with Sarj's independent human-review contract replacing automated
source judging. ET6 is explicitly broader than next-action choice: it also covers
instructional diagnosis and feedback judgment, including nine MathDial-style
teacher-diagnosis records. MathDial has upstream LLM students; TeachArena includes synthetic
pedagogical evidence. Clinical measurements come from deidentified/time-jittered
STARR records with upstream synthetic demographics.

Primary artifacts: [MathDial](https://github.com/eth-nlped/mathdial) at
`b06c020a0a1f57a87577fec33e657b63e7eb476e`,
[TeachArena](https://huggingface.co/datasets/CinderD/TeachArena) at
`d9a673dc7c32d45df6c08a05e70d276da9e8a164`,
[MedAgentBench](https://github.com/stanfordmlgroup/MedAgentBench) at
`99260117137b09f04837a8c18d18a1107efa55ae`, and
[GSM8K](https://github.com/openai/grade-school-math) at
`3101c7d5072418e28b9008a6636bde82a006892c`.
The pinned clinical image, artifact-specific terms, original payloads, native IDs,
hashes and transformations are in the [manifest](../../../expansion/100/manifest.json)
and source-cache manifest. Original clinical data stays private; code licenses do
not establish blanket EHR redistribution rights.

## Actual verification

- **369 software tests passed.** All final 2,000 control snapshots match the final
  cohort. Per family: 200 positive versions and 200 negative versions were run.
  HC1/HC2/HC3 each passed all 200 positives; ES2/ET6 each delivered all 200 protocol
  positives with semantic review pending. All 1,000 negatives were rejected.
  There were zero infrastructure or evaluator errors in these controls.
- **1,000 public-view checks, 1,000 fresh resets, 2,400 nonmutating denial probes
  and 200 committed-write/reset probes passed.** No private evaluation fields
  entered the evaluated-agent views. Final source/data hashes still agree.
- **Hosted model:** `gpt-4.1-mini-2025-04-14`, temperature 0, native function actions,
  4,000 output-token limit, no infrastructure retries, one new case per family per
  language: **5 pairs / 10 versions**. HC1 and HC3 passed in both languages.
  HC2 English returned 146.625 instead of 148.375 after receiving the required
  readings. HC2 Arabic calculated 148.375 correctly but returned prose without the
  required final function action. These are model arithmetic/protocol failures;
  no observed harness, simulator, translation or grader defect explains them.
  Four education responses remain pending semantic review. This smoke is not a
  full 1,000-version model run or a representative performance estimate.

The four constant-value HC2 additions found in the final audit were replaced
before final verification. Earlier selections/controls and excluded notes remain
preserved. All 10 hosted-smoke task snapshots are byte-canonically unchanged by
that refinement. Final control runs use `controls-final-*`; initial runs remain
historical evidence.

The 746 new education translation units were machine drafted: 736 whole units and
10 units assembled from prose spans around immutable literals. Seven Python
comments were translated separately with executable-token parity. Four automated
editorial repairs and exact hashes are retained; these are not human approvals.
Source/student errors are preserved. Pair state, permissions, budgets and outcomes
are equivalent; terminology, Arabic fluency and semantic criteria still need review.

New translation preparation plus model smoke used a conservative **$0.8873**,
including an uncertain translation reservation. The smoke alone used about
**$0.0146**. The shared historical ledger is **$1.6702 / $5**. These are uncached
list-price accounting estimates, not the provider invoice. No local inference ran.

## Inspect and reproduce

- [Every actual English–Arabic sample, inline](../../../runs/expansion-100-20261031/inspection/INSPECTION.html)
- [The 10 actual model outputs and private outcomes](../../../runs/expansion-100-20261031/MODEL_SMOKE.html)
- [Case catalog](../../../expansion/100/catalog.json), [source/translation guide and commands](../../../expansion/100/README.md)
- [Exact verification receipt](../../../runs/expansion-100-20261031/verification-final.json), [software log](../../../runs/expansion-100-20261031/software-tests-final.log), [aggregate results](results.json)

The inspection contains all 1,000 requests, policies and tool descriptions, with
private source/outcome panels and initial-state links for every case. There are
350 new unfilled pair-review forms; the original 150 owner forms are untouched.
Human bilingual, pedagogical and clinical validation remains the release blocker.
The five families measure bounded reasoning and narrow EHR workflows, not broad
conversation or general agentic planning. Nothing was pushed or merged.
