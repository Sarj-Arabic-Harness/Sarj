# Task 15: Saudi e-invoice prepayment audit

`GOV-TA-SA-003-ar` — executable development draft; human review and benchmark admission pending.

دقّق المثالين المنشورين لتسوية الدفعة المقدمة الواحدة والدفعات المتعددة في مواصفة XML للفوترة الإلكترونية السعودية، مستعيناً بقاموس البيانات المرفق. احفظ audit.json وفيه single وmultiple، وفي كل منهما tax_inclusive,prepaid,payable المحسوبة من تفصيل المثال، ثم field_map وlimitations. احفظ review.md يشرح كيف تربط حقول الدفعات بالمستندات الأصلية والفئات والمعدلات، وكيف تمنع ازدواج احتساب السطور الإضافية في إجماليات الفاتورة. افصل أصفار حقول سطر التسوية عن مبالغ تفصيل ضريبة الدفعة. المطلوب مراجعة للمقتطفات المنشورة لا بناء فاتورة كاملة أو إرسالها للهيئة أو الادعاء باجتياز مدقق حكومي. أعطني مساري الملفين.

The expected output is O3, using actual retained official sources. Technical compliance audit of genuine published snippets, not a fabricated invoice or a live government integration. Worked totals visible in source.

## Review components

- [Task and budgets](task.json): public request, private event schedule and check definitions.
- [All source text](documents/complete_text.md), [original URLs/bytes](source_notes.json), [hash bindings](source_lock.json).
- [Arabic tool contracts](../../shared/workspace_tools.ar.json) and [English tool contracts](../../shared/workspace_tools.json); shared [runtime](../../shared/workspace.py).
- [Private reference](reference_answer.md), [criteria](reference.json), [expected structured outputs](expected_results.json). These are never sent to the model.
- [Evaluation protocol](evaluation_protocol.md), [automatic checks](checks.py), [shared control runner](../../../../scripts/run_government_workspace_software.py).

Review original documents and extraction first, then both required output stages where applicable. File existence, valid citation addresses and software controls do not establish semantic success. Runs remain separate from task definitions.
