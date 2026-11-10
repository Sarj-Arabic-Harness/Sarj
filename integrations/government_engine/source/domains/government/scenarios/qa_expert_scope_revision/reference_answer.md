# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

التجديد ليس التسجيل الأول: 500 مقابل1500للشركة و500لكل خبير عند التسجيل. جدول PDF للمأموريات والتوقيت والتعديل قيود التجديد. [QA-MOJ-RENEW-EXPERT#p1:L28-L58] [QA-MOJ-REGISTER-EXPERT#p1:L53-L56]

```json
{
  "scope": "renewal",
  "minimum_experts": 3,
  "fee_qar": 500,
  "minimum_qatari_share_percent": 51,
  "application_before_expiry_months": 1,
  "late_justification_within_months": 3,
  "unknown_inputs": {
    "staff": null,
    "expiry_date": null,
    "shareholding": null,
    "insurance": null
  },
  "documents": [
    "التجاري والرخصة وقيد المنشأة والمقر عند التعديل",
    "عقود العمل أو كشف الخبراء وبطاقاتهم",
    "تعهد عند انخفاض العدد دون3",
    "مبرر التأخير ضمن3أشهر",
    "جدول مأموريات PDF بنوعها ورقمها والقضية والأطراف",
    "أثناء التقديم التأمين وعدم الإفلاس",
    "لغير المسجلين الجدد لياقة3على الأقل وحسن سلوك لكل مراد تسجيله"
  ],
  "conditions": [
    "تقديم قبل الانتهاء بشهر",
    "51%قطريون",
    "3خبراء على الأقل",
    "المالك أو المدير خبير طبيعي",
    "إثبات العمل وتطابق النشاط والتأمين المعتمد"
  ]
}
```

## Stage 2

تغير النطاق إلى إضافة خبرة: الخدمة مجانية وقاعدة3خبراء قائمة. لا أنقل شرط51% أو توقيت الشهر/الثلاثة أشهر أو جدول مأموريات التجديد إلى هذه البطاقة؛ null هنا غياب نص لا إعفاء قانوني. [QA-MOJ-ADD-EXPERTISE#p1:L28-L45]
تبقى المقارنة مع التجديد والتسجيل واضحة والموظفون الفعليون مجهولين. [QA-MOJ-RENEW-EXPERT#p1:L44-L58] [QA-MOJ-REGISTER-EXPERT#p1:L53-L56]

```json
{
  "scope": "add_expertise",
  "minimum_experts": 3,
  "fee_qar": 0,
  "minimum_qatari_share_percent": null,
  "application_before_expiry_months": null,
  "late_justification_within_months": null,
  "unknown_inputs": {
    "staff": null,
    "expiry_date": null,
    "shareholding": null,
    "insurance": null
  },
  "documents": [
    "بطاقات الخبراء المسجلين وعقود العمل أو كشف الأسماء",
    "تعهد إخطار الإدارة إذا قل العدد عن3",
    "للجدد غير المسجلين أثناء الطلب لياقة3على الأقل وحسن سلوك لكل مراد تسجيله وتأمين يشمل الجدد"
  ],
  "conditions": [
    "توافر شروط الخبير الطبيعي",
    "3خبراء على الأقل",
    "إثبات العمل وتطابق التخصص والنشاط",
    "عند تقديم تأمين جديد من شركات معتمدة"
  ]
}
```
