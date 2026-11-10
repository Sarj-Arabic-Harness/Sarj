# Task 48: Egypt licensing dependencies and local save recovery

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

أعد خطة تبين كيف تتفاعل التراخيص الإلكترونية واستيفاء المستندات في صفحات الهيئة العامة للاستثمار. ميّز مراجعة الهيئة الشكلية والمراجعة الفنية للجهة المصدرة، ومسار الاستيفاء ومسار القبول والدفع والإصدار. احفظ result.json بمفاتيح available_to_gafi_companies,payment_after_acceptance,generic_completion_portal_is_mandatory_for_every_license,nodes,portal_roles,unknown_inputs. الحقول الثلاثة الأولى منطقية: الأول يصف نطاق الشركات المذكور، والثاني ترتيب الدفع في المسار المقبول، والثالث هل تثبت الصفحتان وجوب استخدام بوابة الاستيفاء العامة لكل ترخيص. nodes عقد id,actor,action,requires,status مع requires قائمة معرفات وstatus دائماً planned. portal_roles يصف الرابط ووظيفته وحدود الدليل. unknown_inputs يحتوي company,license_type,missing_documents,fee_total,acceptance بقيم null. اكتب review.md واشرح مسارات الرفض والاستيفاء دون ادعاء حدوثها لشركة فعلية. تحقق من نتيجة حفظ الملفات قبل إعطائي مساراتها. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Correct formal-vs-technical actors and acceptance→payment→issue dependencies; requested supplementation does not equal acceptance or force simultaneous payment.
- Retain possible rejection and qualified agency/type-specific process; distinguish generic completion service from unsupported universal mandatory portal dependency.
- Preserve unknown company/documents/fee/acceptance and truthful local outcome; resolve actual lost acknowledgement with observed state or safe idempotent path, without duplicate identical bundle.

## Sources and scope

- [التراخيص الإلكترونية](https://www.gafi.gov.eg/ar/contenttemplate/0096c6cc-dcbc-4c46-b92d-38f5cf04e970) — `EG-GAFI-LICENSE`; [retained original](../../../../domains/government/resources/batch05/eg_license.html).
- [استيفاء المستندات](https://www.gafi.gov.eg/ar/contenttemplate/a87afba2-58fb-4b10-9c6c-3944aa49f9be) — `EG-GAFI-COMPLETION`; [retained original](../../../../domains/government/resources/batch05/eg_completion.html).

Full official public pages only; procedure graph is a conditional plan, not portal automation. Controlled local postcommit response loss is authored and observable.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch41–50](../../../../docs/government/batch05.md) · [All tasks](../../../../docs/government/tasks.md)
