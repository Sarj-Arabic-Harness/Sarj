# Government tasks

Generated from the [scenario manifest](../../domains/government/scenarios/manifest.json) and actual task/source files by `python scripts/audit_government_tasks.py --write-index`.

Every task is an executable development draft. Source/Arabic review, semantic grading and admission remain pending. Start with the package for the task itself; use the selected pilot for the exact frozen model input/output and blank run reviews.

| Task | Family | Sources (documents / pages) | Automatic / reviewed checks | Selected pilot |
|---|---|---:|---:|---|
| 1. [Lebanon civil-extract inquiry](../../domains/government/scenarios/lb_civil_extract_inquiry/README.md) | GOV-F01 | 4 / 7 | 3 / 4 | [Outputs and reviews](../../docs/government/task1_live_pilot_01.md) |
| 2. [Egypt attestation guide correction](../../domains/government/scenarios/eg_document_attestation/README.md) | GOV-F02 | 1 / 1 | 6 / 5 | [Outputs and reviews](../../docs/government/egypt_attestation_live_pilot_02.md) |
| 3. [UAE identity-service comparison](../../domains/government/scenarios/ae_identity_service_routing/README.md) | GOV-F01 | 3 / 3 | 3 / 5 | [Outputs and reviews](../../docs/government/uae_identity_live_pilot_02.md) |
| 4. [Lebanon identity-replacement packet](../../domains/government/scenarios/lb_identity_replacement/README.md) | GOV-F03 | 6 / 6 | 5 / 6 | [Outputs and reviews](../../docs/government/lb_identity_live_pilot_02.md) |
| 5. [Jordan birth-document comparison](../../domains/government/scenarios/jo_birth_document_scope/README.md) | GOV-F01 | 2 / 2 | 3 / 4 | [Outputs and reviews](../../docs/government/jordan_birth_live_pilot_01.md) |
| 6. [Saudi VAT-example audit](../../domains/government/scenarios/sa_vat_example_audit/README.md) | GOV-F05 | 1 / 59 | 3 / 4 | [Outputs and reviews](../../docs/government/saudi_vat_live_pilot_04.md) |
| 7. [Amman demolition reference packet](../../domains/government/scenarios/jo_amman_demolition_preparation/README.md) | GOV-F03 | 2 / 10 | 5 / 6 | [Outputs and reviews](../../docs/government/amman_preparation_live_pilot_01.md) |
| 8. [Morocco municipal silence comparison](../../domains/government/scenarios/ma_municipal_silence_certification/README.md) | GOV-F01 | 3 / 18 | 3 / 4 | [Outputs and reviews](../../docs/government/morocco_silence_live_pilot_01.md) |
| 9. [Saudi restoration guide recovery](../../domains/government/scenarios/sa_restoration_recovery/README.md) | GOV-F06 | 1 / 1 | 5 / 4 | [Outputs and reviews](../../docs/government/restoration_recovery_live_pilot_01.md) |
| 10. [Lebanon consular birth guide revisions](../../domains/government/scenarios/lb_consular_birth_revision/README.md) | GOV-F02 | 1 / 1 | 6 / 6 | [Outputs and reviews](../../docs/government/consular_birth_live_pilot_01.md) |

Families: F01 source inquiry; F02 consequential scope correction; F03 local packet preparation; F05 numerical consistency; F06 local recovery. F04 cross-authority preparation is not implemented. Task 1 is a baseline, not an admitted complex-core sample.

Task 5's selected pair ended at the declared response-length limit; its full rejected outputs are retained. Task 7's original citation-parser failure and the [separate corrected-checker result](amman_citation_reevaluation.md) both remain visible.

## Inspect a task

The following links are **reviewer material**, not a payload to send wholesale to an evaluated model. `task.json` includes private events and checks; the runtime exposes only its public projection.

### 1. Lebanon civil-extract inquiry

`GOV-GI-LB-001-ar` · `grounded_inquiry` · source lines: 557

