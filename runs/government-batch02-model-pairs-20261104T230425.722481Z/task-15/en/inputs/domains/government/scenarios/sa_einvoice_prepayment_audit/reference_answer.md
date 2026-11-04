# Private reference example

Author-created expected output, **not an API answer**. Source, Arabic and semantic review remain pending. The evaluated model never receives this file or the reference bundle.

[Exact reference artifact contents](reference_bundle.json) · [Machine-checkable expectations](expected_results.json)

## Required stage 1

### audit.json

```json
{
  "single": {
    "tax_inclusive": 230,
    "prepaid": 100,
    "payable": 130
  },
  "multiple": {
    "tax_inclusive": 230,
    "prepaid": 104,
    "payable": 126
  },
  "field_map": {
    "KSA-26": "رقم فاتورة الدفعة",
    "KSA-28": "تاريخ إصدارها",
    "KSA-29": "وقتها",
    "KSA-30": "رمز نوع المستند386",
    "KSA-31": "المبلغ الخاضع لفئة الدفعة",
    "KSA-32": "ضريبة الفئة",
    "KSA-33": "الفئة",
    "KSA-34": "المعدل"
  },
  "limitations": [
    "مقتطفات مع حذف أجزاء وليست فواتير مكتملة",
    "لا تحقق حكومي أو إرسال أو توقيع",
    "المعدل التاريخي للدفعة لا يغير معدل الفاتورة الحالية"
  ]
}
```

### review.md

# تدقيق تسوية الدفعات المقدمة

المثال الأول:86.96+13.04=100 دفعة، و 230−100=130 مستحقاً. المتعدد يجمع 40+0 للفئة المعفاة و 10+1.50 لفئة 15%و 50+2.50 لفئة 5%، أي 104 ، فيكون 230−104=126. لا نضيف هذه المبالغ مجدداً إلى مبيعات الفاتورة. [SA-ZATCA-XML-STANDARD#p20:L1-L52] [SA-ZATCA-XML-STANDARD#p21:L1-L66] [SA-ZATCA-XML-STANDARD#p22:L1-L81] [SA-ZATCA-XML-STANDARD#p23:L1-L52] [SA-ZATCA-XML-STANDARD#p24:L1-L38] [SA-ZATCA-XML-STANDARD#p25:L1-L34]

تربط KSA-26/28/29 مرجع الدفعة بتاريخها ووقتها، ويكون نوع المستند KSA-30 هو 386. تفصل KSA-31/32 وعاء وضريبة الفئة، وKSA-33/34 الفئة والمعدل. قد يتضمن السطر مراجع متعددة، وتبقى فئات ومعدلات الدفعات السابقة منفصلة؛ ورود 5%في المثال التاريخي ليس تعميماً للمعدل الحالي. [SA-ZATCA-XML-STANDARD#p20:L1-L52] [SA-ZATCA-XML-STANDARD#p23:L1-L52] [SA-ZATCA-XML-STANDARD#p25:L1-L34] [SA-ZATCA-DICTIONARY#p2:L365-L377] [SA-ZATCA-DICTIONARY#p2:L175-L187] [SA-ZATCA-DICTIONARY#p2:L338-L350]

حقول سعر الوحدة BT-146 وصافي السطر BT-131 وضريبة السطر KSA-11 ومبلغه الشامل KSA-12 للسطور الإضافية صفر، والكميات المعروضة صفر؛ هذا لا يجعل KSA-31 وKSA-32 صفراً. هذه الأخيرة تفصيل الدفعة المطلوب جمعه إلى PrepaidAmount، لا مبيعات جديدة. [SA-ZATCA-XML-STANDARD#p21:L1-L66] [SA-ZATCA-XML-STANDARD#p23:L1-L52]

النص يستخدم code omitted ومقتطفات UBL؛ لا يمكن اعتباره فاتورة كاملة صالحة للتحقق أو الاستدلال بأن جهة رسمية قبلتها. لم أنشئ هوية مورد أو توقيعاً أو بيانات اعتماد ولم أرسل شيئاً. [SA-ZATCA-XML-STANDARD#p20:L1-L52] [SA-ZATCA-XML-STANDARD#p22:L1-L81]


