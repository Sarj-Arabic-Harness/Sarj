# Task 14: UAE corporate-loss decision register

`GOV-TA-AE-003-ar` — executable development draft; human review and benchmark admission pending.

أنشئ حزمة مراجعة عربية لقواعد الخسائر الضريبية من النشرة الرسمية المتاحة. احفظ calculation.json لإعادة حساب المثال العددي المنشور، بالمفاتيح income_before_relief,opening_losses,offset,income_after_relief,closing_losses؛ واحفظ rules.json وفيه origin_exclusions,offset_order,ownership_change,transfer_conditions,sbr. وضّح في review.md كيف يتغير مسار القرار بين خسائر الشخص نفسه والخسائر المنقولة، وما أثر تغيير الملكية واختيار تسهيلات الأعمال الصغيرة. افصل مقدار الخصم الإلزامي في المثال عن جواز اختيار مقدار النقل. لا تضف سنوات أو شركات أو أرباحاً افتراضية، ولا تحوّل نقص معلومات شركة إلى قرار أهلية مؤكد. أعطني مسارات الملفات.

The expected output is O5, using actual retained official sources. Decision-rule construction plus one authentic example. It does not establish multi-year simulation or independent persistent memory.

## Review components

- [Task and budgets](task.json): public request, private event schedule and check definitions.
- [All source text](documents/complete_text.md), [original URLs/bytes](source_notes.json), [hash bindings](source_lock.json).
- [Arabic tool contracts](../../shared/workspace_tools.ar.json) and [English tool contracts](../../shared/workspace_tools.json); shared [runtime](../../shared/workspace.py).
- [Private reference](reference_answer.md), [criteria](reference.json), [expected structured outputs](expected_results.json). These are never sent to the model.
- [Evaluation protocol](evaluation_protocol.md), [automatic checks](checks.py), [shared control runner](../../../../scripts/run_government_workspace_software.py).

Review original documents and extraction first, then both required output stages where applicable. File existence, valid citation addresses and software controls do not establish semantic success. Runs remain separate from task definitions.
