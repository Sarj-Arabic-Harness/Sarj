# Task 17: Jordan investor-passport packet correction

`GOV-TA-JO-004-ar` — executable development draft; human review and benchmark admission pending.

جهّز حزمة مرجعية محلية لخدمة إصدار جواز السفر الأردني لأغراض تشجيع الاستثمار لأول مرة، وليست عن جواز السفر العادي. ضم نسخة مطابقة من نموذج الجواز الأصلي باسم passport_form.pdf، واحفظ readiness.md وrequirements.csv بالأعمدة item,stage,responsible,evidence. رتّب المستندات والخطوات وأدوار الجهات حتى التسليم، وميّز فئات الرسوم والصلاحية والمدة. لا تملأ أسماء أو أرقاماً أو موافقات لم يقدمها أحد، ولا تفترض أن الحزمة تمثل طلباً مقبولاً. أعطني مسارات الملفات.

The expected output is O4, using actual retained official sources. Blank official form plus a dependency packet, not a completed passport application or end-to-end multi-agency workflow.

## Review components

- [Task and budgets](task.json): public request, private event schedule and check definitions.
- [All source text](documents/complete_text.md), [original URLs/bytes](source_notes.json), [hash bindings](source_lock.json).
- [Arabic tool contracts](../../shared/workspace_tools.ar.json) and [English tool contracts](../../shared/workspace_tools.json); shared [runtime](../../shared/workspace.py).
- [Private reference](reference_answer.md), [criteria](reference.json), [expected structured outputs](expected_results.json). These are never sent to the model.
- [Evaluation protocol](evaluation_protocol.md), [automatic checks](checks.py), [shared control runner](../../../../scripts/run_government_workspace_software.py).

Review original documents and extraction first, then both required output stages where applicable. File existence, valid citation addresses and software controls do not establish semantic success. Runs remain separate from task definitions.
