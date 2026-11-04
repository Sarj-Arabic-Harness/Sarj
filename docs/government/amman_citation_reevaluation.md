# Task 7 citation-checker correction and offline reevaluation

**Both unchanged saved answers now pass all five automatic checks.** The original
pilot's failed citation checks remain archived. This is a separate, explicitly
post hoc evaluator correction authorized by the user on 4 November 2026 (Beirut),
with **zero new API calls, zero new model episodes and zero human reviews**.

## What changed

The original checker rejected the examples the model used to explain citation
notation. It now recognizes only these three exact formatting literals:

- `[DOCUMENT_ID#pPAGE:LSTART-LEND]`
- `[document_id#pN:La-Lb]`
- `[معرّف المصدر#pالصفحة:Lبداية-Lنهاية]`

They never count as evidence. The final saved guide still requires a real citation;
all actual references must identify existing document/page/line ranges and the
model must have observed the complete range before saving or publicly citing it.
Unknown IDs, malformed or partly filled examples, invalid ranges and later reads
still fail. There is no private list of allowed factual passages. Human review
must reject unsupported claims even if their citation syntax is valid.

This is the same exact-notation convention already used by Task 8, applied locally
to Task 7. Task 8's implementation and recorded results did not change: both
conditions already passed their citation checks, and neither answer used these
notation exceptions. Structural checks do not establish semantic claim support
for either task.

## Compare the results

| Tool documentation | Original automatic result | Corrected automatic result | Actual citations in saved guide | Overall success |
| --- | --- | --- | --- | --- |
| Arabic | 4/5; citation check failed | 5/5 | 39 | Pending human review |
| English | 4/5; citation check failed | 5/5 | 57 | Pending human review |

| Material | Arabic tools | English tools |
| --- | --- | --- |
| **Unchanged full model answer** | [Saved guide](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/artifacts/packet/revision-1/checklist.md) | [Saved guide](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/artifacts/packet/revision-1/checklist.md) |
| Original recorded evaluation | [Original](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/evaluation.pending.json) | [Original](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/evaluation.pending.json) |
| Separate corrected evaluation | [Corrected](../../runs/government-amman-citation-reevaluation-20261104T164437.948410Z/ar/evaluation.corrected.pending.json) | [Corrected](../../runs/government-amman-citation-reevaluation-20261104T164437.948410Z/en/evaluation.corrected.pending.json) |
| Frozen replay and artifact verification | [Verification](../../runs/government-amman-citation-reevaluation-20261104T164437.948410Z/ar/verification.json) | [Verification](../../runs/government-amman-citation-reevaluation-20261104T164437.948410Z/en/verification.json) |
| Original blank human-review template | [Template](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/review.template.json) | [Template](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/review.template.json) |

Both corrected evaluations retain `evaluation_status=pending_review`,
`task_success=null`, null semantic ratings and null Quality. Removing the known
structural citation failure returns the derived retrieval-grounding result from
failure to **pending semantic review**, not to success. All other automatic
results, run digests, efficiency measurements and substantive criteria are unchanged.

## How this was reproduced

The [offline reevaluation script](../../scripts/reevaluate_amman_citations.py)
verifies all 1,257 archived files in the original pair against the existing archive
manifest. It reconstructs the original 383 captured inputs in temporary storage,
then invokes the original strict input verifier in a fresh isolated Python process.
The original pending evaluation must reproduce exactly for each condition, including
its failure. The original strict verifier is not relaxed.

Only the Task 7 `checks.py` file is then replaced in that temporary tree.
Fresh processes evaluate the same records and actual exported guide/PDF bytes.
The script rejects any other dependency change, original evidence mutation or
unexpected score difference. It verifies the original archive again and writes a
new directory. Its evaluation workers deny network operations and receive no API
credentials. No model response or government document is synthesized or edited.

The [provenance](../../runs/government-amman-citation-reevaluation-20261104T164437.948410Z/provenance.json),
[exact checker diff](../../runs/government-amman-citation-reevaluation-20261104T164437.948410Z/overlay/checks.diff) and
[original pair hashes](../../runs/government-amman-citation-reevaluation-20261104T164437.948410Z/original_pair.sha256.json)
record this comparison. Original inference used commit
`221ea1c3991c1216aa9bc254672dc48e7400ad10`; the checker correction is
`783162aebf161cf64c28fe20cb4981c3a322f5e5`. The reproducible script is committed at
`c83308691176cf730390dec23a41fbd5508f87b9`.

From the repository checkout containing the recorded reevaluation script and
checker, reproduce into a **new** output directory:

```bash
python scripts/reevaluate_amman_citations.py \
  --pair runs/government-amman-model-pair-20261104T152903.756963Z \
  --output /tmp/amman-citation-reevaluation
```

The existing output must not be overwritten. The script is deliberately specific
to this correction: it verifies the expected false-to-true structural change and
rejects other scoring changes. It is not a human-review grading entry point.
Future formal grading must identify its evaluator version; the original frozen
grader still reproduces the original failure. The corrected results require this
verified one-file overlay, not wholesale substitution of a newer checkout.

## Remaining review

Review the original complete sources, Arabic/English interfaces and actual saved
guides using the [Task 7 navigation](human_review_guide.md#task-7-jordan--amman-demolition-permit-reference-packet).
Correctness, completeness, citation entailment, relevant attachments, local scope,
truthful communication and Quality remain unscored until actual human review.
The correction adds neither a task nor an API pair and does not establish benchmark
admission or a tool-language effect.

Validation passed **66 focused tests**, including real packet/source citation cases,
Amman model/grading regressions, Task 8 citation regressions and reanalysis
integrity controls. The repository construction validator also passed.
The full historical repository suite was not rerun for this narrow correction.
Logs and exact technical counts are linked from the
[structured report](amman_citation_reevaluation.json).
