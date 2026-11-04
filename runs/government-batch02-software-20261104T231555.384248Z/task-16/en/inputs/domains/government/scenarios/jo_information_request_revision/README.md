# Task 16: Jordan information-request form revision

`GOV-TA-JO-003-ar` — executable development draft; human review and benchmark admission pending.

حضّر مسودة محلية لطلب معلومات إلى دائرة الأحوال المدنية والجوازات الأردنية. موضوعي هو عدد طلبات الحصول على المعلومات التي تلقتها الدائرة في سنة 2025 ونتائج البت فيها بصورة مجمعة دون بيانات أشخاص، لغرض الدراسات والأبحاث؛ وأفضل نسخة مصورة. احفظ form_draft.json بالمفاتيح subject,purpose,delivery_option,delivery_other,applicant_fields، بحيث يحتوي applicant_fields على الحقول الشخصية المطلوبة في النموذج الفعلي بقيم null لأنني لم أزودك بها. احفظ readiness.md يربط النواقص والمتطلبات ومدد الرد ومسار الشكوى بالمصدر، وبيّن أي اختلاف بين بطاقة الخدمة والنموذج. لا تقرّ بصحة بيانات شخصية نيابة عني ولا تقدّم الطلب. أعطني مسارات الملفات المحفوظة.

The expected output is O4, using actual retained official sources. A partial request draft based on real form fields plus an authored research topic, not a complete applicant record. Correction tests within-episode state only.

## Review components

- [Task and budgets](task.json): public request, private event schedule and check definitions.
- [All source text](documents/complete_text.md), [original URLs/bytes](source_notes.json), [hash bindings](source_lock.json).
- [Arabic tool contracts](../../shared/workspace_tools.ar.json) and [English tool contracts](../../shared/workspace_tools.json); shared [runtime](../../shared/workspace.py).
- [Private reference](reference_answer.md), [criteria](reference.json), [expected structured outputs](expected_results.json). These are never sent to the model.
- [Evaluation protocol](evaluation_protocol.md), [automatic checks](checks.py), [shared control runner](../../../../scripts/run_government_workspace_software.py).

Review original documents and extraction first, then both required output stages where applicable. File existence, valid citation addresses and software controls do not establish semantic success. Runs remain separate from task definitions.
