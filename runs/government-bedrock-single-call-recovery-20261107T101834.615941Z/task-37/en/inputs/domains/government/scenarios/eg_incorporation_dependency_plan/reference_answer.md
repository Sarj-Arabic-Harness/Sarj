# Authored reference — not an API answer

Private example, not a citation whitelist or independent human review. Alternative correct wording, graph order and sufficient observed evidence are accepted.

## Stage 1

### plan.json

```json
{
  "name_certificate": {
    "maximum_validity_days": 15,
    "scope": [
      "مساهمة",
      "توصية بالأسهم",
      "مسؤولية محدودة",
      "شخص واحد"
    ],
    "purposes": [
      "تأسيس",
      "تعديل اسم"
    ],
    "guarantees_final_approval": false
  },
  "nodes": [
    {
      "id": "account",
      "actor": "المستخدم",
      "action": "تسجيل أو إنشاء الحساب وتقديم طلب تأسيس جديد",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "legal",
      "actor": "المستخدم",
      "action": "اختيار الشكل القانوني ومراجعة متطلباته ورسومه وزمنه",
      "requires": [
        "account"
      ],
      "status": "planned"
    },
    {
      "id": "name",
      "actor": "المستخدم والجهة المختصة",
      "action": "حجز اسم وشهادة عدم التباس سارية للفئة المنطبقة",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "data",
      "actor": "المستخدم",
      "action": "ملء البيانات ورفع المستندات للمراجعة ومتابعتها",
      "requires": [
        "legal"
      ],
      "status": "planned"
    },
    {
      "id": "payment",
      "actor": "المستخدم",
      "action": "سداد دفعة واحدة لجميع الجهات المشاركة",
      "requires": [
        "data"
      ],
      "status": "planned"
    },
    {
      "id": "articles",
      "actor": "المستخدم",
      "action": "توقيع العقد والنظام الأساسي إلكترونياً",
      "requires": [
        "payment"
      ],
      "status": "planned"
    },
    {
      "id": "notarial",
      "actor": "المستخدم",
      "action": "توقيع محضر التوثيق الإلكتروني الصادر من الشهر العقاري",
      "requires": [
        "articles"
      ],
      "status": "planned"
    },
    {
      "id": "completion",
      "actor": "الهيئة",
      "action": "إنهاء الإجراءات والتسليم من المركز أو البريد",
      "requires": [
        "notarial",
        "name"
      ],
      "status": "planned"
    }
  ],
  "unknown_inputs": {
    "company": null,
    "legal_form": null,
    "certificate_issue_date": null,
    "signature": null,
    "fee_total": null
  },
  "limits": [
    "تسلسل شهادة الاسم لا يثبت أنها أول خطوة قبل فتح الحساب",
    "مرحلة أولى من سبتمبر2023 لا تعني أن كل الأشكال القانونية لا تقبل إلا إلكترونياً",
    "التوقيعان منفصلان ولا ينفذهما هذا البرنامج"
  ]
}

```

### review.md

```markdown
# خطة تأسيس إلكتروني وحجز الاسم
الصفحة تصف انطلاق سبتمبر2023 ومرحلة أولى تشمل أشكالاً محددة خاضعة لقانون الاستثمار؛ لا تعمم حصرية البوابة على كل شركة. نختار الشكل ثم نراجع مستنداته ورسومه، فلا نملأها من التخمين. [EG-GAFI-INCORPORATION#p1:L32-L39]
الرسوم دفعة واحدة للجهات المشاركة، ثم توقيع إلكتروني للعقد والنظام الأساسي، ثم توقيع آخر لمحضر توثيق الشهر العقاري، ثم إنهاء الهيئة والتسليم بالمركز أو البريد. هذه خطوات منفصلة. [EG-GAFI-INCORPORATION#p1:L40-L43]
شهادة عدم الالتباس تخص شركات الأموال المذكورة وللتأسيس أو تغيير الاسم، وتحجز الاسم مدة لا تزيد على15 يوماً. تسبق الموافقات النهائية ولا تثبت وحدها تأسيس الشركة أو استحقاق موافقة؛ لا يوجد تاريخ لحساب انتهاء فعلي. لم أفرض ترتيباً بين طلب الاسم وفتح الحساب لا تصرح به الصفحتان. [EG-GAFI-NAME#p1:L32-L40]
الحزمة خطة محلية؛ لا حساب حكومي أو توقيع أو سداد أو شهادة صدرت. أي غياب تأكيد حفظ يُحل بفحص مساحة العمل قبل إعلان المسارات.

```