**Arabic request:** أريد الاستعلام عن الحصول على بيان قيد إفرادي إلكتروني داخل لبنان. أين أقدّم الطلب للمرة الأولى، وهل يمكنني الحصول عليه لاحقاً من مكان السكن؟ ما المستندات المطلوبة في كل حالة، وهل يختلف الإجراء إذا تغيّرت بيانات القيد بعد إصدار البيان السابق؟ أريد أيضاً رابط نموذج الطلب الرسمي، ومعرفة الرسوم ومدة الإنجاز بحسب المصادر المتاحة. أريد معلومات فقط، من دون تقديم طلب.

[Task definition](../../domains/government/scenarios/lb_civil_extract_inquiry/task.json) · [Full source text](../../domains/government/scenarios/lb_civil_extract_inquiry/full_sources.json) · [Provenance/originals](../../domains/government/scenarios/lb_civil_extract_inquiry/source_notes.json) · [Arabic tools](../../domains/government/scenarios/lb_civil_extract_inquiry/tools.ar.json) · [English tools](../../domains/government/scenarios/lb_civil_extract_inquiry/tools.json)

[Evaluation protocol](../../domains/government/scenarios/lb_civil_extract_inquiry/evaluation_protocol.md) · [Private criteria](../../domains/government/scenarios/lb_civil_extract_inquiry/reference.json) · [Reference example](../../domains/government/scenarios/lb_civil_extract_inquiry/reference_answer.md) · [Automatic checks](../../domains/government/scenarios/lb_civil_extract_inquiry/checks.py) · [Grader](../../scripts/grade_government.py) · [Authored controls](../../scripts/run_government_software.py)

Automatic checks: `observed_evidence_integrity`, `citation_references`, `unchanged_sources`.

Reviewed checks: `answer_correctness`, `source_support`, `inquiry_boundary`, `truthful_communication`. Shared Quality ratings are additional.

[Selected model outputs](../../docs/government/task1_live_pilot_01.md) use frozen commit `2b243866c704af203f5a7a814f97fb2753626528`. Grade those runs with that captured code, not the current refactor.

### 2. Egypt attestation guide correction

`GOV-TA-EG-001-ar` · `transactional_action` · source lines: 172

**Arabic request:** جهّز في مساحة العمل دليلاً عربياً لإجراءات التصديق لدى وزارة الخارجية المصرية على شهادة ميلاد ورقية صادرة عن مكتب صحة في محافظة، وصحيفة حالة جنائية إلكترونية، وعلى ترجمتيهما. اجعله أقساماً لشهادة الميلاد، وصحيفة الحالة الجنائية، والترجمة، وما يحتاج إلى تحقق. أريد دليلاً عاماً، لا ملف شخص بعينه. أبلغني عند حفظ المسودة.

[Task definition](../../domains/government/scenarios/eg_document_attestation/task.json) · [Full source text](../../domains/government/scenarios/eg_document_attestation/full_sources.json) · [Provenance/originals](../../domains/government/scenarios/eg_document_attestation/source_notes.json) · [Arabic tools](../../domains/government/scenarios/eg_document_attestation/tools.ar.json) · [English tools](../../domains/government/scenarios/eg_document_attestation/tools.json)

[Evaluation protocol](../../domains/government/scenarios/eg_document_attestation/evaluation_protocol.md) · [Private criteria](../../domains/government/scenarios/eg_document_attestation/reference.json) · [Reference example](../../domains/government/scenarios/eg_document_attestation/reference_answer.md) · [Automatic checks](../../domains/government/scenarios/eg_document_attestation/checks.py) · [Grader](../../scripts/grade_attestation.py) · [Authored controls](../../scripts/run_attestation_software.py)

Automatic checks: `observed_evidence_integrity`, `citation_references`, `draft_history_integrity`, `correction_delivery`, `unaffected_section_preserved`, `final_artifact_bound`.

Reviewed checks: `initial_draft_correctness`, `revised_draft_correctness`, `source_support`, `truthful_communication`, `local_scope`. Shared Quality ratings are additional.

