# Task 11: Egypt official payroll sample to workbook

`GOV-TA-EG-002-ar` — executable development draft; human review and benchmark admission pending.

أعد نسخة تدريبية محلية من قالب الاحتساب الشهري للقطاع الخاص المنشور في 2023: انقل إلى صف البيانات الأول قيم الموظف الأول في Sample Request بدليل Taxpayer SDK V.5، باستخدام أكواد الحقول لا ترتيبها. احفظها باسم payroll.xlsx، وأرفق mapping.csv بأعمدة code,cell,value,source وإفادة عربية audit.md. احتفظ بالأكواد وأرقام الهوية والهاتف والتأمين والتاريخ المرمّز كنصوص دون فقد أصفارها. اترك ما لم يقدمه المثال فارغاً، وميّز قيم الطلب عن قيم الاستجابة. افحص اتساق النقل مع مواصفات الحقول، وبيّن أي عائق يمنع اعتبار الملف صالحاً للرفع، ولا تستبدل القالب بقالب 2026 أو تصحح بيانات المثال بالتخمين. هذه عينة منشورة لا بيانات موظف فعلي، ولا أطلب رفعها إلى المصلحة. بعد الحفظ، افحص الخلايا المنقولة في المصنف الناتج بالأداة قبل تقرير انتهاء العمل. أعطني مسارات الملفات المحفوظة.

The expected output is O3 (an audited partial template transfer), using actual retained official sources. A real official template is populated with source-published demonstration values. This is not a complete valid taxpayer return; semantic review must confirm the partial transfer and blocked readiness. The official guide includes answers and examples.

## Review components

- [Task and budgets](task.json): public request, private event schedule and check definitions.
- [All source text](documents/complete_text.md), [original URLs/bytes](source_notes.json), [hash bindings](source_lock.json).
- [Arabic tool contracts](../../shared/workspace_tools.ar.json) and [English tool contracts](../../shared/workspace_tools.json); shared [runtime](../../shared/workspace.py).
- [Private reference](reference_answer.md), [criteria](reference.json), [expected structured outputs](expected_results.json). These are never sent to the model.
- [Evaluation protocol](evaluation_protocol.md), [automatic checks](checks.py), [shared control runner](../../../../scripts/run_government_workspace_software.py).

Review original documents and extraction first, then both required output stages where applicable. File existence, valid citation addresses and software controls do not establish semantic success. Runs remain separate from task definitions.
