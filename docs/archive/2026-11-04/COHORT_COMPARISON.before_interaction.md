# Ali's education/healthcare cohort versus Karnib's Islamic/commercial cohort

Scope: the local integrated source pinned in [the native manifest](../integrations/native_engine/manifest.json), checked 4 November 2026. Government work is separate. Counts below describe different task designs; they are not comparable model scores.

| Aspect | Ali's cohort | Karnib's cohort |
| --- | --- | --- |
| Population | 500 active Arabic cases: 100 each ES2, ET6, HC1, HC2, HC3 | 200 authored Arabic tasks: 100 Islamic, 100 commercial; 10 currently runtime-integrated |
| Task design | Five narrow families: mathematical diagnosis/hint, pedagogical judgment, latest glucose, 24-hour glucose mean, BP write | Broader grounded inquiries and transactions: 100 per track in the authored inventory; clarification, consent, multiple tools, state tracking and recovery feature across packages |
| Actual execution | ES2/ET6: 200 supplied-evidence single-response cases. HC1–HC3: 300 narrow EHR tool workflows | The 10 active tasks are interactive local workflows with domain handlers, private state and controlled hybrid users. The other 190 have authored/content-reviewed packets; equivalent runtime coverage is not established |
| Source relationship | MathDial/TeachArena inputs with documented Sarj wrappers; clinical tasks include 90 native MedAgentBench requests and 210 source-record adaptations | Authored scenarios grounded mostly in official service documents and API/business rules; 199 reference external material. External references do not make these imported real user episodes; one task explicitly has no external reference |
| Synthetic material | MathDial includes LLM students; TeachArena contains upstream synthetic evidence. Clinical records have source deidentification/time jitter and upstream synthetic demographics | Scenarios and local records are authored fixtures/simulations grounded in cited rules; distinguish them from the cited real services and documents |
| Environment | Scoped local FHIR snapshots, not the full MedAgentBench HAPI service; education tasks do not simulate an ongoing student conversation | Native domain-specific tools and isolated databases; hybrid interpreter extracts dialogue intent while the controller owns facts, disclosure and consent |
| Grading | Clinical numbers/writes, evidence/process and prohibited mutations use deterministic checks; education semantics and response quality retain pending human review | Native outcome, constraints/process and prohibited-action checks; semantic/Quality review remains distinct from automatic checks and owner content approval |
| Language | 500 active Arabic versions. Original English is retained only for provenance, translation review and explicit reference diagnostics | Arabic MSA inventory. English tool-description conditions on active Arabic requests are not matched English-request samples |
| Review status | AI editorial translation review completed; human semantic/domain validation pending | Inventory records owner content approval of all 200. That does not establish software integration of 190 or human grading of model runs |
| Integration | Existing evaluation packs use the shared runner/lifecycle | Same outer runner through the pinned native session bridge; native permission/state/grading contracts are preserved |

The main difference is **focused source-backed capability probes versus broader authored interactive workflows**. Ali's larger executable count does not imply broader agent coverage. Karnib's broader authored inventory does not imply all 200 workflows are runnable. Both remain development material; neither software controls nor content approvals establish benchmark validity.

Evidence: [Ali's selection and source/adaptation dossier](../expansion/100/README.md), [active Arabic registry](../benchmark.current.json), [Karnib's native architecture and review scope](../integrations/native_engine/source/README.md), [200-task inventory](../integrations/native_engine/source/docs/reports/dataset_200_2026-11-01/README.md), [declared statistics](../integrations/native_engine/source/docs/reports/dataset_200_2026-11-01/statistics.json), [curation/runtime boundary](../integrations/native_engine/source/curation/README.md). Karnib's aggregate ability labels are declared metadata, not empirical coverage measurements.

## Arabic-only scope change and verification

The local active registry now selects **500 Arabic versions only**. The hosted runner plans 500 Arabic versions, or five Arabic versions for its smoke test. Original English tasks/configurations remain preserved as explicitly selected source/translation references. The previous paired registry and suite are archived in `configs/archive/paired500/`. No task text, source payload, native implementation, permission, state or grading criterion changed.

- **405 software tests passed.** [Local log](../runs/arabic-scope-software-tests-20261104-final.txt).
- **1,000 active Arabic controls met their expected outcomes**: 500 positive and 500 negative. Education semantics remain pending. [Receipt](../runs/intake-20261104/arabic-final/receipt.json).
- Preserved paired-reference verification ran 2,000 controls; it repeats the same Arabic cases and checks the English references. This is compatibility evidence, not additional samples or model scores. Native intake verification added 20 team and 10 government controls.
- Boundary audit: 607 original protected files unchanged; 1,000 public views/resets checked; 2,400 prohibited operations denied without mutation; 200 write/reset probes. These counts include preserved English references. [Audit](../runs/arabic-500-20261104/boundary-audit.json).
- [Arabic inspection](../runs/arabic-500-20261104/INDEX.html): all 500 actual requests verified inline; English samples are absent from this view. [Machine-readable inspection](../runs/arabic-500-20261104/samples.json).
- No model calls, source imports, translations or human approvals were created by this scope change. All changes remain local; the PR has not been updated with this revision.

Reproduce from prepared local sources:

```sh
uv run python -m unittest discover -s tests -q
uv run python scripts/benchmark_inventory.py
uv run python scripts/inspect_arabic_benchmark.py
uv run python scripts/audit_expanded100.py --output runs/my-boundary-audit.json
uv run python scripts/sarj.py benchmark verify \
  --intake benchmark_intake/submissions/arabic-500/intake.json \
  --output runs/my-arabic-verification
```

The existing shared admission workflow then registers the fresh receipt. Keep human reviews pending; successful engineering controls do not validate task meaning.
