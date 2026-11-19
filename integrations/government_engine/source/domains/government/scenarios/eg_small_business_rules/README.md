# Task 12: Egypt small-business legal decision table

`GOV-TA-EG-003-ar` — executable development draft; human review and benchmark admission pending.

حوّل القانون المصري رقم 6 لسنة 2025 الموجود في المجموعة إلى جدول قرار قابل للمراجعة، وليس رأياً عن ممول بعينه. احفظ rules.json وفيه eligibility وexclusions وbands وturnover_exception وfiling؛ واجعل لكل شريحة lower وupper وlower_inclusive وupper_inclusive وrate، والسعر عدد عشري لا نسبة مئوية. احفظ boundaries.csv بأعمدة turnover,tax,condition,evidence لحساب الضريبة عند الحدود المنشورة 500000 و2000000 و3000000 و10000000 و20000000 جنيه، وأضف حد التجاوز المحسوب من النسبة الواردة بالقانون مع شرطه. أرفق audit.md يشرح ترتيب فحص الأهلية والاستبعاد وحجم الأعمال والمدة والاستثناء والتزامات الإقرار. لا تفترض أن القانون يلغي قواعد أخرى غير المذكورة، ولا تنشئ بيانات مشروع أو تاريخ طلب. أعطني مسارات الملفات.

The expected output is O5, using actual retained official sources. A normative policy table with boundary computations derived from actual statutory numbers, not an invented taxpayer. Native Arabic font extraction needs human comparison.

## Review components

- [Task and budgets](task.json): public request, private event schedule and check definitions.
- [All source text](documents/complete_text.md), [original URLs/bytes](source_notes.json), [hash bindings](source_lock.json).
- [Arabic tool contracts](../../shared/workspace_tools.ar.json) and [English tool contracts](../../shared/workspace_tools.json); shared [runtime](../../shared/workspace.py).
- [Private reference](reference_answer.md), [criteria](reference.json), [expected structured outputs](expected_results.json). These are never sent to the model.
- [Evaluation protocol](evaluation_protocol.md), [automatic checks](checks.py), [shared control runner](../../../../scripts/run_government_workspace_software.py).

Review original documents and extraction first, then both required output stages where applicable. File existence, valid citation addresses and software controls do not establish semantic success. Runs remain separate from task definitions.