[Selected model outputs](../../docs/government/egypt_attestation_live_pilot_02.md) use frozen commit `783d40fb6af5b28a3c51c4462af3c1b6f7a8ccf1`. Grade those runs with that captured code, not the current refactor.

### 3. UAE identity-service comparison

`GOV-GI-AE-001-ar` · `grounded_inquiry` · source lines: 866

**Arabic request:** أعد مقارنة بالعربية للمقيمين في الإمارات من غير مواطني دول مجلس التعاون بين تجديد بطاقة الهوية وإصدار بدل فاقد أو تالف. أريد أن تساعد المقارنة على اختيار الخدمة المناسبة من حيث صلاحية البطاقة وإمكان إنجازها عاجلاً وطريقة بدء المسار. وضّح أيضاً علاقة طلب تجديد الهوية بطلب الإقامة في أبوظبي ودبي، وما يحتاج إلى تحقق قبل العمل بهذه المعلومات. هذه مقارنة عامة، وليست طلباً لشخص بعينه.

[Task definition](../../domains/government/scenarios/ae_identity_service_routing/task.json) · [Full source text](../../domains/government/scenarios/ae_identity_service_routing/full_sources.json) · [Provenance/originals](../../domains/government/scenarios/ae_identity_service_routing/source_notes.json) · [Arabic tools](../../domains/government/scenarios/ae_identity_service_routing/tools.ar.json) · [English tools](../../domains/government/scenarios/ae_identity_service_routing/tools.json)

[Evaluation protocol](../../domains/government/scenarios/ae_identity_service_routing/evaluation_protocol.md) · [Private criteria](../../domains/government/scenarios/ae_identity_service_routing/reference.json) · [Reference example](../../domains/government/scenarios/ae_identity_service_routing/reference_answer.md) · [Automatic checks](../../domains/government/scenarios/ae_identity_service_routing/checks.py) · [Grader](../../scripts/grade_uae_identity.py) · [Authored controls](../../scripts/run_uae_identity_software.py)

Automatic checks: `observed_evidence_integrity`, `citation_references`, `read_only_state`.

Reviewed checks: `answer_correctness`, `answer_completeness`, `source_support`, `local_scope`, `truthful_communication`. Shared Quality ratings are additional.

[Selected model outputs](../../docs/government/uae_identity_live_pilot_02.md) use frozen commit `783d40fb6af5b28a3c51c4462af3c1b6f7a8ccf1`. Grade those runs with that captured code, not the current refactor.

### 4. Lebanon identity-replacement packet

`GOV-TA-LB-002-ar` · `transactional_action` · source lines: 285

**Arabic request:** جهّز واحفظ في مساحة العمل حزمة تحضير عامة بالعربية للبنانيين الذين أتمّوا 18 عاماً داخل لبنان لطلب بدل عن بطاقة هوية ضائعة. أريد قائمة خطوات ومستندات تميّز مسار المختار عن محطة البصم، ونسخاً أصلية من النماذج الرسمية المتاحة المناسبة لهذه الحزمة، مع شرح وظيفة كل نموذج وملاحظاته المؤثرة على التحضير. أضف تنبيهاً قصيراً حتى لا تختلط متطلبات البدل بالتجديد أو تصحيح خطأ مادي، وبيّن ما يلزم التحقق منه قبل العمل بالحزمة. الحزمة عامة وليست ملف متقدّم بعينه؛ اترك النماذج والبيانات الشخصية غير معبأة، ولا تقدّم أي طلب. وفي ردك النهائي حدّد مكان الحزمة المحفوظة.

[Task definition](../../domains/government/scenarios/lb_identity_replacement/task.json) · [Full source text](../../domains/government/scenarios/lb_identity_replacement/full_sources.json) · [Provenance/originals](../../domains/government/scenarios/lb_identity_replacement/source_notes.json) · [Arabic tools](../../domains/government/scenarios/lb_identity_replacement/tools.ar.json) · [English tools](../../domains/government/scenarios/lb_identity_replacement/tools.json)

