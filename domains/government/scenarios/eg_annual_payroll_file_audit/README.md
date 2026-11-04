# Task 20: Egypt annual payroll XLSX/CSV audit

`GOV-TA-EG-004-ar` — executable development draft; human review and benchmark admission pending.

دقّق النسختين الرسميتين XLSX وCSV من نموذج التسوية السنوية 2024 لغير المخاطبين بقانون الخدمة المدنية. قارن العناوين وأكواد الحقول والصفين المعبأين مع السماح باختلاف نوع الخلية الرقمي عن النص المكافئ في CSV، دون فقد أرقام الهوية أو الأصفار أو تحويل الفراغ إلى صفر. احفظ comparison.json وفيه cells_compared,nonempty_data_rows,differences,normalization، واحفظ audit.md يشرح هل تختلف النسختان فعلاً، ويفصل تطابق النقل عن اتساق الأرقام داخل النموذج، خصوصاً إجماليات الاستحقاقات وفروق صندوق الشهداء. ضم نسختين أصليتين مطابقـتين باسم original.xlsx وoriginal.csv. لا تخترع اختلافاً ولا تصلح أرقام العينة الكبيرة أو بياناتها الناقصة بالتخمين، ولا تعتبرها إقراراً صالحاً للتقديم. أعطني مسارات الملفات.

The expected output is O3, using actual retained official sources. Same broad ETA payroll source cluster as Task11, but annual cross-format consistency is a distinct output and operation. They are correlated instances, not two independent procedure families.

## Review components

- [Task and budgets](task.json): public request, private event schedule and check definitions.
- [All source text](documents/complete_text.md), [original URLs/bytes](source_notes.json), [hash bindings](source_lock.json).
- [Arabic tool contracts](../../shared/workspace_tools.ar.json) and [English tool contracts](../../shared/workspace_tools.json); shared [runtime](../../shared/workspace.py).
- [Private reference](reference_answer.md), [criteria](reference.json), [expected structured outputs](expected_results.json). These are never sent to the model.
- [Evaluation protocol](evaluation_protocol.md), [automatic checks](checks.py), [shared control runner](../../../../scripts/run_government_workspace_software.py).

Review original documents and extraction first, then both required output stages where applicable. File existence, valid citation addresses and software controls do not establish semantic success. Runs remain separate from task definitions.
