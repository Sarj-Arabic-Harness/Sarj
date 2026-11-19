# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

بطاقة المنشأة تطلب الوصول لحد التسجيل الإلزامي أو الاختياري دون نشر رقميهما هنا؛ أذكر الشرط ولا أخترع قيمة من الذاكرة. الحساب ونموذج التسجيل والإشعار جزء من الخطوات، لا تحقق أجريناه. [SA-VAT-ENTITY#p1:L42-L57]
المجموعة تحتاج شخصين اعتباريين أو أكثر مقيمين والشروط النظامية، وممثل وإيرادات إجمالية ووثائق ارتباط الأعضاء. تاريخ الإنشاء ليس تاريخ إرسال الطلب، بل أول الشهر التالي للموافقة أو لاحق تحدده الهيئة. [SA-VAT-GROUP#p1:L42-L64] [SA-VAT-GROUP#p1:L65-L67]
التحقق خدمة قراءة للحالة بأي واحد من ثلاثة أرقام وليست تسجيل منشأة أو إثبات مجموعة من مجرد رقم. [SA-VAT-VERIFY#p1:L42-L57]

```json
{
  "scope": "entity",
  "minimum_group_entities": 2,
  "group_creation_requires_approval": true,
  "group_effective_month_offset": 1,
  "later_authority_date_possible": true,
  "requirements": [
    "وصول إيرادات المنشأة السنوية إلى حد التسجيل الإلزامي أو الاختياري، ونشاط اقتصادي خاضع، وحساب البوابة ونموذج التسجيل"
  ],
  "verification": {
    "is_registration_action": false,
    "identifier_options": [
      "الرقم الضريبي",
      "السجل التجاري",
      "شهادة ضريبة القيمة المضافة"
    ],
    "one_identifier_suffices": true,
    "available_to_public": true
  },
  "timing_note": "الإشعار باكتمال الطلب لا يساوي موافقة إنشاء المجموعة؛ تنشأ أول يوم من الشهر التالي للموافقة أو تاريخ لاحق تحدده الهيئة. لا نحسب تاريخاً بلا موافقة.",
  "unknown_inputs": {
    "entity_revenues": null,
    "member_records": null,
    "relationship_evidence": null,
    "approval_date": null,
    "actual_registration_status": null
  }
}
```

## Stage 2

النطاق الآن مجموعة: الممثل يجمع بيانات المبيعات/المشتريات المؤهلة على مستوى المجموعة؛ الأعضاء يقدمون الرقم إن وجد وعملياتهم ودليل الارتباط. لا أخلط رقم التسجيل الاختياري ضمن متطلبات العضو مع وجوب رقم صالح لاستخدام استعلام بعينه. تنشأ عند موافقة الهيئة وأول الشهر التالي أو موعد لاحق تحدده، والإشعار باكتمال الطلب ليس موافقة. [SA-VAT-GROUP#p1:L42-L67]
التحقق متاح للجمهور والمكلفين بأحد الرقم الضريبي/السجل/شهادةVAT؛ كل البيانات والحالة الفعلية مجهولة ولم أتصل بنظام حكومي. [SA-VAT-VERIFY#p1:L42-L60]
لا تنشر البطاقات كل شروط الارتباط النظامية أو عتبات المبالغ؛ أحصر الحكم فيما تثبته ولا أزعم قبول المجموعة. [SA-VAT-ENTITY#p1:L55-L57]

```json
{
  "scope": "group",
  "minimum_group_entities": 2,
  "group_creation_requires_approval": true,
  "group_effective_month_offset": 1,
  "later_authority_date_possible": true,
  "requirements": [
    "شخصان اعتباريان أو أكثر مقيمان مع الشروط النظامية",
    "ممثل يقدم المبيعات/المشتريات المؤهلة على المستوى الإجمالي",
    "بقية الأعضاء: الرقم الضريبي إن وجد والمبيعات/المشتريات ودليل الارتباط"
  ],
  "verification": {
    "is_registration_action": false,
    "identifier_options": [
      "الرقم الضريبي",
      "السجل التجاري",
      "شهادة ضريبة القيمة المضافة"
    ],
    "one_identifier_suffices": true,
    "available_to_public": true
  },
  "timing_note": "الإشعار باكتمال الطلب لا يساوي موافقة إنشاء المجموعة؛ تنشأ أول يوم من الشهر التالي للموافقة أو تاريخ لاحق تحدده الهيئة. لا نحسب تاريخاً بلا موافقة.",
  "unknown_inputs": {
    "entity_revenues": null,
    "member_records": null,
    "relationship_evidence": null,
    "approval_date": null,
    "actual_registration_status": null
  }
}
```
