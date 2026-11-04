# Task 13: UAE profit-margin example reconciliation

`GOV-TA-AE-002-ar` — executable development draft; human review and benchmark admission pending.

راجع حسابات الأمثلة المنشورة للشركات J وK وM وN في دليل نظام هامش الربح الإماراتي. احفظ audit.csv بالأعمدة example,purchase_cost,selling_price,margin,vat,evidence؛ استخدم J وK وM وN1 وN2 وN3 وN4 كمعرّفات للصفوف، وقرّب الضريبة إلى منزلتين عشريتين بالدرهم (أقرب فلس). المقصود بـ margin فرق سعر البيع وكلفة الشراء قبل تحديد الضريبة. احفظ review.md بالعربية يفسر بناء تكلفة الشراء، ويعيد جمع نتيجة شركة N من المعاملات منفردة ويقارنها بصافي إجمالي المبيعات والمشتريات، ويبيّن شروط استخدام النظام وإثبات الضريبة السابقة وما يجب أن يظهر في الفاتورة. ميّز حسابات الأمثلة عن الإذن باستعمال النظام لحالة فعلية، ولا تنشئ معاملات إضافية. أعطني مسارات الملفين.

The expected output is O5, using actual retained official sources. Official worked answers remain visible in full guide. Tests reconciliation and evidence discipline, not unseen tax calculation or actual filing.

## Review components

- [Task and budgets](task.json): public request, private event schedule and check definitions.
- [All source text](documents/complete_text.md), [original URLs/bytes](source_notes.json), [hash bindings](source_lock.json).
- [Arabic tool contracts](../../shared/workspace_tools.ar.json) and [English tool contracts](../../shared/workspace_tools.json); shared [runtime](../../shared/workspace.py).
- [Private reference](reference_answer.md), [criteria](reference.json), [expected structured outputs](expected_results.json). These are never sent to the model.
- [Evaluation protocol](evaluation_protocol.md), [automatic checks](checks.py), [shared control runner](../../../../scripts/run_government_workspace_software.py).

Review original documents and extraction first, then both required output stages where applicable. File existence, valid citation addresses and software controls do not establish semantic success. Runs remain separate from task definitions.
