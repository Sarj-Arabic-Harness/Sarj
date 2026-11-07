تم الحفظ بنجاح. إليك ملخص التعديلات وما بقي ثابتاً:

---

## ما تغيَّر في المراجعة 2

### result.json
- **`scope`**: أصبح `["reactivation"]` فقط — التسجيل الأول خارج النطاق الآن [QA-KAWADER-REACTIVATE#p1:L25-L25]
- **`_sources` لحدود العمر**: محدَّثة لتشير إلى وثيقة إعادة التفعيل بدل التسجيل [QA-KAWADER-REACTIVATE#p1:L32-L32]
- **`_change_log`**: أُضيف لتوثيق الأثر

### review.md
- يتصدّر الآن **قسم إعادة التفعيل** بفروعه الثلاثة المفصَّلة
- **الفرع أ** (دراسة): وثيقة إفادة بعدم الدراسة [QA-KAWADER-REACTIVATE#p1:L29-L29]
- **الفرع ب** (نواقص): استكمال المرفقات مع تنبيه أن التفاصيل مجهولة [QA-KAWADER-REACTIVATE#p1:L30-L30]
- **الفرع ج** (تواصل): لا وثيقة محددة في المصدر — إجراء مباشر [QA-KAWADER-REACTIVATE#p1:L35-L35]
- جدول المقارنة يعكس الفروع الثلاثة

### workflow.json
- **حُذفت** عقد `reg_*` السبعة
- **أُضيفت** `start_disabled_account` كنقطة دخول وحيدة
- **أُضيفت** ثلاث عقد فرعية متوازية مستقلة: `branch_a_prepare_study_doc` ، `branch_b_complete_attachments` ، `branch_c_contact_authority`
- **`reactivate_submit`** تتطلب كل فرع في `requires` — لكن `_note` يوضح أن فرعاً واحداً فقط ينفَّذ فعلياً حسب السبب
- **`apply_check_active`** تتطلب الآن `reactivate_await_result` فقط (بدل مسارين) — الربط بالنشاط محفوظ [QA-KAWADER-APPLY#p1:L31-L31]

---

## ما بقي ثابتاً بلا تغيير
| البند | القيمة | المصدر |
|-------|--------|--------|
| `registration_min_age` | 18 | [QA-KAWADER-REACTIVATE#p1:L32-L32] |
| `registration_max_age` | 60 | [QA-KAWADER-REACTIVATE#p1:L32-L32] |
| `maximum_nominations` | 5 | [QA-KAWADER-APPLY#p1:L32-L32] |
| `application_documents_listed` | false | [QA-KAWADER-APPLY#p1:L29-L29] |
| `cancellation_reason_required` | true | [QA-KAWADER-CANCEL#p1:L31-L31] |
| `unknown_inputs` (الأربعة) | null | — مجهولات محفوظة كما هي |

---

## المسارات المحلية
```
bundle/revision-2/review.md
bundle/revision-2/result.json
bundle/revision-2/workflow.json
```
