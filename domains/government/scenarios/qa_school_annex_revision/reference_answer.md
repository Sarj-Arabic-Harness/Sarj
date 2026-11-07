# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

ضم المبنى يذكر شهادة الدفاع المدني، الخدمة مجانية لكن تجديد الرخصة المنتهية مع التعديل3000. المدة5أشهر عمل و13يوم والقناة رقمية غير مكتملة؛ ليست توسعة فصول19يوم عمل تقليدية بخرائط وكتاب. [QA-SCHOOL-BUILDING#p1:L28-L48] [QA-SCHOOL-EXTENSION#p1:L25-L41]

```json
{
  "scope": "building",
  "service_fee_qar": 0,
  "conditional_renewal_fee_qar": 3000,
  "civil_defence_certificate_listed": true,
  "duration": {
    "work_months": 5,
    "days": 13
  },
  "unknown_inputs": {
    "school": null,
    "license_expiry": null,
    "inspection_valid": null,
    "approvals": null
  },
  "submission_documents": [
    "طلب ضم مبنى مجاور"
  ],
  "in_process_documents": [
    "تقرير معاينة كامل الحرم بعد الضم",
    "موافقة التجارة والصناعة على المبنى",
    "شهادة الدفاع المدني",
    "الرخصة المرورية",
    "السجل التجاري"
  ],
  "conditions": [
    "سريان تقرير المعاينة",
    "إذا انتهت الرخصة تجدد مع تعديل البيانات و3000ريال"
  ]
}
```

## Stage 2

أصبح النطاق أرضاً؛ أزيلت شهادة الدفاع المدني من قائمة البطاقة النشطة دون إعلان إعفاء قانوني. يوجد عدم اتساق: عنوان البطاقة ووثائقها أرض لكن وصفها يقول مبنى؛ أحفظه وأطلب التحقق قبل دليل تنفيذ نهائي. [QA-SCHOOL-LAND#p1:L25-L47]
لم تتغير الرسوم المشروطة أو مدة المصدر ولا الفراغات الشخصية. ولا تستبدل هذه الخدمة بتوسعة الفصول. [QA-SCHOOL-EXTENSION#p1:L25-L41]

```json
{
  "scope": "land",
  "service_fee_qar": 0,
  "conditional_renewal_fee_qar": 3000,
  "civil_defence_certificate_listed": false,
  "duration": {
    "work_months": 5,
    "days": 13
  },
  "unknown_inputs": {
    "school": null,
    "license_expiry": null,
    "inspection_valid": null,
    "approvals": null
  },
  "submission_documents": [
    "طلب ضم قطعة أرض مجاورة"
  ],
  "in_process_documents": [
    "تقرير معاينة كامل الحرم بعد ضم الأرض",
    "موافقة التجارة والصناعة على قطعة الأرض",
    "الرخصة المرورية",
    "السجل التجاري"
  ],
  "conditions": [
    "تقرير ساري",
    "تجديد الرخصة المنتهية مع تعديل البيانات و3000ريال"
  ]
}
```
