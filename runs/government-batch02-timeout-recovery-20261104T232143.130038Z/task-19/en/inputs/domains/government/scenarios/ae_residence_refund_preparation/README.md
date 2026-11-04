# Task 19: UAE new-residence refund readiness bundle

`GOV-TA-AE-004-ar` — executable development draft; human review and benchmark admission pending.

جهّز حزمة استعداد عامة لاسترداد ضريبة بناء مسكن جديد للمواطن الإماراتي من دليل يونيو 2026. احفظ workflow.json وفيه eligibility,initial_claim,retention_claim,review,unknown_inputs، واحفظ expenses.csv بالأعمدة item,eligible,conditions,evidence لعناصر الدليل: تنسيق الحدائق، أنظمة الأمن الذكية، الأبواب الذكية، المسابح، الأثاث، الأجهزة غير المدمجة، التكييف المركزي، المرآب المضاف بعد اكتمال المسكن. أرفق readiness.md يربط المستندات بمراحل الطلب والتدقيق، ويضبط العلاقة بين اكتمال البناء والإشغال ومطالبة المبالغ المحتجزة، وتأثير التغييرات المؤرخة في الدليل. لا تنشئ بيانات مالك أو فواتير أو تاريخ إشغال، ولا تعط موافقة أهلية نهائية. أعطني مسارات الملفات.

The expected output is O4, using actual retained official sources. Source-based preparation rules, not a supplied-dossier eligibility decision. English official evidence with Arabic outputs is explicitly part of source-language coverage.

## Review components

- [Task and budgets](task.json): public request, private event schedule and check definitions.
- [All source text](documents/complete_text.md), [original URLs/bytes](source_notes.json), [hash bindings](source_lock.json).
- [Arabic tool contracts](../../shared/workspace_tools.ar.json) and [English tool contracts](../../shared/workspace_tools.json); shared [runtime](../../shared/workspace.py).
- [Private reference](reference_answer.md), [criteria](reference.json), [expected structured outputs](expected_results.json). These are never sent to the model.
- [Evaluation protocol](evaluation_protocol.md), [automatic checks](checks.py), [shared control runner](../../../../scripts/run_government_workspace_software.py).

Review original documents and extraction first, then both required output stages where applicable. File existence, valid citation addresses and software controls do not establish semantic success. Runs remain separate from task definitions.
