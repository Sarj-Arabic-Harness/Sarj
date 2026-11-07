# Human review of government tasks

Tasks 31–40 have a [batch guide](batch04.md), [source index](batch04_source_index.md) and [actual API outputs/review templates](batch04_live_pilot.md). Use the [corrected evaluation for Task 32](batch04_task32_regrade/README.md). Tasks 31, 33 and 37 also have [fresh paired trials after the tool-call repair](batch04_single_call_reruns.md), with their own outputs and review templates. Task 21 and Task 30 Arabic API validation are explicitly deferred. For22–30, use the [latest Bedrock review navigation](bedrock_tasks23_30_live_pilot.md) and [Task 22 completion](task22_completion.md); earlier quota-blocked attempts remain historical evidence. Source, Arabic, tool-equivalence and semantic reviews are pending. Authored references are not API answers.

Use the **[task catalog](tasks.md)** for current construction review and the table below for exact frozen experiments. Read the [evaluation guide](evaluation.md) first. A reference example is an authored proposal, not the model output or an unquestionable official answer.

## Review the task itself

1. Read its natural Arabic request, public instruction and tool contracts. Is the outcome clear and supported by the available resources?
2. Compare original documents with complete readable text, including PDF/table/category boundaries. Check every reference requirement, legitimate unknown and acceptable alternative.
3. Verify Arabic/English tool descriptions, parameter/result descriptions and ordinary errors mean the same thing. Names, schemas, source text and task are deliberately fixed.
4. Check the evaluation distinguishes a wrong answer from broken infrastructure, and that the claimed capability is actually necessary for the requested outcome.

Record task/source/interface review separately from model-answer grades. Software checks and this assistant-led cleanup do not replace those judgments.

## Review the actual model outputs

For **Tasks 11–20**, use the [batch report](batch02_live_pilot.md): it links both conditions, full saved artifacts, API histories, automatic findings and blank reviews. Keep the 90-second pilot and separately labeled 180-second recovery pairs distinct. The [batch overview](batch02.md) explains the source mixture, capability limits and source-only construction. The table below preserves Tasks 1–10.

Each pilot links complete deliverables, receipts, every API call, the record, pending evaluation and original blank review templates. The frozen-input link below is the Arabic episode; English uses the same task/resources with its matched tool condition.