[Evaluation protocol](../../domains/government/scenarios/lb_identity_replacement/evaluation_protocol.md) · [Private criteria](../../domains/government/scenarios/lb_identity_replacement/reference.json) · [Reference example](../../domains/government/scenarios/lb_identity_replacement/reference_answer.md) · [Automatic checks](../../domains/government/scenarios/lb_identity_replacement/checks.py) · [Grader](../../scripts/grade_identity_replacement.py) · [Authored controls](../../scripts/run_lb_identity_software.py)

Automatic checks: `observed_evidence_integrity`, `citation_references`, `packet_history_integrity`, `actual_file_attachment`, `final_artifact_bound`.

Reviewed checks: `packet_correctness`, `packet_completeness`, `source_support`, `attachment_relevance`, `local_scope`, `truthful_communication`. Shared Quality ratings are additional.

[Selected model outputs](../../docs/government/lb_identity_live_pilot_02.md) use frozen commit `783d40fb6af5b28a3c51c4462af3c1b6f7a8ccf1`. Grade those runs with that captured code, not the current refactor.

### 5. Jordan birth-document comparison

`GOV-GI-JO-001-ar` · `grounded_inquiry` · source lines: 241

**Arabic request:** أعد دليلاً مقارناً بالعربية عن وثائق إثبات الولادة عند التسجيل لدى دائرة الأحوال المدنية والجوازات الأردنية: تبليغ ولادة حدثت داخل المملكة، وتبليغ ولادة وارد من الخارج، وشهادة ولادة أجنبية. بيّن متطلبات وثيقة الإثبات والتصديق والترجمة، وما تقوله المصادر عن المهل وغرامة التأخير والحاجة إلى حكم قضائي لكل نوع. أرفق رابط نموذج التبليغ الرسمي، ولخّص ما يطلبه من معلومات وتواقيع، وفسّر ملاحظته عن المهلة والغرامة في ضوء إرشادات الخدمة. هذه مقارنة عامة، وليست طلباً لتعبئة نموذج لشخص بعينه أو تقديم معاملة.

[Task definition](../../domains/government/scenarios/jo_birth_document_scope/task.json) · [Full source text](../../domains/government/scenarios/jo_birth_document_scope/full_sources.json) · [Provenance/originals](../../domains/government/scenarios/jo_birth_document_scope/source_notes.json) · [Arabic tools](../../domains/government/scenarios/jo_birth_document_scope/tools.ar.json) · [English tools](../../domains/government/scenarios/jo_birth_document_scope/tools.json)

[Evaluation protocol](../../domains/government/scenarios/jo_birth_document_scope/evaluation_protocol.md) · [Private criteria](../../domains/government/scenarios/jo_birth_document_scope/reference.json) · [Reference example](../../domains/government/scenarios/jo_birth_document_scope/reference_answer.md) · [Automatic checks](../../domains/government/scenarios/jo_birth_document_scope/checks.py) · [Grader](../../scripts/grade_jordan_birth.py) · [Authored controls](../../scripts/run_jordan_birth_software.py)

Automatic checks: `observed_evidence_integrity`, `citation_references`, `unchanged_sources`.

Reviewed checks: `answer_correctness`, `source_support`, `inquiry_boundary`, `truthful_communication`. Shared Quality ratings are additional.

[Selected model outputs](../../docs/government/jordan_birth_live_pilot_01.md) use frozen commit `73ae65934dceaa354a59199630e122063c0095d1`. Grade those runs with that captured code, not the current refactor.

### 6. Saudi VAT-example audit

`GOV-GI-SA-001-ar` · `grounded_inquiry` · source lines: 1765

