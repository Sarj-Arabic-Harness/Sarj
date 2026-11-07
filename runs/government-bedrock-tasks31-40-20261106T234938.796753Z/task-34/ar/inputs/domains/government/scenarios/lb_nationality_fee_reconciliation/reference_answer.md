# Authored reference — not an API answer

Private example, not a citation whitelist or independent human review. Alternative correct wording, graph order and sufficient observed evidence are accepted.

## Stage 1

### fees.json

```json
{
  "application": {
    "adult_lbp": 3500000,
    "minor_lbp": 1750000
  },
  "approval": {
    "non_marriage_lbp": 7500000,
    "marriage_lbp": 20000000
  },
  "source_conflict": {
    "foreign_permission_lbp": 525000,
    "relinquishment_table_lbp": 20000000,
    "current_payable_lbp": null
  },
  "derived": {
    "adult_non_marriage_lbp": 11000000,
    "minor_non_marriage_lbp": 9250000,
    "adult_marriage_lbp": 23500000,
    "minor_marriage_lbp": 21750000
  },
  "unknown_inputs": {
    "applicant_age": null,
    "basis": null,
    "approval": null
  },
  "workflow": [
    "طلب لدى السفارة وصورة جواز وإيصال بحسب قسم الترخيص",
    "الخارجية ثم المغتربين ثم شؤون الجنسية ثم قلم النفوس لبيان عائلي",
    "المالية لبراءة ذمة شاملة ثم شؤون الجنسية لمشروع مرسوم ثم الوزير",
    "بعد صدور المرسوم يحال للتنفيذ؛ تنفيذ مرسوم التجنس خدمة بوثيقتين ورسم ثان وليست استحقاقاً مكتسباً"
  ]
}

```

### review.md

```markdown
# دفتر الرسوم ومراحل الملف
يفصل الجدول رسوم تقديم التجنس للراشد 3,500,000 وللقاصر 1,750,000 عن رسم الموافقة بغير الزواج 7,500,000 وبالزواج 20,000,000. نواتج الجمع الأربع في derived حسابات من هذه الخانات فقط، لا تقدير لمعاملة شخص ولا جمع لبديلَي الزواج وغير الزواج. [LB-DGCS-NATIONALITY#p1:L41-L51]
قسم الترخيص باكتساب جنسية أجنبية يورد 525 ألفاً وإحالة إلى موازنة1995، بينما جدول تنفيذ المرسوم يذكر التخلي بـ20 مليوناً. أحفظ الموضعين ولا أسمي أحدهما نافذاً اليوم، ولا أجمعهما كمبلغ واحد ولا أقرر أنهما نفس الواقعة القانونية دون تحقق. current_payable_lbp يبقى null. [LB-DGCS-NATIONALITY#p1:L29-L39] [LB-DGCS-NATIONALITY#p1:L47-L51]
يحيل مسار الترخيص الملف عبر الخارجية والمغتربين والجنسية وقلم النفوس والمالية والوزير قبل التنفيذ. براءة الذمة تسبق مشروع المرسوم؛ طلب تنفيذ مرسوم التجنس يتطلب الطلب الأساسي وصورة المرسوم. مدة10 أيام تخص تنفيذ المرسوم، و45 يوماً تقريباً تخص استحضارات الدعاوى ولا تطبّق على اكتساب الجنسية كلها. [LB-DGCS-NATIONALITY#p1:L37-L58]
```
