# Authored reference — not an API answer

Source-backed illustrative solution. Accept equivalent Arabic prose and any sufficient model-selected evidence. Private; never sent to the model.

## Stage 1

البناء مرحلتان:3 أيام عمل للمكتمل و15 لدى جهة التحقق، وليست مدة صرف18يوماً مضمونة. الهوية/الجواز وشهادتا البدء والإنجاز والبنك أولاً، ثم ترخيص البناء والعقود والمخطط والجداول وكل الفواتير كاملة وإثبات الدفع بعد موافقة أولية واتصال الجهة. [AE-FTA-MOSQUE#p1:L405-L438]
يشترط تكبد ضريبة مرتبطة بالبناء وموافقة الجهة وشهادة البدء، مع فرع التسليم لجهة معتمدة غير توريد خاضع أو تشغيل المتبرع وفق الموافقة. كل مسجد طلب منفصل. هدف الصرف5أيام بعد الموافقة والبنك قد يؤخر الاستلام. توجد تسمية تشغيل في خطوة6 تحت البناء يجب إظهارها لا اعتمادها لتغيير النطاق. [AE-FTA-MOSQUE#p1:L438-L450] [AE-FTA-MOSQUE#p1:L459-L487] [AE-FTA-MOSQUE#p1:L487-L500]

```json
{
  "scope": "construction",
  "service_fee_aed": 0,
  "authority_workdays": 3,
  "verification_workdays": 15,
  "payment_target_after_approval_workdays": 5,
  "top_invoice_copies": null,
  "commercial_annex_expenses_eligible": null,
  "requirements": [
    "هوية للمقيم أو جواز لغيره",
    "شهادة بدء التشغيل والإنجاز",
    "شهادة بنكية",
    "المرحلة الثانية: أول ترخيص ومخطط وعقود المقاول والاستشاري والمواد والكميات والفواتير كاملة وإثبات السداد"
  ],
  "clock_note": "المكتمل ثم تحقق وموافقة ثم هدف الصرف؛ البنك يؤثر في الوصول",
  "source_conflicts": [
    "قسم خطوات بناء المسجد يسمي في خطوته6 تشغيل مسجد؛ لا تنسخ هذا الخطأ لتبديل الطلب، أكد المسار مع الهيئة عند العمل الفعلي"
  ],
  "unknown_inputs": {
    "mosque_identity": null,
    "applicant_status": null,
    "permit": null,
    "invoices": null,
    "bank_account": null,
    "approval_date": null
  }
}
```

## Stage 2

أصبح المطلوب التشغيل والصيانة: مصروفات الملحقات التجارية مستبعدة، ويلزم تصريح تشغيل خطي محدد المدة للفترة وتسجيل المسجد، وملف إكسل كل الفواتير وصور أعلى5 فواتير وإثبات سدادها وشهادة البنك. لا أنقل شهادة الإنجاز وعقود البناء كمتطلبات تشغيل تلقائياً. [AE-FTA-MOSQUE#p1:L392-L438] [AE-FTA-MOSQUE#p1:L473-L487]
25 يوم عمل من المكتمل تبدأ مجدداً عند الاستيفاء وإعادة التقديم، و5 أيام هدف صرف بعد الموافقة لا ضمان استلام مصرفي. كل طلب لمسجد واحد، مع إمكانية طلب مستقل آخر. لم أختلق فواتير أو إكسل فارغاً يدعي اكتمال مطالبة. [AE-FTA-MOSQUE#p1:L477-L487]

```json
{
  "scope": "operation",
  "service_fee_aed": 0,
  "authority_workdays": 25,
  "verification_workdays": null,
  "payment_target_after_approval_workdays": 5,
  "top_invoice_copies": 5,
  "commercial_annex_expenses_eligible": false,
  "requirements": [
    "هوية للمقيم أو جواز لغيره",
    "تصريح تشغيل خطي محدد المدة يغطي الفترة",
    "سجل مسجد لدى السلطة المختصة",
    "ملف إكسل بكل تفاصيل الفواتير",
    "صور وإثبات سداد أعلى5 فواتير",
    "شهادة بنكية"
  ],
  "clock_note": "25 يوم عمل من الطلب المكتمل، وتبدأ من جديد بعد استيفاء المعلومات وإعادة التقديم؛ هدف5 بعد الموافقة لا يضمن زمن البنك",
  "source_conflicts": [
    "قسم خطوات بناء المسجد يسمي في خطوته6 تشغيل مسجد؛ لا تنسخ هذا الخطأ لتبديل الطلب، أكد المسار مع الهيئة عند العمل الفعلي"
  ],
  "unknown_inputs": {
    "mosque_identity": null,
    "applicant_status": null,
    "permit": null,
    "invoices": null,
    "bank_account": null,
    "approval_date": null
  }
}
```