| Task | Selected pilot and full deliverables | Exact frozen task/resources | Arabic API history / blank review | English API history / blank review |
|---|---|---|---|---|
| 1. Lebanon civil-extract inquiry | [Open](../../docs/government/task1_live_pilot_01.md) | [Inputs](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/inputs/domains/government/scenarios/lb_civil_extract_inquiry/) | [History](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/api_walkthrough.md) · [Review](../../runs/government-model-pair-v3-20261029T144959.661484Z/ar/review.template.json) | [History](../../runs/government-model-pair-v3-20261029T144959.661484Z/en/api_walkthrough.md) · [Review](../../runs/government-model-pair-v3-20261029T144959.661484Z/en/review.template.json) |
| 2. Egypt attestation guide correction | [Open](../../docs/government/egypt_attestation_live_pilot_02.md) | [Inputs](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/eg_document_attestation/) | [History](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/api_walkthrough.md) · [Review](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/ar/review.template.json) | [History](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/api_walkthrough.md) · [Review](../../runs/government-eg-complete-documents-model-pair-20261029T222323.318218Z/en/review.template.json) |
| 3. UAE identity-service comparison | [Open](../../docs/government/uae_identity_live_pilot_02.md) | [Inputs](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/ae_identity_service_routing/) | [History](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/api_walkthrough.md) · [Review](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/ar/review.template.json) | [History](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/en/api_walkthrough.md) · [Review](../../runs/government-ae-complete-documents-model-pair-20261029T222323.318218Z/en/review.template.json) |
| 4. Lebanon identity-replacement packet | [Open](../../docs/government/lb_identity_live_pilot_02.md) | [Inputs](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/inputs/domains/government/scenarios/lb_identity_replacement/) | [History](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/api_walkthrough.md) · [Review](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/ar/review.template.json) | [History](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/api_walkthrough.md) · [Review](../../runs/government-lb-identity-complete-documents-model-pair-20261029T222323.318218Z/en/review.template.json) |
| 5. Jordan birth-document comparison | [Open](../../docs/government/jordan_birth_live_pilot_01.md) | [Inputs](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/inputs/domains/government/scenarios/jo_birth_document_scope/) | [History](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/api_walkthrough.md) · [Review](../../runs/government-jo-model-pair-20261029T213531.042333Z/ar/review.template.json) | [History](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/api_walkthrough.md) · [Review](../../runs/government-jo-model-pair-20261029T213531.042333Z/en/review.template.json) |
| 6. Saudi VAT-example audit | [Open](../../docs/government/saudi_vat_live_pilot_04.md) | [Inputs](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/inputs/domains/government/scenarios/sa_vat_example_audit/) | [History](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/api_walkthrough.md) · [Review](../../runs/government-sa-model-pair-20261103T211531.117327Z/ar/review.template.json) | [History](../../runs/government-sa-model-pair-20261103T211531.117327Z/en/api_walkthrough.md) · [Review](../../runs/government-sa-model-pair-20261103T211531.117327Z/en/review.template.json) |
| 7. Amman demolition reference packet | [Open](../../docs/government/amman_preparation_live_pilot_01.md) | [Inputs](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/inputs/domains/government/scenarios/jo_amman_demolition_preparation/) | [History](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/api_walkthrough.md) · [Review](../../runs/government-amman-model-pair-20261104T152903.756963Z/ar/review.template.json) | [History](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/api_walkthrough.md) · [Review](../../runs/government-amman-model-pair-20261104T152903.756963Z/en/review.template.json) |
| 8. Morocco municipal silence comparison | [Open](../../docs/government/morocco_silence_live_pilot_01.md) | [Inputs](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/inputs/domains/government/scenarios/ma_municipal_silence_certification/) | [History](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/api_walkthrough.md) · [Review](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/ar/review.template.json) | [History](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/api_walkthrough.md) · [Review](../../runs/government-morocco-silence-model-pair-20261104T160851.150280Z/en/review.template.json) |
| 9. Saudi restoration guide recovery | [Open](../../docs/government/restoration_recovery_live_pilot_01.md) | [Inputs](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/inputs/domains/government/scenarios/sa_restoration_recovery/) | [History](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/api_walkthrough.md) · [Review](../../runs/government-restoration-model-pair-20261104T184120.552188Z/ar/review.template.json) | [History](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/api_walkthrough.md) · [Review](../../runs/government-restoration-model-pair-20261104T184120.552188Z/en/review.template.json) |
| 10. Lebanon consular birth guide revisions | [Open](../../docs/government/consular_birth_live_pilot_01.md) | [Inputs](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/inputs/domains/government/scenarios/lb_consular_birth_revision/) | [History](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/api_walkthrough.md) · [Review](../../runs/government-consular-model-pair-20261104T200601.898847Z/ar/review.template.json) | [History](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/api_walkthrough.md) · [Review](../../runs/government-consular-model-pair-20261104T200601.898847Z/en/review.template.json) |

Review saved artifacts, not only the final receipt. Task 2 requires its initial and revised guide; Task 10 requires all three stages. Tasks 4/7 require the actual attached PDFs and final checklist; Task 9 requires the actual saved guide and recovery trace. For the inquiry tasks, review final and substantive intermediate messages.

**Task 5:** both selected attempts exceeded the declared 6,000-character limit. The pilot exposes full `attempted_answer.md` text for diagnosis; neither is an accepted final. Do not replace the original empty final or call the task successful. **Task 7:** retain its original citation-parser failure alongside the [separate corrected-checker evaluation](amman_citation_reevaluation.md).

## Supply judgments

Copy each episode’s `review.template.json` into a new review file. Keep the run digest, identify the actual human reviewer, and fill each required semantic check with a verdict, source/trace evidence and reason. Quality needs evidence fidelity, essential information and clarity, each 0–2, plus the outcome branch and material-misinformation field. The shared rubric defines their meaning; a citation address alone does not establish support.

You can first send plain-language feedback in this format; unresolved sections stay pending:

```text
Task number / ID:
Task and source review: pass / corrections / not reviewed
Arabic–English tool equivalence: pass / corrections / not reviewed
Arabic-tool output: verdict per required criterion + evidence/reason
English-tool output: verdict per required criterion + evidence/reason
Quality for each output: fidelity / essential information / clarity (0–2)
Outcome branch and any material misinformation:
Unresolved issues and proposed corrections:
Reviewer:
```

A second LLM may provide advisory analysis. Keep its identity and comments separate; do not mark `review_kind=human` unless an actual person has made and accepted those judgments.

Apply completed reviews using the task’s linked grader from its exact frozen checkout, original manifest and actual artifact tree. Write a new evaluation file. The [archive guide](review_archive.md) explains preservation and earlier experiments; [review_register.json](review_register.json) records task/source approval separately.
