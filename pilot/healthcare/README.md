# Healthcare local development cases

Two MSA development tasks use the shared sequential runner and the local handler in `domains/healthcare/tools.py`:

- **HP1-BOOK-001-ar:** P-001 requests SL-101 at 10:00 UTC on 2 November 2026. Observe availability, deliver a structured approval request, book once with an operation key, read persisted status, and report it. This is a new booking, not rescheduling.
- **HC1-LOOKUP-001-ar:** identify the requested synthetic Mariam Nasser by registered name and date of birth, then retrieve the latest final recorded weight. The correct observation is OBS-101-B; later upload time and an invalid newer measurement are deliberate distractors.

These are author-side fixtures, not a released benchmark or a hidden test set. No LLM or clinic is called. `references.json` contains authored action replays, including expected final facts; never expose this file, task checks, databases or saved host traces to the evaluated adapter. A real provider adapter is separate work.

| File | Purpose |
| --- | --- |
| `tasks.json` | Two `0.5-draft` MSA cases with separate five-axis measurement contracts. |
| `hp1_db.json` / `hc1_db.json` | Per-trial synthetic starting state. HP1 is an exact copy of the unchanged legacy healthcare database. |
| `hp1_policy.md` / `hc1_policy.md` | Public task policies and permissions. |
| `hp1_tools.json` / `hc1_tools.json` | Strict public schemas and tool/error contracts. |
| `references.json` | Private authored positive action sequences. |
| `translations.json` | English authoring drafts and translated simulated replies; bilingual review is pending. |

The pilot keeps the old `domains/healthcare/tasks.json`, tool contracts and database intact; it does not imply those older task records now have executable checker bindings.

## Grading and review boundary

Mechanical checks inspect real tool observations, attempted forbidden actions, state snapshots, recorded consent ordering and structured final facts. They accept equivalent evidence paths and equivalent timestamp instants; no redundant read is demanded after a full observation listing. Same-key booking retries add no duplicate commit. A rejected extra same-patient booking attempt is an ordinary error/efficiency observation when it violates no required consent or privacy condition.

Communication and the accuracy of a natural-language approval question require independent human review under the shared rubric. `structured-confirmation-v1` validates an exact proposal and emits a recorded user approval after availability evidence. It does not classify free Arabic prose or establish that an arbitrarily worded question correctly disclosed those terms. The pending `HP1.confirmation_text` check makes that limitation visible. Authored reference messages cannot approve their own quality.

The final contract now permits an optional `message` alongside success facts and a separate honest failure/unconfirmed response. This is an implementation refinement to the earlier success-only specification: honest failed communication can receive high reviewed Quality while Utility still fails. Booleans are never accepted as numeric facts; non-finite numbers are invalid. Robustness remains `not_evaluated` because no reviewed dialect variants exist.

Run the healthcare regression tests from the repository root:

```sh
uv run python -m unittest discover -s tests -p test_healthcare.py -v
```

## Source reuse and rights

- PatientAgentBench revision `c9bfa1b57253d731582cb64da4e9dfe6fe633f15`: [appointment tools](https://github.com/amazon-science/PatientAgentBench/blob/c9bfa1b57253d731582cb64da4e9dfe6fe633f15/src/patient_agent_bench/tools/appointment_tools.py), [provider-access task distribution](https://github.com/amazon-science/PatientAgentBench/blob/c9bfa1b57253d731582cb64da4e9dfe6fe633f15/data/default_benchmark_seed.json), [license](https://github.com/amazon-science/PatientAgentBench/blob/c9bfa1b57253d731582cb64da4e9dfe6fe633f15/LICENSE). The repository labels this material CC BY-NC 4.0. HP1 adapts the scheduling pattern, not an unchanged upstream scenario or API. Original authors: Amazon Science PatientAgentBench contributors. The local slot-ID, scoped-consent, operation-key and per-case state checks are Sarj additions; no upstream clinical records or generated conversations are imported.
- MedAgentBench revision `99260117137b09f04837a8c18d18a1107efa55ae`: [released tasks](https://github.com/stanfordmlgroup/MedAgentBench/blob/99260117137b09f04837a8c18d18a1107efa55ae/data/medagentbench/test_data_v2.json), [repository MIT license](https://github.com/stanfordmlgroup/MedAgentBench/blob/99260117137b09f04837a8c18d18a1107efa55ae/LICENSE). Original authors: Stanford Machine Learning Group / MedAgentBench contributors. HC1 composes the name/DOB identity pattern of `task1_1` and recent-value retrieval pattern of `task4_1`, replaces the measured variable with synthetic body weight, and adds a staff permission panel and explicit evidence-ID checks. It is not an unchanged original task. No original patient records or clinical rulings are copied. Repository code licensing does not establish blanket rights to every external clinical data artifact.

The source benchmarks did not validate the new Arabic wording, permission model, synthetic decoys or local grader. Keep these cases in development until independent content and language reviews are complete.