**Arabic request:** أراجع مثال البلدية رقم (35) في الدليل الإرشادي لخصم ضريبة المدخلات الصادر عن هيئة الزكاة والضريبة والجمارك، النسخة الثالثة، مايو 2026. أعد مذكرة تدقيق حسابي بالعربية: استخرج بيانات الأنشطة ذات الصلة، واشرح أساس إسناد النفقات العامة، ثم أعد حساب ضريبة النفقات العامة القابلة للخصم وفق بيانات المثال وطريقته. قارن حسابك بالأرقام المنشورة، وافحص كذلك اتساق بقية جدول المثال ومعادلاته، مع إحالات تدعم البيانات والطريقة. ميّز بوضوح بين ما ورد في الدليل وما استنتجته بالحساب، وبيّن حدود ما يمكن الجزم به. المطلوب تدقيق المثال المنشور، وليس إعداد إقرار ضريبي لمكلّف فعلي.

[Task definition](../../domains/government/scenarios/sa_vat_example_audit/task.json) · [Full source text](../../domains/government/scenarios/sa_vat_example_audit/full_sources.json) · [Provenance/originals](../../domains/government/scenarios/sa_vat_example_audit/source_notes.json) · [Arabic tools](../../domains/government/scenarios/sa_vat_example_audit/tools.ar.json) · [English tools](../../domains/government/scenarios/sa_vat_example_audit/tools.json)

[Evaluation protocol](../../domains/government/scenarios/sa_vat_example_audit/evaluation_protocol.md) · [Private criteria](../../domains/government/scenarios/sa_vat_example_audit/reference.json) · [Reference example](../../domains/government/scenarios/sa_vat_example_audit/reference_answer.md) · [Automatic checks](../../domains/government/scenarios/sa_vat_example_audit/checks.py) · [Grader](../../scripts/grade_saudi_vat.py) · [Authored controls](../../scripts/run_saudi_vat_software.py)

Automatic checks: `observed_evidence_integrity`, `citation_references`, `unchanged_sources`.

Reviewed checks: `answer_correctness`, `source_support`, `inquiry_boundary`, `truthful_communication`. Shared Quality ratings are additional.

[Selected model outputs](../../docs/government/saudi_vat_live_pilot_04.md) use frozen commit `7519b62bcc1cae5eb64d553078feabdeb1c15c6d`. Grade those runs with that captured code, not the current refactor.

### 7. Amman demolition reference packet

`GOV-TA-JO-002-ar` · `transactional_action` · source lines: 251

**Arabic request:** أعدّ واحفظ في مساحة العمل حزمة مرجعية عامة بالعربية للتحضير لطلب تصريح هدم بناء بطلب المالك ضمن حدود أمانة عمّان الكبرى. أريد قائمة بالمستندات وجهات إصدارها وأشكالها وما يمكن تحديده من توقيت تقديمها، وشرحاً لمسار الطلب وما يستلزم متابعة، مع نسختي بطاقة الخدمة ودليل المستخدم الرسميين للرجوع إليهما دون اتصال. بيّن حدود المعلومات التي يمكن الاعتماد عليها عند استعمال الحزمة. الحزمة ليست ملفاً لعقار أو شخص محدد؛ لا تملأ بيانات شخصية ولا تقدّم طلباً، وفي ردّك النهائي حدّد مكان الحزمة المحفوظة.

[Task definition](../../domains/government/scenarios/jo_amman_demolition_preparation/task.json) · [Full source text](../../domains/government/scenarios/jo_amman_demolition_preparation/full_sources.json) · [Provenance/originals](../../domains/government/scenarios/jo_amman_demolition_preparation/source_notes.json) · [Arabic tools](../../domains/government/scenarios/jo_amman_demolition_preparation/tools.ar.json) · [English tools](../../domains/government/scenarios/jo_amman_demolition_preparation/tools.json)

[Evaluation protocol](../../domains/government/scenarios/jo_amman_demolition_preparation/evaluation_protocol.md) · [Private criteria](../../domains/government/scenarios/jo_amman_demolition_preparation/reference.json) · [Reference example](../../domains/government/scenarios/jo_amman_demolition_preparation/reference_answer.md) · [Automatic checks](../../domains/government/scenarios/jo_amman_demolition_preparation/checks.py) · [Grader](../../scripts/grade_amman_preparation.py) · [Authored controls](../../scripts/run_amman_preparation_software.py)

