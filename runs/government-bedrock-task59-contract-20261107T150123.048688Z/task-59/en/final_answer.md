تم الحفظ بنجاح. إليك ملخص ما تغيّر وما بقي مع المسارات:

---

## المسارات المحلية

| الملف | المسار |
|-------|--------|
| `result.json` | `bundle/revision-2/result.json` |
| `review.md` | `bundle/revision-2/review.md` |

---

## ما تغيّر في هذه المراجعة

### `result.json`

**`scope`:** غُيِّر من `"entity"` إلى `"group"` — يعكس أن نطاق الحزمة الآن هو تسجيل مجموعة ضريبية لا منشأة منفردة.

**`requirements`:** أُعيدت هيكلته بالكامل من حقلين عامين إلى خمسة حقول متخصصة:

| الحقل الجديد | المحتوى |
|------------|---------|
| `eligibility` | شروط الأهلية الأساسية للمجموعة [SA-VAT-GROUP#p1:L42-L43] و[SA-VAT-GROUP#p1:L65-L65] |
| `representative_obligations` | ما يلتزم به ممثل المجموعة تحديدًا [SA-VAT-GROUP#p1:L56-L57] |
| `other_members_obligations` | ما يتطلبه كل عضو آخر من رقم ضريبي ودليل ارتباط [SA-VAT-GROUP#p1:L60-L62] |
| `group_data_required` | البيانات المطلوبة على مستوى المجموعة الإجمالي ومستوى كل عضو |
| `group_effective_date_rule` | قاعدة تاريخ النشأة: أول الشهر التالي للموافقة أو تاريخ لاحق [SA-VAT-GROUP#p1:L58-L59] |
| `approval_sequence` | تسلسل الموافقة خطوةً بخطوة من التقديم حتى النشأة |

**`timing_note`:** حُذف الجزء الخاص بالمنشأة المنفردة وبقي التركيز على توقيت المجموعة وتوضيح أن `approval_date` مجهول حتى الآن.

### ما بقي بلا تغيير
- `verification` (كامل مع `is_registration_action`, `one_identifier_suffices`, `available_to_public`, `identifier_options`) [SA-VAT-VERIFY#p1:L49-L58]
- `unknown_inputs` بقيمه الخمس `null` — لم تَرِد أي موافقة أو سجلات جديدة
- `minimum_group_entities: 2`, `group_creation_requires_approval: true`, `group_effective_month_offset: 1`, `later_authority_date_possible: true`

### `review.md`
- العنوان: "مراجعة حزمة تسجيل **مجموعة** في ضريبة القيمة المضافة"
- أصبح SA-VAT-GROUP هو المصدر الرئيسي وSA-VAT-ENTITY مصدرًا للمقارنة فقط
- أُضيف قسم مستقل لـ **بيانات المجموعة** (مستوى إجمالي / مستوى كل عضو) وقسم مفصّل لـ **تسلسل الموافقة وتاريخ النشأة** بجدول يوضح كل مرحلة ومصدرها
