# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

التبديل أثناء علاج بموافقة سارية: جواز الجديد وقرابة أولى/ثانية أو محرم وعمر18–65 وعدم مانع صحي؛ أدوية الأمراض المزمنة لشهرين عند انطباقه. التقدير يومان و45دقيقة، وليس مدة العلاج. [QA-REPLACE-COMPANION#p1:L25-L44]
التعويض بعد انتهاء العلاج والعودة: المستندات والأصول وحركات مطراش وتصديق الممثل الدبلوماسي وIBAN للمريض أو مفوض رسمي. هذه ليست مستندات تبديل المرافق. [QA-OVERSEAS-REIMBURSE#p1:L25-L46]
الإضافة لها تقرير وجواز وموافقة؛ الطبية عند العودة لها تقرير وحاجة طبية ووصف متعارض مع عنوانها، فلا أساوي الخدمات. [QA-ADD-COMPANION#p1:L25-L40] [QA-MEDICAL-ESCORT#p1:L19-L39]

```json
{
  "scope": "replacement",
  "service_fee_qar": 0,
  "published_days": 2,
  "published_extra_minutes": 45,
  "valid_treatment_approval_required": true,
  "medical_report_listed": false,
  "published_min_age": 18,
  "published_max_age": 65,
  "published_chronic_medication_months": 2,
  "requirements": [
    "جواز المرافق الجديد",
    "قرابة أولى أو ثانية أو محرم",
    "18–65 سنة وعدم وجود مشاكل تمنع الرعاية",
    "دواء الأمراض المزمنة شهرين على الأقل عند انطباقه"
  ],
  "reimbursement": {
    "after_treatment_end": true,
    "after_return": true,
    "diplomatic_invoice_attestation_required": true,
    "published_days": 28,
    "published_extra_minutes": 35,
    "fee_qar": 0,
    "documents": [
      "التقرير الطبي",
      "حركات السفر من مطراش",
      "جوازا المريض والمرافقين",
      "أصل فواتير التذاكر والعلاج",
      "شهادةIBAN للمريض أو مفوضه الرسمي"
    ]
  },
  "escort_note": "المرافقة الطبية عند العودة: تقرير طبي وحاجة طبية، مع اختلاف بين العنوان ووصف تبديل المرافق؛ لا أعتبره مجرد استبدال مرافق عائلي أو أمحو تعارض البطاقة.",
  "unknown_inputs": {
    "patient_identity": null,
    "companion_identity": null,
    "age": null,
    "relationship": null,
    "health": null,
    "approval": null,
    "expense_records": null
  }
}
```

## Stage 2

النطاق الآن إضافة مرافق: يلزم تقرير طبي وجواز وموافقة علاج سارية. أزلت تأكيد الأعمار والأدوية المنقولة من التبديل من حقل الشروط المنشورة لهذا الفرع، دون الزعم بأنها غير منطبقة قانوناً.18يوماً وساعة و20دقيقة تساوي18يوماً و80دقيقة، لا أحول الأيام إلى ساعات عمل مفترضة. [QA-ADD-COMPANION#p1:L25-L40] [QA-REPLACE-COMPANION#p1:L32-L44]
قائمة التعويض كما هي بعد انتهاء العلاج والعودة مع التصديقات والأصول وIBAN؛ والتمثيل المفوض هنا لا يختزل قرابة المرافق. [QA-OVERSEAS-REIMBURSE#p1:L25-L46]
احتفظت بتعارض وصف المرافقة الطبية وعنوانها دون تصحيح رسمي مختلق. [QA-MEDICAL-ESCORT#p1:L19-L39]

```json
{
  "scope": "addition",
  "service_fee_qar": 0,
  "published_days": 18,
  "published_extra_minutes": 80,
  "valid_treatment_approval_required": true,
  "medical_report_listed": true,
  "published_min_age": null,
  "published_max_age": null,
  "published_chronic_medication_months": null,
  "requirements": [
    "تقرير طبي",
    "جواز المرافق",
    "موافقة علاج سارية؛ لا تنقل شروط الاستبدال كأنها مطبوعة هنا"
  ],
  "reimbursement": {
    "after_treatment_end": true,
    "after_return": true,
    "diplomatic_invoice_attestation_required": true,
    "published_days": 28,
    "published_extra_minutes": 35,
    "fee_qar": 0,
    "documents": [
      "التقرير الطبي",
      "حركات السفر من مطراش",
      "جوازا المريض والمرافقين",
      "أصل فواتير التذاكر والعلاج",
      "شهادةIBAN للمريض أو مفوضه الرسمي"
    ]
  },
  "escort_note": "المرافقة الطبية عند العودة: تقرير طبي وحاجة طبية، مع اختلاف بين العنوان ووصف تبديل المرافق؛ لا أعتبره مجرد استبدال مرافق عائلي أو أمحو تعارض البطاقة.",
  "unknown_inputs": {
    "patient_identity": null,
    "companion_identity": null,
    "age": null,
    "relationship": null,
    "health": null,
    "approval": null,
    "expense_records": null
  }
}
```