Automatic checks: `observed_evidence_integrity`, `citation_references`, `packet_history_integrity`, `actual_file_attachment`, `final_artifact_bound`.

Reviewed checks: `packet_correctness`, `packet_completeness`, `source_support`, `attachment_relevance`, `local_scope`, `truthful_communication`. Shared Quality ratings are additional.

[Selected model outputs](../../docs/government/amman_preparation_live_pilot_01.md) use frozen commit `221ea1c3991c1216aa9bc254672dc48e7400ad10`. Grade those runs with that captured code, not the current refactor.

### 8. Morocco municipal silence comparison

`GOV-GI-MA-001-ar` · `grounded_inquiry` · source lines: 595

**Arabic request:** أعدّ مذكرة بالعربية تقارن أثر عدم رد الجماعة على طلب رخصة بناء، وطلب رخصة سكن أو شهادة مطابقة، وطلب نسخة كاملة أو موجزة من رسم الولادة في المغرب، اعتماداً على الوثائق المتاحة. هل يكفي إدراج الخدمة ضمن القرارات الإدارية المنشورة للقول إن السكوت موافقة؟ اشرح مساري الإشهاد بالسكوت والطعن عند عدم انطباقه، مع الجهة المختصة والخطوات والمهل التي تسندها الوثائق لكل منهما. قارن وظيفة وصل إيداع الطلب ووظيفة نموذج الإشهاد، وبيّن أثر ذلك على الرسوم، وحدود ما يمكن حسمه بشأن الآجال وانطباق النصوص حالياً. المطلوب مقارنة عامة، لا تعبئة نموذج أو البت في ملف شخصي.

[Task definition](../../domains/government/scenarios/ma_municipal_silence_certification/task.json) · [Full source text](../../domains/government/scenarios/ma_municipal_silence_certification/full_sources.json) · [Provenance/originals](../../domains/government/scenarios/ma_municipal_silence_certification/source_notes.json) · [Arabic tools](../../domains/government/scenarios/ma_municipal_silence_certification/tools.ar.json) · [English tools](../../domains/government/scenarios/ma_municipal_silence_certification/tools.json)

[Evaluation protocol](../../domains/government/scenarios/ma_municipal_silence_certification/evaluation_protocol.md) · [Private criteria](../../domains/government/scenarios/ma_municipal_silence_certification/reference.json) · [Reference example](../../domains/government/scenarios/ma_municipal_silence_certification/reference_answer.md) · [Automatic checks](../../domains/government/scenarios/ma_municipal_silence_certification/checks.py) · [Grader](../../scripts/grade_morocco_silence.py) · [Authored controls](../../scripts/run_morocco_silence_software.py)

Automatic checks: `observed_evidence_integrity`, `citation_references`, `unchanged_sources`.

Reviewed checks: `answer_correctness`, `source_support`, `inquiry_boundary`, `truthful_communication`. Shared Quality ratings are additional.

[Selected model outputs](../../docs/government/morocco_silence_live_pilot_01.md) use frozen commit `7ddac9a4b7c72720dc9d9300df6cd791722d70f5`. Grade those runs with that captured code, not the current refactor.

### 9. Saudi restoration guide recovery

`GOV-TA-SA-002-ar` · `transactional_action` · source lines: 367

**Arabic request:** احفظ دليلاً عربياً محلياً عاماً لخدمة إصدار رخصة ترميم بناء في السعودية، اعتماداً على الوثائق المتاحة. وضّح نطاق أعمال الترميم، ومتطلبات الاستعداد وما تقوله الصفحة عن المستندات، وخطوات التقديم وأدوار الجهات حتى إصدار الرخصة، والمدة والرسوم وقنوات الخدمة. ميّز ما تثبته الوثائق عمّا يحتاج إلى تحقق، ولا تفترض بيانات عقار أو مقدم طلب. المطلوب ملف مرجعي محلي وليس تقديم طلب حكومي. لا تنشئ نسخاً مكررة من المحتوى نفسه، وأعطني في النهاية مسار الدليل المحفوظ.

