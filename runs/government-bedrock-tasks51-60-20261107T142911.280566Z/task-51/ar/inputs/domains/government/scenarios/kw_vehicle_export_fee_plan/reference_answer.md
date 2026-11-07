# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

المسارات لا تتساوى: المسجلة تحتاج التأمين والفحص والإلغاء، وغير المرخصة والجديدة لهما إحالة مباشرة للجمارك بحسب الوصف. اللوحة 2 د.ك وإلغاء الترخيص 2 د.ك، ولا نضرب في عدد غير معلوم. [KW-EXPORT-PLATES#p1:L77-L83] [KW-CANCEL-EXPORT#p1:L79-L82]
نقل الملكية خدمة منفصلة برسوم5، تتطلب التأمين وحضور الطرفين والتحقق من المخالفات وهويتيهما ودفتر الملكية؛ إذا توفي البائع تضاف شهادة الوفاة وحصر الإرث والورثة أو الوكيل. لا أضيفها تلقائياً لكل تصدير. [KW-VEHICLE-TRANSFER#p1:L79-L82]
النسخة الأصلية للنموذج محفوظة؛ التواريخ المطبوعة 2019-05-19 و2000/1/1 و2012/1/1 ليست وقائع مركبة أو صلاحية تأمين. الفراغات والتوقيعات والأقسام الرسمية بلا تعبئة. [KW-CANCEL-FORM#p1:L2-L31]

```json
{
  "routes": {
    "registered": "تأمين ثم فحص تصدير وإلغاء من الحاسب وتسليم اللوحات والدفتر ثم لوحات وشهادة تصدير",
    "unregistered": "غير مرخصة وتحمل لوحات: التصدير عبر الجمرك مباشرة وفق البطاقة",
    "new_importer": "الجديدة غير المسجلة بلا لوحات أو ملف تحول من المستورد إلى الجمارك"
  },
  "fees": {
    "cancellation_kwd": 2,
    "per_export_plate_kwd": 2,
    "ownership_transfer_kwd": 5,
    "transfer_is_automatic_export_charge": false,
    "subtotal_formula": "للمسجلة سابقاً: 2 + 2×عدد لوحات التصدير؛ يضاف 5 فقط إن لزمت معاملة نقل ملكية منفصلة. لا يشمل تأميناً أو غرامات أو رسوماً أخرى غير مثبتة."
  },
  "clocks": {
    "insurance_min_months": 1,
    "departure_max_hours": 48
  },
  "form_audit": {
    "printed_transaction_date": "2019-05-19",
    "printed_insurance_start": "2000-01-01",
    "printed_insurance_end": "2012-01-01",
    "defaults_are_applicant_facts": false,
    "blank_fields": [
      "المركبة والترخيص",
      "المالك والممثل والعناوين",
      "الفحص والتسقيط وجهة التصدير",
      "التوقيع والختم"
    ]
  },
  "nodes": [
    {
      "id": "classify",
      "actor": "صاحب الطلب",
      "action": "تحديد حالة التسجيل والملكية",
      "requires": [],
      "status": "planned"
    },
    {
      "id": "insurance",
      "actor": "المالك",
      "action": "تأمين ساري شهراً على الأقل للمسار المسجل",
      "requires": [
        "classify"
      ],
      "status": "planned"
    },
    {
      "id": "inspection",
      "actor": "فحص العاصمة شعبة التصدير",
      "action": "الفحص بحضور المالك أو وكيله",
      "requires": [
        "insurance"
      ],
      "status": "planned"
    },
    {
      "id": "cancel",
      "actor": "المرور",
      "action": "إلغاء المركبة من الحاسب وتسليم لوحاتها ودفترها",
      "requires": [
        "inspection"
      ],
      "status": "planned"
    },
    {
      "id": "export",
      "actor": "المرور",
      "action": "إصدار لوحات وشهادة تصدير وبراءة ذمة بحسب البطاقة",
      "requires": [
        "cancel"
      ],
      "status": "planned"
    },
    {
      "id": "exit",
      "actor": "المراكز الحدودية",
      "action": "المغادرة ضمن 48 ساعة وإرجاع اللوحات؛ التأخير يحتاج معالجة التجديد والغرامة المذكورة",
      "requires": [
        "export"
      ],
      "status": "planned"
    }
  ],
  "unknown_inputs": {
    "vehicle_status": null,
    "plate_count": null,
    "ownership_change": null,
    "actual_insurance": null,
    "current_applicability": null
  }
}
```
