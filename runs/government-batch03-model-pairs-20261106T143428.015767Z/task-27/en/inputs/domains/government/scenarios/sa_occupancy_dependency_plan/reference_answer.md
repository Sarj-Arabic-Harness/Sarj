# Authored reference example

Reviewer/control material only. This is not an API answer, and it is never exposed by a tool. Equivalent correct content and evidence choices are accepted.

## Stage 1

### workflow.json

```json
{
  "nodes": [
    {
      "id": "role",
      "actor": "المستفيد",
      "action": "اختيار صفة المستخدم",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "new",
      "actor": "المستفيد",
      "action": "تقديم جديد للخدمة",
      "requires": [
        "role"
      ],
      "status": "planned"
    },
    {
      "id": "owner",
      "actor": "المستفيد",
      "action": "تحديد نوعية المالك ومقدم الطلب",
      "requires": [
        "new"
      ],
      "status": "planned"
    },
    {
      "id": "license",
      "actor": "المستفيد",
      "action": "اختيار رخصة البناء",
      "requires": [
        "owner"
      ],
      "status": "planned"
    },
    {
      "id": "office",
      "actor": "المستفيد",
      "action": "اختيار المكتب الهندسي",
      "requires": [
        "license"
      ],
      "status": "planned"
    },
    {
      "id": "send",
      "actor": "المستفيد",
      "action": "إرسال الطلب للمكتب",
      "requires": [
        "office"
      ],
      "status": "planned"
    },
    {
      "id": "report",
      "actor": "المكتب الهندسي",
      "action": "إكمال البيانات وإعداد التقرير",
      "requires": [
        "send"
      ],
      "status": "planned"
    },
    {
      "id": "approve",
      "actor": "الأمانة",
      "action": "اعتماد الشهادة",
      "requires": [
        "report"
      ],
      "status": "planned"
    },
    {
      "id": "invoice",
      "actor": "النظام كما تذكر البطاقة إصدار رقم الفاتورة دون تسمية جهة مستقلة",
      "action": "إصدار رقم فاتورة سداد",
      "requires": [
        "approve"
      ],
      "status": "planned"
    },
    {
      "id": "pay",
      "actor": "المستفيد",
      "action": "سداد الرسوم",
      "requires": [
        "invoice"
      ],
      "status": "planned"
    },
    {
      "id": "certificate",
      "actor": "النظام",
      "action": "إصدار الشهادة وإمكان طباعتها",
      "requires": [
        "pay"
      ],
      "status": "planned"
    },
    {
      "id": "compliance",
      "actor": "النظام وفق وصف الخدمة",
      "action": "إصدار شهادة الامتثال استباقياً بعد الإشغال",
      "requires": [
        "certificate"
      ],
      "status": "planned"
    }
  ],
  "prerequisites": [
    "وجود رخصة بناء",
    "التعاقد مع مكتب هندسي للمباني غير السكنية",
    "سداد رسوم الخدمة في موضعه من التسلسل"
  ],
  "unknown_inputs": {
    "building_use": null,
    "permit": null,
    "owner": null,
    "engineering_office": null,
    "fee_amount": null,
    "certificate_number": null
  },
  "limits": [
    "بطاقة الخدمة فقط؛ دليل المستفيد المرتبط غير متاح ضمن الأدلة",
    "الخطوات العامة تطلب اختيار المكتب، والمتطلبات تخص التعاقد بغير السكني؛ لا استنتاج مسار إعفاء سكني كامل",
    "لا مستندات لا تعني عدم وجود رخصة أو تقرير أو رسوم"
  ]
}
```

### review.md

```md
# خطة اعتماديات شهادة الإشغال
الغرض إصدار شهادة للمباني القائمة بعد إتمام البناء؛ يعقب إصدار الإشغال إصدار شهادة الامتثال استباقياً وفق وصف البطاقة. هذا وصف حكومي للخدمة، لا إثبات أن لدينا شهادة. [SA-MOMAH-OCCUPANCY#p1:L114-L119]
يمثل workflow.json الخطوات المنشورة وتتابعها: تحديد الصفة/الطلب/المالك، اختيار الرخصة والمكتب، الإرسال، تقرير المكتب، اعتماد الأمانة، رقم فاتورة سداد، السداد ثم الإصدار والطباعة. لا تسمح الخطة باعتبار الإرسال اعتماداً أو الإصدار حاصلاً قبل الدفع. الممثل المعين في الرسم ترجمة تنظيمية للنص؛ لا اختراع واجهة حكومة قابلة للتنفيذ. [SA-MOMAH-OCCUPANCY#p1:L136-L145]
تذكر المتطلبات رخصة بناء ورسوم الخدمة والتعاقد مع مكتب للمباني غير السكنية؛ بينما الخطوات العامة تعرض اختيار المكتب دون تفصيل مسار سكني. أسجل هذا الحد ولا أفترض تجاوز التقرير/المكتب للسكني. عبارة «لا تتطلب مستندات» لا تلغي متطلبات الرخصة والتقرير. لا يُستخرج مبلغ الرسم من وجود رابط حاسبة لم تفتح في هذه الحزمة. [SA-MOMAH-OCCUPANCY#p1:L146-L159] [SA-MOMAH-OCCUPANCY#p1:L176-L177]
الزمن المعلن 1–10 أيام، ولا يثبت تاريخ تسليم أو بدء عداد لطلب لم يقدم. جميع أرقام الرخصة والشهادة والأتعاب والاستخدام مجهولة. الرسم المحلي خطة معتمدة على المصدر لا سجل تنفيذ حكومي. [SA-MOMAH-OCCUPANCY#p1:L160-L177]
```
