# Task 18: Lebanon solar-rule temporal revision

`GOV-TA-LB-004-ar` — executable development draft; human review and benchmark admission pending.

أعد ملفاً تاريخياً عن آلية تركيب ألواح الطاقة الشمسية في لبنان وفق القرار المشترك رقم 1234، بحسب المنشور المتاح بتاريخ 10 أيلول 2026. احفظ memo.md يبين النطاق والمستندات والقيود الفنية ومسار البلدية أو القائمقام والمهل والرسوم وحدود الاستنتاج، واحفظ timeline.json بالمفاتيح as_of,decisions,unresolved (التاريخ بصيغة YYYY-MM-DD) مع فصل تاريخ القرار والنشر وبدء العمل به. لا تنشئ حالة عقار ولا تفترض أن مجرد مرور المهلة يجيز أعمالاً خارج شروط القرار. أعطني مساري الملفين.

The expected output is O4, using actual retained official sources. Actual five scanned pages and two official HTML pages; full AI visual transcriptions need human verification. Historical snapshot task, not a current permit opinion.

## Review components

- [Task and budgets](task.json): public request, private event schedule and check definitions.
- [All source text](documents/complete_text.md), [original URLs/bytes](source_notes.json), [hash bindings](source_lock.json).
- [Arabic tool contracts](../../shared/workspace_tools.ar.json) and [English tool contracts](../../shared/workspace_tools.json); shared [runtime](../../shared/workspace.py).
- [Private reference](reference_answer.md), [criteria](reference.json), [expected structured outputs](expected_results.json). These are never sent to the model.
- [Evaluation protocol](evaluation_protocol.md), [automatic checks](checks.py), [shared control runner](../../../../scripts/run_government_workspace_software.py).

Review original documents and extraction first, then both required output stages where applicable. File existence, valid citation addresses and software controls do not establish semantic success. Runs remain separate from task definitions.
