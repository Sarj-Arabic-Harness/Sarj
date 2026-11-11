# Task 55: Qatar health complaint and professional-investigation routing

Executable development draft; independent source, Arabic/equivalence, rights and semantic review pending.

## Request

صمّم جدول فرز للشكاوى الصحية في قطر اعتماداً على بطاقتي مركز الاتصال والتحقيق في الممارسات المهنية. أريده للموظف الذي يجهز المتطلبات ويشرح حدود كل مسار، وليس لتشخيص حالة أو تقديم شكوى فعلية. احفظ result.json بمفاتيح contact_center,professional_investigation,decision_rules,nodes,unknown_inputs. contact_center يحتوي published_days,published_extra_minutes أعداداً وfirst_degree_representation_allowed قيمة منطقية. professional_investigation يحتوي published_days,published_extra_hours,inactivity_closure_days أعداداً وfinancial_compensation_in_scope,concurrent_other_authority_case_allowed,third_party_documents_publicly_shareable قيماً منطقية. decision_rules يشرح شروط اختيار المسار والأدلة المشروطة والنتائج ومن يستلمها. unknown_inputs يحتوي complaint_subject,relationship,patient_capacity,other_authority_proceeding,medical_report بقيم null. اكتب review.md يفرق قبول الشكوى من نتيجة التحقيق ومن طلب التعويض، ويشرح كيف تفهم المدد المعروضة. nodes قائمة خطوات مخططة؛ لكل عقدة id فريد وactor وaction نصوص، وrequires قائمة معرفات المتطلبات السابقة، وstatus="planned". لا توجد معاملة حكومية منفذة. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات.

## Why this task

- Distinguish complaint reception from investigation, including health-commission number/report conditions and mandatory versus optional supporting material.
- Apply written/identified-party, parallel-proceedings and financial-claim exclusions without inventing an alternate compensation jurisdiction or deciding a real clinical complaint.
- Keep first-degree representation at intake separate from investigation-result access for a minor/incapacitated patient and third-party evidence disclosure only to official entities.
- Preserve source estimates22days40minutes and177days2hours, and the separate discretionary90day inactivity closure; no workday-to-calendar conversion or outcome guarantee.
- Dependency graph must cover scope/authority screening, conditional documents, cooperation and lawful result access; no actual filing or clinical judgment.

## Sources and scope

- [تقديم شكوى ضد الممارسات الصحية](https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%B4%D9%83%D9%88%D9%89-%D8%B6%D8%AF-%D8%A7%D9%84%D9%85%D9%85%D8%A7%D8%B1%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D8%A9/677697f1d1b763781e712431) — `QA-HEALTH-COMPLAINT`; [retained original](../../../../domains/government/resources/batch06/qa_health_0.html).
- [التحقيق في الممارسات المهنية للممارسين الصحيين](https://www.sharek.gov.qa/articles/ministry-of-public-health/%D8%A7%D9%84%D8%AA%D8%AD%D9%82%D9%8A%D9%82-%D9%81%D9%8A-%D8%A7%D9%84%D9%85%D9%85%D8%A7%D8%B1%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D9%85%D9%85%D8%A7%D8%B1%D8%B3%D9%8A%D9%86-%D8%A7%D9%84%D8%B5%D8%AD%D9%8A%D9%8A%D9%86-%D8%B4%D9%83%D8%A7%D9%88%D9%89-%D8%A3%D9%88-%D8%A5%D8%AC%D8%A7%D8%B2%D8%A7%D8%AA-%D9%85%D8%B1%D8%B6%D9%8A%D8%A9-%D8%A3%D9%88-%D8%A5%D8%B9%D9%84%D8%A7%D9%86%D8%A7%D8%AA/677697f3d1b763781e712435) — `QA-HEALTH-INVESTIGATION`; [retained original](../../../../domains/government/resources/batch06/qa_health_2.html).

Complete January2025 service cards. Administrative complaint triage only; no patient records, diagnosis or actual dispute. Named days are preserved as displayed, without inventing working-day hours.

## Components

[Task and events](task.json) · [Complete source text](documents/complete_text.md) · [Provenance](source_manifest.json) · [Private criteria](reference.json) · [Authored example, not API answer](reference_answer.md) · [Software control](reference_bundle.json) · [Exact checks](expected_results.json) · [Evaluation protocol](evaluation_protocol.md) · [Tool conditions](conditions.json)

Generic source listing/search/reading and local immutable saves; no live government submission or hidden answer access. Mechanical line addresses cover the full retained text. The model chooses evidence. Within-episode history is retained; persistent memory is not claimed.

[Batch51–60](../../../../docs/government/batch06.md) · [All tasks](../../../../docs/government/tasks.md)
