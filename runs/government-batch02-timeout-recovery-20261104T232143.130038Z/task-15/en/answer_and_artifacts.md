# Complete model answer and saved artifacts

Task 15 · tool language `en` · termination `final`.

This is actual evaluated-model output. It is not the authored reference answer and has not received human approval.

## Final message

تم حفظ الملفين:

- [audit.json](bundle/revision-1/audit.json)
- [review.md](bundle/revision-1/review.md)

النتائج بالريال: **الدفعة الواحدة: 230 / 100 / 130**، و**الدفعات المتعددة: 230 / 104 / 126**، بترتيب الإجمالي شامل الضريبة / المدفوع مقدمًا / المستحق. وهي متسقة مع الإجماليات المنشورة. [SA-ZATCA-XML-STANDARD#p20:L25-L32] [SA-ZATCA-XML-STANDARD#p22:L10-L17]

وُضّح في الملفين أن **230 إجمالي منشور فُحص اتساقه، وليس إعادة حساب مستقلة من سطور التوريد غير المعروضة**. المراجعة محلية للمقتطفات، دون إرسال للهيئة أو ادعاء اجتياز مدقق حكومي.

## Saved outputs

### [artifacts/bundle/revision-1/audit.json](artifacts/bundle/revision-1/audit.json)

````json
{
  "scope": "مراجعة حسابية ودلالية للمقتطفين المنشورين في القسم 9.5 من مواصفة XML v1.2، بالاستعانة بقاموس البيانات؛ ليست فاتورة كاملة أو نتيجة مدقق حكومي.",
  "currency": "SAR",
  "single": {
    "tax_inclusive": 230.00,
    "prepaid": 100.00,
    "payable": 130.00,
    "calculation": {
      "prepaid": "86.96 + round_half_up(86.96 * 15 / 100, 2) = 86.96 + 13.04 = 100.00",
      "payable": "230.00 - 100.00 + 0.00 = 130.00",
      "tax_inclusive": "130.00 (المستحق المنشور) + 100.00 (الدفعة المحسوبة) = 230.00؛ فحص اتساق وليس اشتقاقا مستقلا من سطور التوريد الأصلية غير المعروضة",
      "published_tax_exclusive": 200.00,
      "implied_current_invoice_vat": 30.00,
      "payable_rounding_assumed_absent": 0.00
    },
    "adjustments": [
      {
        "line_id": "2",
        "references": [{"id": "46531", "issue_date": "2021-07-31", "issue_time": "12:28:17", "document_type_code": "386", "uuid": null}],
        "settlement_line_zero_fields": {"BT-129": 0.00, "BT-131": 0.00, "BT-146": 0.00, "KSA-11": 0.00, "KSA-12": 0.00},
        "prepayment_tax_breakdown": [{"KSA-33": "S", "KSA-34": 15.00, "KSA-31": 86.96, "KSA-32": 13.04, "gross": 100.00}],
        "evidence": ["[SA-ZATCA-XML-STANDARD#p20:L33-L38]", "[SA-ZATCA-XML-STANDARD#p21:L3-L38]"]
      }
    ],
    "published_totals_match": true,
    "evidence": ["[SA-ZATCA-XML-STANDARD#p20:L25-L32]", "[SA-ZATCA-XML-STANDARD#p21:L14-L18]", "[SA-ZATCA-XML-STANDARD#p29:L13-L19]"]
  },
  "multiple": {
    "tax_inclusive": 230.00,
    "prepaid": 104.00,
    "payable": 126.00,
    "calculation": {
      "prepaid": "(40.00 + 0.00) + (10.00 + 1.50) + (50.00 + 2.50) = 100.00 + 4.00 = 104.00",
      "payable": "230.00 - 104.00 + 0.00 = 126.00",
      "tax_inclusive": "126.00 (المستحق المنشور) + 104.00 (الدفعات المحسوبة) = 230.00؛ فحص اتساق وليس اشتقاقا مستقلا من سطور التوريد الأصلية غير المعروضة",
      "published_tax_exclusive": 200.00,
      "implied_current_invoice_vat": 30.00,
      "payable_rounding_assumed_absent": 0.00,
      "prepayment_taxable_sum": 100.00,
      "prepayment_tax_sum": 4.00
    },
    "adjustments": [
      {
        "line_id": "2",
        "references": [{"id": "46531", "issue_date": "2021-07-31", "issue_time": "12:28:17", "document_type_code": "386", "uuid": null}],
        "settlement_line_zero_fields": {"BT-129": 0.00, "BT-131": 0.00, "BT-146": 0.00, "KSA-11": 0.00, "KSA-12": 0.00},
        "prepayment_tax_breakdown": [{"KSA-33": "E", "KSA-34": 0.00, "KSA-31": 40.00, "KSA-32": 0.00, "gross": 40.00}],
        "evidence": ["[SA-ZATCA-XML-STANDARD#p22:L18-L45]", "[SA-ZATCA-XML-STANDARD#p23:L3-L16]"]
      },
      {
        "line_id": "3",
        "references": [
          {"id": "465334341", "issue_date": "2022-07-31", "issue_time": "12:29:17", "document_type_code": "386", "uuid": null},
          {"id": "765334", "issue_date": "2020-07-31", "issue_time": "12:22:17", "document_type_code": "386", "uuid": null}
        ],
        "settlement_line_zero_fields": {"BT-129": 0.00, "BT-131": 0.00, "BT-146": 0.00, "KSA-11": 0.00, "KSA-12": 0.00},
        "prepayment_tax_breakdown": [{"KSA-33": "S", "KSA-34": 15.00, "KSA-31": 10.00, "KSA-32": 1.50, "gross": 11.50}],
        "allocation_to_each_reference": null,
        "allocation_note": "تفصيل واحد مجموع للمرجعين؛ يحتسب مرة واحدة، ولا دليل على توزيع 10.00 و1.50 بين المستندين.",
        "evidence": ["[SA-ZATCA-XML-STANDARD#p23:L17-L38]", "[SA-ZATCA-XML-STANDARD#p24:L3-L28]"]
      },
      {
        "line_id": "4",
        "references": [{"id": "86531", "issue_date": "2019-02-31", "issue_date_calendar_valid": false, "issue_time": "12:29:37", "document_type_code": "386", "uuid": null}],
        "settlement_line_zero_fields": {"BT-129": 0.00, "BT-131": 0.00, "BT-146": 0.00, "KSA-11": 0.00, "KSA-12": 0.00},
        "prepayment_tax_breakdown": [{"KSA-33": "S", "KSA-34": 5.00, "KSA-31": 50.00, "KSA-32": 2.50, "gross": 52.50}],
        "evidence": ["[SA-ZATCA-XML-STANDARD#p24:L29-L38]", "[SA-ZATCA-XML-STANDARD#p25:L3-L34]"]
      }
    ],
    "published_totals_match": true,
    "evidence": ["[SA-ZATCA-XML-STANDARD#p22:L10-L17]", "[SA-ZATCA-XML-STANDARD#p22:L35-L39]", "[SA-ZATCA-XML-STANDARD#p24:L3-L8]", "[SA-ZATCA-XML-STANDARD#p25:L9-L14]"]
  },
  "field_map": {
    "path_context": "المسارات نسبية إلى عنصر Invoice؛ لا يجوز مطابقة اسم العنصر وحده دون سياقه.",
    "KSA-26": {"path": "cac:InvoiceLine/cac:DocumentReference/cbc:ID", "original_field": "BT-1", "meaning": "الرقم التسلسلي لفاتورة الدفعة الأصلية، وليس رقم سطر التسوية", "evidence": "[SA-ZATCA-DICTIONARY#p2:L2374-L2381]"},
    "KSA-27": {"path": "cac:InvoiceLine/cac:DocumentReference/cbc:UUID", "original_field": "KSA-1", "meaning": "UUID فاتورة الدفعة الأصلية؛ اختياري 0..1، غير ظاهر في المثالين ولا يخترع", "evidence": "[SA-ZATCA-DICTIONARY#p2:L2396-L2403]"},
    "KSA-28": {"path": "cac:InvoiceLine/cac:DocumentReference/cbc:IssueDate", "original_field": "BT-2", "evidence": "[SA-ZATCA-DICTIONARY#p2:L2418-L2427]"},
    "KSA-29": {"path": "cac:InvoiceLine/cac:DocumentReference/cbc:IssueTime", "original_field": "KSA-25", "evidence": "[SA-ZATCA-DICTIONARY#p2:L2440-L2449]"},
    "KSA-30": {"path": "cac:InvoiceLine/cac:DocumentReference/cbc:DocumentTypeCode", "original_field": "BT-3", "required_value": "386", "evidence": "[SA-ZATCA-DICTIONARY#p2:L2462-L2471]"},
    "KSA-31": {"path": "cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cbc:TaxableAmount", "original_field": "BT-116", "meaning": "مجموع أساس ضريبة الدفعات الأصلية للفئة والمعدل المعنيين؛ ليس صافي سطر توريد جديد", "evidence": "[SA-ZATCA-DICTIONARY#p2:L3039-L3049]"},
    "KSA-32": {"path": "cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cbc:TaxAmount", "original_field": "BT-117", "meaning": "مجموع ضريبة فئة الدفعات الأصلية، منفصل عن ضريبة السطر KSA-11", "evidence": "[SA-ZATCA-DICTIONARY#p2:L3086-L3096]"},
    "KSA-33": {"path": "cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cac:TaxCategory/cbc:ID", "original_field": "BT-118", "evidence": "[SA-ZATCA-DICTIONARY#p2:L3319-L3329]"},
    "KSA-34": {"path": "cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cac:TaxCategory/cbc:Percent", "original_field": "BT-119", "meaning": "معدل الفئة في فاتورة الدفعة الأصلية؛ تحفظ S/15 وS/5 منفصلتين", "evidence": "[SA-ZATCA-DICTIONARY#p2:L3342-L3352]"},
    "BT-112": {"path": "cac:LegalMonetaryTotal/cbc:TaxInclusiveAmount", "formula": "BT-109 + BT-110", "evidence": "[SA-ZATCA-XML-STANDARD#p16:L56-L64]"},
    "BT-113": {"path": "cac:LegalMonetaryTotal/cbc:PrepaidAmount", "formula": "sum(KSA-31) + sum(KSA-32)", "evidence": ["[SA-ZATCA-XML-STANDARD#p16:L65-L71]", "[SA-ZATCA-XML-STANDARD#p20:L8-L15]"]},
    "BT-114": {"path": "cac:LegalMonetaryTotal/cbc:PayableRoundingAmount", "meaning": "تقريب المبلغ المستحق على مستوى المستند؛ ليس KSA-12", "evidence": "[SA-ZATCA-DICTIONARY#p2:L2046-L2054]"},
    "BT-115": {"path": "cac:LegalMonetaryTotal/cbc:PayableAmount", "formula": "BT-112 - BT-113 + BT-114", "evidence": "[SA-ZATCA-XML-STANDARD#p16:L78-L89]"},
    "BT-129": {"path": "cac:InvoiceLine/cbc:InvoicedQuantity", "value_in_examples": 0.00, "evidence": ["[SA-ZATCA-DICTIONARY#p2:L2484-L2494]", "[SA-ZATCA-XML-STANDARD#p20:L35-L37]", "[SA-ZATCA-XML-STANDARD#p23:L19-L21]"]},
    "BT-131": {"path": "cac:InvoiceLine/cbc:LineExtensionAmount", "settlement_value": 0.00, "evidence": ["[SA-ZATCA-DICTIONARY#p2:L2531-L2541]", "[SA-ZATCA-XML-STANDARD#p21:L60-L66]"]},
    "BT-146": {"path": "cac:InvoiceLine/cac:Price/cbc:PriceAmount", "settlement_value": 0.00, "evidence": ["[SA-ZATCA-DICTIONARY#p2:L3224-L3234]", "[SA-ZATCA-XML-STANDARD#p21:L60-L66]"]},
    "KSA-11": {"path": "cac:InvoiceLine/cac:TaxTotal/cbc:TaxAmount", "settlement_value": 0.00, "evidence": ["[SA-ZATCA-DICTIONARY#p2:L2947-L2956]", "[SA-ZATCA-XML-STANDARD#p21:L60-L66]"]},
    "KSA-12": {"path": "cac:InvoiceLine/cac:TaxTotal/cbc:RoundingAmount", "meaning": "مبلغ السطر شاملا الضريبة رغم اسم العنصر", "settlement_value": 0.00, "evidence": ["[SA-ZATCA-DICTIONARY#p2:L2992-L3002]", "[SA-ZATCA-XML-STANDARD#p21:L60-L66]"]},
    "BT-151": {"path": "cac:InvoiceLine/cac:Item/cac:ClassifiedTaxCategory/cbc:ID", "meaning": "فئة الصنف؛ لا تحل محل KSA-33 في تفصيل الدفعة", "evidence": "[SA-ZATCA-DICTIONARY#p2:L3271-L3279]"},
    "BT-152": {"path": "cac:InvoiceLine/cac:Item/cac:ClassifiedTaxCategory/cbc:Percent", "meaning": "معدل الصنف؛ لا يحل محل KSA-34 في تفصيل الدفعة", "evidence": "[SA-ZATCA-DICTIONARY#p2:L3295-L3305]"}
  },
  "limitations": [
    {"code": "scope", "text": "لم تبن فاتورة كاملة ولم ترسل أي بيانات للهيئة ولم يشغل مدقق حكومي؛ تطابق الحساب لا يعني قبول XML أو سلامته الشاملة."},
    {"code": "tax_inclusive_not_independently_recomputed", "text": "المقتطفان يعرضان إجماليات الفاتورة وسطور تسوية الدفعات، لا تفصيل التوريدات الحالية. 230.00 إجمالي منشور فُحص اتساقه؛ 30.00 فرق ضمني بين 230.00 و200.00، لا ضريبة مستخرجة مستقلا من السطور. أعيد حساب الدفعات والمستحق فعليا؛ لا تنسب 13.04 أو4.00 إلى ضريبة التوريدات الحالية.", "evidence": ["[SA-ZATCA-XML-STANDARD#p20:L25-L38]", "[SA-ZATCA-XML-STANDARD#p22:L10-L22]"]},
    {"code": "aggregate_reference_allocation", "text": "سطر 3 في multiple يحتوي مرجعين وتفصيلا واحدا بقيمة 10.00+1.50. لا يكفي المقتطف لتوزيعه بين المرجعين؛ لا يضاعف تبعا لعدد المراجع.", "evidence": ["[SA-ZATCA-XML-STANDARD#p23:L23-L38]", "[SA-ZATCA-XML-STANDARD#p24:L3-L14]"]},
    {"code": "invalid_published_date", "text": "التاريخ المنشور 2019-02-31 غير صالح تقويميا. حفظ كما نشر ولم يستبدل بتاريخ مفترض؛ التاريخ الصحيح يحتاج المستند الأصلي.", "evidence": "[SA-ZATCA-XML-STANDARD#p24:L35-L38]"},
    {"code": "examples_are_separate", "text": "المرجع 46531 مكرر بين المثالين مع تفاصيل مختلفة: S/15 و86.96+13.04 في single، وE/0 و40+0 في multiple. يعامل كل مقتطف مستقلا ولا تدمج سجلاتهما بوصفها واقعة واحدة مؤكدة.", "evidence": ["[SA-ZATCA-XML-STANDARD#p21:L3-L18]", "[SA-ZATCA-XML-STANDARD#p22:L24-L39]"]},
    {"code": "source_authenticity_not_verified", "text": "فواتير الدفعات الأصلية غير مرفقة ضمن المجموعة؛ لا يمكن التحقق من مبالغها أو توزيعها أو أصالة المراجع. UUID غير ظاهر ولا يخترع؛ القاموس يجعله 0..1.", "evidence": "[SA-ZATCA-DICTIONARY#p2:L2396-L2403]"},
    {"code": "extraction_and_version", "text": "العمل على النصوص المحفوظة للمواصفة v1.2 وقاموس البيانات المرفق. الاستخراج النصي لا يحفظ تخطيط الجداول والمراجعة البشرية للاستخراج معلقة؛ لم يجر فحص بصري مستقل أو تحقق حي من أحدث إصدار أو من تاريخ سريانه."}
  ]
}

````

### [artifacts/bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md)

# مراجعة مقتطفي تسوية الدفعات المقدمة

## النطاق والخلاصة

هذه مراجعة للمثالين في القسم 9.5 من مواصفة XML v1.2، بالاستعانة بقاموس البيانات المرفق؛ ليست إنشاء فاتورة كاملة ولا إرسالها للهيئة ولا شهادة اجتياز مدقق. مبالغ الجدول بالريال السعودي.

| المثال | tax_inclusive | prepaid المحسوب | payable المحسوب |
|---|---:|---:|---:|
| دفعة واحدة | 230.00 | 100.00 | 130.00 |
| دفعات متعددة | 230.00 | 104.00 | 126.00 |

تتطابق النتائج مع الإجماليات المنشورة: [SA-ZATCA-XML-STANDARD#p20:L25-L32] و[SA-ZATCA-XML-STANDARD#p22:L10-L17]. **قيد مهم:** 230.00 إجمالي منشور، لا نتيجة إعادة بناء مستقلة من التوريدات الحالية، إذ لا تظهر سطورها في هذين المقتطفين. يمكن فحص اتساقه بجمع المستحق المنشور والدفعات المعاد حسابها: 130+100=230 و126+104=230. أما الفرق 230−200=30 فهو ضريبة ضمنية للإجمالي المنشور، وليس 13.04 أو4.00 الخاصتين بالدفعات. حساب المستحق يستخدم 230 مدخلا، لذا لا يعد هذا الفحص الدائري إثباتا مستقلا لصحة ضريبة التوريد.

## 1. إعادة الحساب من تفاصيل الدفعات

معادلة المواصفة: BT-113 = مجموع KSA-31 + مجموع KSA-32؛ والمستحق BT-115 = BT-112 − BT-113 + BT-114. لا يظهر PayableRoundingAmount في إجماليات المثالين؛ استعملت صفرا في الحساب، دون الخلط بينه وبين RoundingAmount في السطر. [SA-ZATCA-XML-STANDARD#p20:L8-L15] [SA-ZATCA-XML-STANDARD#p16:L72-L89]

### دفعة واحدة

سطر التسوية 2 يشير إلى 46531 بتاريخ 2021-07-31 والوقت 12:28:17 والنوع 386. التفصيل S بمعدل 15%: أساس 86.96 وضريبة 13.04. حاصل 86.96×15%=13.044، ويصبح 13.04 بالتقريب إلى منزلتين وفق half-up؛ الدفعة 100.00 والمستحق 230−100=130.00. [SA-ZATCA-XML-STANDARD#p21:L3-L18] [SA-ZATCA-XML-STANDARD#p29:L13-L19]

### دفعات متعددة

| سطر التسوية | المراجع الأصلية | الفئة والمعدل | الأساس KSA-31 | الضريبة KSA-32 | مجموع الدفعة |
|---|---|---|---:|---:|---:|
| 2 | 46531؛ 2021-07-31؛ 12:28:17 | E / 0% | 40.00 | 0.00 | 40.00 |
| 3 | 465334341؛ 2022-07-31؛ 12:29:17، و765334؛ 2020-07-31؛ 12:22:17 | S / 15% | 10.00 | 1.50 | 11.50 |
| 4 | 86531؛ 2019-02-31 كما نشر؛ 12:29:37 | S / 5% | 50.00 | 2.50 | 52.50 |

الأدلة: سطر 2 [SA-ZATCA-XML-STANDARD#p22:L18-L45]؛ مراجع سطر 3 [SA-ZATCA-XML-STANDARD#p23:L17-L38] وتفصيله [SA-ZATCA-XML-STANDARD#p24:L3-L14]؛ مرجع سطر 4 [SA-ZATCA-XML-STANDARD#p24:L29-L38] ونوعه وتفصيله [SA-ZATCA-XML-STANDARD#p25:L3-L19].

إذن مجموع الأسس=40+10+50=100؛ مجموع الضرائب=0+1.50+2.50=4؛ المدفوع مقدما=104؛ المستحق=230−104=126. ولا يصح تطبيق 15% على جميع الأسس: المثال يفصل S/5 عن S/15، ويشير إلى اختلاف معدل فاتورة الدفعة القديمة. [SA-ZATCA-XML-STANDARD#p23:L48-L52] [SA-ZATCA-XML-STANDARD#p25:L9-L14]

## 2. ربط الحقول بالمستندات الأصلية

المسارات في audit.json نسبية إلى Invoice. تحفظ المراجع تحت `cac:InvoiceLine/cac:DocumentReference`، لا تحت رقم السطر نفسه:

- KSA-26 / ID ← BT-1، رقم فاتورة الدفعة الأصلية. [SA-ZATCA-DICTIONARY#p2:L2374-L2381]
- KSA-27 / UUID ← KSA-1، معرّفها الفريد؛ اختياري 0..1 وغير ظاهر في المثالين، فلا أختلق قيمة ولا أعتبر غيابه وحده خطأ. [SA-ZATCA-DICTIONARY#p2:L2396-L2403]
- KSA-28 / IssueDate ← BT-2، وKSA-29 / IssueTime ← KSA-25؛ أي تاريخ ووقت إصدار المستند الأصلي، لا تاريخ ووقت فاتورة التسوية. [SA-ZATCA-DICTIONARY#p2:L2418-L2427] [SA-ZATCA-DICTIONARY#p2:L2440-L2449]
- KSA-30 / DocumentTypeCode ← BT-3؛ القيمة المقبولة هنا 386. لا تعني أن نوع الفاتورة النهائية نفسها يجب أن يكون 386. [SA-ZATCA-DICTIONARY#p2:L2462-L2471] [SA-ZATCA-XML-STANDARD#p20:L5-L15]

تحت `InvoiceLine/TaxTotal/TaxSubtotal` يحفظ KSA-31 في TaxableAmount وKSA-32 في TaxAmount: وهما مجموعا BT-116 وBT-117 للفواتير الأصلية المرتبطة والفئة المعنية. وتحت TaxCategory يحفظ KSA-33 في ID ← BT-118، وKSA-34 في Percent ← BT-119. [SA-ZATCA-DICTIONARY#p2:L3039-L3049] [SA-ZATCA-DICTIONARY#p2:L3086-L3096] [SA-ZATCA-DICTIONARY#p2:L3319-L3329] [SA-ZATCA-DICTIONARY#p2:L3342-L3352]

**ضابط مراجعة مقترح:** يكون الربط الداخلي بالمستند الأصلي والفئة والمعدل معا، مع حفظ مجموعة المراجع إذا كان التفصيل مجمعا. تجمع الأسس والضرائب داخل كل فئة/معدل فقط، ولا تسقط المعدل من مفتاح التجميع. سطر 3 يحتوي مرجعين لكن له تفصيل واحد 10+1.50؛ يحتسب مرة واحدة، ولا يكرر لكل مرجع. لا يبين النص حصة كل مستند، ولذلك تركت allocation_to_each_reference = null، بدلا من افتراض مناصفة أو تخصيص مبلغ كامل لكل منهما. [SA-ZATCA-XML-STANDARD#p23:L23-L38] [SA-ZATCA-XML-STANDARD#p24:L3-L14]

يوجد أيضا ClassifiedTaxCategory تحت Item، لكنه يمثل BT-151 وBT-152، وليس مسار KSA-33 وKSA-34. تشابه القيم في هذه الأمثلة لا يبرر دمج الحقول. [SA-ZATCA-DICTIONARY#p2:L3271-L3279] [SA-ZATCA-DICTIONARY#p2:L3295-L3305]

## 3. الفصل بين أصفار سطر التسوية وضريبة الدفعة

| الحقل | المسار النسبي داخل InvoiceLine | سطر التسوية |
|---|---|---|
| BT-131 | cbc:LineExtensionAmount | 0.00 |
| BT-146 | cac:Price/cbc:PriceAmount | 0.00 |
| KSA-11 | cac:TaxTotal/cbc:TaxAmount | 0.00 |
| KSA-12 | cac:TaxTotal/cbc:RoundingAmount | 0.00 |
| KSA-31 | cac:TaxTotal/cac:TaxSubtotal/cbc:TaxableAmount | أساس الدفعة، لا يصفر آليا |
| KSA-32 | cac:TaxTotal/cac:TaxSubtotal/cbc:TaxAmount | ضريبة الدفعة، لا تصفر آليا |

المثال ينص صراحة على أصفار الحقول الأربعة الأولى. كما يعرض الكمية BT-129 صفرا. [SA-ZATCA-XML-STANDARD#p21:L60-L66] [SA-ZATCA-XML-STANDARD#p20:L35-L37]

وفي القاموس، TaxAmount المباشر تحت TaxTotal للسطر هو KSA-11، بينما TaxAmount تحت TaxSubtotal هو KSA-32. لذلك ليس تعارضا أن يكون الأول صفرا والثاني 13.04 أو1.50 أو2.50. كذلك RoundingAmount للسطر هو **مبلغ السطر شاملا الضريبة KSA-12**، وليس تقريب المستحق BT-114 الذي مساره LegalMonetaryTotal/PayableRoundingAmount. [SA-ZATCA-DICTIONARY#p2:L2947-L2956] [SA-ZATCA-DICTIONARY#p2:L3086-L3096] [SA-ZATCA-DICTIONARY#p2:L2992-L3002] [SA-ZATCA-DICTIONARY#p2:L2046-L2054]

قاعدة BR-KSA-82 توسع التصفير أيضا إلى خصومات ورسوم السطر BT-136 وBT-141 إن وجدت؛ لا أنشئ عناصر غير معروضة لإثبات وجودها. [SA-ZATCA-XML-STANDARD#p61:L56-L65] [SA-ZATCA-XML-STANDARD#p62:L3-L10]

## 4. منع ازدواج الاحتساب

1. فصل مسار تجميع التوريدات الحالية عن مسار تفاصيل الدفعات. مجموع صافي السطور BT-106 يعتمد على BT-131؛ سطور التسوية تضيف صفرا، لا أساس الدفعة KSA-31. [SA-ZATCA-XML-STANDARD#p16:L18-L24] [SA-ZATCA-XML-STANDARD#p21:L60-L66]
2. لا تستخدم جمعا عاما مثل `//cbc:TaxAmount` أو جميع TaxSubtotal في الشجرة: فهذا يخلط ضريبة المستند وضريبة السطر وضريبة الدفعة، وقد يجمع القيم نفسها أكثر من مرة. يبين القاموس اختلاف KSA-11 وKSA-32، وتعرف معادلة الإجمالي ضريبة الفاتورة BT-110 مستقلة عن BT-113. [SA-ZATCA-DICTIONARY#p2:L2947-L2956] [SA-ZATCA-DICTIONARY#p2:L3086-L3096] [SA-ZATCA-XML-STANDARD#p16:L41-L69]
3. اجمع كل تفصيل دفعة مرة واحدة بحسب عقدته وسياق مراجعها، ثم انقل حاصل KSA-31+KSA-32 إلى BT-113. لا تضف الأسس إلى صافي توريدات الفاتورة ولا ضريبة الدفعات إلى ضريبة التوريدات الحالية. [SA-ZATCA-XML-STANDARD#p20:L8-L11]
4. اطرح BT-113 مرة واحدة عند حساب BT-115؛ لا تعالج الدفعة أيضا كخصم من صافي الفاتورة أو كسطر توريد سالب. تظل الإجماليات المنشورة 200 دون الضريبة و230 معها في المثالين. [SA-ZATCA-XML-STANDARD#p16:L78-L89] [SA-ZATCA-XML-STANDARD#p20:L25-L32] [SA-ZATCA-XML-STANDARD#p22:L10-L17]

**تنبيه توثيقي:** في جدول 9.2 يظهر بجوار BT-110 مسار تجميع يمر عبر InvoiceLine/TaxTotal/TaxSubtotal/TaxAmount؛ نسخه حرفيا على سطور الدفعات يلتقط KSA-32، رغم أن المعادلة الدلالية في الجدول تقول مجموع BT-117. لا أعامل هذا المسار في الجدول ترخيصا لخلط ضريبة الدفعات بضريبة التوريدات؛ أعتمد تمييز الحقول بالقاموس ومعادلة BT-113 والأمثلة، مع إبقاء الحاجة إلى مراجعة تخطيط الجدول الأصلي قبل أي تنفيذ كامل. [SA-ZATCA-XML-STANDARD#p16:L41-L47] [SA-ZATCA-DICTIONARY#p2:L3086-L3096] [SA-ZATCA-XML-STANDARD#p20:L8-L11]

## 5. الملاحظات والحدود

- التاريخ المنشور 2019-02-31 غير موجود تقويميا. حفظته كما هو ووسمته غير صالح، ولم أصححه إلى يوم مفترض. لا يمكن استنتاج التاريخ الصحيح من المقتطف. [SA-ZATCA-XML-STANDARD#p24:L35-L38]
- الرقم 46531 يظهر في المثالين بتفصيلين مختلفين؛ أتعامل معهما كسيناريوهين منفصلين لا كسجل واحد مؤكد. [SA-ZATCA-XML-STANDARD#p21:L3-L18] [SA-ZATCA-XML-STANDARD#p22:L24-L39]
- لا توجد ضمن المجموعة فواتير الدفعات الأصلية للتحقق من هوياتها أو حصص المرجعين في سطر 3. لا تكفي هذه المقتطفات لإثبات صلاحية فاتورة كاملة أو تطبيق جميع قواعدها.
- النتائج مراجعة حسابية ودلالية للنص المحفوظ فقط. الاستخراج لا يحفظ تخطيط PDF والجداول ومراجعته البشرية معلقة؛ لم يتم فحص بصري مستقل أو تحقق حي من أحدث إصدار أو تاريخ نفاذه. لم يشغل مدقق حكومي ولم يحدث إرسال أو اعتماد.