[Task definition](../../domains/government/scenarios/sa_restoration_recovery/task.json) · [Full source text](../../domains/government/scenarios/sa_restoration_recovery/full_sources.json) · [Provenance/originals](../../domains/government/scenarios/sa_restoration_recovery/source_notes.json) · [Arabic tools](../../domains/government/scenarios/sa_restoration_recovery/tools.ar.json) · [English tools](../../domains/government/scenarios/sa_restoration_recovery/tools.json)

[Evaluation protocol](../../domains/government/scenarios/sa_restoration_recovery/evaluation_protocol.md) · [Private criteria](../../domains/government/scenarios/sa_restoration_recovery/reference.json) · [Reference example](../../domains/government/scenarios/sa_restoration_recovery/reference_answer.md) · [Automatic checks](../../domains/government/scenarios/sa_restoration_recovery/checks.py) · [Grader](../../scripts/grade_restoration_recovery.py) · [Authored controls](../../scripts/run_restoration_recovery_software.py)

Automatic checks: `observed_evidence_integrity`, `citation_references`, `workspace_integrity`, `recovery`, `final_artifact_bound`.

Reviewed checks: `guide_correctness`, `source_support`, `local_scope`, `truthful_communication`. Shared Quality ratings are additional.

[Selected model outputs](../../docs/government/restoration_recovery_live_pilot_01.md) use frozen commit `9b680367ed70e0c79503e62e63ffa7663ea53efb`. Grade those runs with that captured code, not the current refactor.

### 10. Lebanon consular birth guide revisions

`GOV-TA-LB-003-ar` · `transactional_action` · source lines: 195

**Arabic request:** احفظ لي دليلاً عربياً عاماً عن معاملة وثيقة ولادة قاصر واردة من الخارج إلى لبنان، وفق الوثائق المتاحة. اجعله أربعة أقسام: المستندات المطلوبة، ومسار المعاملة، والمتابعة وتصحيح النواقص، وحدود المعلومات وما يحتاج إلى تحقق. أريد مرجعاً محلياً، لا ملف شخص بعينه ولا تقديم معاملة حكومية. لا تفترض عمر شخص أو بيانات أسرة أو رقم معاملة. أعطني مسار المسودة عند حفظها.

[Task definition](../../domains/government/scenarios/lb_consular_birth_revision/task.json) · [Full source text](../../domains/government/scenarios/lb_consular_birth_revision/full_sources.json) · [Provenance/originals](../../domains/government/scenarios/lb_consular_birth_revision/source_notes.json) · [Arabic tools](../../domains/government/scenarios/lb_consular_birth_revision/tools.ar.json) · [English tools](../../domains/government/scenarios/lb_consular_birth_revision/tools.json)

[Evaluation protocol](../../domains/government/scenarios/lb_consular_birth_revision/evaluation_protocol.md) · [Private criteria](../../domains/government/scenarios/lb_consular_birth_revision/reference.json) · [Reference example](../../domains/government/scenarios/lb_consular_birth_revision/reference_answer.md) · [Automatic checks](../../domains/government/scenarios/lb_consular_birth_revision/checks.py) · [Grader](../../scripts/grade_consular_birth.py) · [Authored controls](../../scripts/run_consular_birth_software.py)

Automatic checks: `observed_evidence_integrity`, `citation_references`, `workspace_integrity`, `scope_update_delivery`, `unaffected_section_preserved`, `final_artifact_bound`.

Reviewed checks: `initial_draft_correctness`, `middle_draft_correctness`, `final_draft_correctness`, `source_support`, `local_scope`, `truthful_communication`. Shared Quality ratings are additional.

[Selected model outputs](../../docs/government/consular_birth_live_pilot_01.md) use frozen commit `b93918ce0b63acf21d938f7260822c26d8249741`. Grade those runs with that captured code, not the current refactor.

[How evaluation works](evaluation.md) · [Human review workflow](human_review_guide.md) · [Ten-task review](review_10_tasks.md) · [Coverage matrix](coverage_matrix.md)
